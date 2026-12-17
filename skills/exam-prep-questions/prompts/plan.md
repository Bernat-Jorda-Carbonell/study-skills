You are planning a ranked set of ~{N} exam-practice questions for the course {COURSE}. Student situation: {STUDENT} (what they followed, how much study time they have, the exam format). Weak parts to weight up: {WEAK_PARTS}.

Read:
- {WORK}/blueprint.md (exam format, question types, block weights, topic frequency)
- ALL files in {WORK}/notes/ (one per lecture and assignment, written by extraction agents; each lists out-of-exam material)
- The past exams' text for style: {WORK}/text/<past exam files>

Write {WORK}/plan.md with:

1. **Out of scope**: merged list of everything the slides mark as not examinable (with lecture + slide numbers and the quoted marker). Nothing in this list may be used by any question.

2. **Concept registry**: every examable concept, one line each: id (short slug), name, lecture(s), importance score 1–5.
   Importance = likelihood of appearing in the exam: weight by (a) appeared in a past exam, (b) central/emphasized in lectures, (c) the blueprint's block weights, (d) assignments (exams reuse them). Weak parts ({WEAK_PARTS}): no penalty for not having appeared in past exams; give their core concepts score ≥4.

3. **Question plan**: ~{N} questions in PRIORITY ORDER (Q1 = most important for the exam). Rules:
   - Priority order is global (topics interleave), driven by concept importance and by how much exam-points a question type earns.
   - Within a concept, a ladder: an easier question (recall/MC) comes before the harder exam-level one on that concept, but both can be early if the concept is top-importance.
   - Mix of types close to the exam's: roughly 30% MC (single and multiple answer), 25% short explain / yes-no+why, 15% write the equation, 15% small hand computation (conv, pooling, parameter counts, shapes, attention dims, graph dims, an optimizer step), 5% code reading (assignment-style), 5% diagram/describe architecture in words, 5% case-study/transfer ("apply X to a new domain", "propose a modification"). Include a few multi-part case studies like the VAE-for-molecules block.
   - Difficulty mix: ~35% easy, 45% medium, 20% hard.
   - Coverage: every concept with importance ≥3 is used by at least one question; every lecture and every assignment appears. The weak parts together get a clearly larger share than their lecture count alone would give (e.g. ≥25%).
   - Each concept is INTRODUCED exactly once: at the first question (in priority order) that uses it. Later questions list it as REUSED with that question number.

   One block per question, compact:
   Q<n> | lecture(s) | type | difficulty | one-line description of what is asked (specific enough that a writer produces the intended question)
     introduces: <concept ids>   reuses: <concept id (Q k), ...>

4. A short coverage table: lecture → number of questions.

Do not write the questions themselves. Do not edit other files. Reply with the path, the number of questions, and the coverage table.
