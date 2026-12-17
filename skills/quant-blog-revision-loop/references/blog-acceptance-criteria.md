# Acceptance Criteria — Quant/Systematic-Research Blog Posts

Companion to `llm-judge-quant-blog.md` (17-criterion, two-pass rubric:
Pass 1 = Rigor & Substance, #1–10; Pass 2 = Craft & Readability, #11–17).
Run the full rubric first, then apply these gates to the results.

Severity gates take priority over score averages — a high average with one
Critical issue is still not ready. Work through the checks in order; a
failure at any stage ends the check there.

---

## 1. Hard Gates

Any single failure below means **not ready**, regardless of every other score.

| Gate | Requirement |
|---|---|
| Critical issues | Zero, from either pass |
| Term inventory | No item marked "assumed known" (Step 0) is load-bearing for the thesis — tangential jargon may go unexplained, anything the argument depends on may not |
| Rigor floor | #3 (objective honesty), #4 (conditionality), #6 (statistical integrity), and #10 (authorial contribution & claim provenance) each score **≥ 3** |

These four criteria are gated individually, not by average, because a low
score on any one of them means a reader could walk away and act on a
mismatched objective, an unacknowledged leak, or a claim stretched past
what its source supports — a different order of failure than "the prose
is a bit dense."

---

## 2. Score Bar

Applies only once the hard gates above have passed.

| Pass | Requirement |
|---|---|
| Pass 1 (Rigor) | Average **≥ 3.5**, no single criterion below 3 |
| Pass 2 (Craft) | Average **≥ 3.0**, with #11 (opening hook) and #14 (structure/momentum) each **≥ 3** |

#11 and #14 are called out specifically because they gate whether a reader
gets far enough into the piece to reach whatever else is good about it —
a low score on either one undermines the rest of the score bar regardless
of how strong the content is.

---

## 3. Major-Issue Budget

- **≤ 1 Major issue total**, across both passes combined.
- Collapse issues only when they have the same root cause and one concrete
  edit resolves every cited occurrence; retain the original issue IDs and
  locators beneath the merged issue.

---

## 4. Non-Numeric Gate

**Synthesis item 4 (rigor/craft tension) must come back clean or resolved.**

A piece can pass every score threshold above and still have a passage
that's rigorous but unreadable, or fluent but quietly glossing over a real
objective mismatch or leakage risk. Score averaging hides exactly this
failure mode — that's the reason the two passes are kept separate in the
first place. Treat an unresolved flag here as a hold even if nothing else
tripped.

---

## 5. Verdict

| Verdict | Condition |
|---|---|
| **Meets editorial rubric** | All hard gates pass, score bar met, ≤ 1 Major issue, no unresolved rigor/craft tension |
| **Needs revision** | Hard gates pass, but score bar or Major-issue budget is missed |
| **Not ready** | Any Critical issue, or a hard-gate criterion (#3 / #4 / #6 / #10) scores below 3 |

---

## Notes on Scope

- **#16 (headline & framing) and #17 (ending/payoff) are capped at Major
  severity.** A weak title or a recap-only ending never counts as
  Critical on its own — neither invalidates the argument the way an
  unacknowledged objective mismatch or unaddressed leakage risk does.
- **Quote usage is never scored** and never factors into any gate here —
  see the rubric's note under Pass 2.
- These gates assume the rubric's own evidence discipline (quotes/
  paraphrases required only for scores ≤ 2) has been followed — a
  "not ready" verdict should always be traceable to a specific cited
  passage, not just a low number.
