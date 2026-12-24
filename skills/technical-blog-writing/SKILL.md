---
name: technical-blog-writing
description: >-
  Write and edit practitioner-oriented engineering blog posts
  about implementation, system design, architecture, debugging,
  performance, tooling, and engineering trade-offs. Use when the
  primary objective is to explain how something works, how to
  build it, or why an engineering decision was made. Exclude
  research-paper explanations, literature synthesis, quantitative
  research articles, and specialist quantitative draft reviews.
---

# Technical Blog Writing

Write posts that make a technically literate reader more capable of reasoning about the topic. Prioritize verified claims, explicit assumptions, and practical implications over promotional framing, generic summaries, or keyword padding.

## Working Model

1. Establish the thesis, reader, and decision or question the post addresses.
2. Research and verify factual claims before drafting. Prefer primary sources, papers, official documentation, data, and reproducible examples.
3. Produce an outline that moves from definitions to mechanism, evidence, implications, and limits.
4. Draft in the house voice below. Add visuals only when they clarify a relationship more efficiently than prose.
5. Run the editorial checks before delivery.

If the user has supplied sources, stay grounded in them. If a claim cannot be verified, qualify it, remove it, or ask for a source; do not fill gaps with plausible detail.

## House Voice

The voice is calm, exact, and analytical: a concise research note written for a technically sophisticated reader.

- Lead with the model, mechanism, or result—not a broad scene-setter or a promise of what the article will cover.
- Define technical terms and notation at first use. State what a quantity represents, its units or domain where relevant, and why it matters.
- Make operational assumptions visible: timing, data availability, system boundaries, constraints, costs, and failure modes.
- Follow each formal statement with a plain-language interpretation and a practical consequence.
- Prefer specific verbs and bounded claims: “measures,” “requires,” “fails when,” “is consistent with,” rather than “leverages,” “revolutionizes,” or “proves” without evidence.
- Use a direct professional register. Avoid hype, corporate filler, empty transitions, and forced humor.
- Use first-person plural only to describe a concrete procedure or computation; otherwise write in an impersonal explanatory voice.

## Structure

Use this shape when it fits; do not force sections that add no value.

1. **Thesis and setup** — Define the object of study and state the central conclusion or question.
2. **Mechanism** — Explain how the system, method, or model works. Introduce equations or pseudocode only where they remove ambiguity.
3. **Evidence and comparisons** — Contrast alternatives in a compact table when several options share the same evaluation dimensions.
4. **Practical implications** — Explain deployment, implementation, decision, or interpretation consequences.
5. **Limits and failure modes** — Identify assumptions, data-quality risks, edge cases, and what the analysis does not establish.
6. **References** — Link substantive factual or technical claims to their original sources.

For long posts, use numbered H2 sections when the argument is sequential. Keep each section centered on one question. Make headings describe the conclusion or concept, not generic labels such as “Background” or “Analysis.”

## Technical Devices

### Equations and examples

- Include math only when it makes the claim more precise than prose. Define every symbol locally and preserve readable notation in the rendered format.
- Pair an equation with an interpretation, an example, or both. Do not use equations as decoration.
- Make code, formulas, and numerical examples reproducible: state inputs, conventions, and meaningful defaults.

### Warnings and caveats

Use a short callout for assumptions whose violation would materially change the conclusion—for example, look-ahead bias, stale data, unrealistic execution timing, omitted transaction costs, or an untested production condition. State the failure mechanism and its consequence, not merely “be careful.”

### Tables and visuals

- Use a table for 3+ alternatives evaluated on the same dimensions.
- Use a flow or architecture diagram for a multi-stage process, control boundary, or dependency relationship.
- Use a chart only for a quantitative relationship; label units, transformations, time periods, and uncertainty where applicable.
- Do not add visuals that repeat surrounding prose. Give every visual a takeaway-oriented caption and explain its relevance in the text.

## Editorial Checks

Before finalizing, verify that:

- the first section states the topic and the reader’s stake;
- every major claim is sourced, demonstrated, or clearly labeled as an interpretation;
- assumptions and limitations appear next to the conclusions they affect;
- terminology, notation, dates, units, and tense are consistent;
- headings form a readable outline on their own;
- the post gives the reader a usable mental model or next action;
- citations are direct, stable links to the supporting source where possible.
