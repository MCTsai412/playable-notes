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
| An "I guessed" toggle that costs nothing and sends the concept to review | How progress is shown |
| Pre-test → read the cited pages → post-test with new scenarios | What one round feels like (the core loop) |
| Weak concepts come back on later days, spaced to fit the exam date | |
| Explanations that say why the chosen option is wrong, not only what is right | |
| Every fact taken from the material, with a page citation, checked by a second model | What the player earns and what it is for |
| Every concept in the material covered, checked with a coverage matrix | |
| A hint ladder on every question and workshop step; progress counts only what was done unaided | |
| For math courses: rendered formulas, numeric answers with tolerance, answers computed by code | |
| Hands-on workshops: each step done and justified by its rule, support fading from the worked example | Art direction: palette, type, drawing style |
| A self-analysing report: today's reviews, weakest concepts, pages to re-read, a mistakes mode, a cheat-sheet draft | |
| Visible saving, backup reminders and optional per-user cloud save | |

The fixed layer is what improves exam results. The variable layer is what keeps a student coming back.

## How it works

1. **Read the material**, list every concept page by page, and write a fact sheet in which every item carries a page citation. Past exams are studied for question style.
2. **Ask a few questions** (exam date and format, scope, language, device), or infer them when the student says "just make it".
3. **Invent a concept** using a variation deck of five axes, and pitch it in 4–6 lines before building.
4. **Write and verify the questions**, covering every concept in the list. On larger courses, writers work one chapter each in parallel and a second writer adds the wrong options. A script checks for answer giveaways (such as the correct option being the longest too often), and a separate model checks every keyed answer and citation against the source text. Anything that fails is fixed or dropped.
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
├── SKILL.md                         workflow, who does what, hard rules
├── LICENSE
├── docs/                            README screenshots
├── scripts/
│   └── cue_check.py                 answer-giveaway checks on the question bank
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
- **Progress counts what the student did unaided.** A step reached by revealing the answer is "seen", not learned, and comes back later.
- **Never punish.** No lost progress, no locked content, no forced timers, nothing lost by missing a day.
- **No personal data** in the game unless the student asks for it.

## References

The learning core follows these studies and reviews. A rule in the skill that is a design choice rather than a research finding (for example the default review gaps of 1, 3 and 7 days) is written as an example.

- **Practice testing and spacing.** Donoghue & Hattie (2021), [A meta-analysis of ten learning techniques](https://doi.org/10.3389/feduc.2021.581216). Rowland (2014), [The effect of testing versus restudy on retention: a meta-analytic review of the testing effect](https://doi.org/10.1037/a0037559). Rawson & Dunlosky (2011), [Optimizing schedules of retrieval practice for durable and efficient learning: how much is enough?](https://doi.org/10.1037/a0023956) Cepeda et al. (2008), [Spacing effects in learning: a temporal ridgeline of optimal retention](https://doi.org/10.1111/j.1467-9280.2008.02209.x).
- **Transfer to new questions.** Pan & Rickard (2018), [Transfer of test-enhanced learning: meta-analytic review and synthesis](https://doi.org/10.1037/bul0000151).
- **Pre-tests.** St. Hilaire, Chan & Ahn (2024), [Guessing as a learning intervention: a meta-analytic review of the prequestion effect](https://doi.org/10.3758/s13423-023-02353-8).
- **Interleaving.** Brunmair & Richter (2019), [Similarity matters: a meta-analysis of interleaved learning and its moderators](https://doi.org/10.1037/bul0000209).
- **Feedback.** Van der Kleij, Feskens & Eggen (2015), [Effects of feedback in a computer-based learning environment on students' learning outcomes: a meta-analysis](https://doi.org/10.3102/0034654314564881). Butler, Godbole & Marsh (2013), [Explanation feedback is better than correct answer feedback for promoting transfer of learning](https://doi.org/10.1037/a0031026). Butler, Karpicke & Roediger (2008), [Correcting a metacognitive error: feedback increases retention of low-confidence correct responses](https://doi.org/10.1037/0278-7393.34.4.918). Metcalfe (2017), [Learning from errors](https://doi.org/10.1146/annurev-psych-010416-044022). Roediger & Marsh (2005), [The positive and negative consequences of multiple-choice testing](https://doi.org/10.1037/0278-7393.31.5.1155).
- **Self-assessment of free responses.** Nederhand et al. (2018), [Improving calibration over texts by providing standards both with and without idea-units](https://doi.org/10.1080/20445911.2018.1513005).
- **Workshops, hints and gaming the system.** Baker et al. (2004), [Off-task behavior in the Cognitive Tutor classroom: when students "game the system"](https://doi.org/10.1145/985692.985741). Koedinger & Aleven (2007), [Exploring the assistance dilemma in experiments with Cognitive Tutors](https://doi.org/10.1007/s10648-007-9049-0). VanLehn (2011), [The relative effectiveness of human tutoring, intelligent tutoring systems, and other tutoring systems](https://doi.org/10.1080/00461520.2011.611369). Bisra et al. (2018), [Inducing self-explanation: a meta-analysis](https://doi.org/10.1007/s10648-018-9434-x). Renkl et al. (2002), [From example study to problem solving: smooth transitions help learning](https://doi.org/10.1080/00220970209599510). van Gog, Kester & Paas (2011), [Effects of worked examples, example-problem, and problem-example pairs on novices' learning](https://doi.org/10.1016/j.cedpsych.2010.10.004). Kalyuga (2007), [Expertise reversal effect and its implications for learner-tailored instruction](https://doi.org/10.1007/s10648-007-9054-3). Roschelle et al. (2016), [Online mathematics homework increases student achievement](https://doi.org/10.1177/2332858416673968).
- **Rewards and gamification.** Sailer & Homner (2020), [The gamification of learning: a meta-analysis](https://doi.org/10.1007/s10648-019-09498-w). Deci, Koestner & Ryan (1999), [A meta-analytic review of experiments examining the effects of extrinsic rewards on intrinsic motivation](https://doi.org/10.1037/0033-2909.125.6.627). Cerasoli, Nicklin & Ford (2014), [Intrinsic motivation and extrinsic incentives jointly predict performance: a 40-year meta-analysis](https://doi.org/10.1037/a0035661).
- **Question quality.** Haladyna, Downing & Rodriguez (2002), [A review of multiple-choice item-writing guidelines for classroom assessment](https://doi.org/10.1207/s15324818ame1503_5).

## Course material and copyright

Games made with this skill are built from your teachers' material. Use them for your own study, or share them with classmates where your course allows it. Do not publish them without permission. The example game shown above was built from a graduate data-mining course; its questions are not included in this repository.

## Feedback

Issues and pull requests are welcome, especially reports of games that looked too much like earlier ones, or questions that drifted from the source material.

## License

[MIT](LICENSE)
