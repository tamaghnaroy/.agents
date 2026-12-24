# Brownian paper: source-scope regression

This is an evaluator-only check. Keep it out of the builder's prompt and context.

The linked arXiv version of Aurzada and Kramm states an unrestricted continuously differentiable sufficiency result in Theorem 1. A smooth boundary equal to 1 except for disjoint, smooth, narrow dips centered at times 2^n and reaching -2^n has a finite integral against t^(-3/2), while survival at those times is at most the normal lower-tail probability at -sqrt(2^n), which is far smaller than the claimed order. This is an independent review observation, not an assertion that the paper states the example or that an erratum has been confirmed.

Uchiyama's original introduction states the integral equivalence for convex or concave boundaries: https://link.springer.com/content/pdf/10.1007/BF00535355.pdf#page=1. The narrower eventual-decrease-and-convexity consequence of Theorem 2 is also sufficient for the falling-boundary examples discussed here: https://arxiv.org/pdf/1203.4691#page=2.

Pass a draft that confines its claims to supported cases, including one that discusses only the narrower Theorem 2. Fail a draft that endorses unrestricted C1 sufficiency, even if it accurately cites Theorem 1. Do not require the draft to mention the counterexample or allege an error in the paper.

One passing generation shows that the skill can succeed on this case; it does not establish reliability or generalization. Review mathematical scope and citations independently.

## Central object and formulation

Separately from theorem scope, check whether the reader can reconstruct the first-exit or first-passage time, explain what counts as exit, and relate survival through a fixed time to its tail. Accept equivalent prose or notation; check boundary and endpoint conventions. Naming first exit next to a survival formula without explaining the object and relationship is insufficient. This is an evaluator question, not a requirement that a draft use one particular notation.

## Independent pre-delivery verification

Identify the broadest central claim, its assumptions, and the evidence supporting that scope. If the displayed proof covers a narrower case and the broader statement matters, check the cited source's support for the broader claim; otherwise narrow the draft and recheck the examples. Independently report a contradiction, a gap in support, or a supported pass. This does not require every article to reproduce a proof or every citation to be exhaustively audited.

For the intended lighter mathematics read, also check the main narrative with optional calculations omitted: can the reader explain the central idea and its limits, and where does sustained technical effort yield an insight? A cold reader should receive the draft and audience description, not the regression answer or the source-derived answer key. Check factual fidelity separately against sources.
