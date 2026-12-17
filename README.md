# study-skills

Two Claude skills for studying a course by doing exercises instead of rereading, each with a full worked example.

| Skill | What it makes | Example |
|---|---|---|
| [math-refresh-sheets](skills/math-refresh-sheets/) | Short, scaffolded exercise sheets plus fully annotated solutions (LaTeX → PDF) to refresh a maths topic from notes, a book chapter or slides. | [7 units of algebra and topology](examples/math-refresh-sheets/) |
| [exam-prep-questions](skills/exam-prep-questions/) | A ranked list of exam-style practice questions built from lecture slides, assignments and past exams. Each question has a fold-out hint, theoretical background and solution, checked blind, on one interactive page. | [180 questions for a Master's deep learning course](examples/exam-prep-questions/deep-learning-1/) |

## Install

Each skill is one folder under `skills/`.

- **Claude Code:** copy the folder to `~/.claude/skills/<skill-name>/`.
- **Claude apps:** zip the folder and upload it as a skill, if your account allows that.

## How they work

**math-refresh-sheets.** Every problem is small (5–10 minutes) and opens with all the definitions and results it needs, written out in full. Problems are split into lettered steps. Solutions justify every inference, and boxed rigour notes mark where "clearly" would not count as a proof. Problems come from the source's own exercises first; invented problems are labelled as invented. A second agent then solves the sheet blind and checks the solutions. Needs LaTeX (`latexmk`).

**exam-prep-questions.** This skill runs a pipeline of agents:
1. Read the past exams into a blueprint of question types, points and topic frequency.
2. Extract each lecture and assignment in parallel.
3. Rank every concept by how likely it is to be examined, and plan the questions in priority order, weighting the lectures the student missed.
4. Write the questions in parallel batches.
5. Verify every batch blind.
6. Build a page with toggles and typeset maths.

A concept is explained in full the first time it appears; later questions point back to that question. Needs pandoc and Node (for KaTeX); subagents help but are optional.

## Examples

- `examples/math-refresh-sheets/`: per unit, `sheet.pdf`, `solutions.pdf`, the LaTeX sources, `ingest.md` and the verification reports. `PROMPTS.md` has the prompts used. The source books and lecture notes are **not** included.
- `examples/exam-prep-questions/deep-learning-1/`: `index.html` is the finished question page (open it in a browser). `questions/` has the markdown source. The course slides and past exams are **not** included.

The examples are study material written with these skills, based on published textbooks and course material. Theorem numbers and lecture references point to those sources.

## License

MIT (see [LICENSE](LICENSE)) for the skills and the generated material. It does not cover the textbooks, lecture slides or exams they refer to.
