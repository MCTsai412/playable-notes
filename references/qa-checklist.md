# QA checklist

Play the game in a real browser before delivering. Then give screenshots (desktop ~1400px wide, phone ~375px, light and dark) and this list to a separate agent; do not grade your own visuals.

## Bugs that happened in the original game (check each)

- **Exit button that does nothing.** A quit "✕" linked to the page the student was already on (`href="#ch1"` while the hash was `#ch1`), so no `hashchange` fired and nothing happened. Any link that may point to the current route needs a click handler that re-renders. Label exits in words ("Save & exit").
- **Desktop layout that looks like a stretched phone.** Everything below the map stacked in one narrow column and the left half of the screen stayed empty. On wide screens, use the width: two columns that end at about the same height, or a sticky map; then reorder to one column on phones (CSS `order` with `display:contents` works).
- **Pictures that gave away answers.** A "noise" question showed a picture labelled "outlier"; a box plot showed percentile labels; an XOR question showed a hidden layer; a mixed question's picture said "labels → classify". Choose pictures from the scenario text only and strip labels that name concepts.
- **Home stuck on "Loading…".** A `const` was used before its declaration (temporal dead zone) in the render function. Any script error blanks the page: test with the console open.
- **Toasts covering buttons.** Give toasts `pointer-events:none`, keep them one line (`white-space:nowrap`, ellipsis), and fade after ~2 s.
- **Flex children shrinking icons.** SVG icons inside flex rows collapsed to dots; set `flex:none` on them.
- **Labels in a crowded top bar.** On phones, keep the top bar to icons and short numbers.
- **Dark marker on a dark theme.** A black marker on a dark colour theme was invisible; give markers and characters a light outline or halo, and test every theme the student can pick.
- **Invalid markup** like `<a><li>` inside lists breaks layout in some browsers.

## Problems found in later games (check each)

- **Whole groups of concepts with no question.** Found only by comparing the slides with the bank afterwards. Run the coverage gate in `question-design.md` before delivery.
- **Check and Next looked alike.** A student pressed the wrong one and reported the workshop as stuck. Make them visibly different.
- **Full-width digits judged wrong.** Input methods type `３` and `，`; `+value` becomes `NaN`. Convert full-width characters before checking.
- **Input tables hidden off-screen on phones.** A 17-column table scrolled sideways, so it looked filled in when it was not. Wrap input cells.
- **Page citations off by two.** A damaged PDF gave different page counts in two PDF libraries, so every citation after page 15 pointed to the wrong page. Compare the `PAGE n` markers with the page numbers printed on the slides.
- **A common-slip value equal to the answer**, or two slips with the same value. Filter them at build time (see `math-and-calculation.md`).
- **Formulas shipped as raw LaTeX** because a conversion failed silently. Make conversion errors fail the build.
- **A picture matched by keyword to the wrong concept** (a correlation question showed a cosine-angle picture). Let each question name its picture explicitly instead of guessing from words.
- **Low contrast in the light theme** (disabled buttons, grey text, amber buttons). Measure contrast with a script rather than judging from small screenshots.
- **Large single files** may not open from `file://` in some preview browsers; test on a localhost server.

## When the student reports a bug

Ask for the symptom before changing code: which screen and step, what they pressed, what the screen said, phone or computer, and a screenshot if possible. Reproduce it with their kind of save and device width. If it cannot be reproduced, say so; do not claim a root-cause fix for a guess.

## Play-through

- [ ] Start screen shows the next step clearly; a first-time player knows what to press.
- [ ] Each chapter: pre-test → read pages → post-test runs end to end; end screen shows score, rewards and what next.
- [ ] Two-stage scoring: both right = 1; anything else = 0; right but marked "I guessed" = 0.5 and the question returns later.
- [ ] Free response: model answer appears, self-grade works.
- [ ] Every workshop: chapter and pages shown; earlier steps stay visible with their reasons; every step has hints; the recap appears at the end; rounds finish and reward.
- [ ] Every workshop is driven from first to last step by a script at phone width (~375px), once with full-width digits.
- [ ] Hint ladder opens layer by layer on questions and workshop steps; the report counts hinted answers as weaker.
- [ ] Coverage matrix has no concept with zero questions and no reason.
- [ ] Math (if any): formulas render on desktop and phone without overflow; numeric answers accept tolerance and simple expressions; each slip message appears for its value.
- [ ] Questions added after release: an old half-finished save loads, and its stars, unlocks, badges, currency and items are unchanged.
- [ ] Items / power-ups do what their description says.
- [ ] Timed mode: locked message before enough answers; timer pauses on a miss; exit works and stops the timer.
- [ ] Practise-my-mistakes: only weak questions, marks fixed ones, exit returns to the report.
- [ ] Report: empty state; mastery bars; study plan with pages; copy buttons work or fall back.
- [ ] Save: reload keeps progress; backup download or code copy works; import restores; reset asks twice.
- [ ] No console errors on any route.

## Look

- [ ] Desktop wide screen uses its width; nothing important is pushed far down.
- [ ] Phone: no horizontal scroll, text ≥ 13px, buttons ≥ 44px tall, top bar not clipped.
- [ ] Dark mode: every text, marker and chart readable.
- [ ] Picture per question renders and does not hint the answer.
- [ ] The look matches the concept pitch, and differs from the example game.
