# Verification report — Unit 02 (Munkres Ch. 2, 30 problems)

## How the check was run
- Three fresh checkers that had not seen the solutions (Problems 1–10, 11–20, 21–30). Each first solved every sub-part using only the Before-you-start blocks (their own solutions are in `verify-own-solutions.md`), then read the solutions and wrote the per-problem reports reproduced in full below.
- After the fixes, the problems whose content changed (18, 25, 26, 29, 30) were re-checked by a fourth fresh checker in the same two-step way (report at the end).

## Outcome
- **Mathematical errors in statements or solutions: none found** by any checker (verdict "agree" on all 30 problems).
- **[math] items** were missing Before-you-start items or citations, plus one real gap in a solution: 26(a) did not say why continuity of the pieces as subspaces of R is the same as continuity as subspaces of X. All are fixed; the re-check of the changed problems found no remaining [math] items.

## Action items applied
- P3: integer part added to Before-you-start and to Use (b).
- P4: notation clashes removed (triangle inequality written with u, v, w; rectangle endpoints renamed a₁, b₁, a₂, b₂).
- P5(d): the last sentence no longer uses closures (which first appear in P9).
- P6: the Remark now names continuity too; P8: "induction" dropped; P1: Remark points to the problems that actually use it.
- P8, P9, P11, P16, P17, P19: basis item / topology item / neighbourhood convention added where steps use them; the basis one-liner now says "basis elements are open".
- P9: hint letter clash fixed. P10: rigour note on "cancelling" reworded (the cancellation is valid, but the reason must be said).
- P11: the Remark no longer cites Problem 7.
- P13, P14, P20: goal sentences sharpened (direction of hypotheses; "(a), (b) and Lemma 13.4"; "for this infinite product").
- P16: basis elements of D renamed D′ (was C′, clashing with the domain C).
- P17: Remark wording on Munkres §18 Example 8 corrected (one non-closed piece).
- P18: Use (c) now cites Theorem 18.2(a), not 18.2(d) (citing (d) would assume what is being tested); "open rays are open" and the basis item added; the codomain R of the example made explicit; "fails" changed to "can fail".
- P19: rigour note corrected. Applying Thm 17.5 inside the closure of A is fine if one says so via Thm 17.4; it is not a "category error".
- P20: Remark corrected. The box topology loses Thm 19.6 for R^ω and for R^J with J infinite, not for arbitrary infinite products.
- P25, P26, P29, P30: standard topology on R, basis item, Thm 21.5 (P29), Thm 15.1 and Lemma 13.1 (P30), open rays (P26, P30), subspace-of-a-subspace (P26) added to Before-you-start and cited in Use lines and solutions; cos²+sin²=1 added to P29's trigonometry item.
- P26(a): gap fixed (subspace of a subspace, Problem 5). P26: "What counts as complete" sentence about "open in p(A)" rewritten.
- P29: local-inverse item now states the subspace topology on S¹ − {e(a)}; Use (e) no longer refers to "continuity at 1".
- P30(b) marked optional (not needed for the non-Hausdorff goal); hint "z ≠ origin" changed to "z ∈ X₀"; 30(c) now cites Thm 15.1 + Lemma 13.1.
- Sheet and solutions: Lee numbering stated to be that of the attached PDF (1st edition, 2000).

## Action items not applied (with reason)
- Splitting 18(c), 26(a)–(c), 29(e) into smaller steps (checkers estimated 5–8 min each): left as is; each is still a single idea.
- "Verify Munkres §22 remark on products of open quotient maps" and "the 'delicate' attribution" (P24 source, P21 Remark): checked against the text this session. Munkres §22 says both: "if p and q are open maps … p × q is also an open map, so it is a quotient map" and "This is one of the more delicate questions concerning quotient spaces". Kept.
- Lee numbering (the checkers could not read the Lee scan): Example 3.26, Example 3.18, Lemmas 3.16, 3.17, 3.19, 3.20, Thm 3.29, 3.31, Cor 3.30, 3.32, Exercises 3.8–3.10, Problems 3-1, 3-2, 3-5, 3-6, 3-8, 3-9 were all read in the OCR text of the attached PDF this session. Lemma 3.17 there reads "The restriction of f to any saturated open or closed set is a quotient map", so the translation to Munkres Thm 22.1(1) stands.

---

# ===== verify-report-1-10.md =====

# Verification report, Problems 1–10 (sheet + solutions-A.tex, solutions-B.tex)

Method: solved every sub-part from the Before-you-start (BYS) blocks alone (see `verify-own-solutions-1-10.md`), then compared with the solutions. Citations were checked against the Munkres extract `sheet02/source/munkres-ch2-sections12-22.pdf` (text layer) and the Lee extract (page images; it is Lee 1st ed.).

**Headline: no mathematical errors found in the statements or solutions of P1–P10.** Every claim, counterexample and rigour note I checked is correct. What remains: three small BYS/Use gaps, and a few slightly loose remarks and notation clashes.

---

## Per-problem verdicts

### P1 (Ex. 13.1): **agree**
- Solution matches mine. All facts used are in the BYS.
- Rigour note: correct. It says "a choice" but does not say this is the axiom of choice, which is fine at this level. (It could be avoided with ⋃{U open : U ⊆ A}; optional.)
- Remark: "used implicitly in … Problems 3, 12 and 17". Problems 12 and 17 do cite Problem 1. Problem 3 does not: its openness checks go through the generated-topology definition. Cosmetic.

### P2 (Ex. 13.3; T_c = §12 Ex. 4): **agree**
- (b) and (c) handle the empty cases correctly, including J = ∅. In (e), T_∞ = {∅, X} is correct.
- The rigour note in (b) is correct and to the point.
- Remark citation "§12 Example 3 = finite-complement topology" verified.

### P3 (Ex. 13.8(a),(b)): **agree**
- Statement issue: the (b) covering condition needs a rational (or integer) on each side of x. The Use line for (b) says only "definition of basis", and the hint covers only the intersection condition. The solution uses ⌊x⌋, which is not in the BYS. The BYS does have density of Q, so the fix is just to add it to Use(b).
- The rigour-note example ({[a,b)} meets the second hypothesis of Lemma 13.2 for the standard topology but is not open) checks out.
- Remark: "(a) shows the standard topology has a countable basis". This is true, but countability of ℬ is not proved anywhere. Harmless, since Munkres himself calls ℬ "the countable collection".

### P4 (§13 Ex. 4; Lee Ex. 2.16(a)): **agree**
- Lee Ex. 2.16(a) is verified in the Lee extract (book p. 29). It uses open *cubes*, not rectangles, so "same idea" is a fair description.
- Fact used but not stated: symmetry d(x,q) = d(q,x) in (a). Trivial and visible from the formula.
- Notation clashes (cosmetic but genuinely confusing on paper):
  - The BYS writes the triangle inequality as `d(p,r) ≤ d(p,q)+d(q,r)`, where r is a point. Two lines earlier r is the radius in B(p,r).
  - In (c), `d` is both the metric and the endpoint of (c,d), as in "s = min(…, d − x₂)" next to "d(q,x)".
- Solution Remark citations (§15 Ex. 1, Thm 20.3) verified.

### P5 (Ex. 16.1, Ex. 17.2 = Thm 17.3): **agree**
- Munkres does leave Thm 17.3's proof to the reader ("we leave the proof to you"), so the source line is accurate.
- (d) solution, quoted: "The failing hypothesis: Y=(0,1] is not closed in R (its closure contains 0)". Closure is not in P5's BYS (it first appears in P9), and the claim is asserted, not proved. Better: "by (c) (contrapositive), Y cannot be closed in R", or the same basis-element check at 0. Cosmetic.

### P6 (Ex. 16.4): **agree**
- Solution correct, including the V = ∅ case and the Y = ∅ case in (d).
- Remark, quoted: "Openness plus (d) is what makes π₁ a quotient map in Problem 24". Continuity is also needed (criterion (iii)), so the sentence is mildly misleading. The §22 Ex. 2 citation (hyperbola, π₁ not closed) is verified.
- Source line: "(d) … is used in Problem 24". But P24's BYS cites only "projections are open maps (proved in Problem 6)", and P24 hint (a) has the student re-prove surjectivity. Make the two consistent. Cosmetic.

### P7 (Ex. 19.2 = Thm 19.3, product case): **agree**
- Solution correct. In (e), choosing U_α = X_α off the finite set F is exactly the needed care, and it also means only finitely many choices are made.
- "With J={1,2} this is Thm 16.3". This holds only up to the identification of the §15 product with the §19 product over {1,2} (the subject of P8). Harmless.

### P8 (Ex. 19.4, n = 3): **agree**
- **BYS gap:** (e) needs "basis elements are open in the generated topology", for "(U₁×U₂)×U₃ is a basis element …, hence open". P8's BYS does not list the Basis item at all, not even `\DbasisR`. The one-line `\DprodXYR` gives the basis but not that its elements are open. Add `\DbasisR`.
- Remark, quoted: "For general n the same argument (induction, Munkres Ex. 19.4)". No induction is needed: the identical direct argument works with n−1 factors inside the bracket. Cosmetic.
- The π₁ name clash (§15 projection vs §19 projection) is handled by naming the targets explicitly in both the hint and the solution. Fine.

### P9 (Ex. 17.6, 17.7): **agree**
- **BYS gap:** (e) quotes a proof phrased with "every **neighbourhood** U of x", and the solution reasons with neighbourhoods. P9's BYS does not include the neighbourhood convention (`\DnbhdR`), and Thm 17.5(a) there is phrased with "open set U containing x". Add `\DnbhdR`.
- The (e) counterexample "(−1/n,1/n) meets A_{n+1} but not A_1,…,A_n" is correct. The finite-index repair in the rigour note is correct.
- Remark citation "locally finite, Ex. 18.9(c)" verified.
- Cosmetic: the hint in (d) uses (a,b) with a<0<b while the statement uses {a} for a point.

### P10 (Ex. 17.19(a),(c),(d) + lemma): **agree**
- Solution correct. The rigour note in (a), that both directions of the correspondence are needed, is correct.
- Rigour note in (c): it says one may not "cancel cl U" in general but that it works here because U, Int U ⊆ cl U. That is correct, since then P = S−(S−P). It then says "Do the pointwise argument", which is redundant once the cancellation has been justified. Harmless.

---

## Citations
All Munkres numbers used in P1–P10 (sheet and solutions) match the extract:
- Lemmas 13.1–13.3, 16.1, 16.2
- Theorems 16.3, 17.1–17.3, 17.5, 18.2, 18.4, 19.1, 19.3, 19.6, 20.3
- Exercises 13.1, 13.3, 13.8, 16.1, 16.4, 17.2, 17.6, 17.7, 17.19, 18.9(c), 19.2, 19.4
- §12 Examples 3–4; §13 Examples 1, 2, 4; §15 Example 1; §22 Example 2
- Closed map defined in §22 text; open map in Ex. 16.4

No invented attributions.

---

## ACTION ITEMS (most important first)

No [math] items: no mathematical errors were found. The first three items break the sheet's promise that the BYS contains every needed fact.

1. **[cosmetic, BYS completeness] P8:** add `\DbasisR` to the BYS. Step (e) needs "basis elements are open".
2. **[cosmetic, BYS completeness] P9:** add `\DnbhdR` to the BYS. Step (e) and its quoted "proof" use "neighbourhood".
3. **[cosmetic, BYS completeness] P3 Use (b):** add "density of Q (or integers) for the covering condition". Optionally add a hint for condition (1).
4. **[cosmetic] P5(d) solution:** replace "(its closure contains 0)" with the contrapositive of (c), or with the basis-element check at 0. Closure is not available until P9.
5. **[cosmetic] P6:**
   - Remark: change "Openness plus (d)" to "Continuity, openness and (d)".
   - Make the source line ("(d) used in Problem 24") agree with P24's BYS and hint: either cite P6(d) in P24, or drop the claim.
6. **[cosmetic] P4 notation:** rename the point r in the triangle inequality (e.g. `d(p,u) ≤ d(p,q)+d(q,u)`). Rename the rectangle endpoints in (c), e.g. (a,b)×(c,e) or (a₁,b₁)×(a₂,b₂), so they do not clash with the metric d.
7. **[cosmetic] P8 Remark:** drop "induction". The direct argument generalises verbatim.
8. **[cosmetic] P1 Remark:** P3 does not use Problem 1; cite e.g. Problems 12, 13 and 17.
9. **[cosmetic] P9 hint (d):** use (c,d) or (α,β) for the basis interval, to avoid clashing with the point a.
10. **[cosmetic, optional] P10(c) rigour note:** soften "Do the pointwise argument", since the cancellation is valid when both sets lie in cl U. **P1 rigour note:** could add that the choice of U_x can be avoided.

# ===== verify-report-11-20.md =====

# Verification report, Problems 11-20

Inputs: sheet (`/home/claude/verify/sheet-only/problems-B.tex` P11-12, `problems-D.tex` P13-20, `items.tex`), solutions (`/home/claude/sheet02/solutions-B.tex` P11-12, `solutions-D.tex` P13-20). My own solutions were written first: `/home/claude/verify/out/verify-own-solutions-11-20.md`.
Citations were checked against the source PDFs in `/home/claude/sheet02/source/` (Munkres §§12-22 text; Lee ch. 2-3 by OCR plus a look at the page images).

**Overall:** I found no false mathematical claim in any solution, and every problem statement in 11-20 is correct. All Munkres theorem, example and exercise numbers I checked match the source. Every Lee citation I could read in the scan matches too; for Lemma 3.8 I saw only its last line and the "Prove Lemma 3.8" exercise. The issues are a missing Before-you-start item, one Use line that points to the wrong rule, and a few overstated rigour notes or remarks.

Correction to my step-1 notes: from memory I flagged "P14 (c),(d) = §18 Example 3" as probably wrong. The source shows that in this edition Example 1 is ε-δ, Example 2 is curves and functions from calculus, and **Example 3 is the R vs R_l identity**. The citation is **correct**.

---

## P11: agree
- Solution is correct. The case split, $U_i\times Y$, intersection with $Z$ and the midpoint argument all match mine.
- Facts not in the Before-you-start (BYS) block: "$Y$ is open in $Y$" (topology axiom; `\DtopR` is not in the block, though the solution's "why" names it) and "basis elements are open" (`\DbasisR` is not in the block). Both are trivial.
- Remark: "Together with **Problem 7** and Munkres Theorem 19.4 this makes every subspace of every $\R^n$ Hausdorff". Theorem 19.4 plus (c) is enough. Problem 7 (a product of subspaces is a subspace of the product) plays no role. Perhaps Problem 8 or induction via (b) was meant. [cosmetic]
- Source line: Ex. 17.11 and 17.12 and Theorem 17.11, which Munkres states without proof. Verified.

## P12: agree
- Correct; it matches mine.
- Source: Munkres Ex. 17.13 and Lee Problem 3-5 (diagonal). Both verified.

## P13: agree
- Correct; the quantifier-order rigour note is accurate.
- Source: Ex. 18.1 and §18 Example 1 (open-set ⇒ ε-δ) verified. The remark's pointer to §21 is fine (Theorem 21.1).
- Statement nit: the setup says "Let $f$ be ε-δ continuous", and then (d) assumes the opposite hypothesis. A one-line "(d) is independent of the standing assumption" would help. [cosmetic]

## P14: agree
- Correct. The proof of (d) uses $a/2<0$, which is fine.
- Statement nit: (c) says "Using (a) and Lemma 13.4", but the homeomorphism question needs (b). The Use line correctly lists (b). [cosmetic]
- Source: Ex. 18.3 and §18 Example 3 verified. Lemma 13.4 verified.

## P15: agree
- Correct. "$h=(f')^{-1}$ because it is a two-sided inverse" is a trivial unstated fact.
- "Munkres §18, Example 7" ($[0,1)\to\R^2$ is continuous and injective but not an imbedding) verified. Ex. 18.11 in the remark verified.

## P16: agree
- Correct. "Basis elements are open" is used in (b) but `\DbasisR` is not in the BYS block (trivial).
- Notation clash in the statement and solution of (c): $C$ is the **domain** of $g$, while $C'\in\cC$ is a subset of $D$, and $B'$ is a subset of the space $B$. This is easy to misread; suggest $\cB_B,\cB_D$ with elements $U',V'$. [cosmetic]
- Lee Proposition 3.13 ("a product of continuous maps is continuous ...") verified.

## P17: agree
- Correct. The counterexample in the rigour note ($g(x_0)<f(x)<g(x)<f(x_0)$) is right.
- Fact not provided: "topology axiom (3)" is cited in the Use line and the solution, but `\DtopR` is not in the BYS block. Trivial.
- Rigour note: "Munkres §18, Example 8 shows a pasted map with **non-closed pieces**". In Example 8 the pieces are $(-\infty,0)$ and $[0,\infty)$; only one is not closed. Reword to "with a non-closed piece". [cosmetic]
- The Theorem 18.1 statement (given in full here) is never needed. That is harmless, because P18 relies on it.

## P18: agree with the solution; issues in the statement and BYS block
- **The BYS block is missing an item.** (c) needs $[a,b]$ (and $\{0\}$) closed in $\R$, i.e. that the open rays $(-\infty,a)$ and $(b,\infty)$ are open. The hint even writes $\R-[a,b]=(-\infty,a)\cup(b,\infty)$. The solution asserts "(its complement ... is open)" without a reason. The "Open rays" item is in P17's BYS block but **not** in P18's. Copy it over. [math, minor]
- **Wrong Use pointer:** "(c): ... Theorem 18.2(a),**(d)**". Rule (d) restricts a *continuous* map, but $f$ is not continuous. The restrictions are continuous only because they are constant, which is rule (a). The solution itself uses only (a). Citing (d) invites the circular argument "f|A_i is a restriction, hence continuous". Delete (d). [math]
- The codomain of the example $f$ ($\R$) is never stated. The goal says "for countable $J$ this fails"; it should say "**can** fail". [cosmetic]
- Sources: Ex. 18.9(a),(b),(c) verified. Lee Problem 3-2 (the sets $A_0=\{0\}$, $A_i=[1/(i+1),1/i]$; the gluing lemma fails for infinitely many closed sets) and Exercise 3.4 "Prove Lemma 3.8" verified. Lee's statement uses $f_i$ that agree on overlaps, which matches the solution's rigour note. For Lemma 3.8 I saw only its last line; the "finitely many closed sets" part rests on poor OCR plus the setup's notes.
- Timing: (c) bundles three checks (closed, covering, continuity of the restrictions) and sits right at the 5-minute limit. Consider splitting it.

## P19: agree
- Correct. The indiscrete counterexample in "What counts as complete" works: $g\equiv p$ and $g'(1)=q$ on $[0,1]$. The alternative proof in the Remark (preimage of $\Delta$, Theorem 17.4) is correct, and Theorem 17.4 is verified.
- **Rigour note overstated:** "Applying 17.5 directly to $W$ is a **category error**". It is not. Applying 17.5 inside the space $\cl A$ is legitimate once you know that the closure of $A$ in $\cl A$ is $\cl A\cap\cl A=\cl A$ (Theorem 17.4, the same fact the Remark uses). The honest statement: "17.5 in $X$ needs an open set of $X$, so pass to $O$. Alternatively work in $\cl A$, but then you need Theorem 17.4." [math-adjacent / rigour note]
- Facts not provided: axiom (3) in the subspace, and $A\subseteq\cl A$ (stated only in the full P9 item, not in `\DclosureR`). Both trivial.

## P20: agree
- Correct. §19 Example 2, Ex. 19.5 and Theorems 19.1, 19.4 and 19.6 verified.
- **Remark overstated:** "the box topology loses it as soon as the index set is infinite." This is false for general factors. If all but finitely many $X_\alpha$ are indiscrete (or one-point), box = product and Theorem 19.6 holds. It is true for $\R^J$, or for infinitely many factors that are not indiscrete. Qualify it. [math-adjacent / remark]
- Statement nit: the goal says "only one direction of Theorem 19.6 survives in the box topology". Add "for infinitely many factors (here $\R^\omega$)". [cosmetic]

---

## ACTION ITEMS (ranked)

1. **[math]** P18 Use (c): delete "Theorem 18.2(d)". The restrictions are continuous because they are constant (18.2(a)); 18.2(d) does not apply since $f$ is not continuous.
2. **[math]** P18 BYS block: add the "Open rays (standard)" item from P17 (or an "$[a,b]$ is closed in $\R$" item). The step and the solution currently rely on it without it being provided.
3. **[math]** P19 rigour note: replace "category error" with the correct statement. Using 17.5 inside $\cl A$ is valid with Theorem 17.4; the point is that you must either pass to $O$ open in $X$ or invoke 17.4.
4. **[math]** P20 Remark: qualify "as soon as the index set is infinite" (false when almost all factors are indiscrete); say "for $\R^J$ with $J$ infinite".
5. **[cosmetic]** P11 Remark: drop or replace the irrelevant "Problem 7" (Theorem 19.4 plus (c) suffices).
6. **[cosmetic]** P17 rigour note: "non-closed pieces" should be "a non-closed piece" (Munkres Example 8 has one closed piece).
7. **[cosmetic]** P16(c): rename the basis elements so that $C'$ is not read as a subset of $C$ (the domain of $g$).
8. **[cosmetic]** P18: state the codomain $\R$ of the example $f$. "This fails" should read "this can fail". Consider splitting (c) because of time.
9. **[cosmetic]** P14(c) statement: "Using (a), (b) and Lemma 13.4".
10. **[cosmetic]** Recurring trivial gaps: "basis elements are open" and the topology axioms (`\DtopR`) are used in P11, P16, P17 and P19 but missing from those BYS blocks. Optionally add `\DtopR`/`\DbasisR` or a one-line "basis elements are open" note.
11. **[cosmetic]** P13 and P20 goal wording (standing hypothesis vs. the converse in P13; "for infinitely many factors" in P20).

# ===== verify-report-21-30.md =====

# Verification report, Problems 21–30 (quotient maps)

Method: I solved every sub-part using only the Before-you-start (BYS) blocks first (`verify-own-solutions-21-30.md`), then read `solutions-E1.tex` and `solutions-E2.tex` line by line and checked them against my solutions and against items.tex.

**Overall:** I found **no false mathematical claim** in the statements or solutions of 21–30. Every argument I checked is correct, including the δ-bounds in 26(c), 29(e) and 30(c), and the counterexample in the 27(a) rigour note (R_ℓ→R). The real problems are of three kinds: (1) the BYS blocks are not self-contained, mostly because the standard topology on R is never listed after Problem 21; (2) a few citations are shaky, above all the Lee citations, which follow the 1st-edition numbering without saying so; (3) one scaffold step (30(b)) is not needed for the stated goal, and several steps take more than 5 minutes.

---

## Per-problem verdicts

### 21 — agree
- Correct. The BYS is sufficient (it has the explicit "Two facts about R").
- Cosmetic: the letter `c` is used for a point of A={a,b,c} and also as an interval endpoint, in the BYS ("(c,d)⊆U") and in the solution: "every open interval $(c,d)$ containing $0$ contains … a negative number $c/2$". This is confusing in a problem about the point c. Rename the endpoints to (α,β).
- Remark: "Munkres §22 calls this one of the delicate points about quotient spaces". I can't confirm that Munkres §22 says this (I don't recall "delicate" there). It looks like a paraphrase presented as a citation. Soften it to "cf." or drop the attribution.

### 22 — agree
- The solution is correct. Its use of Thm 18.1(3) in (e) is avoided by deriving it inline: "$p^{-1}(A)=X-p^{-1}(Y-A)$ closed". Good.
- Statement (cosmetic): \Dsat in the BYS already *asserts* the equivalences "equivalently $C=p^{-1}(V)$ … equivalently $C=p^{-1}(p(C))$", which step (a) then asks you to prove. Rephrase \Dsat so it says "(1) is the definition; (2),(3) are equivalent to it, proved in Problem 22(a)".

### 23 — agree
- Correct.
- Cosmetic: the BYS item "Preimage of a composite; identity" contains "If $p\circ f=\id_Y$ then $p$ is surjective (every $y$ equals $p(f(y))$)". That gives away the first half of step (a). Move it into the hint.

### 24 — agree (one citation unsure)
- Correct, including the Y=∅ discussion. The Remark on Munkres §22 Example 7 (p×i_Q) is accurate.
- Citation, unsure: the source line says step (c) "is the remark in Munkres §22 (text) on products of open quotient maps". I could not confirm that Munkres' §22 text contains such a remark. §22 only has Example 7, which shows that products of quotient maps can fail. Verify this against the book; if the remark is absent, attribute (c) to Lee Problem 3-1 / "derived here".

### 25 — agree; BYS insufficient
- The solution is correct.
- **Facts used that the BYS does not provide:**
  - (b): "every open interval $(c,d)\ni0$ contains $c/2<0$, so none lies in $[0,1)$". This needs "an open set of R containing 0 contains an open interval around 0", which is the definition of the standard topology (\DstdRR). Neither \DstdRR nor Problem 21's "not open" fact is in the BYS of 25. The "Facts about R" item lists only positive facts.
  - (c): "$0\in\cl{(0,\infty)}$ [Theorem 17.5(b)]". Thm 17.5(b) needs the basis to be named, which again is \DstdRR.

### 26 — agree; BYS insufficient; one rigour gap; long steps
- The solution is correct.
- **Facts not provided:**
  - (a) "$[0,1],[2,3]$ closed in $\R$ (complements … are open)".
  - (c) "$(1-\delta,1+\delta)\subseteq V$ … [definition of the standard topology]". \DstdRR is not in the BYS of 26.
- **Rigour gap in (a):** "On $[0,1]$, $p$ is the inclusion $[0,1]\to\R$ (continuous, Theorem 18.2(b))". That gives continuity on [0,1] *as a subspace of R*. The pasting lemma needs continuity on [0,1] *as a subspace of X*. The two topologies agree (subspace of a subspace, Munkres Ex. 16.1 / Problem 5), but that fact is neither in the BYS nor mentioned. The rigour note right after it lists what the pasting lemma needs (closed in X, same target Y) and misses the domain topology. Fix: route the map as [0,1]→X→R (two inclusions, 18.2(b),(c)), or cite Problem 5.
- Cosmetic: in (b) the display ends with "…\bigr),\]" and the next sentence starts "With τ". Also, in "What counts as complete" the phrase "forgetting that $V$ must be shown open in $p(A)$, not just in $Y$ (here it is the stronger statement, so it is fine, but it must be said)" contradicts itself. Open in Y is stronger, so that is not a gap. Reword it to "the passage from open in Y to open in p(A) must be stated".
- Citation, unsure: the Remark says "this is the full content of Lee's Lemma 3.17". According to Lee's own errata for ITM **1st edition**, Lemma 3.17 (p. 53) must be *amended* to add "if U is a saturated open or closed set, then π|_U: U→π(U) is a quotient map". So the printed lemma apparently does not contain this statement. "Full content" is doubtful. The same caution applies to the source-line claims "Lee's Lemma 3.17 is Munkres' Theorem 22.1(1)" and "Exercise 3.10 (prove Lee's Lemma 3.17)".
- Timing: (a), (b) and (c) each realistically take 5–8 minutes. (c) bundles four claims.

### 27 — agree
- Correct. The R_ℓ counterexample in the rigour note is right.
- Cosmetic: \DfinerR is listed in the BYS but never used. \RsetR (preimage of a composite) is used in (a) but not listed; it is only in the hint.
- Citation, unverified: the Remark cites "Lee's Corollary 3.32 (uniqueness of quotient spaces)", a new Lee number that appears nowhere in the sheet. I could not verify it. It is plausible only under 1st-edition numbering. Also, "template behind … Munkres' Corollary 22.3(a)" is loose: Munkres proves 22.3 via Thm 22.2, not via the characteristic-property argument.

### 28 — agree
- Correct. The rigour note on the codomain of h is correct and useful.
- Cosmetic: Use (f) cites "Theorem 18.2(a),(e)", but (e) is not needed, because s' maps directly into R².

### 29 — agree; BYS insufficient
- The solution is correct. Its proof of (e) via injectivity of e' is cleaner than the hint's.
- **Facts not provided:**
  - (a): "$t\mapsto2\pi t$ [Theorem 21.5]". \RarithR is **not** in the BYS of 29.
  - (a): "$\cos^2+\sin^2=1$" is not in the "Trigonometry" item. Trivial, but add it.
  - (e): "contains $1-\delta$ … [definition of the standard topology]". \DstdRR is missing.

### 30 — agree; BYS insufficient; superfluous step
- The solution is correct.
- **Citation/fact gap in (c):** "$O_0$ contains a basis element $(a,b)\times(c,d)\ni(0,0)$ [definition of the product topology; Lemma 13.1]". With the basis as defined (U×V, U and V open), Lemma 13.1 only gives some U×V ∋ (0,0). Getting down to intervals needs Thm 15.1 or \DstdRR, and neither is in the BYS. The same applies to (b): "$(\R-\{0\})\times\R$ is open" needs R−{0} open (\DstdRR).
- Minor: in (b), the case "z an origin" should also note that origins never lie in σ(W∩X_0) (because σ(X_0)=X_0). Otherwise the displayed formula is checked only on one side.
- **Statement:** step (b) (σ is a homeomorphism, the saturation formula, p is open) is **not used** in (c) or (d). The goal is "X/~ is not Hausdorff". The solution's Remark admits that (b) is there for Lee's local-Euclidean part. Either drop (b) or label it "side result (used for local Euclideanity)". It is also the longest step, at more than 5 minutes.

---

## Citation audit
- **Munkres:** every Munkres number used in 21–30 matches items.tex and the book: Def/Thm 13.1, 15.1, 16.2, 17.1, 17.2, 17.5, 18.1–18.4, 21.4/21.5, 22.1, 22.2, Cor 22.3; Ex. 16.4, 18.10, 22.1–22.4; §22 Examples 1, 2, 3, 7; §18 Example 6. Unconfirmed: the "§22 remark on products of open quotient maps" (24) and the "delicate points" attribution (21).
- **Lee:** the numbers (Ex. 3.8/3.9/3.10, Lemma 3.16/3.17/3.19/3.20, Thm 3.29/3.31, Example 3.18/3.26, Problems 3-1/3-6/3-8/3-9, Cor 3.32) match the **1st edition (2000)**. Lee's 1st-edition errata puts Exercise 3.8 just before the quotient-map paragraph (p. 52) and Lemma 3.17 on saturated sets (p. 53). The 2nd edition (2011) numbers the quotient material around 3.50–3.80 (its errata cites Example 3.52 and Thm 3.79). **The sheet never says which edition**, so a reader with the current edition will find none of these numbers. I could not check the individual 1st-edition numbers beyond Ex. 3.8 and Lemma 3.17. None of them looks invented, but they are unverified.

---

## ACTION ITEMS (most important first)
1. **[math]** Add \DstdRR (the open-interval basis of R), or Problem 21's "not open" fact, to the BYS of **25, 26, 29, 30**. Steps 25(b),(c), 26(a),(c), 29(e) and 30(b),(c) can't be done from the listed items otherwise. The solutions cite "definition of the standard topology" for things the BYS does not contain.
2. **[math]** Add \RarithR to the BYS of **29**: the solution to (a) cites Thm 21.5 for t↦2πt. Add cos²+sin²=1 to the "Trigonometry" item.
3. **[math]** In 30(c), add Thm 15.1 (\RthmonefiveoneR) to the BYS and cite it, or argue U×V ∋ (0,0) ⇒ U ⊇ (a,b) ∋ 0 using \DstdRR. As written, "definition of product topology; Lemma 13.1" does not give a box of intervals.
4. **[math]** In 26(a), fix the domain-topology gap before the pasting lemma: [0,1] as a subspace of X versus as a subspace of R. Either route through X→R inclusions or cite subspace-of-subspace (Problem 5). Mention it in the rigour note.
5. **[cosmetic]** State the Lee edition (1st ed., 2000) on the sheet. Reword "Lee's Lemma 3.17 is Munkres' Thm 22.1(1)" and "full content of Lee's Lemma 3.17" in light of the 1st-edition erratum to Lemma 3.17. Verify, or remove, the unlisted "Lee Corollary 3.32".
6. **[cosmetic]** In 30, mark step (b) as a side result not needed for the goal, or drop it. Also split it, since it takes more than 5 minutes.
7. **[cosmetic]** Verify the "Munkres §22 remark on products of open quotient maps" (24 source) and the "delicate points" attribution (21 Remark); soften or re-attribute.
8. **[cosmetic]** Split 26(a)–(c) and 29(e) into smaller steps; each realistically takes 5–8 minutes.
9. **[cosmetic]** In 30(b), state that origins are not in σ(W∩X_0) when checking the saturation formula.
10. **[cosmetic]** In 22, rephrase \Dsat so it doesn't assert what 22(a) proves. In 23, move "p∘f=id ⇒ p surjective" from the BYS to the hint.
11. **[cosmetic]** In 21, rename the interval endpoints (c,d) so they don't clash with the point c. In 26, fix the punctuation after the display in (b) and the self-contradictory "What counts as complete" sentence about open in p(A). In 27, drop the unused \DfinerR and list the preimage-of-composite identity. In 28, drop the unneeded "(e)" in Use (f).

# ===== reverify-report.md =====

# Re-verification report: Problems 18, 25, 26, 29, 30

Inputs: sheet in /home/claude/verify/sheet-only2/, solutions in /home/claude/sheet02/solutions-D.tex (18), solutions-E1.tex (25), solutions-E2.tex (26, 29, 30).
My own solutions, written first: /home/claude/verify/out/reverify-own-solutions.md.

**Bottom line:** no mathematical errors in any of the five solutions. All four fixes from the earlier check are in place.
One systematic gap in the BYS blocks remains (G, below), plus some incomplete Use pointers.

**G (recurring):** several steps use "an open set of $\R$ (or $\R^2$) containing $t$ contains a basis element containing $t$".
That fact is the definition of the topology generated by a basis (\Dbasis) or Lemma 13.1. The one-liner \DstdRR says only "standard (basis $(a,b)$)" and does not say what "generated" means.
- In the BYS: Lemma 13.1 is in P30 only. Thm 17.5(b) is in P25, but the solution does not use it.
- Not in the BYS: P18, P26 and P29 have neither.
- The solutions cite it as "definition of the standard topology" (26(c), 29(e)) or "definition of the generated topology" (30(c)), or use it without citing anything (18(d), 25(b)).

---

## Problem 18: AGREE
- **Math:** correct. (a) states the restriction-to-closed-in-$X$ step explicitly via Thm 17.3. (b) names Thm 17.1(3) as the only use of finiteness. (c) now treats $A_0=\{0\}$. (d) computes the preimage correctly.
- **Earlier fix (iii):** the Use for (c) now says 18.2(a), "not 18.2(d)". This is correct and matches the solution.
- **Fact used but not in the BYS:** G in (d): "$0\in U$ gives a basis element $(a,b)\ni0$ inside $U$". The citation is only "subspace topology", and the BYS has no \DbasisR or Lemma 13.1.
- **Citations:** all correct.

## Problem 25: AGREE
- **Math:** correct throughout: $U=[0,1)\times(0,1)$, $q(U)=[0,1)$, $C=\{(x,1/x):x>0\}$, $q(C)=(0,\infty)$, and the section $s$.
- **Fact used but not in the BYS:** G in (b): "every open interval $(c,d)\ni0$ contains $c/2<0$, so none lies in $[0,1)$". Concluding "$[0,1)$ is not open" from this needs the generated-topology definition, which is not in the BYS. Theorem 17.5(b) is in the BYS and would do the job, as the solution itself does in (c), but it is not used in (b).
- **Use pointer:** (b) lists "subspace topology; facts about R". Nothing listed proves that a set is *not* open.
- **Citations:** all correct; Thm 21.5 is in full here (first use).

## Problem 26: AGREE
- **Math:** correct.
  - (a) Earlier fix (ii) is done properly: "here $[0,1]$ carries its topology as a subspace of $\R$, which is the same as its topology as a subspace of $X$ (subspace of a subspace, Problem 5)", applied before the pasting lemma.
  - (b) The closed-map chain is complete.
  - (c) "$0<\delta\le2$" correctly ensures $1-\delta/2\in Y$.
  - (e) Saturation and Lemma 16.2 are each used exactly where needed.
  - The care-box claim "$p^{-1}([1,2])=\{1\}\cup[2,3]$" checks out.
- **Fact used but not in the BYS:** G in (c): "$(1-\delta,1+\delta)\subseteq V$ … (definition of the standard topology)". The BYS has \DstdRR, which does not contain this, and neither \DbasisR nor Lemma 13.1.
- **Use pointer:** Use (a) still omits "subspace of a subspace (Problem 5)", the very step that was added to the BYS and the solution. The student is not pointed to it.
- **Citations:** all correct (Munkres §22 Ex. 1 checked in the source PDF). The remark about Lee Lemma 3.17 is unverifiable here: the Lee PDF has no text layer.

## Problem 29: AGREE
- **Math:** correct.
  - (a) Uses Thm 21.5 and 18.2(c).
  - (c) The local-inverse plus Lemma 16.2 argument is right.
  - (d) Applies Cor 22.3(a) correctly.
  - (e) The argument via $1-\delta$ and injectivity is clean, with $\delta<\tfrac12$ giving $1-\delta>\tfrac12$.
- **Fact used but not in the BYS:** G in (e): "contains $1-\delta$ for some $0<\delta<\frac12$ (definition of the standard topology)". The P29 BYS has no \DbasisR, Lemma 13.1 or Thm 17.5.
- **Use pointers:**
  - (a) omits Thm 21.5 and 18.2(c), which the solution uses; both are in the BYS.
  - (e) says "continuity of $e$ at $1$". Pointwise continuity is not in the BYS (Thm 18.1 is not listed), and the solution uses ordinary continuity ("continuity of $e$"). It also omits "trigonometry" and injectivity of $e'$.
- **Minor ambiguity:** the "local inverses" item does not say that $S^1-\{e(a)\}$ has the subspace topology *of $S^1$*, which Lemma 16.2 needs. That is the natural reading, so this is harmless.
- **Citations:** "Munkres §18 Example 6" is correct (checked in the source PDF). Lee Example 3.26 is unverified.

## Problem 30: AGREE
- **Math:** correct.
  - (b) The saturation formula is proved pointwise, with $\sigma(X_0)=X_0$ handled.
  - (c) Takes arbitrary neighbourhoods, pulls them back, and picks an explicit $\varepsilon$ and an explicit common point.
- **Earlier fix (iv):** (c) now cites Thm 15.1, which is correct.
- **Citation mismatch (minor):** (c) justifies the rectangle step by "definition of the generated topology". \Dbasis is not in the P30 BYS; Lemma 13.1 is, and Lemma 13.1 is not named in Use (c).
- **Fact used but not in the BYS (trivial):** (b) "$(\R-\{0\})\times\R$ is open" needs $\R-\{0\}$ open, i.e. open rays, which are not in the P30 BYS.
- **Hint (b) wording:** "a point $z\ne$ origin" is ambiguous in a space with two origins. Better: "$z\in X_0$".

---

## ACTION ITEMS (ranked)

There are no [math] items: no mathematical error was found in Problems 18, 25, 26, 29 or 30.

1. **[cosmetic, BYS gap]** Add \DbasisR (generated topology: $U$ open iff each point has a basis element inside $U$) or \RlemmaonethreeoneR to the BYS of **P18, P26, P29**. Each one uses G with no BYS item behind it: 18(d), 26(c), 29(e). For **P25**, either add the same item, or rewrite 25(b)'s non-openness of $[0,1)$ via Thm 17.5(b), as 25(c) already does.
2. **[cosmetic, citation]** Make the solutions cite the item that is actually in the BYS:
   - 26(c), 29(e) "definition of the standard topology" becomes \DbasisR / Lemma 13.1, once item 1 is done.
   - 30(c) "definition of the generated topology" becomes "Lemma 13.1".
   - 18(d) should name it at all.
3. **[cosmetic, Use pointer]** P26 Use (a): add "subspace of a subspace (Problem 5)". This is the step the earlier fix (ii) was about.
4. **[cosmetic, Use pointer]**
   - P25 Use (b): add Thm 17.5 (or G) for "$q(U)$ is not open".
   - P30 Use (c): add Lemma 13.1.
5. **[cosmetic, Use pointer]**
   - P29 Use (a): add Thm 21.5 and 18.2(c).
   - P29 Use (e): replace "continuity of $e$ at $1$" with "continuity of $e$", and add "trigonometry / injectivity of $e'$".
6. **[cosmetic]**
   - P30 Hint (b): "$z\ne$ origin" becomes "$z\in X_0$".
   - P30 BYS: optionally add "open rays are open" for $\R-\{0\}$.
   - P29 "local inverses" item: add "(subspace of $S^1$)".
   - P18 Use (c): mention $A_0=\{0\}=[0,0]\cap X$.
7. **[unverified]** The Lee numbering is unchecked because source/lee-ch2-3.pdf has no text layer: Example 3.26, Problems 3-2, 3-8, 3-9, Exercise 3.10, Lemma 3.17. The Munkres references were checked against the source PDF and are correct: §18 Ex. 6, §22 Ex. 1, §22 Ex. 2 (the hyperbola).
