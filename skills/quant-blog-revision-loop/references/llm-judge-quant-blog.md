# LLM-as-Judge: Quant/Systematic-Research Blog Articles

Scoped for technical writing on volatility modeling, feature/signal evaluation,
backtesting, and systematic research infrastructure. Two independent passes —
**do not average them**. Run Pass 1, then Pass 2, then synthesize. Keeping
them separate is deliberate: a piece can be rigorous and unreadable, or
readable and hollow, and blending the scores hides exactly that tension.

17 criteria total: Pass 1 (rigor) carries 10, Pass 2 (craft) carries 7. This
asymmetry is deliberate, not an oversight — it encodes the right risk
weighting for this genre. A piece that's rigorous but plain still has value;
one that's polished but wrong can lead someone to act on a mismatched
objective or a leaked backtest. Do not equalize the two passes.

---

## Step 0 (mandatory, before either pass): Term Inventory

List every named concept, acronym, paper, framework, or dataset used in the
article. For each, mark one of:

- **Defined in-text** — a first-time reader could reconstruct what it means
  from the article alone.
- **Assumed known** — used without introduction.

Do this before forming any qualitative judgment. Judge as a reader with no
outside familiarity with the cited work — do not silently fill gaps using
your own training knowledge of the papers, frameworks, or terminology
involved, even where you recognize them.

---

## Pass 1 — Rigor & Substance

Score 1–5. Anchors given for 2 / 4 to bound drift; treat 3 as "adequate but
unremarkable" and 5 as reserved for genuinely exceptional cases, not the
default ceiling.

### 1. Thesis clarity
State the article's central claim in one sentence, then score.
- **2**: Thesis must be inferred; stated late or contradicted by title/structure.
- **4**: Thesis is explicit within the first 10–20% and is more specific than
  "X is important" — it stakes out a position a reasonable person could disagree with.

### 2. Generality vs. implementation
Remove every named system/paper/product from the argument. Does the insight
survive as a transferable principle (objective mismatch, conditionality,
path-dependence, redundancy, leakage, etc.), or does it collapse into "here
is what this specific tool does"?
- **2**: Argument is inseparable from the named framework; no principle survives removal.
- **4**: Reader could state the lesson and apply it to an unrelated system/library/asset class.

### 3. Objective-function honesty
For any optimization, selection, or evaluation claim: what is actually being
optimized, and does it match what the article claims to deliver (research
metric vs. production/deployment objective, e.g. IC vs. PnL, accuracy vs.
utility, Sharpe vs. strategy quality)?
- **2**: A convenient surrogate is optimized and reported as if it were the real target, unacknowledged.
- **4**: Mismatch is explicitly named, and its practical consequence is stated.

### 4. Conditionality and context-dependence
Are quality/value claims about a feature, signal, or model presented as
intrinsic scalars (Q(x)) when they actually depend on existing context —
model, other features, regime, downstream combiner (Q(x | C))?
- **2**: Value is asserted as absolute where it's clearly conditional (e.g. ranks candidates independent of what's already in the model).
- **4**: Conditionality is made explicit, with at least one concrete instance of how the value would change under different context.

### 5. Interaction / path-dependence
Where the article discusses incremental or sequential value (e.g. feature
selection, portfolio construction), does it assume additivity, or does it
address synergy, redundancy, and order-dependence?
- **2**: Treats a sequential/interacting problem as a static independent ranking, without flagging the simplification.
- **4**: Explicitly addresses whether combinations behave non-additively, with an example.

### 6. Statistical/evaluation process integrity
Check for: train/val/test separation, repeated selection against a
supposedly held-out set, multiple testing, data snooping, regime
instability — especially in search-heavy workflows (e.g. iterating a
feature library against the same backtest).
- **2**: A held-out set is reused across iterations without acknowledgment that it has effectively become part of training.
- **4**: Leakage risk is explicitly assessed, or the methodology avoids it by design and says so.

### 7. Production/deployment relevance
If practical relevance is claimed, does the objective incorporate what
actually matters in deployment (cost, latency, capacity, turnover, memory,
inference cost, robustness) — or is a research metric silently equated with
production superiority?
- **2**: Claims practical value but only reports a research-only metric.
- **4**: Explicitly connects the research result to a deployment constraint, even briefly.

### 8. Computational honesty
If a "better" evaluation or selection method is proposed, does the article
acknowledge what it costs (search complexity, refitting, scaling with
candidate/library size)?
- **2**: Proposes a more rigorous method with no acknowledgment of added cost.
- **4**: Cost is stated, and — if relevant — a practical compromise (screening, staging, caching, pruning) is offered.

### 9. Terminology precision
Flag ambiguous field-overloaded terms (signal, factor, alpha, risk,
information, correlation, redundancy, prediction, causality) used in a way
that could mislead a careful reader about which sense is meant — especially
proxy-for-concept conflations (correlation ≈ redundancy, IC ≈ economic
value, accuracy ≈ utility).
- **2**: A proxy is used interchangeably with the underlying concept it approximates, with no acknowledgment.
- **4**: Proxy relationships are named as proxies, with at least one caveat about where they break down.

### 10. Authorial contribution & claim provenance
Separate summary of existing work from the author's own synthesis,
interpretation, or extension. Would this article still contain worthwhile
thinking if the source papers/systems disappeared? Separately: can every
empirical claim be traced to the source that actually supports it, or does
the article generalize a narrow result (e.g. "in this backtest, on this
universe") into a broader claim while keeping the citation's authority
attached?
- **2**: Reads as exposition of others' work with no visible independent judgment, *or* a claim is broadened beyond what its cited source actually showed without flagging the extrapolation.
- **4**: Contains clear author-owned claims — a rejected assumption, a stated limitation, a reformulation — distinguishable from cited material, and empirical claims stay scoped to what their sources support (or the broadening is explicit).

**Pass 1 required output:** score per criterion (1–5), plus for every score
≤2 a one-line quote or paraphrase of the passage that earns it.

---

## Pass 2 — Craft & Readability

Score 1–5, same anchor convention.

### 11. Opening hook
Does the first 10–20% establish the problem and why it matters *before*
naming the framework/method — starting from the reader's problem or
curiosity, not from the source paper's framing — or does it open with
citations, acronyms, or equations before motivation is established?
- **2**: Opens with terminology/literature, or opens with "why this matters" framing that is still paper-centric rather than reader-centric; reader can't tell why *they* should care until well in.
- **4**: A reader with no prior context understands the stakes, in their own terms, within the first few paragraphs.

### 12. Intuition-before-formalism
For each major equation or named method: is there an intuitive explanation
immediately before or after it, and does the reader know what each quantity
represents before it's used?
- **2**: Equations/methods are introduced with no prior intuition; reader must reverse-engineer meaning from notation.
- **4**: Every major formalism is preceded or immediately followed by a plain-language account of what question it answers.

### 13. Concrete examples
For abstract distinctions (conditionality, interaction effects, proxy vs.
concept, objective mismatch), is there a small worked or numerical example
that makes the point concrete — or does the article stay entirely conceptual
where a two-line example would resolve ambiguity?
- **2**: A central abstract claim has no example and remains genuinely hard to pin down as a result.
- **4**: The central abstraction and any genuinely non-intuitive distinctions are grounded in minimal, well-chosen examples. Do not require an example per abstraction — a tight piece with one well-placed example for its one real distinction should score as well as a longer piece with several.

### 14. Structure and momentum
Does each section create a reason for the next (unresolved problem,
consequence, natural next question), or could sections be reordered without
changing the argument? Does each section have one identifiable takeaway
rather than an accumulation of facts?
- **2**: Sections are interchangeable in order; no throughline connects them.
- **4**: Each section closes with something that motivates what follows, and could be summarized in one sentence.

### 15. Prose density, voice & scannability
Are paragraphs sized for reading on screen, with variation in rhythm rather
than monotonous claim→explanation→caveat repetition? Is the tone that of an
expert explaining something interesting to a peer, avoiding both
over-formalized academic prose and forced casualness? Separately: could a
reader skim the piece — headings, whitespace, short paragraphs, tables or
equations set off from dense text — and reconstruct the thesis and each
section's takeaway without reading closely?
- **2**: Uniform paragraph/sentence shape throughout, or caveats so dense they block the argument from ever landing; *or* headings are generic/absent and a skim would not recover the argument.
- **4**: Visible variation in rhythm and pacing, caveats placed where they matter, *and* a reader skimming headings and first sentences could reconstruct the thesis and each section's point.

### 16. Headline & framing
Does the title surface the actual conceptual tension or insight, attract
the intended technical reader, and accurately represent what the article
delivers — rather than reading like a paper title or over-promising with
clickbait?
- **2**: Title is a generic technical noun phrase (sounds like a paper title) or promises something the article doesn't deliver.
- **4**: Title exposes the real tension/insight, is understandable without reading the article, and the article delivers on it.

### 17. Ending / intellectual payoff
Does the conclusion move one abstraction level beyond a recap — generalizing
the argument, naming an implication, or posing a question that follows
naturally — or does it just summarize the sections already covered?
- **2**: Conclusion restates what was already said with no new abstraction or implication.
- **4**: Conclusion leaves the reader with a transferable principle, implication, or genuinely open question they didn't already have.

**Pass 2 required output:** score per criterion (1–5), plus for every score
≤2 a one-line quote or paraphrase of the passage that earns it.

**On quotes:** do not score quote usage. Do not penalize an article for
containing no quotes. Recommend adding one only if a cited source contains
unusually strong or revealing wording that would materially improve the
piece — this should appear as an optional note in the synthesis, not a
scored criterion.

---

## Severity Classification (for the synthesis step)

- **Critical** — reader cannot follow the argument without a fix (undefined
  central term, ambiguous thesis, unacknowledged objective mismatch,
  unsupported major claim, a claim broadened past what its source supports).
- **Major** — argument holds but is substantially weaker than it should be
  (implementation dominates the general idea, missing example, buried
  authorial insight, leakage risk unaddressed, conclusion is recap-only,
  misleading or generic headline).
- **Moderate** — clarity/engagement cost without threatening comprehension
  (dense paragraphs, weak headings, terminology introduced early, low
  scannability).
- **Minor** — editorial only (rhythm, redundancy, title polish).

Note on #16/#17: a weak headline or a recap-only ending should never be
scored Critical on their own — neither invalidates the argument the way an
unacknowledged objective mismatch or a leakage risk does. Cap them at Major.

Only Critical and Major items are required in the final output; Moderate/Minor
are optional and should be capped at 3 bullets total.

---

## Synthesis Output (after both passes)

1. **Thesis** — one sentence.
2. **Rigor score summary** — Pass 1 scores as a table, flag any ≤2.
3. **Craft score summary** — Pass 2 scores as a table, flag any ≤2.
4. **Where rigor and craft pull against each other** — name any passage
   that is correct but unreadable, or readable but glosses over a real
   rigor issue. This is the one section that must not be skipped — it's
   the reason the passes are kept separate.
5. **Critical/Major issues** — ranked list, each with: problem, why a
   first-time reader hits it, suggested fix. No count minimum — report what's
   actually there.
6. **Top 3 edits** — the highest-leverage substantive changes, not copyedits.
7. **What to keep** — 2–3 things that already work and shouldn't be touched
   for uniformity's sake.

Keep the whole synthesis under ~500 words outside the tables. If a
criterion scored 4–5 with nothing notable to say, a table entry is
sufficient — do not manufacture commentary to fill the format.

---

## Acceptance Criteria

Severity gates take priority over score averages — a high average with one
Critical issue is still not ready.

### Hard gates (any failure = not ready, regardless of score)

- **Zero Critical issues** from either pass.
- **No "assumed known" item in the Step 0 term inventory is load-bearing
  for the thesis.** Tangential jargon can go unexplained; anything the
  central argument depends on can't.
- **#3 (objective honesty), #4 (conditionality), #6 (statistical
  integrity), and #10 (authorial contribution & claim provenance) each
  score ≥3.** These are the criteria where a quiet error actively misleads
  a reader into a wrong practical conclusion, not just a weaker piece.

### Score bar (once gates are passed)

- **Pass 1 average ≥3.5**, no single criterion below 3.
- **Pass 2 average ≥3.0**, with #11 (opening hook) and #14 (structure/
  momentum) specifically ≥3 — these gate whether anyone reads far enough
  to reach the good parts.

### Major-issue budget

- **≤1 Major issue total across both passes.** Collapse issues only when they
  have the same root cause and one concrete edit resolves every cited
  occurrence; retain the original issue IDs and locators beneath the merged issue.

### Non-numeric gate

- **Synthesis item 4 (rigor/craft tension) must come back clean or
  resolved.** A piece can pass every threshold and still have a passage
  that's rigorous but unreadable, or fluent but glossing a real objective
  mismatch — treat an unresolved flag here as a hold even if nothing else
  trips.

### Verdict

| Verdict | Condition |
|---|---|
| **Meets editorial rubric** | All gates pass, score bar met, ≤1 Major, no unresolved tension |
| **Needs revision** | Gates pass, but score bar or Major budget missed |
| **Not ready** | Any Critical issue, or a gate criterion (#3/#4/#6/#10) below 3 |
