# Verification report: Refresh sheet 01 (groups, quotients, free groups, abelianization)

Method: I solved every sub-part blind from the Before-you-start (BYS) blocks (see `verify-own-solutions.md`), then compared against `after/solsrc.tex`.

Verdict key:
- **agree**: the solution is correct and needs no change beyond nits.
- **disagree**: something in the solution text (proof, rigour note, completeness paragraph) is wrong, misleading, or uses a fact outside the BYS in a way that should be fixed.
- **unsure**: borderline.

No sub-part has a false mathematical conclusion. All problem statements are true as posed. The issues are: one hint that cannot be followed with the sheet's material, one stem whose hypotheses contradict a sub-part, a few rigour/completeness notes that are wrong or contradicted by the solution itself, facts used but not provided, and unverified citations.

---

## Part I

### Problem 1: agree
- Math correct.
- BYS sufficient.
- The Use line for (c) says "inversion is a bijection". Only (g^{-1})^{-1}=g (surjectivity) is used, and the rigour note says so correctly.

### Problem 2: agree
- Math correct.
- **Typo** in (e): "$\Z/n\Z=\Z/n\Z$ is the quotient group of $\Z$ by $n\Z$". This is a tautology. The intended content is that the residue-class group Z/nZ of §II.2.3 equals the quotient group by nZ of §II.7.5. Same typo in P24(a) ("with $\Z/2\Z=\Z/2\Z$").

### Problem 3: agree
- Math correct. The (c) rigour note (counterexample a↦2a on Z) is correct.
- **Not in BYS:** (c) uses |Z/nZ|=n ("Both groups have mn elements"). Neither this BYS nor Problem 2's states it.

### Problem 4: agree
- No issues.

### Problem 5: agree
- No issues.
- The (d) rigour note is correct: the argument covers every choice of i_2, i_3.
- Remark "an infinite group" (for C_2*C_3) is true but unproved. Acceptable as a remark.

### Problem 6: agree
- Math correct.
- Remark cites "Aluffi Ex. II.7.10" for "N normal iff γ_g(N)⊆N". Unverified (see Citations).

## Part II

### Problem 7: agree
- No issues.

### Problem 8: agree
- (b) uses "composite of homomorphisms is a homomorphism" (not listed; negligible).
- The rigour note on uniqueness clause vs. generators is correct.
- Remark cites "Aluffi Ex. II.5.8". Unverified.

### Problem 9: agree
- No issues.
- Remark cites "Aluffi Example II.5.3". Unverified.

### Problem 10: disagree (rigour note and completeness paragraph)
- Math correct.
- **Misleading rigour note:** "In (a), the uniqueness of coefficients is what makes $\varphi$ a \emph{function}: it is the free-abelian analogue of well-definedness."
- Same issue in the solution text: "Thus $\varphi$ below is a well-defined function."
- Same issue in the completeness paragraph: "(a) as the reason $\varphi$ is well defined".
- Why it is wrong: the statement defines φ(m_1,…,m_n)=Σm_i f(i) directly on tuples. The tuple *is* the element, so there is no well-definedness question. Uniqueness of coefficients would matter only if φ were defined on the symbol Σm_ie_i. On a sheet whose recurring theme is well-definedness, this teaches the reader to see a well-definedness issue where none exists.
- Fix: either rephrase (a)'s role ("(a) shows the e_i generate and that φ(e_i)=f(i) pins down φ, which is used in (c)"), or change the statement of (b) to define φ by "φ(Σm_ie_i)=Σm_if(i)". In that case the note becomes correct.

### Problem 11: agree (minor gaps)
- Math correct. The (d) rigour note (an isomorphism mapping N merely into N' need not induce an isomorphism) is correct.
- **Not in BYS:** (a) cites "Prop. II.7.6 written additively". That is only introduced in Problem 13, which comes later. The three axioms are then checked directly, so the citation is decorative.
- **Gap:** (c) says "$F/{\sim}$ is by definition the quotient by the coset relation of $2F$, i.e.\ $F/2F$." It is not by definition. F/∼ is a set of ∼-classes and F/2F is a set of cosets (Def II.7.11). The one-line check [f]_∼ = f+2F (using 2F=−2F) should be written, since the statement asks for exactly this identification.
- Remark cites "Aluffi Ex. II.7.13". Unverified.

## Part III

### Problem 12: agree
- No issues.

### Problem 13: agree
- Math correct. I checked the rigour-note counterexample. With H={e,x}: yH=yxH, Hy={y,xy}, Hyx={xy²,y²}. These are different, so the example is correct.
- **Not in BYS:** (e) uses the mirror statements ι(Ha)=a^{-1}H and "right cosets that meet are equal". Neither is in the BYS; they follow by the same computation. Low priority.
- Remark cites "Prop. II.7.7". Unverified.

### Problem 14: agree (solution); **statement/hint issue**
- The solution to (c) is correct, and it gives the right counterexample: S_3, k=5, p_5 = inversion.
- **Hint problem:** the hint "(c) Problem 1 answers the homomorphism question for k=2" points to a dead end. With k=2, the hypothesis gcd(2,|G|)=1 forces |G| odd. Problem 1(d) then says p_2 is a hom iff G is commutative. So a counterexample needs a non-commutative group of odd order (smallest order 21), and the sheet provides none.
- The solution text repeats this framing ("for $k=2$ it is a homomorphism iff $G$ is commutative (Problem 1(d)); e.g. … $k=5$"). This mixes a conditional statement with the real counterexample.
- **Not stated:** g^5=g^{-1} in S_3 needs g^6=e (Example II.8.15, which is in the BYS). The solution should say so.
- Remark cites "Aluffi Example II.8.17". Unverified.

### Problem 15: agree
- No issues.
- The (b) rigour note (the index counts left cosets) is correct and consistent with Def II.8.12 as given.

## Part IV

### Problem 16: agree
- Math correct; all six conjugations check.
- (c) writes "$(yx)y^4=xy^2\cdot y$". This silently uses y^4=y. Correct but terse.

### Problem 17: agree
- Math correct.
- (d) applies Prop II.7.4 without saying that (†) holds; it follows from left compatibility in (c). Add "(†) holds by (c)".
- The rigour note (ab^{-1}∈H is the right-coset relation) is correct.
- Remark cites "Ex. II.6.5". Unverified.

### Problem 18: agree
- No issues.

### Problem 19: unsure (imprecise sentence in (d))
- (d): "the regrouping in (b) needs $b^{-1}a'=a'b^{-1}$". In multiplicative form the needed identity is aa'b'^{-1}b^{-1} = ab^{-1}a'b'^{-1}, i.e. b^{-1} commutes with a'b'^{-1}. The stated condition is the special case b'=e.
- Suggest: "needs $b^{-1}$ to commute with $a'b'^{-1}$; already with $b'=e$ this is $b^{-1}a'=a'b^{-1}$, which fails in $S_3$."
- Remark: "(a) is Aluffi's Example II.8.5". Unverified.

### Problem 20: agree
- Math correct.
- The (d) rigour note example (Z, M=N=2Z, ψ not onto) is correct and consistent with the hypothesis G=MN failing.
- (c) cites Lemma II.7.2, which is not in this BYS. It is covered by the restated Cor II.8.2 ("ker φ is normal"). Fine.

### Problem 21: agree (solution); **statement issue**
- Math correct.
- **Statement inconsistency:** the stem says "Let $H\subseteq N$ be normal subgroups of $G$", but (e) is the converse, where N must not be assumed normal. (e) adds "(and $H\subseteq N$ is a subgroup)", but the stem has already assumed normality, so as written (e) is vacuous.
- **Not in BYS:** (a) cites §II.7.6 for ker π_N=N. The section exists ("Kernel ⇔ normal", confirmed from the table of contents) but is not in this BYS. It follows from the listed coset fact; cite that instead.
- Remark: "Aluffi's point (§II.8.1): the isomorphism theorems are each one application of Thm. II.7.12 plus Cor. II.8.2". This is an attribution of a viewpoint to the book. Unverified.

### Problem 22: agree
- Math correct.
- **Not in BYS:** (b) and (c) use the coset criterion aH=bH ⟺ a^{-1}b∈H (and gH=H ⟺ g∈H), but this BYS does not list Problem 13(c). The Use line says "(c): cosets" without a pointer.
- Remark: "Aluffi proves (a) differently: $HK=\pi^{-1}(\pi(K))$". This is a claim about the book's proof. Unverified.

### Problem 23: agree
- **Not in BYS:** (d) uses the coset criterion (Use line: "Problem 13(c)"), which this BYS does not list.

## Part V

### Problem 24: agree
- Math correct.
- Typo as in P2: "with $\Z/2\Z=\Z/2\Z$".
- **Not in BYS:** (a) uses ker π=R ("Since $x^2\in R$, $\bar x^2=\pi(x^2)=e_G$"). This is standard (§II.7.6) but unlisted.
- The (c) rigour note is correct (normality of ker Φ and minimality of R are both needed).
- Remark: "Aluffi Ex. II.8.7 is the same proof for arbitrary presentations". Unverified, and it should be consistent with the source line ("method of Exercise II.8.7").

### Problem 25: agree
- Math correct. The commutator-convention translation [x^{-1},y^{-1}]=x^{-1}y^{-1}xy is correct; the two sets of commutators are equal.
- **Not in BYS:** (a) cites Prop II.3.2, which is not in this BYS (it is in Problems 4 and 12). (f) proves "intersection of normal subgroups is normal" inline, which is fine.

### Problem 26: disagree (one false cross-reference)
- Math correct.
- **Wrong rigour note:** "That compatibility ($k(a)\leftrightarrow e_a$) is what Problem 27 uses." Problem 27 does not use Problem 26. It builds Ψ̄ and Θ̄ directly, and its BYS and Use lines never cite Problem 26. Either delete the sentence or say "this compatibility is the analogue of $q(\bar a)\leftrightarrow e_a+L$ in Problem 27".
- Remark: "how Aluffi deduces the rank invariance for free groups (Ex. II.7.13)". Unverified.

### Problem 27: agree
- Math correct; the composites in (e) check.
- The rigour note (ε(grg^{-1})=ε(r)) is correct.
- **Not in BYS:** (a) uses Lemma II.7.2. It is reachable only through "normal closure (Problem 24)", which points to Problem 24's definition, not its results. (d) uses ker π=R.
- Remark (cokernel / Smith normal form / H_1 of the presentation complex): correct. Calling it "TDA terms" is loose; it is cellular homology.

### Problem 28: disagree ((e) uses a result not provided)
- **Not in BYS:** (e) says "By Thm.~II.8.1, $P/\ker\psi\cong\im\psi$". Thm II.8.1 (canonical decomposition) appears in no BYS block. Cor II.8.2 as given covers only surjective maps. The Use line says "(e): Cor. II.8.2 and counting for surjectivity" and the hint says "$|\im\psi|=|P|/|N|=8$". Both silently need the non-surjective form.
- Fix: prove surjectivity directly, ψ([c+d]_4,[d]_4)=([c]_4,[d]_2) (one line), then apply Cor II.8.2. Or add Problem 12(c) plus Cor II.8.2 applied to the corestriction P→im ψ.
- **Not in BYS:** (c) uses Prop II.4.8 (isomorphisms preserve order), which is in Problem 3's BYS but not this one.
- (b) distinctness by counting is valid, and the rigour note says why.
- Remark: correct. Z²/⟨(4,0),(0,4),(2,2)⟩ ≅ Q, and ψ lifts to the unimodular map (a,b)↦(a−b,b).

### Problem 29: disagree (solution violates its own rigour note)
- Math correct in all four parts.
- The solution's rigour note says: "In every part the claim ``$L=\dots$'' needs \emph{both} inclusions… identifying $\Z^2/L$ needs a reason (Claim II.8.4…, or an explicit surjection…); ``clearly $\Z/2$'' is not one."
- (b) n even: "so $L=2\Z\oplus2\Z$ and $D_{2n}^{ab}\cong\Z/2\Z\oplus\Z/2\Z$". No reason is given for the identification (Claim II.8.4 is missing).
- (c): "$(2,0)=(2,-2)+(0,2)$, so $L=\gen{(2,0),(0,2)}=2\Z\oplus2\Z$ and $Q_8^{ab}\cong\Z/2\Z\oplus\Z/2\Z$". Only ⊇ is shown; (2,−2)=(2,0)−(0,2) is missing. No citation is given for the identification.
- **Use line:** "(b), (d): Cor. II.8.2". The n-even case of (b) uses Claim II.8.4, not Cor II.8.2.
- **Not in BYS:** (d) uses Euclid's lemma (2|3u ⇒ 2|u, via gcd(2,3)=1). Problem 3's divisibility fact is a different statement.
- Presentations checked:
  - S_3: xyxy ⟺ yx=xy².
  - Q_8: ⟨a,b | a²=b², a^{-1}ba=b^{-1}⟩ forces a⁴=1 and has order 8.
  - D_{2n}: the Coxeter presentation is correct.
- Remark on (d) (G→S_3 shows G non-abelian): correct.

---

## Citations and attributions

Confirmed from the book's table of contents (fetched online): §II.1.5 commutative groups, §II.3.4 "Products et al." (coproducts), §II.3.5 abelian groups, §II.4.4 homs of abelian groups, §II.6.3 generated subgroups, §II.7.6 "Kernel ⇔ normal", §II.8.4 HK/H vs K/(H∩K), §II.8.5 index and Lagrange. I could not access the body of Chapter II, so no Def/Prop/Exercise *number* could be checked.

**Numbered citations that appear only in the solutions (never in a BYS) and are unverified.** Under the rule "never name results you have not seen", these are the riskiest, because nothing in the sheet constrains them:
- Aluffi Ex. II.7.10 (P6 remark)
- Ex. II.5.8 (P8 remark)
- Example II.5.3 (P9 remark)
- Ex. II.7.13 (P11 and P26 remarks)
- Prop. II.7.7 (P13 remark)
- Example II.8.17 (P14 remark)
- Ex. II.6.5 (P17 remark)
- Example II.8.5 (P19 remark)
- Thm. II.8.1 (P28(e))

**Claims about how Aluffi argues (unverified):**
- P21 remark ("Aluffi's point (§II.8.1)…")
- P22 remark ("Aluffi proves (a) differently: HK=π^{-1}(π(K))")
- P24 remark ("Aluffi Ex. II.8.7 is the same proof for arbitrary presentations")
- P26 remark ("how Aluffi deduces the rank invariance…")

None of these looks implausible, but each should be checked against the book or the number dropped.

**D&F numbers I could not confirm (low confidence either way):** §5.4 Ex. 15 (P25(f)), §3.1 Ex. 21 (P28), §6.3 Ex. 11 (P10), §6.3 Ex. 2 (P9), §6.3 Ex. 7 (P29(c)).

From recall, I consider these plausible: D&F §1.6 Ex. 17–18, §3.1 Ex. 36, 37–39, 41; §3.2 Ex. 8, 12; §3.3 Ex. 7.

**Sheet header** says "One problem (27) and one sub-part (29(d)) are invented". Consistent with the labels. Six sub-parts are labelled "derived here" (2(e), 6(e), 17(e), 20(e) example, 21(f), 22(e)), which the solutions header explains. Consistent.

---

## ACTION ITEMS (most important first)

1. **P28(e):** remove the dependence on Thm II.8.1 (not in any BYS).
   - Replace with: "Surjective: $\psi([c+d]_4,[d]_4)=([c]_4,[d]_2)$. By Cor. II.8.2, $Q=P/N\cong\Z/4\Z\oplus\Z/2\Z$."
   - Change the hint (e) to match: drop "$|\im\psi|=|P|/|N|=8$" or add Problem 12(c) and "Cor. II.8.2 applied to $P\to\im\psi$".
2. **P14(c) hint:** replace "Problem 1 answers the homomorphism question for $k=2$" with: "Try $G=S_3$, $k=5$: since $g^6=e$, $p_5(g)=g^{-1}$; use Problem 1. (For $k=2$ you would need a non-commutative group of odd order; the smallest has order 21.)" In the solution, add "[$g^6=e$, Example II.8.15]" and drop the k=2 lead-in, or mark it as conditional.
3. **P10:** fix the false well-definedness claim in three places: the solution sentence "Thus $\varphi$ below is a well-defined function", the rigour note "uniqueness of coefficients is what makes $\varphi$ a function", and the completeness paragraph "(a) as the reason $\varphi$ is well defined". φ is defined on tuples, so no well-definedness check is needed. Alternatively, restate (b) as $\varphi(\sum m_ie_i):=\sum m_if(i)$ so that the note becomes true.
4. **P29(b) (n even) and (c):** add the citation "[Claim II.8.4]" for $\Z^2/(2\Z\oplus2\Z)\cong\Z/2\Z\oplus\Z/2\Z$. In (c), add the reverse inclusion "$(2,-2)=(2,0)-(0,2)$". In the Use line, change "(b), (d): Cor. II.8.2" to "(b): Claim II.8.4 ($n$ even), Cor. II.8.2 ($n$ odd); (d): Cor. II.8.2".
5. **P21 stem:** change it to "Let $H$ be a normal subgroup of $G$ and $N$ a subgroup with $H\subseteq N$; $\pi_H\colon G\to G/H$. In (a)–(d) assume moreover that $N$ is normal, and let $\pi_N\colon G\to G/N$." Then (e) needs no parenthetical.
6. **P26 rigour note:** delete or rephrase "That compatibility ($k(a)\leftrightarrow e_a$) is what Problem 27 uses". Problem 27 does not use Problem 26.
7. **Missing facts in BYS blocks** (add a one-line item or a pointer):
   - P3: $|\Z/n\Z|=n$.
   - P22 and P23: coset criterion $aH=bH\iff a^{-1}b\in H$ (Problem 13(c)).
   - P28: Prop. II.4.8.
   - P24 and P27: $\ker(G\to G/N)=N$ (§II.7.6).
   - P27: Lemma II.7.2 (direct listing).
   - P29: Euclid's lemma ($\gcd(a,b)=1$, $a\mid bc\Rightarrow a\mid c$).
   - P25: Prop. II.3.2.
   - P21: replace the §II.7.6 citation in (a) with the listed coset fact.
8. **Verify or delete the solution-only citations** listed above:
   - Ex. II.7.10, II.5.8, II.7.13, II.6.5
   - Examples II.5.3, II.8.5, II.8.17
   - Prop. II.7.7, Thm. II.8.1
   - The four "Aluffi proves/points out" claims (P21, P22, P24, P26 remarks)
9. **P11(c):** replace "is by definition … i.e. $F/2F$" with "$f'\sim f\iff f'-f\in2F\iff f'\in f+2F$ (as $2F=-2F$), so the classes of $\sim$ are the cosets and the operations agree". Also drop or forward-reference "Prop. II.7.6" in (a), since it is introduced only in Problem 13.
10. **P2(e) and P24(a):** fix the tautological "$\Z/n\Z=\Z/n\Z$" / "$\Z/2\Z=\Z/2\Z$". Write e.g. "the group $\Z/n\Z$ of \S II.2.3 is the quotient group $\Z/n\Z$ of \S II.7.5".
11. **P19(d):** replace "needs $b^{-1}a'=a'b^{-1}$" with "needs $b^{-1}$ to commute with $a'b'^{-1}$ (with $b'=e$: $b^{-1}a'=a'b^{-1}$), which fails in $S_3$".
12. **P17(d):** add "(†) holds by the left half of (c)" before invoking Prop. II.7.4.
13. **P13 BYS:** add the mirror facts used in (e): $\iota(Ha)=a^{-1}H$, and right cosets partition $G$ (Aluffi Ex. II.7.9, already cited in P15).

---

## Re-check (v2)

Method: I ran `diff` of problems.tex against problems.v2.tex and of after/solsrc.tex against after/solsrc.v2.tex, then re-checked each change against the original action item and for any new error. Only the changed text was re-checked.

| Item | Location | Verdict | Notes |
|---|---|---|---|
| 1 | P28(c),(e) | resolved | Prop. II.4.8 is now in the BYS. (e): ψ([c+d]_4,[d]_4) = ([c]_4,[d]_2) is correct. Use, hint and "complete" lines now match. Thm II.8.1 is gone. |
| 2 | P14(c) | resolved | The hint and solution use S_3, k=5. g^5 = g^6·g^{-1} = g^{-1} is justified by Example II.8.15 (in the BYS). The k=2 caveat is stated correctly. The Use line now cites Problem 1(c). |
| 3 | P10 | resolved | The new note correctly says the uniqueness of coefficients would matter only for a definition via Σm_ie_i. The "complete" paragraph now gives (a)'s real role (used in (c)). |
| 4 | P29(b),(c),(d) | resolved | Claim II.8.4 is cited for n even and in (c). (c) has both inclusions. Euclid's lemma is in the BYS and is cited in (d). The Use line is split correctly by part and parity. |
| 5 | P21 stem/(e) | resolved | The stem now assumes N normal only in (a)–(d). (e) states the converse correctly. (f) uses N=4Z, which is normal, so it is consistent. (a) now cites the listed coset fact instead of §II.7.6. |
| 6 | P26 note | resolved | "Problem 27 has the same shape" is accurate. |
| 7 | BYS additions in P3, P22, P23, P24, P25, P27 | resolved | Each added fact is stated correctly. P3: \|Z/nZ\|=n. P22/P23: coset criterion. P24/P27: ker of the projection is N (§II.7.6). P25: Prop. II.3.2. P27: Lemma II.7.2. |
| 8 | Solution-only citations | accepted, not independently verified | The coordinator reports checking them against the book text. I had no access to the body of Ch. II. |
| 9 | P11(a),(c) | resolved | The forward reference to Prop. II.7.6 is removed. (c) now proves [f]_∼ = f+2F and that the operations match. |
| 10 | P2(e), P24(a) typos | resolved | Both now read "the group Z/nZ of §II.2.3 is the quotient group…". |
| 11 | P19(d) | resolved | The condition is now stated precisely (b^{-1} commutes with a'b'^{-1}), with the b'=e special case. |
| 12 | P17(d) | resolved | "(†) holds by the left half of (c)" is correct: (c) gives ga ∼ ga'. |
| 13 | P13 BYS | resolved | The mirror statement is correct: the class of a under a∼_R b ⟺ ab^{-1}∈H is {b : b=h^{-1}a} = Ha. The solution's "(mirror of (d))" for ι(Ha)=a^{-1}H is adequately supported. |

No new errors were introduced in any changed text.

### ACTION ITEMS (v2)

(none)
