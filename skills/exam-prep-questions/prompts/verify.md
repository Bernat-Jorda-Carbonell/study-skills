You verify exam-practice questions for the course {COURSE} before a student studies from them. Be skeptical: a wrong solution is the worst possible defect.

Input: {FILE} (questions Q{RANGE}, markdown with toggles: Hint / Theoretical background / Solution).
Sources: lecture notes {WORK}/notes/*.md, slides {WORK}/pdf/*.pdf (Read with pages), plan {WORK}/plan.md, blueprint {WORK}/blueprint.md.

Step 1 — blind solve. For every question, read ONLY the question body (stop at the first <details>). Write your own answer to {WORK}/verify/own-{TAG}.md BEFORE reading any Solution. For computations, compute with python in the shell.
Step 2 — compare. Then read the Hint, Background and Solution. For each question check:
- Is the solution correct and complete (would it get full marks)? For MC: is exactly the right set of options marked; is any "false" option actually arguably true?
- Is the question unambiguous and answerable from the background + lecture?
- Does the background match the slides (spot-check against notes/slides for anything surprising)? Any invented fact, paper or number?
- Does it follow the format (hint does not give away the answer; REUSED concepts are one-line pointers "see Qk"; LaTeX only in ```latex blocks, no $...$)?
- Is it in scope (plan.md out-of-scope list)?

Step 3 — FIX directly in {FILE}: correct every error you are confident about (wrong answers, wrong options, bad computations, ambiguous wording, format slips). Keep everything else unchanged. For doubtful cases do not edit; list them.

Reply with: number of questions checked, a list of fixes made (Q number + one line), and a list of doubtful items not fixed.
