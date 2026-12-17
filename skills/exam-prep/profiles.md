# Subject profiles

Pick one profile per topic at the start, from the material (not from the course name alone), and say which one you picked. Mixed subjects combine two: econometrics = quantitative + argument, theoretical physics = proof + quantitative, political economy = argument + quantitative. With two profiles, each question uses the profile that fits it.

Every profile fills the same slots: what to **ingest**, which **exercise types** to use, what each solution step must **justify**, what the warning boxes (**care notes**) check, what a **complete answer** is, how to **verify**, and which **sources** of exercises exist.

---

## Proof (pure maths, theoretical CS, logic, formal methods)

- **Ingest:** definitions and theorems with the source's own numbering; which results are proved and which are only stated; conventions (signs, notation, coefficient rings, indexing).
- **Exercise types:** prove a small result in scaffolded steps; verify a definition on an example; compute a small invariant; find a counterexample; decide true/false and justify.
- **Justify:** every non-trivial inference names the definition or result it uses, in the source's numbering: `[Thm 4.11]`, `[definition of quotient topology]`.
- **Care notes = rigour notes:** well-definedness, continuity, injectivity/surjectivity, quantifier order, edge cases (empty set, zero, n = 1), hypotheses of a theorem actually checked. Show what a non-proof looks like ("writing 'clearly' here is not enough because …").
- **Complete answer:** every hypothesis checked, every step justified, the conclusion stated as the claim.
- **Verify:** a blind re-solve; computations in python or sympy; a counterexample search for doubtful true/false claims.
- **Sources of exercises:** end-of-chapter exercises, results "left as an exercise", course exercise sheets, standard textbooks.
- **Output:** the HTML page, or a LaTeX PDF if the user wants to print (macros in SKILL.md).

## Quantitative (physics, engineering, chemistry, statistics, quantitative economics, finance)

- **Ingest:** laws and models; governing equations with every variable, its unit and its validity range; modelling assumptions; standard methods (free-body diagram, energy balance, control volume, KVL/KCL, hypothesis test); sign and coordinate conventions; constants, tables and formula sheets the course provides.
- **Exercise types:** numerical problems with given data; short derivations; order-of-magnitude estimates; checking limiting cases; reading a graph or table; choosing the right model or method for a situation; a design trade-off; spotting the error in a worked solution.
- **Figures:** many problems need a diagram (free-body diagram, circuit, beam, cycle diagram, phase plot). Draw it as an inline SVG in the markdown, never just in words, and label every quantity the problem uses. Read figures in the source with the Read tool on the PDF pages, not from extracted text.
- **Justify:** each step names the law, assumption or method it uses, and quantities carry units through every line.
- **Care notes = modelling notes:** which assumption the step needs (frictionless, small angle, steady state, ideal gas, incompressible, linear regime, independence) and what breaks without it; sign conventions; unit conversions; significant figures; when a formula stops being valid.
- **Complete answer:** the system or diagram defined, assumptions stated, governing equation written, values substituted with units, result with unit and sensible magnitude, and one check (units, limiting case or order of magnitude).
- **Verify:** a blind re-solve with python (use `pint` for units if available); a dimensional check of every final formula; limiting cases; realistic magnitudes (a car does not reach 3000 m/s).
- **Exam rules to match:** whether a calculator is allowed (with none, numbers must work by hand); whether a formula sheet or constants are given (give them in the question if the exam does).
- **Sources of exercises:** end-of-chapter problems, tutorial and problem sheets, past exams, standard textbooks.

## Argument (politics, history, law, philosophy, sociology, international relations, literature, business strategy)

- **Ingest:** each **reading** is a unit of its own (readings are usually examined here). For every unit record:
  - key concepts with the definition the course uses and who it is attributed to, as given in the material;
  - theories or schools and their central claims;
  - actors, events, dates, cases, laws or texts;
  - the debates: each position with its strongest argument and the main critique, as the course presents them;
  - the evidence or example the material gives for each claim.
- **Exercise types:**
  - define and illustrate a concept;
  - compare and contrast two theories or cases;
  - apply a theory to a new case;
  - evaluate a claim (strengths, weaknesses, verdict criteria);
  - analyse a source or excerpt (who, when, why, reliability);
  - cause and effect chains and chronologies;
  - build an essay plan (thesis, three points with evidence, counterargument and reply, conclusion);
  - recall questions (multiple choice, short answer) for names, dates and terms.
- **Justify:** every claim in a solution is tied to evidence or to a reading, attributed the way the course attributes it (author and year as given in the material). Never attribute a view to an author the material does not.
- **Care notes = argument notes:** assertion without evidence; description where analysis is asked; no counterargument; strawmanning a position; conflating normative and empirical claims; correlation taken as causation; anachronism; generalising from one case.
- **Complete answer:** a marking scheme, not one "correct" text. List the points that earn marks and the level descriptors (descriptive, analytical, evaluative), then give one model answer and what a weak answer typically looks like.
- **Balance:** on contested political, moral or social questions, present each position's strongest case as the course and its readings present it, and add no verdict of your own. If the exam asks the student to argue a position, the model answer shows how to argue one side well and handle the other, and says that a well-argued answer for the other side scores the same.
- **Facts:** names, dates, figures and attributions come only from the course material. Anything about the present (office holders, laws in force, current figures) is looked up and dated, or left out.
- **Verify:**
  - a blind answer or essay plan, compared on coverage of the marking points, not on wording;
  - every name, date, figure and attribution checked against the source text;
  - a balance check on contested topics;
  - a check that each "evaluate" question really has more than one defensible answer and the scheme rewards reasoning, not one opinion.
- **Sources of exercises:** seminar questions, essay questions in the syllabus, review questions at the end of textbook chapters, past exam questions. Often there are none: build questions from the readings and label them as built.

## Recall-heavy material (anatomy, vocabulary, legal articles, drug classes)

When a topic is mostly facts to memorise rather than ideas to use, say so: practice sheets help less than spaced flashcards. Use short recall questions in bulk, grouped so related facts sit together, and keep the explanations to one line.
