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

## Play-through

- [ ] Start screen shows the next step clearly; a first-time player knows what to press.
- [ ] Each chapter: pre-test → read pages → post-test runs end to end; end screen shows score, rewards and what next.
- [ ] Two-stage scoring: both right = 1; anything else = 0; right but marked "I guessed" = 0.5 and the question returns later.
- [ ] Free response: model answer appears, self-grade works.
- [ ] Every workshop: each step is checked, wrong steps show the right value, rounds finish and reward.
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
