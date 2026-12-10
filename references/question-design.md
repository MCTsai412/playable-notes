# Question design

## Match the real exam first

Before writing anything, list what the teacher's past or sample questions look like: length, format, whether they use scenarios and recurring characters, whether they ask "which method and why", whether calculations are by hand. Copy that style. If the sample exam stars two characters at a fictional company, every scenario in the game can star them too, in new everyday settings (a drink shop's POS records, a hospital's sensor data, a music app's playlists, a student club's sign-ups).

## Coverage: every concept, not the easy ones

A review game that silently skips a concept is worse than no game: the student believes they have reviewed everything. In the first real game, writing questions "about the chapter" left 20–60 concepts per chapter with no question at all, mostly the formula-heavy ones the exam calculates (a whole page of distance measures became one question). So questions are written **from the concept inventory** (SKILL.md step 1), not from the writer's sense of what is interesting.

- Per chapter: a pre-test, a list of pages to read, a post-test, plus 1–3 free-response questions. Size the tests by the number of concepts, not a fixed count; split a big chapter into two levels rather than dropping concepts.
- Every concept gets a pre-test question and a post-test twin: **same concept, new scenario or new numbers, new wording**, so the post-test measures understanding instead of memory of the first question.
- A workshop counts as covering the procedure it trains.
- A final mixed level across chapters for the judgement the exam tests most (e.g. "classification or clustering?", "which test applies?").
- If the exam calculates, the game calculates (see `math-and-calculation.md`). Skip arithmetic only when the exam has none.

**Coverage gate.** After writing the bank, build a matrix: concept × number of questions × question ids (a script, or a cheap model with the inventory and the bank). Rules:
- Must be covered: formulas and anything calculable, named methods and measures, anything in a past or sample exam.
- May be left out, with a one-line reason in the matrix: pure history, material the teacher marked as not examined, pages too garbled to read, names that are only listed.
- Do not ship while any row has zero questions and no reason. Save the matrix (e.g. `coverage-report.md`) and tell the student what was left out and why.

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

## Hint ladder (every question and every workshop step)

Removing wrong options helps with multiple choice and does nothing for a calculation or a procedure. A stuck student needs a path that does not depend on luck. Give every question and workshop step layered hints, opened one at a time:

1. Which idea or formula applies, with the page (`L2 p.37`).
2. The first thing to do.
3. The setup with the student's numbers filled in, one step short of the answer.
4. The worked solution. The student still enters the answer themselves to finish.

Record the deepest layer used (0–4), not a yes/no. Hints multiply that question's points (for example layers 1–4: ×1, ×1, ×0.75, ×0.5, ×0, so the worked solution earns nothing for that question but still counts as done); they never remove progress already earned. The report weights hinted questions as weaker. A "Later" button that sends the question to the end of the round is also fine.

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
  p:'L6 p.12',                                    // source short name + page
  hints:['Two measurements on the same people? See L6 p.12.','…','…','…'] }   // hint ladder, layers 1–4
{ id:'c3-free-1', ch:3, set:'post', type:'free', c:'…', q:'…', a:'model answer', p:'L6 p.15' }
```

## Workshops: procedures done by hand

For each procedure the exam asks students to carry out, build an interactive version where the student performs each step and the game checks each step as it happens.

A workshop should teach the method as the material states it, not a pattern the student can crack by trial and error. A player of the first games said that finishing a workshop by trial and error felt like breaking it with their own rules rather than learning the real method, and that each step felt like a new, unrelated question because the previous step's work disappeared. So:

- **Say where it comes from.** Show the chapter and the pages of the method at the top of the workshop, and link to them.
- **Keep the trail.** Every finished step stays visible as a growing worked solution: what was done, the result, and one line on why ("pick the closest pair, because MIN linkage merges the nearest clusters first"). A step that needs an earlier result shows that result next to it. The student should be able to connect "why I did that" to "why I do this now".
- **Hints on every step**, using the hint ladder above. Never leave trial and error as the only way forward.
- **End with a recap**: the whole solution in the material's own order and terms, with the pages, so the student leaves with the method and not just a cleared level.
- **Check and Next must look different.** In the first game a student kept pressing the wrong one of two similar buttons and thought the workshop was stuck. Give them different colours, positions or icons, and keep Next disabled or hidden until the step passes or its right value has been shown.
- **Inputs are forgiving.** Accept full-width digits and punctuation (input methods for Chinese and Japanese type them), and submit on Enter. Don't rely on sideways scrolling for input tables on phones; wrap them.

Design rules:
- **The student does the thinking; the game does the drawing.** E.g. in hierarchical clustering the student picks the closest pair and fills in the new distances; the dendrogram grows by itself.
- **Check each step, not just the end.** Mark the exact wrong cell, offer the hint ladder, and after a second miss show the right value with the reason; then let them continue.
- **Start with the material's own worked example**, then the sample exam's, then generated ones with everyday labels.
- **Where the material is ambiguous, let the student choose and grade consistently with their choice** (e.g. tie-breaking order in FP-tree building), and remind them to state their convention on the exam paper.
- **Don't build workshops for things the material gives no procedure for**; ask concept questions instead.
- Generated data is fine and endless: random distance matrices, transactions, scatter plots of many shapes (blobs of different sizes and densities, moons, rings, spirals, chains with noise) for "which method fits this data and why".
- Each finished round gives a reward that fits the economy (see `motivation.md`).

Examples of procedures that make good workshops: building a decision tree from a table (compute and pick the split), agglomerative clustering with MIN/MAX/average, FP-tree construction and mining, Apriori candidate generation, a chi-square test table, Dijkstra on a small graph, a balance-sheet adjustment, a dose calculation, a truth table or a proof's next step.

## Verification brief (give to a separate checker)

> You are checking a quiz against its source material. Source text with page markers is in `<path>`; the question bank is in `<path>`. For every question: (1) Does the keyed answer and keyed reason agree with the source? (2) Is the cited page right? (3) Does the question or explanation state anything the source does not say? (4) Is any wrong option actually also correct? Report only problems, as `id: problem — evidence (page)`, in your reply (do not write files). Do not rewrite questions.

Fix or drop each flagged question, then tell the student how many were dropped and why.

- Calculation answers are computed by code before this check (see `math-and-calculation.md`); the checker confirms the formula and the page.
- Checkers often notice typos in the slides themselves. Ask them to list these separately; the list is a useful pre-exam warning for the student.
- After the last change to the bank or a generator, compare the built questions with what the checker saw, and send every changed or new question through the check again.
