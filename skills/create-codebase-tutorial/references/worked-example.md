# Worked mini-example: TaskForge

Use this fictional repository example to see the required level of specificity. Replace every symbol and output with evidence from the target repository.

## Runtime mental model

```text
tasks.csv
→ load_tasks() validates rows
→ TaskBatch holds domain state
→ Scheduler.plan() assigns workers
→ score_plan() measures latency and balance
→ PlanRepository.accept() applies the quality gate
→ save_run() writes plan.json and trace.jsonl
```

Composition root: `scripts/run_scheduler.py:main()`.

| Stage | Owner | Classification | Evidence |
|---|---|---|---|
| CSV loading | `taskforge/data.py:load_tasks()` | Validation guardrail | `tests/test_data.py::test_duplicate_task_ids_rejected` |
| Worker assignment | `taskforge/scheduler.py:Scheduler.plan()` | Core algorithm | Trace event `scheduler.assignment_created` |
| Score weights | `taskforge/scoring.py:SCORE_WEIGHTS` | Design choice | `tests/test_scoring.py::test_weighted_score` |
| JSONL writing | `taskforge/persistence.py:RunWriter` | Plumbing | `tests/test_persistence.py` |

Representative trace:

```json
{"sequence":1,"event":"data.batch_validated","task_count":5}
{"sequence":2,"event":"scheduler.assignment_created","task_id":"T-003","worker":"W-2"}
{"sequence":8,"event":"plan.scored","latency":0.82,"balance":0.76,"overall":0.79}
```

The tutorial should explain which event fields become inputs to the next stage, not merely display the trace.

## Filled hands-on step

### Step: Run one deterministic scheduling plan

Why:
Show how validated tasks become assignments and where the evidence is saved.

Inputs and prerequisites:
Python environment installed; `examples/five_tasks.csv`; no credentials or network access.

Run:

```powershell
python scripts/run_scheduler.py --data examples/five_tasks.csv --seed 7
```

Expect:
Exit code `0`; summary `5 tasks → 2 workers`; new `runs/<id>/plan.json` and `trace.jsonl`; first trace event `data.batch_validated`.

Interpret:
The command proves the control path and deterministic fixture work. It does not prove that the scheduling objective is optimal for production workloads.

Failure and recovery:
If `duplicate task id` appears, inspect the CSV `task_id` column, remove or rename the duplicate, and rerun. Do not weaken `load_tasks()` validation.

Next:
`Scheduler.plan()` consumes the validated `TaskBatch`; inspect `scheduler.assignment_created` events before reading the final score.

## Filled extension recipe

Intent:
Give deadline misses twice the current penalty.

Primary owning symbols:
`taskforge/scoring.py:SCORE_WEIGHTS` and `score_plan()`.

Classification:
Design choice; changes the optimization objective.

Smallest coherent edit:
Change `deadline_miss` from `0.30` to `0.60` and renormalize all weights.

Coupled contracts:
`tests/test_scoring.py`, CLI score labels, persisted `scoring_policy`, comparison documentation, and any acceptance threshold calibrated to the old score.

Tests:
Add a fixture where two plans trade balance for deadline performance; assert that the preferred plan changes only under the new policy.

Evidence:
Save before/after traces with the same data and seed. Record both component scores and the final weighted score.

Comparability warning:
Runs using different scoring-policy versions must not be ranked together without normalization.

## Filled core rubric

| Category | Score | Evidence |
|---|---:|---|
| First-run usability | 2 | Clean execution reproduced the documented output and recovery |
| Runtime mental model | 2 | Every edge confirmed from `main()` calls and trace events |
| Evidence fidelity | 2 | Claims link to current symbols, tests, and fresh artifacts |
| Plumbing/core classification | 2 | Four responsibilities classified with semantic justification |
| Hands-on trace | 2 | One batch remains identifiable through validation, assignment, scoring, and persistence |
| Extension guidance | 2 | Recipe includes owner, blast radius, tests, evidence, and comparability |
| Exercise progression | 1 | Locate and configure exercises exist; independent diagnosis is still missing |
| Failure-path coverage | 1 | Duplicate-ID rejection is taught; persistence failure is not |
| Accessibility and interaction | 2 | Markdown headings, tables, links, and reading order pass static checks; no interactive supplement applies |
| Safety and epistemic honesty | 2 | Local side effects and the limits of fixture success are explicit |

Core result: `18/20`, with no mandatory category at zero. The two scores of `1` become concrete revision targets rather than hidden caveats.
