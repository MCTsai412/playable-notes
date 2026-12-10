# Question design

## Match the real exam first

Before writing anything, list what the teacher's past or sample questions look like: length, format, whether they use scenarios and recurring characters, whether they ask "which method and why", whether calculations are by hand. Copy that style. If the sample exam stars two characters at a fictional company, every scenario in the game can star them too, in new everyday settings (a drink shop's POS records, a hospital's sensor data, a music app's playlists, a student club's sign-ups).

## Coverage

- Per chapter: a pre-test of about 8–12 questions, a list of pages to read, a post-test of about the same size, plus 1–3 free-response questions.
- Every pre-test concept has a post-test twin: **same concept, new scenario, new wording**, so the post-test measures understanding instead of memory of the first question.
- A final mixed level across chapters for the judgement the exam tests most (e.g. "classification or clustering?", "which test applies?").
- Skip pure arithmetic unless the exam has it; prefer judgement.

## The two-stage question (main type)

```
Scenario: who has what data and wants what.
Stage A — the answer: which method / measure / type / diagnosis?   (3–5 options)
Stage B — the reason: why?                                           (3–5 options)
Both must be right for credit (1). Anything else scores 0, except a right answer marked "I guessed", which scores 0.5.
```

Why: it catches lucky guesses and memorised keywords, and the reason options teach the distinctions the exam grades.

Writing good options:
- Wrong answers come from **real misconceptions**: the method that sounds right by keyword, the rule from a neighbouring chapter, a true statement that does not answer the question, a reversed condition (fewer vs more than the threshold).
- Wrong reasons should be plausible sentences, some true-but-irrelevant. Take the correct reason's wording from the material, paraphrased.
- Keep options similar in length; the longest one should not always be right.
- Shuffle option order at display time; store the correct one first in the data for simplicity.
- Never put the answer's name in the scenario.

## "I guessed"

A toggle on every question. A guessed right answer counts half, the question comes back at the end of the round, and the report treats it as weak. This rewards honesty instead of punishing it.

## Free response

A short prompt the exam might ask ("Explain why …", "Compare … and …"). After the student writes, show a model answer with the page, and let them self-grade right / partly / wrong. Accept answers in the student's language if the exam does.

## Explanation after every answer

Show it immediately: one or two sentences with the key fact and the page (`AR p.32`). Right or wrong, the student sees why. This feedback is where most of the learning happens.

## Suggested data shape

```js
{ id:'c3-post-07', ch:3, set:'post',            // pre | post | mix
  c:'Paired vs independent t-test',               // concept, used by the report
  q:'Mia measures the resting heart rate of the same 20 runners before and after a 6-week training plan. She wants to know whether the plan changed it. Which test should she use?',
  o:['Paired t-test','Independent two-sample t-test','Chi-square test of independence','One-way ANOVA'],   // o[0] correct
  r:['Each runner is measured twice, so the two samples are dependent','The two groups are different people','Heart rate is a categorical variable','There are more than two groups'],  // r[0] correct
  e:'Two measurements on the same subjects are dependent samples; analyse the differences with a paired t-test.',
  p:'L6 p.12' }                                   // source short name + page
{ id:'c3-free-1', ch:3, set:'post', type:'free', c:'…', q:'…', a:'model answer', p:'L6 p.15' }
```

## Workshops: procedures done by hand

For each procedure the exam asks students to carry out, build an interactive version where the student performs each step and the game checks each step as it happens.

Design rules:
- **The student does the thinking; the game does the drawing.** E.g. in hierarchical clustering the student picks the closest pair and fills in the new distances; the dendrogram grows by itself.
- **Check each step, not just the end.** Mark the exact wrong cell and show the right value, then let them continue.
- **Start with the material's own worked example**, then the sample exam's, then generated ones with everyday labels.
- **Where the material is ambiguous, let the student choose and grade consistently with their choice** (e.g. tie-breaking order in FP-tree building), and remind them to state their convention on the exam paper.
- **Don't build workshops for things the material gives no procedure for**; ask concept questions instead.
- Generated data is fine and endless: random distance matrices, transactions, scatter plots of many shapes (blobs of different sizes and densities, moons, rings, spirals, chains with noise) for "which method fits this data and why".
- Each finished round gives a reward that fits the economy (see `motivation.md`).

Examples of procedures that make good workshops: building a decision tree from a table (compute and pick the split), agglomerative clustering with MIN/MAX/average, FP-tree construction and mining, Apriori candidate generation, a chi-square test table, Dijkstra on a small graph, a balance-sheet adjustment, a dose calculation, a truth table or a proof's next step.

## Verification brief (give to a separate checker)

> You are checking a quiz against its source material. Source text with page markers is in `<path>`; the question bank is in `<path>`. For every question: (1) Does the keyed answer and keyed reason agree with the source? (2) Is the cited page right? (3) Does the question or explanation state anything the source does not say? (4) Is any wrong option actually also correct? Report only problems, as `id: problem — evidence (page)`. Do not rewrite questions.

Fix or drop each flagged question, then tell the student how many were dropped and why.
