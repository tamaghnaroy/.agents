# Codebase tutorial verification rubric

## Table of contents

1. Evidence
2. Pedagogy
3. Architecture and change semantics
4. Hands-on execution
5. Interaction and accessibility
6. Safety and honesty
7. Required evidence record
8. Artifact-specific supplements
9. Final scoring

## Evidence

- Every central claim points to current code, tests, or runtime evidence.
- Commands and examples use real repository entry points.
- Dynamic prompts/configurations are shown after assembly.
- Outputs are freshly generated or explicitly labeled illustrative.
- Paper/specification behavior is distinguished from implementation behavior.

## Pedagogy

- The learner can complete a useful first run early.
- One stable example connects all major stages.
- Each step explains why, expected output, interpretation, and next consumer.
- Scaffolding decreases across the learning path.
- Exercises progress from recognition to independent contribution.
- Separate artifacts have distinct teaching purposes.

## Architecture and change semantics

- The runtime spine is clear.
- Composition root and major owners are named.
- Core logic, design choices, guardrails, plumbing, and mixed boundaries are classified accurately.
- Extension recipes include blast radius and coupled contracts.
- Ranking, scoring, acceptance, and display are not conflated.

## Hands-on execution

- Included commands run safely in the documented environment.
- Notebook cells execute sequentially with no stale-error outputs.
- Intermediate states are visible.
- Failure, rejection, correction, retry, and fallback paths are taught.
- Live, mock, cached, fixture, and synthetic paths are labeled.

## Interaction and accessibility

- Interaction clarifies a relationship or decision.
- Keyboard navigation and focus are usable.
- Essential content remains available without animation.
- Layout works at narrow and wide viewports.
- Reduced-motion preferences are honored.
- Links, IDs, scripts, and local targets validate.
- When browser QA is unavailable, static semantic, tab-order, focus-style, reduced-motion, narrow-layout, and hover-dependency checks are recorded, and runtime accessibility is explicitly marked unverified.

## Safety and honesty

- No secrets appear in source, output, or screenshots.
- External cost and state-changing operations are disclosed.
- Demonstration success is not presented as production, safety, compliance, or statistical proof.
- Missing evidence is reported rather than inferred.
- Methodology-changing edits are versioned or flagged as non-comparable.

## Required evidence record

Record the following before scoring:

- **First-run usability:** exact command, prerequisites, expected key output, actual result, side effects, likely failure, and recovery.
- **Runtime mental model:** composition root plus evidence for every edge in the documented runtime spine.
- **Evidence fidelity:** source symbol, test, trace, or fresh output supporting every central behavioral claim.
- **Safety and honesty:** secret scan, cost/state-change disclosure, data-mode labels, and unresolved evidence limitations.

Do not award a non-zero score in one of these categories without its evidence record.

## Artifact-specific supplements

Apply every supplement matching a delivered artifact. Score each item from 0 to 2 using the final-scoring definitions.

### Interactive guide supplement

1. Interaction exposes a meaningful relationship or decision.
2. Essential content remains accessible without animation, hover, or pointer input.
3. Keyboard reachability, focus visibility, and logical order are verified.
4. Narrow and wide layouts retain readable hierarchy and content containment.
5. Interactive claims and code links resolve to current evidence.

Require at least 8/10 with no zero in keyboard accessibility or essential-content availability. If browser QA is unavailable, cap runtime-dependent items at 1 and disclose the limitation.

### Learning notebook supplement

1. Cells execute sequentially in a clean state.
2. Inputs, intermediate outputs, and next-stage handoffs are visible.
3. Displayed production inputs match captured boundary inputs when equivalence is claimed.
4. Failure, rejection, correction, or fallback evidence is preserved.
5. Saved outputs are current, secret-safe, and interpreted without overclaiming.

Require at least 8/10 with no zero in sequential execution or evidence fidelity.

### Expert presentation supplement

1. Each slide advances one primary technical claim.
2. Text, equations, and evidence remain legible at presentation distance.
3. Every slide is contained without clipping, unintended scrolling, or hidden evidence.
4. The narrative connects objective, mechanism, evaluation, feedback, limitations, and implementation boundaries.
5. Formal claims, thresholds, metrics, and diagrams are traceable to current evidence.

Require at least 8/10 with no zero in legibility, containment, or evidence traceability.

## Final scoring

Score each core category and applicable supplement item from 0 to 2:

- 0: missing or materially misleading;
- 1: present but incomplete;
- 2: complete and evidence-backed.

Categories:

1. first-run usability;
2. runtime mental model;
3. evidence fidelity;
4. plumbing/core classification;
5. hands-on trace;
6. extension guidance;
7. exercise progression;
8. failure-path coverage;
9. accessibility and interaction;
10. safety and epistemic honesty.

Require at least 17/20 with no zero in first-run usability, runtime mental model, evidence fidelity, or safety and epistemic honesty. Require the threshold for every applicable artifact supplement. Treat lower scores as revision prompts, not as a pass with caveats.
