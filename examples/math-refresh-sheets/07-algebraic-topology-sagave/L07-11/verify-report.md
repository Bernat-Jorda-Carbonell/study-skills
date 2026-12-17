# Verification report: Lectures 7-11 exercise sheet + solutions

Method: Phase 1 (independent solutions from the Before-you-start blocks only) is in
`/home/claude/work/verify/verify-own-solutions.md`, written before phase2/ was opened. Phase 2 compared
those with `phase2/sol-{1,2,3}.tex` and spot-checked every citation of the notes against
`src/sagave.txt` (and the Lee/Hatcher citations against `src/lee.txt`, `src/hatcher.txt`).
The 2017 course-sheet numbers (Ex 6.1, 7.1, 7.3, 7.4, 8.1, 8.4, 9.2, 10.1-10.3) cannot be checked: no
source file. They are consistent with how the notes cite "Exercise 6.1/6.3/7.2/12.5".

## Things specifically checked and found CORRECT

- **(7.1) fails in degree 0.** Notes p.45 print `∂∘β = β∘∂ + (-1)^{m+1} id` with no degree restriction. In degree 0, `∂β(a(w0)) = a(b) - a(w0)`. So the correct formula is `∂βx = -x + ε(x)(b)`, and (7.1) holds exactly on ker ε. The notes use it in degree 0 only for `x = u_0∂(a·1)`, where ε(x)=0. The sheet and solution are right.
- **(7.2) signs.** I checked them in general (not only for n=1). They match the notes, and u_1, D_1 match the hint.
- **Def 5.11 sign clash.** Def 5.11 defines a homotopy "from f0 to f1" by `∂P+P∂ = f1 - f0`. Prop 7.1 calls D "a chain homotopy from id to u" while `∂D+D∂ = id - u`. The proof of Thm 7.6 also says "P_k is a chain homotopy from id to u^k". Both are reversed relative to Def 5.11. The claim is correct.
- **Lemma 7.5's constant.** The notes write "(n/(n+1))^{k_j} ≤ ε_j". Two defects, as claimed: the factor diam Δ^n = √2 is missing, and the inequality should be strict. The notes also apply the Lebesgue lemma to the possibly non-open cover (σ_j^{-1}(O_i)), and cite it as "Exercise 12.5". Both confirmed.
- **Affine-simplex typo.** The notes print `t_1 v_0 + ... + t_n v_n`. Confirmed.
- **Klein bottle.** The relation `(s,0)~(1-s,1), (0,t)~(1,t)` gives boundary word `a b a b^{-1}`. The top edge runs forwards along a via `(1-u,1) ~ (u,0)`. This gives ∂_2 = 2εa and H = Z, Z/2 ⊕ Z, 0. Correct. The rigour note on edge orientation is good.
- **RP^n local degree (Problem 24).** Checked: the formulas for f|_{U_i} (they match notes p.73); the identity `k_2 τ_* g_1 = a_* k_1 g_1 = a_* j_1(1) = j_2 a_*(1)`; the conclusion `deg F|_{u_1} = (-1)^{n+1} deg F|_{u_2}`; and the h_n adjustment in (c). The solution actually proves the transformation of local generators under ρ. All correct.
- **RP^k cellular complex and Thm 11.9 table.** These match the notes and my computation. **RP^n/RP^m** general table (Problem 24(e)) matches my independent result. Spot checks: RP^4/RP^1 gives Z,0,Z,Z/2,0; RP^3/RP^1 gives Z,0,Z,Z; RP^4/RP^2 gives H_3 = Z/2.
- **Hausdorffness of RP^n via M[x] = xx^T/x^Tx.** Correct. The claim that the notes leave it unproved is confirmed: Lecture 11 says only "checks that ... its target is a Hausdorff space".
- **Point-set arguments.** All correct and correctly hypothesised:
  - closed-saturated restriction of quotient maps (9b);
  - open-saturated restriction (11b);
  - Prop 8.14 for `p|_Ũ × id_[0,1]` (11c);
  - Prop 8.14 inside Example 8.10 (9c);
  - tube lemma (8);
  - subspace topology of RP^n in RP^∞ via closed sets (15a).
  
  The Prop 6.4 quotation ("The implicit claim that H' is continuous ... can be deduced from Proposition 8.14 below") is verbatim.
- **Degree-0 edge cases handled correctly:**
  - Problem 1(b): m=0;
  - Problem 3(d): n=0;
  - Problem 4(c): degree 0;
  - Problem 6(e): n=0, with Remark 11.5 confirmed to state L/∅ = L ⊔ {*};
  - Problem 13(b): n=0;
  - Problem 16(a),(d): n=0, k=0;
  - Problem 19: n=1 with h_0.

## Per-problem verdicts

Legend: **Errors** = mathematical errors in the solution. **Extra facts** = facts used that are not in the BYS block. **Statement**, **Rigour notes**, **Citations** as requested.

### P1 (A) Barycentric subdivision — AGREE
- Errors: none. (a)-(e) match my phase-1 solutions exactly.
- Extra facts: uniqueness of barycentric coordinates, which is standard.
- Statement: the BYS boundary formula `∂(a(w_0..w_m)) = Σ_{i=0}^m (-1)^i a(w_0..ŵ_i..w_m)` is written for all m; for m=0 it yields an "empty simplex". Add "for m ≥ 1; ∂ = 0 on C'_0". COSMETIC. (The notes have the same omission.)
- Rigour notes: good. The disjointness note is correct, and so is the degenerate-v remark.
- Citations: correct (Lemma 7.3, (7.1), (7.2), Prop 7.1 wording, Def 7.2).

### P2 (B) Lebesgue numbers — AGREE with one error in a rigour note
- **Error (MATH):** rigour note in (c): "The sup of infinitely many continuous functions need not be continuous (take sup_n x^n on [0,1])." On [0,1], sup_{n≥1} x^n = x, which is continuous, so the counterexample is false. Correct examples: sup_n min(1, nx) on [0,1] (0 at 0, 1 elsewhere), or sup_n (1 - x^n) (1 on [0,1), 0 at 1), or inf_n x^n.
- Extra facts: none.
- Statement: fine. The "why is that cover not directly allowed?" question matches the notes, which apply the Lebesgue lemma to (σ_j^{-1}(O_i)).
- Citations: "Exercise 12.5" confirmed in the notes. Lee Lemma 7.18 is the Lebesgue Number Lemma: confirmed. Remark: Thm 6.18 = Excision, confirmed.

### P3 (C) Lemmas 7.4, 7.5 — AGREE
- Errors: none. Claims about the notes' "(n/(n+1))^{k_j} ≤ ε_j" are verified verbatim.
- Rigour note on (e) (Prop 7.1(iii) needed for k > k_j): correct and apt.

### P4 (D) Chain homotopies compose — AGREE
- Errors: none.
- Optional COSMETIC: in (d), also mention that the proof of Thm 7.6 calls P_k "a chain homotopy from id to u^k", the same reversal.

### P5 (E) Thm 7.6 — AGREE
- Errors: none in the solution.
- Remark overclaims: "Everything in Lectures 4–6 that was 'stated now, proved later' is now proved." This is false. The continuity claim in the proof of Prop 6.4 is explicitly deferred to Prop 8.14 (Lecture 8), and that is Problem 9 of this very sheet. COSMETIC: change to "... except the continuity claim in Prop 6.4, which needs Prop 8.14 (Problem 9)".
- Citations: "Thm 7.6, which is Thm 6.17" confirmed. Thm 6.15 = Mayer-Vietoris, Thm 6.18 = Excision: confirmed.

### P6 (F) S^n ≅ D^n/∂D^n — AGREE
- Errors: none. The inverse map and norm checks match mine. The rigour-note counterexample [0,1) → S^1 is correct.
- Citations: Example 8.5(i) and Remark 11.5 confirmed.

### P7 (G) Universal property of the pushout — AGREE
- Errors: none. Def 8.2 does state the universal property without proof: confirmed.

### P8 (H) Tube lemma, local compactness — AGREE
- Errors: none. Def 8.1(i)-(iii), Def 8.12, Example 8.13, Prop 8.14 and "Exercise 6.1" in its proof: all confirmed. Lee Lemma 4.35 = Tube Lemma (Y compact): confirmed.

### P9 (I) Homotopies on quotients — AGREE
- Errors: none. The closed-saturated restriction proof is correct, and the rigour note on product vs quotient topology is correct.
- Citations: the rigour note in (b) says "Lee, Problem 3-11, gives a counterexample for an unsaturated open set". Lee 3-11 *asks the reader* to give one (no counterexample is printed). Change "gives" to "asks for". COSMETIC. Lee Prop 3.62(d) and Exercise 3.63 confirmed. Example 8.10, Prop 8.8, Cor 8.9 confirmed.

### P10 (J) Hawaiian earring — AGREE
- Errors: none. (e) is a good answer.
- Citations: Lemma 8.18 (sketch, verbatim) confirmed. Lemma 9.1, Cor 9.2, Lemma 9.3, Lemma 9.8, Cor 8.17 confirmed. Lee Cor 5.15 confirmed.

### P11 (K) Neighbourhood retraction — AGREE
- Errors: none. Fibre description, saturation, Prop 8.14 usage and the "open in O ⇒ open in Y" step are all present.
- Citations: Lemma 9.1's proof uses "Exercise 6.3" with exactly this O and r: confirmed. Lemma 9.9 also uses it: confirmed.

### P12 (L) RP^n from RP^{n-1} — AGREE
- Errors: none.
- Extra facts: (e) uses "a finite disjoint union of quasi-compact spaces is quasi-compact". The solution justifies it only as "(finite union)". It is not in the BYS. COSMETIC: add it to the BYS "(standard)" list.
- Citations: the Lecture 11 sketch quote is confirmed. Example 9.6(v) and "Exercise 7.2" confirmed. Lee Problem 5-12 (same F) confirmed.

### P13 (M) Closures of cells — AGREE
- Errors: none. Cor 9.14's parenthetical "it is easy to show ..." is confirmed. Lee Lemma 5.12 says "closure of each cell is contained in a finite subcomplex". That is the input to (d), not literally (d); acceptable.

### P14 (N) Surfaces, χ — AGREE
- Errors: none. Cell counts: T 1,2,1; K 1,2,1; M 2,3,1; RP^2-square 2,2,1. All match mine.
- Citations: Def 9.7, Example 9.6, Thm 10.9 confirmed, as is the remark that two CW structures give the same χ.

### P15 (O) RP^∞ — AGREE
- Errors: none.
- Degree-0 edge: (a) says "(i) by Problem 12", but Problem 12 assumes n ≥ 1. The 0-skeleton RP^0 = pt (a 0-cell attached to ∅) should be mentioned. COSMETIC.
- Extra facts: (b) uses Lemma 9.9 (RP^∞ Hausdorff), which is not in this BYS. Either add it, or use Cor 10.1 (which is in the BYS) as the primary route. COSMETIC.
- Citations: Cor 10.1, Prop 10.12, Thm 10.7 (absolute CW complex, no finiteness) confirmed.

### P16 (P) Vanishing, H_n(X_n) free — AGREE
- Errors: none.
- Remark: "(d) is also the first half of the proof of Thm 10.7: ker ∂_n ≅ H_n(X_n)". The notes' first half identifies **H_n(X_n, X_{n-2})** with ker ∂_n, not H_n(X_n). The two are isomorphic via the LES, but the attribution is inaccurate. COSMETIC.
- Citations: Lemma 10.4, 10.5 ("for all n ≥ 0", i.e. stated for k = n), 10.10, Cor 10.11, Prop 10.2 confirmed. Ex 4.3-4.5 content confirmed: the "Q=0=S ⇒ R=0" form is a special case of the notes' Ex 4.5. Hatcher 2.1.22(a) and 2.2.15 confirmed.

### P17 (Q) Euler characteristic — AGREE
- Errors: none.
- Extra facts: (c) uses "Thm 2.16 with A=k", which is not in this problem's BYS. The BYS/hint route is H_0 = H̃_0 ⊕ k. COSMETIC: add Thm 2.16, or follow the hint.
- Rigour note in (b): "That is why Cor 10.8 is stated with a field k." This is speculative: the Z-rank version is equally true (and is Hatcher's form). Soften to "Over a field rank–nullity suffices; over Z one needs rank additivity". COSMETIC.
- Citations: Cor 10.8 cites "Exercise 2.4": confirmed. Hatcher 2.2.20/21 confirmed.

### P18 (R) Vanishing differentials — AGREE
- Errors: none. The R(b) rigour-note claim that this is the notes' torus argument is confirmed (notes p.70). The remark on CP^2 vs S^2∨S^4 is correct. Thm 10.16, Def 10.15 and Hatcher 2.1.22(b) confirmed.

### P19 (S) Graphs — AGREE
- Errors: none. All four cases in (b) match mine. The rigour note distinguishing the global sign (Remark 11.6) from per-edge reorientation is correct.
- Extra facts: (e) asserts "X is connected, i.e. path connected for a graph" without justification. Thm 2.16 needs path-connected. COSMETIC: add it to the BYS, or define "connected graph" combinatorially.
- Statement: (c) assumes the edges of Example 9.6(ii) are oriented v_i → v_{i+1}. The notes don't specify orientations. Say so (the answer is independent). COSMETIC.

### P20 (T) Degree 2 and 3 — AGREE
- Errors: none in the results.
- Rigour/notation: (a) uses the symbol π_β, which is never defined on the sheet; the BYS of Problem 19 only defines q_β. It also asserts without reason that D^1/∂D^1 → X_1/X_0 is a homeomorphism. A reason is needed: a continuous bijection from quasi-compact to Hausdorff (Def 8.1(iii)), or the notes' remark that characteristic maps are closed. COSMETIC.
- (d) says "possibly different ε". Since ψ depends only on X_1 and h_1, ε is the same. COSMETIC.
- Citations: Hatcher 2.2.13 confirmed, including (b) X ≃ S^2.

### P21 (U) Klein bottle — AGREE
- Errors: none. Word abab^{-1} and H_* confirmed.
- Citations: "Fact W (derived from Thm 3.6 and π_1(S^1) ≅ Z)": Thm 3.6 is the Hurewicz statement φ^ab iso. Confirmed. The notes' torus computation runs through v, w, v^{-1}, w^{-1} and concludes a_v = a_w = 0: confirmed. Cor 4.19 confirmed.

### P22 (V) Two quotients of S^2 — AGREE
- Errors: none. H(X) = Z,Z,Z; H(Y) = Z, Z/2, Z with generator e_+ - e_-.
- Rigour note in (b): "(both restricting to the identity of S^1)" is inaccurate. Both restrict to the quotient map S^1 → Y_1, as the BYS and the solution's main text say. COSMETIC.
- Citations: Hatcher 2.2.9(a), 2.2.10 and Example 8.7 confirmed.

### P23 (W) Local degrees — AGREE on results; one hypothesis mismatch
- **Issue (MATH, low):** (b) is stated for f, g "satisfying the setup with the same u_i, U_i, V", which implies f^{-1}(v) = g^{-1}(v). In (c) it is applied to F vs id and F vs r. Then F^{-1}(N) = {N, S}, while id^{-1}(N) = {N} and r^{-1}(N) = {S}. So (b) as stated does not cover its use. The proof of (b) only uses data at one index, so the fix is to restate (b) per index. Suggested wording: "Let f,g satisfy the setup (possibly with different preimage sets), let u ∈ U with f^{-1}(v) ∩ U = {u} = g^{-1}(v) ∩ U, f(U), g(U) ⊆ V and f|_U = g|_U. Then deg f|_u = deg g|_u." Adjust the solution's (b) accordingly.
- Cosmetic: Problem 23 indexes S^n ⊂ R^{n+1} by x_0..x_n, while Problem 24 uses x_1..x_{n+1}.
- Citations: Def 11.7, Prop 11.8, Cor 6.9 (reflection in any coordinate has degree -1), Cor 6.3 confirmed.

### P24 (X) Cellular differential of RP^n; RP^n/RP^m — AGREE except a degree-0 edge
- **Issue (MATH, low):** (c) concludes "∂_j = ±2 for even j and ∂_j = 0 for odd j (1 ≤ j ≤ k)". The argument gives ∂_{n+1} only for n ≥ 1 (the Lecture 11 setup assumes n ≥ 1, and Def 11.7 is stated for n ≥ 1). So ∂_1 (n = 0) is not covered. Fix: add "∂_1 = 0 since RP^k has one 0-cell (Problem 19(b))". (The notes have the same gap.)
- Statement/naming (COSMETIC): the sheet's k_i is H_n(U_i, U_i∖u_i) → H_n(S^n, S^n∖u_i), which is the notes' `t` (or p_i∘k_i). The notes' k_i lands in H_n(S^n, S^n∖f^{-1}(v)). Rename it, or add a footnote, to avoid confusion when reading the notes alongside.
- Citations: Cor 6.10, Remark 11.6, Thm 11.4, Thm 11.9 confirmed. The notes' sentence "Therefore we can choose h_n such that ... local degree 1 at u_1" is confirmed. Lee 13-9 (P^3) confirmed. Hatcher 2.2.19 confirmed; Hatcher allows m = 0, the sheet restricts to m ≥ 1, which is fine.

## No invented theorem names or attributions found
All named results are named in the source: "Small Simplices" Thm 6.17, "Excision" Thm 6.18, Lee's "Tube Lemma" 4.35 and "Lebesgue Number Lemma" 7.18. "Fact W" and "Fact S" are honestly labelled as derived/take-as-given. "Whitehead"-type attributions are not made.

---

## ACTION ITEMS (most serious first)

1. **MATH: P2(c) solution, rigour note.** Replace the false counterexample "take sup_n x^n on [0,1]", which is in fact continuous since it equals x. Use "take sup_n min(1, nx) on [0,1], which is 0 at 0 and 1 elsewhere", or "sup_n (1 - x^n)".
2. **MATH: P23(b) statement and solution, used in P23(c).** Restate (b) per index, so that it applies when f^{-1}(v) ≠ g^{-1}(v): only f^{-1}(v) ∩ U = {u} = g^{-1}(v) ∩ U, f(U), g(U) ⊆ V and f|_U = g|_U. In the solution of (b), note that Def 11.7 at u involves only (U, U∖u) → (V, V∖v). Without this, (c)'s reduction of F to id and r is outside (b)'s hypotheses.
3. **MATH: P24(c) solution, last sentence; also P24 hint (c).** The derivation covers ∂_{n+1} for n ≥ 1 only. Add: "For j = 1, ∂_1 = 0 because RP^k has a single 0-cell (Problem 19(b))."
4. COSMETIC (rigour gap): **P20(a) solution.** Define or replace π_β (use q_β as in the BYS). Justify that D^1/∂D^1 → X_1/X_0 is a homeomorphism: it is a continuous bijection, quasi-compact → Hausdorff, Def 8.1(iii); add Def 8.1(iii) to the P20 BYS. In (d), say "the same ε" instead of "possibly different ε".
5. COSMETIC: **P5 remark.** "Everything in Lectures 4–6 ... is now proved" is false. Add the exception: the continuity claim in Prop 6.4 needs Prop 8.14 (Problem 9).
6. COSMETIC (citation): **P9(b) rigour note.** "Lee, Problem 3-11, gives a counterexample" → "Lee, Problem 3-11, asks for a counterexample".
7. COSMETIC: **P16 remark.** "(d) is also the first half of the proof of Thm 10.7: ker ∂_n ≅ H_n(X_n)" → "the notes' first half identifies H_n(X_n, X_{n-2}) with ker ∂_n; (d) gives the analogous statement for H_n(X_n)".
8. COSMETIC: **P22(b) rigour note.** "(both restricting to the identity of S^1)" → "(both restricting to the quotient map S^1 → Y_1)".
9. COSMETIC: **P17(b) rigour note.** Soften "That is why Cor 10.8 is stated with a field k". The Z-rank version is also true; the field just lets rank–nullity suffice.
10. COSMETIC (BYS completeness). Add to the BYS blocks:
    - P12: "a finite disjoint union of quasi-compact spaces is quasi-compact";
    - P19: "a connected graph is path-connected", or define connectedness combinatorially;
    - P17: Thm 2.16 with coefficients A = k, or make the solution use the hint's H_0 = H̃_0 ⊕ k;
    - P15: Lemma 9.9, or make the solution's (b) lead with Cor 10.1.
11. COSMETIC (degree-0 edge): **P15(a) solution.** Note that RP^0 = pt is the 0-skeleton (a 0-cell attached to ∅), since Problem 12 needs n ≥ 1.
12. COSMETIC: **P1 BYS.** Qualify the affine boundary formula with "m ≥ 1 (and ∂ = 0 on C'_0)". This matters because (b) is precisely about the m = 0 case.
13. COSMETIC: **P19(c) statement.** Specify the orientation of the edges of Example 9.6(ii) (χ_{α_i} from v_i to v_{i+1}), or note that the answer is independent of it.
14. COSMETIC: **P24 BYS.** Rename the excision map k_i, or footnote it, since the notes' k_i has a different target. Unify coordinate indexing between P23 (x_0..x_n) and P24 (x_1..x_{n+1}).
15. COSMETIC (optional): **P4(d) solution.** Mention that the proof of Thm 7.6 also says "P_k is a chain homotopy from id to u^k", the same reversal as Prop 7.1.

Counts: **3 MATH** items (1-3, all localized, none affecting any final answer or homology table), 12 COSMETIC.

---

## Round 2

I diffed the round2/ files (problems.tex, sol-1.tex, sol-3.tex) against the originals and checked only the changes.

### Problem 2 (B): AGREE, fixed
The rigour note in the (c) solution now uses sup_n min(1, nx) on [0,1]. That function is 0 at 0 and 1 for x > 0 (take n >= 1/x), so it is discontinuous. The counterexample is now correct. No other changes.

### Problem 20 (T): AGREE, fixed
- BYS: Def 8.1(iii) has been added.
- (a): this is now correct. With one 1-cell, q_beta collapses only the base point, so it is the inverse of the map D^1/dD^1 -> X_1/X_0 induced by chi. That map is a bijection: the open disk goes bijectively onto X_1\X_0, and dD^1 goes to X_0. It runs from a quasi-compact space to a Hausdorff one (X_1/X_0 = X_1 = S^1 by the previous sentence), so Def 8.1(iii) makes it a homeomorphism. The undefined symbol pi_beta is gone.
- (d): it now says "the same psi and hence the same eps". Correct.

### Problem 23 (W): AGREE, fixed
- (b) is restated per point and covers different preimage sets. Its hypotheses are exactly what Def 11.7 at u needs: "U one of the chosen neighbourhoods for both maps", f^{-1}(v) ∩ U = {u} = g^{-1}(v) ∩ U, f(U), g(U) ⊆ V, and f|_U = g|_U.
- The (b) solution says why f|_U is a map of pairs, and that the other preimage points do not enter.
- The (c) solution names U = U_+ for (F, id) and U = U_- for (F, r). Both satisfy the setup: id with preimage {N}, chosen neighbourhood U_+, V = U_+; r with preimage {S}, chosen neighbourhood U_-, V = U_+.
- The Use line is updated to match.

### Problem 24 (X): AGREE, fixed
- κ_i replaces k_i consistently in the BYS, the functoriality item, Use, Hint, solution (b) and "What counts". The only k_i left is the deliberate mention of the notes' map, now correctly described as having target H_n(S^n, S^n∖f^{-1}(v)).
- The coordinate note (x_1..x_{n+1}, versus x_0..x_n in Problem 23) is added.
- Solution (c) now restricts the local-degree argument to j >= 2 and settles j = 1 with Problem 19(b) (one 0-cell). The hint says the same. Correct.

### Cosmetic items, spot-checked
All applied correctly, except item 6:
- P1: BYS boundary formula now says "for m>=1 (and ∂ = 0 on C'_0)".
- P4(d): mentions the reversal in the proof of Thm 7.6.
- P5: remark now names the Prop 6.4 / Prop 8.14 exception.
- P12: BYS has "finite disjoint union of quasi-compact spaces is quasi-compact".
- P15: BYS has Lemma 9.9, and solution (a) has the RP^0 case.
- P16: remark is reworded correctly (H_n(X_n, X_{n-2}) ≅ ker ∂_n in the notes).
- P17: (b) rigour note is softened; (c) now uses H_0 = H̃_0 ⊕ k with Cor 6.5, as in the BYS/hint.
- P19: BYS has "connected graph is path connected"; (c) now fixes the orientation of the edges.
- P22: rigour note now says "restricting to the quotient map S^1 -> Y_1".

**Not applied: item 6 (P9(b) rigour note, "Lee, Problem 3-11, gives a counterexample").** This note is in sol-2.tex. That file is not in round2/, and phase2/sol-2.tex still says "gives". Either it was edited somewhere I wasn't given, or it was missed.

### Remaining ACTION ITEMS
1. COSMETIC: **P9(b) solution, rigour note (sol-2.tex).** Change "Lee, Problem 3-11, gives a counterexample" to "asks for a counterexample". Then send the revised sol-2.tex for checking, or confirm where it was applied.
2. COSMETIC: **P19 BYS.** The new item "A connected graph is path connected ..." sits in the Definitions list, before the definition of a graph. Move it to the Results list, after the definition.

There are no remaining MATH items: all three MATH items from round 1 are resolved.

## Round 2 — resolution (by the author)
- Item 6 (P9(b) rigour note, "Lee Problem 3-11 asks for a counterexample") had already been applied in the delivered `sol-2.tex`; the reviewer's round-2 folder contained only a stale copy.
- New cosmetic item (P19 Before-you-start: "a connected graph is path connected" listed under Definitions) applied: moved to the Results list.
- Status: 0 MATH items open, 0 COSMETIC items open.
