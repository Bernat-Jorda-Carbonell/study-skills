# Verification report: Refresh sheet 03 (connectedness & compactness)

Method: I solved every step from the stage-1 blocks only (see `verify-own-solutions.md`, written before I opened stage 2), then compared with s1/s2/s3.tex. I checked Munkres numbering from memory of the 2nd edition. Where I could not confirm something I mark it "unverified".

## Per-problem verdicts

| # | Verdict | Main issue (details below) |
|---|---|---|
| 1 | agree | Remark wording is wrong ("gets weaker") |
| 2 | agree | none |
| 3 | agree | none |
| 4 | agree | Block misattributes identity maps to 18.2(a); remark cites "§24 Ex. 4" (should be Example 4) |
| 5 | agree | none |
| 6 | agree (math) / **disagree** ("What counts") | False claim that one-point removal cannot work in (e) |
| 7 | agree (math) / **disagree** (remark) | Thm 18.2(c) used but not in block; remark about higher dimensions is false; "§24 Ex. 5" should be Example 5 |
| 8 | agree | Minor block inconsistency (says "expansion" but Problem 6 states no expansion) |
| 9 | agree | Two wrong citations in block; Thm 18.2(c) missing |
| 10 | **disagree** on (d) | Closure conclusion does not follow; four facts used but not provided |
| 11 | agree | (b) "exactly one path component" is false for U = ∅; "§24 Ex. 3" should be Example 3 |
| 12 | agree | none |
| 13 | agree | (c)(ii) "not closed" asserted without reason (minor) |
| 14 | agree | Hint uses T'' but the statement never names it |
| 15 | agree | none |
| 16 | agree | Minor: S^1 closed not justified; restriction f\|_A not in block |
| 17 | agree | Composites and projections continuous used but not in block |
| 18 | agree | none |
| 19 | agree | (c) uses Thm 21.3, which is not in block (18.1(4) would do) |
| 20 | agree | Remark quotes Munkres p. 174 (unverified) |
| 21 | agree | none of substance |
| 22 | agree (solution) / **disagree** (hint) | Hint (e) S=(0,δ/2) is wrong for δ>2 (the solution silently fixes it); "(invented)" tag; X≠∅ |
| 23 | agree | (a) likely more than 5 min |
| 24 | agree | "§29 Ex. 2" should be Example 2 |
| 25 | agree | (a) algebra likely more than 5 min; remark cites "§29 Example 4" (unverified) |

---

## Concrete errors (offending text quoted)

### E1. Problem 10(d): conclusion about closures does not follow (most serious)
Solution s2.tex (10)(d):
> "and $T\subset\ol S$ (Problem 9(c)) with $S$ path connected, so closures of path connected sets need not be path connected."

This is a non sequitur. The claim is about cl S. The sheet proved only T ⊂ cl S. A non-path-connected *subset* T of cl S says nothing about whether cl S itself is path connected. The statement 10(d) asks for exactly this conclusion ("Conclude: ... (Munkres Ex. 24.8(b)) the closure of a path-connected set need not be path connected"). The Problem 9 rigour note explicitly brags that it is not needed:
> "Note that we never needed $T=\ol S$ (the other inclusion) ... know which inclusion your argument uses."

Here it *is* needed. There are two fixes:
- (i) Work in the ambient space T. cl_T(S) = cl(S) ∩ T = T (Munkres Thm 17.4; add it to the P10 block). So S is a path-connected subspace of the space T whose closure *in T* is T, which is not path connected. This is a one-line fix.
- (ii) Prove cl S ⊂ T as an extra step: points with x≠0 in the closure lie on the graph, which is closed in (0,1]×R; and |y|≤1.

Then fix the P9 rigour note: say the reverse inclusion is needed only for the Ex. 24.8(b) remark, or that (i) avoids it.

### E2. Problem 7 remark is false
s1.tex (7):
> "This is the 1-dimensional case of the Borsuk--Ulam phenomenon; the same proof fails in higher dimensions (more is needed)."

For f: S^n → R (n ≥ 1) the *same* proof works verbatim: g is odd, S^n is connected (Example 5), so the IVT applies. What needs more is Borsuk–Ulam for f: S^n → R^n. Reword it, e.g. "the same proof works for real-valued f on any S^n; the genuine Borsuk–Ulam theorem (S^n → R^n) needs more."

### E3. Problem 6 "What counts as complete": false claim
> "In (e), a one-point removal does \emph{not} work ($[0,1]-\{0\}$ and $(0,1]-\{1\}$ are both connected); this is why two points are removed."

One-point removal does work if you pick the point well. Let h:(0,1]→[0,1] be a homeomorphism. One of h^{-1}(0), h^{-1}(1) is some s ≠ 1. Then (0,1]−{s} is disconnected (by (b)), while [0,1] minus an endpoint is connected. The quoted text only shows that one particular choice fails. Replace it with "removing 0 from [0,1] and 1 from (0,1] does not distinguish them; either remove two points, or remove the preimage of an endpoint."

### E4. Problem 22(e) hint is wrong for large δ
Sheet hint:
> "(e) For $\delta>0$, look at $S=(0,\delta/2)$."

If δ > 2, then (0,δ/2) ⊄ X=(0,1), so S is not a subset of X. The official solution quietly uses `S=(0,\min(\delta,1)/2)`, so the hint and the solution disagree. Fix the hint to match the solution, or add "WLOG δ ≤ 1 (a smaller positive number is still a Lebesgue number)".

### E5. Problem 11(b) statement is false for U = ∅
> "Show: if moreover $U$ is connected, then $U$ has exactly one path component"

By Problem 1's definition, ∅ is connected, and it has zero path components. The solution patches this ("$U\neq\emptyset$ assumed, the empty case being trivial"), but the statement should say "nonempty" or "at most one".

### E6. Problem 9 block: two wrong citations
> "\textbf{Problem 8(c)} (from §24 Ex.\,5)"

Problem 8's own source line says this is §24 **Exercise 8(c)**. Munkres §24 Exercise 5 is unrelated (a linear-continuum question).
> "(Munkres §24 Ex.\,7 states $T=\ol S$ ...)"

This should be **Example 7**. Elsewhere on the sheet "Ex." means Exercise, and the problem's own source line says "Example 7".

### E7. Problem 1 remark is muddled
> "This is why ``connected'' is called a property that gets weaker as the topology gets finer"

A finer topology makes connectedness *harder* to satisfy. Nobody "calls" it this, and "weaker" reads backwards. Suggested wording: "connectedness passes from finer to coarser topologies; compactness behaves the same way (Problem 14)."

### E8. "Ex." used for both Example and Exercise (systematic)
Instances where an **Example** is meant but "Ex." is written:
- P4 remark "§24 Ex. 4"
- P7(c) solution "§24 Ex. 5" (the block correctly says "Example 5")
- P9 block "§24 Ex. 7"
- P11(c) solution "§24 Ex. 3"
- P20 Use line and solution (c) "§26 Ex. 1" (the block says "Example 1")
- P24(d) solution "§29 Ex. 2"

Exercises are also written "Ex." (P8 remark "Ex. 24.8(b)", P12 remark "§23 Ex. 5", P9 block "§24 Ex. 5"). Write "Example" in full everywhere.

---

## Facts used in the solutions but NOT in that problem's Before-you-start block

| Problem / step | Fact used | Notes |
|---|---|---|
| 7(b) | **Thm 18.2(c)** (composites) | The sheet's own Use line cites it; the block lists only 18.2(d),(e). It first appears in P8's block. |
| 7(a) | projections π_i continuous | Derivable from 18.4 + identity, but identity continuity is only in P4's block. |
| 9(a) | **Thm 18.2(c)** (sin∘(1/x)) | Solution cites "Thm 18.2(c)". |
| 10(a) | closed in closed subspace [a,c] ⇒ closed in R (Munkres Thm 17.3) | "hence closed in $\R$ ($[a,c]$ is closed in $\R$)" |
| 10(b) | **Thm 18.4**, Thm 18.2(d) | The Use line cites Thm 18.4; it is not in the block. |
| 10(c) | [0,1/n] connected (Cor 24.2); restriction of x | "x is continuous on the connected $[0,1/n]$" has no source |
| 10(d) | cl S = T, or Thm 17.4 (closure in a subspace) | See E1 |
| 16(a) | restriction f\|_A (18.2(d)) | "Thm 26.5, applied to $f|_A$" |
| 16(e)(ii), 23(d) | S^1 / S^{n−1} closed in R^n | Not argued; for 23 it follows from (c) applied to N=‖·‖ |
| 17(a),(e) | composites (18.2(c)), projections continuous | "coordinates $g\circ\pi_1$, $g\circ\pi_2$" |
| 19(c) | **Thm 21.3** (sequential continuity) | Not in P19 block; either add it or argue with 18.1(4): V=(−1,1), any U∋0 contains x∈(0,1) with 1/x>1 |
| 21(d) | composites | minor |
| 22(a),(b) | X ≠ ∅ (min over a finite nonempty set; 𝒜 ≠ ∅ for S=∅) | Unstated hypothesis |
| 21(b),(c), 23(d) | EVT for a **nonempty** compact domain | The block's EVT statement omits nonemptiness; it is harmless here because nonemptiness is assumed or checked |

Other block inaccuracies:
- **P4 block**: "Thm 18.2(a): constant maps are continuous. Identity maps are continuous." In Munkres, 18.2(a) is constants only. The identity is the inclusion X ⊂ X, which is 18.2(b).
- **P8 block**: "(e) range restriction/expansion (Problem 6)". Problem 6 states only restriction. Expansion is not used, so delete the word.
- **P22 block**: "Diameter (§27)". Munkres defines diameter in §20, together with "bounded", and requires S nonempty. I am fairly confident of this.

---

## Statement / meta issues (not errors in the solutions)

- **P10(d)**: the statement asks for a conclusion that the sheet's material does not support without E1's fix.
- **P14(c)**: the hint "Apply (b) to the pair $\mathcal T,\mathcal T''$" uses a name the statement never introduces. Write "a topology $\mathcal T''$ strictly finer/coarser than $\mathcal T$".
- **P22 source line**: it prints "(invented)" on the *sheet*. That marker is defined only in solutions.tex ("'(invented)' marks a problem not taken from a book"), not in sheet.tex. It is also inaccurate: (b) is Lee's proof and (d) is Munkres's proof. Drop it or define it on the sheet.
- **P13(c)(ii)**: the solution says "they are not closed" with no reason. Add "0 is a limit point of (0,1/n) not in it".
- **Unverified** (please check against the book): P20 remark's quotation "clearly ridiculous as it stands" (p. 174); P25 remark "Munkres states the case n=2 in §29 Example 4"; P25 block "Thm 29.1 (as proved, Step 2)" (the step number); P1 "§23, p. 148"; P8 "§25 (p. 160)"; Lee numbering (Lemma 4.21, 4.25, Prop 4.17, Problems 4-5, 4-8, 4-12).

---

## Steps likely over 5 minutes for a strong student

- **P10(c)**: choosing u = 1/(π/2+kπ) below x(1/n) with the right parity, then running the IVT on x|[0,1/n] and checking t_n ≠ 0, 1/n. Even with the hint this is about 8–10 min.
- **P23(a)**: the reduction. You must check that N is a norm, that T is an isometry, that T maps balls onto balls, and that two norms on V both correspond to the euclidean topology. About 10 min if done honestly. Consider splitting it into (a1) N is a norm and T is an isometry, and (a2) the transport of topologies.
- **P25(a)**: two composite identities plus continuity of both maps. The algebra alone takes 5–10 min.
- **P17(e)**: continuity of G plus the full fibre classification, including the corner fibre. About 5–8 min.
- **P21(c)**: setting up B = X−U, positivity via (a), the EVT, and the final contradiction. Borderline, about 6 min.
- **P10(e)**: borderline if the student also has to justify that the path relation is symmetric and that S, V are exactly the path components.

---

## ACTION ITEMS (most important first)

1. **P10(d), solution and statement**: replace "and $T\subset\ol S$ ... so closures of path connected sets need not be path connected" with a valid argument. Either (i) cl_T(S) = cl S ∩ T = T (add Thm 17.4 to the P10 block), or (ii) add a step proving cl S ⊂ T. Also fix the P9 rigour note "we never needed $T=\ol S$", which is contradicted here.
2. **P10 block**: add Thm 18.4 (cited in Use for (b)), Thm 18.2(d) (restriction), Cor 24.2 (needed for the IVT on [0,1/n] in (c)), and "a closed subset of a closed subspace is closed" (Thm 17.3, needed in (a)).
3. **P7 block** (and P9, P17): add Thm 18.2(c), composites are continuous. P7's Use line already cites it. Add "projections are continuous" to P7 and P17.
4. **P7 remark**: replace "the same proof fails in higher dimensions" with a correct statement. The proof works for any f: S^n → R; Borsuk–Ulam concerns S^n → R^n.
5. **P22(e) hint**: change S=(0,δ/2) to S=(0,min(δ,1)/2), matching the solution, or add "WLOG δ ≤ 1".
6. **P9 block**: change "Problem 8(c) (from §24 Ex. 5)" to "(from §24 Exercise 8(c))", and "§24 Ex. 7 states" to "§24 Example 7 states".
7. **P6 "What counts as complete"**: delete or correct "a one-point removal does not work" (removing h^{-1}(endpoint) works).
8. **P11(b) statement**: add "nonempty" ("if moreover U is nonempty and connected") or say "at most one path component".
9. **Global**: write "Example" in full wherever an Example is meant: P4 remark, P7(c), P9 block, P11(c), P20 Use and (c), P24(d).
10. **P19**: either add Thm 21.3 to the block or change (c)'s solution to the neighbourhood argument with 18.1(4), which is already in the block.
11. **P1 remark**: reword "gets weaker as the topology gets finer" to "passes from finer to coarser topologies (it is harder to be connected in a finer topology)".
12. **P14(c)**: name T'' in the statement.
13. **P22**: remove or define the visible "(invented)" tag on the sheet. Add "X ≠ ∅" to the Lebesgue-number setup (or treat X = ∅ separately). Change "Diameter (§27)" to "§20".
14. **Minor block fixes**: P4, move "identity maps are continuous" to 18.2(b); P8, drop "/expansion"; P21/P23, state the EVT for nonempty X; P16(e)(ii)/P23(d), add one line on why S^1 and S^{n−1} are closed; P13(c)(ii), give a reason for "not closed".
15. **Split long steps**: P10(c) (separate choosing u from applying the IVT) and P23(a) (norm/isometry vs. transport of topology). Optionally do the same for P25(a) (τ lands in S^1−{N}, then each identity).
16. **Verify unconfirmed citations** against the book: P20 remark quotation (p. 174), P25 "§29 Example 4", P25 "Thm 29.1 Step 2", and the page numbers p. 148 and p. 160.

---

## Re-verification (round 2)

Files read: /home/claude/work/out/problems.tex (P6, P7, P9–P11, P19, P22, P23 blocks/statements), s1.tex (P6, P7, P9), s2.tex (P10, P11), s3.tex (P19, P22, P23), sheet.tex (conventions line). Only the changed parts were re-checked.

| Item | Verdict | Notes |
|---|---|---|
| P10 block (Thm 17.3, 17.4, 18.2(d), 18.4, projections, Cor 24.2) | **OK** | Every fact the steps now use is in the block. The statements of 17.3 and 17.4 are correct. |
| P10 (a) | **OK** | V = π₁⁻¹({0}) ∩ π₂⁻¹([−1,1]) is closed, then Thm 17.3. Correct. |
| P10 (b) | **OK** | |
| P10 (c)/(d) split | **OK** | (c): u_n = 1/(π/2+kπ) with k ≡ n mod 2 gives 0 < u_n < x(1/n) and sin(1/u_n) = (−1)^n. (d): Cor 24.2 + IVT, with t_n ≠ 0, 1/n checked. Each step is now within 5 minutes. |
| P10 (e) closure in T | **OK** | cl_T S = cl S ∩ T (Thm 17.4) = T, since T ⊂ cl S (Problem 9(c)). This validly answers Ex. 24.8(b) inside the space T. The new rigour note correctly flags the old non-argument. |
| P10 (f) | **Stale cross-reference** | s2.tex (10)(f) reads: "By (d) no point of $S$ is path-related to a point of $V$". After the relabelling, the no-path contradiction is step **(e)**; step (d) only constructs t_n. The Use line "(f): Thm 25.1, Thm 25.2, Problem 9" also omits (e). |
| P9 rigour note | **OK** | It now says cl S ⊂ T is not used and points to Problem 10(e) and Thm 17.4. The label (e) is correct. |
| P11 references to 10(f) | **OK** | Both the Use line in problems.tex and the s2.tex 11(e) solution say "Problem 10(f)", which is correct. No other stale "10(e)" references to the old components step remain. |
| P11 (b) | **OK** | The statement now says "nonempty and connected". The solution justifies "exactly one component" correctly (the component of any x contains the connected set U). |
| P19 (c) | **OK** | It now uses only Thm 18.1(4): V = (−1,1); every open U ∋ 0 contains some 1/n with n ≥ 2, and f(1/n) = n ∉ V. Valid, and the needed fact is in the block. |
| P22 nonempty X | **OK** | The statement says "nonempty compact metric space"; the solution's (a) explains why n ≥ 1. |
| P22 (e) hint | **OK** | It is now (0, min(δ,1)/2), matching the solution. |
| P7 remark | **OK** | Now correct: the same proof works for f: S^n → R; maps S^n → R^n need more. Block additions (18.2(c), projections) are correct. Citation now reads "§24 Example 5". |
| P6 "What counts" | **OK** | Now correct: one-point removal needs a case distinction, and two-point removal avoids it. |
| P23 (a)/(b) split | **OK** | (a): norm axioms, isometry, and T(B_N(x,r)) = B(Tx,r) using surjectivity. (b): "open = union of balls" is now in the block; the transport argument is correct. Basis renamed v_i, which also removes the old clash with the standard basis e_i. |
| P23 (c)–(f) cross-references | **OK** | Every internal reference matches the new labels: (d) cites (c), (e) cites (d), (f) cites (c); the rigour note says "(e) … (d) comes first … uses (c)"; "What counts" says "(a)–(b)"; the Use and Hints lines are relabelled (e) and (f) correctly. S^{n−1} closedness is now in the block. |

### Remaining ACTION ITEMS (round 2)

1. **s2.tex, Problem 10(f)**: change "By (d) no point of $S$ is path-related to a point of $V$" to "By (e) …".
2. **problems.tex, Problem 10 Use line**: change "(f): Thm 25.1, Thm 25.2, Problem 9" to "(f): (e), Thm 25.1, Thm 25.2, Problem 9". Optional, but it keeps the Use line consistent with the solution.

### Applied (round 2)
Both round-2 items applied (s2.tex 10(f) now cites (e); Problem 10 Use line for (f) lists (e)). Recompiled: no errors, no overfull boxes.
