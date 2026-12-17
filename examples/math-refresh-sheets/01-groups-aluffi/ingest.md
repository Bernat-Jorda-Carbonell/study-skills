# Ingest — Aluffi, *Algebra: Chapter 0*, Ch. II §§1–8 (+ needed parts of Ch. I, + §IV.3.3)

Primary source: P. Aluffi, *Algebra: Chapter 0* (AMS GSM 104). In the PDF in `<your-folder>/`, **book page = PDF page − 23** (checked: book p. 41 = PDF p. 64, p. 108 = PDF p. 131, p. 210 = PDF p. 233).
Scoped pages (book): Ch. I pp. 6–8, 11–17, 27–38; Ch. II pp. 41–108; §IV.3.3 pp. 210–211 (abelianization; Ch. II has it only as Exercises II.7.11–7.12).
Out of scope: §II.9 group actions, §II.10 group objects, §II.8.6 cokernels.

Problem pool: Dummit & Foote, *Abstract Algebra* (3rd ed.), Part I exercise sets. Used: §1.6 Ex. 13, 17, 18; §3.1 Ex. 1, 21, 36, 37, 38, 39, 41; §3.2 Ex. 8, 12; §3.3 Ex. 4, 7; §5.4 Ex. 15; §6.3 Ex. 2, 7, 11. Every D&F problem is restated in Aluffi's conventions; the source line on the sheet says what was translated.

## Conventions of the source (followed on the sheet)

- Numbering: the sheet always writes the chapter: Def. II.7.1, Thm. II.7.12, Claim I.5.5, Prop. IV.3.8, Exercise II.4.7.
- Groups multiplicative, identity $e_G$; abelian groups additive, identity $0$ (§II.1.5).
- Homomorphisms composed right-to-left.
- $\mathbb Z/n\mathbb Z$ with classes $[a]_n$, reduction maps $\pi^n_m$ (§II.4.1); $C_n$ = multiplicative $\mathbb Z/n\mathbb Z$.
- $S_3=\{e,x,y,xy,y^2,xy^2\}$ with $x^2=e$, $y^3=e$, $yx=xy^2$ (§II.2.1); $D_{2n}$ = dihedral group of order $2n$.
- Left cosets $aH$; $G/H$ = set of left cosets (a group when $H$ is normal); $[G:H]=|G/H|$.
- Free group $(j,F(A))$; free abelian group $F^{ab}(A)\cong\mathbb Z^{\oplus A}$.
- Presentation $(A\mid\mathcal R)$: $F(A)/R$, $R$ = smallest normal subgroup containing $\mathcal R$.
- Commutator $[g,h]=ghg^{-1}h^{-1}$ (Def. IV.3.6). **D&F uses $x^{-1}y^{-1}xy$**; same subgroup, translation noted on Problem 25.

## Load-bearing definitions and results (one-line paraphrases; proved unless noted)

Ch. I
- Def I.1.1 equivalence relation; Def I.1.2 quotient set $S/\!\sim$.
- §I.2.4 injective / surjective / bijective; Prop I.2.1 one-sided inverses; Example I.2.6 canonical projection is surjective.
- Thm I.2.7 canonical decomposition of a function (model well-definedness check).
- Def I.4.1 isomorphism; Def I.5.1 initial/final objects; Prop I.5.4 initial objects unique up to unique isomorphism.
- Claim I.5.5 universal property of the quotient set.
- §I.5.4 products; §I.5.5 coproducts (definitions by universal property).

Ch. II
- Def II.1.2 group; Prop II.1.6–1.8 uniqueness of identity/inverse, cancellation; Def II.1.9, Lemma II.1.10, Cor II.1.11 order; Def II.1.12 order of a group.
- Lemma II.2.2 addition on $\mathbb Z/n\mathbb Z$ well defined; §II.2.1 $S_3$ relations.
- Def II.3.1 homomorphism; Prop II.3.2 preserves $e$ and inverses; Prop II.3.4 $G\times H$ is the product in Grp; §II.3.5 / Ex II.3.3 $G\oplus H$ is also the coproduct in Ab (exercise).
- Prop II.4.1 $|\varphi(g)|$ divides $|g|$; Prop II.4.3 bijective homomorphism is an isomorphism; Def II.4.7 cyclic; Prop II.4.8 isomorphisms preserve orders (part 2 exercise).
- §II.5.2 universal property of $F(A)$; Prop II.5.2 existence (reduced words; associativity deferred to Ex II.5.4).
- §II.5.4 universal property of $F^{ab}(A)$; Claim II.5.4 $\mathbb Z^{\oplus n}$ is free abelian on $\{1..n\}$; Prop II.5.6 $F^{ab}(A)\cong\mathbb Z^{\oplus A}$.
- Def II.6.1 subgroup; Prop II.6.2 criterion; Lemma II.6.3 intersections; Lemma II.6.4 preimages; Def II.6.5 kernel (image is a subgroup: left to the reader); Prop II.6.6 universal property of the kernel; §II.6.3 generated subgroups; Prop II.6.9 subgroups of $\mathbb Z$; Prop II.6.11 subgroups of $\mathbb Z/n\mathbb Z$; Prop II.6.12 injective ⇔ trivial kernel ⇔ mono.
- Def II.7.1 normal; Lemma II.7.2 kernels normal; Prop II.7.3 compatible relations give quotient groups; Prop II.7.4 such relations come from a subgroup; Def II.7.5 cosets; Prop II.7.6 $\sim_L$ (proof = Ex II.7.8); Prop II.7.7–7.8 correspondences; Prop II.7.10 $\sim_L=\sim_R$ iff normal; Def II.7.11 $G/H$; **Thm II.7.12 universal property of the quotient**; §II.7.5 $\mathbb Z/n\mathbb Z$ as a quotient; §II.7.6 $\ker\pi=H$.
- Thm II.8.1 canonical decomposition; Cor II.8.2 first isomorphism theorem; Claim II.8.4 $(G_1\times G_2)/(H_1\times H_2)\cong G_1/H_1\times G_2/H_2$; Example II.8.5.
- §II.8.2 presentations (stated, with the $S_3$ example); Ex II.8.4 presentation of $D_{2n}$ (exercise).
- Prop II.8.9 subgroups of $G/H$; Prop II.8.10 third isomorphism theorem; Prop II.8.11 second isomorphism theorem.
- Def II.8.12 index; Lemma II.8.13; Cor II.8.14 Lagrange; Example II.8.15 $g^{|G|}=e$; Example II.8.16 prime order ⇒ cyclic.

Ch. IV
- Def IV.3.6 commutator, commutator subgroup; Lemma IV.3.7 $\varphi([g,h])=[\varphi g,\varphi h]$; Prop IV.3.8 $G\to G/[G,G]$ is initial among maps to commutative groups.

Facts used but not stated/numbered in the scoped text (stated in full where used, marked "standard" or "derived here"):
- normal closure exists (intersection of normal subgroups is normal; §II.8.2 footnote);
- Bézout: Aluffi Ex II.2.13; $m\mid a$, $n\mid a$, $\gcd(m,n)=1\Rightarrow mn\mid a$ (standard);
- homomorphisms out of $\mathbb Z$ are determined by the image of 1 (standard);
- $\det(AB)=\det A\det B$, invertible ⇔ $\det\ne0$ (standard linear algebra);
- index of $a\mathbb Z$ in $d\mathbb Z$ is $a/d$ (standard);
- **abelianization of a presentation** $(F(A)/R)^{ab}\cong\mathbb Z^{\oplus A}/\langle\epsilon(\mathcal R)\rangle$ — derived here (Problem 27, labelled invented).

## Problem list (29) and provenance

| # | Title | Source |
|---|---|---|
| 1 | Inversion and squaring | Aluffi Ex II.4.7 (= D&F 1.6.17–18) |
| 2 | Reduction maps $\mathbb Z/n\to\mathbb Z/m$ | Aluffi Ex II.4.1; (e) derived |
| 3 | $\mathbb Z/mn\cong\mathbb Z/m\times\mathbb Z/n$ | Aluffi Ex II.4.9, II.4.2 |
| 4 | Coproduct in Ab | Aluffi Ex II.3.3 |
| 5 | $C_2\times C_3$ not a coproduct in Grp | Aluffi Ex II.3.6 |
| 6 | Inner automorphisms | Aluffi Ex II.4.8; (e) derived |
| 7 | $j$ injective | Aluffi Ex II.5.3 |
| 8 | $F(\{x,y\})=\mathbb Z*\mathbb Z$ | Aluffi Ex II.5.6 |
| 9 | $F(A)$ non-commutative | D&F 6.3.2 |
| 10 | $\mathbb Z^{\oplus n}$ free abelian | Aluffi Claim II.5.4; D&F 6.3.11 |
| 11 | Rank via mod 2 | Aluffi Ex II.5.10, II.7.4 |
| 12 | Preimages, images, kernels | Aluffi Lemma II.6.4, Prop II.6.12; D&F 3.1.1, 1.6.13 |
| 13 | Left cosets; left vs right | Aluffi Ex II.7.8; D&F 3.2.12 |
| 14 | Lagrange consequences | D&F 3.2.8; Aluffi Ex II.8.13–14 |
| 15 | Index 2 ⇒ normal | Aluffi Ex II.8.2 |
| 16 | Subgroups of $S_3$ | Aluffi Ex II.7.1, II.7.2 |
| 17 | "Differ by an $n$-th power" | Aluffi Ex II.7.6; (e) derived |
| 18 | $G/Z(G)$ cyclic | D&F 3.1.36 |
| 19 | Quotients of products, diagonal | D&F 3.1.37–39 |
| 20 | Claim II.8.4; $G/(M\cap N)$ | Aluffi Claim II.8.4 (= D&F 3.3.4); D&F 3.3.7 |
| 21 | Third isomorphism theorem | Aluffi Prop II.8.10, Ex II.8.11 |
| 22 | Second isomorphism theorem | Aluffi Ex II.8.12, Prop II.8.11; (e) derived |
| 23 | $GL_n/SL_n$ | Aluffi Ex II.8.8 |
| 24 | $(x,y\mid x^2,y^3)=C_2*C_3$ | Aluffi Ex II.3.8 via II.8.7 |
| 25 | Commutator subgroup | Aluffi Ex II.7.11, Prop IV.3.8; D&F 3.1.41, 5.4.15 |
| 26 | $F(A)^{ab}\cong F^{ab}(A)$ | Aluffi Ex II.7.12 |
| 27 | Abelianization of a presentation | **invented** (generalizes Ex II.7.12) |
| 28 | Quotient of $\mathbb Z/4\times\mathbb Z/4$ | D&F 3.1.21 |
| 29 | Abelianizations of $S_3$, $D_{2n}$, $Q_8$, $(x,y\mid x^2y^{-3})$ | Aluffi §II.8.2, Ex II.8.4; D&F 6.3.7; (d) **invented** |

Sources in order of preference were respected: 21 problems from Aluffi's own exercises/proofs, 7 from D&F, 1 invented (+1 invented sub-part).

## Coverage map (result → problems that USE it)

| Result | Problems |
|---|---|
| Def II.1.2, Prop II.1.8 | 1, 5 |
| Def II.1.9 (order) | 3, 16, 28 |
| Lemma II.2.2, §II.2.3 | 2, 3 |
| Def II.3.1, Prop II.3.2 | 1, 4, 12, 25 |
| Prop II.3.4 (products) | 3, 5, 19, 20 |
| §II.3.5 / Ex II.3.3 (coproduct in Ab) | 4 |
| Prop II.4.3 | 3, 6 |
| Prop II.4.8 | 3, 28 |
| §II.5.2 $F(A)$ UP | 7, 8, 9, 24, 26, 27 |
| §II.5.4, Claim II.5.4, Prop II.5.6 | 10, 11, 26, 27 |
| Prop II.6.2 | 11, 12, 22 |
| Lemma II.6.3 | 14, 20 |
| Lemma II.6.4, image is a subgroup | 12, 17 |
| §II.6.3 generated subgroups | 25, 27 |
| Prop II.6.9 | 22 |
| Prop II.6.12 | 3, 12 |
| Def II.7.1, Lemma II.7.2 | 16, 18, 19, 21, 23, 24, 25, 27 |
| Prop II.7.3, II.7.4 | 11, 17 |
| Def II.7.5, Prop II.7.6 | 13 |
| Prop II.7.10 | 15 |
| Thm II.7.12 | 2, 11, 21, 24, 25, 26, 27 |
| Thm II.8.1 / Cor II.8.2 | 11, 19, 20, 21, 22, 23, 28, 29 |
| Claim II.8.4 | 20, 29 |
| §II.8.2 presentations | 24, 27, 29 |
| Prop II.8.9 | 21 |
| Prop II.8.10 | 21 |
| Prop II.8.11 | 22 |
| Cor II.8.14, Examples II.8.15–16 | 14, 16, 28, 29 |
| Claim I.5.5 | 2 |
| §I.5.4–5.5 products / coproducts | 3, 4, 5, 8, 20, 24 |
| Prop I.5.4 | 26 |
| Def IV.3.6, Lemma IV.3.7, Prop IV.3.8 | 25, 26, 27, 29 |

Uncovered (stated in the book, not used by any problem), with reason:
- Prop II.6.6 (universal property of the kernel): the sheet's emphasis is maps *out of* quotients; the kernel's property is the dual and is a one-line restriction of codomain.
- Prop II.1.13, II.1.14, Prop II.2.3, Cor II.2.5 (order formulas in cyclic groups): Bachelor-level arithmetic, used only implicitly (Problem 28(c)).
- Prop II.6.11 (subgroups of $\mathbb Z/n\mathbb Z$): appears only through Problem 21(f).
- Thm I.2.7 (canonical decomposition of functions): its group version Thm II.8.1 is used instead (Problem 28(e)).
- Prop II.7.7/7.8 (correspondences): mentioned in Problem 13's remark only.
