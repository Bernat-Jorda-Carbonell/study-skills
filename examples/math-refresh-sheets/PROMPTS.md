# Prompts for generating the units
Usage: one unit per conversation (units sharing the same books, 01+04 and 02+03, may share one conversation, run one after the other). Attach the books named, paste the prompt. The chat must be linked to this computer for the output folder to be written directly; otherwise the agent delivers the files in chat and you move them.
Books needed as PDF: Aluffi, Dummit & Foote, Munkres (Topology), Lee (Introduction to Topological Manifolds), Hatcher (AT+.pdf in the parent folder), at-lecturenotes-2023.pdf (parent folder).

---

## 01 - Groups

Attach: Aluffi (Algebra: Chapter 0), Dummit & Foote (Abstract Algebra)

```
Use the math-refresh-sheets skill. Attached: Aluffi, Algebra: Chapter 0 (primary) and Dummit & Foote, Abstract Algebra (problem pool: the Part I group-theory exercise sets).
Scope (locate the chapters in Aluffi's table of contents; it is Chapter II plus the parts of Chapter I it relies on): groups and homomorphisms, subgroups, cosets and Lagrange, normal subgroups and quotient groups, the universal property of quotients, the isomorphism theorems, products, free groups and free abelian groups with their universal properties, presentations, commutator subgroup and abelianization.
Target 25-30 problems. Emphasise: checking that a map out of a quotient is well defined and a homomorphism; computing abelianizations from presentations; using universal properties instead of elements where the book does.
Output folder: <your-folder>/exercise-sheets/01-groups-aluffi/

Rules for this run:
- Primary source = the first book named above; the others are problem pools. State all definitions and results in the primary source's conventions and numbering; when a problem comes from a pool book, translate it into those conventions and say so.
- Difficulty: EASY. The goal is refreshing Bachelor-level rigour, not challenge. Scaffold every problem into lettered steps of at most 5 minutes each. Put rigour notes on every continuity, well-definedness, injectivity/surjectivity, quotient and exactness step.
- Before each problem give, in full, every definition and result the steps need (the "Before you start" block). No separate toolkit section.
- Source problems from the books' own exercises first; invent only as a last resort and label it.
- Run the independent verification step and apply its action items.
- Deliver sheet.pdf, solutions.pdf, verify-report.md, ingest.md and the .tex sources into the output folder, copy the scoped chapters' PDF into its source/ subfolder, and update exercise-sheets/README.md.
```

---

## 02 - Point-set topology I

Attach: Munkres (Topology), Lee (Introduction to Topological Manifolds)

```
Use the math-refresh-sheets skill. Attached: Munkres, Topology (primary) and Lee, Introduction to Topological Manifolds (problem pool, and the more careful treatment of quotient maps).
Scope (Munkres Part I, the chapters on topological spaces and continuous functions): topologies and bases, subspace topology, product topology, closed sets, closure and interior, Hausdorff spaces, continuous functions, the pasting lemma, homeomorphisms, the quotient topology: quotient maps, saturated sets, the characteristic property of quotients (when a map out of a quotient is continuous).
Target 25-30 problems. Emphasise: proving continuity from the definition; proving a map is a quotient map; proving two constructions give the same topology.
Output folder: <your-folder>/exercise-sheets/02-point-set-topology-munkres/

Rules for this run:
- Primary source = the first book named above; the others are problem pools. State all definitions and results in the primary source's conventions and numbering; when a problem comes from a pool book, translate it into those conventions and say so.
- Difficulty: EASY. The goal is refreshing Bachelor-level rigour, not challenge. Scaffold every problem into lettered steps of at most 5 minutes each. Put rigour notes on every continuity, well-definedness, injectivity/surjectivity, quotient and exactness step.
- Before each problem give, in full, every definition and result the steps need (the "Before you start" block). No separate toolkit section.
- Source problems from the books' own exercises first; invent only as a last resort and label it.
- Run the independent verification step and apply its action items.
- Deliver sheet.pdf, solutions.pdf, verify-report.md, ingest.md and the .tex sources into the output folder, copy the scoped chapters' PDF into its source/ subfolder, and update exercise-sheets/README.md.
```

---

## 03 - Connectedness and compactness

Attach: Munkres (Topology), Lee (Introduction to Topological Manifolds)

```
Use the math-refresh-sheets skill. Attached: Munkres, Topology (primary) and Lee, Introduction to Topological Manifolds (problem pool).
Scope (Munkres Part I, the chapter on connectedness and compactness): connected spaces, connected subsets of R, path connectedness, components and path components, compact spaces, compact subsets of R^n, the closed-map lemma (continuous bijection compact -> Hausdorff is a homeomorphism; continuous surjection compact -> Hausdorff is a quotient map), the tube lemma, local compactness, the Lebesgue number lemma.
Target 20-25 problems. Emphasise: connected vs path connected; every place where "compact + Hausdorff" is what makes a construction continuous or a homeomorphism.
Output folder: <your-folder>/exercise-sheets/03-connectedness-compactness-munkres/

Rules for this run:
- Primary source = the first book named above; the others are problem pools. State all definitions and results in the primary source's conventions and numbering; when a problem comes from a pool book, translate it into those conventions and say so.
- Difficulty: EASY. The goal is refreshing Bachelor-level rigour, not challenge. Scaffold every problem into lettered steps of at most 5 minutes each. Put rigour notes on every continuity, well-definedness, injectivity/surjectivity, quotient and exactness step.
- Before each problem give, in full, every definition and result the steps need (the "Before you start" block). No separate toolkit section.
- Source problems from the books' own exercises first; invent only as a last resort and label it.
- Run the independent verification step and apply its action items.
- Deliver sheet.pdf, solutions.pdf, verify-report.md, ingest.md and the .tex sources into the output folder, copy the scoped chapters' PDF into its source/ subfolder, and update exercise-sheets/README.md.
```

---

## 04 - Modules and exact sequences

Attach: Aluffi (Algebra: Chapter 0), Dummit & Foote (Abstract Algebra)

```
Use the math-refresh-sheets skill. Attached: Aluffi, Algebra: Chapter 0 (primary) and Dummit & Foote, Abstract Algebra (problem pool: its chapters on modules, modules over a PID, and homological algebra).
Scope (locate in Aluffi: the chapter on rings and modules, the chapter on modules over a PID for the structure theorem, and the homological-algebra chapter): modules, submodules, quotient modules, Hom, direct sums and products, free modules; the structure theorem for finitely generated abelian groups; exact sequences, short exact sequences and splitting, the snake lemma, the five lemma, complexes and homology of a complex, chain maps, chain homotopy.
Target 25-30 problems. Emphasise: diagram chases written element by element; well-definedness of maps induced on quotients and on homology; checking exactness at each spot.
Output folder: <your-folder>/exercise-sheets/04-modules-exact-sequences-aluffi/

Rules for this run:
- Primary source = the first book named above; the others are problem pools. State all definitions and results in the primary source's conventions and numbering; when a problem comes from a pool book, translate it into those conventions and say so.
- Difficulty: EASY. The goal is refreshing Bachelor-level rigour, not challenge. Scaffold every problem into lettered steps of at most 5 minutes each. Put rigour notes on every continuity, well-definedness, injectivity/surjectivity, quotient and exactness step.
- Before each problem give, in full, every definition and result the steps need (the "Before you start" block). No separate toolkit section.
- Source problems from the books' own exercises first; invent only as a last resort and label it.
- Run the independent verification step and apply its action items.
- Deliver sheet.pdf, solutions.pdf, verify-report.md, ingest.md and the .tex sources into the output folder, copy the scoped chapters' PDF into its source/ subfolder, and update exercise-sheets/README.md.
```

---

## 05 - Quotient spaces, CW complexes, homotopy

Attach: Lee (Introduction to Topological Manifolds), Hatcher (Algebraic Topology)

```
Use the math-refresh-sheets skill. Attached: Lee, Introduction to Topological Manifolds (primary) and Hatcher, Algebraic Topology (problem pool for the Chapter 0 material).
Scope: Lee's chapter on new spaces from old (quotients in detail: characteristic property, saturated open and closed sets, adjunction spaces, wedges, cones, suspensions, products of quotient maps with locally compact Hausdorff spaces) and his chapter on CW complexes; plus Hatcher Chapter 0 (homotopy, homotopy equivalence, deformation retracts, cell complexes, mapping cylinders, the homotopy extension property).
Target 25-30 problems. Emphasise: proving that a homotopy defined piecewise on a quotient is continuous; identifying standard quotients rigorously (S^n = D^n / boundary, suspension of S^n, wedges, cones).
Output folder: <your-folder>/exercise-sheets/05-quotients-cw-complexes-lee-hatcher0/

Rules for this run:
- Primary source = the first book named above; the others are problem pools. State all definitions and results in the primary source's conventions and numbering; when a problem comes from a pool book, translate it into those conventions and say so.
- Difficulty: EASY. The goal is refreshing Bachelor-level rigour, not challenge. Scaffold every problem into lettered steps of at most 5 minutes each. Put rigour notes on every continuity, well-definedness, injectivity/surjectivity, quotient and exactness step.
- Before each problem give, in full, every definition and result the steps need (the "Before you start" block). No separate toolkit section.
- Source problems from the books' own exercises first; invent only as a last resort and label it.
- Run the independent verification step and apply its action items.
- Deliver sheet.pdf, solutions.pdf, verify-report.md, ingest.md and the .tex sources into the output folder, copy the scoped chapters' PDF into its source/ subfolder, and update exercise-sheets/README.md.
```

---

## 06 - Fundamental group and covering spaces

Attach: Hatcher (Algebraic Topology), Lee (Introduction to Topological Manifolds)

```
Use the math-refresh-sheets skill. Attached: Hatcher, Algebraic Topology (primary) and Lee, Introduction to Topological Manifolds (problem pool; also the more explicit point-set details).
Scope (Hatcher Chapter 1): paths and homotopy, the fundamental group, pi_1(S^1), induced homomorphisms, van Kampen's theorem and its applications (wedges, surfaces, presentations from cell structures), covering spaces, lifting properties, classification of covering spaces, deck transformations.
Target 25-30 problems. Emphasise: well-definedness of the group structure on pi_1; lifting arguments written in full; computing pi_1 from a cell structure and abelianizing the result (links to unit 01).
Output folder: <your-folder>/exercise-sheets/06-fundamental-group-covering-spaces/

Rules for this run:
- Primary source = the first book named above; the others are problem pools. State all definitions and results in the primary source's conventions and numbering; when a problem comes from a pool book, translate it into those conventions and say so.
- Difficulty: EASY. The goal is refreshing Bachelor-level rigour, not challenge. Scaffold every problem into lettered steps of at most 5 minutes each. Put rigour notes on every continuity, well-definedness, injectivity/surjectivity, quotient and exactness step.
- Before each problem give, in full, every definition and result the steps need (the "Before you start" block). No separate toolkit section.
- Source problems from the books' own exercises first; invent only as a last resort and label it.
- Run the independent verification step and apply its action items.
- Deliver sheet.pdf, solutions.pdf, verify-report.md, ingest.md and the .tex sources into the output folder, copy the scoped chapters' PDF into its source/ subfolder, and update exercise-sheets/README.md.
```

---

## 07 - Algebraic Topology (Sagave), Lectures 7-11

Attach: at-lecturenotes-2023.pdf, Hatcher (Algebraic Topology)

```
Use the math-refresh-sheets skill. Attached: at-lecturenotes-2023.pdf (Sagave, primary) and Hatcher, Algebraic Topology (problem pool).
Scope: Lectures 7-11 (the small simplices theorem, cell attachments, CW complexes, cellular homology, computations with cellular homology). The course's own exercise sheets are at https://www.math.ru.nl/~sagave/teaching/17-18_algtop/2017-alg-top-exercises.pdf -- mine them first.
Target 20-25 problems.
Output folder: <your-folder>/exercise-sheets/07-algebraic-topology-sagave/L07-11/

Rules for this run:
- Primary source = the first book named above; the others are problem pools. State all definitions and results in the primary source's conventions and numbering; when a problem comes from a pool book, translate it into those conventions and say so.
- Difficulty: EASY. The goal is refreshing Bachelor-level rigour, not challenge. Scaffold every problem into lettered steps of at most 5 minutes each. Put rigour notes on every continuity, well-definedness, injectivity/surjectivity, quotient and exactness step.
- Before each problem give, in full, every definition and result the steps need (the "Before you start" block). No separate toolkit section.
- Source problems from the books' own exercises first; invent only as a last resort and label it.
- Run the independent verification step and apply its action items.
- Deliver sheet.pdf, solutions.pdf, verify-report.md, ingest.md and the .tex sources into the output folder, copy the scoped chapters' PDF into its source/ subfolder, and update exercise-sheets/README.md.
```

Later: Sagave L12-16; then regenerate L01-06 in the new format with ~20 problems.
