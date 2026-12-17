# ===== verify-own-solutions-1-10.md =====
# Own solutions, Problems 1–10 (written before reading any solutions file)

Legend per sub-part: **Sol** = my solution; **(i) Suff** = were the Before-you-start (BYS) items enough; **(ii) Stmt** = correctness / ambiguity of statement, Use, Hints; **(iii) Time** = fits in 5 min?

---

## Problem 1 (Open = locally open; Munkres Ex. 13.1)

**(a)** Sol: y ∈ ⋃U_x ⇒ y ∈ U_x for some x ∈ A, and U_x ⊆ A, so y ∈ A.
(i) Suff: yes. (ii) OK. (iii) 1 min.

**(b)** Sol: x ∈ A ⇒ x ∈ U_x ⊆ ⋃U_y. Together with (a), A = ⋃_{x∈A} U_x.
(i) yes. (ii) OK. (iii) 1 min.

**(c)** Sol: {U_x}_{x∈A} is a subcollection of 𝒯 indexed by A; axiom (2) ⇒ union open. A = ∅: index set empty, empty union = ∅, also ∅ ∈ 𝒯 by axiom (1). Consistent with (a)/(b) (both vacuous).
(i) yes. (ii) OK. Rigour aside (not an error): "for each x fix one such set" is a choice over A (axiom of choice); it can be avoided by taking A' = ⋃{U ∈ 𝒯 : U ⊆ A}. Not worth adding at this level but a solutions rigour note could mention it. (iii) 2 min.

**(d)** Sol: A open, x ∈ A ⇒ U = A is open, contains x, U ⊆ A: a neighbourhood (Munkres sense) in A.
(i) yes. (ii) OK. (iii) 1 min.

---

## Problem 2 (𝒯_c topology, 𝒯_∞ not; Munkres Ex. 13.3)

**(a)** Sol: X − ∅ = X ⇒ ∅ ∈ 𝒯_c; X − X = ∅ countable ⇒ X ∈ 𝒯_c.
(i) yes. (ii) OK. (iii) 1 min.

**(b)** Sol: If every U_α = ∅ (including J = ∅) the union is ∅ ∈ 𝒯_c. Otherwise pick U_β ≠ ∅; then X − U_β ≠ X, so X − U_β is countable; X − ⋃U_α = ⋂(X − U_α) ⊆ X − U_β is countable (subset of countable).
(i) yes (De Morgan + subset-of-countable provided). (ii) OK; the parenthetical "every U_α is empty" silently covers J = ∅ — fine. Key step "U_β ≠ ∅ ⇒ X − U_β ≠ X ⇒ countable" is the one a student might skip. (iii) 3 min.

**(c)** Sol: Some U_i = ∅ ⇒ intersection ∅ ∈ 𝒯_c. Else each X − U_i ≠ X hence countable, and X − ⋂U_i = ⋃(X − U_i) is a finite union of countable sets, countable.
(i) yes. (ii) OK (n ≥ 1 implicit; fine). (iii) 2 min.

**(d)** Sol: U_1 = (−∞,0), U_2 = (0,∞). R − U_1 = [0,∞), R − U_2 = (−∞,0] infinite ⇒ U_1, U_2 ∈ 𝒯_∞. U_1 ∪ U_2 = R − {0}, complement {0}: finite, nonempty, ≠ R ⇒ ∉ 𝒯_∞. Axiom (2) fails.
(i) yes ("[0,∞) is infinite" trivial). (ii) OK. (iii) 2 min.

**(e)** Sol: X finite ⇒ X − U never infinite ⇒ 𝒯_∞ = {U : X − U = ∅ or X − U = X} = {X, ∅}: the indiscrete topology, a topology (also for X = ∅: {∅}).
(i) yes. (ii) OK; answer "yes, it is a topology". (Remark: in fact 𝒯_∞ is a topology iff X finite; sheet only does R and finite, consistent with "in general not".) (iii) 1 min.

---

## Problem 3 (rational endpoints; Munkres Ex. 13.8(a),(b))

**(a)** Sol: Each (a,b) ∈ ℬ is a basis element of the standard topology, hence open. Given U open, x ∈ U: by def. of generated topology ∃ (c,d) with x ∈ (c,d) ⊆ U. Density: q₁ ∈ (c,x), q₂ ∈ (x,d) rational; x ∈ (q₁,q₂) ⊆ (c,d) ⊆ U. Lemma 13.2 ⇒ ℬ is a basis for the standard topology.
(i) yes. (ii) OK. (iii) 3 min.

**(b)** Sol: (1) For x ∈ R pick rational q₁ ∈ (x−1,x), q₂ ∈ (x,x+1); x ∈ [q₁,q₂) ∈ 𝒞. (2) x ∈ [a,b) ∩ [c,d) = [max(a,c), min(b,d)); endpoints rational, max(a,c) ≤ x < min(b,d), so this set is in 𝒞; take B₃ = it.
(i) Suff: yes, but condition (1) needs density of Q (or integers/floor), and the Use line for (b) says only "definition of basis". (ii) Use line for (b) should also list density of Q. Hint only addresses condition (2). (iii) 3 min.

**(c)** Sol: U ∈ 𝒯_𝒞 ⇒ (Lemma 13.1) U = ⋃C_α, C_α ∈ 𝒞; each C_α = [a,b) is a basis element of R_ℓ, hence open in R_ℓ; axiom (2) ⇒ U ∈ 𝒯_ℓ.
(i) yes. (ii) OK. (iii) 2 min.

**(d)** Sol: [√2,3) is a basis element of R_ℓ (√2 < 3) ⇒ ∈ 𝒯_ℓ. If it were in 𝒯_𝒞, there would be [a,b) ∈ 𝒞 with √2 ∈ [a,b) ⊆ [√2,3); then a ≤ √2, and a ∈ [a,b) (as a < b) ⊆ [√2,3) gives a ≥ √2; so a = √2 ∈ Q, contradiction. With (c), 𝒯_ℓ ⊋ 𝒯_𝒞.
(i) yes. (ii) OK. (iii) 3 min.

---

## Problem 4 (discs vs rectangles; Munkres §13 Ex. 4)

**(a)** Sol: d(x,p) < r ⇒ s > 0. q ∈ B(x,s): d(q,p) ≤ d(q,x) + d(x,p) < s + d(x,p) = r.
(i) Suff: uses symmetry d(x,q) = d(q,x) (B(x,s) is defined via d(x,q)); not stated but trivially visible from the formula. (ii) Cosmetic: the triangle inequality is written d(p,r) ≤ d(p,q)+d(q,r), reusing the letter r that is the radius in B(p,r) two lines above. (iii) 2 min.

**(b)** Sol: S := (x₁−s/2, x₁+s/2) × (x₂−s/2, x₂+s/2) ∈ ℬ′ (s/2 > 0), contains x. q ∈ S ⇒ d(q,x)² < s²/4 + s²/4 = s²/2 < s² ⇒ q ∈ B(x,s). So for every x and every disc B(p,r) ∋ x there is S ∈ ℬ′ with x ∈ S ⊆ B(p,r). Lemma 13.3 (ℬ = discs basis of 𝒯, ℬ′ = rectangles basis of 𝒯′) ⇒ 𝒯′ ⊇ 𝒯.
(i) yes (formula for d given). (ii) OK; Use line role assignment correct. (iii) 3 min.

**(c)** Sol: s > 0 since all four numbers > 0. q ∈ B(x,s): |q₁ − x₁| ≤ d(q,x) < s ≤ x₁ − a ⇒ q₁ > a; similarly q₁ < b, q₂ > c, q₂ < d. So x ∈ B(x,s) ⊆ R, B(x,s) ∈ ℬ. Lemma 13.3 with roles swapped ⇒ 𝒯 ⊇ 𝒯′.
(i) yes (x ∈ B(x,s) needs d(x,x) = 0, trivial). (ii) Cosmetic: letter d is both the metric and the endpoint in (c,d) (and in s = min(…, d − x₂)) — genuinely confusing on paper: "d − x₂" vs "d(q,x)". (iii) 3 min.

**(d)** Sol: 𝒯 ⊆ 𝒯′ ⊆ 𝒯. Lemma 13.3 is an equivalence about *one* inclusion (𝒯′ ⊇ 𝒯); equality needs it applied once in each direction.
(i) yes. (ii) OK. (iii) 1 min.

Source check: Munkres §13 Example 4 (by picture, formal treatment deferred to metric spaces) — matches my memory. "Lee, Exercise 2.16(a)" — I cannot confirm this numbering from memory; flag as unverified.

---

## Problem 5 (subspace of subspace; Thm 17.3; Munkres Ex. 16.1, 17.2)

**(a)** Sol: 𝒯_A^Y = {A ∩ W : W ∈ 𝒯_Y} = {A ∩ (Y ∩ U) : U ∈ 𝒯}; 𝒯_A^X = {A ∩ U : U ∈ 𝒯}. Since A ⊆ Y, A ∩ (Y ∩ U) = (A ∩ Y) ∩ U = A ∩ U ⇒ 𝒯_A^Y ⊆ 𝒯_A^X.
(i) yes. (ii) OK. (iii) 2 min.

**(b)** Sol: A ∩ U = A ∩ (Y ∩ U) with Y ∩ U ∈ 𝒯_Y ⇒ ⊇. Equality.
(i) yes. (ii) OK. (iii) 1 min.

**(c)** Sol: Thm 17.2: A = C ∩ Y, C closed in X. Y closed in X. Thm 17.1(2): C ∩ Y closed in X.
(i) yes. (ii) OK. (iii) 1 min.

**(d)** Sol: [−1,½] closed in R: complement (−∞,−1) ∪ (½,∞) open (x < −1: (x−1,−1); x > ½: (½,x+1) — generated-topology definition). A = Y ∩ [−1,½] ⇒ closed in Y (Thm 17.2). Not closed in R: 0 ∈ R − A, any basis element (a,b) ∋ 0 contains t = min(b,½)/2 ∈ A, so no basis element around 0 lies in R − A ⇒ R − A not open. Failing hypothesis: Y = (0,1] is not closed in R (contrapositive of (c), or directly: same argument at 0).
(i) yes. (ii) OK; "which hypothesis fails" — the answer follows by contrapositive of (c) for free; fine. (iii) 4–5 min (two openness checks by hand) — at the limit.

---

## Problem 6 (projections open; Munkres Ex. 16.4)

**(a)** Sol: π₁(U×V) ⊆ U always. V ≠ ∅: fix y₀ ∈ V; x ∈ U ⇒ (x,y₀) ∈ U×V, π₁ = x ⇒ ⊇. V = ∅ ⇒ U×V = ∅ ⇒ image ∅. Both open (∅ by axiom (1)).
(i) yes. (ii) OK. (iii) 2 min.

**(b)** Sol: W = ⋃(U_α × V_α) (Lemma 13.1); π₁(W) = ⋃π₁(U_α × V_α), each open by (a); axiom (2). (W = ∅: empty union.)
(i) yes. (ii) OK. (iii) 2 min.

**(c)** Sol: π₂(U×V) = V if U ≠ ∅, ∅ if U = ∅; same argument.
(i) yes. (ii) OK. (iii) 1 min.

**(d)** Sol: Y ≠ ∅: fix y₀; x = π₁(x,y₀). Y = ∅, X ≠ ∅: X × ∅ = ∅, π₁(∅) = ∅ ≠ X.
(i) yes. (ii) OK. The source line says (d) "is used in Problem 24", but Problem 24's BYS cites only "Projections are open maps (proved in Problem 6)" and its hint (a) asks the student to re-prove surjectivity. Cosmetic inconsistency. (iii) 1 min.

---

## Problem 7 (product of subspaces; Munkres Ex. 19.2 = Thm 19.3)

**(a)** Sol: ℬ_prod = {∏V_α : V_α open in A_α ∀α, V_α = A_α for all but finitely many α}.
(i) yes. (ii) OK. (iii) 1 min.

**(b)** Sol: ℬ_sub = {(∏U_α) ∩ ∏A_α : U_α open in X_α ∀α, U_α = X_α for all but finitely many α} (Thm 19.1 for ∏X_α, then Lemma 16.1 with Y = ∏A_α ⊆ ∏X_α).
(i) yes. (ii) OK. (iii) 1 min.

**(c)** Sol: x ∈ LHS ⇔ ∀α x_α ∈ U_α and ∀α x_α ∈ A_α ⇔ ∀α x_α ∈ U_α ∩ A_α ⇔ x ∈ ∏(U_α ∩ A_α).
(i) yes (with "functions as subsets of ∏X_α" — all three products sit inside ∏X_α, a pedantic point nobody needs). (ii) OK. (iii) 2 min.

**(d)** Sol: (∏U_α) ∩ ∏A_α = ∏(U_α ∩ A_α); U_α ∩ A_α is open in A_α; where U_α = X_α it equals A_α, so it equals A_α for all but finitely many α ⇒ ∈ ℬ_prod.
(i) yes. (ii) OK. (iii) 2 min.

**(e)** Sol: Given ∏V_α ∈ ℬ_prod, let F = {α : V_α ≠ A_α} (finite). For α ∉ F set U_α = X_α; for α ∈ F choose U_α open in X_α with V_α = U_α ∩ A_α (finitely many choices — no axiom of choice needed, which is a nice side effect of the hint). Then ∏V_α = ∏(U_α ∩ A_α) = (∏U_α) ∩ ∏A_α ∈ ℬ_sub. So ℬ_sub = ℬ_prod; same basis ⇒ same generated topology ⇒ 𝒯_prod = 𝒯_sub.
(i) yes. (ii) OK. (iii) 3 min.

Source remark: "Theorem 16.3 is the case of two factors" — strictly 16.3 is about the §15 product X×Y, which is identified with the §19 product over J = {1,2} only via the obvious bijection; harmless.

---

## Problem 8 (re-bracketing; Munkres Ex. 19.4, n = 3)

**(a)** Sol: ψ(x₁,x₂,x₃) = ((x₁,x₂),x₃); both composites are identities by inspection ⇒ φ bijective, φ⁻¹ = ψ.
(i) yes. (ii) OK. (iii) 1 min.

**(b)** Sol: φ₁ = p₁∘π₁, φ₂ = p₂∘π₁, φ₃ = π₂ (π₁, π₂ projections of (X₁×X₂)×X₃; p₁, p₂ of X₁×X₂). Projections continuous (Thm 18.4 proof), composites continuous (18.2(c)); Thm 19.6 ⇒ φ continuous.
(i) yes. (ii) Notation: π₁ here clashes with the §19 projection π₁ : ∏X_i → X₁ used in (c) and in Thm 19.6; the hint disambiguates, OK. (iii) 3 min.

**(c)** Sol: ψ = (g, π₃) with g(x₁,x₂,x₃) = (x₁,x₂) = (π₁(x), π₂(x)) (§19 projections). π₁, π₂, π₃ continuous (Thm 19.6); g continuous by Thm 18.4 (target X₁×X₂); ψ continuous by Thm 18.4 (target (X₁×X₂)×X₃).
(i) yes. (ii) OK. (iii) 3 min.

**(d)** Sol: bijection, φ and φ⁻¹ = ψ continuous ⇒ homeomorphism.
(i) yes. (ii) OK. (iii) <1 min.

**(e)** Sol: By Thm 19.1 (finitely many factors) the sets U₁×U₂×U₃ = ∏U_i, U_i open, form a basis of ∏X_i. φ⁻¹(∏U_i) = {((x₁,x₂),x₃) : x_i ∈ U_i} = (U₁×U₂)×U₃. U₁×U₂ is a basis element of X₁×X₂, hence open; so (U₁×U₂)×U₃ is a basis element of (X₁×X₂)×X₃, hence open. Basis criterion ⇒ φ continuous.
(i) Suff: needs "basis elements are open in the generated topology" — this is in the full Basis item (P3) but P8's BYS does not list Basis at all (not even \DbasisR). Minor gap; add \DbasisR. Also the "finitely many factors ⇒ every ∏U_i is a basis element" remark is only in the full Thm 19.1 (P7); P8 gives the one-line version, from which it follows immediately. OK. (ii) OK. (iii) 3 min.

---

## Problem 9 (closure and unions; Munkres Ex. 17.6, 17.7)

**(a)** Sol: cl B is closed and ⊇ B ⊇ A, so it is one of the sets intersected to form cl A ⇒ cl A ⊆ cl B.
(i) yes. (ii) OK. (iii) 1 min.

**(b)** Sol: ⊇ from (a) twice. ⊆: cl A ∪ cl B is closed (17.1(3)) and ⊇ A ∪ B ⇒ contains cl(A∪B).
(i) yes. (ii) OK. (iii) 2 min.

**(c)** Sol: A_β ⊆ ⋃A_α ⇒ cl A_β ⊆ cl ⋃A_α by (a), for each β.
(i) yes. (ii) OK. (iii) 1 min.

**(d)** Sol: R − {a} = (−∞,a) ∪ (a,∞) open (each x has an interval around it inside) ⇒ {a} closed ⇒ cl A_n = A_n; ⋃cl A_n = K = {1/n}. 0 ∈ cl ⋃A_n: basis element (a,b) ∋ 0 has b > 0; Archimedean ⇒ 1/n < b; 0 > a ⇒ 1/n ∈ (a,b) (17.5(b)). 0 ∉ K ⇒ strict.
(i) yes. (ii) Cosmetic: letter a is the point in {a} and the endpoint of (a,b) in the hint. (iii) 4 min.

**(e)** Sol: The failing step is "so x must belong to the closure of some A_α": for each U there is α(U) with U ∩ A_{α(U)} ≠ ∅, but membership in cl A_α needs one α that works for all U (quantifier swap ∀U ∃α vs ∃α ∀U). In (d): x = 0; U = (−1/n, 1/n) misses A_n = {1/n}, so 0 ∉ cl A_n for every n, though every U meets some A_m.
(i) Suff: the quoted "proof" says "every **neighbourhood** U of x"; P9's BYS does not include the neighbourhood convention (\DnbhdR) — Thm 17.5(a) is phrased with "open set U containing x", and the one-line 17.5R elsewhere says "neighbourhood". Small gap: add \DnbhdR to P9. (ii) OK. (iii) 3 min.

---

## Problem 10 (interior, closure, boundary; Munkres Ex. 17.19)

**(a)** Sol: U ↦ X − U is a bijection {U open, U ⊆ A} → {C closed, C ⊇ X − A} (U ⊆ A ⇔ X − U ⊇ X − A; U open ⇔ X − U closed since X − (X − U) = U). X − Int A = X − ⋃U = ⋂(X − U) = ⋂{C closed ⊇ X − A} = cl(X − A).
(i) yes. (ii) OK. (iii) 4 min.

**(b)** Sol: Bd A = cl A ∩ cl(X−A) = cl A ∩ (X − Int A) = cl A − Int A. Hence Bd A ∩ Int A = ∅, and since Int A ⊆ cl A, cl A = Int A ∪ (cl A − Int A) = Int A ∪ Bd A.
(i) yes (Int A ⊆ cl A is in the full Closure item, P9). (ii) OK. (iii) 2 min.

**(c)** Sol: ⇒: U open ⇒ Int U = U ⇒ Bd U = cl U − U. ⇐: x ∈ U ⇒ x ∈ cl U, x ∉ cl U − U = cl U − Int U ⇒ x ∈ Int U; so U ⊆ Int U ⊆ U, U = Int U open.
(i) yes. (ii) OK. (iii) 3 min.

**(d)** Sol: U = R − {0} open (Problem 9(d)). Every basis element (a,b) ∋ 0 contains b/2 ∈ U ⇒ 0 ∈ cl U (17.5(b)) ⇒ cl U = R ⇒ Int cl U = R ≠ U. Answer: no.
(i) yes. (ii) OK. (iii) 2 min.

---

## Cross-checks done on the sheet (independent of solutions)

- All "(full statement: Problem k)" pointers used in P1–P10 point to the problem where the full item first appears: verified for every R-item used.
- Theorem/Lemma/Exercise numbers in items.tex used by P1–P10 (Lemmas 13.1–13.3, 16.1, 16.2; Thms 17.1, 17.2, 17.3, 17.5, 18.2, 18.4, 19.1, 19.3, 19.6, 16.3; Exs. 13.1, 13.3, 13.8, 16.1, 16.4, 17.2, 17.6, 17.7, 17.19, 19.2, 19.4; §12 Ex. 4; §13 Ex. 1, 2, 4) agree with my recollection of Munkres 2nd ed. Only "Lee Exercise 2.16(a)" (P4) I cannot confirm.
- Found no false statement in P1–P10.

# ===== verify-own-solutions-11-20.md =====
# Own solutions, Problems 11-20 (written before reading solutions-B/D)

Legend per sub-part: **Suff** = are the Before-you-start (BYS) items sufficient; **Stmt** = correctness/ambiguity of statement, Use, Hint; **Time** = fits in <=5 min.

Recurring trivial gap (noted once, not repeated): several BYS blocks list a basis via `\DprodXYR`/`\DstdRR` but not `\DbasisR` or the full `\Dbasis`, so the sentence "each basis element is open" is not in the block. It is a one-line consequence of the definition of the generated topology; harmless, but strictly not provided in P11, P16, P17, P18. Likewise "topology axiom (3)" is cited in Use lines of P17(a) and P19(a) while `\DtopR` is not in those BYS blocks.

---

## Problem 11 (products and subspaces of Hausdorff spaces)

**(a)** $(x_1,y_1)\ne(x_2,y_2)$ iff $x_1\ne x_2$ or $y_1\ne y_2$ (negation of "both coordinates equal"; "or" is inclusive).
Suff: yes. Stmt: fine. Time: 1 min.

**(b)** Case $x_1\ne x_2$: $X$ Hausdorff gives open $U_1\ni x_1$, $U_2\ni x_2$, $U_1\cap U_2=\emptyset$. $U_i\times Y$ is a product-basis element ($Y$ open in $Y$), hence open; $(x_i,y_i)\in U_i\times Y$; $(U_1\times Y)\cap(U_2\times Y)=(U_1\cap U_2)\times Y=\emptyset$. Case $x_1=x_2$: then $y_1\ne y_2$ by (a); use $X\times V_1$, $X\times V_2$ with the mirrored identity. So $X\times Y$ is Hausdorff.
Suff: yes modulo "basis elements are open" and "$Y$ open in $Y$" (axiom (1); `\DtopR` not listed) -- trivial. The set identity is given only in the $U\times Y$ form; the mirror $X\times V$ form is "symmetric", fine.
Stmt: fine. Time: 3-4 min.

**(c)** $z_1\ne z_2$ in $Z$; disjoint open $U_1\ni z_1,U_2\ni z_2$ in $X$; $Z\cap U_i$ open in $Z$, contain $z_i$, and $(Z\cap U_1)\cap(Z\cap U_2)\subseteq U_1\cap U_2=\emptyset$. Edge cases $|Z|\le1$ vacuous.
Suff: yes. Stmt: fine. Time: 2 min.

**(d)** $x\ne y$ in $\R$, WLOG $x<y$ (trichotomy; Hausdorff condition symmetric in the pair). $m=(x+y)/2$; $x<m<y$; $(x-1,m)\ni x$, $(m,y+1)\ni y$ are basis elements, hence open; a common point $t$ would satisfy $t<m<t$. So $\R$ is Hausdorff; $\R^2=\R\times\R$ Hausdorff by (b); subspaces by (c).
Suff: yes (same trivial gap). Stmt: fine. Time: 3 min.

## Problem 12 (Hausdorff iff diagonal closed)

**(a)** $\Delta$ closed iff $W=(X\times X)-\Delta$ open; $W=\{(x,y):x\ne y\}$.
Suff/Stmt: fine. Time: 1 min.

**(b)** $(x,y)\in W$, so $x\ne y$; disjoint open $U\ni x,V\ni y$. $U\times V$ open (basis element), contains $(x,y)$, and $U\times V\subseteq W$: if $(z,z)\in U\times V$ then $z\in U\cap V=\emptyset$. Problem 1 gives $W$ open, so $\Delta$ closed.
Suff: yes. Stmt: fine. Time: 3 min.

**(c)** $\Delta$ closed, so $W$ open (a). For $x\ne y$, $(x,y)\in W$, so by the definition of the generated topology there is a basis element $U\times V$ ($U,V$ open in $X$) with $(x,y)\in U\times V\subseteq W$. Then $x\in U$, $y\in V$, and $z\in U\cap V$ would give $(z,z)\in W$, impossible. So $X$ Hausdorff.
Suff: yes. Stmt: fine. Time: 3 min.

**(d)** $\R$ Hausdorff (11(d)) so by (b) $\Delta_\R=\{(x,y):x=y\}$ is closed in $\R\times\R=\R^2$.
Suff/Stmt: fine. Time: 1 min.

## Problem 13 (epsilon-delta implies open-set continuity)

**(a)** $f(x_0)\in V$ open, so some $(c,d)$ with $f(x_0)\in(c,d)\subseteq V$; $\varepsilon=\min(f(x_0)-c,d-f(x_0))>0$ gives $(f(x_0)-\varepsilon,f(x_0)+\varepsilon)\subseteq(c,d)\subseteq V$.
Suff/Stmt: fine. Time: 2 min.

**(b)** $x\in(x_0-\delta,x_0+\delta)\Rightarrow|x-x_0|<\delta\Rightarrow|f(x)-f(x_0)|<\varepsilon\Rightarrow f(x)\in(f(x_0)-\varepsilon,f(x_0)+\varepsilon)\subseteq V$, so $x\in f^{-1}(V)$. (Interval fact used twice.)
Suff/Stmt: fine. Time: 2 min.

**(c)** Each point of $f^{-1}(V)$ has an open interval (a basis element, so open) around it inside $f^{-1}(V)$; open = locally open gives $f^{-1}(V)$ open. If $f^{-1}(V)=\emptyset$ the condition is vacuous (or $\emptyset$ is open). So $f$ continuous.
Suff/Stmt: fine. Time: 2 min.

**(d)** $V=(f(x_0)-\varepsilon,f(x_0)+\varepsilon)$ is a basis element ($\varepsilon>0$ ensures $a<b$), so open; $f^{-1}(V)$ open, contains $x_0$; so some $(a,b)$ with $x_0\in(a,b)\subseteq f^{-1}(V)$; $\delta=\min(x_0-a,b-x_0)>0$; $|x-x_0|<\delta\Rightarrow x\in(a,b)\Rightarrow f(x)\in V\Rightarrow|f(x)-f(x_0)|<\varepsilon$.
Suff/Stmt: fine. Time: 3 min.
Source check: Munkres §18 Ex. 1 = "eps-delta implies open-set"; the converse argued in §18 Example 1 -- consistent with my recollection.

## Problem 14 (identity compares topologies)

**(a)** $i^{-1}(U)=U$. $i$ continuous iff $\forall U\in\cT$: $U\in\cT'$ iff $\cT\subseteq\cT'$.
Suff/Stmt: fine. Time: 2 min.

**(b)** $i$ is a bijection; $i^{-1}\colon X\to X'$ is the identity, continuous iff $\cT'\subseteq\cT$ by (a) with roles swapped. Homeomorphism iff both iff $\cT=\cT'$.
Suff/Stmt: fine. Time: 2 min.

**(c)** $\id\colon\Rl\to\R$: domain topology $\cT_\ell\supseteq\cT_{\rm std}$ (Lemma 13.4), so continuous. $\id\colon\R\to\Rl$: needs $\cT_{\rm std}\supseteq\cT_\ell$, false because strictly finer, so not continuous. Neither is a homeomorphism (by (b): topologies differ; also the second is not even continuous).
Suff: yes. Stmt: the statement says "Using (a) and Lemma 13.4" but the homeomorphism question needs (b) (the Use line does say (a),(b)) -- cosmetic. Time: 2-3 min.

**(d)** $[0,1)$ is a basis element of $\Rl$, hence open; its preimage under $\id$ is $[0,1)$; not open in $\R$ since any $(a,b)\ni0$ contains $\max(a,-1)/2<0$, not in $[0,1)$.
Suff/Stmt: fine. Time: 2 min.

Source check: "(c), (d) are Munkres §18, Example 3" -- SUSPECT. From memory, the identity $\R\to\Rl$ / $\Rl\to\R$ discussion is §18 **Example 2** (Example 3 is $F(x)=3x+1$ being a homeomorphism). To be verified against the source folder in step 2.

## Problem 15 (slices are imbeddings)

**(a)** Coordinates of $f$: $\id_X$ (continuous, given) and constant $y_0$ (18.2(a)); Theorem 18.4 gives $f$ continuous.
Suff/Stmt: fine. Time: 1-2 min.

**(b)** $f(x)=f(x')\Rightarrow(x,y_0)=(x',y_0)\Rightarrow x=x'$. $f(X)\subseteq X\times\{y_0\}$ obvious; $(x,y_0)=f(x)$ gives $\supseteq$. $f'$ continuous by 18.2(e) (restricting range to a subspace containing $f(X)$); injective and onto $X\times\{y_0\}$, so bijective.
Suff/Stmt: fine. Time: 3 min.

**(c)** $\pi_1$ continuous (18.4), $h=\pi_1|_{X\times\{y_0\}}$ continuous (18.2(d)). $h(f'(x))=h(x,y_0)=x$; every element of $X\times\{y_0\}$ is $(x,y_0)$ and $f'(h(x,y_0))=f'(x)=(x,y_0)$.
Suff/Stmt: fine. Time: 2 min.

**(d)** A two-sided inverse of a bijection is its inverse, so $f'^{-1}=h$ is continuous; $f'$ is a homeomorphism; $f$ injective + continuous + $f'$ homeo = imbedding. For $g$: coordinates constant $x_0$ and $\id_Y$; $g(Y)=\{x_0\}\times Y$; use $\pi_2$ restricted; injectivity via second coordinates.
Suff: "two-sided inverse = $f'^{-1}$" not stated, truly trivial. Stmt: fine. Time: 2-3 min.

## Problem 16 (products of continuous maps)

**(a)** $(a,c)\in(f\times g)^{-1}(U\times V)\iff(f(a),g(c))\in U\times V\iff f(a)\in U\wedge g(c)\in V\iff(a,c)\in f^{-1}(U)\times g^{-1}(V)$.
Suff/Stmt: fine. Time: 2 min.

**(b)** Basis of $B\times D$: $U\times V$, $U,V$ open. Preimage $f^{-1}(U)\times g^{-1}(V)$ with factors open by continuity: a basis element of $A\times C$, hence open (trivial gap: "basis elements are open" -- `\DbasisR` not in BYS). Continuity-on-basis criterion finishes.
Suff/Stmt: fine. Time: 2 min.

**(c)** Thm 15.1: $\{B'\times C'\}$ is a basis of $B\times D$; the criterion works with any basis; preimages are $f^{-1}(B')\times g^{-1}(C')$, open as in (b).
Suff: yes. Stmt: notation clash -- $C$ is the *domain* of $g$ while $C'\in\cC$ is a subset of $D$, and $B'\in\cB$ is a subset of the space $B$; easy to misread (cosmetic). Step is somewhat redundant after (b). Time: 1-2 min.

**(d)** Coordinates: $(a,c)\mapsto f(\pi_1(a,c))$ and $g(\pi_2(a,c))$, i.e. $f\circ\pi_1$, $g\circ\pi_2$; continuous by 18.4 ($\pi_i$ continuous) and 18.2(c); 18.4 gives $f\times g$ continuous.
Suff/Stmt: fine. Time: 2 min.

## Problem 17 ({f<=g} closed; min continuous)

**(a)** $c$ exists (midpoint). Rays open (given); $f^{-1}((c,\infty))$, $g^{-1}((-\infty,c))$ open by continuity; $W$ open by axiom (3) (`\DtopR` not in BYS -- trivial). $x_0\in W$ since $f(x_0)>c>g(x_0)$. $x\in W\Rightarrow f(x)>c>g(x)$, so $W\subseteq\{f>g\}$.
Suff: yes (trivial gap). Stmt: fine; the "preimage identities" in Use are not actually needed. Time: 3 min.

**(b)** $X-A=\{f>g\}$; every point has an open nbhd inside it (a); open = locally open, so $X-A$ open, $A$ closed. Swap $f,g$ for $B$.
Suff/Stmt: fine. Time: 2 min.

**(c)** Totality of $\le$: $X=A\cup B$. Closed by (b). $f|_A$, $g|_B$ continuous by 18.2(d). On $A\cap B$: $f\le g$ and $g\le f$, so $f=g$.
Suff/Stmt: fine. Time: 2 min.

**(d)** Pasting gives continuous $k$; on $A$, $k=f=\min(f,g)$; on $B$, $k=g=\min(f,g)$; $A\cup B=X$, so $k=h$.
Suff/Stmt: fine. Time: 1-2 min. (Thm 18.1 is given in full but never needed -- harmless.)

## Problem 18 (pasting finitely many closed pieces)

**(a)** $(f|_{A_\alpha})^{-1}(C)=A_\alpha\cap f^{-1}(C)$, so the union is $f^{-1}(C)\cap\bigcup A_\alpha=f^{-1}(C)$. $f|_{A_\alpha}$ continuous $\Rightarrow$ $(f|_{A_\alpha})^{-1}(C)$ closed in $A_\alpha$ (18.1(3)); closed in closed $A_\alpha$ $\Rightarrow$ closed in $X$ (Thm 17.3).
Suff/Stmt: fine. Time: 3-4 min.

**(b)** $J$ finite: finite union of closed sets closed (17.1(3)); every closed $C$ has closed preimage; 18.1 (3)$\Rightarrow$(1). Finiteness used only in 17.1(3). ($J=\emptyset$ forces $X=\emptyset$; trivial.)
Suff/Stmt: fine. Time: 2 min.

**(c)** $A_i\subseteq X$ ($0<\frac1{i+1}<\frac1i\le1$). $[\frac1{i+1},\frac1i]$ closed in $\R$ because $\R-[a,b]=(-\infty,a)\cup(b,\infty)$ is open; $A_0=\{0\}=[0,0]$ similarly; Thm 17.2 with $A_i=A_i\cap X$. Union: $0\in A_0$; for $x\in(0,1]$, $i=\lfloor1/x\rfloor\ge1$, $i\le1/x<i+1$ gives $\frac1{i+1}<x\le\frac1i$, $x\in A_i$. $f|_{A_0}$ and $f|_{A_i}$ ($A_i\subseteq(0,1]$) are constant, hence continuous (18.2(a)).
Suff: **NO, small gap** -- openness of rays $(-\infty,a)$, $(b,\infty)$ is needed (hint even writes the decomposition) but the "Open rays" item is only in P17's BYS, not P18's. Should be restated.
Stmt: (i) Use cites "Theorem 18.2(a),(d)"; (d) (restriction of a continuous map) is not applicable -- $f$ is not continuous, and the restrictions are constants, so only (a) is needed. Citing (d) is misleading. (ii) Codomain $Y=\R$ of the example $f$ is never stated (cosmetic). (iii) Goal says "for countable $J$ this fails" -- should be "can fail" (cosmetic).
Time: 5 min, at the upper limit (three tasks bundled).

**(d)** $f(x)\in(-\frac12,\frac12)$ iff $f(x)=0$ iff $x=0$. $\{0\}$ open in $X$ would mean $\{0\}=X\cap U$, $U$ open in $\R$, $0\in U$, so $(a,b)\ni0$ inside $U$; then $\min(b,1)/2\in X\cap U$, contradiction. $(-\frac12,\frac12)$ open, so $f$ not continuous.
Suff/Stmt: fine. Time: 3 min.
Source check: Lee attributions ("Problem 3-2", "Lemma 3.8" = gluing lemma) -- cannot confirm from memory; to check against source folder.

## Problem 19 (extension to the closure is unique)

**(a)** $V\cap V'=\emptyset$ from Hausdorff. $g^{-1}(V)$, $g'^{-1}(V')$ open in $\cl A$ (continuity), $W$ open in $\cl A$ (axiom (3) of the subspace topology -- `\DtopR` / "subspace topology is a topology" not in the one-line items; trivial). $x\in W$.
Suff: yes (trivial gap). Stmt: fine. Time: 2 min.

**(b)** $W=\cl A\cap O$, $O$ open in $X$; $x\in O$ and $x\in\cl A$, so $O\cap A\ne\emptyset$ by Thm 17.5(a). Pick $a$.
Suff/Stmt: fine. Time: 2 min.

**(c)** $a\in A\subseteq\cl A$, $a\in O$, so $a\in W$; $g(a)\in V$, $g'(a)\in V'$, $g(a)=f(a)=g'(a)$, so $V\cap V'\ne\emptyset$ -- contradiction.
Suff: "$A\subseteq\cl A$" is in the full closure item (P9), not in `\DclosureR`; trivial. Stmt: fine. Time: 2 min.

**(d)** Hence $g(x)=g'(x)$ for all $x\in\cl A$. Hausdorff used in (a), $x\in\cl A$ in (b), agreement on $A$ in (c). Continuity of $f$ itself is never used (worth noting).
Suff/Stmt: fine. Time: 1 min.

## Problem 20 (diagonal map into R^omega)

**(a)** $\pi_n\circ f=\id_\R$, continuous; Theorem 19.6 (product topology) gives $f$ continuous.
Suff/Stmt: fine. Time: 1 min.

**(b)** Each $(-\frac1n,\frac1n)$ open, so $B$ is a box-basis element, hence open. $t\in f^{-1}(B)\iff|t|<\frac1n\ \forall n\iff t=0$ (Archimedean; $0$ clearly qualifies). $f^{-1}(B)=\{0\}$.
Suff/Stmt: fine. Time: 2 min.

**(c)** $\{0\}$ contains no $(a,b)$ ($a<b$ gives at least two points), so not open in $\R$; $f$ not box-continuous.
Suff/Stmt: fine. Time: 1 min.

**(d)** $\pi_\beta^{-1}(U_\beta)=\prod V_\alpha$ ($V_\beta=U_\beta$, else $X_\alpha$) is a box-basis element, so $\pi_\beta$ is box-continuous; $f_\beta=\pi_\beta\circ f$ continuous by 18.2(c). The converse (all $f_\alpha$ continuous $\Rightarrow$ $f$ continuous) fails: (a)-(c) (coordinates $\id_\R$, $f$ not box-continuous).
Suff/Stmt: fine. Time: 2-3 min.
Source check: §19 Example 2 and Ex. 19.5 match my recollection.

---

## Summary of step-1 findings
1. P14 source: "§18, Example 3" is probably wrong; I recall Example 2. (verify)
2. P18(c): open rays not provided in BYS (needed for $[a,b]$ closed); Use line cites Theorem 18.2(d), which does not apply (restrictions are constants; $f$ not continuous).
3. P18 Lee citations unverified from memory.
4. Recurring trivial gaps: "basis elements are open", topology axioms not in some BYS blocks; P14(c) statement says "(a) and Lemma 13.4" though (b) is needed; P16 notation clash $C$ vs $C'\subseteq D$; P18 codomain unstated / "fails" vs "can fail".
5. No false statements found in Problems 11-20.

# ===== verify-own-solutions-21-30.md =====
# Independent solutions, Problems 21–30 (written before reading solutions-E1/E2)

Legend per sub-part: **S** = sufficiency of Before-you-start (BYS); **C** = correctness/ambiguity of statement; **T** = fits in ≤5 min?

Systematic finding (affects 25, 26, 29, 30): **the definition of the standard topology on R (\DstdRR, basis of open intervals) is NOT in the BYS** of 25, 26, 29, 30, yet each has a step that must show some subset of R (or of a subspace of R) is *not* open / that an open set around a point contains an interval: 25(b),(c); 26(a),(c); 29(e); 30(b),(c). Problem 21 had an explicit "Two facts about R" item; later problems dropped it. Without \DstdRR, Theorem 17.5(b) ("every basis element containing x meets A") cannot be applied either, since the basis is not named. Truly trivial for the audience, but the sheet promises "every definition", so it should be added (one line).

---

## Problem 21

**(a)** p⁻¹(∅)=∅ and p⁻¹(A)=X are open, so ∅, A ∈ T. If U_α ∈ T then p⁻¹(∪U_α)=∪p⁻¹(U_α) is open, so ∪U_α ∈ T. If U_1..U_n ∈ T then p⁻¹(∩U_i)=∩p⁻¹(U_i) is a finite intersection of opens, so in T.
S: yes (Set identities; topology axioms). Surjectivity not used. C: fine. T: yes.

**(b)** p is surjective by hypothesis; U ∈ T ⇔ p⁻¹(U) open is the definition of T. So p is a quotient map. If T' is any topology making p a quotient map: U ∈ T' ⇔ p⁻¹(U) open in X ⇔ U ∈ T. So T'=T.
S: yes. C: fine. T: yes.

**(c)** p⁻¹: ∅→∅ (open); {a}→(0,∞) (open); {b}→(−∞,0) (open); {c}→{0} (not open: no (c,d)∋0 inside {0}); {a,b}→R−{0} (open); {a,c}→[0,∞) (not open, 0 lies in no interval inside it); {b,c}→(−∞,0] (not open, same); A→R (open). Quotient topology: {∅,{a},{b},{a,b},A}.
S: yes (the "two facts about R" item is exactly what is needed). C: fine. T: yes.

**(d)** The only open set containing c is A. For a≠c, any neighbourhood of c is A, which meets every neighbourhood of a. Not Hausdorff.
S: yes. C: fine. T: yes.

Verdict: clean.

## Problem 22

p: X→Y surjective.

**(a)** (1)⇒(2): C ⊆ p⁻¹(p(C)) always. If x ∈ p⁻¹(p(C)), p(x)=p(c) with c∈C, so C meets the fibre p⁻¹({p(x)}) (at c), hence contains it, so x∈C. (2)⇒(3): V=p(C). (3)⇒(1): if C=p⁻¹(V) meets p⁻¹({y}) at x, then y=p(x)∈V, so p⁻¹({y})⊆p⁻¹(V)=C.
S: yes. C: fine, but **\Dsat in the BYS already asserts these equivalences** ("equivalently ... equivalently ..."), so the step asks to prove something stated as given. Cosmetic: phrase \Dsat as "(1) is the definition; (2),(3) are equivalent — proved in (a)". Surjectivity not needed. T: yes.

**(b)** If p quotient: A closed ⇔ Y−A open ⇔ p⁻¹(Y−A)=X−p⁻¹(A) open ⇔ p⁻¹(A) closed. Conversely, given the closed-set condition, for U⊆Y put A=Y−U and run the chain backwards.
S: yes. C: fine. T: yes.

**(c)** "Only if" half = continuity. W saturated open ⇒ W=p⁻¹(p(W)) by (a), open ⇒ p(W) open (the "if" half).
S/C/T: fine.

**(d)** W:=p⁻¹(U) is open, and saturated by (a)(3)⇒(1). So p(W) is open; p(W)=p(p⁻¹(U))=U by surjectivity. Together with continuity, p is a quotient map.
S/C/T: fine.

**(e)** Claim: p quotient ⇔ p continuous and p(C) closed for every saturated closed C. (⇒) continuity; C saturated closed ⇒ p⁻¹(p(C))=C closed ⇒ p(C) closed by (i). (⇐) For A closed, p⁻¹(A)=X−p⁻¹(Y−A) closed (continuity); if p⁻¹(A) is closed it is saturated, so A=p(p⁻¹(A)) is closed. By (i), quotient.
S: uses "continuous ⇒ preimages of closed sets closed" (Thm 18.1(3)), not in the BYS of 22, but a one-line consequence of set identities. Trivial; fine. C: fine. T: yes.

**(f)** Continuous surjective open: every saturated open set maps to an open set, so (d). Closed: (e).
S/C/T: fine.

Verdict: clean (one cosmetic).

## Problem 23

**(a)** y=p(f(y)) so p surjective. If p⁻¹(U) is open, U=id⁻¹(U)=(p∘f)⁻¹(U)=f⁻¹(p⁻¹(U)) is open (f continuous). With continuity of p, quotient.
S: yes. C: fine — but the BYS item "Preimage of a composite; identity" literally says "If p∘f=id_Y then p is surjective", i.e. gives away part of the step. Cosmetic. T: yes.

**(b)** j: A→X inclusion is continuous (18.2(b)); r∘j=id_A since r(a)=a. r continuous; apply (a) with Y=A, f=j.
S/C/T: fine.

**(c)** q∘p surjective. U open in Z ⇔ q⁻¹(U) open in Y ⇔ p⁻¹(q⁻¹(U))=(q∘p)⁻¹(U) open in X.
S: "composite of surjections is surjective" not listed; trivial. C/T: fine.

Verdict: clean.

## Problem 24

**(a)** π_1 continuous (18.4), open (Problem 6), surjective: given x, pick y_0∈Y (Y≠∅), π_1(x,y_0)=x. Criterion (iii). Y≠∅ is used only for surjectivity.
S/C/T: fine.

**(b)** (p×q)(u,v)=(p(u),q(v)) gives both inclusions directly (any subsets, including ∅). W open ⇒ W=∪(U_α×V_α), U_α,V_α open (Lemma 13.1); (p×q)(W)=∪ p(U_α)×q(V_α), each a basis element. Open.
S: yes. C: fine (p,q need not be continuous/surjective here — correct as stated). T: yes.

**(c)** p×q continuous (Problem 16), open (b), surjective ((y,y')=(p(x),q(x'))). Criterion (iii).
S/C/T: fine.

Verdict: clean. (Source claim "remark in Munkres §22 text on products of open quotient maps": I could not confirm from memory that Munkres' §22 text contains this remark — check.)

## Problem 25

A={x≥0 or y=0}, q=π_1|_A.

**(a)** π_1 continuous (18.4), restriction (18.2(d)). Surjective: (x,0)∈A.
S/C/T: fine.

**(b)** (−1,1)×(0,1) open in R², so U open in A. Points of U have y>0, so y≠0, so x≥0: U=[0,1)×(0,1). q(U)=[0,1). Not open: every open interval (c,d)∋0 contains negative points.
S: **not quite** — to show [0,1) is not open one needs the basis of the standard topology (or Problem 21's "not open" fact). Neither is in the BYS; the "Facts about R" item lists only positive facts. Add \DstdRR or the "not open" fact. C: fine. T: yes.

**(c)** F=π_1·π_2 continuous (21.5, 18.4); {1} closed ⇒ F⁻¹({1}) closed in R² (18.1(3)) ⇒ C closed in A (17.2). xy=1 ⇒ x,y≠0 ⇒ (as y≠0) x≥0 ⇒ x>0. C={(x,1/x): x>0}, q(C)=(0,∞). 0∈cl(0,∞) (every basis interval around 0 meets (0,∞), 17.5(b)) but 0∉(0,∞); closed sets equal their closure. Not closed.
S: same gap — 17.5(b) needs to know the basis of R is open intervals (\DstdRR missing). C: fine. T: yes.

**(d)** s(x)=(x,0)∈A. Into R²: coordinates id_R and constant 0 (18.4, 18.2(a), identity in Facts); restrict range to A (18.2(e)). q(s(x))=x. Problem 23(a).
S/C/T: fine.

Verdict: correct; missing \DstdRR.

## Problem 26

X=[0,1]∪[2,3], Y=[0,2].

**(a)** [0,1]=X∩[0,1], [0,1] closed in R; by 17.2 closed in X. Same for [2,3]. On [0,1]: p is the inclusion into R with range restricted to Y. On [2,3]: x↦x−1 (21.5) restricted to [2,3], range in [1,2]⊆Y. Pieces disjoint; pasting lemma. Image [0,1]∪[1,2]=Y.
S: (i) "[0,1] closed in R" needs \DstdRR (complement = two open rays) — missing. (ii) **Rigour subtlety**: the pasting lemma needs the pieces continuous on [0,1] *as a subspace of X*; 18.2(d) applied to a map on R gives continuity on [0,1] as a subspace of R. These agree (subspace of a subspace, Problem 5/Munkres Ex. 16.1), which is not in the BYS. Avoidable by writing each piece as [0,1]→X→R (two inclusions, 18.2(b),(c)) followed by the map on R and range restriction. Worth a one-line note in the hint. C: fine. T: borderline (closedness ×2, two pieces, pasting, surjectivity) ~5–7 min.

**(b)** p(C)=p(C∩[0,1])∪p(C∩[2,3])=(C∩[0,1])∪((C∩[2,3])−1). C=D∩X, D closed in R; C∩[0,1]=D∩[0,1], C∩[2,3]=D∩[2,3] closed in R (17.1); (E)−1=τ⁻¹(E), τ(x)=x+1 continuous, so closed in R (18.1(3)); union closed in R (17.1); it lies in Y, so equals itself ∩Y, closed in Y (17.2). So p is closed; continuous + surjective + closed ⇒ quotient (iii).
S: fine (given [a,b] closed in R, see (a)). C: fine. T: borderline ~5–7 min.

**(c)** U=X∩((−1,1)∪(3/2,4)) open in X. q continuous (18.2(d)), surjective (p([0,1))=[0,1), p([2,3])=[1,2]). q⁻¹([1,2])=[2,3]=U∩(3/2,4) open in U. [1,2] not open in Y: if [1,2]=Y∩O with O open in R, O contains an interval (c,d)∋1, so contains t∈(max(c,0),1)⊆Y, t∉[1,2]. Hence q not quotient.
S: needs \DstdRR (interval around 1) — missing. C: fine. T: borderline (four separate claims) ~5–7 min.

**(d)** p(U)=Y, so p⁻¹(p(U))=X≠U (1∉U but p(1)=p(2)=1, 2∈U). U is not saturated, so 22.1(1) does not apply.
S/C/T: fine.

**(e)** q=p|_A continuous (18.2(d)), range restricted to p(A) (18.2(e)), surjective onto p(A). If V⊆p(A) and q⁻¹(V)=A∩p⁻¹(V) is open in A: p⁻¹(V)⊆p⁻¹(p(A))=A, so q⁻¹(V)=p⁻¹(V); open in A, A open in X ⇒ open in X (16.2) ⇒ V open in Y (quotient) ⇒ V=V∩p(A) open in p(A).
S/C/T: fine.

Verdict: correct; missing \DstdRR; subspace-of-subspace subtlety in (a); several steps longer than 5 min.

## Problem 27

**(a)** (⇒) f continuous, p continuous ⇒ f∘p continuous (18.2(c)). (⇐) (f∘p)⁻¹(V)=p⁻¹(f⁻¹(V)) open ⇒ f⁻¹(V) open (quotient).
S: preimage of a composite not in BYS (it is in the hint); trivial. C: fine. T: yes.

**(b)** f=id: (Y,T)→(Y,T) continuous ⇒ id∘p=p continuous.
**(c)** id∘p = p: X→(Y,T_q) is continuous by the definition of T_q; by the property, id:(Y,T)→(Y,T_q) is continuous, i.e. T_q⊆T.
**(d)** U∈T ⇒ p⁻¹(U) open (by (b)) ⇒ U∈T_q. So T=T_q; Problem 21 ⇒ p quotient.
**(e)** T_1=T_q=T_2.
S: fine (needs that (Y,T_q) is a space — given via Problem 21). \DfinerR is listed but never needed (cosmetic). C: fine. T: all yes.

Verdict: clean.

## Problem 28

**(a)** g=π_1+π_2·π_2 continuous (18.4, 21.5). g(z,0)=z.
**(b)** Class of (x,y) = {(x',y'): g(x',y')=g(x,y)} = g⁻¹({g(x,y)}); every fibre is nonempty (surjectivity) and is the class of any of its points.
**(c)** s continuous (coordinates id, 0; 18.4, 18.2(a)); g(s(t))=t. Right-inverse criterion.
**(d)** Cor 22.3(a). Classes: parabolas x=z−y² (vertex (z,0), opening to the left).
**(e)** h continuous into R; image ⊆[0,∞); restrict range (18.2(e)). Surjective via (√t,0) (needs existence of √t — the square-root item). Classes = fibres as in (b).
**(f)** s'(t)=(√t,0) continuous into R² (18.4); h∘s'=id. Criterion + Cor 22.3(a). Classes: circles about the origin and {origin}.
S: identity of R continuous is not explicitly listed (follows from 18.2(b) with A=X, or from the identity fact); trivial. Use (f) cites 18.2(e) which is not needed (harmless). C/T: fine.

Verdict: clean.

## Problem 29

**(a)** t↦cos 2πt, sin 2πt continuous; e continuous into R² (18.4), image in S¹ (cos²+sin²=1), range restricted (18.2(e)). Surjective: (u,v)=(cosθ,sinθ)=e(θ/2π).
S: t↦2πt continuity needs Lemma 21.4/Thm 21.5 (\RarithR), **not in the BYS of 29**; also cos²+sin²=1 is not in the "Trigonometry" item. Both trivial; add \RarithR. C/T: fine.

**(b)** e(s)=e(t) ⇔ s−t∈Z, so the fibre through t is t+Z = the ~-class.
**(c)** w∈W lies in (w−½,w+½), so W=∪_a W∩(a,a+1). W∩(a,a+1) is open in (a,a+1); e_a is a homeomorphism, so e_a(W∩(a,a+1)) is open in S¹−{e(a)}, which is open in S¹; Lemma 16.2 ⇒ open in S¹. e(W)=∪ of these, open.
S: fine (implicitly uses that S¹−{e(a)} carries the subspace topology from S¹ in the local-inverse item; consistent). C/T: fine.
**(d)** Continuous surjective open ⇒ quotient (iii); classes = fibres ⇒ Cor 22.3(a) ⇒ R/~ ≅ S¹.
**(e)** W'=[0,1)∩(−1,½) open; e' injective ⇒ every set saturated. If e'(W')=O∩S¹, then e⁻¹(O∩S¹) is open in R and contains 1 (e(1)=e(0)∈e'(W')), so contains (1−δ,1+δ), δ<½. Then e(1−δ/2)∈e([0,½)) ⇒ 1−δ/2−t∈Z for some t∈[0,½) — impossible since 1−δ/2−t∈(¼,1). So e'(W') not open; by (ii), e' not quotient, hence not a homeomorphism.
S: "open set in R containing 1 contains an interval" — \DstdRR missing. Surjectivity of e' "from (a),(b)" needs t−⌊t⌋; fine. C: fine. T: ~5–7 min.

Verdict: correct; add \RarithR and \DstdRR.

## Problem 30

**(a)** {(x,0),(x,1)} for x≠0; {(0,0)}; {(0,1)}.
**(b)** σ continuous R²→R² (coordinates π_1, 1−π_2), restricted to X both sides; σ∘σ=id_X ⇒ homeomorphism. z∈p⁻¹(p(W)) ⇔ z~w for some w∈W ⇔ z=w or (w∈X_0 and z=σ(w)); so p⁻¹(p(W))=W∪σ(W∩X_0). X_0=X∩((R−{0})×R) is open in X; W∩X_0 open; σ(W∩X_0) open; union open; so p(W) open by the definition of the quotient topology.
S: "R−{0} open in R" needs \DstdRR (missing). C: correct. **But (b) is not used anywhere in (c),(d)**: openness of p plays no role in the non-Hausdorff argument (in Lee it serves local Euclideanity). Either drop it or say it is a side result. T: >5 min (three separate tasks).
**(c)** p⁻¹(U_0) is open in X, contains (0,0); = X∩O, O open in R²; O ⊇ U×V ∋ (0,0) (Lemma 13.1), U⊇(a,b)∋0 (needs \DstdRR, or Thm 15.1 which is also not listed). Take ε_0 with (−ε_0,ε_0)⊆U; since 0∈V, (−ε_0,ε_0)×{0}⊆p⁻¹(U_0). Same for U_1 with 1∈V'. ε=min. Then p(ε/2,0)=p(ε/2,1)∈U_0∩U_1; p(0,0)≠p(0,1) ⇒ not Hausdorff.
S: needs \DstdRR / Thm 15.1 (missing). C: fine. T: yes.
**(d)** If g: X→Z continuous surjective with Z Hausdorff and these fibres, X* = X/~ would be Hausdorff (22.3(b)), contradicting (c).
S/C/T: fine.

Verdict: correct; (b) superfluous for the goal; \DstdRR missing.

## Citations checked while solving (before reading solutions)
- Munkres Ex. 22.1, 22.2(a)(b), 22.3, 22.4(a)(b); §22 Examples 1, 2, 3; §18 Example 6 ([0,1)→S¹) — match my recollection of Munkres 2nd ed.
- Lee citations (Lemma 3.16/3.17/3.19/3.20, Thm 3.29/3.31, Exercise 3.8/3.9/3.10, Example 3.18/3.26, Problems 3-1/3-6/3-8/3-9) use **1st-edition (2000)** numbering: Lee's 1st-ed errata places "Exercise 3.8" just before the quotient-map paragraph on p. 52 and "Lemma 3.17" on saturated sets on p. 53; in the 2nd edition (2011) the quotient material is numbered ~3.5x–3.7x (2nd-ed errata cites Example 3.52, Thm 3.79). The sheet never says which edition. The 1st-ed errata also says Lemma 3.17 as printed must be *amended* to include "π|_U: U→π(U) is a quotient map for saturated open/closed U" — so "Lee's Lemma 3.17 is Munkres' Thm 22.1(1)" is only true of the corrected Lemma 3.17. Remaining individual Lee numbers could not be verified.

# ===== reverify-own-solutions.md =====
# Re-verification, step 1: own solutions from the BYS blocks only (Problems 18, 25, 26, 29, 30)

Written before reading solutions-*.tex. Source: /home/claude/verify/sheet-only2/ (items.tex, problems-D/E1/E2.tex).

Recurring point (call it G): several steps need "an open set of R containing t contains some (a,b) containing t". That is the
definition of the topology generated by a basis (\Dbasis, full in P3) or Lemma 13.1. The one-liner \DstdRR only says
"standard (basis (a,b))"; it does not say what "generated by" means. P30 lists Lemma 13.1; P25 can avoid it via Theorem 17.5(b);
P18, P26, P29 have neither. Each hint states the fact, but the BYS does not.

---

## Problem 18 (pasting finitely many closed pieces)

**(a)** $(f|_{A_\alpha})^{-1}(C)=A_\alpha\cap f^{-1}(C)$. Since $X=\bigcup A_\alpha$, $\bigcup_\alpha A_\alpha\cap f^{-1}(C)=f^{-1}(C)$.
$f|_{A_\alpha}$ continuous, so by Thm 18.1(3) $(f|_{A_\alpha})^{-1}(C)$ is closed in $A_\alpha$. $A_\alpha$ is closed in $X$, so by Thm 17.3 (Problem 5) it is closed in $X$.
- BYS sufficient: yes. Statement correct. Use/Hint right.

**(b)** For finite $J$, $f^{-1}(C)$ is a finite union of closed sets, closed by Thm 17.1(3). By Thm 18.1(3), $f$ is continuous. Finiteness is used only in 17.1(3).
- BYS sufficient: yes. Statement correct. Use/Hint right.

**(c)** For $i\ge1$: $A_i=[\frac1{i+1},\frac1i]\cap X$. $[a,b]$ is closed in $\R$ because $\R-[a,b]=(-\infty,a)\cup(b,\infty)$ is a union of open rays. Thm 17.2 then gives $A_i$ closed in $X$. $A_0=\{0\}=[0,0]\cap X$: same argument with $a=b=0$.
Union: $\subseteq X$ is clear ($0<\frac1{i+1}$, $\frac1i\le1$). $\supseteq$: $0\in A_0$. For $x\in(0,1]$, with $i=\lfloor1/x\rfloor\ge1$ we get $i\le1/x<i+1$, so $\frac1{i+1}<x\le\frac1i$ and $x\in A_i$.
$f|_{A_0}\equiv0$. For $i\ge1$, $A_i\subseteq(0,1]$, so $f|_{A_i}\equiv1$. Thm 18.2(a) applies.
- BYS sufficient: yes. Statement correct. Use right. The Use note "not 18.2(d)" is correct.
- Nit: the Use and Hint mention only $[\frac1{i+1},\frac1i]$, not $A_0=\{0\}$. This is trivial (the case $a=b=0$).

**(d)** $f(x)\in(-\frac12,\frac12)$ iff $f(x)=0$ iff $x=0$. Suppose $\{0\}=X\cap U$ with $U$ open in $\R$. Then $0\in U$, so some $(a,b)\ni0$ lies in $U$ **[G]**. The point $\min(b,1)/2$ lies in $X\cap U$ and is not $0$, a contradiction. $(-\frac12,\frac12)$ is open (it is a basis element), but its preimage is not open, so $f$ is not continuous.
- BYS sufficient: only with G. The "(a,b) inside U" step needs the generated-topology definition or Lemma 13.1, and neither is in the BYS. The Hint states it.
- Statement correct. Use: "definition of the subspace topology and of the standard topology". This is fine if \DbasisR is added.

---

## Problem 25 (quotient map, neither open nor closed)

**(a)** $\pi_1$ is continuous (Thm 18.4), so $q=\pi_1|_A$ is continuous (Thm 18.2(d)). Surjective: $(x,0)\in A$ and $q(x,0)=x$.
- BYS sufficient: yes. Use/Hint right.

**(b)** $(-1,1)\times(0,1)$ is open in $\R^2$ (facts about $\R$), so $U$ is open in $A$ (subspace topology). Points of $U$ have $y>0$, so $x\ge0$, and $U=[0,1)\times(0,1)$. Then $q(U)=[0,1)$.
Not open: if it were open, $(-\infty,0)\cup[1,\infty)$ would be closed. But $0$ is in its closure, because every basis element $(a,b)\ni0$ meets $(-\infty,0)$ (Thm 17.5(b)), and $0$ is not in the set. Alternatively use G directly.
- BYS sufficient: yes, via Thm 17.5(b).
- Use pointer incomplete: (b) lists only "subspace topology; facts about R". Nothing listed proves that $[0,1)$ is *not* open. Add Thm 17.5 (or G).

**(c)** $F=\pi_1\cdot\pi_2$ is continuous (Thm 18.4, Thm 21.5). $\{1\}$ is closed, so $F^{-1}(\{1\})$ is closed in $\R^2$ (Thm 18.1(3)), and $C$ is closed in $A$ (Thm 17.2). If $xy=1$ then $y\ne0$, so $x\ge0$; also $x\ne0$, so $x>0$. Hence $C=\{(x,1/x):x>0\}$ and $q(C)=(0,\infty)$. $0\in\cl{(0,\infty)}$ because every $(a,b)\ni0$ contains $b/2>0$ (Thm 17.5(b)). Since $0\notin(0,\infty)$, $q(C)$ is not closed.
- BYS sufficient: yes. Use/Hint right.

**(d)** $s(x)=(x,0)\in A$ since $y=0$. The coordinates are $\id_\R$ and the constant $0$ (Thm 18.2(a)), so $s$ is continuous into $\R^2$ (Thm 18.4) and into $A$ (Thm 18.2(e)). $q(s(x))=x$. By Problem 23(a), $q$ is a quotient map.
- BYS sufficient: yes. Use/Hint right.

Statement of P25 matches Munkres Ex. 22.3. No mathematical issue.

---

## Problem 26 (restricting a quotient map)

**(a)** $[0,1]=X\cap[0,1]$ and $[2,3]=X\cap[2,3]$. Both $[0,1]$ and $[2,3]$ are closed in $\R$ (open rays), so both pieces are closed in $X$ (Thm 17.2).
Piece 1: the inclusion $[0,1]\to\R$ is continuous, with $[0,1]$ a subspace of $\R$ (Thm 18.2(b)).
Piece 2: $x\mapsto x-1$ is continuous on $\R$ (Thm 21.5), so its restriction to $[2,3]\subseteq\R$ is continuous (Thm 18.2(d)).
Subspace of a subspace: the topology $[0,1]$ (resp. $[2,3]$) gets from $X$ equals the one it gets from $\R$, so the same maps are continuous on the pieces as subspaces of $X$. Restrict the range to $Y$ (Thm 18.2(e)). The overlap is empty, so the pasting lemma gives $p$ continuous. Surjective: $[0,1]\cup[1,2]=[0,2]$.
- BYS sufficient: yes. "Subspace of a subspace" is present.
- Use pointer gap (cosmetic): Use (a) lists "Theorem 17.2, Theorem 18.2(b),(d),(e), Theorem 21.5, pasting lemma". It omits "subspace of a subspace (Problem 5)", which is exactly the step the earlier check flagged. The alternative route (inclusion $[0,1]\to X\to\R$ composed) would need 18.2(c), which is not listed either. As written, the Use list does not cover the domain-topology step. Add "subspace of a subspace" to Use (a). "Open rays" (for $[0,1]$ closed in $\R$) is also unlisted, but it is in the BYS.

**(b)** $p(C)=p(C\cap[0,1])\cup p(C\cap[2,3])=(C\cap[0,1])\cup((C\cap[2,3])-1)$. Write $C=D\cap X$ with $D$ closed in $\R$ (Thm 17.2). Then $C\cap[0,1]=D\cap[0,1]$ and $C\cap[2,3]=D\cap[2,3]$, both closed in $\R$ (Thm 17.1(2)). $(C\cap[2,3])-1=\tau^{-1}(C\cap[2,3])$ with $\tau(x)=x+1$ continuous (Thm 21.5), so it is closed (Thm 18.1(3)). The union is closed in $\R$ (Thm 17.1(3)) and lies in $Y$, so it is closed in $Y$ (Thm 17.2). Thus $p$ is a continuous, surjective, closed map, and a quotient map by criterion (iii).
- BYS sufficient: yes. Use/Hint right.

**(c)** $U=X\cap((-1,1)\cup(\frac32,4))$ is open in $X$. $q$ is continuous (Thm 18.2(d)). Surjective: $p([0,1))\cup p([2,3])=[0,1)\cup[1,2]$. $q^{-1}([1,2])=[2,3]$, since $u<1$ for $u\in[0,1)$. $[2,3]=U\cap(\frac32,4)$ is open in $U$.
$[1,2]$ is not open in $Y$: if $[1,2]=Y\cap V$ with $1\in V$ open, then some $(a,b)\ni1$ lies in $V$ **[G]**, and $\max(a,0)/2+\tfrac12\in Y\cap V$ is $<1$. So $q$ is not a quotient map.
- BYS sufficient: only with G (no Lemma 13.1, \DbasisR or Thm 17.5 in the P26 BYS). The Hint states it.
- Statement and Use otherwise right.

**(d)** $p(U)=[0,2]=Y$, so $p^{-1}(p(U))=X\ne U$ because $1\notin U$. Equivalently, the fibre $\{1,2\}$ meets $U$ but is not contained in it. So $U$ is not saturated, and Thm 22.1 needs saturation.
- BYS sufficient: yes. Use/Hint right.

**(e)** $q$ is continuous (Thm 18.2(d),(e)) and trivially surjective onto $p(A)$. Take $V\subseteq p(A)$ with $q^{-1}(V)$ open in $A$. Then $q^{-1}(V)=A\cap p^{-1}(V)=p^{-1}(V)$, because $p^{-1}(V)\subseteq p^{-1}(p(A))=A$. It is open in $X$ (Lemma 16.2), so $V$ is open in $Y$ (quotient map), so $V=V\cap p(A)$ is open in $p(A)$.
- BYS sufficient: yes. Use/Hint right.

Statement matches Munkres §22 Ex. 1 (checked in the source PDF: Munkres notes the restriction to $[0,1)\cup[2,3]$ is not a quotient map). Theorem 22.1 full statement matches Munkres.

---

## Problem 29 ($\R/\Z\cong S^1$)

**(a)** $t\mapsto2\pi t$ is continuous (Thm 21.5, with constant times identity). Compose with $\cos$ and $\sin$ (Thm 18.2(c)). Theorem 18.4 gives continuity into $\R^2$. The image lies in $S^1$ ($\cos^2+\sin^2=1$), so Thm 18.2(e) applies. Surjective: $(u,v)=(\cos\theta,\sin\theta)=e(\theta/2\pi)$.
- BYS sufficient: yes.
- Use (a) lists "trigonometry; 18.4; 18.2(e)" and omits 18.2(c) and Thm 21.5 for $t\mapsto\cos2\pi t$. Both are in the BYS (cosmetic).

**(b)** $e(s)=e(t)\iff s-t\in\Z$. So $e^{-1}(\{e(t)\})=t+\Z=[t]$, and since $e$ is surjective every fibre has this form.
- BYS sufficient: yes. Use right.

**(c)** For $w\in W$, $w\in(w-\frac12,w+\frac12)$, so the union with $a=w-\frac12$ covers $W$; the other inclusion is trivial. $W\cap(a,a+1)$ is open in $(a,a+1)$ (subspace). $e_a$ is a homeomorphism, so $e(W\cap(a,a+1))=e_a(W\cap(a,a+1))$ is open in $S^1-\{e(a)\}$ (homeomorphism via images). That set is open in $S^1$, so Lemma 16.2 applies. Images commute with unions, so $e(W)$ is open.
- BYS sufficient: yes.
- Small ambiguity: the "local inverses" item does not say that $S^1-\{e(a)\}$ carries the subspace topology *from $S^1$* (needed for Lemma 16.2 as stated). It is the natural reading. If it is read as "from $\R^2$", subspace-of-a-subspace is needed, and that is not in the P29 BYS. Suggest adding "(subspace of $S^1$)".

**(d)** $e$ is continuous, surjective and open, so it is a quotient map by criterion (iii). Cor 22.3(a) with $g=e$: $X^*$ is the set of fibres, which is $\R/{\sim}$ by (b), and the induced bijection is a homeomorphism.
- BYS sufficient: yes. Use right.

**(e)** $W'=[0,1)\cap(-1,\frac12)$ is open. $e'$ is injective, so its fibres are singletons and every set is saturated. Suppose $e'(W')=O\cap S^1$ with $O$ open in $\R^2$. Then $e^{-1}(O\cap S^1)$ is open in $\R$ and contains $1$ (because $e(1)=e(0)$). So it contains some $(1-\delta,1+\delta)$ with $\delta<\frac12$ **[G]**. Take $t=1-\delta/2$. Then $e(t)=e'(s)$ for some $s\in[0,\frac12)$, so $t-s\in\Z$. But $t-s\in(0,1)$, a contradiction. By criterion (ii), $e'$ is not a quotient map. A homeomorphism maps open sets to open sets, so $e'$ is not a homeomorphism either.
- BYS sufficient: only with G (no Lemma 13.1, \DbasisR or Thm 17.5 in the P29 BYS).
- Use (e): "continuity of e at 1". Continuity at a point is not defined in the BYS (Thm 18.1(4) is not listed). What is used is plain continuity of $e$ (preimage of an open set is open) plus the trigonometry fact $e(s)=e(t)\Leftrightarrow s-t\in\Z$. Rephrase and add "trigonometry" (cosmetic).
- Statement correct. Citation "Munkres §18 Example 6" checked in the source PDF: correct.

---

## Problem 30 (line with two origins)

**(a)** The classes are $\{(x,0),(x,1)\}$ for $x\ne0$, $\{(0,0)\}$ and $\{(0,1)\}$. Correct.

**(b)** $\sigma$ has coordinates $\pi_1$ and $1-\pi_2$, so it is continuous on $\R^2$ (Thms 18.4, 21.5). Restrict the domain and range to $X$ (Thm 18.2(d),(e); $1-y\in\{0,1\}$). Since $\sigma\circ\sigma=\id$, $\sigma$ is a homeomorphism.
$z\in p^{-1}(p(W))$ iff $z\sim w$ for some $w\in W$, iff $z\in W$ or $z=\sigma(w)$ with $w\in W\cap X_0$. Now $W\cap X_0$ is open: $X_0=X\cap((\R-\{0\})\times\R)$, where $\R-\{0\}$ is a union of open rays (open rays are not in the P30 BYS, but this is trivial). So $\sigma(W\cap X_0)$ is open, $p^{-1}(p(W))$ is open, and $p(W)$ is open by the quotient-map definition.
- BYS sufficient: yes (modulo the trivial open-rays fact). Use right.
- Hint nit: "a point $z\ne$ origin" is ambiguous on a space with two origins. Better: "$z\in X_0$".

**(c)** $p^{-1}(U_0)$ is open in $X$ (continuity) and contains $(0,0)$. It equals $X\cap O$ with $O$ open in $\R^2$. By Thm 15.1 the rectangles $(a,b)\times(c,d)$ form a basis of $\R^2$, and by Lemma 13.1 $O$ is a union of them, so $(0,0)\in(a,b)\times(c,d)\subseteq O$. Then $(a,b)\times\{0\}\subseteq X\cap O$. Do the same for $U_1$ at $(0,1)$ and let $\varepsilon$ be the minimum of the four endpoint distances. With $x=\varepsilon/2\ne0$: $p(x,0)=p(x,1)\in U_0\cap U_1$. Since $p(0,0)\ne p(0,1)$, the space is not Hausdorff.
- BYS sufficient: yes (Lemma 13.1 is present).
- Use (c) does not name Lemma 13.1, yet its parenthesis "so open sets of R^2 contain open rectangles around each of their points" is exactly Lemma 13.1. Add it (cosmetic). The Thm 15.1 citation is now correct.

**(d)** If $g\colon X\to Z$ is a continuous surjection onto a Hausdorff space and its fibres are these classes, then $X^*=X/{\sim}$ (same partition, same quotient topology) is Hausdorff by Cor 22.3(b). That contradicts (c).
- BYS sufficient: yes. Use right.

---

## Not verifiable here
- The Lee numbering (Example 3.26, Problems 3-2, 3-8, 3-9, Exercise 3.10, Lemma 3.17) is unchecked: source/lee-ch2-3.pdf has no text layer.
- The Munkres citations checked against the source PDF are correct: §18 Ex. 6, §22 Ex. 1, §22 Ex. 2.

