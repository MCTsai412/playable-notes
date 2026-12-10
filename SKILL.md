---
name: playable-notes
description: Turn a student's course material (lecture slides, notes, textbook chapters, past exams, sample questions) into a fun, playable single-file study game for exam review, with a game concept invented for that course instead of a fixed template. Use this whenever someone wants to review for an exam, midterm, final, qualifying exam or certification by playing rather than reading; asks to "gamify" their notes or slides; wants a quiz game, review game, study RPG, practice app or "Duolingo for my course"; says 把講義做成遊戲, 複習遊戲, 期末複習, 考前練習, 出題給我練; or drops a folder of course PDFs and asks for something more engaging than flashcards — even if they never say "game". Not for plain flashcards, printed study notes or a single cheat sheet on their own.
---

# Playable notes

Make one review game for one course, from that course's own material. Two parts decide whether it works:

- **A learning core that stays the same every time.** This is what makes the game raise the grade: the student retrieves answers *and the reason behind them*, sees right away why an answer was wrong, takes a pre-test and a post-test, and gets told what to study next. Every fact comes from the material, with its page.
- **A game that is different every time.** Students get bored of the same map, the same XP bar and the same cartoon. The theme, the shape of progress, the core loop, the rewards and the look are invented for this course and this student. Two courses given to this skill should give two games that do not look like siblings.

Read this file fully, then the references when you reach the step that names them.

## Workflow

### 1. Read the material, list every concept, build a fact sheet

Read every file the student gave. Extract text with page numbers (for PDFs or slides, keep a `PAGE n` marker per page) so every later fact can carry a citation like `L4 p.37` (a short name per source file, plus the page). Check the markers against the page numbers printed on the slides: damaged PDFs can shift every later page.

First write a **concept inventory**: go page by page and list every concept, definition, formula, method, measure and procedure with its page, as a table, without summarising (a cheaper model is fine for this). Summaries keep what is easy to ask about and drop the rest; the first game built from a summary missed most of a page of distance measures. The inventory is what step 4 must cover.

Then write a fact sheet to a file in the working folder (e.g. `fact-sheet.md`), together with the extracted page texts, so a checker can use them in step 4: per chapter, the concepts, the definitions, the rules of thumb, the pros and cons the material lists, the procedures (algorithms, proofs, derivations, calculations), each with its page. This is the only source the questions may draw on. If the material does not say something, the game does not teach it as fact. When a question needs an inference beyond the slides, label its answer "Inference — not stated in the material".

If the course has formulas, read `references/math-and-calculation.md` now: extracted formulas are garbled and must be rewritten and checked against the page images.

If there are past exams or sample questions, study them closely: **the game's questions should sound like the real exam.** Note the question style (scenarios with characters? short definitions? calculations? "which method and why"?), recurring characters or company names, and what the teacher seems to care about. This matters more than any game feature.

### 2. Ask the student a few things (or infer them)

Ask only what you cannot infer, in one short round:
- Exam date and format (multiple choice, short answer, hand calculation, open book, cheat sheet or calculator allowed?).
- Which chapters are in scope, and which feel hardest.
- Language of questions (match the exam) and of the interface.
- Where they will play (phone on the bus, laptop at a desk) and for how long per session.
- What kind of games they enjoy, if they want to say. This is the best seed for the concept.

If the student says "just make it", decide yourself and say what you assumed.

### 3. Invent the game concept

Read `references/game-concepts.md`. It explains how to find a concept that fits this course, gives a deck of axes to vary (world, progression shape, core loop, reward economy, art direction) and lists seeds. Do not default to the first seed or to the combination that `references/game-concepts.md` describes as the earlier example game.

Write a pitch of 4–6 lines: the world and the player's role, how progress is shown, what one round feels like, what rewards exist, the visual style (palette, type, drawing style). Show it to the student before building if they are around; one sentence of their feedback here saves a rebuild.

### 4. Write the questions

Read `references/question-design.md`. In short:
- **Write from the concept inventory, and cover every concept.** After writing, build a coverage matrix (concept × questions); a concept with no question needs a written reason, or the game is not ready.
- Each concept gets questions in two forms that are not the same question twice: one for the pre-test and one for the post-test (same concept, new scenario).
- The main type is **two-stage**: pick the answer, then pick the reason. Both must be right. Wrong options come from real misconceptions.
- Every question has an "I guessed" toggle; a guessed right answer counts half and comes back later.
- A few free-response questions per chapter, self-graded against a model answer.
- Every question carries its explanation and page citation, shown right after answering, and a hint ladder (formula and page → first step → setup → worked solution) so no one is stuck with only trial and error.
- If the exam calculates, so does the game: numeric answers with tolerance, generated variants, and answers computed by code (`references/math-and-calculation.md`).

Then verify: give the fact sheet's source text and the question bank to a separate checker (a cheaper model is fine) with the job "for each question, does the keyed answer agree with the material, is the page right, does anything go beyond the material?". Ask it to reply in text rather than write files. Fix or drop what fails, and tell the student what was dropped. After the last change, check again whatever changed. Do not ship unverified answers.

### 5. Turn procedures into hands-on workshops

If the course has procedures the exam makes students carry out by hand (building a tree, running an algorithm step by step, a derivation, a balance sheet, a proof), build an interactive workshop for each, where the student does every step and the game checks each step. A workshop must teach the material's method, not a pattern that can be cracked by trial and error: show its chapter and pages, keep every finished step visible with why it was done, give hints on every step, and end with a recap of the whole solution. See the workshop section of `references/question-design.md`. Workshops are where students learn the most and where the game feels least like a test, so treat them as first-class levels, not extras.

### 6. Pictures that help without giving away answers

Questions look more alive with a picture, but a picture must never hint at the answer. Choose the picture from the scenario text only, never from the concept being tested; draw situations (people, objects, data on a board), not labelled diagrams of the answer. If the question asks "which kind of point is B", the picture must not say "noise". Inline SVG drawn in code keeps the file self-contained.

### 7. Rewards that pull the student forward

Read `references/motivation.md`. Pick a coherent subset of reward mechanics that fits the concept (an economy that makes sense in this world), so the game keeps giving reasons to come back without punishing mistakes. Timed modes are opt-in and pause on a miss; nothing takes away progress.

### 8. A report the student can act on alone

Read `references/report-and-save.md`. The game must analyse the student's answers itself and turn them into a study plan: mastery per chapter, the weakest concepts ranked with pages to re-read and the key fact, "practise my mistakes", and a cheat-sheet draft. A student should never need to send their results to someone else to know what to do next.

### 9. Save progress visibly

Also in `references/report-and-save.md`. Save after every answer, show where progress is kept, remind the student to back up, offer a backup file and a save code, and use the host's per-user storage when there is one.

### 10. Build, play, check, deliver

Build one self-contained HTML file (inline CSS, JS, SVG; web fonts optional with fallbacks). Once it grows past a few hundred lines, keep the source in small files (style, question banks, engine, each workshop) and join them with a short script, e.g. `cat head.html <(echo '<script>') bank*.js app.js ws_*.js <(echo '</script>') > game.html`; the question bank alone is often the biggest part.

Then play it yourself in a browser if you have one (serve large files from localhost), drive every workshop from start to end with a script at phone width, and go through `references/qa-checklist.md`. If you add questions after the student has started playing, follow "Adding questions after release" in `references/report-and-save.md` so no progress is lost. If you can take screenshots (desktop, phone width, dark mode), have a separate agent judge them against the checklist rather than grading your own visuals; if you cannot, ask the student to open the game on a laptop and a phone and send screenshots. Fix, then deliver: publish it where the student can open it (an artifact or page if the environment offers one, else the HTML file), and tell them in a few lines how to play, how saving works, and what was dropped in verification.

## Hard rules and why

- **Facts only from the material, with pages.** A review game that teaches one wrong fact costs more than it gains, and the student cannot tell which one.
- **Cover everything, or say what is missing.** A student who finishes the game believes they have reviewed the course. A skipped concept is invisible to them, so every gap must be listed.
- **The exam's style beats the game's style.** If the teacher writes scenario questions, the game writes scenario questions, even inside a fantasy theme.
- **Never punish.** No losing XP, lives that lock content, or forced timers. Frustration ends review sessions; the student should always be able to keep going.
- **Don't reproduce the course material wholesale.** Paraphrase and cite pages; quote only short definitions. The game is for studying the course, not a copy of it. If the student wants to share or publish the game, remind them the questions are derived from their teacher's material.
- **No personal data in the game.** Not the student's name, school or teacher unless they ask.

## References

- `references/game-concepts.md` — finding a concept, the variation deck, seeds. Read at step 3.
- `references/question-design.md` — coverage gate, question types, distractors, pre/post pairs, hint ladder, workshops, verification brief. Read at steps 4–5.
- `references/math-and-calculation.md` — formulas, math display, numeric answers, generated and code-checked calculation questions, derivation question types. Read at step 1 if the course has formulas.
- `references/motivation.md` — reward mechanics menu and anti-frustration rules. Read at step 7.
- `references/report-and-save.md` — weakness report logic and save/backup code. Read at steps 8–9.
- `references/qa-checklist.md` — what to test before delivering, including bugs that recur. Read at step 10.
