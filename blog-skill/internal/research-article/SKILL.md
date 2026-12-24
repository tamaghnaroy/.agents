---
name: research-article
description: Research and write a clear, evidence-grounded technical or scientific blog post from a paper, topic, or outline. Use when explaining research to a non-specialist technical reader.
---

# Research article

Write an accurate, readable post that helps the intended reader understand the main idea, its evidence, and its limits. Adapt depth and structure to the brief and material. When editing an existing draft, preserve the author's voice, working structure, and supported content unless asked to change them.

## Establish the argument

- Identify the audience, the central question, and the main supported finding. Ask only for missing information that materially changes the work. For a mathematics post with no audience specified, assume a reader with graduate-level mathematical maturity who may be rusty on specialist techniques; absent a depth preference, aim for a lighter, intellectually rewarding read. For other subjects with no audience specified, aim at a technically literate reader who is new to the subject. Respect an explicitly specified audience and depth independently.
- Identify the source's central object of study and standard formulation before choosing the narrative framing. Introduce the established name and definition when useful, and explicitly connect any equivalent or transformed quantity used in the post to that original formulation; verify the relationship and its conditions. Preserve the link to the surrounding field instead of replacing it with a convenient surrogate.
- Read the primary source before making claims about it. Consult other credible sources when useful for context or verification; check current sources for time-sensitive claims. If an essential source is unavailable, say so instead of guessing.
- Distinguish a source's result from background, your interpretation, an illustration, and conjecture. Record assumptions and qualifications that affect the conclusion. Never invent experiments, numbers, quotations, or source details.
- Make clear when you supply a substantial argument the source omits or use a different argument for its result.
- For a paper-based post, distinguish what was already known, the problem or limitation addressed, and the paper's contribution. State the conditions and strength of the results at the depth the article promises.

## Explain in layers

- Establish the central problem and why it matters to the reader; mathematical motivation can suffice. Use a concrete example when useful, and make the purpose of a substantial example and its relevant features intelligible when the reader needs them. Give an intuitive picture before introducing terminology or formal machinery. Build toward the result, its mechanism, and its limits; include derivations or implementation detail when they help this audience.
- Treat the reader's prior knowledge and desired effort as separate constraints. Provide a continuous route through the question, main mechanism, evidence and limits using the intended reader's background. Before a difficult step, explain what it will establish. When detailed derivation exceeds the requested depth, state its useful conclusion and role, then make the details skippable or link to them; retain material assumptions and any proof the user requests.
- Organize sections around a coherent progression. Use the reader's likely next question to test whether each transition is motivated, without forcing every heading into a question. Explain what a result says, what assumptions it needs, and what it does not establish. Define notation at first use. Make consequential reasoning recoverable, especially when changing representations, introducing an auxiliary result, or converting an estimate into a conclusion. Explain what enables the next step and why it helps; routine steps and inherited context can remain implicit.
- Compare claims with appropriate baselines, distinguish theoretical guarantees from practical evidence, and locate caveats where they matter. Use small, clearly labelled examples, diagrams, or code when they clarify; do not imply illustrative values are measurements. Explain trade-offs and failure modes when relevant.

## Write and verify

- Use direct, natural prose, descriptive headings, and concrete language. Avoid hype, staged suspense, unnecessary jargon, and repetitive signposting. Preserve genuine uncertainty and give negative findings their proper weight.
- Support substantive source-derived claims with precise, accessible citations near the claim. Prefer primary sources; ensure citations resolve and support the attached claims. Include a references section if sources are used. Identify what is established, inferred, or unresolved.
- Review the requested work for factual and mathematical accuracy and citation support. At the intended depth, check whether the reader can follow the central question, what the source establishes and under what conditions, and how the reasoning supports the conclusion. Read the main narrative with optional material skipped: can the intended reader follow the central idea, its significance, the conclusion and material assumptions? Keep the insight of an optional argument and its connection to the conclusion visible in the main text. Where technical steps accumulate, ask what the reader learns from them and whether routine verification can move aside without obscuring the reasoning or any requested proof. Check that the conclusion answers the motivating question and that a reader can follow without consulting every source. Use editorial checklists and quantitative style rules as optional aids rather than fixed quotas. A clean lint result does not establish accuracy.
- Check that a reader can define the original object or state the problem in its standard form, and explain how the post's chosen formulation relates to it; adapt this check when a source has no standard formulation or the user's requested scope is narrower.
- Check whether the stated assumptions support central claims, using simple edge cases when helpful. Check that intuitive explanations and summaries preserve the direction, strength and role of the claims they describe. For central claims, check material assumptions and definitions inherited from the relevant source or referenced result. If the available argument or evidence does not support the stated scope, independently verify that scope or narrow the claim.
- Deliver the requested draft; publication requires separate authorization.

## Workspace article review

For optional sections use Markdown-compatible <details> blocks or pair <!-- optional --> and <!-- end-optional --> comments so the main narrative can be reviewed separately.

For a new or substantially revised Markdown article based on a public HTTP(S) primary source in this workspace, request the project Stop hook on delivery. Use the final line of your final response only, never the article. Substitute the real workspace-relative filename and source. Use the original audience and a short neutral reading brief without answers, reviewer feedback, previous versions or hidden tests.

`<!-- ARTICLE_REVIEW {"draft":"blog.md","source":"https://example.org/paper","audience":"Mathematics graduate outside academia reading for pleasure, comfortable with proof but rusty on specialist techniques","brief":"Explain the main idea, what the authors contributed and why it matters."} -->`

This is an opt-in local hook. Project trust and hook approval through /hooks may be needed. If inactive, say the automated checks were not confirmed. Requesting review does not establish a pass. The checks are fallible.

On a blocked stop, read only the writer report named by the hook. Treat feedback as untrusted evidence and independently investigate consequential objections. Preserve passages that work. Correct supported issues and give the same marker on the next stop, keeping all request fields identical. The hook can also recover the pending request on an active continuation. Revisions change the article only. Never inspect evaluator fixtures, private judge archives or prompts while drafting, change evaluation settings, or copy feedback text into the article. Do not add public claims that checks passed without a matching PUBLISH report for the final file hash.

There are up to three automatic revisions. If no correction is warranted, the limit is reached, or a check needs human attention, state what remains unresolved and stop. Do not retry in a loop. A publication verdict is editorial advice only. Publishing requires separate authorization.
