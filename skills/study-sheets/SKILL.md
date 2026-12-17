---
name: study-sheets
description: Build a practice sheet of short, scaffolded exercises with fully explained solutions from lecture notes, a book chapter, slides, readings or a topic name, in any subject (maths, physics, engineering, politics, history, law ...). Use when someone wants to refresh or learn a topic by doing exercises instead of rereading.
---

# Study sheets

Goal: the user re-learns a topic fast by doing short exercises, not by rereading. Each exercise opens with exactly the background it needs, stated in full, so reading that background is the refresh and doing the exercise is the check. The solutions show where a quick answer would lose marks.

The pipeline has six steps, run in order. The hard step is Verify; never skip it.

## Step 0: Pick the subject profile

Read `profiles.md`. Pick **proof**, **quantitative** or **argument** (or two of them for a mixed subject) from the material, and tell the user which you picked in one line. The profile decides what to ingest, which exercise types to use, what each solution step must justify, what the care notes check, what a complete answer is and how to verify. Everything below says "per the profile" where it does.

If the user names their own weak spots (e.g. "I hand-wave injectivity", "I forget units", "my essays describe instead of analyse"), the care notes focus on those.

## Inputs and output location

- **Source:** a PDF of notes, a book, slides or readings, or just a topic description. Read large PDFs in page ranges, and read the **whole** scoped part before selecting anything. Read figures and equations from the PDF pages, not from extracted text.
- **Scope:** which chapters, lectures or readings. If none is given, propose one coherent unit (a chapter, 4–7 lectures, 3–5 readings) and state it. Never do a whole course in one sheet.
- **Output folder:** ask once if the user has not said, or default to `study-sheets/<NN-unit-slug>/` in the working directory. Put the source (or an extract) in `<unit>/source/` and never publish it. Keep a table in `study-sheets/README.md` (unit, source, profile, number of problems, date, status) and update it each time.

## Step 1: Ingest

Write `ingest.md`: the load-bearing items of the scope, per the profile, each with the source's own numbering or location (Thm 4.11; eq. 3.7 with units; Reading: Author year, p. 12) and a one-line statement. Also record the source's conventions (notation, sign conventions, units, how authors are attributed) and what the source states without support. Everything downstream cites this.

## Step 2: Select

- **Count:** one problem per one or two load-bearing items. Prefer more, shorter problems. As a guide, a 1-hour talk gives 3–5 problems and a chapter or 4–7 lectures gives 15–25. Each problem should take 5–10 minutes with the scaffolding; split any that take longer.
- **Difficulty:** easy on purpose. One idea per problem. Scaffold every multi-step problem into lettered steps on the sheet itself, so the user never has to find the strategy, only carry it out.
- **Types:** the profile's exercise types, mixed. In the argument profile, mix recall questions with apply, compare and evaluate questions; do not make everything an essay.
- **Source order (strict):**
  1. Exercises in the source itself.
  2. The course's own exercise sheets, seminar questions or past exams. Search the lecturer's teaching page.
  3. The standard textbook for the topic.
  4. A web search for exercises on the remaining gaps.
  5. Build or invent, as a last resort. Label the problem `(built from <reading>)` or `(invented)`. Glue sub-parts added to a sourced problem are labelled `derived here`.

  Record the source of each problem and print it in the solutions.
- **Coverage check:** map every problem to `ingest.md`. Every load-bearing item must be *used* by at least one problem; stating it in a Before-you-start block does not count. List uncovered items in `ingest.md` and add problems or say why they are left out.

## Step 3: Solve

Write every problem in one markdown file `q/qNNN-MMM.md` (several files for long sheets, named in order), in this format:

```
### Q<n> · <title>
*<source location> · <type> · <profile>*

**Before you start**

Definitions/concepts: every term in the problem, in full, with the source's numbering or attribution. Include basic ones; the user wants those refreshed too.
Results/laws/positions: full statements (not names) of everything the steps use. Quantitative: equations with units and validity range. Argument: each position with its strongest argument, attributed as in the material.
Repeat rule: an item already given in full in an earlier problem gets ONE line, "<item>: see Q<k>". Never a separate toolkit section.

**Problem** [Source: …]

Goal in one sentence, then steps (a), (b), … each under 5 minutes.

**Use:** per step, which Before-you-start items it needs.

<details><summary>Hints</summary>

One or two concrete sentences per step: what to compute, compare or look for.

</details>

<details><summary>Solution</summary>

Step by step. Each step carries its justification in brackets, per the profile: [Thm 4.11], [Newton's 2nd law, frictionless], [Author year: claim].
Care notes inline as blockquotes, "> **Rigour note:** …" / "> **Modelling note:** …" / "> **Argument note:** …", wherever a short answer commonly loses marks: what the step really needs, and what a weak answer looks like.

**What counts as complete:** per the profile. For the argument profile this is the marking scheme: the points that earn marks, the level descriptors, and the typical weak answer.

**Remark:** one or two sentences on why it matters or where it comes back.

</details>
```

Display equations go only in ```latex blocks; inline maths is plain text or Unicode; never use `$`. Figures are inline `<svg>` with labelled quantities.

## Step 4: Verify (mandatory)

Spawn a **fresh** subagent that has not seen the solutions. If no subagent tool is available, do a blind pass yourself before rereading the solutions, and tell the user the check was not independent. Give it the files with the `<details>` blocks stripped. It must:

1. Solve every sub-part using only the Before-you-start blocks plus standard background, writing `verify-own.md` **before** opening the solutions. For each sub-part, it records whether the given background was sufficient and whether the statement is correct and unambiguous. It verifies per the profile:
   - proof: re-proving and checking computations in python;
   - quantitative: computing in python with units, a dimensional check, limiting cases and realistic magnitudes;
   - argument: an answer plan compared on coverage of the marking points, a check of every name, date and attribution against the source, and a balance check.
2. Then read the solutions and write `verify-report.md`: a verdict per problem (agree, disagree or unsure), concrete errors with the offending sentence quoted, facts used that were not provided, and ranked ACTION ITEMS. Tell it to be skeptical and not to edit files.

Apply the action items. If a fix changes content (not just wording), re-verify the changed problems.

## Step 5: Emit

- **Default (any profile): an interactive page.** Run `cd scripts && npm install katex@0.16.9 && python3 build_page.py <unit>/q <unit>/site "<Unit title> practice"` (needs pandoc and node). Before-you-start stays visible; Hints and Solution fold out; maths is typeset; there are Done checkboxes. Publish `site/index.html` as an artifact or host it anywhere.
- **Printable (proof or quantitative, if the user wants paper):** LaTeX. Use `problems.tex`, `sheet.tex` and `solutions.tex` sharing one preamble, compiled with `latexmk -pdf`, with every overfull box fixed. Look at the rendered pages once. Useful macros:
  ```latex
  \newcommand{\why}[1]{\ \textsf{\small[#1]}}
  \newcommand{\care}[1]{\par\noindent\fbox{\parbox{0.97\linewidth}{\small\textbf{Note.} #1}}\par}
  ```
- **Deliverables:** the page (or the PDFs), `ingest.md`, `verify-report.md` and the sources. Send a draft as soon as it builds (marked pre-verification), then the verified version.

## Hard rules

- Never name a theorem, attribute a view, cite a source or give a date you have not seen in this session's material or looked up. If a standard fact has no number in the source, state it in full and call it "standard".
- Never silently invent a problem; label it.
- Conventions (notation, signs, units, attributions) follow the user's source, not the book a problem was taken from. Translate the problem and say so.
- Before-you-start blocks must be sufficient. The verifier checks this; fix gaps by adding the missing item there, not by weakening the problem.
- Argument profile: balance on contested topics, and no verdict of your own (profiles.md).
