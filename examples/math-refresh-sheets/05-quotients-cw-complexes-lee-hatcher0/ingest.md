# Ingest — Unit 05: quotients, adjunction spaces, CW complexes, homotopy (Lee 2nd ed + Hatcher Ch 0)

**Primary source:** J. M. Lee, *Introduction to Topological Manifolds*, 2nd ed. (GTM 202, Springer 2011).
File: `../../Introduction to Topological Manifolds-- Lee.pdf` (book page = PDF page − 17).
Extract in `source/lee2-ch3-4-5-7.pdf` (Ch 3, Ch 4, Ch 5, Ch 7).

**Problem pool:** A. Hatcher, *Algebraic Topology* (file `../../AT+.pdf`), Chapter 0, pp. 1–20.
Extract in `source/hatcher-ch0.pdf`.

Note: the folder also contains Lee's **1st edition** (`Introduction to Topological Manifolds -- Lee J_M.pdf`, scanned, 2000). Its numbering is
different, and it has no CW-complex chapter and no adjunction spaces. Everything below uses the **2nd edition**.

**Scope read in full:** Lee Ch 3 (Subspaces, Products, Disjoint unions, Quotient spaces, Adjunction spaces; group actions only skimmed);
Lee Ch 4 compactness section from Lemma 4.50 to Thm 4.57, and Local Compactness (Prop 4.63–Lemma 4.72); Lee Ch 5 sections
"Cell Complexes and CW Complexes" and "Topological Properties of CW Complexes" + Problems; Lee Ch 7 sections "Homotopy" and
"Homotopy Equivalence" (incl. mapping cylinder, Prop 7.46) + Problems; Hatcher Ch 0 entire, with exercises.

**Deliberately out of scope** (part of the chapters, but outside what was asked): Lee Thm 3.79 / Prop 3.81 (attaching manifolds along
boundaries), topological groups and group actions (3.82 ff.), Prop 3.56 (second countability of quotients), Thm 5.22 (CW complexes are paracompact),
the classification of 1-manifolds, simplicial complexes (Lee Ch 5, second half), fundamental-group material in Ch 7; Hatcher's join, smash
product and reduced suspension (no problem built on them), the "house with two rooms", and Prop 0.19 (whose proof Hatcher gives in full; it is too
long for an EASY sheet).

## Conventions (primary = Lee 2nd ed.) and translation table

| Notion | Lee 2nd ed. | Hatcher Ch 0 | Used on the sheet |
|---|---|---|---|
| closed unit ball | $\bar B^n$ | $D^n$ | $\bar B^n$ |
| neighbourhood | **open** set containing the point (p. 20) | not fixed | open |
| quotient map | surjective + $U$ open ⇔ $q^{-1}(U)$ open | same | Lee |
| cone | $CX=(X\times I)/(X\times\{0\})$ (Ex 3.53) | same | Lee |
| suspension | **not defined** | $SX$: $X\times I$ with $X\times\{0\}$ and $X\times\{1\}$ collapsed to two separate points (p. 8) | Hatcher's, restated as a quotient by a partition in Lee's style |
| wedge | Ex 3.54: quotient of $\coprod X_\alpha$ collapsing base points | same (p. 10) | Lee |
| adjunction space | $X\cup_f Y=(X\amalg Y)/\sim$, $A\subseteq Y$ **closed**, $f:A\to X$ (p. 73) | $X_0\sqcup_f X_1$, $A\subseteq X_1$ (no closedness required in the definition) | Lee (closedness assumed) |
| mapping cylinder | $Z_f=Y\cup_\varphi(X\times I)$, $\varphi(x,0)=f(x)$: **bottom $X\times\{0\}$ glued to $Y$** (p. 206) | $M_f$: **$(x,1)\sim f(x)$**, top glued (p. 2) | Lee's $Z_f$ |
| homotopy | $H:X\times I\to Y$ continuous, $H(\cdot,0)=f$, $H(\cdot,1)=g$ | family $f_t$ with $(x,t)\mapsto f_t(x)$ continuous | Lee |
| rel $A$ | stationary on $A$ (p. 187) | "rel $A$" (p. 3) | same |
| **deformation retraction** | retraction $r$ with $\iota_A\circ r\simeq \mathrm{Id}_X$ (no condition on $A$ during the homotopy) | homotopy $f_t$ from $\mathrm{Id}$ to a retraction, **$f_t|_A=\mathrm{Id}$ for all $t$** | Lee's word; **Hatcher's "deformation retraction" = Lee's "strong deformation retraction"** |
| strong deformation retraction | $\mathrm{Id}_X\simeq\iota_A\circ r$ rel $A$ (p. 200) | (= Hatcher's deformation retraction) | Lee |
| "deformation retraction in the weak sense" | — | Hatcher Ex 4: $f_0=\mathrm{Id}$, $f_1(X)\subseteq A$, $f_t(A)\subseteq A$ | stated explicitly where used |
| CW complex | cell decomposition + Hausdorff + (C) + (W) (pp. 130–132) | built inductively by attaching cells, weak topology (p. 5) | Lee; Lee Thm 5.20 links the two |
| characteristic map | $\Phi:D\to X$, $D$ any closed $n$-cell, homeo $\mathrm{Int}\,D\to e$, $\partial D\to$ lower cells | $\Phi_\alpha:D^n_\alpha\to X$ | Lee |
| HEP | **not in Lee** | Hatcher p. 14 | Hatcher's, translated |

## Load-bearing definitions and results (source numbering)

### Lee Ch 2–3 (point-set prerequisites used)
- **Prop 2.19** (local criterion) — $f$ continuous iff every point has a neighbourhood on which $f$ is continuous. [proved]
- **Lemma 3.23** (gluing lemma) — open cover, or **finite closed** cover, $f_i$ continuous agreeing on overlaps ⇒ unique continuous $f$. [proved]
- **Thm 3.27** — map into a finite product is continuous iff components are. [proved]
- **Prop 3.31 / 3.33** — product of Hausdorff/compact…; product of continuous maps is continuous. [proved/exercise]
- **Thm 3.41** — map out of $\coprod X_\alpha$ is continuous iff each restriction is. [Problem 3-10]
- **Prop 3.42(a),(b)** — closed sets of $\coprod$ = those meeting every $X_\alpha$ in a closed set; injections are embeddings, open and closed. [exercise]
- **Ex 3.45** — $X\times Y$ with $Y$ discrete equals $\coprod_{y}X$. [exercise]

### Lee Ch 3, Quotients
- **Def** quotient topology / quotient map (p. 65); **Ex 3.46** (it is a topology).
- **Ex 3.47** $I/(0\sim1)$; **Ex 3.50** $\mathbb R/(x\sim y\iff x-y\in\mathbb Z)$; **Ex 3.51** $\mathbb P^n$; **Ex 3.52** $X/A$ (collapse); **Ex 3.53** cone $CX$; **Ex 3.54** wedge sum.
- **Ex 3.55** — wedge of Hausdorff spaces is Hausdorff. [exercise]
- **Prop 3.57 / Cor 3.58** — open quotient map: $Y$ Hausdorff iff $R=\{(x_1,x_2):q(x_1)=q(x_2)\}$ closed. [proved]
- **Def** fiber, saturated (p. 69); **Ex 3.59** — four equivalent forms of "saturated". [exercise]
- **Prop 3.60** — continuous surjection is a quotient map iff saturated open ↦ open (or saturated closed ↦ closed). [Ex 3.61]
- **Prop 3.62** (a) composition, (b) injective quotient map is homeo, (c) closed sets, (d) restriction to saturated open/closed subset, (e) disjoint union of quotient maps. [Ex 3.63]
- **Ex 3.64–3.66** — $x\mapsto x/|x|$ is quotient; $X\cong X^*\subseteq CX$; $\omega:I\to S^1$ quotient, $\omega|_{[0,1)}$ not. [shown]
- **Prop 3.67 / 3.69** — continuous + open-or-closed + surjective ⇒ quotient; + injective ⇒ embedding; + bijective ⇒ homeo. [proved]
- **Thm 3.70** (characteristic property), **Thm 3.71** (uniqueness of quotient topology) [Ex 3.72], **Thm 3.73** (passing to the quotient), **Thm 3.75** (uniqueness of quotient spaces), **Ex 3.76**. [proved]
- **Def** adjunction space (p. 73); **Prop 3.77** (a) $q|_X$ closed embedding, (b) $q|_{Y\smallsetminus A}$ open embedding, (c) disjoint union. [proved]
- **Ex 3.78** (a) wedge as adjunction; (b) $\bar B^2\cup_f\bar B^2\cong S^2$ ("as you can check"). [left to reader]
- **Problems 3-11, 3-12(d), 3-13, 3-16, 3-18.**

### Lee Ch 4
- **Thm 4.32** (continuous image of compact is compact); **Lemma 4.34** (disjoint compacts in Hausdorff separated); **Prop 4.36**(a),(b),(d),(e).
- **Lemma 4.50** (closed map lemma) — compact → Hausdorff continuous: closed; surjective ⇒ quotient; injective ⇒ embedding; bijective ⇒ homeo. [proved]
- **Ex 4.51–4.56** — $I/\sim\cong S^1$, torus, $\mathbb P^n\cong S^n/\pm$, $\bar B^n/S^{n-1}\cong S^n$ via $q(x)=(2\sqrt{1-|x|^2}\,x,\,2|x|^2-1)$, $CS^n\cong\bar B^{n+1}$ via $(x,s)\mapsto sx$. [sketched; details left]
- **Thm 4.57** — $X$ compact Hausdorff, $q$ quotient: $Y$ Hausdorff ⇔ $q$ closed ⇔ $R$ closed. [proved]
- **Def** locally compact, precompact (p. 104); **Prop 4.63**; **Lemma 4.65** (shrinking).
- **Lemma 4.72** — $q$ quotient, $K$ locally compact Hausdorff ⇒ $q\times\mathrm{Id}_K$ quotient. [proved; "technical"]

### Lee Ch 5
- **Def** open/closed $n$-cell; **Prop 5.1** (compact convex body with interior is a closed cell, boundary ↦ sphere). [proved]
- **Def** attaching $n$-cells (adjunction with $\coprod D_\alpha$); **Def** cell decomposition, characteristic map, cell complex (Hausdorff), finite, locally finite.
- **Def** coherent topology; **Prop 5.2** (a) continuity tested on the pieces, (b) $\coprod B\to X$ quotient. [Ex 5.3]
- **Def** CW complex: (C) closure-finite, (W) coherent with closed cells. **Prop 5.4** (locally finite ⇒ CW). [proved]
- **Prop 5.5** — in an $n$-dimensional CW complex each $n$-cell is open. [proved]
- **Def** subcomplex, skeleton; **Thm 5.6** (subcomplex closed, CW); **Prop 5.7** (coherent with skeleta) [Problem 5-8].
- **Ex 5.8** (a)–(f): discrete, bouquets, graphs, $S^n$ with two cells in each dimension, $S^n=e^0\cup e^n$ via Ex 4.55's map, $\mathbb R$.
- **Ex 5.9** (fails (W)), **Ex 5.10** (fails (C)).
- **Thm 5.11** (connectivity), **Lemma 5.12, 5.13**, **Thm 5.14**, **Cor 5.15**, **Prop 5.16**.
- **Lemma 5.17** ($\coprod D_\alpha\to X$ quotient), **Prop 5.18** ($X^n$ obtained from $X^{n-1}$ by attaching $n$-cells), **Ex 5.19**, **Thm 5.20** (CW construction), **Ex 5.21** ($S^\infty$).
- **Problems 5-5, 5-6, 5-7, 5-8, 5-12, 5-13.**

### Lee Ch 7
- **Def** homotopy (7.1), null-homotopic; **Prop 7.1** (equivalence relation, via gluing lemma); **Prop 7.2** (composition); **Ex 7.4** straight-line homotopy; **Def** rel $A$; **Ex 7.6**.
- **Def** retraction (p. 195); **Def** homotopy inverse/equivalence; **Prop 7.35**; **Def** deformation retraction / strong deformation retraction and the unwound conditions (7.3); **Prop 7.37** ($S^{n-1}$ strong d.r. of $\mathbb R^n\smallsetminus0$); **Ex 7.41/7.42** contractible.
- **Def** mapping cylinder $Z_f$; **Prop 7.46** — $\tilde Y$ strong d.r. of $Z_f$; if $f$ homotopy equivalence, $\tilde X$ d.r. of $Z_f$ (continuity of $H_2,H_3$ "left to the reader"). [partly proved]
- **Problems 7-10, 7-12, 7-13.**

### Hatcher Ch 0
- **p. 2–3** deformation retraction (= Lee strong), homotopy, rel $A$, homotopy equivalence; mapping cylinder $M_f$ (top glued).
- **p. 5–7** cell complex (inductive), characteristic maps, subcomplex, CW pair; **Ex 0.3** $S^n=e^0\cup e^n$, $D^n/\partial D^n$; **Ex 0.4** $\mathbb{RP}^n$.
- **p. 8–10** operations: products, quotients $X/A$, **suspension** $SX$ ($SS^n=S^{n+1}$ asserted), cone, join, wedge, "$X^n/X^{n-1}$ is a wedge of $n$-spheres", smash.
- **p. 11–14** collapsing contractible subcomplexes; attaching spaces $X_0\sqcup_fX_1$; mapping cone; Ex 0.7–0.14.
- **p. 14** HEP; **(X,A) has HEP iff $X\times\{0\}\cup A\times I$ is a retract of $X\times I$** (proved for $A$ closed).
- **Ex 0.15**; **Prop 0.16** ((X,A) CW pair ⇒ $X\times\{0\}\cup A\times I$ d.r. of $X\times I$; radial projection from $(0,2)$); **Prop 0.17** (HEP + $A$ contractible ⇒ $X\to X/A$ homotopy equivalence); **Prop 0.18** (homotopic attaching maps); **Prop 0.19, Cor 0.20, 0.21**.
- **Exercises 1–29** (used: 2, 4, 9, and the facts behind 26).

## Problem → result coverage map (29 problems)

| # | Title | Source | Results *used* |
|---|---|---|---|
| 1 | Saturated sets | Lee Ex 3.59 | Def saturated |
| 2 | Quotient maps via saturated sets | Lee Ex 3.61 (Prop 3.60) | Prop 3.60, Ex 3.59 |
| 3 | Properties of quotient maps | Lee Ex 3.63 (Prop 3.62 a,b,d) | Prop 3.62 |
| 4 | Saturation hypothesis is needed | Lee Prob 3-11 | Prop 3.62(d), Ex 3.66 |
| 5 | Right inverses; a quotient map with none | Lee Prob 3-13(b),(c) | Thm 3.70, Prop 3.62, Lemma 4.50 |
| 6 | Closed map lemma; $I/(0\sim1)\cong S^1$ | Lee Lemma 4.50, Ex 4.51/3.76 | Prop 4.36, Thm 4.32, Prop 3.69, Thm 3.75 |
| 7 | $\mathbb R/\mathbb Z\cong S^1$ | Lee Ex 3.50 (claim) | Lemma 4.50, Thm 3.75 |
| 8 | $\bar B^n/S^{n-1}\cong S^n$ | Lee Ex 4.55, Hatcher Ex 0.3 | Lemma 4.50, Thm 3.75 |
| 9 | $CS^n\cong\bar B^{n+1}$ | Lee Ex 4.56, 3.65 | Lemma 4.50, Prop 4.36(d),(e), Thm 3.75 |
| 10 | $SS^n\cong S^{n+1}$ | Hatcher p. 8 (claim), translated | Lemma 4.50, Thm 3.75 |
| 11 | Wedges of Hausdorff spaces | Lee Ex 3.55 | Prop 3.60/3.62(c), Thm 3.41 |
| 12 | $S^1\vee S^1\cong$ figure eight | Lee Ex 3.54 (claim) | Lemma 4.50, Prop 3.62(a), Thm 3.75 |
| 13 | $\mathbb R/\mathbb Z_{\text{coll}}\cong\bigvee_{\mathbb Z}S^1$ | Lee Prob 3-18(a) | Prop 3.62(a),(e), Prop 3.60, Thm 3.75 |
| 14 | $X/A$ Hausdorff; $(A\cup_\varphi D)/A\cong S^n$ | Hatcher p. 10 claim, specialised (derived here) | Thm 4.57, Lemma 4.50, Prop 3.77 |
| 15 | Properties of adjunction spaces; wedge as adjunction | Lee Prop 3.77(a),(c), Ex 3.78(a) | Prop 3.42, 3.69, Thm 3.75 |
| 16 | $\bar B^2\cup_{\mathrm{incl}}\bar B^2\cong S^2$ | Lee Ex 3.78(b) | Lemma 4.50, Thm 3.75 |
| 17 | Coherent topologies | Lee Ex 5.3 (Prop 5.2), Prob 5-7 | Def coherent, Prop 3.60, Thm 3.41 |
| 18 | A decomposition failing (W) | Lee Ex 5.9 | Def (W), Lemma 5.13 idea |
| 19 | $S^n=e^0\cup e^n$ is a CW decomposition | Lee Ex 5.8(e), Hatcher Ex 0.3 | Prob 8, Prop 3.62(b),(d), Prop 5.4 |
| 20 | Top-dimensional cells are open | Lee Prop 5.5 (proof recast) | Lemma 4.50, Prop 3.62, (C),(W) |
| 21 | Cell structure on $\mathbb P^n$ | Lee Prob 5-12, Hatcher Ex 0.4 | Ex 4.54, Prop 3.62(d), Thm 3.73 |
| 22 | $\mathbb R^n\smallsetminus0\to S^{n-1}$; conventions | Hatcher Ex 2, Lee Prop 7.37 | Def strong d.r., Thm 3.27 |
| 23 | Weak-sense deformation retractions; retracts of contractible spaces | Hatcher Ex 4, Ex 9 | Def homotopy equivalence, Prop 7.2 |
| 24 | Mapping cylinder retracts onto its base | Lee Prop 7.46 ($H_1$) | **Lemma 4.72**, Thm 3.73, Ex 3.45 / product–coproduct |
| 25 | The other two homotopies on $Z_f$ | Lee Prop 7.46 ($H_2,H_3$, left to reader) | **Lemma 4.72**, Thm 3.73 |
| 26 | Radial retraction $\bar B^n\times I\to \bar B^n\times0\cup S^{n-1}\times I$ | Hatcher Prop 0.16 (proof) | Lemma 3.23 (closed), Ex 7.4 |
| 27 | HEP ⇔ retract | Hatcher p. 14 | Lemma 3.23, Prob 26 |
| 28 | Collapsing a contractible subspace | Hatcher Prop 0.17 | **Lemma 4.72**, Thm 3.73, HEP |
| 29 | Homotopic attaching maps | Lee Prob 7-13 / Hatcher Prop 0.18 | **Lemma 4.72**, Prob 26, Lemma 3.23, Thm 3.73 |

**Uncovered load-bearing results (and why):** Prop 3.57/Cor 3.58 (open quotient maps and Hausdorffness: Thm 4.57 is used instead,
in Problem 14); Thm 5.6, Prop 5.7, Thm 5.11, Lemma 5.12–Cor 5.15, Prop 5.16 (CW topology beyond the basics; these would be a second CW sheet,
and the user's emphasis is on quotients and homotopies); Lemma 5.17, Prop 5.18, Thm 5.20 (stated in Problem 19/20 blocks where useful but not
exercised: their proofs are long); Hatcher Prop 0.16 in full generality (only the one-cell step, Problem 26), Prop 0.19, Cor 0.20, 0.21
(long; Cor 0.21's content in Lee's conventions is Prop 7.46, Problems 24–25); Thm 3.71 (uniqueness of the quotient topology) appears only
inside Problem 5's Before-you-start block.
