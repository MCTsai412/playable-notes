# Math and calculation courses

Read this when the exam asks students to calculate, derive or prove: statistics, signal or image processing, physics, engineering, finance. Two-stage multiple choice alone does not train what these exams grade, and model-checked arithmetic is not safe enough.

## Formulas in the source

- PDF text extraction flattens formulas (fractions, sub- and superscripts, integrals become strings like `∫ ∞ −∞ g(t)e−j2πftdt`). Rewrite every formula in the fact sheet as LaTeX. This is a transcription, so it can be wrong: render the pages that hold formulas to images and have a vision-capable checker compare each LaTeX formula with the page picture.
- Slides contain typos and disagree with textbooks (a sign flipped, `∩` printed for `⊕`, `1/N` and `1/(N−1)` mixed). Keep a list of these. In the game, teach the slide's version, and when the slide is plainly a typo add one sentence with the standard form to the explanation, labelled "Inference — not stated in the material" (the question itself still uses only the material), and show the list to the student as a pre-exam warning.

## Showing math

- Write formulas in the question bank as LaTeX (`$...$`) and convert them at build time, for example to MathML (supported by current Chrome, Firefox and Safari; no runtime library), or inline KaTeX if the host needs it. Make an unconvertible formula fail the build, or broken formulas silently ship as raw strings.
- Escape `<` inside JSON or script blocks.
- Long fractions and matrices must not overflow a phone screen: let them wrap or scroll inside their own box.
- Keep the LaTeX source beside the rendered form; the cheat-sheet draft and copy buttons should use the LaTeX, because the text content of MathML is an unreadable run of symbols.

## Numeric answers

- Each numeric step stores `ans`, a relative tolerance and an absolute floor; accept when `|x − ans| ≤ max(tol_rel·|ans|, tol_abs)`. Default 1 % relative; integer answers get a small absolute tolerance; answers near zero always need the absolute floor.
- Accept simple expressions (`2.355*3`, `sqrt(2*ln(2))*1.5`) with a whitelist parser, never `eval`. Accept full-width digits and punctuation (converted to half-width) and Enter to submit.
- Ask in step 2 whether a calculator is allowed: it decides whether answers are decimals or exact forms.
- **Common-slip messages.** A slip is a typical wrong value for a step. List the slips for a step (σ instead of σ², half width instead of full width, adding σ instead of variances, correlation instead of convolution, N instead of N−1) with a targeted message. When the student types exactly that value, say what they probably did, not just "wrong". A build check must drop any slip that falls inside the answer's tolerance or duplicates another slip.

## Answers come from code, not from a model

- Write each calculation question as a generator: a function `(rng, i) → question` with a fixed seed, so builds are reproducible.
- Compute every answer two independent ways (closed form and a numerical method: sampling, numeric convolution, finite differences, brute-force sums, Monte Carlo). If they disagree, the build fails. Keep the log.
- Pick hand-friendly parameters (small integers, round σ values) and re-draw degenerate cases (a symmetric kernel that makes correlation equal convolution, ties that make two methods indistinguishable, empty clusters).
- Make several variants per template and split them between pre-test and post-test, so the pair is "same concept, new numbers". Mix tiers: early variants split the calculation into checked steps, later ones ask only for the final answer. When a student misses a final-answer variant, offer the stepped version instead of locking anything.
- The model checker still reads the questions, but its job changes: does the formula match the slide, is the page right, does the explanation stay within the material, and do a spot check by hand.

## Question types for derivations

- **Order the steps**: shuffled lines of a derivation from the homework or slides; the student puts them in order. Store alternative valid orders (`alt`) when two steps commute.
- **Find the wrong line**: a worked derivation with one plausible error (a dropped square, a sign, a wrong limit); the student picks the line and the reason.
- Both are easier to start than a blank derivation and train the logic the exam grades.

## Hints

Use the hint ladder in `question-design.md` on every calculation question; generate the layers from the template (formula and page → first step → expression with numbers substituted → full solution) rather than writing them by hand.
