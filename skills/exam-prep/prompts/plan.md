You are planning a ranked set of ~{N} exam-practice questions for the course {COURSE}. Student situation: {STUDENT} (what they followed, how much study time they have, the exam format). Weak parts to weight up: {WEAK_PARTS}.

Read:
- {SKILL}/profiles.md, section(s) {PROFILE} (exercise types, complete answers, verification for this subject)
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
   - Mix of types: match the blueprint's question types and point shares. Where the blueprint is silent, use the profile's exercise types. Rough defaults: proof profile, 40% short proofs, 20% definitions/true-false+justify, 20% computations, 20% counterexamples and MC. Quantitative profile, 40% numerical problems, 20% conceptual MC/explain, 15% derivations, 15% estimate/limiting case/model choice, 10% figure-based. Argument profile, 30% recall (MC/short answer), 25% define-and-illustrate, 20% compare/apply to a case, 15% essay plans with marking schemes, 10% source analysis. Always include a few multi-part case studies that transfer course ideas to a new setting.
   - Difficulty mix: ~35% easy, 45% medium, 20% hard.
   - Coverage: every concept with importance ≥3 is used by at least one question; every lecture, examined reading and assignment appears. The weak parts together get a clearly larger share than their lecture count alone would give (e.g. ≥25%).
   - Each concept is INTRODUCED exactly once: at the first question (in priority order) that uses it. Later questions list it as REUSED with that question number.

   One block per question, compact:
   Q<n> | lecture(s) | type | difficulty | one-line description of what is asked (specific enough that a writer produces the intended question)
     introduces: <concept ids>   reuses: <concept id (Q k), ...>

4. A short coverage table: lecture → number of questions.

Do not write the questions themselves. Do not edit other files. Reply with the path, the number of questions, and the coverage table.
