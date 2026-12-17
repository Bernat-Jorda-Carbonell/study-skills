# Independent solutions, Problems 15-29 (verifier B, Phase 1)

Written before opening any file in /home/claude/verify/sol/. Only the "Before you start" blocks of problems.tex (and the earlier blocks they cite) plus standard undergraduate facts were used.

Legend per sub-part: **Suff** = were the given definitions/results enough (missing facts named); **Stmt** = correct / unambiguous / ~5 min; errors flagged.

---

## Problem 15 (adjunction space classes, embedding of X, wedge)

Setup: A ⊆ Y closed, f: A → X continuous, Q: X ⊔ Y → X ∪_f Y.

**(a)** Proposed blocks: C_x = {x} ∪ f^{-1}(x) (x ∈ X) and {y} (y ∈ Y∖A). Partition: every x ∈ X lies only in C_x; every a ∈ A lies only in C_{f(a)} (the f^{-1}(x) are disjoint and cover A); every y ∈ Y∖A only in {y}. The associated relation contains every pair (a, f(a)) since a ∈ C_{f(a)}. Each block is forced: x ~ a via (a, f(a)) reversed for a ∈ f^{-1}(x); a, a' ∈ f^{-1}(x) linked by a ~ x ~ a'; singletons trivially. The standard fact gives: these are the classes of the generated relation.
Suff: yes. Stmt: correct, ~5 min.

**(b)** Q^{-1}(Q(B)) is the union of the classes meeting B. A class of type {y}, y ∈ Y∖A, contains no point of X; a class C_x meets X exactly in {x}. So the classes meeting B are the C_x, x ∈ B, and Q^{-1}(Q(B)) = B ∪ f^{-1}(B). Intersecting: ∩X = B, ∩Y = f^{-1}(B).
Suff: yes. Stmt: correct.

**(c)** B closed in X ⇒ f^{-1}(B) closed in A (continuity) ⇒ closed in Y (A closed in Y). By (b) and Prop 3.42(a), Q^{-1}(Q(B)) is closed in X ⊔ Y, so Q(B) is closed (Prop 3.62(c)). Hence Q|_X = Q∘ι_X is a closed map; it is continuous; it is injective by (a) (distinct x give distinct classes C_x). Prop 3.69: embedding. Image Q(X) is closed (B = X).
Suff: yes (continuity of ι_X is Prop 3.42(b), cited only in Problem 11, but standard). Stmt: correct. Note: this is the only place in Problem 15 where closedness of A is used.

**(d)** Every class is either some C_x (contains a point of X) or {y}, y ∈ Y∖A; a C_x contains no point of Y∖A because f^{-1}(x) ⊆ A. So Q(X) ∪ Q(Y∖A) is everything and Q(X) ∩ Q(Y∖A) = ∅. (Set-theoretic; no topology needed.)
Suff: yes. Stmt: correct.

**(e)** With A = {y0}, f(y0) = x0, (a) gives classes {x0, y0}, {x} (x ≠ x0), {y} (y ≠ y0). The wedge X ∨ Y is the collapse of P = {x0, y0}: partition {P} plus singletons. Same partition ⇒ same set and same quotient topology ⇒ same space.
Suff: yes. **Statement issue:** in Lee's convention (and in the definition given in Problem 14) X ∪_f Y is only defined when A is closed, so {y0} must be closed in Y (e.g. Y is T1 / Hausdorff). The statement does not say so. The Use line says "singletons are closed only matters for (c) of Prop 3.77, not here": this is wrong as written. Prop 3.77(c) (the disjoint-union statement, = part (d) of this problem) is purely set-theoretic; closedness of A matters for Prop 3.77(a),(b) (part (c) of this problem) and, above all, for the adjunction space to be defined at all.

---

## Problem 16 (two discs glued along the boundary give S^2)

**(a)** On each copy Γ is continuous (Thm 3.27 for components; √ continuous on [0,∞)); Thm 3.41 glues. |Γ|^2 = |x|^2 + (1-|x|^2) = 1. Surjective: (a,b,c) ∈ S^2; put x = (a,b), |x|^2 = 1-c^2 ≤ 1; √(1-|x|^2) = |c|. If c ≥ 0 use x_X, if c < 0 use x_Y.
Suff: Thm 3.27 is not listed in this Before block (standard). Stmt: correct.

**(b)** Same copy: first two coordinates give equality, contradiction with u ≠ v. Different copies u = x_X, v = y_Y: x = y and √(1-|x|^2) = -√(1-|x|^2), so |x| = 1. Converse: Γ(x_X) = (x,0) = Γ(x_Y) for x ∈ S^1.
Suff: yes. Stmt: correct.

**(c)** Classes from 15(a): {x_X} ∪ f^{-1}(x_X) = {x_X, x_Y} for x ∈ S^1, {x_X} for |x| < 1, {y_Y} for |y| < 1. By (b) these are exactly the fibers of Γ. X ⊔ Y compact (Ex 4.29, Heine-Borel), S^2 Hausdorff; Lemma 4.50 ⇒ Γ quotient; Thm 3.75 ⇒ homeomorphism.
Suff: Heine-Borel not listed here (it is in Problem 6). Stmt: correct.

---

## Problem 17 (coherent topologies)

**(a)** ⇒: Cor 3.10. ⇐: for U open in Y, f^{-1}(U) ∩ B = (f|_B)^{-1}(U) is open in B for all B, so f^{-1}(U) is open by coherence.
**(b)** π: ⊔B → X. Continuous (Thm 3.41, each piece is an inclusion), surjective (∪B = X). If π^{-1}(V) open, its intersection with the copy of B is V ∩ B, open in B for every B; coherence ⇒ V open.
**(c)** Define f(x) = f_B(x) for any B ∋ x; well defined by agreement on overlaps; unique; continuous by (a) since f|_B = f_B.
**(d)** If C ∩ A_i is closed in A_i for all i, it is closed in X (A_i closed), and C = ∪_i (C ∩ A_i) is a finite union of closed sets. Converse direction trivial. So X is coherent with {A_i}, and (c) applied to this family is exactly the closed-cover half of the gluing lemma.
Suff: yes for all. Stmt: correct, each ~3-5 min.

---

## Problem 18 (a cell decomposition failing (W))

**(a)** L_n = {(t, t/n): t ∈ I}. (1/n, 1/n^2): t = 1/n works. (1/m, 1/m^2) ∈ L_n iff 1/m^2 = 1/(mn) iff m = n. On L_0 the second coordinate is 0 ≠ 1/m^2.
**(b)** Closures: 0-cells are points (closed, Prop 2.38(a)); closure of the n-th 1-cell is L_n (L_n compact hence closed, contains the open segment densely). S ∩ L_n = one point (closed in L_n), S ∩ L_0 = ∅, S ∩ {p} ∈ {∅, {p}}.
**(c)** (1/n, 1/n^2) → (0,0) ∈ X∖S, so (0,0) ∈ closure(S)∖S.
**(d)** S meets every ē in a closed subset of ē but is not closed: (W) (closed version) fails. (C): ē = L_n is the union of three cells (two 0-cells and one 1-cell); 0-cells are their own closures.
Remark: for n = 1 the point (1,1) of S is itself the 0-cell (1,1/1); harmless.
Suff: yes. Stmt: correct.

---

## Problem 19 (S^n = e^0 ∪ e^n)

**(a)** q^{-1}(e^n) = Bb^n ∖ q^{-1}(N) = Bb^n ∖ S^{n-1} = B^n: saturated and open. Prop 3.62(d): q|: B^n → q(B^n) = e^n quotient; injective (Problem 8) ⇒ homeomorphism (3.62(b)).
**(b)** D = Bb^n, Int D = B^n; (a) gives the homeomorphism; q(∂Bb^n) = {N} = e^0, a cell of dimension 0 < n. {e^0, e^n} is a partition of S^n into open cells.
**(c)** S^n Hausdorff, finitely many cells: Prop 5.4.
**(d)** {N} ∪_c Bb^n: classes {N} ∪ S^{n-1} and {b}, b ∈ B^n (15(a)). Ψ: {N} ⊔ Bb^n → S^n, N ↦ N, b ↦ q(b): continuous (Thm 3.41), surjective, fibers Ψ^{-1}(N) = {N} ∪ S^{n-1}, otherwise single points of B^n. Compact domain (Ex 4.29), Hausdorff target: Lemma 4.50, Thm 3.75.
Suff: Thm 3.41 and Ex 4.29 are used (Use cites Ex 4.29) but are not listed in Problem 19's Before block (they are in Problem 12). Cosmetic. Stmt: correct.

---

## Problem 20 (top-dimensional cells are open)

**(a)** Φ(D) = ē_0 (Lee p.131), D compact, ē_0 Hausdorff (subspace of the Hausdorff X); Lemma 4.50 ⇒ quotient.
**(b)** Φ(Int D) = e_0 gives Int D ⊆ Φ^{-1}(e_0); if d ∈ ∂D then Φ(d) lies in cells of dimension < n, disjoint from e_0. So Φ^{-1}(e_0) = Int D, open in D, hence e_0 open in ē_0.
**(c)** For dim e ≥ 1: ē = Φ_e(D_e) = Φ_e(Int D_e) ∪ Φ_e(∂D_e) = e ∪ Φ_e(∂D_e), so ē∖e ⊆ Φ_e(∂D_e) ⊆ cells of dimension < dim e ≤ n, disjoint from e_0; and e ∩ e_0 = ∅. Hence e_0 ∩ ē = ∅.
**Statement issue:** the definition given (Problem 18) only provides characteristic maps for cells of dimension n ≥ 1; "Let e ≠ e_0 be another cell, with characteristic map Φ_e" does not cover 0-cells. For a 0-cell, ē = e (a point is closed in a Hausdorff space), so e_0 ∩ ē = ∅ directly; should be stated. (Also implicitly n ≥ 1 for e_0.)
**(d)** (W): need e_0 ∩ ē open in ē for all e: = e_0 for e = e_0 (open by (b)), = ∅ otherwise.
Suff: yes (plus "Int D is open in D", standard). Stmt: correct modulo the 0-cell gap.

---

## Problem 21 (RP^n inductive step)

**(a)** v' ↦ q(v',0) is continuous on R^n∖0 and constant on fibers of q_{n-1} ((λv',0) = λ(v',0)); Thm 3.73 gives continuous ι. Injective: (v',0) = λ(w',0) ⇒ v' = λw'. P^{n-1} compact, P^n Hausdorff ⇒ closed map lemma ⇒ embedding.
**(b)** (λv)_{n+1} = λ v_{n+1}, zero iff v_{n+1} = 0; [v] = [(w',0)] forces v_{n+1} = 0, and v_{n+1} = 0 gives [v] = ι[v']. F continuous (Thm 3.27), |F| = 1 so lands in R^{n+1}∖0; Φ = q∘F continuous. x ∈ S^{n-1} ⇒ F(x) = (x,0) ⇒ Φ(x) ∈ P^{n-1}.
**(c)** x ∈ B^n ⇒ F(x)_{n+1} > 0 ⇒ Φ(x) ∈ e^n. Surjective: v_{n+1} ≠ 0, w = sgn(v_{n+1}) v/|v| has |w| = 1, w_{n+1} > 0, [w] = [v], and x = w' ∈ B^n with F(x) = w. Injective: F(x) = λF(y) ⇒ |λ| = 1 (norms), λ > 0 (last coordinates positive) ⇒ x = y.
**(d)** Well defined: G[λv] = sgn(λ)sgn(v_{n+1}) λ v'/(|λ||v|) = G[v] since sgn(λ)λ = |λ|. Lands in B^n: |v'| < |v|. Ũ = {v_{n+1} ≠ 0} = q^{-1}(e^n) (by (b)) is saturated and open; q|_Ũ: Ũ → e^n is a quotient map (Prop 3.62(d)); v ↦ sgn(v_{n+1}) v'/|v| is continuous on Ũ (sgn locally constant on the two open halves); Thm 3.73 ⇒ G continuous. G(Φ(x)) = G[F(x)] = x for x ∈ B^n; since Φ|_{B^n} is a bijection onto e^n, G is its inverse. Hence Φ|_{B^n}: B^n → e^n is a homeomorphism.
**(e)** Cells: ι(cells of P^{n-1}) with characteristic maps ι∘Φ_k (still homeomorphisms on interiors, ι an embedding) and e^n with Φ; P^n = ι(P^{n-1}) ⊔ e^n; Φ(∂Bb^n) ⊆ P^{n-1} = union of lower cells. P^n Hausdorff, finite ⇒ Prop 5.4.
Suff: Thm 3.27 cited in Use (b) but absent from Problem 21's Before. "Lemma 4.50(c)" in Use refers to a part labelling never given in the sheet (Problem 6 states the three conclusions in one item). Cosmetic. Stmt: correct; (d) is perhaps 5-8 min.

---

## Problem 22 (R^n∖0 onto S^{n-1})

**(a)** H(x,t) = ((1-t) + t/|x|) x; the scalar is > 0 (if t = 0 it is 1; if t > 0 then t/|x| > 0), so H ≠ 0. Continuity: standard facts, Thm 3.27.
**(b)** H(x,0) = x; H(x,1) = x/|x| ∈ S^{n-1}; |a| = 1 ⇒ H(a,t) = a.
**(c)** Lee: r(x) = x/|x| is a strong deformation retraction of R^n∖0 onto S^{n-1}. Hatcher: R^n∖0 deformation retracts onto S^{n-1}. Strong ⇒ (Lee) deformation retraction (a rel-A homotopy is a homotopy; symmetry), so Lee p.200 ⇒ ι is a homotopy equivalence.
**(d)** |H(x,t)| = (1-t)|x| + t ∈ [|x|, 1] ⊆ (0,1] for 0 < |x| ≤ 1: codomain Bb^n∖0 is preserved; restrict (Cor 3.10 / Prop 3.31(e)).
Suff: yes. Stmt: correct.

---

## Problem 23 (weak-sense deformation retractions; retracts of contractible spaces)

**(a)** r = F(·,1) = F∘(x ↦ (x,1)) continuous into X, values in A, so continuous into A (Cor 3.10). F is a homotopy Id_X ≃ ι∘r; reversing t gives ι∘r ≃ Id_X.
**(b)** F|_{A×I} continuous (Prop 3.31(e), Cor 3.10), values in A since f_t(A) ⊆ A; it goes from Id_A to f_1|_A = r∘ι. ⇒ ι homotopy equivalence with inverse r.
**(c)** G = r∘H|_{A×I}: continuous; G(a,0) = r(a) = a; G(a,1) = r(x0), constant.
Suff: symmetry of ≃ (Prop 7.1) is used and not listed in Problem 23's Before; standard. Stmt: correct.

---

## Problem 24 (mapping cylinder retracts onto its base)

Classes in Z_f (given): {y} ∪ f^{-1}(y)×{0}, and {(x,s)} for s > 0. Checked against 15(a) with φ^{-1}(y) = f^{-1}(y)×{0}: correct.

**(a) Fact D.** ⇒ by composition. ⇐: ι_{P_j}×Id_K is a homeomorphism P_j×K → ι(P_j)×K (Prop 3.33, 3.42(b), 3.31(e)); ι(P_j)×K is open; G|_{ι(P_j)×K} = (G∘(ι×Id))∘(ι×Id)^{-1} continuous; the two sets form an open cover; gluing lemma (open). Correct.
**(b)** I compact Hausdorff ⇒ locally compact Hausdorff (I itself is a compact neighbourhood); Lemma 4.72.
**(c)** Fact D with P_1 = Y, P_2 = X×I, K = I: (y,t) ↦ q(y) continuous; ((x,s),t) ↦ q(x, s(1-t)) = q∘ι∘m with m continuous and s(1-t) ∈ I.
**(d)** Fibers of q×Id_I are (class)×{t}. On ({y} ∪ f^{-1}(y)×{0})×{t}: H̃(y,t) = [y], H̃((x,0),t) = [x,0] = [f(x)] = [y]. Singletons trivial. Thm 3.73 ⇒ continuous H_1 with the stated formulas. Consistency at s = 0: H_1([x,0],t) = [x,0] = [f(x)] = H_1([f(x)],t). ✓
**(e)** H_1(·,0) = Id; H_1(·,1)[x,s] = [x,0] = [f(x)] ∈ Ỹ, H_1(·,1)[y] = [y]; H_1([y],t) = [y] for all t. So R = H_1(·,1) is a retraction onto Ỹ and H_1: Id ≃ ι∘R rel Ỹ. ✓
Suff: Thm 3.27 cited in Use (c) but not in Before. Stmt: correct. Vocabulary: "(e) Show H_1 is a strong deformation retraction" uses Hatcher-style (homotopy) wording; in Lee's terms R is the strong deformation retraction and H_1 the homotopy witnessing it. Cosmetic, but the sheet makes a point of vocabulary.

---

## Problem 25 (mapping cylinder deformation retracts onto its top)

**(a)** Each (x,1) is a singleton class (1 > 0), so X×{1} is saturated; closed in X×I and disjoint from Y, so closed in Y ⊔ X×I (Prop 3.42(a)). Prop 3.62(d) (closed version) gives a quotient map X×{1} → X̃, injective ⇒ homeomorphism (3.62(b)); compose with the homeomorphism x ↦ (x,1).
**(b)** Lift H̃_2(y,t) = q(F(y,1-t)), H̃_2((x,s),t) = q(F(f(x),1-t)); continuous by Fact D. Fiber at (x,0) ~ f(x) = y: q(F(f(x),1-t)) = q(F(y,1-t)). ✓ Thm 3.73 with q×Id_I.
**(c)** t = 0: [x,s] ↦ [F(f(x),1)] = [f(x)] = [x,0] = R[x,s]; [y] ↦ [y] = R[y]. ✓ t = 1: [x,s] ↦ [F(f(x),0)] = [f(g(f(x)))] = [g(f(x)),0] = B[x,s] (using [x',0] = [f(x')] with x' = g(f(x))); [y] ↦ [f(g(y))] = [g(y),0] = B[y]. ✓
**(d)** Lift H̃_3(y,t) = q(g(y),t), H̃_3((x,s),t) = q(G(x,st),t); continuous by Fact D. Fiber: H̃_3((x,0),t) = q(G(x,0),t) = q(g(f(x)),t) = H̃_3(f(x),t). ✓ t = 0: [G(x,0),0] = [g(f(x)),0] = B[x,s]; [g(y),0] = B[y]. ✓ t = 1: [G(x,s),1] = C[x,s], [g(y),1] = C[y]. ✓
**(e)** C lands in X̃; C[x,1] = [G(x,1),1] = [x,1]: retraction. Id = H_1(·,0) ≃ H_1(·,1) = R = H_2(·,0) ≃ H_2(·,1) = B = H_3(·,0) ≃ H_3(·,1) = ι∘C. Transitivity (Prop 7.1) ⇒ ι∘C ≃ Id: Lee deformation retraction. Not strong: H_1 moves [x,1] to [x,0].
All endpoint identities check; directions are consistent (Id → R → B → C).
Suff: yes (Cor 3.10 for codomain restriction of C, standard). Stmt: correct; implicit hypothesis "f is a homotopy equivalence" is carried by "let g be a homotopy inverse of f". Same vocabulary remark as Problem 24 does not arise (here (e) says "deformation retract", correctly).

---

## Problem 26 (radial retraction)

**(a)** P_1 = φ^{-1}([0,∞)), P_2 = (-φ)^{-1}([0,∞)) for φ(x,t) = 1 - t/2 - |x|: closed; they cover. On P_1, 2 - t ≥ 1; on P_2, |x| ≥ 1 - t/2 ≥ 1/2. No division by 0.
**(b)** On P_1 ∩ P_2, |x| = (2-t)/2: P_1 formula = (x/|x|, 0); P_2 formula = (x/|x|, 2 - 2) = (x/|x|, 0). Agree. Gluing lemma (finite closed).
**(c)** P_1: |2x/(2-t)| ≤ 2(1-t/2)/(2-t) = 1, so in Bb^n×{0}. P_2: x/|x| ∈ S^{n-1}; |x| ≤ 1 ⇒ (2-t)/|x| ≥ 2-t ⇒ last ≤ t ≤ 1; |x| ≥ (2-t)/2 ⇒ (2-t)/|x| ≤ 2 ⇒ last ≥ 0. So in S^{n-1}×I.
**(d)** (x,0) ∈ P_1 (|x| ≤ 1): r = (x,0). (x,t), |x| = 1: in P_2; r = (x, 2 - (2-t)) = (x,t). Overlap cases (|x| = 1, t = 0) consistent.
**(e)** Bb^n×I convex in R^{n+1}; Ex 7.4 ⇒ (p,s) ↦ (1-s)p + s r(p) continuous into Bb^n×I; s = 0: Id; s = 1: r; p ∈ T: (1-s)p + sp = p. So r is a strong deformation retraction, witnessed by r_s.
Geometric check: the ray from (0,2) through (x,t) is (λx, 2 + λ(t-2)); it reaches height 0 at λ = 2/(2-t) giving (2x/(2-t), 0) and reaches |·| = 1 at λ = 1/|x| giving the P_2 formula. ✓ Which one is hit first is decided by |x| vs 1 - t/2. ✓
Suff: yes. Stmt: correct. Vocabulary: "(e) Show r_s ... is a strong deformation retraction" again calls the homotopy family the SDR (Hatcher's usage); cosmetic.

---

## Problem 27 (HEP is a retraction problem)

**(a)** f_0: x ↦ (x,0) continuous into T (Cor 3.10); h inclusion; h(a,0) = (a,0) = f_0(a). Extension H: X×I → T with H(x,0) = (x,0), H(a,t) = (a,t): H|_T = Id_T.
**(b)** Overlap X×{0} ∩ A×I = A×{0}: f_0(a) = h(a,0). Pieces closed in X×I (A closed), hence in T; k|_{X×{0}} = f_0∘pr_X, k|_{A×I} = h continuous (Prop 3.31(e)). Gluing lemma. H = k∘ρ: H(x,0) = k(x,0) = f_0(x); H(a,t) = k(a,t) = h(a,t) since ρ fixes T.
**(c)** S^{n-1} closed in Bb^n; Problem 26 supplies ρ = r; (b).
Suff: yes. Stmt: correct.

---

## Problem 28 (collapsing a contractible subspace with the HEP)

**(a)** h = ι_A∘c, h(a,0) = a = f_0(a); HEP gives F with F(x,0) = x and F(a,t) = c(a,t) ∈ A; F(a,1) = a0.
**(b)** Fibers of q×Id_I: A×{t} and singletons {(x,t)}, x ∉ A. q(F(a,t)) = q(c(a,t)) = * since c(a,t) ∈ A. q×Id_I quotient (Lemma 4.72). Thm 3.73 ⇒ F̄.
**(c)** F(·,1) is constant (= a0) on A, the only non-singleton fiber of q: Thm 3.73 ⇒ g.
**(d)** g∘q = F(·,1) ≃ F(·,0) = Id_X via F. F̄(q(x),0) = q(x) ⇒ F̄(·,0) = Id; F̄(q(x),1) = q(F(x,1)) = q(g(q(x))) ⇒ F̄(·,1) = q∘g (q surjective). So q∘g ≃ Id.
Suff: yes. Stmt: correct.

---

## Problem 29 (attaching a cell along homotopic maps)

Classes of W (15(a)): {x} ∪ F^{-1}(x) with F^{-1}(x) ⊆ S^{n-1}×I, and {(b,t)} for |b| < 1. Classes of Y_f: {x} ∪ f^{-1}(x), {b} for |b| < 1.

**(a)** Fact D: (x,s) ↦ Q(x) and ((b,t),s) ↦ Q(R_s(b,t)) continuous (R_s jointly continuous by Ex 7.4). Fiber ({x} ∪ F^{-1}(x))×{s}: for (b,t) ∈ F^{-1}(x), R_s(b,t) = (b,t) (R_s fixes T ⊇ S^{n-1}×I), so Q(b,t) = Q(F(b,t)) = Q(x). ✓ Q×Id_I quotient; Thm 3.73. H(Q(x),0) = Q(x), H(Q(b,t),0) = Q(b,t): H(·,0) = Id_W.
**(b)** For b ∈ f^{-1}(x): Q(b,0) = Q(F(b,0)) = Q(f(b)) = Q(x). ✓ Thm 3.41 + Thm 3.73 (quotient map p).
**(c)** Overlap S^{n-1}×{0}: p(b) = p(f(b)) = p(F(b,0)). ✓ Pieces Bb^n×{0}, S^{n-1}×I closed in Bb^n×I hence in T; each formula continuous; Lemma 3.23.
**(d)** For (b,t) ∈ F^{-1}(x): R(b,t) = (b,t), κ_0(b,t) = p(F(b,t)) = p(x). ✓ Thm 3.41, 3.73.
**(e)** k j p(x) = k Q(x) = p(x); k j p(b) = k Q(b,0) = κ_0(R(b,0)) = κ_0(b,0) = p(b). So k∘j = Id. j k Q(x) = Q(x) = H(Q(x),1). j k Q(b,t): if R(b,t) = (b',0), = j p(b') = Q(b',0) = Q(R(b,t)); if R(b,t) = (b',t') ∈ S^{n-1}×I, = j p(F(b',t')) = Q(F(b',t')) = Q(b',t') = Q(R(b,t)). (Overlap S^{n-1}×{0}: both give the same.) So j∘k = H(·,1) ≃ Id_W. Y_f ≃ W.
**(f)** τ∘R_s∘τ fixes S^{n-1}×I (τ preserves it), is Id at s = 0, ends in τ(T) = Bb^n×{1} ∪ S^{n-1}×I. j_g: b ↦ Q(b,1) is well defined since Q(b,1) = Q(F(b,1)) = Q(g(b)); κ_1 on τ(T) is well defined on S^{n-1}×{1} since p_g(b) = p_g(g(b)) = p_g(F(b,1)). Same steps give Y_g ≃ W; Prop 7.35 ⇒ Y_f ≃ Y_g.
Suff: Thm 3.41 cited in Use (d) but not in Problem 29's Before (Problem 12). Cosmetic. Stmt: correct. (e) is ~5-10 min. Before calls "R_s the strong deformation retraction" (homotopy-as-SDR wording again).

---

## Summary of Phase 1 findings (statement side)

1. P15(e) / Use: closedness of {y0} needed for X ∪_f Y to be defined (Lee); Use remark mis-attributes closedness to "(c) of Prop 3.77".
2. P20(c): 0-cells have no characteristic map in the given definition; the step needs the 0-cell case (ē = e).
3. Missing citations in Before blocks: Thm 3.27 (P16, P21, P24), Heine-Borel (P16), Thm 3.41 and Ex 4.29 (P19), Thm 3.41 (P29), Prop 7.1 symmetry (P23). All standard; cosmetic.
4. Vocabulary: P24(e), P26(e), P29 Before call the homotopy the "strong deformation retraction" (Hatcher-style); in Lee's vocabulary it is the retraction.
5. "Lemma 4.50(c)" (P21 Use) uses a sub-labelling the sheet never states.
No mathematical error found in any formula: radial retraction (P26), all well-definedness and endpoint identities (P24, P25, P28, P29), inverse map G (P21) all check.
