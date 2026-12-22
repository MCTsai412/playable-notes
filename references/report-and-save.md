# Report, review queue and saving

## What to store

Per answer: `{s: score, g: guessed, h: deepest hint layer 0–4, stage: which stage failed, clean, at: timestamp}`. Clean = right on the first try, `h < 3`, not guessed. Per concept: clean answers so far, the days they fell on, the next review day, and misses per session. Workshop steps store the same per step type.

## Review queue (spacing over days)

One round of pre-test → read → post-test is one session. Most of what lasts to the exam comes from retrieving again on later days.

- **First day.** A concept that was missed, guessed or needed hint layer 3 or 4 keeps coming back (end of round, mistakes mode; twins and variants count) until it has three clean answers. If the student stops sooner, its first review simply comes sooner.
- **Later days.** Then about three reviews, one clean answer each, spaced to fit the days left before the exam (gap ≈ 20–40 % of the days remaining, at least one day). Without an exam date use 1, 3, 7 days. A miss in review shortens the next gap.
- Reviews prefer a twin or variant the student has not seen most recently, and use the post-test format (recall before options).
- **Leeches.** A concept missed in three different sessions goes to its workshop or to smaller items, and the report asks whether it is being confused with a sibling concept.
- **Daily limit.** Compare the days left × the questions a day the student can do with what the schedule needs: about 5 questions per concept (pre-test, post-test, three reviews), more when it is missed. If it does not fit, trade in this order: a concept that was clean on the first try gets one later review instead of three; a missed one comes back the next day instead of repeating until three clean answers; reviews take at most about two thirds of the day, the rest is new material; among due concepts, the most missed go first, then the longest overdue. Show how many were carried over. The limit is soft: the home screen says today is done, nothing locks, and the student can change the number.
- The home screen's "next step" shows today's reviews first. A concept is "ready" after its reviews are done.

## The report analyses itself

A student playing alone needs the game to tell them what to do. Top to bottom:

1. **Mastery per chapter** from clean answers; dashes for unplayed chapters.
2. **Today's reviews** with a start button, and how many concepts are ready, learning or new.
3. **Study plan**: the weakest concepts (top ~8), each with chapter, **"Read: pages"**, the key explanation, and why it is listed. Rank by: missed in post-test or review > wrong without "I guessed" (likely misconception) > right answer, wrong reason > guessed > needed hints > missed only in the pre-test and clean since. Halve a concept's weight once it is clean in a later session.
4. **Practise my mistakes**: every wrong, guessed or hinted question, untimed.
5. **Workshop tips**: the step type with most misses in each workshop and its page, or "not played yet".
6. **Cheat-sheet draft**: the top ~10 weak concepts as `• concept (pages): key fact`, with a copy button (LaTeX source for formulas). If the exam allows a handwritten sheet, say so.
7. **Full text report** in a collapsed section with a copy button, for students who want to discuss it with an AI.
8. An empty state when nothing is answered yet.

## Saving

Students lose progress more often than you expect (cleared browser, private window, another device). Make saving visible and boring:

- Save after every answer to `localStorage`, wrapped in try/catch; render fine without it. Stamp the save time.
- Show where progress lives in the top bar (account, this browser only, needs backup), and remind every ~10 answers to back up when there is no account save.
- A save page: where progress is kept and what loses it, last backup time, download a backup file, a save code to copy, import from file or code, reset with a two-step confirm.
- Downloads may be blocked in sandboxed pages: use the host's download capability with a timeout of a few seconds, else copy the save code to the clipboard, else send the student to the save page. Mark the backup time only when one of these worked.
- When fields are added, fill defaults in one `fix()` run after every load and import. Never change the storage key.
- **Upgrading old saves.** Run an upgrade once, behind a version number in the save. If old scores were weighted (hints, guesses), recover the unweighted score before deciding what was clean, and keep the stars earned under the old rule as a floor. Load the save only after everything the upgrade uses is defined. If loading or upgrading throws, keep the original string under a separate key and do not save over the old progress: a caught error that leaves an empty save wipes everything at the next answer.
- **Per-user cloud save**, when the host offers it (check its current docs): never write before the first read has answered (a timeout or a cached empty read does not mean nothing is stored); on load keep whichever save has more answers, the newer on a tie; debounce writes and keep one in flight; after import or reset, upload at once. Tell the student the save is private to them.

## Adding questions after release

Students are often mid-way through:

- Never rename or delete a question id or workshop key. Mark new questions (e.g. `nw:1`).
- Compute stars, unlocks and badges over all questions and over the old ones only, and keep the better result, so a student never loses a star because the bank grew.
- For a chapter the student has already read, new questions go into the post-test and the review queue, not the pre-test: a prequestion only helps before reading.
- Append new calculation generators after the old ones; with a shared seeded generator, inserting one changes the numbers of old questions under the same ids.
- Test by loading a half-finished save from before the change and comparing stars, unlocks, badges, currency and the review queue.
