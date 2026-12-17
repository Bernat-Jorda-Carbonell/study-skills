# Independent solutions (stage 1 only; written before opening stage 2)

Notation: "BYS" = the problem's Before-you-start block. For each step: solution; (i) sufficiency of BYS; (ii) statement check.
Munkres numbering checks below are from my own knowledge of Munkres 2nd ed.; where I am not sure I say so.

---

## Problem 1 (finer/coarser and connectedness)

(a) U,V separation in T: U,V in T, disjoint, nonempty, U∪V=X. Since T ⊂ T', U,V in T'. Other three conditions don't mention the topology. So U,V is a separation of (X,T').
(i) sufficient. (ii) OK.

(b) Contrapositive of (a): not connected in T ⇒ separation in T ⇒ separation in T' ⇒ not connected in T'.
(i) sufficient. (ii) OK.

(c) Every subset is discrete-open, so T ⊂ T'. (R,T) connected by Cor 24.2. In T': U={0}, V=R−{0} are open, disjoint, nonempty, union R ⇒ separation ⇒ not connected. So "connected in T ⇒ connected in T'" fails.
(i) sufficient (the clopen criterion in the block is not used anywhere; harmless). (ii) OK.

## Problem 2 (chain of connected sets)

(a) B_1=A_1 connected. If B_n connected: A_n ⊂ B_n and A_n∩A_{n+1}≠∅ give a point p ∈ B_n∩A_{n+1}; Thm 23.3 on {B_n, A_{n+1}} ⇒ B_{n+1} connected.
(i) sufficient. (ii) OK.

(b) A_1 ≠ ∅ because A_1∩A_2 ≠ ∅. Any p ∈ A_1 lies in every B_n. ∪B_n ⊂ ∪A_n since B_n is a union of A_k's; A_n ⊂ B_n gives the reverse.
(i) sufficient. (ii) OK. (Small point: the hint "any point of A_1" silently uses A_1 ≠ ∅, which follows from the hypothesis; worth saying.)

(c) Thm 23.3 for {B_n} with common point p.
(d) Thm 23.3 needs one point common to *all* sets. For [0,1],[1,2],[2,3]: A_1∩A_3 = ∅, so no common point, yet the chain hypothesis holds.
(i) sufficient. (ii) OK.

## Problem 3 (connected set crossing A meets Bd A)

(a) P∩Q ⊂ A∩(X−A)=∅; nonempty by hypothesis; P∪Q = C∩(A∪(X−A)) = C.
(b) Let x ∈ P be a limit point of Q. Thm 17.6: x ∈ Q' ⊂ cl Q; Q ⊂ X−A so cl Q ⊂ cl(X−A). x ∈ A ⊂ cl A. So x ∈ Bd A ∩ C, contradiction.
(c) Symmetric: x ∈ Q limit point of P ⇒ x ∈ cl P ⊂ cl A, and x ∈ X−A ⊂ cl(X−A) ⇒ x ∈ C∩Bd A. Contradiction.
(d) By Lemma 23.1, P,Q is a separation of C; contradicts C connected.
(i) sufficient. (ii) OK.

## Problem 4 ((X×Y)−(A×B) connected)

(a) i_x: Y→X×Y, y ↦ x×y; components constant (18.2(a)) and id_Y; Thm 18.4 ⇒ continuous; image x×Y; Thm 23.5 ⇒ connected. Same for X×y.
(i) sufficient. (ii) OK. Minor: the block lists "Identity maps are continuous" under Thm 18.2(a); in Munkres 18.2(a) is constants only (identity = inclusion, 18.2(b)). Cosmetic misattribution.

(b) a,b exist since A,B are proper. If x ∉ A, any x×y has x ∉ A so x×y ∉ A×B, i.e. ∈ Z. Same for y ∉ B.
(c) L_x: x×Y and X×b connected (a), share x×b, Thm 23.3 ⇒ connected. x×Y ⊂ Z (x∉A), X×b ⊂ Z (b∉B). a×b ∈ X×b. M_y analogous (share a×y; a×b ∈ a×Y).
(d) ⊃: (c). ⊂: x×y ∈ Z ⇒ x∉A or y∉B ⇒ x×y ∈ x×Y ⊂ L_x or ∈ X×y ⊂ M_y. All L_x, M_y contain a×b ⇒ Thm 23.3.
(i) sufficient. (ii) OK.

## Problem 5 (connected fibres + connected quotient)

(a) Fibres are connected subspaces; Lemma 23.2.
(b) U ⊂ p^{-1}p(U). If x ∈ p^{-1}p(U), p(x)=p(u), u∈U; fibre F=p^{-1}(p(u)) contains x,u; F⊂U or F⊂V by (a); F⊂V would put u ∈ U∩V; so F ⊂ U and x ∈ U.
(c) p^{-1}(p(U))=U open ⇒ p(U) open (quotient map). Same for V.
(d) Nonempty (U,V ≠ ∅); p(U)∪p(V)=p(X)=Y; if y ∈ p(U)∩p(V) then p^{-1}(y) ⊂ p^{-1}p(U) ∩ p^{-1}p(V) = U∩V = ∅, contradicting surjectivity. Separation of connected Y: contradiction.
(i) sufficient. (ii) OK.

## Problem 6 ((0,1), (0,1], [0,1] pairwise non-homeomorphic)

(a) f(X−S) = Y−f(S): "⊂" by injectivity, "⊃" by surjectivity. Restrict domain (18.2(d)) and range (18.2(e)). Inverse = f^{-1} restricted to Y−f(S) with range X−S, continuous likewise.
(b) Z∩(−∞,c), Z∩(c,∞) open in Z (rays open in R), disjoint, contain z_1, z_2, union = Z as c∉Z.
(c) If f:(0,1]→(0,1) homeo, (a) gives (0,1) ≅ (0,1)−{f(1)}. LHS connected (Cor 24.2). RHS: c=f(1), take c/2 < c < (c+1)/2 ⇒ disconnected by (b). Thm 23.5 contradiction.
(d) Same, removing 0 from [0,1]: (0,1] connected vs (0,1)−{f(0)} not.
(e) g:[0,1]→(0,1] homeo; (0,1) ≅ (0,1]−{g(0),g(1)}. g(0)≠g(1) (injective); p=min, q=max, 0<p<q≤1. z_1=p/2, z_2=(p+q)/2 are in Z, c=p ∉ Z. Disconnected; contradiction.
(i) sufficient ("rays open in R" is standard). (ii) OK. The hint in (e) correctly relies on injectivity for p<1.

## Problem 7 (antipodal points)

(a) R²→R², x_1×x_2 ↦ (−x_1)×(−x_2): components −π_1, −π_2. Continuity of projections follows from Thm 18.4 applied to id (identity continuity is in Problem 4's block, not Problem 7's). Thm 21.5 for multiplication by −1. Restrict domain/range to S^1 (‖−x‖ = ‖x‖).
(b) g = f − f∘a. **f∘a continuous needs Thm 18.2(c) (composites), which is NOT in Problem 7's block** (Use cites it; it first appears in Problem 8's block). g(−x) = f(−x) − f(x) = −g(x).
(c) Example 5 (n=2) + path connected ⇒ connected.
(d) If g(x_0)=0 done; else g(−x_0) = −g(x_0) has opposite sign, 0 lies between; IVT on connected S^1 gives g(x)=0.
(i) missing: Thm 18.2(c) (composites); projections continuous (derivable). (ii) OK.

## Problem 8 (what preserves path connectedness)

(a) h:[0,1]→[a,b] standard homeo; f∘h is a path on [0,1] (18.2(c)). For [1,2]: compose with the inverse of the standard homeo [0,1]→[1,2] (s ↦ s−1) then with h.
(b) α, β on [0,1] by (a); t ↦ α(t)×β(t) continuous by 18.4; endpoints correct.
(c) f∘α continuous (18.2(c)), lands in f(X), restrict range (18.2(e)).
(d) For x ∈ A_α, y ∈ A_β: path x→p in A_α on [0,1], p→y in A_β on [1,2] (by (a)), compose with inclusions (18.2(b)), paste on [0,2] (both closed, agree at 1 with value p), restrict range to W.
(i) sufficient (closedness of [0,1],[1,2] in [0,2] is standard). (ii) OK. Minor: block says "(e) range restriction/expansion (Problem 6)" but Problem 6 states only restriction; expansion is not needed anyway.

## Problem 9 (topologist's sine curve I)

(a) φ components: x ↦ x (inclusion) and x ↦ sin(1/x) = sin∘(1/x). 1/x continuous on (0,1] (21.5, denominator ≠ 0). **The composite sin∘(1/x) needs Thm 18.2(c), not in Problem 9's block.** 18.4 ⇒ φ continuous; image S by definition. (0,1] connected (Cor 24.2), path connected (straight line); Thm 23.5 and Problem 8(c) ⇒ S connected and path connected.
(b) t ↦ 0×((1−t)y_1+ty_2) stays in V, continuous (18.4, 21.5). Or V = image of [−1,1] under y ↦ 0×y, Problem 8(c).
(c) θ = arcsin y. θ+2πn ≥ 3π/2 > 1 ⇒ x_n ∈ (0, 2/(3π)] ⊂ (0,1]. sin(1/x_n) = sin θ = y ⇒ x_n×y ∈ S. d(x_n×y, 0×y) = x_n → 0, so every ball around 0×y meets S; Thm 17.5(b) ⇒ 0×y ∈ cl S.
(d) S ⊂ T ⊂ cl S, Thm 23.4.
(i) missing: Thm 18.2(c) (composites). (ii) Statement OK. **Two citation errors in the block:** "Problem 8(c) (from §24 Ex. 5)" — Problem 8 itself says this is §24 Exercise 8(c); §24 Ex. 5 is an unrelated exercise (Z_+ × [0,1) in dictionary order). And "Munkres §24 Ex. 7 states T = cl S": in this sheet "Ex." means Exercise everywhere else; it must be "Example 7" (the problem's own source line says Example 7).

## Problem 10 (topologist's sine curve II)

(a) V closed in T; B = f^{-1}(V) closed in [a,c] (18.1). **To apply the sup fact ("closed subset of R") one needs B closed in R: closed in the closed subspace [a,c] ⇒ closed in R (Munkres Thm 17.3 / 17.2) — not in the block.** a ∈ B, bounded by c ⇒ b = sup B ∈ B, the max. c ∉ B since f(c) ∈ S and S∩V=∅ (points of S have first coordinate >0). So b<c.
(b) g(t) = f(b+t(c−b)) on [0,1] (restriction 18.2(d) + Problem 8(a)). g into T, expand to R², **Thm 18.4 (cited in Use but NOT in Problem 10's block)** ⇒ x, y continuous. g(0)=f(b) ∈ V ⇒ x(0)=0. t>0 ⇒ b+t(c−b) > b ⇒ ∉ B ⇒ g(t) ∈ T−V = S ⇒ x(t) ∈ (0,1], y(t) = sin(1/x(t)).
(c) x(1/n) > 0. Pick k ≡ n (mod 2), k large with u = 1/(π/2+kπ) < x(1/n); sin(1/u) = (−1)^k = (−1)^n. x(0)=0 < u < x(1/n); IVT for x|[0,1/n] **(needs [0,1/n] connected — Cor 24.2, not in Problem 10's block)** gives t_n ∈ [0,1/n] with x(t_n)=u; t_n ≠ 0, 1/n since x there is 0 resp. > u. y(t_n) = sin(1/u) = (−1)^n.
(d) t_n → 0, y continuous ⇒ y(t_n) → y(0) (21.3); but (−1)^n diverges. Contradiction. So no path from V to S, T not path connected. **Gap in the Ex. 24.8(b) conclusion:** the sheet only proved T ⊂ cl S (Problem 9 explicitly says "we only need V ⊂ cl S"). "The closure of a path-connected set need not be path connected" then needs either cl S = T (stated only as "Munkres states", not proved) or the remark that the closure of S *in the space T* is cl S ∩ T = T (Thm 17.4, not provided). Either fix is one line; the step should say which.
(e) T connected ⇒ one component, T. Path components: S, V path connected, each inside one path component (25.2); no path joins V and S (d) (paths reversible by symmetry of the relation); so the path components are S and V.
(i) missing: Thm 18.4; Cor 24.2 (intervals connected for IVT); closed-in-closed is closed; Thm 18.2(d) restriction. (ii) Statement mostly OK; (d) conclusion needs cl S = T or closure-in-T remark.

## Problem 11 (open + connected + LPC ⇒ path connected)

(a) x ∈ U, W open in U ⇒ W open in X (16.2). LPC of X gives path-connected open V ∋ x, V ⊂ W. V open in X, V ⊂ U ⇒ open in U. Path connectedness of V is intrinsic (subspace-of-subspace).
(b) Thm 25.5 on U: components = path components. U connected ⇒ any two points in one connected subspace (U) ⇒ one component. **Fails for U = ∅** (∅ is connected per Problem 1's definition but has zero path components). Needs "nonempty" or "at most one".
(c) Open U ∋ x contains a ball B(x,ε), open and path connected (Example 3).
(d) (a)–(c). (e) If T were LPC, Thm 25.5 ⇒ its single component would equal its path components, but it has two (S, V). Contradiction.
(i) sufficient. (ii) (b) needs U ≠ ∅.

## Problem 12 (components of R_ℓ)

(a) Unions of basis elements, as hinted.
(b) C∩(−∞,y) ∋ x, C∩[y,∞) ∋ y, open in C, disjoint, cover C ⇒ separation. Components are connected (25.1, full statement in Problem 10) ⇒ at most one point; nonempty ⇒ singletons.
(c) Each path component lies in a component (25.5), is nonempty ⇒ singleton.
(d) f(R) connected (Cor 24.2, 23.5) ⇒ ≤ 1 point by (b); R ≠ ∅ ⇒ constant.
(e) If {0} open, it is a union of basis elements, one of which contains 0 and so contains [0,b) ∋ b/2 ≠ 0. Not discrete.
(i) sufficient. (ii) OK.

## Problem 13 (finite unions; nested closed sets)

(a) As hinted, Lemma 26.1 twice. (b) FIP via C_{n_1}∩…∩C_{n_k} = C_{max n_j} ≠ ∅; Thm 26.9.
(c)(i) [n,∞) closed, nonempty, nested, ∩ = ∅ (Archimedean). R not compact (this follows from (b) by contrapositive, so no extra fact needed). (ii) (0,1/n) nonempty nested, ∩ = ∅, X = [0,1] compact, C_n not closed (0 is a limit point not in C_n).
(i) sufficient. (ii) OK.

## Problem 14 (compact Hausdorff rigidity)

(a) T-open cover is T'-open; finite subcover. Converse: [0,1] std compact (Cor 27.2); discrete: singletons cover, no finite subcover ([0,1] infinite).
(b) id:(X,T')→(X,T) continuous (T ⊂ T'), bijective, compact → Hausdorff ⇒ homeomorphism (26.6) ⇒ id^{-1} continuous ⇒ T' ⊂ T.
(c) T'' ⊋ T: Hausdorff (finer than Hausdorff); if compact, (b) on (T,T'') ⇒ equal, contradiction. T'' ⊊ T: compact by (a); if Hausdorff, (b) on (T'',T) ⇒ equal.
(i) sufficient. (ii) OK; cosmetic: hint uses "T''" which the statement never names.

## Problem 15 (separating disjoint compact sets)

(a) b ∉ A; Lemma 26.4 (Y=A, x_0=b) gives disjoint open sets: V_b ∋ b (the lemma's "U") and U_b ⊃ A (the lemma's "V").
(b) {V_b} covers B by X-open sets; Lemma 26.1 ⇒ finite subcover (n ≥ 1 as B ≠ ∅).
(c) U = ∩U_{b_i} open (finite), V = ∪V_{b_i} open; A ⊂ U, B ⊂ V; x ∈ U∩V ⇒ x ∈ V_{b_i}∩U_{b_i} = ∅.
(d) Finite sets compact (one cover element per point). Nonempty open U ∋ 0, V ∋ 1 have finite complements; R−(U∩V) finite, R infinite ⇒ U∩V ≠ ∅.
(i) sufficient. (ii) OK.

## Problem 16 (closed map lemma)

(a) 26.2, 26.5, 26.3. (b) Continuity gives one direction; if f^{-1}(U) open then f^{-1}(Y−U) closed, so Y−U = f(f^{-1}(Y−U)) (surjective) closed by (a). (c) (f^{-1})^{-1}(A) = f(A) closed; 18.1. (d) f: X → f(X) continuous bijection (18.2(e)), f(X) Hausdorff (17.11), (c).
(e)(i) id std→indiscrete continuous (preimages of ∅, [0,1]); inverse not: [0,1/2) open in std, not in indiscrete. Target not Hausdorff; domain compact by Thm 27.3. (ii) If g^{-1} continuous, [0,1) = g^{-1}(S^1) compact (S^1 compact by 27.3; 26.5), hence closed in R (26.3), but 1 is a limit point not in [0,1). Domain [0,1) not compact (else (c) applies; or directly via 26.3).
(i) sufficient up to: S^1 closed in R² (needs continuity of the norm; standard). (ii) OK.

## Problem 17 (circle and torus as quotients)

(a) Components cos(2πt), sin(2πt): **composite of continuous maps (18.2(c)) not in block**; 18.4; land in S^1; restrict range (18.2(e), not in block). Surjective via θ/2π ∈ [0,1).
(b) [0,1] compact, S^1 Hausdorff (metric subspace), Problem 16(b).
(c) s−t ∈ [−1,1] ∩ Z ⇒ s=t or {s,t}={0,1}. X* = {{t}: 0<t<1} ∪ {{0,1}}.
(d) f: X* → S^1, f({t}) = g(t), f({0,1}) = g(0) = g(1); well defined as g constant on fibres; g quotient ⇒ f homeo (Cor 22.3(a)).
(e) G = (g∘π_1)×(g∘π_2) continuous (18.4, composites, projections); surjective; [0,1]² compact (26.7), S^1×S^1 Hausdorff (17.11); Problem 16(b). Fibres: singletons for interior points; {0×t, 1×t} and {s×0, s×1} for s,t ∈ (0,1); the four corners form one fibre.
(i) missing: 18.2(c), 18.2(e), projections continuous. (ii) OK.

## Problem 18 (projection along compact factor is closed)

(a) x_0×y ∈ A ⇒ x_0 ∈ π_1(A). N complement of closed.
(b) Tube lemma: W×Y ⊂ N; x ∈ W∩π_1(A) gives x×y ∈ A ∩ (W×Y) ⊂ A∩N = ∅.
(c) X−π_1(A) union of open W's.
(d) A = m^{-1}({1}), m(x,y) = xy continuous (21.5 on π_1·π_2), {1} closed ⇒ A closed (18.1). π_1(A) = R−{0} (x ≠ 0 ⇒ x×(1/x) ∈ A; 0·y ≠ 1); 0 is a limit point not in it.
(i) sufficient. (ii) OK.

## Problem 19 (closed graph theorem)

(a) x_0×y_0 ∉ G_f ⇒ y_0 ≠ f(x_0); Hausdorff gives disjoint V' ∋ y_0, V ∋ f(x_0); f^{-1}(V)×V' is open, contains x_0×y_0, misses G_f (x×f(x) in it ⇒ f(x) ∈ V∩V'). Only Hausdorff used.
(b) X×(Y−V) closed (complement X×V open); G_f ∩ that closed; K = π_1(…) closed (Problem 18; uses Y compact). x_0 ∈ K ⇒ x_0×y ∈ G_f with y ∉ V, but y = f(x_0) ∈ V. U = X−K open ∋ x_0; f(U) ⊂ V by hint. 18.1(4).
(c) G_f = {xy=1} ∪ {0×0}, closed (Problem 18(d) argument, 17.8, finite union). Not continuous at 0: V = (−1,1); any open U ∋ 0 contains some 0 < x < 1 with f(x) = 1/x > 1.
(i) sufficient. (ii) OK.

## Problem 20 (compact ⇒ closed bounded, not conversely)

(a) Metric Hausdorff, 26.3. (b) A = ∅ trivial; balls B(x_0,n) cover, finitely many, nested ⇒ A ⊂ B(x_0,N), diameter ≤ 2N. (c) (R, d̄): bounded by 1, closed in itself, same topology (20.1), R not compact. (d) 27.3 is about the euclidean/square metric on R^n; d̄ is neither, and R is unbounded in the euclidean metric.
(i) sufficient. (ii) OK.

## Problem 21 (distance to a compact set)

(a) d(x,A) ≥ 0. d(x,A)=0 ⇔ ∀ε: d(x,A)<ε ⇔ ∀ε ∃a: d(x,a)<ε (inf facts) ⇔ every ball meets A ⇔ x ∈ cl A (17.5(b)).
(b) a ↦ d(x,a) = d(a,{x}) continuous (the block's §27 fact with A={x}; worth saying explicitly, since the Use says "continuity of a ↦ d(x,a)" without a source); restrict to A; EVT ⇒ min at a_0; d(x,a_0) is a lower bound, so d(x,a_0) ≤ inf ≤ d(x,a_0).
(c) U = X: any ε. Else B = X−U nonempty closed; a ↦ d(a,B) continuous, positive on A (by (a), d(a,B)=0 ⇒ a ∈ B̄ = B, but A ⊂ U); EVT ⇒ ε = min > 0. If d(x,A) < ε and x ∈ B: some a with d(a,x) < ε, so d(a,B) ≤ d(a,x) < ε, contradiction. So U(A,ε) ⊂ U.
(d) U open (preimage of (0,∞) under 1/(1+x²) − |y|), ⊃ A. For ε > 0 choose x with 1/(1+x²) ≤ ε/2: x×(ε/2) ∉ U, d(·,A) ≤ ε/2 < ε.
(i) sufficient (composites again implicit in (d)). (ii) Minor: the block's EVT statement omits "X nonempty" (OK here because A ≠ ∅ is assumed).

## Problem 22 (Lebesgue number lemma)

(a) x ∈ A_x open ⇒ B(x,ρ) ⊂ A_x; r(x) = ρ/2. {B(x,r(x))} open cover; finite subcover; δ = min > 0. Needs X ≠ ∅ (min over empty set) — unstated.
(b) diam S < δ, y ∈ S, y ∈ B(x_i,r(x_i)); z ∈ S: d(z,x_i) ≤ d(z,y)+d(y,x_i) < δ + r(x_i) ≤ 2r(x_i). So S ⊂ A_{x_i}. (S = ∅ is in any element; needs 𝒜 ≠ ∅, true if X ≠ ∅.)
(c) {γ^{-1}(U)} open cover of [0,1] (compact metric); Lebesgue δ; 1/n < δ; diam[k/n,(k+1)/n] = 1/n.
(d) Cover X by f^{-1}(B(y,ε/2)); δ Lebesgue; d(x_1,x_2) < δ ⇒ {x_1,x_2} in one f^{-1}(B(y,ε/2)) ⇒ d(f(x_1),f(x_2)) < ε.
(e) 𝒜 covers (0,1). If δ were a Lebesgue number, S = (0, min(δ,1)/2) has diam < δ and lies in no (1/n,1). **Hint error: S = (0,δ/2) is not a subset of X = (0,1) when δ > 2** (fix: "WLOG δ ≤ 1, since a smaller positive number is still a Lebesgue number", or use (0, min(δ,1)/2)).
(i) sufficient. (ii) (a)/(b) implicitly need X ≠ ∅; (e) hint flaw. Also: the source line visibly begins "(invented)" — a provenance tag leaked into the printed sheet. Also "Diameter (§27)": Munkres defines diameter in §20 (with "bounded"); medium confidence.

## Problem 23 (norms on finite-dimensional V)

(a) N(x) = |Tx| is a norm (positivity uses injectivity of T). T is an isometry (R^n, d_N) → (V, d) and bijective, so T(B_N(x,r)) = B(Tx,r); hence U ⊂ V open iff T^{-1}(U) N-open. If every N induces the euclidean topology, any two norms on V give the same topology (both correspond to the euclidean one under T).
(b) N(x) ≤ Σ|x_i|N(e_i) ≤ ‖x‖ C.
(c) |N(x)−N(y)| ≤ N(x−y) ≤ C‖x−y‖; δ = ε/C (C > 0 since n ≥ 1).
(d) S^{n−1} closed (preimage of {1} under ‖·‖, continuous by (c) applied to N = ‖·‖) and bounded ⇒ compact (27.3), nonempty. EVT on N|S^{n−1}: c = N(u) > 0. N(x) = ‖x‖N(x/‖x‖) ≥ c‖x‖.
(e) Lemma 20.2: B_N(x,cε) ⊂ B_e(x,ε) and B_e(x,ε/C) ⊂ B_N(x,ε).
(i) sufficient (restriction 18.2(d) implicit). (ii) OK. (a) is the most time-consuming step; arguably > 5 min.

## Problem 24 (Q not locally compact)

(a) U = W∩Q, W open in R contains (x−ε,x+ε). (b) Standard fact + 26.3. (c) C ⊃ cl_R((x−ε,x+ε)∩Q) ⊃ [x−ε,x+ε] (every open interval around a point of [x−ε,x+ε] meets (x−ε,x+ε) in a nonempty open interval, which contains a rational; 17.5). [x−ε,x+ε] contains an irrational, C ⊂ Q: contradiction.
(d) R^n locally compact Hausdorff, Cor 29.3. Q is neither open (intervals contain irrationals) nor closed (every irrational is a limit point of Q) in R.
(i) sufficient. (ii) OK.

## Problem 25 (one-point compactification of R is S^1)

(a) (2t)² + (t²−1)² = (t²+1)²; second coordinate < 1 so τ(t) ≠ N. σ∘τ = id: (2t/(t²+1))/(2/(t²+1)) = t. τ∘σ = id: with t = u/(1−v), t² = (1+v)/(1−v), t²+1 = 2/(1−v), giving u and v back. Continuity: 21.5 (1−v ≠ 0 on S^1−{N}; t²+1 ≠ 0), 18.4, restrictions. So σ homeo with inverse τ.
(b) σ bijection plus N ↦ ∞.
(c) Φ^{-1}(U) = σ^{-1}(U) = τ(U) open in S^1−{N}; S^1−{N} open (17.8, S^1 Hausdorff); 16.2.
(d) Φ^{-1}(Y−C) = S^1 − τ(C); τ(C) compact (26.5), closed in Hausdorff S^1 (26.3).
(e) Φ continuous bijection, S^1 compact (27.3), Y Hausdorff (29.1 with §29 Ex. 1) ⇒ homeo (26.6). Uses: compact — C in (d), τ(C) in (d), S^1 in (e); Hausdorff — S^1 in (c), (d); Y in (e).
(i) sufficient. (ii) OK. (a) algebra probably 5–10 min. "Thm 29.1 (as proved, Step 2)": I cannot confirm the step number of Munkres's proof — unverified.

---

## Summary of stage-1 findings (before reading solutions)
1. P9 block: "Problem 8(c) (from §24 Ex. 5)" wrong — it is §24 Ex. 8(c).
2. P9 block: "§24 Ex. 7 states T = cl S" — should be Example 7 (sheet uses "Ex." for Exercise).
3. P10(d): conclusion "closure of a path-connected set need not be path connected" not justified by what the sheet proved (only T ⊂ cl S); needs cl S = T or closure-in-T.
4. P11(b): "exactly one path component" false for U = ∅.
5. P22(e) hint: S = (0,δ/2) ⊄ (0,1) when δ > 2.
6. Missing from blocks: Thm 18.2(c) composites in P7 (cited in Use!), P9, P17, (P21 implicitly); Thm 18.4 in P10 (cited in Use!); Cor 24.2 for IVT in P10(c); closed-in-closed in P10(a).
7. P22 source line prints "(invented)".
8. Minor: P4 "identity maps" under 18.2(a); P8 "range restriction/expansion (Problem 6)" but Problem 6 has only restriction; P14 hint uses undefined T''; P22 diameter section number; P22(a) needs X ≠ ∅; EVT stated without nonemptiness.
