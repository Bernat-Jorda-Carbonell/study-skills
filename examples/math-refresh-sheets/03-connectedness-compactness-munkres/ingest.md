# Ingest — Munkres, *Topology* (2nd ed.), Chapter 3 "Connectedness and Compactness"

Primary source: Munkres, Ch. 3, §§23–29 (book pp. 147–186). Scope used: §23, §24, §25, §26, §27, §29
(§28 *Limit point compactness* is outside the requested scope and is not used).
Problem pool: Lee, *Introduction to Topological Manifolds* (1st ed., 2000), Ch. 4 (pp. 69–89).
Prerequisites cited from Munkres Ch. 2 (§§13–22) are listed at the end.

## Conventions (Munkres)

- **Neighbourhood of x** = an *open* set containing x (§17, p. 96: "We shall not follow" the other usage). Every "neighbourhood" on the sheet is open.
- Points of a product are written `x × y` (Munkres's notation); slices `x0 × Y`, `X × b`.
- **Compact** carries no Hausdorff assumption (§26). "Locally compact" is Munkres's weak definition (§29), no Hausdorff.
- A **path** may have any closed interval [a,b] as domain (§24).
- **Components / path components** are defined as equivalence classes (§25), not as maximal connected sets.
- **Imbedding** (Munkres's spelling, §18): f injective continuous with f : X → f(X) a homeomorphism.
- Munkres has **no result called "closed map lemma"**. That name, and the packaged statement (a) closed / (b) surjective ⇒ quotient / (c) injective ⇒ imbedding / (d) bijective ⇒ homeomorphism, is Lee's Lemma 4.25 (1st ed.). In Munkres: (d) = Thm 26.6; (a) = §26 Exercise 6; (b) = (a) + the §22 remark "surjective continuous closed ⇒ quotient"; (c) is not stated. Problem 16 rebuilds all four in Munkres's numbering.

## Load-bearing definitions and results

Status: P = proved in Munkres; S = stated, proof left to reader/"easy"; D = definition.

### §23 Connected spaces
- D: separation of X; X connected. (p. 148)
- S/P (unnumbered, p. 148): X connected ⇔ only clopen subsets are ∅ and X.
- Lemma 23.1 (P): for Y ⊂ X, a separation of Y = disjoint nonempty A, B with A ∪ B = Y, neither containing a limit point of the other.
- Lemma 23.2 (P): if C, D separate X and Y ⊂ X is connected, then Y ⊂ C or Y ⊂ D.
- Thm 23.3 (P): union of connected subspaces with a common point is connected.
- Thm 23.4 (P): A connected, A ⊂ B ⊂ Ā ⇒ B connected.
- Thm 23.5 (P): continuous image of a connected space is connected.
- Thm 23.6 (P): finite product of connected spaces is connected (proof uses: slices x × Y ≅ Y).

### §24 Connected subspaces of the real line
- D: linear continuum; convex subset.
- Thm 24.1 (P): linear continuum connected; intervals and rays in it connected (convex subsets connected).
- Cor 24.2 (P): ℝ, intervals and rays in ℝ are connected.
- Thm 24.3 (P) IVT: f : X → Y continuous, X connected, Y ordered; r between f(a), f(b) ⇒ r = f(c).
- D: path; path connected (p. 155).
- S (p. 155): path connected ⇒ connected (argued in text).
- S (Example 5, p. 156): continuous image of a path-connected space is path connected ("easy to show").
- Example 3 (P): balls in ℝⁿ path connected. Example 4: ℝⁿ − {0} path connected, n > 1. Example 5: Sⁿ⁻¹ path connected, n > 1.
- Example 6: ordered square connected, not path connected (uses uncountability, proved later).
- Example 7 (P): topologist's sine curve S̄ = S ∪ (0 × [−1,1]) connected, not path connected.

### §25 Components and local connectedness
- D: components (equivalence classes of "lie in a common connected subspace").
- Thm 25.1 (P): components are connected, disjoint, cover X; each nonempty connected subspace meets only one.
- D: path components. Reparametrisation, reverse path, pasting (via Thm 18.3) shown in text.
- Thm 25.2 (S, "proof similar"): path components are path connected, disjoint, cover X; each nonempty path-connected subspace meets only one.
- S (p. 160): components are closed; finitely many components ⇒ each open. Path components need be neither.
- D: locally connected; locally path connected.
- Thm 25.3 (P): locally connected ⇔ components of open sets are open.
- Thm 25.4 (S): locally path connected ⇔ path components of open sets are open.
- Thm 25.5 (P): each path component lies in a component; if X locally path connected, components = path components.

### §26 Compact spaces
- D: covering, open covering; compact.
- Lemma 26.1 (P): Y ⊂ X compact ⇔ every covering of Y by sets open in X has a finite subcollection covering Y.
- Thm 26.2 (P): closed subspace of compact is compact.
- Thm 26.3 (P): compact subspace of Hausdorff is closed.
- Lemma 26.4 (P): Y compact in Hausdorff X, x0 ∉ Y ⇒ disjoint open U ∋ x0, V ⊃ Y.
- Thm 26.5 (P): continuous image of compact is compact.
- Thm 26.6 (P): bijective continuous f : X → Y, X compact, Y Hausdorff ⇒ homeomorphism. (Proof shows f closed.)
- Thm 26.7 (P): finite product of compact spaces is compact.
- Lemma 26.8 (P) tube lemma: Y compact, N open ⊃ x0 × Y ⇒ N ⊃ W × Y, W a neighbourhood of x0.
- Example 7: tube lemma fails for Y = ℝ.
- D: finite intersection property.
- Thm 26.9 (P): X compact ⇔ every collection of closed sets with FIP has nonempty intersection. Special case (S): nested sequence of nonempty closed sets.

### §27 Compact subspaces of the real line
- Thm 27.1 (P): ordered set with l.u.b. property ⇒ closed intervals compact.
- Cor 27.2 (P): closed intervals in ℝ compact.
- Thm 27.3 (P): A ⊂ ℝⁿ compact ⇔ closed and bounded (euclidean d or square metric ρ).
- Example 1: S^{n−1}, closed unit ball compact.
- Thm 27.4 (P) extreme value theorem (Y ordered).
- D + S: d(x, A) = inf{d(x,a)}; |d(x,A) − d(y,A)| ≤ d(x,y), so continuous (p. 175).
- D: diameter.
- Lemma 27.5 (P) Lebesgue number lemma.
- D: uniformly continuous. Thm 27.6 (P) uniform continuity theorem.
- D: isolated point. Thm 27.7 (P): nonempty compact Hausdorff without isolated points is uncountable. Cor 27.8.

### §29 Local compactness
- D: locally compact at x / locally compact.
- Examples 1–3: ℝ, ℝⁿ locally compact; ℝ^ω not; ordered sets with l.u.b. property locally compact.
- Thm 29.1 (P): X locally compact Hausdorff ⇔ ∃ Y compact Hausdorff, X subspace, Y − X one point; Y unique up to homeomorphism fixing X. Construction: open sets of X ∪ {∞} = open sets of X and Y − C, C compact in X.
- D: compactification; one-point compactification.
- Thm 29.2 (P): X Hausdorff: locally compact ⇔ every neighbourhood U of x contains a neighbourhood V with V̄ compact, V̄ ⊂ U.
- Cor 29.3 (P): closed or open subspace of locally compact Hausdorff is locally compact.
- Cor 29.4 (P): X ≅ open subspace of compact Hausdorff ⇔ X locally compact Hausdorff.

### Prerequisites from Munkres Ch. 2 used on the sheet
Lemma 13.2, lower limit topology ℝ_ℓ (§13); Lemma 16.2 (open in open is open); Thm 17.5 (closure via neighbourhoods / basis elements); Thm 17.6 (Ā = A ∪ A′); Thm 17.11 (subspaces and products of Hausdorff are Hausdorff); Bd A := Ā ∩ cl(X − A) (§17 Exercise 19); Thm 18.1 (equivalent forms of continuity); Thm 18.2 (rules for continuous functions); Thm 18.3 (pasting lemma); Thm 18.4 (maps into products); Lemma 20.2 (comparing metric topologies); Thm 20.1 (standard bounded metric); metric topologies are Hausdorff (§21, unnumbered); Thm 21.3 (continuous ⇒ preserves convergent sequences); Thm 21.5 (f ± g, fg, f/g continuous); quotient map, saturated sets, "surjective continuous open or closed ⇒ quotient" (§22, unnumbered); Thm 22.2; Cor 22.3.

### Lee (pool), cited only where a problem was taken from it
Lemma 4.25 (Closed Map Lemma); Lemma 4.21 (Lebesgue Number Lemma, proof by finitely many half-radius balls); Exercise 4.4 (nested closed sets); Problem 4-5 (topologist's sine curve); Problem 4-8 (norms on finite-dimensional V); Problem 4-12 (stereographic projection and one-point compactification); in-text application of Lemma 4.25 to I × I → T² (p. 79).

## Coverage map (result → problems that USE it)

| Result | Problems |
|---|---|
| def connected / clopen criterion | 1, 6, 12 |
| Lemma 23.1 | 3 |
| Lemma 23.2 | 5 |
| Thm 23.3 | 2, 4 |
| Thm 23.4 | 9 |
| Thm 23.5 | 4, 6, 9, 12 |
| Thm 23.6 (slice homeomorphism from its proof) | 4 |
| Thm 24.1 / Cor 24.2 | 1, 6, 9, 12 |
| Thm 24.3 (IVT) | 7, 10 |
| path / path connected ⇒ connected | 7, 8, 9 |
| image of path connected | 8, 9 |
| Example 3 (balls path connected) | 11 |
| Example 5 (S¹ path connected) | 7 |
| Thm 25.1 | 10 |
| Thm 25.2 | 10 |
| Thm 25.5 | 11, 12 |
| Lemma 26.1 | 13, 15 |
| Thm 26.2 | 16 |
| Thm 26.3 | 16, 20, 24, 25 |
| Lemma 26.4 | 15 |
| Thm 26.5 | 16, 25 |
| Thm 26.6 | 14, 16, 25 |
| Thm 26.7 | 17 |
| Lemma 26.8 (tube) | 18 |
| Thm 26.9 | 13 |
| Cor 27.2 | 17, 22 |
| Thm 27.3 | 16, 20, 23 |
| Thm 27.4 (EVT) | 21, 23 |
| d(x,A) continuous | 21 |
| Lemma 27.5 | 22 |
| Thm 27.6 | 22 |
| Thm 29.1 (construction + Hausdorffness) | 25 |
| Cor 29.3 | 24 |
| quotient map / §22 remark / Cor 22.3 | 5, 16, 17 |

### Not used by any problem (deliberately)
- Thm 25.3, Thm 25.4 (local connectedness criteria): Thm 25.5 is the one the "connected vs path connected" emphasis needs; 25.3/25.4 are stated in Problem 11's block only as context — not used.
- Thm 27.1 in its ordered-set generality (only its corollary 27.2 is used); Thm 27.7, Cor 27.8 (uncountability) — outside the listed scope.
- Thm 29.2 is used only through Cor 29.3 (Problem 24).
- Examples 6 (ordered square) — needs order-topology machinery not in scope.
- §28 (limit point / sequential compactness) — outside the requested scope.
