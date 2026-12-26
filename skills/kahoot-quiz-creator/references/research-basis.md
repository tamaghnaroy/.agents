# Research basis — evidence-based Kahoot quiz design

This document records the evidence behind the design rules in `references/content-design.md`.
The findings below come from a multi-source deep-research pass whose claims were adversarially
verified (each load-bearing claim survived a 3-vote refutation check). Evidence strength is graded:
**meta-analysis > RCT/controlled experiment > observational study / systematic review > guideline >
expert review > vendor blog**. Where evidence is weak, mixed, or contradicts popular advice, that is
stated rather than smoothed over. Last reviewed 2026-06-15.

A standing distinction runs through everything below: **"improves measured learning"** (test-score
gains, retention) is tracked separately from **"improves engagement/enjoyment"**. They are both real
for game-based quizzes, but the engagement evidence is larger and the learning evidence is more
heterogeneous.

## Executive summary (decision-ready)

- **Option quality beats option quantity.** Three good options (key + two plausible distractors) is
  psychometrically optimal across 80 years of research; a fourth tile usually adds no measurement
  value because most items only ever have one or two *functioning* distractors. Kahoot's 4-tile UI
  is a hard platform constraint — keep four only when the third distractor is genuinely plausible.
- **Feedback is what turns a quiz into learning.** Retrieval practice (the testing effect) produces
  durable learning, and explanatory feedback both amplifies retention and prevents learners from
  later reproducing the wrong option they picked. This is the hard evidence behind the read-aloud
  explanation in the companion document.
- **Well-built MCQ is a legitimate learning event.** The popular belief that short-answer teaches
  more durably than multiple-choice is not robustly supported; what matters is retrieval success +
  feedback, not the format label.
- **The game gains are real but heterogeneous.** Gamification shows a medium effect on academic
  performance (g ≈ 0.50) and live competition a ~7-point exam gain, but with very high study
  heterogeneity and likely novelty-effect inflation for short interventions.
- **Speed scoring has a cost.** Kahoot's speed-based points can reduce reflection and provoke
  guessing; time-pressure and reading load are leading student complaints. Tune time-per-question
  and keep text short; prefer Accuracy Mode for learning-focused use.
- **Prefer positive phrasing.** Negative stems (NOT/EXCEPT) are easy to miss under a timer.

## Findings (each adversarially verified)

### Item / option design

- **Three options is the psychometric optimum — but "three *good*" is the point.** Across ~80 years
   of research, the correct answer plus two plausible distractors performs as well as four or five on
   difficulty, discrimination, reliability, and validity, while letting you ask more items per unit
   time — an efficiency argument that is *stronger* under a game timer. The benefit comes from removing
   a *weak* distractor, not from fewer options per se. Kahoot's four-tile Quiz is still defensible when
   a genuinely plausible third distractor exists. Strength: **meta-analysis + RCT**. *Rodriguez 2005;
   Haladyna/Downing/Rodriguez 2002; Vegada et al. 2016; Butler 2018.*

- **Most items only have one or two functioning distractors.** Empirically the modal number of
   working distractors per item is one; ~70% of four-option items have only one or two that anyone
   actually picks, and a meaningful share have zero. Items with more functioning distractors
   discriminate better. (Correction folded in: more functioning distractors are also associated with
   *higher difficulty* — do not claim "no effect on difficulty.") Strength: **observational
   (large-sample)**. *Haladyna & Downing 1993; Tarrant, Ware & Mohammed 2009.*

- **Every distractor must be plausible and homogeneous with the key; never pad to a fixed count.**
   Implausible options let players reach the answer by elimination instead of knowledge. Authoritative
   one-best-answer guidance allows three to seven distractors — pick the number the content actually
   supports. (Labeling note: in NBME terms "three distractors" = four total options; the 3-vs-4-vs-5
   equivalence itself is Rodriguez 2005, not NBME.) Strength: **guideline + observational**. *NBME
   Item-Writing Guide; Ludewig/Schwerter/McElvany 2023.*

- **Prefer positive phrasing; avoid NOT/EXCEPT stems.** Players miss the negation even when it is
   bolded, and time pressure amplifies the risk. Use a negative stem only when genuinely necessary
   (e.g. a contraindication). (Caveat: one untimed study found no measurable harm — so the rule is
   "prefer positive, *especially* in timed games," not an absolute ban.) Strength: **guideline**.
   *NBME Item-Writing Guide; corroborated by university item-writing guides.*

- **Assessment-quality and learning-effective design converge.** Both point the same way: simple item
   formats (avoid complex/compound types), items that challenge but let players succeed often, and
   items aimed at a specific cognitive objective. Strength: **expert review**. *Butler 2018.*

### Retrieval practice, feedback, and durable learning

- **The testing effect is real and the reason to quiz at all.** Retrieving an answer during a quiz
   builds durable memory, not just measures it — in the classic study, one study session plus three
   tests beat four study sessions by ~21 points on a one-week delayed test. (Magnitude correction: the
   *no-feedback* effect is best described as **medium**, growing larger with feedback, and it depends
   on retrieval success during practice — above ~50%, stronger above ~75%; at very low success without
   feedback it can vanish.) Strength: **meta-analysis + controlled experiments**. *Roediger & Karpicke
   2006; Karpicke 2017; Rowland 2014 (g ≈ 0.50); Adesope et al. 2017 (g ≈ 0.61).*

- **Feedback after each question is the critical safeguard.** Explanatory feedback amplifies the
   retention benefit (roughly doubling it in some paradigms, helping low-confidence-correct answers
   most) and counteracts the *negative testing effect* — the tendency to later reproduce a wrong
   option you selected. This is the direct evidence behind requiring a one-line explanation per
   question. (Caveat: *delayed* feedback often beats *immediate* for retention, so Kahoot's real-time
   reveal may attenuate the maximum benefit — a later review/explanation pass helps. Immediate
   feedback still strongly beats none.) Strength: **controlled experiments**. *Butler & Roediger 2008;
   synthesized by Butler 2018, Karpicke 2017, Brame & Biel 2015.*

- **Plausible distractors + feedback are what make MCQ a strong learning tool.** Multiple-choice
   exposes learners to wrong lures; more alternatives raise the chance of an initial wrong pick that
   can persist — *but only when initial retrieval success is low*. When success is high, MC with
   competitive, plausible distractors can improve later recall and even transfer to related untested
   material better than cued recall, because the learner must retrieve *why* each alternative is wrong.
   With weak distractors MC collapses to mere recognition. So "more options = worse learning" is false
   as an unconditional claim. Strength: **controlled experiments + review**. *Roediger & Marsh 2005;
   Brame & Biel 2015.*

- **Short-answer is *not* reliably more durable than MCQ.** Across four experiments the format effect
   on final retention was negligible (d = 0.07); classroom studies are mixed (some find a slight MC
   advantage). The reconciliation across the whole literature is that *retrieval success + feedback*,
   not the format label, drive learning — which validates well-built MCQ quizzes as genuine learning
   events. (Counter-evidence honestly noted: Rowland 2014 found recall > recognition formats; it
   resolves to the same mediator.) Strength: **controlled experiments + meta-analysis**. *Smith &
   Karpicke 2014; Karpicke 2017; Rowland 2014.*

### Engagement, learning gains, and downsides

- **Gamification produces a medium gain in measured academic performance.** Hedges' g = 0.504 (95%
    CI 0.284–0.723) over non-gamified learning — a *learning-outcome* effect, not just engagement.
    (Caveat: very high heterogeneity, I² ≈ 93%; the same work documents affective downsides such as
    anxiety and jealousy.) Strength: **meta-analysis**. *Bai, Hew & Huang 2020, Educational Research
    Review.*

- **Live classroom competition adds ~7 points to exam scores.** Real-time interactive competition
    improved exams by ~7.34 points (95% CI 5.31–9.43); the Kahoot subgroup pooled to ~8.70. Short
    (≤2-week) interventions showed a *larger* gain (~8.42) than long ones (~7.03) — which the authors
    warn is likely **novelty-effect inflation**. (Critical caveats: I² = 91%; tool-category CIs overlap
    heavily, so the "Kahoot > other tools" ordering is descriptive, not a proven head-to-head; primary
    education is thinly covered — one study.) Strength: **meta-analysis**. *Jurado-Castro et al. 2023,
    PeerJ Computer Science.*

- **The Kahoot benefit is real but not uniform, with documented downsides.** A systematic review of
    93 studies found positive effects on learning performance, classroom dynamics, attitudes, and
    anxiety — alongside studies showing little or no effect. The leading reported problems:
    speed-based scoring reduces reflection and pushes some students to guess, and time-pressure /
    not-enough-time / hard-to-read-on-screen are top student-reported challenges. This argues for
    tuning time-per-question and reading load rather than trusting defaults. (Strength note: a
    systematic *review* sits below a meta-analysis, and these downsides are qualitative
    teacher/student reports, not RCT-measured learning losses; vendor blog claims to the contrary are
    lower-strength.) Strength: **systematic review (qualitative synthesis)**. *Wang & Tahir 2020,
    Computers & Education.*

## Do / Avoid checklist for quiz authors

**Do**
- Write a clear stem that poses one question with a single defensibly-correct answer.
- Make every distractor plausible and homogeneous with the key; competitive distractors are what
  make MC teach.
- Keep options to the number the content supports — three strong options beats four with a filler.
- Keep question text short (well under 120 chars) to cut reading load under the timer.
- Pair every question with a one-line explanation for the host to read aloud (feedback = learning).
- Vary the correct-answer position and the question types.
- Verify unstable facts and record sources in the companion document.
- For learning/assessment use, recommend **Accuracy Mode** and adequate time over raw speed scoring.

**Avoid**
- Padding to four options with an implausible throwaway distractor.
- Negative stems (NOT/EXCEPT) where a positive phrasing works.
- "All of the above" / "None of the above", double-barrelled, and complex/compound formats.
- Two options that could both be argued correct, or length/grammar cues that telegraph the key.
- Niche expert trivia for mixed/young audiences.
- Overselling Kahoot as a guaranteed test-score booster — the robust, consistent gains are in
  engagement and (with feedback) retention; raw achievement gains are real but heterogeneous.

## Kahoot settings & limits (official docs — verify on the live editor)

These are platform specifics, not academic findings; they were checked against Kahoot's own
documentation on 2026-06-15. Kahoot changes its UI and plan gating often, so re-verify in the editor.

| Item | Value / behaviour | Note |
| --- | --- | --- |
| Question (title) character limit | ~120 characters | Standard Quiz |
| Answer character limit | ~75 characters | Standard Quiz |
| Default Quiz options | up to 4 answer tiles, ≥1 correct | colour + shape per tile |
| True/False | 2 options | always available |
| Other question types | type answer, slider, puzzle, poll, word cloud, open-ended, brainstorm, scale/NPS | availability varies by plan |
| Per-question time limit | 5 s – 4 min; dynamic timing scales read time with length (~180 wpm, ~5 s minimum) | tune per item |
| Scoring | points reward speed + correctness; streak bonuses | speed pressure trade-off |
| Accuracy Mode | equal time for all, points for accuracy not speed | better for learning/inclusion |
| Game modes | classic (1 device/player) vs team mode (shared device, discussion time) | team mode adds deliberation |

## Accessibility & inclusion

Partially evidenced — the reading-load/legibility and time-pressure complaints (Wang & Tahir 2020)
directly support pacing and readability work; the rest rests on Kahoot's accessibility features and
general guidance rather than a controlled study:

- Never rely on colour alone — Kahoot pairs each answer with a **shape**, so distinguish answers by
  shape+colour for colour-blind and low-vision players.
- Keep language plain and reading load low; bias toward the younger end for mixed age groups.
- For inclusive or assessment use, offer **Accuracy Mode** (equal time, points for accuracy),
  **Read Aloud**, **high-contrast mode**, and **extended/adjustable time**.

## Contradictions & open questions

- **Three vs. four options:** assessment science favours three; Kahoot's UI favours four. Treated as
  an acceptable platform default *only* when all options are genuinely plausible.
- **Inference gap:** nearly all item-writing evidence comes from formal/clinical psychometric testing,
  not game-based timed platforms. Applying it to Kahoot is reasonable inference (fewer options = less
  reading under a timer) but no Kahoot-specific RCT establishes it.
- **Immediate vs. delayed feedback:** the learning literature often favours *delayed* feedback, while
  Kahoot reveals answers immediately — a later review/explanation pass may improve durable learning.
- **Novelty effect:** short-intervention gains are likely inflated; the durable steady-state effect
  size in sustained, semester-long use (especially K-12) is unquantified.
- **Anxiety is genuinely mixed:** Kahoot reduces anxiety for most learners but raises it for some
  competition-sensitive ones; Accuracy Mode is the mitigation.

## Sources (grouped by evidence strength)

**Meta-analyses**
- Rodriguez, M. C. (2005). *Three Options Are Optimal for Multiple-Choice Items: A Meta-Analysis of
  80 Years of Research.* Educational Measurement: Issues and Practice. https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1745-3992.2005.00006.x
- Bai, S., Hew, K. F. & Huang, B. (2020). *Does gamification improve student learning outcomes?*
  Educational Research Review, 30. https://www.sciencedirect.com/science/article/abs/pii/S1747938X19302908
- Jurado-Castro, J. M. et al. (2023). *Effectiveness of real-time classroom interactive competition
  on academic performance: a systematic review and meta-analysis.* PeerJ Computer Science. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10280400/
- Rowland, C. A. (2014); Adesope, Trevisan & Sundararajan (2017) — testing-effect meta-analyses
  (g ≈ 0.50 and g ≈ 0.61).

**Controlled experiments / reviews (learning science)**
- Roediger, H. L. & Karpicke, J. D. (2006); Karpicke, J. D. (2017). https://files.eric.ed.gov/fulltext/ED599273.pdf
- Butler, A. C. & Roediger, H. L. (2008) — feedback and the negative testing effect.
- Brame, C. J. & Biel, R. (2015). *Test-enhanced learning.* https://pmc.ncbi.nlm.nih.gov/articles/PMC4477741/
- Butler, A. C. (2018). *Multiple-choice testing in education: convergence of assessment and
  learning.* https://www.sciencedirect.com/science/article/abs/pii/S2211368118301426
- Smith, M. A. & Karpicke, J. D. (2014) — format comparison (d = 0.07).
- Roediger, H. L. & Marsh, E. J. (2005). *The positive and negative consequences of multiple-choice
  testing.* Journal of Experimental Psychology: Learning, Memory, and Cognition, 31(5), 1155–1159.
  (Cited via Karpicke 2017; basis for the negative-testing-effect and transfer findings.)

**Item-writing guidelines / observational**
- NBME. *Item-Writing Guide: Constructing Written Test Questions.* https://www.nbme.org/sites/default/files/2021-02/NBME_Item%20Writing%20Guide_R_6.pdf
- Haladyna, Downing & Rodriguez (2002); Haladyna & Downing (1993); Tarrant, Ware & Mohammed (2009).
  https://site.ufvjm.edu.br/fammuc/files/2016/05/item-writing-guidelines.pdf
- Vegada, B. et al. (2016). *Comparison between three-option, four-option and five-option
  multiple-choice questions.* Randomized comparison; no significant difference in
  reliability/validity/discrimination. (Corroborates Rodriguez 2005.)
- Ludewig, U., Schwerter, J. & McElvany, N. (2023). Distractor-efficiency research corroborating the
  plausible/homogeneous-distractor guidance.

**Kahoot-specific (systematic review + official docs)**
- Wang, A. I. & Tahir, R. (2020). *The effect of using Kahoot! for learning – A literature review.*
  Computers & Education. https://www.sciencedirect.com/science/article/pii/S0360131520300208
- Kahoot! question types. https://support.kahoot.com/hc/en-us/articles/115002308428-Kahoot-question-types
- Kahoot! How points work. https://support.kahoot.com/hc/en-us/articles/115002303908-How-points-work
- Kahoot! Accuracy game mode. https://support.kahoot.com/hc/en-us/articles/39818967108627-How-to-host-kahoots-in-Accuracy-game-mode
- Kahoot! team mode / game modes. https://support.kahoot.com/hc/en-us/articles/35636870654867-Kahoot-game-modes
- Kahoot! accessibility settings. https://trust.kahoot.com/accessibility-settings/
