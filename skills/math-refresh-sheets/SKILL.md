---
name: "math-refresh-sheets"
description: "Build a scaffolded exercise sheet plus a fully annotated solutions document from lecture notes, a book chapter, slides, or a topic name, so the user refreshes a maths topic by doing short guided exercises. Use when asked for study/refresh/exercise sheets on a maths topic."
---

# Math refresh sheets

Goal: the user wants to re-absorb a topic fast by *doing* short exercises, not by rereading theory. Every exercise comes with the exact definitions and results it needs, stated in full **before** the exercise, so reading them is the refresh and doing the exercise is the check. The solutions must make it obvious where a hand-waved step is not rigorous. **Rigour focus.** By default, spell out Bachelor-level rigour everywhere (continuity, well-definedness, injectivity/surjectivity, quotients, exactness), since these are the steps most often hand-waved. If the user names their own weak spots, emphasise those instead.

This is a six-step pipeline. Run it in order. The hard step is Verify; never skip it.

## Inputs and output location

- A source: PDF of lecture notes / a book / slides, or just a topic description. If a PDF is large, read it in page ranges; read the **whole** scoped part before selecting anything.
- A scope: which chapters/lectures/sections. If not given, propose one coherent unit (a chapter, 4–7 lectures, one talk) and state it; do not do a whole course in one sheet.
- **Output folder:** if the user has not said where sheets live, ask once, or default to `exercise-sheets/<NN-unit-slug>/` in the working directory. Sub-units of one course go in a subfolder (e.g. `07-algebraic-topology/L07-11/`). Use the next free `NN` unless the user names the folder. Put the source PDF (or chapter extract) in `<unit>/source/`. If the files should end up on the user's computer and you can write there, copy them over at the end; otherwise send them as files and say which folder they belong in. Keep a table in `exercise-sheets/README.md` (unit, source, problem count, date, status) and update it each time.

## Step 1 — Ingest

Write `ingest.md`: the list of load-bearing definitions and theorems in the scoped source, each with the source's own numbering (e.g. `Thm 4.11`) and a one-line statement. Also note which results are proved vs. only stated, and the source's conventions (sign of boundary, coefficient group, notation, etc.). Everything downstream cites this numbering.

## Step 2 — Select

**Count.** One problem per 1–2 load-bearing results; prefer more, shorter problems. Rough guide: a 1 h talk → 3–5; a chapter / 4–7 lectures → 15–25; a whole course → several units. Each problem should take ~5–10 minutes *with* the scaffolding. If a problem would take longer, split it.

**Difficulty.** Easy on purpose. One idea per problem. The user's goal is coverage and rigour, not challenge. Scaffold every multi-step problem into lettered steps on the sheet itself ("(a) write the exact sequence …; (b) show X; (c) conclude"). The user should never have to find the strategy, only execute steps correctly.

**Source order — strict.**
1. Exercises in the source itself (end-of-chapter exercises; statements the notes leave "as an exercise").
2. The course's own exercise sheets: web-search `<author> <course name> exercises` / the lecturer's teaching page. Course sheets fit best because they use the same conventions.
3. The standard textbook(s) for the topic (the one the course follows, if stated).
4. Web search for problems covering the remaining gaps.
5. Invent — **last resort**, and label the problem `(invented)` on the sheet. Small glue sub-parts added to a sourced problem are labelled `derived here`.

Record provenance per problem in `problems.tex` as a comment and print it in the solutions document ("Source: …").

**Coverage check.** Map each problem to the ingest list; every load-bearing result should be *used* by at least one problem (being stated in a Before-you-start block does not count). List uncovered results in `ingest.md`; add problems or state why they are left out.

## Step 3 — Solve (solutions document)

For every problem, in this order:
1. **Before you start** block (identical to the sheet; see Format).
2. The scaffolded statement.
3. **Solution**, step by step, each step tagged with its justification in brackets: `\why{Cor 4.19 + Lemma 2.9}`, `\why{definition of quotient topology}`. Tag *every* non-trivial inference, including basic algebra/topology (what a homomorphism is, why a map is continuous, why an image is connected). Spell out continuity, well-definedness, injectivity/surjectivity checks — these are exactly the steps the user tends to hand-wave.
4. **Rigour notes** (boxed, `\care{…}`) at each step where a short answer is commonly *not* a proof: say what the step actually needs and what a non-proof looks like ("writing 'clearly' here is not enough because …").
5. **What counts as complete**: a paragraph listing what a full answer must contain, and the most common incomplete answers with the reason each is a gap.
6. **Remark**: why the result matters / where it is used in the source. One or two sentences.

## Step 4 — Verify (mandatory)

Spawn a **fresh** subagent that has not seen the solutions. (If no subagent tool is available, do the blind solve yourself in a separate pass before rereading the solutions, and tell the user the check was not independent.) Give it only `sheet.tex` + `problems.tex`. Instruct it to: (1) solve every sub-part using *only* the Before-you-start blocks plus standard undergraduate facts, writing its own solutions to `verify-own-solutions.md` **before** opening `solutions.tex`; record per sub-part whether the given definitions/results were sufficient and whether the statement is correct and unambiguous; (2) then read `solutions.tex` and write `verify-report.md`: per problem a verdict (agree/disagree/unsure), concrete errors with the offending sentence quoted, facts used that were not provided, statement issues; end with ranked ACTION ITEMS. Tell it to be skeptical and not to edit files.

Apply the action items. If any fix is mathematical (not cosmetic), re-run verification on the changed problems. Keep `verify-report.md` in the folder.

## Step 5 — Emit

LaTeX, three files sharing one preamble: `problems.tex` (statements + Before-you-start blocks + Use + Hints as macros), `sheet.tex`, `solutions.tex`. Compile with `latexmk -pdf` (needs a LaTeX install; if missing, install TeX Live or deliver the `.tex` files and say so); fix every overfull box; render pages to PNG and look at them once. Clean build files (`latexmk -c`). Deliverables: `sheet.pdf`, `solutions.pdf`, `verify-report.md`, `ingest.md`, the `.tex` sources, `source/`. Copy to the output folder (see above) and update `README.md`.

## Format of one problem (both documents)

```
Before you start
  Definitions: every object appearing in the statement, defined in full,
    with the source's numbering. Include basic ones (homomorphism, quotient
    map, path component) — the user wants those refreshed too.
  Results: full statements (not names) of every theorem/lemma the steps use,
    with numbering, plus the algebra/point-set facts used (rank–nullity,
    compact→Hausdorff surjection is a quotient map, …).
  Repeat rule: an item already given in full in an earlier problem is
    restated in ONE line with "(full statement: Problem k)". Never a bare
    pointer; never a separate toolkit section.
Problem n (title)   [Source: …]
  Goal in one sentence, then steps (a), (b), … each ≤ 5 min.
Use
  Per step: which items from Before-you-start do it ("(b): Thm 2.16 and
  the connected-image fact").
Hints
  One or two concrete sentences per step; say what to compute, not just
  what to think about.
```

Solutions document adds Solution / Rigour notes / What counts as complete / Remark after the statement. Put a short "How to use" paragraph at the top of both documents (rough time per problem; do the sheet first, then compare).

Useful preamble macros:
```latex
\newcommand{\why}[1]{\ \textsf{\small[#1]}}
\newcommand{\care}[1]{\par\noindent\fbox{\parbox{0.97\linewidth}{\small\textbf{Rigour note.} #1}}\par}
\newcommand{\block}[1]{\par\medskip\noindent\textbf{#1.}\ }
```
Use `ampersand replacement=\&` in any tikz-cd diagram inside a macro. Load `lmodern` + `fontenc` so `microtype` works with pdflatex.

## Hard rules

- Never name a theorem, attribute a result, or cite a source you have not seen in this session. Cite the source's own numbering. If a standard fact has no number in the source, state it in full and call it "standard"; do not attach a name.
- Never silently invent a problem; label it.
- Conventions (signs, coefficients, notation) follow the source, not the textbook you sourced the problem from; translate the problem if needed and say so.
- Statements in Before-you-start must be *sufficient*: the verifier checks this; fix insufficiency by adding the missing fact there, not by weakening the problem.
- Keep the user informed: send the draft PDFs as soon as they compile (marked pre-verification), then the verified versions.