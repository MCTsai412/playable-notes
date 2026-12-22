---
name: playable-notes
description: Turn a student's course material (lecture slides, notes, textbook chapters, past exams, sample questions) into a fun, playable single-file study game for exam review, with a game concept invented for that course instead of a fixed template. Use this whenever someone wants to review for an exam, midterm, final, qualifying exam or certification by playing rather than reading; asks to "gamify" their notes or slides; wants a quiz game, review game, study RPG, practice app or "Duolingo for my course"; says 把講義做成遊戲, 複習遊戲, 期末複習, 考前練習, 出題給我練; or drops a folder of course PDFs and asks for something more engaging than flashcards — even if they never say "game". Not for plain flashcards, printed study notes or a single cheat sheet on their own.
---

# Playable notes

Make one review game for one course, from that course's own material. Two parts decide whether it works:

- **A learning core that stays the same every time.** This is what raises the grade: the student retrieves answers *and the reason behind them*, gets an explanation of why right after answering, takes a pre-test and a post-test, works procedures step by step with the reason for each step, and gets the weak concepts back on later days before the exam. Every fact comes from the material, with its page.
- **A game that is different every time.** Students get bored of the same map, the same XP bar and the same cartoon. The theme, the shape of progress, the core loop, the rewards and the look are invented for this course and this student. Two courses given to this skill should give two games that do not look like siblings.

Read this file fully, then the references when you reach the step that names them.

## Workflow

### 1. Read the material, list every concept, build a fact sheet

Read every file the student gave. Extract text with page numbers (for PDFs or slides, keep a `PAGE n` marker per page) so every later fact can carry a citation like `L4 p.37` (a short name per source file, plus the page). Check the markers against the page numbers printed on the slides: damaged PDFs can shift every later page.

First write a **concept inventory**: go page by page and list every concept, definition, formula, method, measure and procedure with its page, as a table, without summarising (a cheaper model is fine for this). Summaries keep what is easy to ask about and drop the rest. The inventory is what step 4 must cover.

Then write a fact sheet to a file in the working folder (e.g. `fact-sheet.md`), together with the extracted page texts, so a checker can use them in step 4: per chapter, the concepts, the definitions, the rules of thumb, the pros and cons the material lists, the procedures (algorithms, proofs, derivations, calculations), each with its page. This is the only source the questions may draw on. If the material does not say something, the game does not teach it as fact. When a question needs an inference beyond the slides, label its answer "Inference — not stated in the material".

If the course has formulas, read `references/math-and-calculation.md` now: formulas are read from the page images, because text extraction garbles them.

If there are past exams or sample questions, study them closely: **the game's questions should sound like the real exam.** Note the question style (scenarios with characters? short definitions? calculations? "which method and why"?), recurring characters or company names, and what the teacher seems to care about. This matters more than any game feature.

### 2. Ask the student a few things (or infer them)

Ask only what you cannot infer, in one short round:
- Exam date (it sets the review schedule) and format (multiple choice, short answer, hand calculation, open book, cheat sheet or calculator allowed?).
- Which chapters are in scope, and which feel hardest.
- Language of questions (match the exam) and of the interface.
- Where they will play (phone on the bus, laptop at a desk), for how long per session, and how many questions a day they can realistically do (it limits the review schedule).
- What kind of games they enjoy, if they want to say. This is the best seed for the concept.

If the student says "just make it", decide yourself and say what you assumed.

### 3. Invent the game concept

Read `references/game-concepts.md`. It explains how to find a concept that fits this course, gives a deck of axes to vary (world, progression shape, core loop, reward economy, art direction) and lists seeds. Do not default to the first seed or to the combination that `references/game-concepts.md` describes as the earlier example game.

Write a pitch of 4–6 lines: the world and the player's role, how progress is shown, what one round feels like, what rewards exist, the visual style (palette, type, drawing style). Show it to the student before building if they are around; one sentence of their feedback here saves a rebuild.

### 4. Write the questions

Read `references/question-design.md`. In short:
- **Write from the concept inventory, and cover every concept.** After writing, build a coverage matrix (concept × questions); a concept with no question needs a written reason, or the game is not ready.
- Each concept gets a pre-test question and a post-test twin: the same principle on a new scenario, new numbers, new wording.
- The main type is **two-stage**: pick the answer, then pick the reason. Both must be right. Wrong options come from real misconceptions.
- On post-test and review items the student commits to an answer before the options appear.
- Every question has an "I guessed" toggle. It never lowers the score; it sends the concept to review.
- A few free-response questions per chapter, self-graded by ticking the idea units of a model answer.
- Every question carries an explanation shown right after answering: the deciding principle with its page, and what is wrong with the option the student chose. It also has a hint ladder; on numeric questions the ladder ends in a worked solution.
- If the exam calculates, so does the game: numeric answers with tolerance, generated variants, and answers computed by code (`references/math-and-calculation.md`).

Then verify: run `scripts/cue_check.py` on the bank exported as JSON (see the cue checks in `references/question-design.md`) and fix what fails, then give the fact sheet's source text and the question bank to a separate checker (a cheaper model is fine) with the verification brief there. Ask it to reply in text rather than write files. Fix or drop what fails, and tell the student what was dropped. After the last change, check again whatever changed. Do not ship unverified answers.

### 5. Turn procedures into hands-on workshops

If the exam makes students carry out procedures by hand (building a tree, running an algorithm, a derivation, a balance sheet, a proof), build an interactive workshop for each: the student does every step, picks the rule behind it, and the game checks both. Support starts as the material's own worked example and fades backwards until the student solves whole problems. A workshop must teach the material's method, not a pattern that can be cracked by trial and error; the rules are in the workshop section of `references/question-design.md`. Workshops are where students learn the most and where the game feels least like a test, so treat them as first-class levels, not extras.

### 6. Pictures only when they carry the scenario

Draw a picture only when it shows the situation or the data the question is about (inline SVG keeps the file self-contained). Choose it from the scenario text, never from the concept being tested, and never one that names or hints the answer. Keep flavour text out of the question stem.

### 7. Rewards that pull the student forward

Read `references/motivation.md`. Pick a coherent subset of mechanics that fits the concept (an economy that makes sense in this world). Rewards follow learning, not volume or speed, and nothing is ever taken away.

### 8. Report and review queue

Read `references/report-and-save.md`. The game keeps a state per concept, brings weak concepts back on later days before the exam, and turns the student's answers into a study plan: mastery per chapter, today's reviews, the weakest concepts ranked with pages to re-read, "practise my mistakes", and a cheat-sheet draft. A student should never need to send their results to someone else to know what to do next.

### 9. Save progress visibly

Also in `references/report-and-save.md`: save after every answer, show where progress is kept, make backing up easy, and use the host's per-user storage when there is one.

### 10. Build, play, check, deliver

Build one self-contained HTML file (inline CSS, JS, SVG; web fonts optional with fallbacks). Once it grows past a few hundred lines, keep the source in small files (style, question banks, engine, each workshop) and join them with a short build script.

Play it in a browser (serve large files from localhost), drive every workshop from start to end with a script at phone width, and go through `references/qa-checklist.md`. Have a separate agent judge screenshots (desktop, phone, dark mode) against the checklist rather than grading your own visuals; if you cannot take screenshots, ask the student for some. Fix, then deliver: publish it where the student can open it (an artifact or page if the environment offers one, else the HTML file), and tell them in a few lines how to play, how reviews and saving work, and what was dropped in verification.

## Who does what

Subagents pay off when the course has several chapters, each big enough to repay an agent reading its pages again; then split the work as below, and most of it does not need your strongest model. For one or two short chapters, or without subagents, do the writing steps yourself in the same order; the source check still goes to a separate checker when you can start one.

- **You (the main agent):** the student's questions, the concept inventory's scope, the coverage gate, the game concept, the engine, and putting the pieces together. These need judgement across the whole course.
- **Writers, one per chapter, in parallel (a mid-tier model):** each gets the fact sheet and page texts of its own chapter (formulas from the fact sheet's LaTeX, since page text loses fraction bars), the exam-style notes, the data fields and one finished example question, never the whole course. It writes the stem, the correct answer and reason (short, to the template in `references/question-design.md`), the explanation and the hints. The explaining goes into the explanation, never into the correct option. Split by chapter, not by task (the wrong options below are the one exception): every agent you add must read its source again, so three agents on one chapter cost three readings.
- **A second writer for wrong options and their notes (`m`):** give it each question with its correct answer and reason, the chapter's fact sheet, and the page texts. Wrong entries follow the same template and length budget as the correct one and are as specific, never padded. Across the bank, the correct entry should be the longest, the shortest and in between about equally often. Notes state only what the page text says: check each against the page, not against the fact sheet's summary. The author of the correct answer tends to make it the longest and the most careful, and then a student can pass by picking the longest.
- **Scripts, not models:** cue checks (`scripts/cue_check.py`), calculation answers, coverage counts, page-marker checks. They cost nothing and do not miss.
- **Checkers (a cheap model):** source agreement, with the brief in `references/question-design.md`, sending back text. A model that looks at screenshots judges the visuals; treat its reports as leads and measure them in the browser before changing anything.

Every writer works in its own folder, scratch scripts included, and writes only its own chapter's ids; you merge and check that no id is missing or duplicated. Trust the scripts over what a writer says it did: writers report changes they did not make. Checkers reply in text. Give each one the exact output format, so merging is a script.

## Hard rules and why

- **Facts only from the material, with pages.** A review game that teaches one wrong fact costs more than it gains, and the student cannot tell which one.
- **Cover everything, or say what is missing.** A student who finishes the game believes they have reviewed the course. A skipped concept is invisible to them, so every gap must be listed.
- **The exam's style beats the game's style.** If the teacher writes scenario questions, the game writes scenario questions, even inside a fantasy theme.
- **Progress counts what the student did unaided.** Mastery, stars, shop unlocks and the review schedule count only *clean* answers and workshop steps: right on the first try, with at most hint layers 1–2, not marked "I guessed". Any other answer is "seen" and comes back later. The one thing that does not wait for clean answers is the next chapter: it opens when the previous pre-test is done, right or wrong. Without this rule the cheapest way through is to guess until the answer is shown, which feels like progress and teaches nothing.
- **Never punish.** No losing points, no lives that lock content, no forced timers, nothing lost by missing a day. Frustration ends review sessions; the student should always be able to keep going.
- **Don't reproduce the course material wholesale.** Paraphrase and cite pages; quote only short definitions. If the student wants to share or publish the game, remind them the questions are derived from their teacher's material.
- **No personal data in the game.** Not the student's name, school or teacher unless they ask.

## References

- `references/game-concepts.md` — finding a concept, the variation deck, seeds. Read at step 3.
- `references/question-design.md` — coverage gate, two-stage questions, feedback, hint ladder, workshops, verification. Read at steps 4–5.
- `references/math-and-calculation.md` — formulas, numeric answers, code-checked calculation questions, derivation question types. Read at step 1 if the course has formulas.
- `references/motivation.md` — reward purposes and anti-frustration rules. Read at step 7.
- `references/report-and-save.md` — concept state, review queue, study plan, saving. Read at steps 8–9.
- `references/qa-checklist.md` — what to test before delivering. Read at step 10.
- `scripts/cue_check.py` — answer-giveaway checks on the question bank (Python 3, standard library only). Run at step 4.
