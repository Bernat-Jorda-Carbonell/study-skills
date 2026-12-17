# Phase 1: independent solutions, Problems 1-14 (written before opening any solution file)

Conventions: "Before" = the problem's Before-you-start block. "Sufficient" = the Before block (plus blocks it points to, plus standard undergraduate facts) suffices. "Doable" = each step fits in about 5 minutes.

---

## Problem 1 (Saturated sets)

(a) (i)=>(iv). U = q^{-1}(V). If x in U and q(x') = q(x), then q(x') = q(x) in V, so x' in q^{-1}(V) = U.
(b) (iv)=>(ii). U subset of q^{-1}(q(U)) always. Conversely, x' in q^{-1}(q(U)) means q(x') = q(x) for some x in U; by (iv), x' in U.
(c) (ii)=>(i): take V = q(U). (ii)=>(iii): U = q^{-1}(q(U)) = union over y in q(U) of q^{-1}(y). (iii)=>(ii): if U = union over y in S of q^{-1}(y) = q^{-1}(S), then U is saturated, so (i)=>(iv)=>(ii). (A direct route also works: q(U) = S intersected with q(X), and q^{-1}(S intersected with q(X)) = q^{-1}(S) = U.) Empty fibers (y not in the image) do no harm.
(d) X \ q^{-1}(V) = q^{-1}(Y \ V), so X \ U is saturated. Image, for q surjective and U saturated: if y is not in q(U), pick x with q(x) = y; then x is not in U, so y is in q(X \ U). If y = q(x) with x not in U and y were in q(U), then x would be in q^{-1}(q(U)) = U, a contradiction.
(e) Fibers: omega^{-1}(1) = {0,1}; omega^{-1}(e^{2 pi i s}) = {s} for 0 < s < 1. These cover S^1 (omega is onto). [0,1/2): contains 0 but not 1, so not saturated. {0,1}: a fiber, so saturated. (0,1): a union of singleton fibers, so saturated.

Sufficiency: yes. Correctness: yes.
Statement issue (minor): in (d), "and that if q is surjective then q(X\U) = Y\q(U)" can be read without the saturation hypothesis, and then it is false (omega, U = {0}: omega(I\{0}) = S^1, but S^1 \ omega({0}) = S^1 \ {1}). The Problem 2 Before block states it correctly ("for surjective q and saturated U"). Suggested wording: "and that if moreover q is surjective then ...".

## Problem 2 (Prop 3.60)

(a) q^{-1}(q(U)) = U is open, so q(U) is open, because q is a quotient map.
(b) q^{-1}(V) is saturated (by definition) and open, so q(q^{-1}(V)) = V is open (surjectivity). Together with continuity, this makes q a quotient map.
(c) (=>) A quotient map detects closed sets by complements: q^{-1}(Y\K) = X\q^{-1}(K). For C saturated and closed, q^{-1}(q(C)) = C is closed, so q(C) is closed. (<=) For U saturated and open, C = X\U is saturated and closed (1(d)), and q(C) = Y\q(U) (1(d), surjective) is closed. So q(U) is open, and (b) gives that q is a quotient map.

Sufficiency: yes. No issues.

## Problem 3 (Prop 3.62(a)-(d))

(a) A composite of surjections is surjective, and a composite of continuous maps is continuous. (q o p)^{-1}(V) = p^{-1}(q^{-1}(V)) open => q^{-1}(V) open (p is a quotient map) => V open (q is a quotient map).
(b) Quotient maps are surjective, so q is bijective. For injective q, every subset U is saturated: q^{-1}(q(U)) = U. For U open, q(U) is open, and (q^{-1})^{-1}(U) = q(U). So q^{-1} is continuous, and q is a homeomorphism.
(c) q^{-1}(Y\K) = X\q^{-1}(K), then apply the definition.
(d) V subset of q(U) => q^{-1}(V) subset of q^{-1}(q(U)) = U => (q|_U)^{-1}(V) = U intersected with q^{-1}(V) = q^{-1}(V). This set is open in U, and U is open in X, so it is open in X. Hence V is open in Y, and V = V intersected with q(U) is open in q(U). q|_U : U -> q(U) is continuous by Cor 3.10, and surjective trivially. The other half of "quotient" (V open in q(U) => preimage open) is continuity.

Sufficiency: yes. Correctness: yes.
Cosmetic: the enumerate already prints (a)-(d), and each item starts again with "(a)", "(b)", ..., so the PDF shows "(a) (a) Let p...". Item (c) reads "(c) Prove (c) by taking complements", which is circular-looking. Better: "(c) Prove Prop 3.62(c) by taking complements."

## Problem 4 (saturation cannot be dropped)

(a) U = [0,1) = I intersected with (-1,1), so U is open in I. omega(U) = S^1, since omega(I) = S^1 and omega(1) = omega(0). U is not saturated: 0 is in U and omega(1) = omega(0), but 1 is not in U (criterion (iv)).
(b) W = U intersected with (-1,1/2), so W is open in U. omega|_U is injective, so every subset of U is saturated for omega|_U.
(c) omega(W) = {e^{2 pi i s} : 0 <= s < 1/2} has Im >= 0. The point e^{-2 pi i delta}, for 0 < delta < 1/2, has Im = -sin(2 pi delta) < 0, so it is not in omega(W). As delta -> 0 it tends to 1. So no S^1 intersected with B_eps(1) lies in omega(W), although 1 = omega(0) is in omega(W). Hence omega(W) is not open.
(d) omega|_U : U -> S^1 is continuous and surjective, and W is saturated and open with a non-open image. Prop 3.60 then says omega|_U is not a quotient map.

Sufficiency: yes (sin > 0 on (0, pi) is standard). No issues.
Note: the Before block lists Lee Prop 3.62(d) but (a)-(d) never use it; it is only motivation. Fine.

## Problem 5 (right inverses)

(a) y = f(s(y)), so f is surjective. f^{-1}(V) open => s^{-1}(f^{-1}(V)) = (f o s)^{-1}(V) = V open. With continuity, f is a quotient map.
(b) omega o h = (omega o s) o omega = omega. For 0 < t < 1 the fiber of omega(t) is {t}, so h(t) = t.
(c) t_n = 1/n -> 0 (n >= 2). h(t_n) = t_n -> 0, and h(t_n) -> h(0) by continuity (h = s o omega). Limits are unique in the Hausdorff space I, so h(0) = 0. Similarly 1 - 1/n -> 1 gives h(1) = 1.
(d) h(0) = s(omega(0)) = s(omega(1)) = h(1), so 0 = 1, a contradiction.

Sufficiency: yes. No issues.

## Problem 6 (closed map lemma; I/(0~1) = S^1)

(a) A closed in X => compact (4.36(a)) => F(A) compact (4.32 applied to F|_A) => closed in Y (4.36(b)).
(b) Prop 3.69 (closed continuous map).
(c) I is compact (Heine-Borel). S^1 is Hausdorff (a subspace of R^2). omega is continuous and surjective. By (b), omega is a quotient map. Surjectivity of omega (polar form) is standard, though it is not stated explicitly in the Before block.
(d) omega(s) = omega(s') iff s = s' or {s,s'} = {0,1}, iff s ~ s'. Thm 3.75 with q_1 the projection (a quotient map by definition) gives phi with phi([s]) = e^{2 pi i s}.

Sufficiency: yes ("subspace of Hausdorff is Hausdorff" is standard and mentioned in Use). No issues.

## Problem 7 (R/Z-translation = S^1)

(a) exp is continuous, and epsilon(I) = omega(I) = S^1.
(b) omega^{-1}(U) = {s in I : epsilon(s) in U} = epsilon^{-1}(U) intersected with I, which is open in I. omega is a quotient map, so U is open. With (a), epsilon is a quotient map.
(c) epsilon(x) = epsilon(y) iff x - y in Z, iff x ~ y. Thm 3.75.

Sufficiency: yes. No issues.

## Problem 8 (B^n / S^{n-1} = S^n): formula checked by computation

Write r = |x|.
(a) The components are continuous (sqrt on [0, infinity), 1 - r^2 >= 0 on the closed ball). |q(x)|^2 = 4(1-r^2) r^2 + (2r^2-1)^2 = 4r^2 - 4r^4 + 4r^4 - 4r^2 + 1 = 1. Checked.
(b) The last coordinate 2r^2 - 1 = 1 iff r = 1, and then the first block is 2 * 0 * x = 0. So q(x) = N iff |x| = 1. Checked.
(c) Equal last coordinates give |x| = |y| = r < 1. Then 2 sqrt(1-r^2) x = 2 sqrt(1-r^2) y with sqrt(1-r^2) != 0, so x = y. Checked.
(d) Given (z,w) in S^n with w < 1, put x = z / sqrt(2(1-w)). Then |x|^2 = (1-w^2)/(2(1-w)) = (1+w)/2 < 1, and 1 - |x|^2 = (1-w)/2, so 2 sqrt(1-|x|^2) = sqrt(2(1-w)). Hence q(x) = (z, 2(1+w)/2 - 1) = (z, w). The case w = -1 gives z = 0, x = 0, q(0) = (0,-1). By (b), q(B^n) is a subset of S^n \ {N}, so equality holds. Checked.
(e) Bb^n is compact and S^n is Hausdorff. q is onto, since N = q(S^{n-1}) needs n >= 1, which is stated. So q is a quotient map by Lemma 4.50. Fibers: q^{-1}(N) = S^{n-1}, and singletons in B^n. This is exactly the partition for Bb^n/S^{n-1}, and Thm 3.75 gives the homeomorphism.

Sufficiency: yes. Formula correct, hint correct.

## Problem 9 (C S^n = Bb^{n+1})

(a) F is continuous (scalar multiplication). |sx| = s <= 1. Onto: 0 = F(x,0) for any x (S^n is nonempty), and y != 0 equals F(y/|y|, |y|).
(b) S^n is compact (closed and bounded) and I is compact, so S^n x I is compact (4.36(d)). Bb^{n+1} is Hausdorff. Lemma 4.50.
(c) Taking norms in sx = s'x' gives s = s'. If s = 0, both points map to 0. If s > 0, then x = x'. Conversely the condition clearly gives equal images. This matches the partition {S^n x {0}} together with the singletons. Thm 3.75 gives phi with phi o pi = F.
(d) phi(j(x)) = phi(pi(x,1)) = F(x,1) = x.

Sufficiency: yes. The statement does not say n >= 0, but this is implicit. No issues.

## Problem 10 (S S^n = S^{n+1}): formula checked by computation

(a) |G|^2 = sin^2(pi t) |x|^2 + cos^2(pi t) = 1. Continuity is clear.
(b) G(x,0) = (0, -1) = S and G(x,1) = (0, -cos pi) = (0,1) = N. So the images are the singletons {S} and {N}.
(c) For t in (0,1), cos(pi t) lies in (-1,1) (strictly decreasing bijection), so the image avoids N and S. Injective: equal last coordinates force t = t'; then sin(pi t) > 0 forces x = x'. Onto S^{n+1} \ {N,S}: these are exactly the points with |w| < 1, because w = +-1 iff z = 0. Put t = arccos(-w)/pi in (0,1). Then sin(pi t) = sqrt(1-w^2) > 0 (sin >= 0 on [0,pi]), and x = z/sqrt(1-w^2) has |x| = 1. Checked: G(x,t) = (z,w).
(d) G is onto, compact to Hausdorff, so a quotient map. Identifications: the two ends go to the distinct points S != N, and interior points never collide with the ends. So G makes exactly the identifications of SX. Thm 3.75.

Sufficiency: yes (sin >= 0 on [0,pi], sin^2 + cos^2 = 1). Formula and hint correct.

## Problem 11 (wedge of Hausdorff spaces is Hausdorff)

(a) The fibers of q are P and the singletons {x}, x not in P. A union of fibers either misses P or contains P. Conversely, if U meets P at p_alpha, then criterion (iv) (q(p_beta) = q(p_alpha)) forces P to lie in U. For disjoint saturated U and V: q(u) = q(v) with v in V forces u in V, which contradicts disjointness.
(b) For alpha != beta, take U = X_alpha \ {p_alpha} and V = X_beta \ {p_beta}. These are open in X_alpha and X_beta (2.38(a)), hence open in the disjoint union (definition, or 3.42(b)). They avoid P, so they are saturated, and they are disjoint. q(U) and q(V) are open (3.60) and disjoint (a). For alpha = beta, take disjoint open U containing x and V containing y in X_alpha, minus p_alpha. Same argument.
(c) Take disjoint open U containing x and V containing p_alpha in X_alpha. Then p_alpha is not in U, so U already avoids P. V' = V union (union over beta != alpha of X_beta) is open (definition of the disjoint-union topology), contains P (so it is saturated), and is disjoint from U.
(d) Every point of W is * or q(x) for a unique x not in P, because q is injective off P. A pair of distinct points therefore either has both non-* (type (b)) or has one equal to * (type (c)).

Sufficiency: yes. Minor: in (b) the hint "replace them by U\{p_alpha}" needs {p_alpha} closed (2.38(a)), which is listed. In (c) the hint's U never needs shrinking. Correct.
Edge case (cosmetic): an empty index set makes "* = q(P)" meaningless. This is harmless.

## Problem 12 (S^1 v S^1 = figure eight): maps checked by computation

(a) |f_+(z) - i| = |-iz| = 1 and f_+(1) = 0. Inverse: solving p = i - iz gives z = (i-p)/i = 1 + ip. Check: |1 + ip| = |i(p - i)| = |p - i| = 1, and f_+(1+ip) = i - i - i^2 p = p. f_-: |f_-(z) + i| = |iz| = 1, f_-(1) = 0, inverse p -> 1 - ip. Checked.
(b) For p = a + bi: |p-i|^2 - |p+i|^2 = (b-1)^2 - (b+1)^2 = -4b. Both equal to 1 gives b = 0, then a^2 + 1 = 1, so a = 0. And 0 lies in both circles. Checked.
(c) Continuity: Thm 3.41 (f_+- are polynomial). Onto: E = C_+ union C_-. If Phi(u) = Phi(v) with u != v, they lie in different copies (injectivity of each f), so Phi(u) is in C_+ intersected with C_- = {0}, and u = v = 1 in their respective copies.
(d) S^1 disjoint-union S^1 is compact (4.29, with the copies compact subsets via the embeddings) and E, a subspace of C, is Hausdorff. Lemma 4.50 then makes Phi a quotient map with the same identifications as the wedge quotient map. Thm 3.75.

Sufficiency: yes. The Before block lists Prop 3.62(a), which is not needed (harmless). Formulas correct.
Citation caveat (cannot check from the sheet): whether Lee's figure eight is the union of circles centred at +-i (rather than at +-1) is not verifiable here. Mathematically, any choice works.

## Problem 13 (R with Z collapsed = countable wedge of circles)

(a) p is continuous (3.41) and onto. Closed: C_n = C intersected with I_n is closed in I_n (3.42(a)), hence compact, hence closed in R. More directly, closed in the closed subspace I_n gives closed in R. For y not in p(C): (y-1, y+1) meets I_n only for y-2 < n < y+1, so for at most 3 integers. Removing the finitely many closed sets C_n for those n leaves an open interval around y that misses p(C). So p is closed, and Prop 3.67 makes it a quotient map. Checked.
(b) pi o p (t) = pi o p (t') iff p(t) = p(t') or both p(t), p(t') are in Z. p is injective except that each integer m appears twice (as the left end of I_m and as the right end of I_{m-1}), and those copies lie in p^{-1}(Z) anyway. So the only non-trivial fiber is the set of all endpoints. pi o p is a quotient map by 3.62(a).
(c) Each omega_n is compact to Hausdorff and onto, so a quotient map (4.50). The disjoint union of the omega_n is a quotient map (3.62(e)), and c is one by definition, so Omega is a quotient map (3.62(a)). omega_n(t) = 1 iff t is in {n, n+1}, and omega_n is injective on (n, n+1) with values != 1. Different n land in different copies. So the fibers are: all endpoints, and singletons.
(d) Thm 3.75.

Sufficiency: yes. For compactness of C_n one needs Prop 4.36(a), which is listed only in Problem 6, and Problem 13 points to Problem 6 only for 4.50 and 3.75. This is minor, because "closed in a closed subspace is closed" avoids it.
Citation inconsistency (COSMETIC, check): Problem 13 cites "Lee Prop 3.67: a continuous surjective map that is open or closed is a quotient map", while Problem 6 cites the same fact as "Lee Prop 3.69(b)". At least one numbering may be wrong, or Lee states it twice. Make them consistent.

## Problem 14 (one-cell attachment, collapse the base: S^n)

(a) For C closed: if C misses A, then q^{-1}(q(C)) = C. If C meets A, then q^{-1}(q(C)) = C union A. Both are closed, so q(C) is closed (3.62(c)).
(b) q is a closed quotient map and Z is compact Hausdorff, so Z/A is Hausdorff (Thm 4.57). Mathematically, all three conditions in Thm 4.57 are indeed equivalent for compact Hausdorff X. (A A-nonempty caveat is inherited from (a).)
(c) A disjoint-union Bb^n is compact (4.29), so Z = Q(A disjoint-union Bb^n) is compact (4.36(e)). Q(A) is closed (3.77(a)) and nonempty. So (b) applies to Z/Q(A).
(d) g = q o Q|_{Bb^n} is continuous. By 3.77(c), Z = Q(A) disjoint-union Q(B^n). For b in S^{n-1}, Q(b) = Q(phi(b)) is in Q(A), so g(b) = * (S^{n-1} is nonempty since n >= 1). For b in B^n, Q(b) is not in Q(A) (3.77(c)), and q is injective off Q(A). Q is injective on B^n (3.77(b)). Hence g is onto, with g(b) = g(b') iff b = b' or both are in S^{n-1}. Bb^n is compact and Z/A is Hausdorff, so g is a quotient map (4.50), with the same identifications as Bb^n -> Bb^n/S^{n-1}. Thm 3.75 and Problem 8 give Z/A = S^n.

Sufficiency: yes. Minor: the Use for (c) cites Ex 4.29, which is not in Problem 14's Before block (it is in Problem 12). Thm 3.41 or continuity of Q restricted to Bb^n is implicit (fine).
Citation caveat (cannot check from the sheet): "Hatcher p. 10" for the X^n/X^{n-1} statement. In Hatcher Ch. 0, the quotient X^n/X^{n-1} remark is in the "Quotients" paragraph of "Operations on Spaces", and I believe it is on p. 8, with wedge sums on p. 10. Worth checking.

---

## Phase 1 summary

- No false mathematical claims found in Problems 1-14. Every explicit formula (P8 q and its inverse, P10 G and its inverse, P12 f_+- and their inverses, P13 counting of intervals) was verified by direct computation.
- Statement issues: P1(d) scope of the saturation hypothesis for the image identity (MATH-wording); P3 duplicated or circular labels (COSMETIC).
- Citation and consistency issues: P6 vs P13 (Prop 3.69(b) vs Prop 3.67 for the same fact); P14 Hatcher page; P14 Use cites Ex 4.29, which is not in its Before block; P13 implicitly needs 4.36(a) (or "closed in closed is closed").
