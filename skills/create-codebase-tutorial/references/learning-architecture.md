# Learning architecture patterns

Use only the patterns needed for the requested deliverable.

## Table of contents

1. Beginner orientation
2. Hands-on tutorial
3. Interactive codebase guide
4. Learning notebook
5. Expert presentation
6. Exercise ladder

## Beginner orientation

Recommended order:

1. What problem does this system solve?
2. What is the learner expected to know?
3. What does the system explicitly not do?
4. What is the one-sentence runtime model?
5. What is the smallest deterministic first run?
6. Where are outputs and traces?
7. What should the learner read next?

Keep domain terms beside concrete examples. Introduce no more vocabulary than the first run needs.

## Hands-on tutorial

Organize around one stable example:

```text
prepare input
→ validate
→ construct domain object
→ invoke core decision
→ inspect intermediate state
→ evaluate or admit output
→ inspect persisted evidence
```

For each step, use this compact block:

```markdown
### Step: <action>

Why:
<one sentence describing the learning and runtime purpose>

Inputs and prerequisites:
<required files, state, credentials, and assumptions>

Run:
<command or cell>

Expect:
<shape, fields, or key values>

Interpret:
<what the output means and what it does not prove>

Failure and recovery:
<most likely failure, evidence to inspect, and recovery action>

Next:
<consumer or next state>
```

This is the canonical hands-on step schema. Reuse its field names in guides, notebooks, and generated templates.

## Interactive codebase guide

Recommended sections:

1. Hero with audience and mental model.
2. Legend for core logic, design choice, guardrail, plumbing, and mixed boundary.
3. Selectable runtime pipeline.
4. File ownership map.
5. One interactive mechanism lab.
6. Filterable extension recipes.
7. First-hour code-reading path.
8. Coupled-contract test matrix.
9. Contribution definition of done.

Keep a selectable stage inspector to four fields:

- methodology or domain concept;
- owning code;
- why it exists;
- consequences of changing it.

## Learning notebook

Prefer many small, inspectable cells to one opaque orchestration cell.

Recommended stage shape:

```text
markdown: question and purpose
code: construct or invoke one stage
output: real evidence
markdown/code: interpret evidence and prepare next input
```

For model-driven systems, repeat:

```text
prompt_i → response_i → parsing/validation_i → notes_i → next input
```

Show the production entry point and the expanded teaching path. When possible, assert that displayed inputs match production-boundary inputs.

## Expert presentation

Use one technical claim per slide. Cover:

- formal objective;
- state and action semantics;
- selection or routing;
- generation or transformation;
- evaluation;
- feedback and persistence;
- quality gates;
- experimental protocol;
- ablations and sensitivity;
- threats to validity;
- implementation boundaries.

Favor equations, exact thresholds, diagrams, and evidence over introductory prose. Keep speaker-level context out of dense cards.

## Exercise ladder

Create exercises in increasing independence:

1. Locate: find the owner of a behavior.
2. Predict: state what a trace or test will show.
3. Configure: change a reversible exposed parameter.
4. Extend: add one primitive behind the existing contract.
5. Compare: run a controlled before/after experiment.
6. Diagnose: explain a rejected or failed path from evidence.
7. Design: propose a methodology change and enumerate its blast radius.
8. Contribute: implement, test, document, and produce provenance.

Each exercise must have observable completion criteria. Avoid answers that can be copied from the preceding paragraph.
