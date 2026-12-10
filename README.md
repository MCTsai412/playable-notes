# playable-notes

A Claude skill that turns your course material (lecture slides, notes, textbook chapters, past exams) into a fun, single-file review game, with a **different game for every course**.

Give it the PDFs and say something like "make me a review game for my final" or 「把講義做成複習遊戲」. The agent reads the material, proposes a game concept that fits the subject (a diagnostic clinic for pharmacology, a newsroom for history, a kitchen of methods for machine learning…), writes questions in the style of your real exam, builds the game as one HTML file and checks it before handing it over.

## What stays the same in every game

These are what make the game improve your grade, so the skill keeps them fixed:

- **Retrieval with reasons**: pick the answer, then the reason. Both must be right.
- **"I guessed"** toggle: honest guesses count half and come back later.
- **Pre-test → read the pages → post-test**, with new scenarios for the same concepts.
- **Every fact comes from your material, with a page number**, checked by a second model; unverifiable questions are dropped.
- **Hands-on workshops** for procedures you must do by hand on the exam.
- **Pictures that never give away the answer.**
- **A report that analyses itself**: a study plan with pages to re-read, a mistakes mode and a cheat-sheet draft.
- **Visible saving** with backup reminders, plus per-user cloud save where the host offers it.

## What changes every time

The world and your role, how progress is shown, what one round feels like, what you earn and what it buys, and the art direction. See `references/game-concepts.md`.

## Install

- **Claude Code**: copy this folder to `~/.claude/skills/playable-notes/`.
- **Claude.ai / Claude desktop**: zip the folder (or use the `.skill` package from Releases) and upload it under Settings → Capabilities → Skills.

## Files

```
SKILL.md                         workflow and hard rules
references/game-concepts.md      inventing a concept; the variation deck; seeds
references/question-design.md    two-stage questions, pre/post pairs, workshops, verification
references/motivation.md         reward mechanics as purposes, anti-frustration rules
references/report-and-save.md    self-analysing report, saving and backup
references/qa-checklist.md       what to test, including bugs that really happened
```

## Example

<!-- TODO: screenshots of the Data Mining review game (desktop + phone) go here. Screenshots only; the game's questions are not published. -->


## A note on course material

Games made with this skill are built from your teachers' material. Keep them for your own study, or share them with classmates where your course allows it; don't publish them widely without permission.

## License

MIT, see `LICENSE`.
