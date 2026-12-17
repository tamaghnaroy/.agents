---
name: create-codebase-tutorial
description: Create or overhaul interactive codebase tutorials, getting-started guides, runnable walkthroughs, learning notebooks, methodology-to-code maps, and beginner-to-contributor learning paths. Use when Codex must teach an unfamiliar repository; explain its runtime pipeline, CLI/UI surfaces, prompts, data flow, telemetry, or architecture; distinguish engineering plumbing and validation guardrails from core algorithms, product logic, or research choices; expose safe extension points; or help a beginner develop enough evidence-based understanding to modify the codebase independently.
---

# Create Codebase Tutorial

Build an evidence-backed learning system, not a decorative summary. Move the learner through:

1. orientation;
2. one runnable path;
3. inspection of real intermediate state;
4. explanation of ownership and design choices;
5. bounded modifications;
6. independent investigation.

## Establish the teaching contract

Infer the audience, desired artifact, and intended depth from the request and repository. Ask only when a missing choice would materially change the deliverable.

Choose the smallest useful set of outputs:

- **Beginner orientation:** conceptual vocabulary, first successful run, and safety boundaries.
- **Hands-on tutorial:** one realistic input carried through the actual runtime pipeline.
- **Interactive codebase guide:** architecture, ownership, plumbing/core distinctions, and extension recipes.
- **Learning notebook:** executable stages with visible inputs, outputs, and state transitions.
- **Expert presentation:** formal mechanisms, implementation boundaries, evidence, and limitations.

Do not force every repository into every format. When multiple outputs are requested, give them distinct jobs and cross-link them.

## Audit the repository before writing

Read code before drafting explanations.

1. Find repository instructions, existing documentation, runnable entry points, tests, example data, notebooks, UI routes, and generated artifacts.
2. Identify the composition root: the script, command, application factory, or dependency container that assembles the system.
3. Trace one representative execution end to end.
4. Record the actual owners of:
   - input validation and data contracts;
   - domain models and state;
   - core algorithms or product rules;
   - ranking, scoring, thresholds, and policy;
   - prompts, model calls, and response parsing;
   - persistence, retries, provider adapters, APIs, and UI;
   - observability, traces, logs, and artifacts;
   - tests that define behavior.
5. Compare code, tests, docs, and any referenced paper or specification. Label mismatches and missing capabilities; do not smooth them over.

Prefer symbol- and call-path inspection over broad prose searches. Cite concrete files, classes, functions, commands, and artifact names in the finished tutorial.

## Build the codebase mental model

Reduce the repository to one teachable runtime spine:

```text
input → validation → domain representation → core decision loop
      → evaluation/policy → accepted state/output → persistence/UI
```

Adapt the stages to the codebase. Each stage must answer:

- What enters?
- What leaves?
- Which file or symbol owns it?
- Why does it exist?
- What assumption or invariant does it enforce?
- Is it plumbing, guardrail, core logic, or a mixed boundary?
- What else changes if a learner edits it?

Do not teach directory structure as architecture. Teach runtime responsibility first, then use the directory tree as an index.

## Classify code by change meaning

Use these labels consistently:

- **Core algorithm or domain logic:** determines decisions, optimization, ranking, scoring, state transitions, or user-visible behavior.
- **Design or research choice:** selects an objective, metric, threshold, prompt, heuristic, model, backtest, portfolio rule, or experimental protocol.
- **Validation guardrail:** converts an assumption into an enforced contract and prevents invalid or incomparable evidence.
- **Engineering plumbing:** transports, serializes, retries, caches, renders, schedules, persists, or adapts providers without defining the intended decision.
- **Mixed boundary:** contains both mechanics and behavior; explain exactly where the line falls.

Classify by semantics, not filename. Vectorization can be plumbing while the operator it accelerates is a design choice. A CLI default can encode a methodology choice even when argument parsing is plumbing.

For every editable point, state its **blast radius**:

- local implementation only;
- prompts or schemas;
- tests and fixtures;
- exposed configuration;
- persisted artifacts and provenance;
- UI labels and documentation;
- comparability with earlier runs.

## Design the learning progression

Use a fading-scaffolding ladder:

### Stage 1 — Recognize

Introduce the problem, domain vocabulary, system boundary, and one-sentence mental model. State what the system does not do.

### Stage 2 — Run

Provide the shortest deterministic first run. Explain expected output, cost, credentials, local side effects, and where artifacts are written.

### Stage 3 — Trace

Follow one representative item through every material stage. Show real intermediate values, calls, prompts, events, or persisted records.

### Stage 4 — Explain

Map the trace to modules and responsibilities. Introduce invariants, feedback loops, scoring, state transitions, and failure paths.

### Stage 5 — Modify

Offer bounded exercises that alter one assumption at a time. For each exercise, name the edit point, coupled contracts, tests, expected evidence, and rollback.

### Stage 6 — Investigate

Give open-ended tasks whose answers require the learner to use code, tests, and traces rather than copy the tutorial.

### Stage 7 — Contribute

Explain the definition of done: implementation, tests, configuration, provenance, documentation, and validation all agree.

Each stage should remove some scaffolding. Do not call a tutorial “advanced” merely because it contains more text.

## Create a hands-on path

Use realistic repository data when available. Clearly label synthetic, fixture, stale, sampled, and live data.

Keep one example identity stable across the tutorial: the same request, formula, entity, job, transaction, or record should pass through the pipeline.

For every runnable step, use the canonical hands-on step schema in [learning-architecture.md](references/learning-architecture.md). Do not create a second schema with different field names.

Never short-circuit the educational path with a monolithic helper if the learner is meant to understand its internals. It is acceptable to show the production helper first, then expand it into visible stages while proving equivalence.

When the system uses an LLM:

- show the fully assembled prompt, not only a template;
- show provider-boundary input and raw response when available;
- show parsing, validation, rejection, correction, and fallback;
- show how the result changes the next algorithmic input;
- distinguish live, mock, cached, and heuristic paths;
- disclose cost and credential requirements without exposing secrets;
- preserve provenance for model, configuration, and fallback use.

Do not invent telemetry. If the requested explanation requires unavailable evidence, report the gap. Add minimal observability only when the user authorized implementation changes and the change is scoped, tested, and secret-safe.

## Create an interactive guide

Use interaction to reveal relationships, not as decoration. Favor:

- a selectable runtime pipeline with a detail inspector;
- filters for plumbing, guardrails, core logic, and extension points;
- prompt or configuration anatomy tabs;
- small scoring, ranking, or state-transition simulators;
- change recipes with blast radius and tests;
- progressive exercises and self-checks;
- code links to concrete symbols.

Require:

- semantic HTML and keyboard access;
- responsive layouts;
- reduced-motion support;
- no interaction that hides essential content permanently;
- dependency choices consistent with the existing documentation surface;
- source and local-link integrity.

Keep explanations usable without animation. Do not add a new frontend framework merely to produce a guide inside an otherwise static documentation tree.

For detailed output patterns, read [learning-architecture.md](references/learning-architecture.md).
For one compact, filled-in example spanning the mental model, hands-on step, extension recipe, and rubric, read [worked-example.md](references/worked-example.md).

## Teach safe extension

Create extension recipes for the repository’s real customization points. Typical examples include:

- prompts and model providers;
- operators, plugins, or domain primitives;
- ranking, scoring, and thresholds;
- backtests, evaluation methods, and test protocols;
- data fields, schemas, and validation;
- state machines and policies;
- downstream models or integrations.

Every recipe must contain:

1. intent;
2. primary owning symbols;
3. classification;
4. smallest coherent edit;
5. coupled files and contracts;
6. tests to add or run;
7. evidence that the change worked;
8. comparability or migration warning.

Explicitly distinguish:

- changing how the system runs;
- changing what the system optimizes;
- changing how success is measured;
- changing which results are accepted;
- changing how accepted results are ranked or displayed.

## Preserve epistemic honesty

Separate four kinds of statements:

- verified current behavior;
- documented intent;
- paper/specification methodology;
- recommended future improvement.

Never present a rendered UI as proof that a backend control exists. Never imply that a successful demo establishes production readiness, statistical validity, safety, or economic value.

Use warnings where they change learner behavior, including:

- destructive commands;
- external cost;
- secret handling;
- real versus synthetic data;
- leakage or invalid evaluation;
- irreversible state;
- live-system impact;
- evidence or compliance gates.

## Validate the learning system

Validate in proportion to the artifact:

- prove **first-run usability** by executing the shortest useful path and recording the command, prerequisites, expected key output, actual result, side effects, and recovery for the most likely failure;
- prove the **runtime mental model** by checking every edge in the tutorial’s runtime spine against current calls, imports, tests, or traces and naming the composition root;
- run every included command that is safe and local;
- execute notebook cells sequentially and clear stale outputs before claiming success;
- verify prompt or trace claims against actual captured evidence;
- check HTML/JavaScript syntax, unique IDs, internal links, and local targets;
- run focused tests for every behavior explained;
- check responsive containment, keyboard behavior, focus visibility, reduced motion, and narrow/wide layouts with browser QA when it is available or required by the applicable web skill;
- when browser QA is unavailable, inspect semantic controls, source/tab order, visible-focus styles, reduced-motion rules, narrow-layout CSS, and hover/animation dependencies; record these as static checks and explicitly state that runtime layout and keyboard behavior remain unverified;
- verify code references still point to current symbols;
- ensure no secrets, machine-specific credentials, or fabricated outputs appear.

Use [verification-rubric.md](references/verification-rubric.md) for the final review. Produce evidence for every scored core category, apply the supplements for each delivered artifact type, and require non-zero evidence for first-run usability, runtime mental model, evidence fidelity, and safety.

## Avoid common failure modes

- Do not start from the README and paraphrase it.
- Do not list directories without explaining runtime ownership.
- Do not call all infrastructure plumbing or all formulas core logic.
- Do not bury the first successful run behind theory.
- Do not teach with unrelated toy data when a safe representative fixture exists.
- Do not hide parsing, correction, fallback, or failure paths.
- Do not describe prompts without their dynamic inputs.
- Do not duplicate the same content across a guide, notebook, and presentation.
- Do not make beginners edit several scientific or product assumptions at once.
- Do not validate only the happy path or trust stale notebook output.
- Do not add observability, APIs, dependencies, or frameworks beyond the user’s authorization.

## Hand off the result

Lead with the learning path that now exists. Summarize:

- audience and progression;
- artifacts created or updated;
- core mental model;
- hands-on scenario;
- extension points taught;
- verification performed;
- any missing evidence, live-call limitation, or unresolved mismatch.

When several learning artifacts exist, add or update a single documentation index and explain the recommended reading order.
