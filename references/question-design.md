# Question design

## Match the real exam first

Before writing anything, list what the teacher's past or sample questions look like: length, format, whether they use scenarios and recurring characters, whether they ask "which method and why", whether calculations are by hand. Copy that style. If the sample exam stars two characters at a fictional company, every scenario in the game can star them too, in new everyday settings.

## Coverage: every concept, not the easy ones

A review game that silently skips a concept is worse than no game: the student believes they have reviewed everything. Questions written "about the chapter" can leave many concepts with no question at all, including the formula-heavy ones the exam calculates. A pre-test helps only with what it asks, not with the rest of the chapter, so questions are written **from the concept inventory** (SKILL.md step 1).

- **One inventory row = one thing the exam could ask on its own**: a formula, a named method or measure, a definition, a procedure. Group items that are only listed.
- Per chapter: a pre-test, the pages to read, a post-test, plus 1–3 free-response questions. Size the tests by the number of rows; split a big chapter into two levels rather than dropping rows.
- Every row gets a pre-test question and a post-test **twin: the same principle on a new surface** (new scenario or numbers, new wording), so the post-test measures understanding, not memory of the first question. Another facet of the concept is another row with its own pair.
- A workshop counts as covering the procedure it trains.
- **Short path.** When the student cannot do the whole bank before the exam, shorten the path, not the bank: a concept clean in the pre-test skips its post-test twin and gets a later review; each calculation template asks one stepped variant, and the final-answer variant opens once that is clean. Count star coverage over the questions the path asks, and let the student switch to the full path.
- A mixed level across chapters for the **confusable choices** the exam tests (which method, which test, which measure), asked as "choose and say why". Mixing helps with telling similar things apart; plain definitions stay in their chapter.
- If the exam calculates, the game calculates (see `math-and-calculation.md`).

**Coverage gate.** After writing the bank, build a matrix: row × number of questions × question ids (a script: every question names its row in `c`; add the rows each workshop trains). Must be covered: formulas and anything calculable, named methods and measures, anything in a past or sample exam. May be left out, with a one-line reason: pure history, material the teacher marked as not examined, pages too garbled to read, names that are only listed. Do not ship while any row has zero questions and no reason. Save the matrix (e.g. `coverage-report.md`) and tell the student what was left out and why.

## The two-stage question (main type)

```
Scenario: who has what data and wants what.
Stage A — the answer: which method / measure / type / diagnosis?   (3–4 options)
Stage B — the reason: why?                                           (3–4 options)
Both must be right for credit. Record which stage failed.
```

It catches lucky guesses and memorised keywords, and the reason options teach the distinctions the exam grades. The report lists "right answer, wrong reason" separately.

- Wrong answers come from **real misconceptions**: the method that sounds right by keyword, the rule from a neighbouring chapter, a true statement that does not answer the question, a reversed condition.
- Wrong reasons are plausible sentences, some true but irrelevant. Take the correct reason's wording from the material, paraphrased to fit the budget below.
- Options of similar length and structure; vary the position of the correct one when displayed; never put the answer's name in the scenario.
- **Recall before recognition.** On post-test and review items, show the scenario first and let the student commit to an answer before the options appear: type it when the answer is a short name or number (match leniently), otherwise think and press "Show options". Pre-tests stay plain multiple choice.

**Write the options as a set, starting with the correct one.** In generated questions the correct option is usually the most detailed one, because the writer explains what it believes and dismisses the rest. A student who knows nothing can then pick the most careful-sounding option. So:

1. **A budget for the whole set, set by the correct entry.** An answer is a name, a value or a short phrase. A reason is one sentence with one claim and at most one "because", about 20 words (about 40 characters in Chinese or Japanese). No examples, no hedges such as "usually" or "in most cases", no "which means". Every entry in the set then shares this budget, so the correct one is not shorter or longer by design.
2. **The teaching goes into the feedback, not the options.** Why the answer is right goes in `e`; why each wrong one is wrong goes in `m`. Both appear after answering. An option that goes on to examples, mechanisms or consequences gives the answer away.
3. **Wrong entries on the same template.** Same sentence shape, same length budget, terms as precise as the correct one and taken from the same pages, and each one a real misconception. Do not pad a wrong entry to make it longer: filler reads as filler. If a misconception cannot be stated as specifically, use another one.
4. **Read the set without the scenario.** If one option sounds more careful, more qualified or more technical than the others, rewrite the set. `scripts/cue_check.py` measures length; this read catches what the script misses.

## "I guessed"

A toggle on every question. It never lowers the score: it marks the answer as not clean and puts the concept in the review queue, because a lucky right answer is soon forgotten unless it comes back. A wrong answer given *without* the toggle is a likely misconception; the report lists these first, since confident errors that get corrected are remembered well.

## Explanation after every answer

Show it as soon as the question is over: after the one attempt on a choice question, right or wrong, then move on; after the right value or the worked solution on numeric and ordering questions. It gives the principle that decides the answer, with its page (`AR p.32`), and when the student was wrong, what is wrong with the option or reason they chose, i.e. the misconception it stands for. For post-test and review items, write the reasoning as steps that carry to a new question, not only the key fact. Uncorrected wrong options get remembered as facts, so none goes unexplained. This feedback is where most of the learning happens.

## Hint ladder (every question and every workshop step)

Removing wrong options does nothing for a calculation or a procedure. A stuck student needs a path that does not depend on luck:

1. Which idea or formula applies, with the page (`L2 p.37`).
2. The first thing to do.
3. The setup with the student's numbers filled in, one step short of the answer.
4. The worked solution. The student still enters the answer themselves.

Layers 1–3 open in order, on request at any time. A choice question gets one attempt, so its hints (layers 1–3) are for before answering; after a miss the explanation takes the place of layer 4, and the concept comes back later. On numeric and ordering questions and workshop steps the student tries again: a miss also opens the next layer by itself, so no one has to miss on purpose to get help, and layer 4 opens only after one more attempt following layer 3; students who can jump straight to the answer skip the explanations. Record the deepest layer used (0–4). Hints never cost points; an answer that used layer 3 or 4 is "seen", not clean, because layer 3 is already one step short of the answer; it earns no clean-answer rewards and the concept comes back later. Layers 1–2 still count as clean. There is no other help path: do not add items that remove options. A "Later" button that sends the question to the end of the round is fine.

## Free response

A short prompt the exam might ask ("Explain why …", "Compare … and …"). Split the model answer into 2–4 idea units with the page. After writing, the student ticks the units their answer contains: all = right, some = partly (not clean), none = wrong. Students judge their own answers better against a checklist than against a whole paragraph. Accept answers in the student's language if the exam does.

## Data fields

Per question: `id`, `ch`, `set` (pre | post | mix), `c` (the inventory row, used by the report), `q`, `o` and `r` (correct first in the data; shuffle at display), `e` (explanation), `m` as `{o:[...], r:[...]}`, aligned index by index with `o` and `r`, first entry empty (it is the correct one), every other entry one line on what that option or reason gets wrong, from the page text, `p` (source + page), `hints` (layers 1–4; 1–3 for choice questions); free response adds `type:'free'`, `a` (model answer) and `units`; numeric steps add `ans` and tolerances (see `math-and-calculation.md`).

## Workshops: procedures done by hand

For each procedure the exam asks students to carry out, build an interactive version where the student performs each step and the game checks each step as it happens. A workshop that can be finished by trial and error may not teach the method, and steps can feel like new, unrelated questions. In tutoring systems, getting answers by exploiting feedback and help is the behaviour most tied to poor learning. So:

- **One method, named.** Write the procedure as 3–6 named subgoals in the material's own terms, with chapter and pages. Show this rail beside the workshop the whole time; every step sits under its subgoal, labelled before the student does it. The rail is also the reason menu.
- **Each step: do it, then say why.** After entering a step, the student picks the rule or subgoal that justifies it from the rail; both are checked. Finished steps stay visible with the reason the student chose, and a step that needs an earlier result shows that result beside it. A one-decision task (e.g. choose a method for a data set) asks for the choice and the rule, with no trail.
- **Errors open explanations, not answers.** Use the hint ladder above. When layer 4 shows the step (for a selection step: highlights the right choice with its rule), the student re-enters it to continue. A step that used layer 3 or 4 is marked not clean, and a fresh variant of that step type returns later. Several submissions within a few seconds get "Which rule applies here?" instead of another try.
- **Fade the support backwards.** Round 1 is the material's worked example with every step filled in; the student picks each step's reason. The next round leaves the last step blank, then the last two, until the whole problem is blank; then the sample exam's problem and generated ones with everyday labels. Subgoals the student already does cleanly start blank.
- **A recap the student builds.** At the end the student puts the subgoals in order (ones that do not depend on each other may swap), then sees the whole solution in the material's order and terms, with pages, filled with their own numbers. Say which pages give the method and which the example.
- **The student does the thinking; the game does the drawing** (the dendrogram or tree grows by itself). Check each step, not just the end, and mark the exact wrong cell.
- Where the material is ambiguous (e.g. tie-breaking order), let the student choose, grade consistently with the choice, and remind them to state it on the exam.
- Don't build workshops where the material gives no procedure; ask concept questions instead. Generated data is fine and endless.
- Workshop steps feed the same clean/seen record, report and review queue as questions.

Good workshops: building a decision tree, agglomerative clustering, FP-tree construction and mining, Apriori, a chi-square table, Dijkstra, a balance-sheet adjustment, a dose calculation, a truth table, a proof's next step.

## Verification

**Cue checks first**: run `scripts/cue_check.py` on the bank, because rules catch these flaws more reliably than a model does. It fails when the correct option or reason is the longest, or the shortest, in too many items (more than a third with 4 options, about 42% with 3), on duplicate ids, on "all of the above", and on missing `m` notes (only a warning when no question has any); fix these. It warns about words shared only between the stem and the correct option, a lopsided use of "always/never", and, with `--source`, a correct option copied verbatim from the slides; judge each warning. The three warning checks read English only: for a bank in Chinese or Japanese, add them to the brief below. The bank keeps the correct entry first, so check in the running game that displayed positions are shuffled.

**Then a separate checker**, with this brief:

> You are checking a quiz against its source material. Source text with page markers is in `<path>`; the question bank is in `<path>`. For every question: (1) Does the keyed answer and keyed reason agree with the source? (2) Is the cited page right? (3) Does the question or explanation state anything the source does not say? (4) Is any wrong option actually also correct? In two-stage items the first reason is correct and the others are deliberate misconceptions; they need not match the wrong answers one to one, so do not report them as errors. Report only problems, as `id: problem — evidence (page)`, in your reply (do not write files). List typos you notice in the source separately. Do not rewrite questions.

Fix or drop each flagged question, then tell the student how many were dropped and why; give them the list of source typos as a pre-exam warning. Calculation answers are computed by code before this check (see `math-and-calculation.md`); the checker confirms the formula and the page. After the last change to the bank or a generator, compare the built questions with what the checker saw, and check every changed or new question again.
