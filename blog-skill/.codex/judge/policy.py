"""Only deterministic code decides totals and publication gates."""

from fractions import Fraction

from .contracts import CONFIG, GATES, IDS


def decide(reports):
    src = reports["source"]
    adj = reports["adjudicator"]
    ratings = {**src["ratings"], **adj["ratings"]}
    weights = CONFIG["weights"]
    totals = {"M": 40, "E": 30, "R": 30}
    if set(weights) != set(IDS) or any(w <= 0 for w in weights.values()):
        raise ValueError("invalid rubric weights")
    scores = {}
    for prefix, budget in totals.items():
        all_keys = [k for k in weights if k.startswith(prefix)]
        if sum(weights[k] for k in all_keys) != budget:
            raise ValueError("dimension budget mismatch")
        applied = [k for k in all_keys if ratings[k]["score"] >= 0]
        possible = sum(weights[k] for k in applied)
        if not possible:
            raise ValueError("empty dimension")
        scores[prefix] = Fraction(
            budget * sum(weights[k] * ratings[k]["score"] for k in applied),
            4 * possible,
        )
    total = sum(scores.values())
    gates = {k: v["status"] for k, v in {**src["gates"], **adj["gates"]}.items()}
    reasons = []
    blocked = uncertain = False
    for key, status in gates.items():
        if status in {"FAIL", "UNVERIFIED"}:
            evidence = (adj if key == "G6" else src)["gates"][key]["evidence"]
            reasons.append(f"{key} {status}: {GATES[key]}. {evidence}")
        blocked |= status == "FAIL" and key != "G6"
        uncertain |= status == "UNVERIFIED"
    if not src["source_access"] or not src["primary_verified"]:
        uncertain = True
        reasons.append(
            "Primary text access was not confirmed by both the reviewer and CLI trace."
        )
    if adj["unresolved_source_conflict"]:
        uncertain = True
        reasons.append("Unresolved source conflict.")
    for claim in [src["broadest"], *src["claims"]]:
        if claim["status"] != "SUPPORTED":
            reasons.append(f"Line {claim['line']} {claim['status']}: {claim['claim']}")
            blocked |= claim["status"] == "CONTRADICTED"
            uncertain |= claim["status"] == "INSUFFICIENT_EVIDENCE"
    for check in src["checks"]:
        if check["status"] != "PASS":
            reasons.append("Independent source check " + check["status"])
            blocked |= check["status"] == "FAIL" and not check["id"].endswith(
                ".central_object"
            )
            uncertain |= check["status"] == "UNVERIFIED"
    actions = {x["id"]: x["action"] for x in adj["dispositions"]}
    findings = list(adj["findings"])
    for role in ("reader", "editor", "source"):
        for i, item in enumerate(reports[role]["findings"], 1):
            # The adjudicator cannot erase mathematical blockers or required source corrections.
            if actions[f"{role}.{i}"] == "retain" or (
                role == "source" and item["priority"] in ("P0", "P1")
            ):
                if item not in findings:
                    findings.append(item)
    findings.sort(key=lambda x: (x["priority"], x["line"]))
    priorities = {x["priority"] for x in findings}
    low = [k for k, r in ratings.items() if 0 <= r["score"] <= 2]
    t = CONFIG["thresholds"]
    if low:
        reasons.append("Criteria with material gaps: " + ", ".join(low))
    if blocked or "P0" in priorities:
        verdict = "BLOCKED"
    elif uncertain:
        verdict = "HUMAN_VERIFICATION_REQUIRED"
    elif (
        gates["G6"] == "FAIL"
        or any(c["status"] == "FAIL" for c in src["checks"])
        or total < t["minor"]
        or "P1" in priorities
        or any(ratings[k]["score"] <= 1 for k in low)
    ):
        verdict = "MAJOR_REVISION"
    elif (
        total < t["publish"]
        or low
        or "P2" in priorities
        or any(
            scores[k] * 100 < totals[k] * t["dimension_floor_percent"] for k in totals
        )
    ):
        verdict = "MINOR_REVISION"
    else:
        verdict = "PUBLISH"
    if total < t["publish"]:
        reasons.append(
            f"Weighted score {float(total):.2f} below publication threshold {t['publish']}."
        )
    for k in totals:
        if scores[k] * 100 < totals[k] * t["dimension_floor_percent"]:
            reasons.append(
                f"{k} below the {t['dimension_floor_percent']}% dimension floor."
            )
    if not reasons and verdict != "PUBLISH":
        reasons.append("Required editorial corrections remain.")
    return dict(
        verdict=verdict,
        scores={
            **{k: round(float(v), 2) for k, v in scores.items()},
            "total": round(float(total), 2),
        },
        gates=gates,
        ratings=ratings,
        reasons=reasons,
        summary=adj["summary"],
        preserve=adj["preserve"],
        findings=findings,
        limitations=list(
            dict.fromkeys(s for x in reports.values() for s in x["limitations"])
        ),
    )
