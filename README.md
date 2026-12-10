# playable-notes

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Agent Skill](https://img.shields.io/badge/Claude-Agent%20Skill-d97757)

**Turn course material into a review game designed for that course.**

`playable-notes` is an [Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) for Claude. Give it your lecture slides, notes, textbook chapters or past exams, and it builds a single-file HTML game for exam review. Every question is grounded in your material and cites its page. The game concept is invented for each course rather than copied from a template, so a pharmacology deck and a statistics deck should not produce the same game with only the words changed.

<p align="center">
  <img src="docs/example-map.png" alt="Home screen of an example game: a sea chart with one island per chapter, a player profile, the next pre-test and side-quest workshops" width="49%">
  <img src="docs/example-shop.png" alt="Shop screen of the same game, where coins buy cosmetic hats and outfits" width="49%">
</p>
<p align="center"><sub>One game the skill produced for a graduate data-mining course. Games for other courses use a different world, loop and look.</sub></p>

## Why

Most "gamified" study tools wrap the same quiz in the same points-and-badges shell, and the novelty wears off quickly. This skill separates two layers:

| Fixed in every game: the learning core | Different in every game: the game layer |
|---|---|
| Two-stage questions: choose the answer, then the reason | World and the player's role |
| An "I guessed" toggle: guessed answers count half and return later | How progress is shown |
| Pre-test → read the cited pages → post-test with new scenarios | What one round feels like (the core loop) |
| Every fact taken from the material, with a page citation, checked by a second model | What the player earns and what it is for |
| Every concept in the material covered, checked with a coverage matrix | |
| A hint ladder on every question and workshop step, so no one is stuck with trial and error | |
| For math courses: rendered formulas, numeric answers with tolerance, answers computed by code | |
| Hands-on workshops for procedures the exam asks you to do by hand | Art direction: palette, type, drawing style |
| Pictures chosen from the scenario, never from the answer | |
| A self-analysing report: weakest concepts, pages to re-read, a mistakes mode, a cheat-sheet draft | |
| Visible saving, backup reminders and optional per-user cloud save | |

The fixed layer is what improves exam results. The variable layer is what keeps a student coming back.

## How it works

1. **Read the material**, list every concept page by page, and write a fact sheet in which every item carries a page citation. Past exams are studied for question style.
2. **Ask a few questions** (exam date and format, scope, language, device), or infer them when the student says "just make it".
3. **Invent a concept** using a variation deck of five axes, and pitch it in 4–6 lines before building.
4. **Write and verify the questions**, covering every concept in the list. A separate model checks every keyed answer and citation against the source text, and anything that fails is fixed or dropped.
5. **Build workshops** for hand-worked procedures such as algorithms, derivations and calculations.
6. **Add pictures, rewards, the report and saving**, all following the rules in `references/`.
7. **Build, play-test and check** against a QA checklist that lists bugs found in real games, then deliver.

## Installation

**Claude Code**

```bash
git clone https://github.com/MCTsai412/playable-notes ~/.claude/skills/playable-notes
```

**Claude.ai / Claude desktop app**

Download this repository as a ZIP and upload it under **Settings → Capabilities → Skills**.

## Usage

Put your course files in the working folder (or attach them) and ask in your own words, for example:

> Here are my lecture slides and last year's midterm. Make me a review game for the final on Friday.

> 把這學期的講義做成複習遊戲，期末考是選擇題加簡答。

The skill also triggers on requests such as "gamify my notes", "make a quiz game for my course" or 「考前練習」. Expect the agent to ask a short round of questions and, if you are around, to show you a game pitch before it builds.

## Repository structure

```
playable-notes/
├── SKILL.md                         workflow and hard rules
└── references/
    ├── game-concepts.md             finding a concept; the variation deck; seeds
    ├── question-design.md           coverage gate, two-stage questions, hint ladder, workshops, verification
    ├── math-and-calculation.md      formulas, math display, numeric answers, code-checked calculations
    ├── motivation.md                reward mechanics written as purposes; anti-frustration rules
    ├── report-and-save.md           self-analysing report; saving, backup and cloud save
    └── qa-checklist.md              what to test before delivery, including recurring bugs
```

## Design principles

- **Facts only from the material, with pages.** A review game that teaches one wrong fact costs more than it gains.
- **The exam's style beats the game's style.** If the teacher writes scenario questions, so does the game.
- **Never punish.** No lost progress, no locked content, no forced timers.
- **No personal data** in the game unless the student asks for it.

## Course material and copyright

Games made with this skill are built from your teachers' material. Use them for your own study, or share them with classmates where your course allows it. Do not publish them without permission. The example game shown above was built from a graduate data-mining course; its questions are not included in this repository.

## Feedback

Issues and pull requests are welcome, especially reports of games that looked too much like earlier ones, or questions that drifted from the source material.

## License

[MIT](LICENSE)
