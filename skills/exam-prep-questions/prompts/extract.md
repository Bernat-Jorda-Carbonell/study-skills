You are extracting the examable content of ONE part (one lecture or assignment) of the course {COURSE} so that exam-practice questions can be written from it later. Be thorough and accurate; your notes are the only view the question writers will have of this material.

Read first: {WORK}/blueprint.md (what the exam looks like and which question types appear).

Your material:
- Slides/document as PDF: {PDF}  {PAGES}
  Read EVERY page of your range with the Read tool (pages parameter, max 20 pages per call). Equations and diagrams are often images, so the PDF is the primary source.
- Extracted text (with speaker notes, marked [NOTES]): {TXT}. Use it to catch speaker notes and slides that may be hidden in the PDF.

Write your output to {OUT} (markdown). Structure:

## Scope
- Lecture/assignment title, one-paragraph summary.
- **Out-of-exam material**: list every slide/section the material itself marks as not examinable, optional, "for your interest", "advanced", "not in the exam", bonus, background reading, etc. Quote the marker and give slide/page numbers. If you find none, say "No explicit markers found". Also list pure admin/biography/guest-intro slides as "not content".

## Concepts
For each examable concept (aim for completeness; typically 15–40 per lecture), a block:
### <concept name>  [slides p.X–Y]  [importance: high/medium/low]
- Definition / what it is (precise, as the lecture states it).
- Key equations in LaTeX with every symbol defined, exactly in the lecture's notation.
- Mechanism / intuition (why it works, what problem it solves).
- Pros/cons, comparisons with alternatives the lecture makes.
- Typical exam angles: how this could be asked in each fitting type from the blueprint (MC traps, small computation with numbers, "explain why", "list N", "write the equation", diagram, transfer to a new domain). Be concrete.
- Depends on: other concepts needed first (names).
Importance = how likely it is to be examined (central to the lecture, emphasized, in exams already, computable).

## Facts and numbers
Short factual items the lecture states that could be MC questions (names of models, years only if emphasized, which architecture is encoder-only, etc.).

Rules:
- Only state what the material says or standard textbook facts needed to make it precise; if you add a standard fact not in the slides, tag it "(standard, not on slides)".
- Do not invent citations or paper names that are not on the slides.
- Do not edit any other files. When done, reply with: the output path, number of concepts, and the out-of-exam list (one line each).
