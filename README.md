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
- **Progress counts what the student did unaided.** A step reached by revealing the answer is "seen", not learned, and comes back later.
- **Never punish.** No lost progress, no locked content, no forced timers, nothing lost by missing a day.
- **No personal data** in the game unless the student asks for it.

## References

The learning core follows these studies and reviews. A rule in the skill that is a design choice rather than a research finding (for example the default review gaps of 1, 3 and 7 days) is written as an example.

- **Practice testing and spacing.** Donoghue & Hattie (2021), [A meta-analysis of ten learning techniques](https://www.frontiersin.org/articles/10.3389/feduc.2021.581216/full). Rowland (2014), [The effect of testing versus restudy on retention](https://courseware.epfl.ch/assets/courseware/v1/fdde2f0aa590bf3b1324077a6bf1540c/asset-v1%3AEPFL%2BDEMO%2B2020%2Btype%40asset%2Bblock/Rowland2014-meta-analysis.pdf). Rawson & Dunlosky (2011), [Optimizing schedules of retrieval practice](https://doi.org/10.1037/a0023956). Cepeda et al. (2008), [Spacing effects in learning: a temporal ridgeline of optimal retention](https://doi.org/10.1111/j.1467-9280.2008.02209.x).
- **Transfer to new questions.** Pan & Rickard (2018), [Transfer of test-enhanced learning](https://sc-pan.github.io/pdf/PR_2018.pdf).
- **Pre-tests.** St. Hilaire, Chan & Ahn (2024), [A meta-analysis of the pretesting effect](https://doi.org/10.3758/s13423-023-02353-8).
- **Interleaving.** Brunmair & Richter (2019), [Similarity matters: a meta-analysis of interleaved learning](https://doi.org/10.1037/bul0000209).
- **Feedback.** Van der Kleij, Feskens & Eggen (2015), [Effects of feedback in a computer-based learning environment](https://people.acer.org/en/publications/effects-of-feedback-in-a-computer-based-learning-environment-on-s/). Butler, Godbole & Marsh (2012), [Explanation feedback is better than correct answer feedback](https://scholars.duke.edu/publication/746629). Butler, Karpicke & Roediger (2008), [Feedback increases retention of low-confidence correct responses](https://learninglab.psych.purdue.edu/downloads/2008/2008_Butler_Karpicke_Roediger_JEPLMC.pdf). Metcalfe (2017), [Learning from errors](https://pubmed.ncbi.nlm.nih.gov/27648988/). Roediger & Marsh (2005), [The positive and negative consequences of multiple-choice testing](https://profiles.wustl.edu/en/publications/the-positive-and-negative-consequences-of-multiple-choice-testing/).
- **Self-assessment of free responses.** Nederhand et al. (2018), [Improving calibration over texts by providing standards](https://repub.eur.nl/pub/109964/REPUB_109964-OA.pdf).
- **Workshops, hints and gaming the system.** Baker et al. (2004), [Off-task behavior in the Cognitive Tutor classroom](https://hci.rwth-aachen.de/materials/conferences/CHI2004/1p383.pdf). Koedinger & Aleven (2007), [Exploring the assistance dilemma in experiments with Cognitive Tutors](https://pslcdatashop.web.cmu.edu/KDDCup/FAQ/Koedinger-Aleven-EPR-07.pdf). VanLehn (2011), [The relative effectiveness of human tutoring, intelligent tutoring systems, and other tutoring systems](https://eric.ed.gov/?id=EJ946764). Bisra et al. (2018), [Inducing self-explanation: a meta-analysis](https://www.Gwern.net/doc/psychology/spaced-repetition/2018-bisra.pdf). Renkl et al. (2002), [From example study to problem solving: smooth transitions help learning](https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_journals_614387414). van Gog, Kester & Paas (2011), [Effects of worked examples, example-problem, and problem-example pairs](https://repub.eur.nl/pub/26205). Kalyuga (2007), [Expertise reversal effect](https://link.springer.com/article/10.1007/s10648-007-9054-3). Roschelle et al. (2016), [Online mathematics homework increases student achievement](https://www.sri.com/publication/education-learning-pubs/online-mathematics-homework-increases-student-achievement/).
- **Rewards and gamification.** Sailer & Homner (2020), [The gamification of learning: a meta-analysis](https://link.springer.com/article/10.1007/s10648-019-09498-w). Deci, Koestner & Ryan (1999), [A meta-analytic review of experiments examining the effects of extrinsic rewards on intrinsic motivation](https://leeds-faculty.colorado.edu/dahe7472/deci%201999.pdf). Cerasoli, Nicklin & Ford (2014), [Intrinsic motivation and extrinsic incentives jointly predict performance](https://pubmed.ncbi.nlm.nih.gov/24491020/).
- **Question quality.** Haladyna, Downing & Rodriguez (2002), [A review of multiple-choice item-writing guidelines](https://bookdown.org/stefanmosjos/manualesitems/_book/haladyna-2002.html).

## Course material and copyright

Games made with this skill are built from your teachers' material. Use them for your own study, or share them with classmates where your course allows it. Do not publish them without permission. The example game shown above was built from a graduate data-mining course; its questions are not included in this repository.

## Feedback

Issues and pull requests are welcome, especially reports of games that looked too much like earlier ones, or questions that drifted from the source material.

## License

[MIT](LICENSE)
