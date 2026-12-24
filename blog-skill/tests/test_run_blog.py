import hashlib
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import run_blog


class DisposableRunTests(unittest.TestCase):
    def test_two_requests_use_fresh_workspaces_and_remove_state(self):
        with tempfile.TemporaryDirectory() as root:
            root = Path(root)
            home = root / 'home'
            home.mkdir()
            (home / 'auth.json').write_text('{}', encoding='utf8')
            seen = []

            def fake_run(args, **kw):
                workspace = Path(kw['cwd'])
                env = kw['env']
                if '--trust' in args:
                    self.assertFalse((workspace / 'blog.md').exists())
                    self.assertFalse((workspace / '.article-review').exists())
                    self.assertNotEqual(Path(env['CODEX_HOME']), home)
                    seen.append((workspace, Path(env['CODEX_HOME']), Path(env['ARTICLE_REVIEW_PRIVATE_ROOT'])))
                else:
                    draft = workspace / 'blog.md'
                    draft.write_text('Fresh article', encoding='utf8')
                    state = workspace / '.article-review'
                    state.mkdir()
                    (state / 'report-example.json').write_text(json.dumps({
                        'sha256': hashlib.sha256(draft.read_bytes()).hexdigest(),
                        'source': 'https://example.org/paper', 'draft': 'blog.md',
                        'round': 1, 'verdict': 'PUBLISH', 'reasons': []
                    }), encoding='utf8')
                    Path(env['ARTICLE_REVIEW_PRIVATE_ROOT']).mkdir()
                    (Path(env['ARTICLE_REVIEW_PRIVATE_ROOT']) / 'secret').write_text('request state')
                return type('Completed', (), {'returncode': 0, 'stderr': b''})()

            with patch.dict(os.environ, {'CODEX_HOME': str(home)}), patch.object(run_blog, 'command', return_value=['codex']), patch.object(run_blog.subprocess, 'run', side_effect=fake_run):
                for n in range(2):
                    out = root / f'output-{n}.md'
                    result = run_blog.run('https://example.org/paper', out)
                    self.assertEqual(out.read_text(encoding='utf8'), 'Fresh article')
                    self.assertEqual(result['review_verdict'], 'PUBLISH')
            self.assertNotEqual(seen[0][0], seen[1][0])
            for paths in seen:
                for path in paths:
                    self.assertFalse(path.exists(), path)

    def test_export_must_not_be_inside_template(self):
        with self.assertRaisesRegex(ValueError, 'outside'):
            run_blog.run('https://example.org/paper', run_blog.TEMPLATE / 'blog.md')

    def test_multiple_sources_reach_writer_and_final_review(self):
        with tempfile.TemporaryDirectory() as root:
            root = Path(root)
            home = root / 'home'
            home.mkdir()
            (home / 'auth.json').write_text('{}', encoding='utf8')
            sources = ['https://example.org/one', 'https://example.org/two']

            def fake_run(args, **kw):
                workspace = Path(kw['cwd'])
                if '--trust' not in args:
                    prompt = kw['input'].decode('utf8')
                    for url in sources:
                        self.assertIn(url, prompt)
                    draft = workspace / 'blog.md'
                    draft.write_text('Synthesis', encoding='utf8')
                    state = workspace / '.article-review'
                    state.mkdir()
                    (state / 'report-example.json').write_text(json.dumps({
                        'sha256': hashlib.sha256(draft.read_bytes()).hexdigest(),
                        'source': sources[0], 'brief': 'Additional source URLs: ' + sources[1],
                        'draft': 'blog.md', 'round': 1, 'verdict': 'PUBLISH', 'reasons': []
                    }), encoding='utf8')
                return type('Completed', (), {'returncode': 0, 'stderr': b''})()

            with patch.dict(os.environ, {'CODEX_HOME': str(home)}), patch.object(run_blog, 'command', return_value=['codex']), patch.object(run_blog.subprocess, 'run', side_effect=fake_run):
                result = run_blog.run(sources, root / 'out.md')
            self.assertEqual(result['sources'], sources)
            self.assertEqual(result['review_verdict'], 'PUBLISH')
            self.assertIn('not independently enforced', result['review_scope_note'])


if __name__ == '__main__':
    unittest.main()
