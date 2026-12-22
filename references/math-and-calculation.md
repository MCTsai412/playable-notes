# Math and calculation courses

Read this when the exam asks students to calculate, derive or prove: statistics, signal or image processing, physics, engineering, finance. Two-stage multiple choice alone does not train what these exams grade, and model-checked arithmetic is not safe enough.

## Formulas in the source

- PDF text extraction flattens formulas (fractions, sub- and superscripts, integrals become strings like `∫ ∞ −∞ g(t)e−j2πftdt`). Render the pages that hold formulas to images and write each formula in the fact sheet as LaTeX from the picture, not from the extracted text. A transcription can still be wrong, so have a vision-capable checker compare each LaTeX formula with its page picture.
- Slides contain typos and disagree with textbooks (a sign flipped, `∩` printed for `⊕`, `1/N` and `1/(N−1)` mixed). Keep a list. Teach the slide's version; when the slide is plainly a typo, add one sentence with the standard form to the explanation, labelled "Inference — not stated in the material", and show the list to the student as a pre-exam warning.

## Showing math

Write formulas as LaTeX in the bank and convert them at build time (MathML needs no runtime library; KaTeX if the host needs it). Formulas must be readable on a phone without overflowing, a formula that fails to convert must fail the build, and copy buttons and the cheat sheet use the LaTeX source.

## Numeric answers

- Each numeric step stores `ans`, a relative tolerance and an absolute floor; accept when `|x − ans| ≤ max(tol_rel·|ans|, tol_abs)`. Default 1 % relative; integer answers get a small absolute tolerance; answers near zero always need the absolute floor.
- Accept simple expressions (`2.355*3`, `sqrt(2*ln(2))*1.5`) with a whitelist parser, never `eval`.
- Ask in step 2 whether a calculator is allowed: it decides whether answers are decimals or exact forms.
- **Common-slip messages.** A slip is a typical wrong value for a step (σ instead of σ², half width instead of full width, adding σ instead of variances, correlation instead of convolution, N instead of N−1). When the student types exactly that value, say what they probably did, not just "wrong". A build check must drop any slip inside the answer's tolerance or equal to another slip.

## Answers come from code, not from a model

- Write each calculation question as a generator `(rng, i) → question` with a fixed seed, so builds are reproducible.
- Compute every answer two independent ways (closed form and a numerical method: sampling, numeric convolution, finite differences, brute-force sums, Monte Carlo). If they disagree, the build fails. Keep the log.
- Pick hand-friendly parameters and re-draw degenerate cases (a symmetric kernel that makes correlation equal convolution, ties that make two methods indistinguishable, empty clusters).
- Make several variants per template and split them between pre-test, post-test and review, so each is "same principle, new numbers". Early variants split the calculation into checked steps, later ones ask only for the final answer, which is how the support fades. When a student misses a final-answer variant, offer the stepped version instead of locking anything.
- The model checker still reads the questions: does the formula match the slide, is the page right, does the explanation stay within the material; plus a spot check by hand.

## Question types for derivations

- **Order the steps**: shuffled lines of a derivation from the homework or slides; the student puts them in order. When steps commute, store the other valid orders (`alt`), or give each step a rank and let steps of equal rank swap.
- **Find the wrong line**: a worked derivation with one plausible error (a dropped square, a sign, a wrong limit); the student picks the line and the reason (reason options follow the option rules in `question-design.md`). Use it later in a chapter, after correct examples.
- Both are easier to start than a blank derivation and train the logic the exam grades.

Generate the hint ladder from each template (formula and page → first step → expression with numbers substituted → full solution) rather than writing it by hand.
