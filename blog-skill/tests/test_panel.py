"""Offline regression suite. No network, real sessions or real article changes."""

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".codex"))
import review_hook as hook
from judge.contracts import (
    GATES,
    MATH,
    PROSE,
    TOPICS,
    Validator,
    decision_schema,
    schema,
    validate,
)
from judge.policy import decide
from judge.review import CONFIG, narratives, payload, regressions, run, url_key

BASE = Path(__file__).resolve().parents[1]
URL = "https://example.org/paper"
SPEC = {
    "draft": "article.md",
    "source": URL,
    "audience": "A graduate reading for pleasure",
}
LOC = {"line": 1, "evidence": "The main result has a clear scope."}


def issue(priority):
    return dict(
        line=1,
        priority=priority,
        criterion="M2",
        finding="Missing condition",
        impact="Scope changes",
        repair="Restore condition",
        category="draft",
    )


def response(role):
    source = role == "source"
    result = dict(
        ratings={i: dict(**LOC, score=4) for i in (MATH if source else PROSE)},
        gates={
            g: dict(status="PASS", evidence="Evidence")
            for g in GATES
            if (g != "G6") == source
        },
        findings=[],
        limitations=[],
    )
    if role == "source":
        claim = dict(
            claim="Claim",
            assumptions="Conditions",
            line=1,
            verification="Proof",
            locator="p.1",
            status="SUPPORTED",
        )
        result.update(
            source_access=True,
            reference_answer="Source facts",
            sources=[dict(url=URL, locator="p.1", support="Claim")],
            broadest=claim,
            claims=[claim.copy()],
            checks=[],
        )
    elif role == "reader":
        result.update(
            reconstruction={
                x: dict(line=1, status="explicit", answer="Recovered") for x in TOPICS
            },
            hardest=LOC,
            hook=LOC,
        )
    elif role == "editor":
        result.update(
            hardest=LOC, preserve=LOC, optional_depth="Independent", tone="Mature"
        )
    else:
        result.update(
            preserve=LOC,
            reconciliation="Agreed",
            summary="Summary",
            lessons=[],
            unresolved_source_conflict=False,
            dispositions=[],
        )
    return result


def fake(role, *args):
    return response(role), {"opened": [URL] if role == "source" else []}


def good(*args):
    return run(*args, invoke=fake)


class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.r = good("# Draft", SPEC, lambda *a: None)
        self.src = self.r["source"]
        self.adj = self.r["adjudicator"]

    def status(self):
        return decide(self.r)["verdict"]

    def test_publish_and_optional_preferences(self):
        self.assertEqual(self.status(), "PUBLISH")
        self.adj["findings"] = [issue("P3")]
        self.assertEqual(self.status(), "PUBLISH")

    def test_integrity_gates_override_score(self):
        for key in self.src["gates"]:
            self.src["gates"][key]["status"] = "FAIL"
            self.assertEqual(self.status(), "BLOCKED")
            self.src["gates"][key]["status"] = "PASS"
        self.assertEqual(decide(self.r)["scores"]["total"], 100)

    def test_unconfirmed_and_conflicts(self):
        self.src["primary_verified"] = False
        self.assertEqual(self.status(), "HUMAN_VERIFICATION_REQUIRED")
        self.src["primary_verified"] = True
        self.adj["unresolved_source_conflict"] = True
        self.assertEqual(self.status(), "HUMAN_VERIFICATION_REQUIRED")

    def test_contradiction_even_if_gates_pass(self):
        self.src["broadest"]["status"] = "CONTRADICTED"
        self.assertEqual(self.status(), "BLOCKED")

    def test_regression_and_comprehension(self):
        self.src["checks"] = [dict(id="x.scope", status="FAIL")]
        self.assertEqual(self.status(), "BLOCKED")
        self.src["checks"][0].update(id="x.central_object")
        self.assertEqual(self.status(), "MAJOR_REVISION")
        self.src["checks"] = []
        self.adj["gates"]["G6"]["status"] = "FAIL"
        self.assertEqual(self.status(), "MAJOR_REVISION")

    def test_dismissed_source_issue_locked(self):
        self.src["findings"] = [issue("P1")]
        self.adj["dispositions"] = [
            dict(id="source.1", action="dismiss", reason="test")
        ]
        self.assertEqual(self.status(), "MAJOR_REVISION")

    def test_scores_and_revision_thresholds(self):
        self.adj["ratings"]["E3"]["score"] = -1
        self.assertEqual(decide(self.r)["scores"]["E"], 30)
        self.adj["ratings"]["R2"]["score"] = 2
        self.assertEqual(decide(self.r)["scores"]["R"], 26.5)
        self.assertEqual(self.status(), "MINOR_REVISION")
        self.adj["ratings"]["R2"]["score"] = 1
        self.assertEqual(self.status(), "MAJOR_REVISION")

    def test_schema_and_locators(self):
        self.assertEqual(
            hook.load(BASE / ".codex/review_schema.json"), decision_schema()
        )
        for role in self.r:
            Validator.check_schema(schema(role))
        for key, value in (("score", 7), ("line", 14), ("evidence", " ")):
            item = response("reader")
            item["ratings"]["R3"][key] = value
            with self.assertRaises(Exception):
                validate("reader", item, {1}, [])
        with self.assertRaises(ValueError):
            validate("source", response("source"), {1}, ["missing"])

    def test_reader_inputs(self):
        full, main = narratives(
            "First\n<details open>HIDDEN<details>nested</details>\n</details>\nLast\n<!-- optional -->OTHER<!-- end-optional -->"
        )
        fixtures = {"test": {"ids": ["case"], "evidence": "SECRET"}}
        self.assertEqual(main, {1: "First", 4: "Last"})
        for role in ("reader", "editor"):
            p, _ = payload(
                role,
                main if role == "reader" else full,
                SPEC,
                fixtures,
                {"source": "private-answer"},
            )
            self.assertNotIn("SECRET", p)
            self.assertNotIn("private-answer", p)
            self.assertNotIn(URL, p)
            self.assertEqual("HIDDEN" in p, role == "editor")
        self.assertIn("SECRET", payload("source", full, SPEC, fixtures, {})[0])
        self.assertRaises(ValueError, narratives, "a\n<details>oops")
        self.assertEqual(
            url_key("https://arxiv.org/pdf/1203.4691.pdf#page=2"),
            url_key("https://arxiv.org/abs/1203.4691"),
        )

    def test_regression_matches_additional_source(self):
        checks = regressions(URL, 'Additional source URLs: https://arxiv.org/pdf/1203.4691')
        self.assertIn('brownian', checks)


class HookTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.state = root / ".article-review"
        self.private = root / "test-private"
        change = patch.multiple(hook, ROOT=root, STATE=self.state, PRIVATE=self.private)
        change.start()
        self.addCleanup(change.stop)
        self.file = root / "article.md"
        self.file.write_text("Article")
        hook.write(root / ".codex/review_schema.json", decision_schema())
        self.event = dict(
            session_id="test",
            last_assistant_message="<!-- ARTICLE_REVIEW " + json.dumps(SPEC) + " -->",
        )

    def latest(self):
        result = hook.load(self.state / "report-test.json")
        Validator(decision_schema()).validate(result)
        return result

    def revise(self, *args):
        result = good(*args)
        result["adjudicator"]["findings"] = [issue("P2")]
        return result

    def test_opt_in_only(self):
        self.assertEqual(hook.hook({"session_id": "test"}), {})
        self.assertFalse(self.state.exists())
        for draft in ("../escape.md", ".codex/review_schema.json"):
            with self.assertRaises((ValueError, OSError)):
                hook.normalize(dict(SPEC, draft=draft), "default")

    def test_revision_preserves_both(self):
        self.assertEqual(hook.hook(self.event, self.revise)["decision"], "block")
        self.assertEqual(self.latest()["verdict"], "MINOR_REVISION")
        self.file.write_text("Revised")
        reply = hook.hook(dict(session_id="test", stop_hook_active=True), good)
        self.assertIn("PUBLISH", reply["systemMessage"])
        self.assertEqual(self.latest()["round"], 2)
        self.assertEqual(len(list(self.private.rglob("draft.md"))), 2)
        self.assertEqual(len(list(self.state.rglob("decision.json"))), 0)
        self.assertEqual(len(list((self.state / "history/test").glob("*.json"))), 2)
        self.assertFalse((self.state / "request-test.json").exists())

    def test_revision_cap(self):
        for i in range(CONFIG["max_revisions"] + 1):
            self.file.write_text("draft " + str(i))
            out = hook.hook(dict(self.event, stop_hook_active=i > 0), self.revise)
            self.assertEqual("decision" in out, i < CONFIG["max_revisions"])
        self.assertIn("limit", out["systemMessage"])

    def test_cannot_remove_regression_by_switching_sources(self):
        hook.hook(self.event, self.revise)
        other = dict(SPEC, source="https://example.org/other")
        message = "<!-- ARTICLE_REVIEW " + json.dumps(other) + " -->"
        with self.assertRaisesRegex(ValueError, "changed"):
            hook.hook(
                dict(self.event, stop_hook_active=True, last_assistant_message=message),
                good,
            )

    def test_missing_matching_fixture_fails_closed(self):
        fixture = {
            "id": "test",
            "match": "https://example.org/paper",
            "path": str(self.private / "absent"),
            "checks": ["scope"],
        }
        with patch.dict(CONFIG, regressions=[fixture]):
            reply = hook.hook(self.event, good)
        self.assertEqual(reply["decision"], "block")
        self.assertEqual(self.latest()["verdict"], "HUMAN_VERIFICATION_REQUIRED")

    def test_unchanged_stops(self):
        hook.hook(self.event, self.revise)
        out = hook.hook(dict(self.event, stop_hook_active=True), self.revise)
        self.assertIn("Unchanged", out["systemMessage"])

    def test_source_failure_and_stale_bytes(self):
        def stale(*args):
            reports = good(*args)
            self.file.write_text("changed")
            return reports

        def lost(*args):
            raise TimeoutError("network failure")

        for runner in [lost, stale]:
            self.assertEqual(hook.hook(self.event, runner)["decision"], "block")
            self.assertEqual(self.latest()["verdict"], "HUMAN_VERIFICATION_REQUIRED")
