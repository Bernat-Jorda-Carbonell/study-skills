# Ingest — Sagave, *Algebraic Topology* lecture notes (2023), Lectures 7–11

Primary source: `at-lecturenotes-2023.pdf`, Lectures 7–11, notes pages 43–73 (PDF pages 44–74).
Problem pools: (1) the course's own 2017 exercise sheets
(https://www.math.ru.nl/~sagave/teaching/17-18_algtop/2017-alg-top-exercises.pdf, read through a web tool which gives
paraphrased statements only; the PDF could not be downloaded here), (2) Hatcher, *Algebraic Topology* (`AT+.pdf`),
(3) Lee, *Introduction to Topological Manifolds*, 2nd ed. (`Introduction to Topological Manifolds-- Lee.pdf`).

**Numbering warning.** The notes cite exercise numbers from the *2023* sheets (e.g. "Exercise 6.1", "Exercise 12.5").
These do **not** match the 2017 sheets: the notes' Exercise 6.1 (tube-type lemma) corresponds to 2017 Ex 7.1(ii); the notes'
Exercise 12.5 (Lebesgue) corresponds to 2017 Ex 6.1; the notes' Exercise 7.2 (RP^n) corresponds to 2017 Ex 7.4;
the notes' Exercise 6.3 (neighbourhood retraction) corresponds to 2017 Ex 7.3. The sheet cites 2017 numbers.

## Conventions of the notes (used throughout the sheet)

- `A` abelian group; `H_n(X)=H_n(X;Z)`; `A[M]` = A-linearization (Def 1.10), formal finite sums.
- `Δ^n = {(t_0,…,t_n) ∈ R^{n+1} : t_i ≥ 0, Σ t_i = 1}` (Def 1.11); faces `δ_i` omit vertex `e_i` (Def 1.12);
  `∂ = Σ_{i=0}^n (−1)^i d_i`, `d_i σ = σ∘δ_i` (Def 2.4).
- Chain homotopy (Def 5.11): `P` from `f_0` to `f_1` means `∂P + P∂ = f_1 − f_0`.
  **Sign clash in Lecture 7:** Prop 7.1 / Lemma 7.3 / Thm 7.6 call `D` "a chain homotopy from id to u" but compute
  `∂D + D∂ = id − u`, i.e. by Def 5.11 `D` is a chain homotopy from `u` to `id`. Harmless (the relation is symmetric) but
  flagged in Problem 4.
- Typo in the notes: the affine simplex `(v_0,…,v_n)` is written `{t_1 v_0 + ⋯ + t_n v_n | …}`; it should be
  `{t_0 v_0 + ⋯ + t_n v_n | t_i ≥ 0, Σ t_i = 1}`. The sheet uses the corrected version.
- `D^n = {x ∈ R^n : ‖x‖ ≤ 1}`, `∂D^n = S^{n−1}`, `D̊^n = {‖x‖ < 1}` (Lecture 8). (Lecture 4 used `D^m` for a hemisphere of
  `S^m`; Lectures 8–11 use the unit disk.) `D^0` is a point, `∂D^0 = ∅`, `D̊^0 = D^0`.
- **Compact = quasi-compact + Hausdorff** (Def 8.1). This differs from Hatcher/Lee/Munkres; every problem from a pool book
  is translated to this convention.
- Locally compact (Def 8.12): every neighbourhood of every point contains a compact neighbourhood. (Lee's definition is
  weaker; translated where used.)
- Relative CW complex `(X,A)`: `A = X_{−1} ⊆ X_0 ⊆ ⋯` (Def 9.4); absolute = relative to `∅`. Collapsing `∅`:
  `L/∅ = L ⊔ {*}` (Remark 11.5).
- Cellular chains `C̃_n(X;A) = H_n(X_n, X_{n−1}; A)`, differential = connecting map of the triple (Def 10.3).
- Degree (Def 6.6) via `H̃_m(S^m)`; Thm 11.4 computes cellular differentials only **up to a global sign per degree**
  (Remark 11.6), and only for coefficients `Z`.

## Load-bearing definitions and results

Status: **P** = proved in the notes, **S** = stated without (full) proof / left to the reader / proof sketched,
**E** = deferred to an exercise sheet.

### Lecture 7 — small simplices

| # | Statement (one line) | Status |
|---|---|---|
| affine simplex, barycenter | `(v_0,…,v_n) = conv(v_i)`; barycenter `b = Σ v_i/(n+1)` | def |
| `β_n` | barycentric subdivision: `β_0(v_0)={v_0}`, `β_n(v) = {(w_0,…,w_{n−1},b) : (w) ∈ β_{n−1}(∂v)}` | def |
| `σ_{(w_0,…,w_n)}` | `σ(t_0w_0+⋯+t_nw_n)`, "restriction of σ to (w)" | def |
| Prop 7.1 | natural chain map `u` and `D` with `∂D+D∂ = id−u`; (ii) `u(aσ)=Σ_{β_m(Δ^m)} ± a σ_{(w)}`; (iii) `u`, `D` preserve O-smallness | P (from 7.3) |
| Def 7.2 | affine singular simplex `(w_0,…,w_m) : Δ^m → Δ^n`; subcomplex `C'(Δ^n;A)` | def |
| (7.1) | `β(a(w_0..w_m)) = a(w_0..w_m,b)` satisfies `∂β = β∂ + (−1)^{m+1} id` | P for `m ≥ 1`; **false in degree 0** (correct: `∂β(x) = −x + ε(x)(b)`); harmless because only applied to boundaries — Problem 1 |
| Lemma 7.3 | `u`, `D` on `C'(Δ^n)`, defined by (7.2) | P |
| Lemma 7.4 | simplices of `β_n(v)` have diameter `≤ n/(n+1)·diam(v)` | P (uses "diameter of a simplex = max vertex distance", S) |
| Lemma 7.5 | for each chain `c` some `u^k(c)` is O-small | P (uses Lebesgue = E; the notes' choice `(n/(n+1))^{k} ≤ ε` omits `diam Δ^n = √2` and needs `<`) |
| Thm 7.6 | `C^O(X;A) → C(X;A)` is a homology isomorphism (= Thm 6.17) | P |
| Lebesgue | compact metric space, open cover ⇒ Lebesgue number | E (2017 Ex 6.1) |

### Lecture 8 — cell attachments

| # | Statement | Status |
|---|---|---|
| Def 8.1 + (i)–(iii) | quasi-compact / compact; compact ⊆ Hausdorff is closed; closed ⊆ compact is compact; continuous bijection quasi-compact → Hausdorff is a homeomorphism | recalled |
| Def 8.2 | pushout `X ∪_A B = X⊔B/∼`; universal property | S (universal property stated) |
| Def 8.3, 8.4, 8.6 | pushout square; attaching an `n`-cell / `J`-indexed `n`-cells | def |
| Ex 8.5 | (i) `S^n ≅ D^n/∂D^n`; (ii) `f = id` gives `D^n`; (iii) constant `f` gives `S^{n−1}∨S^n` | S |
| Ex 8.7 | `S^n` from `S^{n−1}` by two `n`-cells | S |
| Prop 8.8 | `−×[0,1]` preserves pushouts | P |
| Cor 8.9, Ex 8.10 | compatible homotopies glue; homotopies constant on `A` descend to `X/A` | P |
| Def 8.11, 8.12, Ex 8.13 | quotient map; locally compact; `R^n`, `[0,1]` locally compact | def |
| Prop 8.14 | quotient map × locally compact = quotient map | P (uses notes' Ex 6.1 = 2017 Ex 7.1(ii)) |
| Lemma 8.15 | `X → p(X)` homeo onto closed subset; `J×D̊^n → p(J×D̊^n)` homeo onto open subset | P |
| Lemma 8.16 | `p` of saturated open (closed) is open (closed) | P |
| Cor 8.17 | `p(X ∪ ⋃ V_j)` open for open `V_j ⊇ {j}×∂D^n` | P |
| Lemma 8.18 | Hawaiian earring `≇ D^0 ∪_{N×∂D^1} N×D^1` | S (sketch) |

### Lecture 9 — CW complexes

| # | Statement | Status |
|---|---|---|
| Lemma 9.1 | `X` Hausdorff ⇒ `X ∪ J×D^n` Hausdorff | P (uses notes' Ex 6.3 = 2017 Ex 7.3) |
| Cor 9.2 | `X` compact, `J` finite ⇒ attachment compact | P |
| Lemma 9.3 | compact `K` meets finitely many open `n`-cells | P |
| Def 9.4 | relative CW complex; characteristic maps | def |
| Cor 9.5 | `f` continuous iff all `f|X_n` continuous | P |
| skeleton, finite, finite-dim; Ex 9.6 | `S^n`, circle with `k` vertices, cube, tetrahedron, `RP^n` | S |
| Def 9.7 | Euler characteristic of a finite CW complex | def |
| Lemma 9.8 | finite `(X,A)` with `A` compact ⇒ `X` compact | P |
| Lemma 9.9 | `A` Hausdorff ⇒ `X` Hausdorff | P |
| Def 9.10 | subcomplex | def |
| Lemma 9.11, 9.12, Thm 9.13 | compact subsets lie in a finite skeleton and in a finite subcomplex | P |
| Cor 9.14 | closure of a cell lies in a finite subcomplex; `χ_j(D^n) = closure(χ_j(D̊^n))` | P / "easy to show" (S) |

### Lecture 10 — cellular homology

| # | Statement | Status |
|---|---|---|
| Cor 10.1 | a singular chain lies in some `C_n(X_p)` | P |
| Prop 10.2 | long exact sequence of a triple | P |
| Def 10.3, Lemma 10.4 | cellular chain complex, `∂̃∂̃ = 0` | P |
| Lemma 10.5, Cor 10.6 | `⊕_{J_n} H_n(D^n,∂D^n) ≅ H_n(X_n,X_{n−1})`; `C̃_n ≅ A[J_n]` | P |
| Thm 10.7 | `H_n(X;A) ≅ H_n(C̃(X;A))` | P |
| Cor 10.8, Thm 10.9 | `χ(X) = Σ(−1)^n dim_k H_n(X;k)`; homotopy invariance of χ | P (uses Ex 2.4 = Euler char of a chain complex, E) |
| Lemma 10.10 | `H_k(X_n,X_m) = 0` for `k > n` or `k ≤ m` | P |
| Cor 10.11, Prop 10.12 | `H_n(X_{n+1}) ≅ H_n(X_{n+2}) ≅ ⋯ ≅ H_n(X)` | P |
| Lemma 10.13, Cor 10.14 | `H_n(X_{n+1}) ≅ H_n(X_{n+1},X_{n−2})` | P |
| Def 10.15, Thm 10.16 | `CP^n`, one cell in each even dimension; `H_*(CP^k)` | S (pushout for `CP^n` asserted) / P |

### Lecture 11 — computations

| # | Statement | Status |
|---|---|---|
| Cor 11.1 | `e^n_α = (χ_α)_*(1_n)` is a basis of `H_n(X_n,X_{n−1})` | P |
| Lemma 11.2 | `∂̃(e^n_α)` = image of `δ̃(1_n)` under `H̃_{n−1}(∂D^n) → H̃_{n−1}(X_{n−1}) → H_{n−1}(X_{n−1},X_{n−2})` | P |
| map `p` | `H_k(Y,Y') → H̃_k(Y/Y')`; iso for `(D^m,∂D^m)` | P (uses notes' Ex 6.3/6.4) |
| Prop 11.3 | reading off a coefficient via `q_β` | P |
| Thm 11.4 | `d_{αβ} = deg(h_{n−1}∘q_β∘q∘χ_α|∂D^n)` | P |
| Rem 11.5, 11.6 | `h_0` exists; changing `h_{n−1}` changes the sign of the whole `∂̃_n` | P |
| torus | `H_*(T) = Z, Z², Z` | P |
| Def 11.7, Prop 11.8 | local degree; `deg f = Σ deg f|_{u_i}` | P |
| RP^n | pushout `RP^{n−1} ∪ D^n ≅ RP^n` (S, sketch); `∂̃_{n+1} = 1+(−1)^{n+1}` | P (local-degree step compressed) |
| Thm 11.9 | `H_n(RP^k)` | P |

Results from Lectures 1–6 used as tools (full statements in the Before-you-start blocks): Def 1.10–1.12, 2.1–2.8,
Lemma 2.9, Lemma 2.14, Thm 2.16, Thm 3.6, Def 4.1, Ex 4.3–4.5, Lemma 4.6, Thm 4.11, Cor 4.14, Thm 4.18, Cor 4.19,
Lemma 4.20, Thm 4.24, Def 5.11, Prop 5.12, Def 6.1, Cor 6.3, Cor 6.5, Def 6.6, Lemma 6.7, Cor 6.9, Cor 6.10, Thm 6.18,
definition of admissible cover and O-small simplices (before Thm 6.17).

## Coverage map (result → problems that *use* it)

| Result | Problems |
|---|---|
| affine simplices, `β_n`, Def 7.2, (7.1), Lemma 7.3 | 1 |
| Prop 7.1 | 1, 3, 5 |
| Lemma 7.4 | 3 |
| Lemma 7.5 | 3, 5 |
| Thm 7.6 | 5 |
| Lebesgue | 2, 3 |
| Def 8.1 (i)–(iii) | 6, 8, 10, 12, 13 |
| Def 8.2 universal property, Def 8.3–8.4 | 6, 7, 12 |
| Ex 8.5 (i), (ii) | 6, 7 |
| Ex 8.7 | 22 |
| Prop 8.8, Cor 8.9, Ex 8.10 | 9 |
| Def 8.11, Def 8.12, Ex 8.13, Prop 8.14 | 8, 9, 11 |
| Lemma 8.15 | 11, 12, 15 |
| Lemma 8.16, Cor 8.17 | 10, 11 |
| Lemma 8.18 | 10 |
| Lemma 9.1 | 10, 11 |
| Lemma 9.3, Lemma 9.8 | 10 |
| Def 9.4, characteristic maps | 12, 13, 15 and all of L10–11 |
| Def 9.7 | 14, 17 |
| Lemma 9.9, Def 9.10, Thm 9.13, Cor 9.14 | 13, 15 |
| Cor 10.1, Prop 10.12 | 15 |
| Prop 10.2, Lemma 10.4, Lemma 10.5, Lemma 10.10 | 16 |
| Cor 10.6, Thm 10.7 | 15–24 |
| Cor 10.8, Thm 10.9 | 17 |
| Thm 10.16 | 18 |
| Cor 11.1, Thm 11.4, Rem 11.5–11.6 | 19, 20, 21, 22, 24 |
| torus computation | 21 |
| Def 11.7, Prop 11.8 | 23, 24 |
| Thm 11.9 | 15, 24 |

### Not used by any problem (and why)

- **Cor 9.5** (continuity on skeleta): a one-line consequence of Def 9.4(ii); its content is practised in Problem 15(a)
  (comparing the CW topology with given topologies via closed sets).
- **Lemma 9.11, Lemma 9.12** individually: used only through Thm 9.13 (Problems 13, 15). Their proofs repeat the
  "infinite discrete closed subset of a compact set" argument of Lemma 9.3, which Problem 10 uses.
- **Lemma 10.13, Cor 10.14, Cor 10.11**: internal steps of the proof of Thm 10.7 / Prop 10.12. Problem 16 practises the
  same exact-sequence technique (Lemma 10.10); Problem 15 uses Prop 10.12.
- **Lemma 11.2, Prop 11.3, the map `p`**: internal steps of the proof of Thm 11.4, which Problems 19–22 and 24 use.
  Re-deriving them would be a proof reconstruction, not a refresh exercise.
- **Ex 8.5(iii), Ex 9.6(iii)–(iv)**: illustrative; the same kind of identification is done in Problems 6, 7, 14.
