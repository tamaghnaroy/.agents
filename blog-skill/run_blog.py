"""Run the research writer in a disposable workspace and export its final article."""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import urlsplit

TEMPLATE = Path(__file__).resolve().parent
sys.path.insert(0, str(TEMPLATE / '.codex'))
from judge.review import CONFIG, command  # noqa: E402


QUANT = 'quant-blog-revision-loop'
STATUS_SCHEMA = {
    'type': 'object', 'additionalProperties': False,
    'properties': {
        'status': {'type': 'string', 'enum': ['READY', 'Needs revision', 'Verification blocked', 'Approval hold', 'Stalled']},
        'rubric': {'type': 'string', 'enum': ['pass', 'fail', 'not assessed']},
        'summary': {'type': 'string'},
    },
    'required': ['status', 'rubric', 'summary'],
}


def run(source, output, audience=None, brief=None, model='gpt-6.2-sol', overwrite=False, mode='standard'):
    if mode not in ('standard', 'quant'):
        raise ValueError('Choose standard or quant mode.')
    sources = [source] if isinstance(source, str) else list(source)
    if not sources:
        raise ValueError('Provide at least one public source URL.')
    for url in sources:
        parsed = urlsplit(url)
        if parsed.scheme not in ('http', 'https') or not parsed.hostname or parsed.username or re.search(r'\s', url):
            raise ValueError('Provide public HTTP(S) source URLs without credentials.')
    source = sources[0]
    extra = sources[1:]
    review_brief = (brief or '').strip()
    if extra:
        review_brief = (review_brief + '\nAdditional source URLs: ' + ' '.join(extra)).strip()
    if len(review_brief) > 1500:
        raise ValueError('The brief and additional source URLs must fit in 1500 characters for the review hook.')
    if mode == 'quant' and (len(source) > 2000 or (audience is not None and
                            (not audience.strip() or len(audience) > 1500))):
        raise ValueError('The hook accepts a primary URL up to 2000 characters and an audience of 1-1500 characters.')
    output = Path(output).expanduser().resolve()
    if output.is_relative_to(TEMPLATE):
        raise ValueError('Save the finished article outside the reusable blog-skill folder.')
    if output.exists() and not overwrite:
        raise FileExistsError(f'Output already exists: {output}; use --overwrite to replace it.')
    if not output.parent.is_dir():
        raise ValueError('The output parent directory must already exist.')

    source_home = Path(os.environ.get('CODEX_HOME', Path.home() / '.codex')).expanduser()
    auth = source_home / 'auth.json'
    if not auth.is_file():
        raise RuntimeError('Codex auth.json was not found; sign in before starting the writer.')

    with tempfile.TemporaryDirectory(prefix='blog-skill-request-') as temporary:
        base = Path(temporary)
        workspace = base / 'workspace'
        workspace.mkdir()
        shutil.copytree(TEMPLATE / '.codex', workspace / '.codex', ignore=shutil.ignore_patterns('__pycache__'))
        skills = workspace / '.agents' / 'skills'
        writer = skills / 'research-article'
        shutil.copytree(TEMPLATE / 'internal' / writer.name, writer)
        config_path = workspace / '.codex' / 'hooks.json'
        hook_config = json.loads(config_path.read_text(encoding='utf8'))
        hook_config['hooks']['Stop'][0]['hooks'][0]['command'] = (
            'python -B "' + (workspace / '.codex' / 'review_hook.py').as_posix() + '"'
        )
        config_path.write_text(json.dumps(hook_config, indent=2), encoding='utf8')
        codex_home = base / 'codex-home'
        codex_home.mkdir()
        shutil.copyfile(auth, codex_home / 'auth.json')
        env = os.environ.copy()
        env['CODEX_HOME'] = str(codex_home)
        env['ARTICLE_REVIEW_PRIVATE_ROOT'] = str(base / 'private-review')
        env['PYTHONDONTWRITEBYTECODE'] = '1'
        env.pop('HERDR_ENV', None)

        # Persist project trust only in this request's temporary Codex home.
        trust = command() + ['--no-daemon', 'exec', '--trust', '--ephemeral', '--disable', 'hooks',
                             '--skip-git-repo-check', '--sandbox', 'read-only', '--model', model, 'Reply OK.']
        p = subprocess.run(trust, cwd=workspace, env=env, stdin=subprocess.DEVNULL,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if p.returncode:
            raise RuntimeError('Could not initialize the temporary Codex workspace: ' + p.stderr.decode(errors='replace')[-1000:])

        draft = workspace / 'blog.md'
        state = workspace / '.article-review'
        quant = None
        raw = None
        decision = None
        error = None
        stage = 'writer'
        context = f'Primary source: {source}'
        if audience:
            context += '\nAudience: ' + audience
        if review_brief:
            context += '\nWriting brief: ' + review_brief

        def invoke(prompt, *, hooks=False, options=()):
            args = command() + ['--no-daemon', '--search', 'exec', '--ephemeral', '--skip-git-repo-check',
                                '--dangerously-bypass-approvals-and-sandbox', '--model', model]
            args += ['--dangerously-bypass-hook-trust'] if hooks else ['--disable', 'hooks']
            p = subprocess.run([*args, *options, '-'], cwd=workspace, env=env,
                               input=prompt.encode('utf8'), stdout=sys.stderr, stderr=sys.stderr)
            if p.returncode:
                raise RuntimeError(f'Codex exited with code {p.returncode}.')

        def read_article():
            if draft.is_symlink() or not draft.is_file():
                raise RuntimeError('Missing or invalid blog.md.')
            content = draft.read_bytes()
            if not content.strip():
                raise RuntimeError('Missing or empty blog.md.')
            return content

        try:
            if mode == 'standard':
                prompt = f'Use $research-article to write a blog post based on {source}. Save the finished post as blog.md in the current directory.'
                if extra:
                    prompt += ('\nAlso use these source papers: ' + ', '.join(extra) +
                               '\nFor the workspace review request, use the first URL as the source and include every additional source URL in the brief field.')
                if audience:
                    prompt += '\nAudience: ' + audience
                if review_brief:
                    prompt += '\nWriting brief: ' + review_brief
                invoke(prompt, hooks=True)
            else:
                from jsonschema import validate
                specialist = TEMPLATE / 'internal' / QUANT
                for name in ('SKILL.md', 'references/llm-judge-quant-blog.md', 'references/blog-acceptance-criteria.md'):
                    if not (specialist / name).is_file():
                        raise RuntimeError(f'Missing specialist file: {specialist / name}')
                spec = dict(draft='blog.md', source=source, audience=audience or CONFIG['audience'])
                if review_brief:
                    spec['brief'] = review_brief
                else:
                    spec['brief'] = 'Explain the main idea, what the authors contributed and why it matters.'
                if not audience:
                    context += '\nAudience: ' + spec['audience']
                invoke('Use $research-article to write a complete article from all sources in blog.md. '
                       'This is the drafting stage only. Do not request review or run hooks.\n' + context)
                raw = read_article()
                stage = 'quant'
                # Expose only the relevant writing skill to each ephemeral session.
                writer.rename(base / 'writer')
                shutil.copytree(specialist, skills / QUANT)
                schema, response = base / 'schema.json', base / 'status.json'
                schema.write_text(json.dumps(STATUS_SCHEMA), encoding='utf8')
                invoke('Use $quant-blog-revision-loop on DRAFT_PATH=blog.md, starting at round 1. '
                       'Revise in place. Preserve the brief, audience and scope. Do not invoke project hooks. '
                       'Write the required complete round records and final report to quant-review.md. '
                       'Return the final status as JSON. Use READY only for an editorial rubric pass. '
                       'Summarize changes and any unresolved blockers or required decisions in summary.\n' + context,
                       options=['--output-schema', str(schema), '--output-last-message', str(response)])
                raw = read_article()
                status = json.loads(response.read_text(encoding='utf-8-sig'))
                validate(status, STATUS_SCHEMA)
                audit = (workspace / 'quant-review.md').read_text(encoding='utf-8-sig').strip()
                if not audit:
                    raise RuntimeError('Missing specialist review record.')
                quant = {**status, 'sha256': hashlib.sha256(raw).hexdigest(), 'report': audit}
                if status['status'] != 'READY' or status['rubric'] != 'pass':
                    raise RuntimeError(status['status'] + ': ' + status['summary'])
                (skills / QUANT).rename(base / 'specialist')
                (base / 'writer').rename(writer)
                (workspace / 'quant-review.md').rename(base / 'audit.md')
                if state.exists():
                    raise RuntimeError('Unexpected review state before final review.')
                stage = 'final review'
                marker = '<!-- ARTICLE_REVIEW ' + json.dumps(spec) + ' -->'
                invoke('Use $research-article for delivery of the existing blog.md. Request the Stop hook '
                       'immediately, without editing first. Only revise in response to hook feedback. '
                       'Preserve verified claims, qualifications, and citations. Follow the skill on blocked stops. '
                       'Use exactly this final line for review:\n' + marker, hooks=True)

            raw = read_article()
            sha = hashlib.sha256(raw).hexdigest()
            for report in state.glob('report-*.json'):
                data = json.loads(report.read_text(encoding='utf-8-sig'))
                if (data.get('sha256') != sha or data.get('source') != source or data.get('draft') != 'blog.md'
                        or any(url not in data.get('brief', '') for url in extra)):
                    continue
                if quant:
                    history = state / 'history' / report.stem.removeprefix('report-')
                    records = [json.loads(f.read_text(encoding='utf-8-sig')) for f in history.glob('*.json')]
                    if not any(r.get('round') == 1 and r.get('sha256') == quant['sha256']
                               and all(r.get(k) == v for k, v in spec.items()) for r in records):
                        continue
                if not decision or data.get('round', 0) > decision.get('round', 0):
                    decision = data
            if quant and not decision:
                raise RuntimeError('Hook reports did not confirm the specialist handoff and final article.')
        except Exception as exc:
            if mode == 'standard':
                raise
            try:
                raw = read_article()
            except (OSError, RuntimeError):
                pass
            if raw is None:
                raise
            error = f'{stage}: {exc}'
            decision = None
        sha = hashlib.sha256(raw).hexdigest()
        if quant:
            quant['matches_export'] = quant['sha256'] == sha
        if output.exists() and not overwrite:
            raise FileExistsError(f'Output appeared during writing: {output}')
        output.write_bytes(raw)
        return {'mode': mode, 'quant_review': quant, 'error': error, 'output': str(output), 'sha256': sha, 'review_verdict': decision.get('verdict') if decision else 'UNCONFIRMED',
                'review_reasons': decision.get('reasons', []) if decision else [error or 'No matching final review report was found.'],
                'review_findings': decision.get('findings', []) if decision else [],
                'sources': sources,
                'review_scope_note': ('The hook confirms access to the primary source; access to each additional source is not independently enforced.' if extra else '')}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', nargs='+', help='Public paper URLs; the first is the primary source')
    parser.add_argument('--output', required=True, help='Markdown output path outside the reusable workspace')
    parser.add_argument('--mode', choices=['standard', 'quant'], default='standard')
    parser.add_argument('--audience')
    parser.add_argument('--brief')
    parser.add_argument('--model', default='gpt-6.2-sol')
    parser.add_argument('--overwrite', action='store_true')
    args = parser.parse_args()
    try:
        result = run(args.source, args.output, args.audience, args.brief, args.model, args.overwrite, args.mode)
    except Exception as exc:
        print(f'Blog run failed: {exc}', file=sys.stderr)
        return 1
    print(json.dumps(result))
    return 1 if result['error'] else 0


if __name__ == '__main__':
    sys.exit(main())
