# Phase 1: independent solutions (written before opening phase2/)

Format per sub-part: solution sketch; (i) sufficiency of Before-you-start (BYS); (ii) correct / unambiguous / ~5 min; (iii) errors in statement/defs/results.
"OK" in (i)-(iii) means: sufficient / correct and doable / no error found.

---

## Problem 1 (A) Barycentric subdivision by hand

(a) beta_1(e0,e1) = {(e1,b01),(e0,b01)}. beta_2(e0,e1,e2) = {(e2,b12,b),(e1,b12,b),(e2,b02,b),(e0,b02,b),(e1,b01,b),(e0,b01,b)}.
Count: induction; n+1 faces, each affinely independent, n! tuples each. Distinctness: for n>=2 the entry w_{n-1} is the barycenter of the face, distinct for distinct faces (affine independence: barycenters of different vertex subsets differ); for n=1 the first entries e1,e0 differ. Within a face distinct by induction.
(i) OK (affine independence of sub-families and distinct barycenters are standard). (ii) OK. (iii) none. Minor: |beta_n| counts a *set* of tuples, so distinctness across faces really is needed - hint says so, good.

(b) d(w0..wm,b) = sum_{i<=m} (-1)^i (w0..^wi..wm,b) + (-1)^{m+1}(w0..wm) = beta(d(w)) + (-1)^{m+1}(w) for m>=1.
m=0: d(w0,b) = (b) - (w0), while (7.1) would give beta(d(w0)) - (w0) = 0 - (w0). So (7.1) fails unless the (b) term vanishes. In general dbeta(x) = -x + eps(x)(b). (7.1) holds on 0-chains exactly when eps(x)=0 (for A with a(b) nonzero for a nonzero: eps(x)(b)=0 iff eps(x)=0).
(i) OK. (ii) OK. (iii) Cosmetic: the boundary formula sum_{i=0}^m(-1)^i a(w0..^wi..wm) is written for all m, for m=0 it would produce an "empty tuple"; should say "for m>=1, and d=0 on C'_0". 

(c) u_1(a1) = -beta u_0(a(e1)-a(e0)) = a(e0,b) - a(e1,b). D_1(a1) = (+1) beta(a1 - 0) = a(e0,e1,b).
du_1 = a(b)-a(e0) - a(b)+a(e1) = a(e1)-a(e0) = u_0 d(a1). dD_1 = a(e1,b) - a(e0,b) + a(e0,e1) = a1 - u_1(a1). D_0 = 0.  OK.
Also checked the general signs of (7.2): with x = u d(a1), dx=0, (7.1) gives d beta x = (-1)^m x so u_m = (-1)^m beta x has du_m = x; with y = a1 - D d(a1), dy = u d(a1) by induction, d D_m = (-1)^{m+1}beta(dy) + y = -u_m(a1) + a1 - D d(a1). Signs in (7.2) correct.
(i)-(iii) OK.

(d) u(a sigma) = a sigma_(e0,b) - a sigma_(e1,b). sigma_(e0,b): from sigma(e0) to sigma(b), the first half of the path. sigma_(e1,b): from sigma(e1) (end of sigma) back to sigma(b), the second half run backwards; the minus sign corrects orientation. OK.

(e) m=n=1: x = u_0 d(a1) = a(e1)-a(e0), eps(x)=0, so by (b) d beta x = -x, which is what (7.1) predicts. OK.

Prop 7.1 parenthetical: with Def 5.11 as given (dP+Pd = f1-f0 is "from f0 to f1"), dD+Dd = id-u is "from u to id". Consistent with the BYS. (To check against notes in phase 2.)

---

## Problem 2 (B) Lebesgue numbers

(a) O_i = X: B(x,eps) subset X = O_i. d_i 1-Lipschitz: d(x,y) <= d(x,x') + d(x',y), inf over y in C_i: d_i(x) <= d(x,x') + d_i(x'); symmetric. Needs C_i non-empty (inf finite). OK.
(b) x in O_i: B(x,r) in O_i so every y in C_i has d(x,y)>=r, d_i(x)>=r>0. x notin O_i: x in C_i, d_i(x)=0. OK.
(c) d_i(x) <= d(x,y) <= diam X < inf for y in C_i (bound uniform in i because X bounded). F 1-Lipschitz (given), so continuous. x in some O_i, so F(x) >= d_i(x) > 0. OK (X non-empty implicit; empty X trivial).
(d) eps_0 = min F > 0 (attained, X quasi-compact, X != empty). For x: F(x) >= eps_0 > eps_0/2, so some d_i(x) > eps_0/2. If y in B(x,eps_0/2) were in C_i, d_i(x) <= d(x,y) < eps_0/2, contradiction. Why not eps_0: sup need not be attained, so there may be no i with d_i(x) >= eps_0 (with finite I eps_0 works). OK.
(e) sigma^{-1}(int O_i) open (sigma continuous), cover Delta^n since Y = U int O_i. Lebesgue number eps (Delta^n compact metric). x in S: S subset B(x,eps) since d(x,y) <= diam S < eps. So sigma(S) subset int O_i subset O_i. Why not (sigma^{-1}O_i): need not be open; but its interiors contain sigma^{-1}(int O_i), so they do cover - fine.
(i) OK. (ii) OK. (iii) none. Note: the fact f^{-1}(int O) in int f^{-1}(O) is only needed for the parenthetical repair of the notes' cover; not for the main argument.

---

## Problem 3 (C) Lemmas 7.4, 7.5

(a) x = sum t_i v_i: ||x-y|| <= sum t_i||v_i - y|| <= max_i ||v_i-y||. Apply with y in simplex, then again swapping roles: ||v_i - y|| <= max_j||v_i-v_j||. So diam <= max; >= since vertices lie in it; sup attained. OK.
(b) beta_1(v0,v1) = {(v1,b),(v0,b)}, both of diam ||v0-v1||/2 = (1/2) diam; Lemma 7.4 gives n/(n+1)=1/2: equality, so 7.4 is sharp for n=1. OK.
(c) Induction with Lemma 7.4: diam <= (n/(n+1))^k diam Delta^n = (n/(n+1))^k sqrt2 (n>=1, (a) gives ||e_i-e_j||=sqrt2). q^k -> 0. Defects of (n/(n+1))^k <= eps: (1) missing factor diam Delta^n = sqrt2 (gives diam <= sqrt2 eps only); (2) "<=" where the Lebesgue application (Problem 2(e)) needs diam < eps.
(i) OK. (ii) OK. (iii) To verify in phase 2 against the notes' text that the notes indeed write (n/(n+1))^{k_j} <= eps_j.
(d) n>=1: Lebesgue eps for sigma; k>=1 with (n/(n+1))^k sqrt2 < eps; Fact S: each sigma_(w)(Delta^n) = sigma(conv w), diam conv w < eps, non-empty, so in some O_i. n=0: sigma(Delta^0) is one point in some int O_i, so k=0 works. OK. (Cancellations among the +- terms don't matter.)
(e) u^k(a_j sigma_j) = u^{k-k_j}(u^{k_j}(a_j sigma_j)), small by Prop 7.1(iii) applied k-k_j times (extended linearly to chains). Sum of small chains small. c = 0: k = 0. OK.

---

## Problem 4 (D) Chain homotopies compose

(a) 0: f to f. -P: f1 to f0. P+Q: f0 to f2. OK.
(b) d(gP) + gPd = g(dP+Pd) = gf1 - gf0. d(Ph) + Phd = dPh + Pdh = (f1-f0)h. OK.
(c) d u^i D + u^i D d = u^i(id-u) = u^i - u^{i+1}; telescopes to id - u^k. k=0: P_0=0. OK.
(d) id - u^k = f1 - f0 with f0 = u^k, f1 = id: from u^k to id. D: u to id; u^iD: u^{i+1} to u^i by (b); sum (transitivity) u^k -> u^{k-1} -> ... -> id. OK.
(e) Prop 5.12: (u^k)_* = id. OK.
(i)-(iii) OK. Mild ambiguity: the letter D is used both for a chain complex and the homotopy; the statement warns about it. Fine.

---

## Problem 5 (E) Thm 7.6

(a) d(a sigma) = sum(-1)^i a sigma delta_i, sigma delta_i(Delta^{n-1}) in sigma(Delta^n) in O_i. Inclusion is injective chain map. OK.
(b) u, D preserve small chains (7.1(iii) extended linearly), so do u^i D and sums. OK.
(c) c' = u^k c small (Lemma 7.5), cycle (u^k chain map); c - u^k c = dP_k c + P_k dc = dP_k c. OK.
(d) b - u^l b = dP_l b + P_l c; apply d: c - d u^l b = d P_l c, so c = d(P_l c + u^l b), both in C^O by (b) and choice of l. OK.
(i)-(iii) OK. To check in phase 2: src says "Thm 7.6, which is Thm 6.17" - verify in notes.

---

## Problem 6 (F) S^n = D^n/dD^n

(a) ||phi||^2 = 4(1-r^2)r^2 + (2r^2-1)^2 = 1. r=1: phi = (0,1) = N. Continuous. OK.
(b) For r<1, t = 2r^2-1 < 1. Inverse (y,t) -> y/sqrt(2(1-t)); check ||x||^2 = (1-t^2)/(2(1-t)) = (1+t)/2 < 1 and phi(x) = (y,t). OK.
(c) Fibres of D^n -> D^n/dD^n: dD^n (non-empty, n>=1) and singletons; phi constant on dD^n; universal property. Bijective by (a),(b). OK.
(d) Quasi-compact source (image of D^n), Hausdorff target (subspace of R^{n+1}), Def 8.1(iii). OK.
(e) Pushout classes: {*} u dD^n and interior singletons; maps both ways from universal property (twice), mutually inverse; compatible with maps from D^n. The induced map pushout -> S^n (via * -> N, phi) is phi-bar composed with that homeo, hence homeo. n=0: dD^0 empty, Z/A recipe needs A non-empty; pushout D^0 u_empty D^0 = two points = S^0; with L/empty = L u {*}, D^0/dD^0 = two points = S^0. OK.
(i) OK. (ii) (e) is a bit long for 5 minutes but fine. (iii) none. To check: "Remark 11.5" really states L/empty = L u {*}.

---

## Problem 7 (G) Universal property of pushout

(a) {(z,z'): G(z)=G(z')} is an equivalence relation containing generators (G(i(a)) = g_B i(a) = g_X f(a) = G(f(a))); generated relation is smallest, so contained. OK.
(b) Existence/continuity: universal property of quotient + G continuous (coproduct). Uniqueness: quotient surjective. OK.
(c) Compatibility: inclusion o id = id o inclusion on dD^n. h j_B = id. j_B h j_X(x) = j_B(x) = j_X(x) for x in S^{n-1} (relation i(a) ~ f(a)). j_B continuous, so h homeo. OK.
(d) The induced map is h. OK. (n=0: everything empty/point, also fine.)
(i)-(iii) OK.

---

## Problem 8 (H) Tube lemma, local compactness

(a) Definition of product topology (box around (x,l) inside O). (b) {V_l} cover L by ambient-open sets; given characterisation of quasi-compact subspaces. (c) V open (finite intersection), (x',l): l in some V_{l_k}, x' in U_{l_k}. L empty: r=0, V=X. (d) For x in S, V from (c) lies in S. (e) X\U' closed, hence quasi-compact (closed in quasi-compact is quasi-compact; BYS gives this as Def 8.1(ii) "compact"); separate each y from x by Hausdorff; finitely many P_y; W = cap Q_y, W' = cup P_y. Empty X\U': W = X, W' = empty. (f) cl W subset X\W' subset U' subset U; closed in compact so compact; neighbourhood since W open contains x. Hausdorff used: separating points in (e); and for "compact" of cl W.
(i) OK. (ii) OK. (iii) none. Note: hint (b) "{V_l cap L} is an open cover of L" uses relative opens while the BYS fact uses ambient opens - both fine.

---

## Problem 9 (I) Homotopies on quotients

(a) -1 = (1-t)(-1)-t <= (1-t)s-t <= (1-t)/2 - t <= 1/2. H_0 = id, H_1 = (x,-1). F(A x I) = pi(x,-1) = x_{-1}. OK.
(b) Classes of ~: X x {-1}, X x {1}, singletons. Z closed and saturated (contains whole bottom class, misses top). Restriction lemma via closed sets: B subset q(F), q^{-1}(B) subset F (saturated) so q^{-1}(B) = q^{-1}(B) cap F closed in F, hence in Z' (F closed); so B closed in Y, hence in q(F). Fibres of pi|_Z equal those of Z -> Z/A (A non-empty, X non-empty), standard fact gives Z/A = U_{-1}. OK.
(c) Example 8.10 with f0 = pi|_Z, f1 = const, W = U_{-1}; G = Fbar o (h0^{-1} x id). OK.
(d) c o iota = id, iota o c = G_1 ~ G_0 = id. OK.
(i) OK. (ii) OK. (iii) Small: in (b) one also needs that the restriction is continuous and surjective onto q(F) (trivial). Note for (b): U_{-1} carries the subspace topology of SX; the restriction lemma gives quotient onto q(F) with subspace topology - consistent.

---

## Problem 10 (J) Hawaiian earring

(a) K_n closed, H subset closed ball radius 2. Closedness of infinite union: z notin H, z != 0; ball B(z,||z||/2) meets only K_n with 2/n > ||z||/2 (finitely many), shrink ball to avoid those finitely many closed K_n. Heine-Borel + Hausdorff subspace: compact. OK.
(b) Lemma 9.1 (D^0 Hausdorff): W Hausdorff. If W were quasi-compact, it would be compact, Lemma 9.3 with K=W says W meets finitely many open cells, but it contains infinitely many. OK.
(c) Homeomorphisms preserve quasi-compactness. W_m compact by Lemma 9.8. OK.
(d) V_n = {n} x ([-1,-1/2) u (1/2,1]) open in {n} x D^1, contains {n} x dD^1; Cor 8.17. p(n,0) notin O because p is injective on open cells and p^{-1}(p(n,0)) = {(n,0)}. K_n subset closed ball of radius 2/n, so in B(0,delta) for 2/n < delta. OK.
(e) Need phi(w) = 0 and that phi^{-1}(K_m) contains (or is) some circle p({n} x D^1) - i.e. phi maps circles to circles. OK.
(i) OK. (ii) OK. (iii) none.

---

## Problem 11 (K) Neighbourhood retraction

(a) Classes of ~: {x} u f^{-1}(x) for x in X, and singletons (j,v) with v interior. U~ contains X and J x dD^n (n>=1, 0 notin dD^n), so it is saturated; open in coproduct. Lemma 8.16. OK.
(b) r~ continuous (J discrete), on fibre {x} u f^{-1}(x) equals x (a/||a|| = a for a in dD^n). Restriction of p to saturated open set is quotient onto O. r o p|_X = id. OK.
(c) (1-t)v + tv/||v|| = lambda v, lambda = 1-t+t/||v|| >= 1, norm (1-t)||v|| + t in (0,1]. On boundary a: R~((j,a),t) = (j,a). So p o R~ constant on fibres of p|_U~ x id. Prop 8.14 ([0,1] locally compact) makes p|_U~ x id a quotient map; universal property gives continuous R (into Y, landing in O, so continuous into O). R_0 = id, R_1(O) subset p(X) (v/||v|| in dD^n), R_t = id on p(X). OK.
(d) p(x) != p(y) => x != y (Lemma 8.15(i) or r o p|_X = id); r^{-1}(O_x), r^{-1}(O_y) disjoint open in O hence in Y. OK.
(i) OK. (ii) (c) is on the long side but fine. (iii) none.

---

## Problem 12 (L) RP^n from RP^{n-1}

(a) chi_n = q_n o (x -> (x, sqrt(1-||x||^2))), the vector has norm 1. i_n by universal property. On dD^n: chi_n(x) = [x,0] = i_n(q_{n-1}(x)). OK.
(b) i_n injective: (x,0) = lambda(y,0). chi_n on open disk: norm-1 reps with last coord > 0 force lambda = 1. Image: classes with x_{n+1} != 0 = complement of i_n(RP^{n-1}). OK.
(c) Universal property of the pushout; set-level Lemma 8.15 + (b). OK.
(d) M well defined (scale invariant), continuous (universal property), injective (M[x] is orthogonal projection onto Rx, image Rx). R^{(n+1)^2} Hausdorff. OK.
(e) RP^{n-1} = q_{n-1}(S^{n-1}) quasi-compact; RP^{n-1} disjoint-union D^n quasi-compact; quotient image quasi-compact; Def 8.1(iii) with (d). OK.
(i) Missing (minor): "a finite disjoint union of quasi-compact spaces is quasi-compact" is not in BYS (the hint asserts it). Also q_{n-1}(S^{n-1}) = RP^{n-1} is only in Use. (ii) OK. (iii) none. Note naming clash: "phi" here is the attaching map, "Phi" the induced map, and "varphi" in Problem 6 is something else - fine.

---

## Problem 13 (M) Closures of cells

(a) chi_j continuous into X (X_n subspace), quasi-compact image, X Hausdorff (Lemma 9.9), so compact, closed by Def 8.1(i). OK.
(b) e subset chi_j(D^n) closed => cl e subset chi_j(D^n); chi_j(D^n) = chi_j(cl D°) subset cl chi_j(D°) for n>=1; n=0: D^0 = D°^0. OK.
(c) chi_j(D^n) = e u chi_j(dD^n), chi_j(dD^n) subset X_{n-1} (square commutes). OK.
(d) cl e compact -> finite subcomplex Y (Thm 9.13). An open m-cell e' meeting Y at y: y in Y_m \ Y_{m-1}, union of open m-cells of X; cells disjoint so e' subset Y. So e' among the finitely many cells of Y. OK.
(i)-(iii) OK.

---

## Problem 14 (N) Surfaces, Euler characteristic

(a) Torus: 1 vertex, 2 edges, 1 face, chi = 0.
(b) Klein: (0,0)~(1,1), (1,0)~(0,1) (from s=0,1) and (0,0)~(1,0), (0,1)~(1,1): all four corners one class. Edges: bottom~top (reversed), left~right. chi = 1-2+1 = 0.
(c) Mobius: {(0,0),(1,1)}, {(0,1),(1,0)}; edges: left~right, bottom, top: 3. chi = 2-3+1 = 0.
(d) RP^2 square: vertices {(1,1),(-1,-1)}, {(1,-1),(-1,1)}; edges top~bottom, left~right; chi = 2-2+1 = 1 = chi(RP^2). OK.
(e) chi(S^2) = 2 != 0. chi(M) = 0 = chi(S^1), consistent. OK.
(i) OK. (ii) OK. (iii) The Klein bottle relation given is (s,0)~(1-s,1), (0,t)~(1,t): this is a standard Klein bottle word (a b a b^{-1} type: one pair same direction, one pair reversed). Correct. To check in phase 2 the solution's boundary word.

---

## Problem 15 (O) RP^infinity

(a) Closed F in RP^n is closed in RP^infty: F cap RP^m closed for m<=n (subspace of RP^n via iterated closed embeddings) and m>n (F closed in RP^n closed in RP^m). Converse by definition. CW: X_n = RP^n, attaching via Problem 12 (and RP^0 = point = 0-cell attached to empty), weak topology by definition. OK.
(b) Cor 10.1 applied to the 1-term chain sigma: sigma = incl o tau, so sigma(Delta^m) subset RP^p. (Alternatively Thm 9.13 + Lemma 9.9.) OK.
(c) Prop 10.12. OK. (d) Thm 11.9, k = n+1: Z (n=0), Z/2 (n odd), 0 (n even > 0). OK.
(e) d_j only involves X_j, X_{j-1}, X_{j-2}; same as for RP^k (j<=k). Complex Z <-0- Z <-2- Z <-0- ...; same answer. OK.
(i) For (b) via Thm 9.13 one needs Lemma 9.9 (not in this BYS; Cor 10.1 route is fine). (ii) OK. (iii) The H_n(RP^k) table as stated is correct (Z for n=0 and n=k odd; Z/2 for n odd, 0<n<k; 0 otherwise). d_j = +-(1+(-1)^j): d_1 = 0, d_2 = +-2: correct.

---

## Problem 16 (P) Vanishing; H_n(X_n) free

(a) Lemma 10.5 (all k) + disk: 0 for k != n, Z[J_n] for k = n (n=0 via point). OK.
(b) Induction on n-m; base (a); step: triple X_m in X_{n-1} in X_n, outer terms vanish (n-1 > m when n-m >= 2; k>n => k>n-1 and k != n; k<=m => k != n), Ex 4.5. OK.
(c) m = -1. OK.
(d) d_{n-1} d_n = j' (delta' j) delta = 0. j injective as H_{n-1}(X_{n-2}) = 0 by (c); so ker d_n = ker delta = image of H_n(X_n) (exactness), injective as H_n(X_{n-1}) = 0 by (c). n=0, X_{-2}: convention X_{-2} = empty needed (cosmetic). OK.
(e) ker d_n subset Z[J_n] free. H_N(X) = H_N(X_N). OK.
(i) OK. (ii) OK. (iii) To check: Lemma 10.10 and 10.4 numbers vs notes; "the notes state Lemma 10.5 for k=n" claim.

---

## Problem 17 (Q) Euler characteristic

(a) dim C_n = dim Z_n + dim B_{n-1}; dim Z_n = dim H_n + dim B_n; B's cancel (B_{-1} = 0 = B_N). OK.
(b) Apply to cellular complex over k, Cor 10.6 dims |J_n|, Thm 10.7. OK.
(c) S^m: both sides 1 + (-1)^m. OK.
(d) Inclusion-exclusion on cell counts per dimension. OK.
(e) Double sum factorises; torus 0 = 0*0 = 1-2+1. OK.
(i) OK (C_n = 0 for n<0 implicit). (ii) OK. (iii) none.

---

## Problem 18 (R) Vanishing differentials

(a) S^n (n>=2): C_0 = Z, C_n = Z, rest 0; all d = 0; H_0 = Z, H_n = Z. Matches Thm 4.24. OK.
(b) d_1 = m; cellular H_0 = Z/m; Thm 2.16 + Thm 10.7: Z/m = Z => m = 0. OK.
(c) CP^k: H_{2i} = Z for 0<=i<=k, else 0. OK.
(d) C_{n-1} = 0 = C_{n+1}, H_n = C_n = Z[J_n]. All-even: for odd n, J_n empty. OK.
(e) S^2xS^2: Z, 0, Z^2, 0, Z. CP^2: Z, 0, Z, 0, Z. S^2 v S^4: Z, 0, Z, 0, Z. OK.
(i)-(iii) OK. Note: the S^2 v S^4 CW structure with "attached by constant maps" is right.

---

## Problem 19 (S) Thm 11.4 in degree 1: graphs

(a) Generator (1,-1) of rH_0(S^0). id: 1. swap: (1,-1) -> (-1,1): -1. Constants: [c]-[c] = 0: 0. OK.
(b) q: X_0 -> X_0 u {*}; q_beta: beta -> p (point of D^0), all else -> *; h_0(p) = s, h_0(*) = -s. g(+-1) = h_0 q_beta(chi_alpha(+-1)).
 - neither endpoint = beta: g constant: 0.
 - end chi(1) = beta only: g(1)=s, g(-1)=-s: id if s=1, swap if s=-1: degree s.
 - start chi(-1) = beta only: g(-1)=s, g(1)=-s: degree -s.
 - loop (both = beta): constant: 0 = s(1-1).
 So d_{alpha beta} = s([beta = end] - [beta = start]); d_1 e_alpha = s(e_end - e_start), s depends only on h_0. OK.
(c) Edges e_i from v_i to v_{i+1} (cyclic): d e_i = s(v_{i+1}-v_i); H_0 = Z^k/(sum-zero) = Z; ker: all coefficients equal, H_1 = Z generated by sum e_i. k=1: loop, d=0, same answer. OK.
(d) Theta: d(a)=d(b)=d(c)=s(y-x); H_1 = ker = Z^2, basis a-b, b-c. H_0 = Z. OK.
(e) H_0 = Z^V/im d_1 = Z, so rank im = V-1 (rank additivity), rank ker = E-V+1, ker free; no 2-cells so H_1 = ker d_1. OK.
(i) Missing small fact in (e): "connected graph => path-connected" (needed for Thm 2.16 as stated in BYS for path-connected X); either define "connected" combinatorially or add the fact. In (c), the orientations of the edges of Example 9.6(ii) are not specified (answer independent of them). (ii) OK. (iii) none.

---

## Problem 20 (T) Degree-2 and degree-3 attachments

(a) chi_alpha|_{dD^2} = phi (into X_1). q: X_1 -> X_1/X_0 collapses one point: bijective quotient, homeo. q_beta: inverse of the homeo D^1/dD^1 -> X_1/X_0 induced by chi (only one 1-cell). h_1 homeo. psi = h_1 q_beta q is a homeomorphism independent of the 2-cell; deg(psi phi) = deg psi deg phi, deg psi = eps = +-1. OK.
(b) 0 -> Z^2 --(2eps 3eps)--> Z --0--> Z -> 0. OK.
(c) H_0 = Z, H_1 = Z/(2Z+3Z) = 0, H_2 = Z generated by 3e_a - 2e_b (sign eps irrelevant). OK.
(d) X_1: Z, Z. X_1 u e_a: Z, Z/2, 0. X_1 u e_b: Z, Z/3, 0. OK.
(i) The hint's claim that D^1/dD^1 -> X_1/X_0 is a homeomorphism needs "continuous bijection quasi-compact -> Hausdorff" (Def 8.1(iii), not in this BYS) or the bijective-quotient fact (given). Fine. (ii) OK. (iii) none.

---

## Problem 21 (U) Klein bottle

(a) From (0,0) ccw: bottom (0,0)->(1,0): a; right (1,0)->(1,1): b; top (1,1)->(0,1): points (1-u,1) ~ (u,0), u: 0->1, i.e. a forwards: a; left (0,1)->(0,0): (0,t) ~ (1,t), t decreasing: b^{-1}. Word a b a b^{-1}. All corners at v, so it closes up. Agrees with hint.
(b) Exponent sums a:2, b:0. d_2(e^2) = 2 eps a, d_1 = 0.
(c) H_0 = Z, H_1 = Z^2/<(2,0)> = Z/2 + Z, H_2 = 0 (d_2 injective), H_n = 0 for n>2.
(d) T: H_1 = Z^2, H_2 = Z: not homotopy equivalent; chi(K) = chi(T) = 0 so chi cannot distinguish them.
(i) OK (Fact W supplied). (ii) OK. (iii) none in the statement; consistent with Problem 14's relation. To check in phase 2: whether "Thm 3.6" is the right number for Hurewicz, and whether the notes' torus computation uses the word vwv^{-1}w^{-1} and "a_v = a_w = 0".

---

## Problem 22 (V) Two quotients of S^2

(a) X: word mm^{-1}, exponent sum 0, d_2 = 0, d_1 = 0: H_0 = H_1 = H_2 = Z. OK.
(b) theta in [0,pi]: c forwards; theta in [pi,2pi]: e^{i theta} ~ e^{i(theta-pi)}, theta-pi increasing in [0,pi]: c forwards. Word cc. d_2(e_+-) = 2 eps c. Same sign: Thm 11.4's map depends only on chi|_{dD^2}, which is the same quotient map for both cells (and the same h_1, q, q_beta). OK.
(c) H_0 = Z, H_1 = Z/2, H_2 = ker(x,y -> 2eps(x+y)) = Z, generator e_+ - e_-. OK.
(d) Y_1 u e_+: Z <-0- Z <-2- Z: Z, Z/2, 0. Thm 11.9 k=2: Z, Z/2, 0. OK.
(i)-(iii) OK.

---

## Problem 23 (W) Local degrees

(a) m = 1 in Prop 11.8. OK.
(b) Def 11.7 only uses f|_{U_i}: (U_i, U_i\u_i) -> (V, V\v) (and f(U_i\u_i) subset V\v since u_i is the only preimage of v in U_i). OK.
(c) F^{-1}(N) = {N, -N}; U_+ = {x_n>0}, U_- = {x_n<0}, V = U_+; F|_{U_+} = id, F|_{U_-} = r. Local degree at N: = that of id at N = deg id = 1; at -N: = that of r at -N (r^{-1}(N) = {-N}, r(U_-) = U_+) = deg r = -1 (Cor 6.9). deg F = 0.
(d) F(S^n) subset D_+ contractible (homotopy H well-defined: denominator 0 only at t=1/2, x=-N notin D_+); F_* factors through rH_n(D_+) = 0; deg F = 0. OK.
(i) OK. (ii) STATEMENT ISSUE (cosmetic): (b) is stated for f, g "satisfying the setup with the same u_i, U_i, V", i.e. with the same preimage list f^{-1}(v) = g^{-1}(v). In (c) it is applied (per Use) to F vs id and F vs r, whose preimage sets of N differ ({N,-N} vs {N} or {-N}). The needed statement is the single-index version: "if u in U with f^{-1}(v) cap U = {u} = g^{-1}(v) cap U, f(U),g(U) subset V and f|_U = g|_U then the local degrees at u agree". Rephrase (b). (iii) none.

---

## Problem 24 (X) Cellular differential of RP^n; RP^n/RP^m

(a) For x in U_1, [x] = chi_n(x_1..x_n) (x has norm 1 and x_{n+1} = sqrt(1-sum x_i^2) > 0); for x in U_2, [x] = [-x] = chi_n(-x_1..-x_n). f|_{U_2}(tau x) = f|_{U_2}(-x) = (x_1..x_n) = f|_{U_1}(x). Compose with h_n. OK.
(b) k_2 tau_* g_1 = a_* k_1 g_1 = a_* j_1(1) = j_2 a_*(1) = (-1)^{n+1} j_2(1) = (-1)^{n+1} k_2 g_2; k_2 iso => tau_* g_1 = (-1)^{n+1} g_2. Then (F|_{U_1})_* g_1 = (F|_{U_2})_* tau_* g_1 = (-1)^{n+1} deg F|_{u_2} 1_V, so deg F|_{u_1} = (-1)^{n+1} deg F|_{u_2} (equivalently with roles swapped). Uses F(U_1) = F(U_2) = V. OK.
(c) F|_{U_1} homeomorphism of pairs (U_1,U_1\u_1) -> (V,V\v), so local degree +-1. Changing h_n to rho o h_n with deg rho = -1 flips it - this needs "rho_*(1_V) = deg(rho) 1_{rho V}" for local generators, which is NOT stated in BYS (provable as in (b) by functoriality, but it is an extra step). Simpler: no choice needed: deg F = deg F|_{u_1}(1+(-1)^{n+1}) with deg F|_{u_1} = +-1, and Remark 11.6 / sign irrelevance. deg F = 2 (n odd), 0 (n even). Cellular complex of RP^k: Z in degrees 0..k, d_j = 0 (j odd), +-2 (j even). Note d_1 comes from n = 0, outside the n>=1 setup; it is 0 by Problem 19(b) (one 0-cell). OK.
(d) RP^2: Z, Z/2, 0. RP^3: Z, Z/2, 0, Z. Matches Thm 11.9.
(e) RP^4/RP^1: cells 0,2,3,4; d_4 = +-2, d_3 = 0, d_2 = 0: H = Z, 0, Z, Z/2, 0.
    RP^3/RP^1: cells 0,2,3; d_3 = 0, d_2 = 0: H = Z, 0, Z, Z.
    General (1 <= m < n): H_0 = Z; H_i = 0 for 1<=i<=m; H_{m+1} = Z if m odd or m+1 = n, Z/2 if m even and m+1 < n; for m+2 <= i <= n-1: Z/2 (i odd), 0 (i even); H_n = Z if n odd (or n = m+1), 0 if n even and n >= m+2; H_i = 0 for i > n.
(i) (c): see above; small missing fact about how local generators transform under a homeomorphism (or rephrase "why possible?"). (ii) OK. (iii) none found. Coordinates: Problem 23 indexes S^n subset R^{n+1} by x_0..x_n, Problem 24 by x_1..x_{n+1}: cosmetic inconsistency between consecutive problems.

---

## Phase 1 summary of statement-level findings (before reading solutions)

- No mathematical error found in any stated definition or result in problems.tex. Signs in (7.1), (7.2), Def 5.11 direction claims, the Klein bottle relation/word, the RP^k cellular differentials and homology table, and the RP^n local-degree setup all check out.
- Minor sufficiency gaps: P12(e) finite disjoint union of quasi-compact spaces is quasi-compact (only in hint); P19(e) connected => path-connected for graphs; P24(c) transformation of local generators under a homeomorphism (for "why possible?").
- Statement issues: P23(b) is phrased with identical preimage lists but is used in (c) with different ones (rephrase per-index). P1 boundary formula for affine simplices written without "m>=1". P23/P24 coordinate indexing differs.
- Claims about the notes to verify in phase 2: (7.1) as printed; Lemma 7.5's inequality; Def 5.11 sign vs "chain homotopy from id to u"; "Thm 7.6, which is Thm 6.17"; Remark 11.5; Def 8.1 (i)-(iii) numbering; Thm 3.6 (Hurewicz?); notes' torus word and "a_v=a_w=0"; Lemma 10.5 stated only for k=n; Lemma 10.4/10.10 numbers; Example 8.10/Prop 8.8/Cor 8.9; Lemma 8.18; Def 9.4/9.10; Cor 6.3/6.5/6.9/6.10; Thm 10.9; Example 9.6; Def 10.15/Thm 10.16; "Exercise 12.5", "Exercise 6.1", "Exercise 6.3", "Exercise 7.2", "Exercise 2.4".
