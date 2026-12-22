# QA checklist

Play the game in a real browser before delivering. Then give screenshots (desktop ~1400px wide, phone ~375px, light and dark) and this list to a separate agent; do not grade your own visuals. Headless browsers set to a narrow window often crop the right edge, which a viewer may mistake for overflow: take phone shots of the page inside a 375px iframe with a margin around it, at full page height. Check overflow with a script (`scrollWidth` against the width) before giving the shots and after each fix, and confirm every reported failure that way before fixing it.

## Problems that happened in earlier games (check each)

- **Whole groups of concepts with no question**, found only by comparing the slides with the bank afterwards. Run the coverage gate.
- **Page citations off by two**: a damaged PDF gave different page counts in two PDF libraries. Compare `PAGE n` markers with the page numbers printed on the slides.
- **Pictures that gave away answers** (a "noise" question with a picture labelled "outlier"; a picture matched by keyword to the wrong concept). Let each question name its picture, from the scenario only, with no labels that name concepts.
- **A workshop reported as stuck** because Check and Next looked alike. Make them clearly different, and keep Next disabled until the step passes.
- **Inputs judged wrong**: input methods for Chinese and Japanese type full-width digits and punctuation (`３`, `，`). Convert them before checking, and submit on Enter.
- **Input tables hidden off-screen on phones**: a 17-column table scrolled sideways and looked filled in. Wrap input cells.
- **An exit button that did nothing** (a link to the current route fires no `hashchange`). Every screen needs a working, labelled way out.
- **A blank page or "Loading…" forever** from one script error. Test every route with the console open.
- **Desktop layout like a stretched phone.** Use the width on wide screens; reorder to one column on phones.
- **Formulas shipped as raw LaTeX**, or **a slip value equal to the answer**. Both must fail the build.
- **Low contrast** in one theme (disabled buttons, grey text, markers on dark backgrounds). Measure contrast with a script, in every theme the student can pick.
- **Large single files** may not open from `file://` in some preview browsers; test on localhost.

## When the student reports a bug

Ask for the symptom before changing code: which screen and step, what they pressed, what the screen said, phone or computer, and a screenshot if possible. Reproduce it with their kind of save and device width. If it cannot be reproduced, say so; do not claim a root-cause fix for a guess.

## Play-through

- [ ] Start screen shows the next step clearly, today's reviews first.
- [ ] Each chapter: pre-test → read pages → post-test runs end to end; end screen shows score, rewards and what next.
- [ ] Two-stage scoring: both right = credit; the report shows which stage failed.
- [ ] Post-test and review items ask for the answer before showing options.
- [ ] "I guessed" never lowers the score and puts the concept in the review queue.
- [ ] Explanations say why the chosen wrong option is wrong.
- [ ] Hint ladder: layers 1–3 on request; a missed choice question shows its explanation and moves on; a missed numeric question or workshop step opens the next layer, with layer 4 only after an attempt following layer 3; an answer that used layer 3 or 4 is not counted as mastered.
- [ ] Free response: idea units to tick; "partly" is not mastered.
- [ ] Every workshop: subgoal rail with pages; each step asks for its reason; revealed steps must be re-entered and come back later; rounds fade from the worked example to blank problems; the recap asks for the subgoal order first.
- [ ] Every workshop is driven from first to last step by a script at phone width (~375px), once with full-width digits.
- [ ] Review queue: move the clock forward a day (or edit the save) and check that due concepts appear, a miss shortens the gap, stars and shop unlocks count only clean answers, and the next chapter opens after the pre-test even when it went badly.
- [ ] Math (if any): formulas render on desktop and phone without overflow; numeric answers accept tolerance and simple expressions; each slip message appears for its value.
- [ ] Questions added after release: an old half-finished save loads, and its stars, unlocks, badges, currency and review queue are unchanged.
- [ ] Speed round (if any): locked until concepts are mastered; timer pauses on a miss; exit stops the timer.
- [ ] Report: empty state; mastery bars; today's reviews; study plan with pages; copy buttons work or fall back.
- [ ] Save: reload keeps progress; backup download or code copy works; import restores; reset asks twice.
- [ ] Failed upgrade: force an error while an old save loads; the old progress is still there after a reload and another answer.
- [ ] Daily limit (if set): reviews leave room for new material, carried-over concepts are counted, and nothing locks when the limit is reached.
- [ ] No console errors on any route.

## Look

- [ ] Desktop wide screen uses its width; nothing important is pushed far down.
- [ ] Phone: no horizontal scroll, text ≥ 13px, buttons ≥ 44px tall, top bar not clipped (icons and short numbers only).
- [ ] Every theme: every text, marker and chart readable.
- [ ] No picture hints the answer.
- [ ] The look matches the concept pitch and differs from the example game.
