---
name: exam-prep
description: Turn a course's slides, readings, assignments and past exams (if any) into a large, ranked set of exam-style practice questions in any subject (maths, physics, engineering, politics, history, law ...), each with a fold-out hint, background and solution or marking scheme, verified blind and published as one interactive page. Use when someone is preparing for a written exam from course materials.
---

# Exam prep

Goal: a student who followed a course, maybe not all of it, must review everything in limited time. Produce a long list of exam-style practice questions **in priority order**, so stopping anywhere still covers the most important material first.

Each question has this structure:

- **Q<n>:** the question as it would appear on the exam, with its options and point value.
- **Hint** (folded): what to use or look at. Never the answer.
- **Background** (folded): everything needed to answer. A concept is explained in full the first time it appears; later questions give one line, "**<concept>**: see Q<k>".
- **Solution** (folded): a full-marks answer. For essay and evaluate questions it is a marking scheme plus a model answer and what a weak answer looks like. Where the background already is the answer, it says so and gives the exam-length version.

## Step 0: Inputs and subject profile

Ask once, at the start:

1. **Material:** slides (pptx or pdf), readings, assignments, past exams (with answers if any), and anything the lecturer said about the exam.
2. **Time and format:** study time, exam date and format if known.
3. **Weak parts:** lectures or readings the student did not follow.
4. **Scope rule.** Default: include everything unless the material explicitly says it is not examined. "For your interest" material goes last, at low priority. Leave out reading lists, references, admin, demo and break slides, and leaderboard or benchmark numbers. Readings are examined unless the lecturer says otherwise.

Then read `profiles.md` and pick **proof**, **quantitative** or **argument** (or two, for a mixed subject) from the material. Tell the user in one line. The profile is passed to every agent as `{PROFILE}`.

Question count: roughly 6–8 questions per study hour (about 180 for 25 hours). For the argument profile use fewer, about 4–5 per hour, since essay plans take longer.

## Pipeline

Work in a folder `{WORK}` with subfolders `text/ pdf/ notes/ q/ verify/ site/`. The prompts are in `prompts/`. Fill in these placeholders before passing a prompt on:

- `{WORK}`: the working folder.
- `{SKILL}`: this skill's folder.
- `{COURSE}`: the course name.
- `{STUDENT}`: what the student followed, their study time and the exam format.
- `{WEAK_PARTS}`: the lectures or readings they did not follow.
- `{PROFILE}`: the profile(s) picked in step 0.
- `{N}`: the number of questions.

Use subagents if available. Without them, run the same prompts yourself in order; the blind check is then not independent, so say so.

1. **Extract text.**
   - pptx: `python3 scripts/extract_pptx.py <file.pptx> text/<name>.txt` (needs `python-pptx`); this keeps speaker notes.
   - pdf: `pdftotext -layout`.
   - Render decks to PDF so agents can see figures, equations and tables: `soffice --headless --convert-to pdf --outdir pdf <file.pptx>`. LibreOffice skips hidden slides, so compare slide counts and tell the extractors about any hidden slides.
2. **Blueprint** (one strong agent or yourself): `prompts/blueprint.md` writes `blueprint.md`. With no past exams, it infers the format from the syllabus, the learning objectives and the discipline's usual exam, and is marked as inferred.
3. **Extract** (one agent per lecture, reading or assignment, in parallel; a mid-size model is fine): `prompts/extract.md` with `{PDF} {PAGES} {TXT} {OUT}` filled in writes `notes/<name>.md`. Split anything over about 100 pages between two agents. Tell agents working on weak parts to explain from the ground up.
4. **Scope check.** Show the user the out-of-exam markers the extractors found. Continue without waiting if they are away.
5. **Plan** (one strong agent): `prompts/plan.md` writes `plan.md`. It contains:
   - the scope list;
   - a concept registry with importance scores;
   - every question in priority order, with its type, its difficulty, and the concepts it introduces or reuses (giving the question number where each was introduced).

   This lets writers work in parallel and still keep the first-mention rule.
6. **Write** (strong agents in parallel, about 25 questions each, or 15 for argument-heavy batches): `prompts/write.md` with `{RANGE}` and `{OUT}` = `q/qNNN-MMM.md`. File names must sort in question order.
7. **Verify blind** (fresh strong agents, one per file): `prompts/verify.md`. Each verifier answers without the solutions, then checks the profile's points:
   - proof and quantitative: computations and units;
   - argument: facts, attributions, balance, and whether the marking scheme rewards reasoning.

   It fixes errors in place and lists doubtful items. Read the doubtful items.
8. **Build and publish:** `cd scripts && npm install katex@0.16.9 && python3 build_page.py {WORK}/q {WORK}/site "<Course> exam practice"` (needs pandoc and node).
   - Each question becomes a card. Hint, Background and Solution fold out, coloured by their label.
   - Maths is typeset, SVG figures show inline, and care notes appear as boxed quotes.
   - Each card has a Done checkbox, and the page has progress, jump-to-number and links per block of 25.
   - Publish `site/index.html` as an artifact or host it anywhere.

## Ranking

Global importance comes from three things: how often a topic scored points in past exams (or how strongly the learning objectives stress it, without exams), how much the lectures emphasise it, and the assignments. Weak parts are weighted up. Within a concept, put an easier rung before the exam-level one.

## Rules that matter

- Facts come only from the course material. Anything standard that is not in it is labelled "(standard, not in the material)". Never invent papers, names, dates, figures, quotations or attributions.
- Where the material is inconsistent, use the standard form and say so in the background.
- Recompute every number and check every multiple-choice key. A wrong solution is the worst defect.
- Argument profile: on contested topics, present each position's strongest case as the course does, and give no verdict of your own. Marking schemes reward reasoning and evidence, not a side.
- Match the exam's rules: calculator or not, formula sheet, constants given, figures in questions.
- Equations go only in ```latex blocks; inline maths is plain text or Unicode; never use `$`. Figures are inline `<svg>`.
- Hints must not give the answer away.
- Do not copy past-exam questions verbatim. Use new numbers, cases and domains.

## Delivering

Give the page link plus a short note:

- how many questions there are and the share for weak parts;
- whether the blueprint was based on real exams or inferred;
- what verification fixed, and any doubtful items left.

If the user wants to share the result publicly, remind them that the questions are modelled on the lecturer's material and exams, and that the source slides, readings and exams themselves must not be published.
