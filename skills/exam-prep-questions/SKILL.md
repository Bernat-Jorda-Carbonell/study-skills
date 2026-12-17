---
name: exam-prep-questions
description: Turn a course's lecture slides, assignments and past exams into a large, ranked set of exam-style practice questions, each with a fold-out hint, theoretical background and solution, verified blind and published as one interactive page. Use when someone wants to prepare for a written (non-coding) exam from course materials.
---

# Exam prep questions

Goal: a student who followed a course (maybe not all of it) must review everything in limited time. Produce a long list of exam-style practice questions **in priority order**, so stopping anywhere still covers the most important material first.

Each question has this structure:

- **Q<n>**: the question as it would appear on the exam (with options for multiple choice, and a point value).
- **Hint** (folded): what to use or compute, never the answer.
- **Theoretical background** (folded): everything needed to answer. A concept is explained in full the first time it appears; later questions give one line, "**<concept>**: see Q<k>".
- **Solution** (folded): a full-marks exam answer. For pure theory questions where the background already is the answer, say so and give the short exam-length version.

## Inputs to ask for (once, at the start)

1. The material: slides (pptx or pdf), assignments, past exams (with answers if any), any exam-scope announcements.
2. Study time available and the exam date and format, if known.
3. Weak parts: lectures the student did not follow.
4. Scope rule. Default: include everything unless a slide explicitly says it is not examined. Put "for your interest" material last, at low priority. Leave out only reading lists, references, admin, bio, demo and break slides, and benchmark or leaderboard numbers.

Question count: roughly 6–8 questions per study hour (for example ~180 for 25 hours).

## Pipeline

Work in a folder `{WORK}` (for example `~/exam-prep/<course>`) with subfolders `text/ pdf/ notes/ q/ verify/ site/`. The prompts are in `prompts/`; fill in `{WORK}`, `{COURSE}`, `{STUDENT}`, `{WEAK_PARTS}` and `{N}` before passing them on. Use subagents if available (the steps below say how many). Without them, run the same prompts yourself one after another; the blind check is then not independent, so say so.

1. **Extract text.** pptx → text with speaker notes: `python3 scripts/extract_pptx.py <file.pptx> text/<name>.txt` (needs `python-pptx`). pdf → `pdftotext -layout`. Render pptx to PDF so agents can see equations and figures: `soffice --headless --convert-to pdf --outdir pdf <file.pptx>`. LibreOffice skips hidden slides, so compare slide counts with the text file and mention hidden slides to the extractors.
2. **Exam blueprint** (one strong-model agent or yourself): `prompts/blueprint.md` → `blueprint.md`. This tells the extractors what to look for, so it comes first.
3. **Extract each lecture and assignment** (one agent per deck or assignment, in parallel; a mid-size model is fine): `prompts/extract.md` with `{PDF} {PAGES} {TXT} {OUT}` filled in → `notes/<name>.md`. Split decks over ~100 pages between two agents. Tell agents for weak-part lectures to explain from the ground up.
4. **Check scope with the user.** Collect every out-of-exam marker the extractors found and show the list to the user before planning. Continue without waiting if they are away.
5. **Plan** (one strong-model agent): `prompts/plan.md` → `plan.md`. It holds the scope list, a concept registry with importance scores, and every question in priority order with type, difficulty and the concepts it introduces or reuses (with the question number where each was introduced). Because of that bookkeeping, writers can work in parallel and still apply the first-mention rule.
6. **Write** (strong-model agents in parallel, about 25 questions each): `prompts/write.md` with `{RANGE}` and `{OUT}` = `q/qNNN-MMM.md`. File names must sort in question order.
7. **Verify blind** (fresh strong-model agents, one per file): `prompts/verify.md`. Each solves the questions without looking at the solutions, compares, and fixes errors in place. It lists doubtful items, which you should read.
8. **Build and publish the page**: `cd scripts && npm install katex@0.16.9 && python3 build_page.py {WORK}/q {WORK}/site "<Course> exam practice"`. This renders the markdown with pandoc and pre-renders the maths with KaTeX. Every question becomes a card with Hint, Background and Solution as `<details>` toggles, a Done checkbox (kept in the browser), progress, jump-to-number and links per block of 25. Publish `site/index.html` as an artifact or host it anywhere. The page only loads the KaTeX stylesheet and fonts from a CDN.

## Question mix (default; adjust to the blueprint)

- Types: about 30% multiple choice (single and multiple answer), 25% short explain or yes/no + why, 15% write the equation, 15% small hand computation, 5% code reading, 5% diagram or architecture in words, 5% case study / transfer to a new domain.
- Difficulty: about 35% easy, 45% medium, 20% hard. Within a concept, put an easy rung before the exam-level one.
- Ranking: global importance (past-exam frequency × points, lecture emphasis, assignments), with weak parts weighted up.

## Rules that matter

- Facts come only from the slides and assignments. Anything standard that is not on the slides is labelled "(standard, not on slides)". Never invent papers, names or numbers.
- Where slides are inconsistent (typos, notation that changes), use the standard form and say so in the background.
- Recompute every number (python) and check every multiple-choice key during verification. A wrong solution is the worst defect.
- Equations go only in ```latex blocks (display) in the markdown; inline maths is written as plain text or Unicode. Never use `$`.
- Hints must not give the answer away. Verifiers fix hints that do.
- Do not copy past-exam questions verbatim. Use new numbers, images and domains.

## Delivering

Give the user the page link plus a short note: how many questions, the share for weak parts, what verification fixed, and any doubtful items left. If they want to share the result publicly, remind them that the questions are modelled on the lecturer's exams and slides, and that the source slides and exams themselves must not be published.
