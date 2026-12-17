# Verification report — Unit 04 exercise sheet and solutions

Inputs: `input/problems.tex` (statements, BYS = Before-you-start blocks, Use, Hints), `after/solutions.tex`, Aluffi extracts `III.txt`, `IV6.txt`, `VI1-2.txt`, `VI4-5.txt`, `IX2-4.txt`. My own solutions (written before reading the solutions) are in `verify-own-solutions.md`.

Verdict key: **agree** = the solution is correct and complete at the level the sheet asks for (minor remarks may still be listed); **disagree** = it contains a mathematical error or a real gap; **unsure** = cannot be decided from the material available.

**Totals: 3 disagree (P14, P24, P29), 26 agree (several with minor issues), 0 unsure.**

---

## Part A

### P1 — agree
- Solution (c) proves r·0=0 itself; the **statement/BYS** does not list this fact, and Problem 1(a) proves 0_R·m=0, which is a different fact. Adding r·0_M=0_M (one line: r0=r(0+0)) to the BYS "Results" would close the gap.
- (b) uses "(−1)r=−r in R" (a ring fact that is not listed). The alternative (−r)m+rm=(−r+r)m=0m=0 needs nothing extra.
- Rigour note: correct.

### P2 — agree
- (a) cites "(b) of Problem 1" for r(m−m′)=rm−rm′; the BYS points only to Problem 1's *definitions*, not to 1(b). Minor.
- Rigour note for (a): the counterexample R=Z[x], M=R, N=Z·1 is correct (1+N=0+N, but x+N≠N).

### P3 — agree
- Statement Hint (a) and Solution (a) both say "Let y₁,y₂∈N". In Problem 3 the codomain is **M′**, so N is a stray symbol (copied from Problem 2's notation). Fix in both places.
- (c) cites Problem 1(e), which is not in P3's BYS. Minor.

### P4 — agree
- (e): the direct well-definedness check of the inverse is correct.
- Remark is inaccurate: "Lemma IV.6.1 … and Problem 8 are the case N∩P=0." With N∩P=0, Prop III.5.18 gives (N+P)/N≅P. It does **not** give N+P≅N⊕P, which is the content of Lemma IV.6.1 and Ex VI.5.1. Reword as "closely related: when N∩P=0 the sum is internal direct (Problem 8(a))".

### P5 — agree
- The Hint's "Careful" sentence for (d) is a slight red herring (the ⊇ direction never needs m∈P), but the solution's rigour note explains the point correctly.

### P6 — agree
- The Use line for (a) cites the subgroup criterion, but P6's BYS neither states it nor points to it. The solution also uses Problem 1(b), which is not pointed to. Minor.
- (e): 30·7=210=10·21, so the three homomorphisms 1̄↦0̄,7̄,14̄ are right.

### P7 — agree
- (d) cites Ex III.5.12, which is not in P7's BYS. Minor.
- (c) uses the "any finite S ⊇ support" convention, which handles additivity and R-linearity cleanly. Correct.
- Time: (c) with infinite A is borderline at about 5 minutes.

### P8 — agree
- Rigour note example p(x,y)=(0,x): ker p = im p = 0⊕R is correct (p is not idempotent, as intended).
- Remark (left inverse ψ ⇒ idempotent φψ, im φψ=im φ, ker φψ=ker ψ) is correct.

### P9 — agree
- Statement (e) uses "2Z^r" without defining it. The solution's rigour note supplies 2Z^r={2x}=(2Z)^{⊕r}. Put that definition into the statement (it is reused in P25(e)).
- (a): the subgroup criterion is used but not in P9's BYS. Minor.

## Part B/C

### P10 — agree
- (b) "φ(e_i)=1·f(i)=f(i)" silently uses 0_R·f(j)=0 for j≠i (Problem 1(a)), which is not cited. Minor.
- Remark "…and fails for R^A: e.g. Hom(R^{⊕A},R)≅R^A" does not illustrate a failure of the free property of R^A. Reword or drop.

### P11 — agree
- Rigour note: "each conclusion uses exactly two of them [spots]" is false for (b), which uses only the single spot M. Say "uses one or two named spots".

### P12 — agree
- (e) main route: "(f⁻¹,h⁻¹) gives an isomorphism L′⊕N′≅Z⊕Z/2Z [componentwise inverse]" uses "a direct sum of isomorphisms is an isomorphism", which is not in the BYS. A route with no extra fact: (0,h(1̄)) has order 2 in L′⊕N′, so g⁻¹(0,h(1̄)) would have order 2 in Z.
- The statement's (c) is not used by the main proof of (e). The solution's alternative uses (c) together with Prop III.7.5, but Prop III.7.5 is not in P12's BYS and is a forward reference to P13. Either add a sentence in the statement saying what (c) is for, or add Prop III.7.5 to the BYS.

### P13 — agree (solution correct; the statement lags behind it)
- **Statement goal "prove Prop. III.7.5" overclaims.** No lettered part asks for "split ⇒ right inverse". The solution adds it at the end of (e) (s:=g⁻¹i_{N′}h), and its "What counts as complete" demands "both directions of both bullets". Fix: add "(and conversely, a splitting gives s:=g⁻¹i_{N′}h)" to statement (e).
- **Statement (d)** does not ask for exactness of 0→M→N→coker φ→0 (φ injective because ψφ=id), which "split" presupposes. The solution (d) does check it. Add it to the statement.
- Statement (e): "surjective with a right inverse" is redundant, since φs=id already forces φ onto.
- Solution (b): "θ is … sum of the homomorphisms φ∘pr₁ and pr₂". pr₂ lands in ker ψ and must be composed with the inclusion ι: ker ψ→N (the phrase "i.e. φ⊕ι" right after shows this was meant). Fix the wording.
- The BYS lacks Prop III.6.1, which is used for θ being a homomorphism. Minor.
- π_{L′} is used but only π_{N′} is defined in Problem 12. Minor.

### P14 — **disagree** (gap in (e); weaker gap in (d))
- **(e)**: "If Z/2Z were free on A, then … j(a₀) would be a nonzero element with 2j(a₀)=0. But in Z^{⊕A} a nonzero family … no element of finite order >1. Contradiction." The argument never connects the hypothetical free module Z/2Z with Z^{⊕A}. That needs "two free modules on A are isomorphic" (uniqueness of universal objects, Aluffi Prop I.5.4), which is **not** in the BYS: the BYS only says Z^{⊕A} *is* free on A. The Use line has the same gap. A fix using only the BYS: pick a₀∈A, let f:A→Z with f(a₀)=1 and f=0 elsewhere. The universal property gives a homomorphism Z/2Z→Z sending j(a₀)↦1≠0, which contradicts Problem 12(c). This route is also "consistent with Problem 12" in a literal sense.
- **(d)**: "The given sequence is this one up to the isomorphism M′≅ker φ … so it splits." The transfer of a splitting along an isomorphism of sequences is asserted, not shown. One line fixes it: with g(m)=(m−sφ(m),φ(m)), f = the corestriction M′→ker φ, and h=id, both squares commute. The cited Prop III.7.5 is literally about 0→ker φ→M→N→0, so the statement should mention the identification.
- (b): "the free module on ∅ is 0" is asserted. One line: id_F and 0 agree on j(∅) vacuously, so they are equal by uniqueness.

### P15 — agree
- (f) cites Prop III.7.5 for "split ⇒ α has a left inverse", but that proposition is about 0→M→N→coker α→0, not 0→M→N→P→0. The BYS paraphrase ("a split injection has a left inverse") is true, by the computation of 13(a) applied to any split SES, but it is not literally Prop III.7.5. Cite "the computation of Problem 13(a)" instead.
- (d) is proved by hand, which is fine. The rigour note's alternative via Thm III.5.14/Cor III.5.16 uses results not in P15's BYS (harmless, since it is labelled "equivalently").

## Part D

### P16 — agree
- All rigour notes are correct. The note for (e) ("Omitting this proves exactness of L₁→M₁→N₁, which was a hypothesis") is a good one.
- Remark on Remark III.7.11: consistent with Aluffi (the popular version drops α₁ injective and β₀ surjective but keeps α₀ injective). The wording "no 0's at the ends" is slightly vague; it should be "the outer 0's".

### P17 — agree
- (d) is checked: δ(1̄)=1+2Z≠0, so δ is an isomorphism, and the full snake sequence 0→0→0→Z/2→Z/2→(ᾱ₀=0)Z/2→(β̄₀ iso)Z/2→0 is exact.
- Rigour note ("e itself does depend on c") is correct: e′=e+λ(g).

### P18 — agree
- Statement Use (b) lists "α₀ injective", but the argument (and the solution) never uses it: μ(c−α₁g)=α₀e−α₀λg=0 directly. Remove it from the Use line.
- Use (d) lists "ker β₀=im α₀"; only the complex half β₀α₀=0 is used. Minor.

### P19 — agree
- (c),(d) cite Ex III.5.12, which is not in P19's BYS. Minor.
- The BYS's Prop III.6.2 drops the mono/epi clauses that Aluffi's statement has (checked: III.txt l.597–605). P20 then points to Problem 19 for the "full statement" of exactly those clauses. See P20.

### P20 — agree
- **Pointer issue:** P20's BYS states "Prop. III.6.2: mono ⇔ injective ⇔ kernel 0; epi ⇔ surjective (full statement: Problem 19)". Problem 19's version has no mono/epi clauses, so the pointer leads to a different (weaker) statement. Either give Problem 19 the full Aluffi statement, or drop "mono/epi" from P20.
- The remark citing Aluffi's footnote to Ex III.7.13 and Ex IX.2.3 is verified (III.txt l.2298; IX2-4.txt l.1025).

### P21 — agree
- The block decomposition in (e) is correct, and the map names are consistent with P20 (g:B→C, h:C→D).

## Part E

### P22 — agree
- (a) cites Prop III.6.1 and (c) cites Ex III.5.12; neither is in P22's BYS (Prop III.6.1 is reachable via the "Direct sum: Problem 7" pointer). Minor.
- The remark that Aluffi uses Lemma IV.6.1 for the conversion is verified (IV6.txt l.264).

### P23 — agree
- My own list of all 10 groups in both forms matches the solution's table row for row. (d): cyclic only Z₄₀₀; exponent | 20 for exactly three groups (Z₂₀², Z₂⊕Z₁₀⊕Z₂₀, Z₂²⊕Z₁₀²). Matches.
- (e) uses "id⊕(iso) is an iso", which is not in the BYS (the Use mentions only associativity). Add it to the BYS.
- **Time:** (b)+(c) together means 10 groups × 2 forms, which is likely over 5 minutes. Consider asking for the invariant-factor form of only 4–5 representative groups.
- Remark: Ex IV.6.6 (order 1024) is verified (IV6.txt l.536), and p(10)=42 is correct.

### P24 — **disagree** (computational error in the hint and the solution)
- **Solution (d):** "On (−3,−6)ᵀ: multiply row 1 by the unit −1, then R₂←R₂−2R₁: (3,0)ᵀ." Applied in this order: (−3,−6)→(3,−6)→(3,−6−2·3)=(3,−12). The result is **not** (3,0). **Hint (d)** has the same error ("Then R₁←−R₁, R₂←R₂−2R₁"). Aluffi's Example VI.4.14 (VI4-5.txt l.428–432) says "change the sign, and subtract twice the first row from the second", which works if the sign of the **whole column** is changed (C₁←−C₁ gives (3,6)). The sheet turned that into a row operation on R₁ only. Fix: any one of
  - R₂←R₂−2R₁ first [(−3,0)], then R₁←−R₁; or
  - R₁←−R₁, then R₂←**R₂+2R₁**; or
  - C₁←−C₁ (a column operation, allowed by (a)), then R₂←R₂−2R₁.
- Everything else is correct: Q, P and PAQ in (c) are verified; the conclusion G≅Z/3⊕Z also follows from the Smith form (gcd of entries 1, gcd of 2×2 minors {−3,−6,3} = 3).
- BYS: Ex VI.4.16 uses φ⊕ψ, but φ⊕ψ (the map on direct sums) is not defined in the BYS. Aluffi defines it in the exercise (VI4-5.txt l.609–613).
- The remark cites "Prop. VI.2.11", which I could not verify because VI1-2.txt ends before it.

### P25 — agree
- (d) uses Cor III.5.16, which is not in P25's BYS (only Thm III.5.14 is listed). Minor.
- Statement: (c),(d) are phrased for M **equal to** Z^r⊕T. Getting the goal ("Tor M and r depend only on M") for M≅Z^r⊕T requires combining (c) with the transport part of (d). The solution's remark does this implicitly. One sentence in the statement would help.
- "2Z^r": see P9.

## Part F

### P26 — agree (statement issue)
- **Statement/BYS issue (index shift):** the Results bullet places Example III.7.7 (chain complex 0→M₁→M₀→0) next to the §IX.3.3 form "0→M⁰→M¹→0: H⁰=ker, H¹=coker", and (a) asks to "translate it … via the dictionary". The dictionary M_i=M^{−i} produces degrees **−1, 0** (H^{−1}≅ker φ, H⁰≅coker φ), not 0, 1. The solution handles this correctly ("shifting degrees by one … gives the version of §IX.3.3"), but the statement should say so. Otherwise a reader following the dictionary finds a mismatch with the quoted result and may suspect an off-by-one error.
- (b): d^i for i<−1 is never specified (it is forced to be 0). Fine.
- Name clash: E^• here is 0→Z→(·2)Z→0, while in P28 E^• is 0→Z→(id)Z→0. Rename one of them (e.g. F^• in P28).
- Remark: "C^• is an injective resolution of Z/2Z over Z/4Z" is correct as Z/4Z-modules (Z/4Z is self-injective). "Truncating it (D^•) … is how resolutions produce nonzero Ext" is loose: Ext comes from applying Hom to the deleted resolution, not from a two-term truncation. Reword or drop.

### P27 — agree
- (d): additivity needs α+α′ to be a morphism of complexes, which is implicit in the BYS's "sums are degreewise". Fine.
- Lemma IX.3.4 matches Aluffi (IX2-4.txt l.1569: "additive covariant functor").

### P28 — agree
- (c),(d) are checked: h¹=id gives the identity in degrees 0 and 1. The direction 0∼id matches Def IX.4.9's "βα∼id_L" with βα=0. Correct.
- The remark's references (Remark IX.4.12, Example IX.4.6) are verified (IX2-4.txt l.3235, l.2844).

### P29 — **disagree** (sign/direction error in the statement; solution silently changes it)
- **Statement (a)** reads "α•∼β• ⇔ β•−α•∼0, with the same h." Under Def IX.4.8, "X∼0" means 0−X=dh′+h′d. So β−α∼0 holds with h′=**−h**, not "the same h". With the same h the correct statement is **"α∼β ⇔ 0∼β−α"**. The Use line ("β−α versus (β−α)−0") shows this was intended. Also, (a) comes before symmetry is proved in (b), so the discrepancy cannot be waved away by symmetry.
- **Solution (a)** proves "0∼β−α" ("the one for 0∼β−α is (β−α)−0=…"), which is a different statement from the one posed, and it does not flag the change.
- **Solution (d)** then writes "By (a), α₁−α₀∼0 and β₁−β₀∼0; by (c) both summands are ∼0 … By (a) again, β₀α₀∼β₁α₁". (a) as proved gives 0∼α₁−α₀, and (c) is stated for "a homotopy from 0 to α". The directions are mixed. The conclusion is right because ∼ is symmetric by (b), but the argument should either use 0∼(…) throughout or cite (b).
- Statement (c) uses "homotopy from 0 to α" while the quoted Ex IX.4.6(i) says "α∼0". These agree only after symmetry. Minor.
- (d) uses "a sum of null-homotopic maps is null-homotopic", which is not a listed result; the solution justifies it ("add the homotopies, as in (b)"). Fine.
- Statement goal "then the second half [of Ex IX.4.4]" covers only transitivity. Reflexivity and symmetry of homotopy equivalence appear only in the solution's parenthesis. Fine, but mention them in the statement.
- The remark's "§IX.5.2, homotopy category K(A)" is outside the extract and not verified.

---

## Aluffi numbering spot-checks (all against the txt extracts)

| # | Cited as | Where checked | Result |
|---|---|---|---|
| 1 | Def III.5.2 (left module, 4 axioms) | III.txt l.71–76 | match |
| 2 | Prop III.5.3 (abelian group = Z-module, uniquely) | l.106 | match |
| 3 | Ex III.5.3 (0·m=0, (−1)m=−m) | l.368 | match |
| 4 | Example III.5.6 (R module over itself), III.5.8 (submodules of R = left ideals) | l.146–152, l.220 | match |
| 5 | Example III.5.9 (ker, im submodules) | l.223 | match |
| 6 | Claim III.5.11; Thm III.5.14 | l.251, l.264 | match |
| 7 | Thm III.5.15; Cor III.5.16; Prop III.5.17 (third); Prop III.5.18 (second) | l.301–346 | match |
| 8 | Ex III.5.12 (bijective hom ⇒ iso); Ex III.5.14 (= prove Prop 5.18) | l.394, l.406 | match |
| 9 | Prop III.6.1; Prop III.6.2 | l.460, l.597 | match (but sheet's P19 version omits the mono/epi clauses) |
| 10 | Claim III.6.3; Ex III.6.1, 6.3, 6.7, 6.9, 6.17 | l.675, l.885–1030 | match (Ex 6.17 has no commutativity hypothesis; sheet adds it for the R-module version, fine) |
| 11 | Examples III.7.1, 7.2; Def III.7.3; Example III.7.4; Prop III.7.5 | l.1091–1374 | match |
| 12 | Def III.7.6; Example III.7.7; Lemma III.7.8; Cor III.7.12 | l.1419–1945 | match |
| 13 | Ex III.7.1, 7.2, 7.3, 7.6, 7.7(i–iv), 7.8, 7.10, 7.12, 7.13, 7.14 | l.1952–2228 | match |
| 14 | Lemma IV.6.1; Thm IV.6.6; §IV.6.2 conversion; Ex IV.6.4 (order 400) | IV6.txt l.57, 181, 209–272, 533 | match |
| 15 | Def VI.4.1; Ex VI.4.1; Def VI.4.7; Prop VI.4.13; Example VI.4.14; Ex VI.4.16 | VI4-5.txt l.20, 451, 140, 378, 404, 609 | match (Example 4.14 says "change the sign", see P24) |
| 16 | Ex VI.5.1; Thm VI.5.6; Ex VI.5.10 | l.1103, 890, 1169 | match |
| 17 | §IX.3.1 dictionary M_i=M^{−i}; §IX.3.3 "H⁰, H¹ simply stand for kernel, cokernel" | IX2-4.txt l.1229, 1718 | match |
| 18 | Lemma IX.3.4; Def IX.4.8 (β−α=dh+hd); Def IX.4.9; Prop IX.4.10; Cor IX.4.11 | l.1569, 3058, 3190, 3197, 3225 | match |
| 19 | Ex IX.4.4; Ex IX.4.6(i),(ii); Ex IX.2.3; Ex IX.2.4 | l.3309, 3315, 1025, 1028 | match |
| 20 | Aluffi footnote 37 to Ex III.7.13 (only one four-lemma needed) | III.txt l.2298 | match |

Not verifiable from the extracts: Ex II.4.9 (only indirectly confirmed by IV6.txt l.56), Prop VI.2.11, §IX.5.2, and all D&F references.

## Repeat-rule pointers ("full statement: Problem k")

I checked every pointer in BYS blocks 2–29. All of them lead to a problem that states the item in full, **except**:
- **P20 → P19 for Prop III.6.2**: P20 quotes "mono ⇔ injective ⇔ kernel 0; epi ⇔ surjective", but P19 states only "injective ⇔ ker 0; surjective ⇔ coker 0".
- **P15 → P13 for "Prop III.7.5, first part: a split injection α has a left inverse"**: P13 states Prop III.7.5 for the sequence 0→M→N→coker φ→0, which is a different formulation from the one quoted in P15 (and the one applied in P15(f)).
- P15 → "Problem 10(d): Hom_Z(Z,A)≅A": P10(d) is the R^{⊕n} version; this is the special case n=1, R=Z. Acceptable, but say "(n=1)".
- P5 → "Problem 1(d)" for "the image of a submodule": P1(d) states only im φ. P5 itself explains the restriction to φ|_P, so this is acceptable.

## Facts used but not provided (collected)
r·0=0 (P1(c)); (−1)r=−r in R (P1(b)); Problem 1(b) (P2(a), P6(a)); subgroup criterion (P6, P9); Ex III.5.12 (P7, P19, P22); Problem 1(a) (P10(b)); Prop III.6.1 (P13(b), P22(a)); direct sum of isomorphisms is an isomorphism (P12(e), P23(e)); uniqueness of free modules up to isomorphism (P14(e), as written); free module on ∅ is 0 (P14(b)); invariance of splitting under isomorphism of sequences (P14(d), P15(f)); φ⊕ψ definition (P24(d)); matrix of a composite is the product (P24(a)); Cor III.5.16 (P25(d)); sum of null-homotopic maps is null-homotopic (P29(d)).

---

## ACTION ITEMS (most severe first)

1. **P24, Hint (d) and Solution (d): wrong row operations.** "R₁←−R₁, then R₂←R₂−2R₁" turns (−3,−6)ᵀ into (3,−12)ᵀ, not (3,0)ᵀ. Replace both with "R₂←R₂−2R₁ (giving (−3,0)ᵀ), then R₁←−R₁", or keep the order and use R₂←R₂+2R₁.
2. **P29(a) statement: sign/direction error.** Replace "α•∼β• ⇔ β•−α•∼0, with the same h" with "α•∼β• ⇔ 0∼β•−α•, with the same h" (equivalently: β−α∼0 via −h). Then in Solution (d), change "α₁−α₀∼0 and β₁−β₀∼0 … both summands are ∼0" to "0∼α₁−α₀, 0∼β₁−β₀ … 0∼ both summands", so that it uses (a) and (c) exactly as stated. Optionally restate Ex IX.4.6(i) in the 0∼α form, or note that symmetry from (b) reconciles the two.
3. **P14(e), Solution (and Use line): missing step.** The argument goes from "Z/2Z free on A" to facts about Z^{⊕A} without the needed isomorphism (uniqueness of free modules), which is not provided. Replace it with: "choose a₀∈A and f:A→Z, f(a₀)=1, f=0 elsewhere; the induced homomorphism Z/2Z→Z sends j(a₀)↦1≠0, contradicting Problem 12(c)". Alternatively, add "a free module on A is isomorphic to Z^{⊕A} (uniqueness of universal objects)" to the BYS.
4. **P26(a) statement/BYS: index shift not stated.** Add: "The dictionary gives H^{−1}≅ker φ, H⁰≅coker φ for the complex in degrees −1, 0; shifting degrees by one gives the §IX.3.3 form in degrees 0, 1." The solution already does this; the statement should match.
5. **P13 statement out of sync with solution and goal.** (i) In (e), add "Conversely, if 0→ker φ→M→N→0 splits via f,g,h, show s:=g⁻¹i_{N′}h is a right inverse", otherwise the goal "prove Prop III.7.5" is not met by the lettered parts. (ii) In (d), add "check that the top row is exact (φ is injective since ψφ=id)". (iii) In Solution (b), change "pr₂" to "ι∘pr₂".
6. **P14(d) and P15(f): splitting transferred along an isomorphism without justification; Prop III.7.5 cited for a sequence it does not literally cover.** In P14(d), add the one-line check of the two squares with f=corestriction M′→ker φ, g(m)=(m−sφ(m),φ(m)), h=id. In P15(f), cite "the computation in Problem 13(a), valid for any split SES" instead of Prop III.7.5. Also fix the BYS pointer in P15 accordingly.
7. **P1(c) BYS:** add "r·0_M=0_M (from r0=r(0+0) and cancellation)" to Results. Solution (c) uses it, and (a) does not prove it.
8. **P20 BYS pointer:** "(full statement: Problem 19)" points to a version of Prop III.6.2 without the mono/epi clauses. Either put Aluffi's full statement (III.txt l.597–605) in P19's BYS, or remove "mono/epi" from P20.
9. **P3, Hint (a) and Solution (a):** "y₁,y₂∈N" should be "y₁,y₂∈M′".
10. **P4 Remark:** "Lemma IV.6.1 … and Problem 8 are the case N∩P=0" is inaccurate, because (N+P)/N≅P does not give N+P≅N⊕P. Reword as "related: for N∩P=0 the sum is an internal direct sum (Problem 8(a), Ex VI.5.1)".
11. **Missing BYS items (low severity, many problems):** add the subgroup criterion pointer to P6 and P9; Ex III.5.12 to P7, P19 and P22; Prop III.6.1 to P13 and P22; "id⊕iso is an iso" to P12 and P23; the definition of φ⊕ψ (from Aluffi Ex VI.4.16) to P24; Cor III.5.16 to P25; a Problem 1(a)/(b) pointer to P2, P6 and P10.
12. **P9(e)/P25(e):** define 2Z^r:={2x : x∈Z^r}=(2Z)^{⊕r} in the statement, not only in a solution rigour note.
13. **P18 Use (b):** delete "α₀ injective" (not used). In Use (d), "ker β₀=im α₀" can be reduced to "β₀α₀=0".
14. **P12:** say what (c) is for. Either add Prop III.7.5 to the BYS so that (c) gives a second proof of (e), or drop (c). In Solution (e), prefer the order-2-element argument via (0,h(1̄)), which needs no "direct sum of isomorphisms" fact.
15. **P11 rigour note:** "each conclusion uses exactly two of them" is false for (b); change it to "one or two".
16. **P26/P28 name clash:** E^• denotes two different complexes. Rename the one in P28.
17. **Loose remarks:** P10 ("fails for R^A: e.g. Hom(R^{⊕A},R)≅R^A" illustrates nothing about failure); P26 (the "truncation produces Ext" sentence). Reword or delete.
18. **P23 timing:** (b)+(c) (10 groups in two forms) likely exceeds the sheet's 5-minute-per-step promise. Split it into (b) all elementary-divisor forms and (c) invariant factors for, say, five of them, or accept and flag it as longer.

---

## Applied (2026-11-03, by the sheet author)

All 18 action items applied to `problems.tex` / `solutions.tex`:

1. P24(d): row operations reordered (R2 ← R2 − 2R1 first, then R1 ← −R1) in hint and solution.
2. P29(a): statement now "α ∼ β ⇔ 0 ∼ β − α, same h"; solution (d) rewritten in the 0 ∼ (…) form throughout.
3. P14(e): new argument via the universal property into Z and Problem 12(c); Use/Hint/BYS updated.
4. P26(a): degree shift (−1,0) → (0,1) stated in the problem; solution states H^{−1}, H^0 first.
5. P13: (d) asks for exactness of the top row; (e) adds the converse (split ⇒ right inverse); solution (b) uses ι∘pr₂.
6. P14(d): explicit splitting maps f, g, h and both squares checked; P15(f) and its BYS cite the computation of Problem 13(a).
7. P1: r·0 = 0 added to the Results.
8. P19: Prop. III.6.2 now stated with the mono/epi clauses (so the pointer from P20 is valid).
9. P3: N → M′ in hint (a) and solution (a).
10. P4: remark reworded.
11. Missing BYS items added (P2, P6, P7, P9, P10, P12, P13, P14, P19, P22, P23, P24, P25).
12. 2Z^r defined in the statements of P9(e) and P25(e).
13. P18 Use lines corrected.
14. P12(c) marked "used again in Problem 14(e)"; solution (e) uses the element (0, h(1̄)).
15. P11 rigour note: "one or two".
16. P28: complex renamed T^• (no clash with P26's E^•).
17. P10 and P26 remarks rewritten.
18. P23(c) reduced to five conversions (all ten remain in the solution table).

The mathematical fixes (P12–15, P23, P24, P26, P28, P29) were re-checked by a second fresh reviewer: see `reverify-report.md`.
