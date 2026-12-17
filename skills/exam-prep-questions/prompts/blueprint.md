You are analysing past exams for the course {COURSE} so that practice questions can match the real exam.

Read: every past exam in {WORK}/text/ (and any answer versions), plus any slide or page where the lecturer describes the exam (format, scope, "what will be asked"). Use grep on {WORK}/text/ for "exam".

Write {WORK}/blueprint.md with:

1. **Rules stated by the lecturer**: what the exam draws from (lectures, slides, assignments, readings?), open or closed book, calculator, length, points, special rules (e.g. "if a question asks for N items, only the first N count").
2. **Course structure**: the list of lectures and assignments with titles. Name the parts the student is weak on: {WEAK_PARTS}.
3. **Block structure** of each past exam with points per block.
4. **Question types** seen, each with 2–4 concrete examples from the exams and how often it appears (single-answer MC, multiple-answer MC, short explain, yes/no + why, write the equation, list N items, small hand computation, code reading, draw a diagram, case study / transfer, free topic, ...). Note the traps the multiple-choice options use.
5. **Topic frequency**: which topics carry the most points across exams (high / medium), and which lecture topics have not been examined yet but are in scope (expect at least one question each).
6. **What a full-marks answer looks like**: length, structure, what must be named.

Paraphrase exam questions in your own words; do not copy them verbatim. Be concise: one to two pages.
