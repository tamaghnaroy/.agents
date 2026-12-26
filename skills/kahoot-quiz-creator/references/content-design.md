# Content design for a Kahoot quiz

Good Kahoot content is the part that makes the game fun. The editor only stores text — the craft is in the questions. Use these principles, adapting freely to the audience.

The rules below are evidence-based; `references/research-basis.md` records the studies (and their limits) behind each one. The two findings that matter most: **option quality beats option quantity**, and **feedback is what turns a quiz into durable learning**.

## Format for every question

Write each question in this exact shape so it transfers cleanly into the editor and into the companion document:

```
Question N: [question text, ≈120 chars max]
A. [option]   B. [option]   C. [option]   D. [option]   (each ≈75 chars max)
Correct answer: [A/B/C/D]
Explanation: [one short sentence the host reads aloud]
```

Use a 4-option Quiz with one correct answer as this skill's portable default — it matches Kahoot's four-tile UI. But **option quality beats quantity**: ~80 years of testing research finds three good options (the answer plus two plausible distractors) work as well as four, and in practice most items only ever have one or two distractors anyone actually picks. So fill four tiles only when the fourth option is genuinely plausible; otherwise use three, or a True/False, rather than padding with a throwaway. Kahoot also supports more options, multiple correct answers, and other question types depending on subscription — use those only when the user asks and the live editor supports them.

The explanation lives in the companion document for the host to read after the timer ends. This is not decoration: feedback after each question is the single biggest lever on whether the quiz produces lasting learning (it amplifies the testing effect and stops players from remembering the wrong option they picked).

## The question mix

A quiz that's all the same kind of question gets boring fast. Aim for a deliberate spread. A useful default mix for ~20–25 questions:

- **Recognition / identification** — "Which of these is X?" Concrete and easy to start with.
- **Core knowledge** — the actual facts you want to reinforce.
- **Recognition of famous things** — melodies, logos, quotes, landmarks; players love these.
- **Traditions / culture** — context the audience shares.
- **Funny / guessable** — at least a few questions where even someone who doesn't know can laugh and guess from the options. These keep energy high and let weaker players score. Make the wrong options playful but clearly wrong (e.g., a fictional "unicorn horn" among real instruments).
- **A couple of "applied" or comparison questions** — "What's the difference between X and Y?"

State the categories you're targeting up front and make sure each is represented.

## Difficulty and audience

- Keep difficulty in an **easy-to-moderate** band for mixed/young audiences; avoid niche expert trivia unless the user asks. A spread of mostly-easy with a few moderate questions keeps everyone engaged.
- **Age-appropriateness:** for children/teens, keep language, examples, and humor friendly and clean. If the group spans several age bands (e.g., a school with younger and older kids), bias toward the younger end so everyone can play.
- **Localize.** Swap generic references for ones the players actually know — local holidays, regional names, school or workplace traditions, things specific to the group. A question anchored in something the audience has actually experienced lands far better than a generic one.
- **Keep reading load low.** Time-pressure and hard-to-read questions are the top student complaints about Kahoot. Short stems (well under the 120-char limit) let everyone read and answer in the time window; give reading-heavy items more time.

## Accessibility, pacing, and the speed trade-off

Kahoot's speed-based scoring is fun but has a documented cost: it can push players toward speed over accuracy and provoke guessing. For learning- or assessment-focused quizzes, recommend the host tune for inclusion:

- **Accuracy Mode** — everyone gets equal time and points reward accuracy, not speed. A good choice when the goal is learning rather than a game-show race: it removes the documented speed-over-accuracy pressure, though its own effect on learning outcomes hasn't been tested in a controlled study.
- **Don't rely on colour alone.** Kahoot pairs each answer with a shape as well as a colour, which helps colour-blind and low-vision players — keep answers distinguishable by content, not colour.
- **Read Aloud, high-contrast mode, and extended/adjustable time** are built-in accommodations worth offering for mixed-ability groups.

These are host-side game settings (chosen when the kahoot is played), not editor fields — surface them as recommendations in the companion document rather than trying to set them during import.

## Wrong-answer (distractor) craft

The wrong options ("distractors") decide how good a question is — competitive, plausible distractors are exactly what make multiple-choice teach rather than just test recognition. Rules:

- **Make every distractor plausible and homogeneous with the correct answer.** Same category, same grain, same length-ish. An implausible filler lets players reach the answer by elimination instead of knowledge, and effectively wastes the tile.
- **Don't pad to hit a count.** Three strong options beat four with a dud. (For the funny/guessable questions, the playful options are deliberately clearly-wrong — that's a different goal, energy not assessment.)
- **Avoid negative stems** ("Which is NOT…"). Players miss the negation under the timer; prefer positive phrasing, and only go negative when truly necessary.
- **Avoid "all/none of the above", double-barrelled, and complex/compound formats** — they reward test-taking tricks, not knowledge.
- **No two options that could both be argued correct.**
- **Vary which position is correct** across the quiz so there's no guessable pattern.

## Fact checking and ambiguity

- Verify unstable facts such as current officeholders, records, prices, rankings, populations, and recent events at the time the quiz is created.
- Prefer primary or authoritative sources. For disputed topics, either avoid the question or state the intended convention precisely.
- Check that the explanation supports the marked answer and does not introduce a conflicting claim.
- Add a short `Sources / verification notes` section to the companion document when the quiz relies on current or specialized facts.
- Never fabricate a citation. If reliable verification is unavailable, flag the question for review or replace it.

## Tie-breakers

Offer 5 bonus tie-breaker questions for when teams finish level. These work best as numeric-estimate or single-fact questions ("How many keys on a piano?") where "closest" or "first correct" decides it. Keep them in the companion document; they're usually asked verbally rather than added as Kahoot slides.

## The companion document

Always deliver a Markdown file containing the full quiz in the format above, plus any requested tie-breakers and verification notes. This is what the host uses to review the quiz and read explanations aloud.

Treat the quiz as **retrieval practice**, not a one-off game: reading each explanation aloud right after the question is the feedback that makes the testing effect stick, and re-running or spacing the quiz over time builds durable retention far better than a single play. Note that for the strongest learning gain a brief review/explanation pass after the game can matter as much as the in-game reveal.
