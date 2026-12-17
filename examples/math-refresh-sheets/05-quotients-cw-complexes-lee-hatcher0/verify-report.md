# Verification report — Unit 05 (quotients, CW complexes, homotopy; Lee 2nd ed + Hatcher Ch 0)

Date: 2026-11-03. Three independent checks by fresh agents that saw only sheet.tex + problems.tex before writing their own solutions (verify-own-solutions-A.md, -B.md), then compared with solutions.tex.

## Outcome
- Problems 1-14: no mathematical errors in the solutions. Fixed: P1(d) statement ("if moreover q is surjective": false without saturation), P3 remark (misleading claim about charts), P10(c) (why S^{n+1} minus poles = {|w|<1}), P11(a) (converse of the saturation criterion), plus 9 cosmetic items (missing Before-block citations, P13 notation and argument, P3 labels).
- Problems 15-29: no errors in any computation. Fixed: P25 (overstated claim that calling X~ a strong deformation retract is an error; corrected to: this homotopy is not rel X~, and the strong version needs Hatcher Cor 0.21) and the matching P22 note; P20(c) (0-cell case missing); P15(e) (hypothesis {y_0} closed); plus 8 cosmetic items (strong-deformation-retraction wording in P24/26/29, Lemma 4.50 part labels, missing citations, P16 remark).
- Re-check of the changed problems (P15, P20, P22, P24-P26, P29): all OK; four optional wording items applied.
- Book claims flagged as unchecked in report A (Lee Thm 3.79, Ex 3.66, Ex 3.92, Problems 3-16/3-17/3-18, Ex 5.8(e), Prop 5.4, Thm 5.20) were checked by the author against the Lee 2nd-ed text read this session; the Ch. 8 remark in P5 was softened to "cf.".

---

# Report A (Problems 1-14)

# Verification report A: Problems 1-14 (Parts A and B)

Inputs read: sheet_only/problems.tex (P1-P14), intro.tex, preamble.tex, sheet.tex. My own solutions were written first: verify-own-solutions-A.md. The author's solutions are sol/solutions.tex lines 8-259. sol/sA.tex and sol/sB.tex are byte-identical to those lines, apart from two `\clearpage` lines, so one comparison covers all three files.

**Overall:** I agree with all 14 problems mathematically. I re-derived every proof step independently. Every explicit formula checks out: P8 q and its inverse, P10 G and its inverse, P12 f_+- and their inverses, and the P13 "at most three intervals" count. I found no false theorem, no wrong direction of implication, no wrong fiber description and no misuse of the closed map lemma in the proofs.

The problems I did find sit in four places:
- one mathematically misleading remark (P3);
- one statement wording that is false on a literal reading (P1(d));
- a few small rigour gaps in the solutions (P10(c), P11(a), P13(a));
- citation and consistency issues, including several claims about what Lee's book says that nothing in the sheet backs up.

Counts: 0 disagreements on the mathematics, 1 disagreement with a remark (P3), and several "unsure" verdicts, all on book citations that I cannot verify from the sheet.

---

## Problem 1: Saturated sets. Verdict: agree

- The solution matches mine. The cycle (i)=>(iv)=>(ii)=>(i), plus (ii)=>(iii)=>(i), is complete.
- **Statement issue (MATH wording).** Statement (d) reads: "Show that if $U$ is saturated, then so is $X\sm U$, and that if $q$ is surjective then $q(X\sm U)=Y\sm q(U)$." Read literally, the second clause has no saturation hypothesis, and then it is false: take $\omega$ and $U=\{0\}$. The solution's own rigour note says "Both hypotheses are needed for $q(X\sm U)=Y\sm q(U)$", so the statement should say it too.
- The rigour note's counterexample ($\omega([0,\tfrac12))$ and $\omega([\tfrac12,1])$ both contain 1) is correct.
- Facts used beyond the Before block: none.

## Problem 2: Prop 3.60. Verdict: agree

- The solution is correct and complete.
- **Overstated remark.** "Prop 3.67 (open or closed continuous surjections are quotient maps) and the closed map lemma are immediate corollaries." The closed map lemma is not an immediate corollary of 3.60. It needs Prop 4.36(a), (b) and Thm 4.32 (see Problem 6(a)). Also, the citation "Prop 3.67" conflicts with Problem 6, which cites the same fact as **Prop 3.69(b)** (see the cross-cutting section below).

## Problem 3: Prop 3.62(a)-(d). Verdict: agree with the proofs; disagree with the Remark

- Proofs (a)-(d) are correct. The parenthetical about the closed case in the rigour note is fine: closed in $U$ plus $U$ closed gives closed in $X$, then 3.62(c).
- **Statement (COSMETIC).** enumerate already prints (a)-(d), and each item text starts again with "(a)", "(b)", .... The PDF shows "(a) (a) Let $p$...", and "(c) Prove (c) by taking complements" reads as circular.
- **Remark (MATH, misleading).** "(d) is how charts are produced on quotient manifolds (Lee Thm 3.79, Problem 3-16): restrict $q$ to a saturated open set on which it is injective and apply (b)."
  - A saturated open set on which $q$ is injective is a union of singleton fibers. So this only works where no identification happens.
  - For the standard quotient manifolds (orbit spaces of covering actions, $\R\to S^1$, $S^n\to\R P^n$), no nonempty saturated open set has $q$ injective.
  - What is actually used there is an **open** quotient map restricted to an open, non-saturated set on which it is injective, which is then an embedding by Prop 3.69(a).
  - The citations "Lee Thm 3.79, Problem 3-16" are not backed by the sheet.

## Problem 4: Saturation cannot be dropped. Verdict: agree

- Correct. (a) justifies surjectivity of $\omega|_U$ and (b) justifies saturation for the restricted map.
- **"What counts as complete", minor overstatement.** "Stating '$\omega|_{[0,1)}$ is a continuous bijection that is not a homeomorphism' is the same fact in different words. It is acceptable only if you also say why a bijective quotient map would be a homeomorphism." The answer must also *prove* the "not a homeomorphism" part, for example because $S^1$ is compact and $[0,1)$ is not, or because $\omega(W)$ is not open. As written, citing Prop 3.62(b) alone is presented as enough.
- Citation "Lee Problem 3-11": cannot be verified from the sheet (unsure).

## Problem 5: Right inverses. Verdict: agree

- Correct. The rigour note about the "continuous injection $S^1\to I$" shortcut is accurate.
- Remark "Sections exist locally for covering maps, which is how Lee Chapter 8 lifts paths" is not backed by the sheet. It is plausible, but unsure.

## Problem 6: Closed map lemma; $I/(0\sim1)\cong S^1$. Verdict: agree

- Correct. The rigour note about "same identifications" being an iff is correct. "What counts" correctly says that Hausdorffness is used only at the last step of (a).
- Facts used that the P6 Before block does not provide: Cor 3.10 (it is in P3; restricting $F$ to $A$), surjectivity of $\omega$, and "subspaces of metric spaces are Hausdorff". All are standard, so this is fine.
- **Unsupported claims about the book.** "This replaces the $\varepsilon$-argument of Lee Ex 3.66 with a one-liner", and "which was the hard part in Example 3.66". The sheet nowhere says how Lee proves Example 3.66.

## Problem 7: $\R/(x\sim x+n)\cong S^1$. Verdict: agree

- Correct. The rigour note's "general principle" (if a restriction $q|_S$ is a quotient map onto all of $Y$, then $q$ is a quotient map) is true, and its proof is indeed (b).
- The solution cites Thm 3.27 in (a). That result is first stated in **Problem 8's** Before block, which is a forward reference. It is standard, so this is cosmetic.
- **Unsupported citations.** "Lee's notation in Example 3.92" and "Lee Problem 3-18 warns against confusing it with the collapse $\R/\Z$".

## Problem 8: $\Bb^n/S^{n-1}\cong S^n$. Verdict: agree

- Formula verified: $|q(x)|^2 = 1$. The preimage $x=z/\sqrt{2(1-w)}$ satisfies $|x|^2=(1+w)/2$, $2\sqrt{1-|x|^2}=\sqrt{2(1-w)}$ and $q(x)=(z,w)$, including $w=-1$.
- The fiber analysis via (b) and (c) is complete, and surjectivity onto $N$ correctly uses $n\ge1$.
- Remark citation "Lee Ex 5.8(e)" is unverified.

## Problem 9: $CS^n\cong\Bb^{n+1}$. Verdict: agree

- Correct, including the cone point in surjectivity and both directions in (c).
- Remark "$\Bb^{n+1}/S^n\cong CS^n/S^n\cong S^{n+1}$" is correct.

## Problem 10: $SS^n\cong S^{n+1}$. Verdict: agree

- Formula verified: $|G|=1$, $G(\cdot,0)=S$, $G(\cdot,1)=N$. The inverse $t=\arccos(-w)/\pi$, $x=z/\sqrt{1-w^2}$ works, using $\sin\ge0$ on $[0,\pi]$.
- **Small rigour gap (MATH, minor).** (c) starts "let $(z,w)\in S^{n+1}$, $|w|<1$" but never says why $S^{n+1}\sm\{N,S\}$ is exactly $\{|w|<1\}$ (because $w=\pm1$ forces $z=0$). Without that sentence, surjectivity onto $S^{n+1}\sm\{N,S\}$ is not fully shown. "What counts as complete" demands exactly this surjectivity.
- Thm 3.27 is cited but is not in P10's Before block (it is in P8's). Cosmetic.
- Rigour note: "giving $S^{n+1}$ with $N\sim S$, which is not $S^{n+1}$" is true but unproved. That is acceptable for a note.

## Problem 11: Wedge of Hausdorff spaces is Hausdorff. Verdict: agree

- Correct. The saturation of every set whose image is claimed open is checked, and the enlargement of $V$ in (c) is right.
- **Small rigour gap (MATH, minor).** (a) says only "A union of fibers either contains the fiber $P$ or is disjoint from it, which gives the description". That is one direction. The converse is missing: a set with $U\cap P=\emptyset$, or with $P\subseteq U$, is a union of fibers ($P$ together with singletons). It is one line.
- Remark "Collapsing a closed subset of a Hausdorff space can destroy Hausdorffness (Lee Problem 3-17)": the mathematics is true, but the citation is unverified.

## Problem 12: $S^1\vee S^1\cong E$. Verdict: agree

- Formulas verified: the inverse of $f_+$ is $p\mapsto1+ip$, with $|1+ip|=|p-i|$. The inverse of $f_-$ is $p\mapsto1-ip$. $C_+\cap C_-=\{0\}$, via $|p-i|^2-|p+i|^2=-4\,\mathrm{Im}\,p$.
- The fiber description is complete in both directions.
- The Before block lists Prop 3.62(a), which is never used. Harmless.
- "Figure eight (Lee Example 3.54): circles centred at $\pm i$": I cannot check whether Lee's centres are $\pm i$ (unsure; mathematically irrelevant).

## Problem 13: $\R$ with $\Z$ collapsed is a wedge of circles. Verdict: agree

- Correct. The local-finiteness argument and the counting are right ($n\in(y-2,y+1)$ gives at most 3 integers). The fibers of both composites are right, including the double-counted integers.
- **Rigour / notation (COSMETIC).** The text reads "$C_n=C\cap I_n$ is closed in $I_n$ ..., hence compact\why{Prop 4.36(a)}, hence closed in $\R$\why{Prop 4.36(b)}". This conflates $C_n\subseteq D$ with $p(C_n)\subseteq\R$. Prop 4.36(a) is not reachable from P13's Before block, which points to Problem 6 only for Lemma 4.50 and Thm 3.75. Simpler and fully provided: $C_n$ is closed in $I_n$, and $I_n$ is closed in $\R$, so $p(C_n)$ is closed in $\R$.
- The letter $E$ is reused for the endpoint set. It already denotes the figure eight in P12. Cosmetic.
- **Citation inconsistency.** P13's Before block, Use and solution cite "Prop 3.67" for "continuous surjective open or closed map => quotient map". P6 cites the same fact as "Prop 3.69(b)".
- Rigour note "This is precisely the argument of Lee Prop 5.4, condition (W)": the analogy is defensible, since $p$ closed means $\R$ has the coherent topology for $\{I_n\}$, but the citation is unverified. The remark "Lee 3-18(b) ... not first countable" is mathematically true but not backed by the sheet.

## Problem 14: Collapsing the base of a one-cell attachment gives $S^n$. Verdict: agree

- Correct. (a) correctly shows that collapsing a closed set gives a closed quotient map with no compactness needed. (b) uses Thm 4.57 with the right hypotheses ($Z$ compact Hausdorff). (d)'s fiber description is complete, and it correctly applies Lemma 4.50 only after $Z/A$ is known to be Hausdorff. Thm 4.57 as stated in the sheet (three equivalent conditions for compact Hausdorff $X$) is mathematically true.
- **Label mismatch (COSMETIC).** "\why{Thm 4.57, (b)$\Rightarrow$(a)}": the sheet states Thm 4.57 as an unlabelled chain of iffs, so "(b)$\Rightarrow$(a)" is meaningless to the reader. It is also confusable with the problem's own parts (a) and (b). Write "$q$ closed $\Rightarrow$ $Y$ Hausdorff".
- **Facts not in P14's Before block.** Ex 4.29 (cited in Use and solution, provided only in P12) and Heine-Borel for $\Bb^n$.
- **"What counts" overstated.** "(d) the complete fiber description, which uses all three parts of Prop 3.77". The solution's (d) uses 3.77(b) and (c). Part (a) is used in (c).
- **Unsupported citation.** "Thm 5.20 proves it for spaces built by attaching cells". The claim that Lee builds Hausdorffness into the definition of a cell complex is, I believe, correct, but it is still not backed by the sheet.
- "Hatcher p. 10" for $X^n/X^{n-1}$: I initially suspected p. 8. I now think the remark sits in Hatcher's wedge-sum paragraph, which is on p. 10, so this is probably fine (unsure).

---

## Cross-cutting checks requested

- **Wrong directions of implications:** none found.
- **Missing surjectivity/injectivity checks:** none in the core proofs. The near-miss is P10(c), where the set $\{|w|<1\}$ is not identified with $S^{n+1}\sm\{N,S\}$.
- **Wrong fiber descriptions:** none (P8, P9, P10, P11, P12, P13 and P14 all re-derived).
- **Closed map lemma hypotheses:**
  - Compactness of the domain is checked every time: P6, P8 (Heine-Borel), P9 and P10 (Prop 4.36(d)), P12 (Ex 4.29), P13 (per $I_n$), P14 ($\Bb^n$).
  - Hausdorffness of the target is checked every time, including the non-trivial case P14(d), where it comes from (b) and (c).
  - It is never applied to a non-compact domain: P7 and P13 correctly avoid it.
- **"Saturated" claims:** all justified (P2, P3(d), P4(b) for the restricted map, P11(b) and (c) by the explicit criterion).

## Book citations not backed by the sheet (all in Remarks or rigour notes)

P3: Lee Thm 3.79, Problem 3-16. P5: Lee Ch. 8. P6: the "$\varepsilon$-argument" of Lee Ex 3.66. P7: Lee Ex 3.92, "Lee Problem 3-18 warns". P8: Lee Ex 5.8(e). P11: Lee Problem 3-17. P13: Lee Prop 5.4 / (W), Lee 3-18(b). P14: Lee Thm 5.20. Also the numbering clash Prop 3.67 vs Prop 3.69(b). None of these affects the mathematics, but each is a claim about the book that the sheet does not support.

---

## ACTION ITEMS (ranked, most important first)

1. **[MATH] P3 Remark (solutions.tex l.67).** Replace "(d) is how charts are produced on quotient manifolds (Lee Thm 3.79, Problem 3-16): restrict $q$ to a saturated open set on which it is injective and apply (b)." It is misleading, because for covering-type quotients no nonempty saturated open set has $q$ injective. Suggested text: "For quotient manifolds such as orbit spaces, one instead uses that $q$ is an *open* map: restricted to an open (not saturated) set on which it is injective, it is an embedding (Prop 3.69(a))." Alternatively, delete the remark.
2. **[MATH] P1(d) statement (problems.tex l.31).** Change to: "Show that if $U$ is saturated, then so is $X\sm U$, and that if moreover $q$ is surjective then $q(X\sm U)=Y\sm q(U)$." The current wording is false without saturation, and the solution's rigour note says so.
3. **[MATH] P10(c) solution (solutions.tex l.181).** Before "Surjective:", insert: "Since $|z|^2+w^2=1$, $w=\pm1$ iff $z=0$, so $S^{n+1}\sm\{N,S\}=\{(z,w)\in S^{n+1}:|w|<1\}$."
4. **[MATH] P11(a) solution (l.194).** Add the converse: "Conversely, if $U\cap P=\emptyset$ then $U=\bigcup_{x\in U}\{x\}$; if $P\subseteq U$ then $U=P\cup\bigcup_{x\in U\sm P}\{x\}$; both are unions of fibers."
5. **[COSMETIC, check against Lee] Prop 3.67 vs 3.69(b).** P2 Remark (l.47), P13 Before, Use and solution (l.228) cite "Prop 3.67". P6 cites "Prop 3.69(b)" for the same fact. Verify in Lee and use one number throughout.
6. **[COSMETIC] P13(a) solution (l.228).** Replace "hence compact\why{Prop 4.36(a)}, hence closed in $\R$\why{Prop 4.36(b)}" with "and since $I_n$ is closed in $\R$, $p(C_n)$ is closed in $\R$". This separates $C_n\subseteq D$ from $p(C_n)\subseteq\R$ and avoids a fact not in P13's Before block. Also rename the endpoint set $E$, for example to $\partial D$, to avoid the clash with the figure eight $E$ of P12.
7. **[COSMETIC] P14(b) solution (l.247).** Replace "\why{Thm 4.57, (b)$\Rightarrow$(a)}" with "\why{Thm 4.57: $q$ closed $\Rightarrow$ $Z/A$ Hausdorff}".
8. **[COSMETIC] Before-block completeness.** Add Ex 4.29 and Heine-Borel to P14's Before block. Add Thm 3.27 to P7's and P10's Before blocks (P7 currently relies on a result first stated in P8). Optionally add Prop 4.36(a) to P13's, or apply item 6.
9. **[COSMETIC] P3 statement (problems.tex l.88-91).** Remove the duplicated "(a) ", "(b) ", "(c) ", "(d) " at the start of each \item, and make (c) read "Prove Prop 3.62(c) by taking complements."
10. **[COSMETIC] Unbacked book claims in remarks.** Verify or delete: P3 (Lee Thm 3.79, Problem 3-16); P5 (Lee Ch. 8 lifting); P6 ("the $\varepsilon$-argument of Lee Ex 3.66", "the hard part in Example 3.66"); P7 (Lee Ex 3.92; "Lee Problem 3-18 warns"); P8 (Lee Ex 5.8(e)); P11 (Lee Problem 3-17); P13 (Lee Prop 5.4 condition (W); Lee 3-18(b)); P14 (Lee Thm 5.20). Where unchecked, soften to "cf." or drop the number.
11. **[COSMETIC] P2 Remark (l.47).** Replace "are immediate corollaries" with "follow from it (the closed map lemma also needs the compactness facts of Problem 6(a))".
12. **[COSMETIC] P14 "What counts" (l.255).** Replace "which uses all three parts of Prop 3.77" with "which uses Prop 3.77(b), (c) (and (a) in part (c))".
13. **[COSMETIC] P4 "What counts" (l.81).** Add that the continuous-bijection route must also *prove* that $\omega|_{[0,1)}$ is not a homeomorphism (for example, $S^1$ compact, $[0,1)$ not).

---

# Report B (Problems 15-29)

# Verification report B: Problems 15-29

Verifier B. Phase 1 (own solutions, written before opening any solution file): /home/claude/verify/verify-own-solutions-B.md.
Compared against /home/claude/verify/sol/sC.tex and sE.tex. The Part C/D/E text in solutions.tex is identical to these apart from page breaks (checked with diff).
As instructed, citations are flagged only where they contradict the sheet itself.

**Overall:** I found no mathematical error in any formula, lift, fiber check or endpoint identity in Problems 15-29. All the computations I redid independently agree with the solutions: the radial retraction (P26), the well-definedness and endpoints in P24, P25, P28 and P29, and the inverse G in P21. The disagreements are about a wrong claim in a "What counts as complete" block, gaps in statements that the solutions also skip, and wording.

Disagreements: **3**
1. P25: the "What counts as complete" claim about "strong", and the matching P22 rigour note.
2. P15(e): the closedness of {y0}, and the Use-line remark.
3. P20(c): 0-cells are not covered.

Unsure: one item, the P16 Remark citation, which contradicts the P19 Remark.

---

## Problem 15. Verdict: agree on (a)-(d); disagree on a gap in (e)

- (a)-(d) match my solutions. The rigour note in (c) is accurate: closedness of A is used exactly there.
- **Statement issue / gap in (e).** The sheet's adjunction space (Problem 14, Lee) needs A closed. In (e) A = {y0}, but neither the statement nor the solution says that {y0} must be closed in Y. The solution's own rigour note in (c) insists on this hypothesis ("in Lee's conventions every Hatcher attachment must be checked for this hypothesis"), so leaving it out of (e) is inconsistent. The partition argument in (e) is fine. Only the existence of X ∪_f Y as a Lee adjunction space needs the hypothesis.
- **Use line is wrong** (problems.tex, P15 use): "(e): (a); singletons are closed only matters for (c) of Prop 3.77, not here." Prop 3.77(c) is the disjoint-union statement, which is purely set-theoretic (part (d) of this problem). Closedness of A matters for Prop 3.77(a),(b), that is part (c) of this problem, and for the definition itself.
- Missing from Before: none that matter. Continuity of ι_X is Prop 3.42(b), which is in Problem 11 and standard.

## Problem 16. Verdict: agree

- Solution correct. (c) cites Ex 4.29 for compactness but does not mention Heine-Borel for Bb^2. Thm 3.27 is used implicitly in (a). Neither is in P16's Before. Cosmetic.
- **Citation internally inconsistent.** The Remark says: "In CW language: $S^2$ is $\Bb^2$ (a $0$-cell, a $1$-cell and a $2$-cell, say) with one more $2$-cell attached by the identity of $S^1$. This is the $n=2$ case of Lee Ex 5.8(d)". But the Problem 19 Remark describes Lee Ex 5.8(d) as "$S^n$ with two cells in each dimension". A structure with one 0-cell, one 1-cell and two 2-cells is not "two cells in each dimension". One of the two remarks is wrong. The fix: either say "compare" instead of "is the n=2 case", or give Bb^2 two 0-cells and two 1-cells.

## Problem 17. Verdict: agree

- (a)-(d) match mine. The rigour note and "What counts as complete" are accurate.

## Problem 18. Verdict: agree

- Correct. The rigour note's "the R^2-topology on X is strictly coarser than the coherent one" is right.
- Harmless remark: for n = 1 the point (1,1) of S is itself the 0-cell (1,1/1). The solution's case "S ∩ {point} is empty or a point" covers it.

## Problem 19. Verdict: agree

- Correct.
- Missing from Before: the solution's (d) uses Thm 3.41 and Ex 4.29, and the Use line cites Ex 4.29, but neither is in P19's Before block. Both are in Problem 12. Cosmetic.

## Problem 20. Verdict: disagree on (c) (a gap shared by statement and solution)

- **Gap.** The definition given (Problem 18 Before) gives characteristic maps only to cells of dimension n ≥ 1. The statement reads "Let $e\neq e_0$ be another cell, with characteristic map $\Phi_e\colon D_e\to X$", and the solution begins "\textbf{(c)} $\bar e=\Phi_e(D_e)$ and $\Phi_e(\Int D_e)=e$". Neither handles the case where e is a 0-cell. The fix is one line: if dim e = 0, then ē = e, because points are closed in the Hausdorff space X, so e_0 ∩ ē = e_0 ∩ e = ∅. Alternatively, adopt the convention that a 0-cell's characteristic map is the inclusion of a point, with ∂D = ∅.
- Implicitly n ≥ 1 for e_0, since a characteristic map is assumed. Minor.
- Everything else, including (b) and (d) and the rigour note, is correct.

## Problem 21. Verdict: agree

- (a)-(e) match mine: well-definedness of ι and G, bijectivity of Φ on B^n, G∘Φ = Id. The sign computation sgn(λ)λ/|λ| = 1 checks.
- Facts outside Before: Prop 2.19 in (d), used for sgn being continuous on the two open halves, is not in any Before block. It is standard, or the gluing lemma for open covers does the same job. Thm 3.27 is cited in Use (b) but absent from P21's Before.
- "Lemma 4.50(c)" (in Use and in the solution's (a)) uses a sub-labelling the sheet never states. Problem 6 Before/statement lists the conclusions without letters (a)-(d). Cosmetic.
- "What counts as complete": "Lee's hint skips this, and so do most answers": "so do most answers" is an unsupported generalisation. Cosmetic.

## Problem 22. Verdict: agree on the maths; disagree with one sentence in the rigour note

- (a)-(d) correct. The vocabulary in (c) is right.
- The rigour note ends: "(Problem 25 produces exactly such a non-strong one)". This is overstated. Problem 25 produces a Lee deformation retraction *whose homotopy is not rel X̃*. It does not show that X̃ fails to be a strong deformation retract, and in fact X̃ is one (Hatcher Cor 0.21, cited in P25's own Remark). See P25.

## Problem 23. Verdict: agree

- Correct. The solution says "by symmetry" (Lee Prop 7.1), which is not in P23's Before block. Standard.

## Problem 24. Verdict: agree

- Fact D, (b), (c), (d) and (e) all check, including the fiber at s = 0, [x,0] = [f(x)] = [y]. The joint-continuity point (Lemma 4.72 for q × Id_I) is handled correctly.
- Statement vs solution mismatch in vocabulary: the statement's (e) says "Show $H_1$ is a strong deformation retraction of $Z_f$ onto $\tilde Y$". The solution correctly concludes "So $R$ is a strong deformation retraction" (Lee: the *retraction* is the SDR, and H_1 is the homotopy). The statement is the one to fix. Cosmetic, but the sheet makes a point of this vocabulary.
- Thm 3.27 is used in (c) (Use line and solution) but is not in P24's Before. Cosmetic.

## Problem 25. Verdict: agree on (a)-(e) maths; disagree with the "What counts as complete" claim

- All endpoint identities check: H_2(·,0) = R, H_2(·,1) = B, H_3(·,0) = B, H_3(·,1) = C, and C[x,1] = [x,1]. The direction of the chain Id → R → B → C is consistent. The fiber checks at (x,0) ~ f(x) are correct for both H_2 and H_3.
- **Error (wrong rigour claim).** Quoted: "The conclusion is a \emph{deformation} retraction in Lee's sense only. Calling it strong would be an error: the concatenated homotopy moves points of $\tilde X$ during $H_2,H_3$."
  - (i) H_1 already moves points of X̃: H_1([x,1],t) = [x,1−t]. "during H_2, H_3" leaves out the first stage, where the motion starts.
  - (ii) The claim "X̃ is a strong deformation retract of Z_f" is **true** (Hatcher Cor 0.21, which the Remark directly below cites: "Hatcher Cor 0.21 gets the strong version"). What would be an error is calling *this homotopy* rel X̃, or saying the argument proves strongness. As written, the sentence tells the reader that a true statement is wrong, and it contradicts the Remark that follows.
  - Suggested replacement: "This argument proves only Lee's (non-strong) sense: the concatenated homotopy is not rel $\tilde X$ (already $H_1$ moves $[x,1]$ to $[x,1-t]$). That $\tilde X$ is in fact a strong deformation retract needs more (Hatcher Cor 0.21; see the Remark)."
- Facts outside Before: Prop 3.31(b) in (a), for x ↦ (x,1) being a homeomorphism onto X × {1}, is not in any Before block. Cor 3.10(b) in (e) is not in P25's Before. Both standard. Cosmetic.

## Problem 26. Verdict: agree

- I redid everything:
  - P_1 and P_2 are closed and cover.
  - No division by zero: 2 − t ≥ 1, and |x| ≥ 1/2 on P_2.
  - The formulas agree on the overlap: both give (x/|x|, 0) when |x| = (2−t)/2.
  - Landing in T: |2x/(2−t)| ≤ 1 on P_1, and 0 ≤ 2 − (2−t)/|x| ≤ t on P_2.
  - r|_T = Id on both parts of T, consistent at the corner where |x| = 1 and t = 0.
  - The straight-line homotopy works because Bb^n × I is convex.
  - The ray from (0,2) through (x,t), namely (λx, 2 + λ(t − 2)), gives exactly the two formulas, at λ = 2/(2−t) and λ = 1/|x|.
- Vocabulary: the statement's (e) says "Show $r_s=(1-s)\Id+s\,r$ is a strong deformation retraction", which is Hatcher-style (the family r_s). The solution concludes correctly with "So $T$ is a strong deformation retract". Cosmetic.

## Problem 27. Verdict: agree

- Correct. Both pieces are closed, the overlap is A × {0}, and Prop 3.31(e) is used for the topology on A × I.

## Problem 28. Verdict: agree

- Correct. The fibers of q × Id_I are A × {t} and points. The descent is right, Lemma 4.72 is used for joint continuity, and both homotopies are checked on points q(x) using surjectivity of q. The rigour note on joint continuity is accurate.

## Problem 29. Verdict: agree

- All four well-definedness checks are correct:
  - H, because R_s fixes S^{n-1} × I.
  - j, because Q(b,0) = Q(f(b)).
  - κ_0, because of the overlap identity p(b) = p(f(b)).
  - k, because R fixes S^{n-1} × I.
- In (e), k∘j = Id and j∘k = H(·,1), split by where R(b,t) lands. In (f), τ∘R_s∘τ fixes S^{n-1} × I, and Q(b,1) = Q(g(b)).
- Missing from Before: Thm 3.41, used in (b) and (d) (solution and Use line), is not in P29's Before block (it is in Problem 12). Cosmetic.
- Vocabulary: the Before block says "$R_s$ ($s\in I$) the strong deformation retraction of $\Bb^n\times I$ onto $T$", and the solution's (f) says "$\tau\circ R_s\circ\tau$ is a strong deformation retraction". Both give the homotopy family the Lee term. Cosmetic.
- The Remark's "rel X" claim checks: H(Q(x),s) = Q(x), and k∘j = Id exactly.

---

## Things I looked for and did not find

- Missed equivalence classes: none. Every descent checks both the singleton classes and the classes {y} ∪ f^{-1}(y) × {0} (or {x} ∪ F^{-1}(x)).
- Wrong direction of homotopies: none. H_1: Id → R, H_2: R → B, H_3: B → C, F: Id → F(·,1), F̄: Id → q∘g, H: Id → j∘k.
- Joint-continuity gaps: none. Every homotopy on a quotient (P24, P25, P28, P29) goes through Lemma 4.72.
- Gluing-lemma misuse: none. Closed pieces are always finite covers (P26, P27, P29(c)), and Fact D uses an open cover.
- Lee vs Hatcher deformation-retraction conflation: only the P25 sentence above (a wrong claim) and the wording items in P24(e), P26(e) and P29 (cosmetic).

---

## ACTION ITEMS (ranked)

1. **[MATH]** sE.tex, P25 "What counts as complete": replace "The conclusion is a \emph{deformation} retraction in Lee's sense only. Calling it strong would be an error: the concatenated homotopy moves points of $\tilde X$ during $H_2,H_3$." with: "This argument proves only Lee's (non-strong) sense: the concatenated homotopy is not rel $\tilde X$ (already $H_1$ moves $[x,1]$ to $[x,1-t]$). That $\tilde X$ is in fact a strong deformation retract needs more; see the Remark (Hatcher Cor 0.21)."
2. **[MATH]** sE.tex, P22 rigour note: replace "(Problem 25 produces exactly such a non-strong one)" with "(Problem 25 produces a deformation retraction by a homotopy that does not fix $\tilde X$)".
3. **[MATH]** problems.tex, P20 statement (c): change it to "Let $e\neq e_0$ be another cell. If $\dim e=0$, show $\bar e=e$. If $\dim e\ge1$, with characteristic map $\Phi_e\colon D_e\to X$, show $\bar e\sm e\subseteq\Phi_e(\partial D_e)$. In both cases deduce $e_0\cap\bar e=\emptyset$." In sC.tex, P20(c), add at the start: "If $e$ is a $0$-cell, $\bar e=e$ (points are closed in the Hausdorff space $X$), so $e_0\cap\bar e=e_0\cap e=\emptyset$. Otherwise:".
4. **[MATH]** problems.tex, P15 statement (e): add the hypothesis "with $\{y_0\}$ closed in $Y$ (e.g.\ $Y$ Hausdorff), so that $X\cup_fY$ is defined". In sC.tex, P15(e), add one sentence: "($A=\{y_0\}$ must be closed for $X\cup_fY$ to be defined in Lee's sense; the partition comparison itself does not use it.)"
5. **[MATH]** problems.tex, P15 use: replace "(e): (a); singletons are closed only matters for (c) of Prop 3.77, not here." with "(e): (a). Closedness of $\{y_0\}$ is needed only for $X\cup_fY$ to be defined (and for Prop 3.77(a),(b)); the comparison of partitions does not use it."
6. **[COSMETIC]** problems.tex, P24 statement (e): replace "Show $H_1$ is a strong deformation retraction of $Z_f$ onto $\tilde Y$, with retraction ..." with "Show $R[x,s]=[x,0]$, $R[y]=[y]$ is a strong deformation retraction of $Z_f$ onto $\tilde Y$, via the homotopy $H_1$ ($\Id\simeq\iota\circ R$ rel $\tilde Y$)."
7. **[COSMETIC]** problems.tex, P26 statement (e): replace "Show $r_s=(1-s)\Id+s\,r$ is a strong deformation retraction of $\Bb^n\times I$ onto $T$." with "Show that $(z,s)\mapsto r_s(z)=(1-s)z+s\,r(z)$ is a homotopy $\Id\simeq\iota\circ r$ rel $T$, so $r$ is a strong deformation retraction onto $T$." Make the same change in P29 Before ("$R_s$ ... the homotopy from Problem 26 showing $R=R_1$ is a strong deformation retraction"), and in sE.tex P29(f) ("$\tau\circ R_s\circ\tau$ is a homotopy rel $S^{n-1}\times I$ from $\Id$ to a retraction onto $\tau(T)$").
8. **[COSMETIC]** sC.tex, P16 Remark: "This is the $n=2$ case of Lee Ex 5.8(d)" contradicts the P19 Remark ("Lee Ex 5.8(d) ($S^n$ with two cells in each dimension)"). Change to "Compare Lee Ex 5.8(d)", or describe Bb^2 with two 0-cells and two 1-cells so that it really is the n = 2 case.
9. **[COSMETIC]** Before blocks: add the missing citations:
   - P16: Thm 3.27, Heine-Borel.
   - P19: Thm 3.41, Ex 4.29.
   - P21: Thm 3.27.
   - P23: Prop 7.1 (symmetry).
   - P24: Thm 3.27.
   - P25: Cor 3.10, and the slice homeomorphism x ↦ (x,1) (cited as "Prop 3.31(b)" in the solution).
   - P29: Thm 3.41.
   - P21(d)'s "Prop 2.19": either add it to the Before block or replace it with "gluing lemma, open cover".
10. **[COSMETIC]** P21: "Lemma 4.50(c)" (Use line and solution (a)) and "Lemma 4.50(b)" (P20 solution (a)) refer to a part labelling that the sheet never states. Either label the conclusions (a)-(d) in Problem 6's statement, or write "Lemma 4.50 (injective case)".
11. **[COSMETIC]** sC.tex, P21 "What counts as complete": drop "and so do most answers".
