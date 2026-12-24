"""Strict structured output contracts. Keep them small enough for Codex structured output."""

import json
from pathlib import Path

from jsonschema import Draft202012Validator as Validator

HERE = Path(__file__).resolve().parent
CONFIG = json.loads((HERE / "policy.json").read_text(encoding="utf-8-sig"))
IDS = CONFIG["criteria"]
GATES = CONFIG["gates"]
MATH = [k for k in IDS if k.startswith("M")]
PROSE = [k for k in IDS if k not in MATH]
INTEGRITY = [k for k in GATES if k != "G6"]
TOPICS = "object question motivation baseline gap contribution result conditions limits examples mechanism takeaway".split()
STATUSES = ["PASS", "FAIL", "UNVERIFIED", "NOT_APPLICABLE"]
VERDICTS = [
    "PUBLISH",
    "MINOR_REVISION",
    "MAJOR_REVISION",
    "BLOCKED",
    "HUMAN_VERIFICATION_REQUIRED",
]


def obj(**fields):
    return dict(
        type="object",
        properties=fields,
        required=list(fields),
        additionalProperties=False,
    )


def array(item):
    return dict(type="array", items=item)


def choice(values):
    return dict(type="string", enum=list(values))


S = {"type": "string"}
N = {"type": "integer"}
LOC = obj(line=N, evidence=S)
SCORE = obj(score=dict(type="integer", enum=[-1, 0, 1, 2, 3, 4]), line=N, evidence=S)
GATE = obj(status=choice(STATUSES), evidence=S)
ISSUE = obj(
    priority=choice(["P0", "P1", "P2", "P3"]),
    criterion=choice(IDS),
    line=N,
    finding=S,
    impact=S,
    repair=S,
    category=choice(["draft", "existing_guidance", "general_gap", "verification"]),
)
CLAIM = obj(
    line=N,
    claim=S,
    assumptions=S,
    locator=S,
    verification=S,
    status=choice(["SUPPORTED", "CONTRADICTED", "INSUFFICIENT_EVIDENCE"]),
)
FIELDS = {
    "reader": dict(
        reconstruction=obj(
            **{
                t: obj(
                    status=choice(
                        ["explicit", "inferred", "unclear", "missing", "inapplicable"]
                    ),
                    line=N,
                    answer=S,
                )
                for t in TOPICS
            }
        ),
        hardest=LOC,
        hook=LOC,
    ),
    "editor": dict(hardest=LOC, preserve=LOC, optional_depth=S, tone=S),
    "source": dict(
        source_access={"type": "boolean"},
        sources=array(obj(url=S, locator=S, support=S)),
        reference_answer=S,
        broadest=CLAIM,
        claims=array(CLAIM),
        checks=array(obj(id=S, status=choice(STATUSES[:3]), evidence=S)),
    ),
    "adjudicator": dict(
        reconciliation=S,
        summary=S,
        preserve=LOC,
        lessons=array(S),
        unresolved_source_conflict={"type": "boolean"},
        dispositions=array(obj(id=S, action=choice(["retain", "dismiss"]), reason=S)),
    ),
}


def schema(role):
    source = role == "source"
    return obj(
        **FIELDS[role],
        ratings=obj(**{k: SCORE for k in (MATH if source else PROSE)}),
        gates=obj(**{k: GATE for k in (INTEGRITY if source else ["G6"])}),
        findings=array(ISSUE),
        limitations=array(S),
    )


def validate(role, data, lines, expected):
    Validator(schema(role)).validate(data)

    def visit(node):
        if isinstance(node, dict):
            if "line" in node and node["line"] not in lines:
                raise ValueError(f"invalid evidence line {node['line']}")
            for value in node.values():
                visit(value)
        elif isinstance(node, list):
            for value in node:
                visit(value)
        elif isinstance(node, str) and not node.strip():
            raise ValueError("blank evidence or field")

    visit(data)
    field = {"source": "checks", "adjudicator": "dispositions"}.get(role)
    if field and sorted(row["id"] for row in data[field]) != sorted(expected):
        raise ValueError(f"wrong {field} IDs")
    if (
        role == "source"
        and data["source_access"]
        and (not data["sources"] or not data["claims"])
    ):
        raise ValueError("missing primary evidence or claim ledger")
    for key in ("G1", "G2", "G3", "G6", "G7"):
        if data["gates"].get(key, {}).get("status") == "NOT_APPLICABLE":
            raise ValueError(f"{key} cannot be inapplicable")
    if any(
        data["ratings"][k]["score"] < 0
        for k in data["ratings"]
        if k not in {"E3", "E2", "M4"}
    ):
        raise ValueError("required criterion omitted")
    return data


def decision_schema():
    num = {"type": "number"}
    report = obj(
        run_id=S,
        session=S,
        round=N,
        sha256={"type": "string", "pattern": "^[0-9a-f]{64}$"},
        draft=S,
        source=S,
        audience=S,
        brief=S,
        verdict=choice(VERDICTS),
        scores=obj(M=num, E=num, R=num, total=num),
        gates=obj(**{k: choice(STATUSES) for k in GATES}),
        ratings=obj(**{k: {"$ref": "#/$defs/rating"} for k in IDS}),
        reasons=array(S),
        summary=S,
        preserve=LOC,
        findings=array(ISSUE),
        limitations=array(S),
    )
    report["required"].remove("brief")
    report["$defs"] = {"rating": SCORE}
    error_keys = "run_id session round sha256 draft source audience brief verdict reasons findings limitations".split()
    err = obj(**{k: report["properties"][k] for k in error_keys})
    err["required"].remove("brief")
    err["properties"]["verdict"] = {"const": "HUMAN_VERIFICATION_REQUIRED"}
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$defs": report.pop("$defs"),
        "oneOf": [report, err],
    }


if __name__ == "__main__":
    for role in FIELDS:
        Validator.check_schema(schema(role))
    final = decision_schema()
    Validator.check_schema(final)
    (HERE.parent / "review_schema.json").write_text(
        json.dumps(final, indent=2) + "\n", encoding="utf-8"
    )
