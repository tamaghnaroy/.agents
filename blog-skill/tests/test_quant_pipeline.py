import hashlib
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import run_blog


class QuantPipeline(unittest.TestCase):
    def simulate(self, status='READY', *, edit=False, stale=False, crash=False):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            (home / 'auth.json').write_text('{}')
            urls = ['https://example.org/one', 'https://example.org/two']
            stages = []
            workspaces = []

            def simulate_codex(args, **kw):
                ok = SimpleNamespace(returncode=0)
                if '--trust' in args:
                    return ok
                workspace = Path(kw['cwd'])
                workspaces.append(workspace)
                skills = workspace / '.agents' / 'skills'
                article = workspace / 'blog.md'
                prompt = kw['input'].decode()
                for field in [*urls, 'Beginners', 'Explain risk']:
                    self.assertIn(field, prompt)
                self.assertIn('--ephemeral', args)
                if '--output-schema' in args:
                    stages.append('specialist')
                    self.assertIn('--disable', args)
                    self.assertTrue((skills / run_blog.QUANT / 'references/blog-acceptance-criteria.md').exists())
                    self.assertFalse((skills / 'research-article').exists())
                    self.assertEqual(article.read_bytes(), b'raw')
                    if crash:
                        article.unlink()
                        return SimpleNamespace(returncode=1)
                    article.write_bytes(b'revised')
                    (workspace / 'quant-review.md').write_text('review record')
                    response = Path(args[args.index('--output-last-message') + 1])
                    response.write_text(json.dumps(dict(status=status, rubric='pass' if status == 'READY' else 'fail', summary='details')))
                elif '--disable' in args:
                    stages.append('draft')
                    self.assertFalse((skills / run_blog.QUANT).exists())
                    article.write_bytes(b'raw')
                else:
                    stages.append('hooks')
                    self.assertTrue((skills / 'research-article').exists())
                    self.assertFalse((skills / run_blog.QUANT).exists())
                    self.assertEqual(article.read_bytes(), b'revised')
                    spec = json.loads(prompt.split('<!-- ARTICLE_REVIEW ')[1].split(' -->')[0])
                    state = workspace / '.article-review'
                    history = state / 'history' / 'test'
                    history.mkdir(parents=True)
                    first = hashlib.sha256(b'raw' if stale else b'revised').hexdigest()
                    (history / 'first.json').write_text(json.dumps(dict(spec, round=1, sha256=first)))
                    if edit:
                        article.write_bytes(b'edited')
                    final = hashlib.sha256(article.read_bytes()).hexdigest()
                    (state / 'report-test.json').write_text(json.dumps(dict(spec, round=2 if edit else 1, sha256=final, verdict='PUBLISH')))
                return ok

            out = home / 'out.md'
            with patch.dict(os.environ, CODEX_HOME=str(home)), patch.object(run_blog, 'command', return_value=['codex']), patch.object(run_blog.subprocess, 'run', side_effect=simulate_codex):
                result = run_blog.run(urls, out, 'Beginners', 'Explain risk', mode='quant')
            self.assertFalse(any(w.exists() for w in workspaces))
            self.assertFalse((home / 'skills').exists())
            self.assertEqual(stages, ['draft', 'specialist'] + (['hooks'] if status == 'READY' and not crash else []))
            self.assertEqual(out.read_bytes(), b'raw' if crash else b'edited' if edit else b'revised')
            return result

    def test_handoff(self):
        result = self.simulate()
        self.assertEqual(result['review_verdict'], 'PUBLISH')
        self.assertTrue(result['quant_review']['matches_export'])

    def test_hook_edits_are_distinguished(self):
        result = self.simulate(edit=True)
        self.assertEqual(result['review_verdict'], 'PUBLISH')
        self.assertFalse(result['quant_review']['matches_export'])

    def test_wrong_handoff_rejected(self):
        result = self.simulate(stale=True)
        self.assertEqual(result['review_verdict'], 'UNCONFIRMED')
        self.assertIn('handoff', result['error'])

    def test_hold_stops_before_hooks(self):
        for status in ['Verification blocked', 'Approval hold', 'Stalled', 'Needs revision']:
            result = self.simulate(status)
            self.assertIn(status, result['error'])
            self.assertEqual(result['review_verdict'], 'UNCONFIRMED')

    def test_crash_recovers_raw_draft(self):
        self.assertIn('code 1', self.simulate(crash=True)['error'])
