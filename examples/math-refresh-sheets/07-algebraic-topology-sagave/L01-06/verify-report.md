# Verification report: solutions.tex vs. independent solutions

Method: all 12 problems were solved independently from sheet.tex/problems.tex and the Toolkit before solutions.tex was opened (see verify-own-solutions.md). Then each sub-part of solutions.tex was compared line by line. solutions.txt is a plain-text rendering of the same document. Both LaTeX builds are clean (no errors, no undefined references).

Overall: the solutions are mathematically correct in every sub-part. I found **one false sentence in a Remark** (Problem 5), no errors in any Solution environment, and a handful of small gaps / cosmetic issues listed below.

---

## Problem 1 — VERDICT: agree
(a), (b), (c) correct and complete. (c) includes the (correct) argument that the levelwise inverse of a chain isomorphism is automatically a chain map, so the definitional ambiguity does not matter.
Toolkit: sufficient.

## Problem 2 — VERDICT: agree
(a) All nine groups correct ($\mathbb Z$: $\mathbb Z/2$ in even degrees incl. $0$, $0$ in odd; $\mathbb Z/2$: $\mathbb Z/2$ everywhere; $\mathbb Q$: $0$ everywhere).
(b) Correct; the index shift and the boundary terms $B_{-1}=0$, $B_N=0$ are handled explicitly. The Remark's two sanity checks are also correct.
Toolkit: sufficient (+ rank–nullity, which is standard).

## Problem 3 — VERDICT: agree
(a) Correct. The naturality argument for $\psi$ (deduce the $\psi$-square from the $\phi$-square using surjectivity of $A[X']\to A[\pi_0(X')]$) is valid. (b) Correct.
Toolkit: sufficient.

## Problem 4 — VERDICT: agree
Specific check (d): the claim that path components of $\mathbb Q$ are singletons is justified correctly (continuous image of $[0,1]$ in $\mathbb R$ is an interval; an interval with two points contains an irrational). This uses exactly the two point-set facts in the Toolkit plus density of irrationals. The identification of $i_*$ with the augmentation via naturality of $\psi$ is correct. The basis $\{q_n-q_0\}_{n\ge1}$ of the augmentation kernel is correct (independence and spanning both shown). The relative cycles $\sigma_n$ and the computation $\partial\sigma_n=\tilde q_n-\tilde q_0$ (checked against $\delta_0,\delta_1$ and the Toolkit's "end minus start" convention) are correct, and $\delta[\sigma_n]=[\tilde q_n-\tilde q_0]$ matches Lemma 4.9. Since $\delta$ is an iso onto $\ker i_*$, $\{[\sigma_n]\}$ is a basis.
Toolkit: sufficient.

## Problem 5 — VERDICT: agree (Solution); one error in the Remark
(a), (b) Diagram chases are correct.
(c) Specific check (e): the diagram
top $0\to0\to\mathbb Z\xrightarrow{\mathrm{id}}\mathbb Z\to0$, bottom $0\to\mathbb Z\xrightarrow{\mathrm{id}}\mathbb Z\to0\to0$, $f_3=\mathrm{id}$, other $f_i=0$
has exact rows (checked at $A_2,A_3,A_4$ and $B_2,B_3,B_4$) and all four squares commute (each composite is a map into or out of the group $0$, or is $\mathrm{id}\circ0$). Correct.

**ERROR (Remark after Problem 5):** "here $f_2,f_4$ are neither injective nor surjective". False: $f_2\colon0\to\mathbb Z$ *is* injective (not surjective), and $f_4\colon\mathbb Z\to0$ *is* surjective (not injective). The correct statement is: the hypotheses of (a) fail because $f_4$ is not injective, and those of (b) fail because $f_2$ is not surjective. The conclusion of the Remark (Five Lemma is one-way) is unaffected.

Cosmetic: the commutativity justification "in each of them at least one composite passes through 0 and the other composite is a map into or out of 0, or (middle square) ..." is muddled (there are two middle squares; the clean reason is simply that in every square both composites have source or target $0$, or are $\mathrm{id}\circ 0$).
Toolkit: sufficient.

## Problem 6 — VERDICT: agree
(a), (b), (c) correct; the splitting map $\Theta=(r_*,j_*)$ and the surjectivity correction $u'=u-i_*r_*u+i_*v$ are right. (c) via reduced homology handles $m=1$ uniformly; the Remark about $m=1$ is also correct.
Toolkit: sufficient.

## Problem 7 — VERDICT: agree
The inline proof of "$G^{\mathrm{ab}}=\mathbb Z[S]/\langle\bar r\rangle$" is correct (both directions via universal properties, mutually inverse on generators). (a) $\mathbb Z^2,\ \mathbb Z^2,\ \mathbb Z/2\oplus\mathbb Z$ correct. (b) correct. (c) correct: the commutator loop is nontrivial in $F(a,b)$ and $\phi$ kills it.
Toolkit: the presentation fact is not in the Toolkit; the solution supplies its own proof, so this is fine (the hint also states it).

## Problem 8 — VERDICT: agree
(a) Specific check (c): $t(x)=\dfrac{-\langle x,v\rangle+\sqrt{\langle x,v\rangle^2+|v|^2(1-|x|^2)}}{|v|^2}$ with $v=x-f(x)$ is the larger root of $|v|^2t^2+2\langle x,v\rangle t+(|x|^2-1)=0$, i.e. of $|x+tv|^2=1$; it is $\ge0$ since the square root is $\ge|\langle x,v\rangle|$; it is continuous (radicand $\ge0$, $|v|>0$). On $|x|=1$: $t(x)=(-\langle x,v\rangle+|\langle x,v\rangle|)/|v|^2$, which is $0$ iff $\langle x,v\rangle\ge0$; the solution proves $\langle x,v\rangle=1-\langle x,f(x)\rangle\ge1-|f(x)|\ge0$ by Cauchy–Schwarz. So yes, $t\equiv0$ on the boundary sphere and $r|_{S^{m-1}}=\mathrm{id}$. Correct. (Minor: "$\ge0$" for $t(x)$ is asserted without the one-line reason; trivial.)
(b) Correct: excision hypothesis verified ($Y=\mathbb R^m\setminus U$ closed, $x\notin Y$), reduced LES, $\widetilde H_*(\mathbb R^m)=0$, translation + Example 1.5(ii), Cor 6.5.
(c) Correct.
Problem statement issue (minor): (b) as stated allows $m=0$, where "$\mathbb R^m\setminus\{x\}\ne\emptyset$" fails; the solution silently assumes $m\ge1$. The statement is still true for $m=0$ ($H_k(\{x\},\emptyset)=H_k(\mathrm{pt})$), but either add "$m\ge1$" to the problem or a one-line footnote.
Toolkit: sufficient.

## Problem 9 — VERDICT: agree
(a) The SES $0\to C(X')/C(X'')\to C(X)/C(X'')\to C(X)/C(X')\to0$ and its levelwise exactness are correct. (b) The diagram of SESs commutes as claimed and Lemma 4.9's naturality gives $\delta=q_*\circ\delta'$ with $q_*$ induced by $(X',\emptyset)\to(X',X'')$. Correct.
Cosmetic: "(4.1)" refers to a display in the notes, not to anything in the Toolkit; Thm 4.11 already gives the ending $H_0(\bar C)\to0$.
Toolkit: sufficient.

## Problem 10 — VERDICT: agree
(a) Open sets $U=S^m\cup D_n$, $V=D_m\cup S^n$, hemispheres $D_m,D_n$; the straight-line-renormalize contraction of $D_n$ onto $p_n$ is well defined (inner product with $p_n$ stays $>0$) and fixes $p_n$; $U\simeq S^m$, $V\simeq S^n$, $U\cap V=D_m\vee D_n$ contractible. MV computation and final answer ($A$ in degree $0$; $H_k(S^m)\oplus H_k(S^n)$ for $k\ge1$) correct, including the $k=1$ step via injectivity of $A\to A\oplus A$, $a\mapsto(a,a)$.
Toolkit gap (small): the solution says "$U\times[0,1]$ carries the quotient topology from $(S^m\sqcup D_n)\times[0,1]$, which holds because $[0,1]$ is compact Hausdorff". This needs *two* facts: (i) $S^m\sqcup D_n\to U$ is a quotient map (restriction of the wedge quotient map to a saturated open subset — standard, but not in the Toolkit and not stated), and (ii) the Toolkit's "$q\times\mathrm{id}_{[0,1]}$ is a quotient map". Only (ii) is covered. Suggest adding (i) to the Toolkit's point-set facts or one clause in the solution.

(b) Specific check (a): **the identification $\Phi(a_+,a_-)=(a_++a_-,\,a_++a_-)$ is correct.** Reasons: all five $H_1$'s ($C_+,C_-,U,V$ and the target $S^1$) are identified with $\mathbb Z$ by the *same* recipe $\mathrm{pr}_{1*}$; $\mathrm{pr}_1\circ i^U|_{C_\pm}=\mathrm{pr}_1|_{C_\pm}$ makes each component $H_1(C_\pm)\to H_1(U)$ the identity of $\mathbb Z$; and Lemma 2.14 says the map out of $H_1(C_+)\oplus H_1(C_-)$ is the sum of the restrictions. The same holds for $V$. The Toolkit's first MV map is $(i^U_*,i^V_*)$ with no sign, so no sign enters $\Phi$ at all. The second MV map $j^U_*-j^V_*$ is never computed; only $\ker\Phi$, $\operatorname{coker}\Phi$, $\ker\Phi_0$ and exactness are used. **The final answer does not depend on the sign conventions**: replacing $(i^U_*,i^V_*)$ by $(i^U_*,-i^V_*)$, or $j^U_*-j^V_*$ by $j^U_*+j^V_*$, leaves $\ker\Phi\cong\mathbb Z$, $\operatorname{coker}\Phi\cong\mathbb Z$ (free), $\ker\Phi_0\cong\mathbb Z$ and the extension $0\to\mathbb Z\to H_1(T)\to\mathbb Z\to0$ unchanged. The only way to go wrong would be to identify $H_1(C_-)$ with $\mathbb Z$ differently for the $U$- and $V$-components (giving the false $\Phi=(a_++a_-,a_+-a_-)$ and $H_2(T)=0$); the solution avoids this by fixing the identifications once via $\mathrm{pr}_*$. The claim that $\mathrm{pr}$ is a homotopy equivalence (homotopy inverse of $S^1\times\{j_0\}\hookrightarrow S^1\times J$) is proved correctly inline. $H_2=\mathbb Z$, $H_1=\mathbb Z^2$ (split extension), $H_0=\mathbb Z$, $H_{k\ge3}=0$: correct.
Cosmetic: the same symbol $\Phi$ is used for the degree-1 and the degree-0 map; in "$0\to\operatorname{coker}\Phi\to H_1(T)\to\ker\Phi\to0$" the first $\Phi$ is in degree 1 and the second in degree 0. Writing $\Phi_1,\Phi_0$ would remove the ambiguity. The Remark on general coefficients is correct.
Toolkit: sufficient apart from the quotient-restriction fact in (a).

## Problem 11 — VERDICT: agree
(a) Correct; the explicit contraction $G(y,t)=((1-t)y-tp)/|\cdot|$ of $S^n\setminus\{p\}$ is well defined and stays off $p$ (both checks are right), so the Toolkit suffices without stereographic projection.
(b) Correct (two straight-line homotopies; degrees $(-1)^{n+1}$ and $1$ are nonzero).
(c) Correct; the $n=1$ case ($S^0$) is handled in the Remark, correctly.
(d) Specific check (b): **$f$ is well defined, continuous and surjective, and the degree argument is valid.** $\kappa\colon S^{n-1}\times[-\pi/2,\pi/2]\to S^n$ is a continuous surjection from a compact space onto a Hausdorff space, hence a quotient map (Toolkit point-set fact); its only non-trivial fibres are the two poles $\theta=\pm\pi/2$. Since $\psi(\pm\pi/2)=-\pi/2$ and $\cos(-\pi/2)=0$, the formula $(\cos\psi(\theta)u,\sin\psi(\theta))$ is independent of $u$ on those fibres, so $f$ descends and is continuous. (Independent check: in Cartesian coordinates $f(x',x_{n+1})=(2|x_{n+1}|x',\,1-2x_{n+1}^2)$, manifestly continuous, with $|f|=1$.) Surjective because $\psi([0,\pi/2])=[-\pi/2,\pi/2]$ and $u$ is free. $\rho(x',x_{n+1})=(x',-x_{n+1})$ is a coordinate reflection, degree $-1$ by Prop 6.8; $\psi$ even in $\theta$ gives $f\circ\rho=f$ *as maps*, so $\deg f=\deg(f\circ\rho)=\deg f\cdot\deg\rho=-\deg f$, hence $2\deg f=0$ and $\deg f=0$ in $\mathbb Z$. Valid for every $n\ge1$. The Remark's alternative (null-homotopy by shrinking $\psi$ to the constant $-\pi/2$) is also valid, since $\psi_s(\pm\pi/2)=-\pi/2$ for all $s$ keeps the maps well defined.
Toolkit: sufficient. Unverifiable sub-numbering: the solution cites "Lemma 6.7(i)", "Lemma 6.7(ii)", "Cor 6.9", "Cor 6.10"; the Toolkit lists these results without sub-items, so I could not confirm that (i)/(ii) and the corollary numbers match the notes.

## Problem 12 — VERDICT: agree
(a), (b) correct.
(c) Specific check (f): $C(\ast;A)$ has $\partial_n=\sum_{i=0}^n(-1)^i\,\mathrm{id}$, which is $\mathrm{id}$ for $n\ge2$ even and $0$ for $n$ odd (and $\partial_1=0$); the displayed complex matches. $\varepsilon$ and $\eta$ are chain maps (the only nontrivial square uses $\partial_1=0$ and $D_1=0$). $\varepsilon\eta=\mathrm{id}_D$. With $P_n=\mathrm{id}$ ($n$ odd), $0$ ($n$ even), the identity $\partial_{n+1}P_n+P_{n-1}\partial_n=\mathrm{id}-(\eta\varepsilon)_n$ holds degree by degree:
- $n=0$: LHS $=\partial_1\circ0+0=0$; RHS $=\mathrm{id}-\mathrm{id}=0$. ✓
- $n$ odd: LHS $=\partial_{n+1}\circ\mathrm{id}+0\circ\partial_n=\partial_{n+1}=\mathrm{id}$ since $n+1\ge2$ is even; RHS $=\mathrm{id}-0$. ✓
- $n\ge2$ even: LHS $=\partial_{n+1}\circ0+\mathrm{id}\circ\partial_n=\partial_n=\mathrm{id}$ since $n\ge2$ is even; RHS $=\mathrm{id}$. ✓
All parities are right. Cosmetic: in the even case the parenthetical reads "($n+1$ odd so $P_n=0$; ...)" — $P_n=0$ because $n$ is even (equivalently $n+1$ odd makes $\partial_{n+1}=0$); the justification is garbled but the computation is correct.
(d) Correct: $m+2$ order-preserving maps $[m]\to[1]$, classified by the jump position; identification of the two constant ones with the degenerate images of $j_1,j_0$ is consistent.
Toolkit: sufficient.

---

## Toolkit insufficiency summary
- Problem 10(a): "restriction of a quotient map to a saturated open subset is a quotient map" is used tacitly (to know $S^m\sqcup D_n\to U$ is a quotient map) and is not in the Toolkit.
- Problem 7: the exponent-sum description of $G^{\mathrm{ab}}$ is not in the Toolkit; the solution proves it, so no action strictly needed (the hint already states it).
- Problem 2(b): rank–nullity (standard linear algebra, acceptable).
- Problem 11: sub-item numbers "Lemma 6.7(i)/(ii)", "Cor 6.9/6.10" cannot be checked against the Toolkit, which lists these results as a block.

## Problem statement issues
- Problem 8(b): no lower bound on $m$; the solution needs $m\ge1$ (for $\mathbb R^m\setminus\{x\}\ne\emptyset$). Statement remains true for $m=0$ by a trivial separate argument.
- Problem 11(c) with $n=1$ requires (b) for $S^0$, outside (b)'s stated range $n\ge1$; the solution's Remark covers this, so this is only a presentational point.
- No statement is false or missing a hypothesis that would make it false.

## ACTION ITEMS (ranked)

**Errors**
1. Problem 5, Remark: replace "here $f_2,f_4$ are neither injective nor surjective" with "here $f_4\colon\mathbb Z\to0$ is not injective and $f_2\colon0\to\mathbb Z$ is not surjective, so neither (a) nor (b) applies".

**Gaps**
2. Problem 10(a): add to the Toolkit's point-set facts (or to the solution) that the restriction of a quotient map to a saturated open subset is a quotient map, so that "$U\times[0,1]$ carries the quotient topology from $(S^m\sqcup D_n)\times[0,1]$" is fully justified.
3. Problem 8(b): add "$m\ge1$" to the problem statement (or a footnote for $m=0$); the solution already assumes it.
4. Problem 11: verify against the notes that "Lemma 6.7(i)/(ii)", "Cor 6.9" (reflection) and "Cor 6.10" (antipodal map) are the right sub-numbers, since the Toolkit does not resolve them.

**Cosmetic**
5. Problem 10(b): write $\Phi_1$ and $\Phi_0$ for the degree-1 and degree-0 maps in "$0\to\operatorname{coker}\Phi\to H_1(T)\to\ker\Phi\to0$".
6. Problem 12(c): in the even-degree check, replace "($n+1$ odd so $P_n=0$; ...)" by "($n$ even so $P_n=0$ and $\partial_{n+1}=0$; $n-1$ odd so $P_{n-1}=\mathrm{id}$; $\partial_n=\mathrm{id}$)".
7. Problem 5(c): simplify the commutativity sentence (every composite in every square has source or target $0$, or is $\mathrm{id}\circ0$).
8. Problem 9(a): replace the reference "(4.1)" (a display in the notes, not in the Toolkit) by "Theorem 4.11".
