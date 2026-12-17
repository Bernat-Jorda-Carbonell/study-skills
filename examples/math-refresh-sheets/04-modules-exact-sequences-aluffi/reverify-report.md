# Re-verification report: Problems 12, 13, 14, 15, 23, 24, 26, 28, 29

Method: for each problem I first solved every sub-part from its Before-you-start (BYS) block plus standard facts, without reading the solution. Then I checked the solution line by line, and then checked statement, Use, Hint and solution against each other. The P24 matrix products were checked numerically. All 10 rows of the P23 table were recomputed by hand. Every homotopy identity in P28 and P29 was re-derived in the convention beta^i - alpha^i = d^{i-1}h^i + h^{i+1}d^i. sheet.pdf matches the current .tex for the revised passages I spot-checked.

No mathematical errors found. All issues below are about notation, a missing one-line justification, or wording.

---

## P12: AGREE

- (a)-(d) correct and complete. (e) is correct: the solution's route, `y=(0,h(\bar1))` has order 2 and so `g^{-1}(y)` would too, is valid. The alternative via Prop. III.7.5 and (c) is also valid.
- Inconsistency (minor): Use (e) says "definition of split (**only the middle isomorphism $g$ is needed**)". But the solution also uses `h` ("`$h$ injective, $\bar1\ne0$`"), and the Hint uses `f`, `h` to identify `L'\cong\Z`, `N'\cong\Z/2\Z`. What is not needed is the commutativity of the two squares, not the isomorphisms f and h.
- Nit: "(c) (derived here; **used again** in Problem 14(e))". Inside P12, (c) appears only in the alternative argument for (e), so "used again" reads oddly. "used in Problem 14(e)" would be cleaner.

## P13: AGREE

- (a)-(e) all verified: `\psi\varphi=f^{-1}\pi_{L'}i_{L'}f=\id`, both composites in (b), injectivity and surjectivity of kappa, both squares in (d) (`\theta^{-1}\varphi(m)=(m,0)`, `\mathrm{pr}_2\theta^{-1}=\kappa^{-1}\pi`), both composites in (e), and `\varphi g^{-1}=h^{-1}\pi_{N'}` giving `\varphi s=\id_N`.
- Inconsistency (minor): Statement (e) says "(the commutativity check is as in (d) and **may be omitted**)". The *What counts as complete* box says "Both directions of both bullets of Prop. III.7.5; ... **for 'split' the two squares**." So the student is told the squares in (e) can be skipped, and then that a complete answer must contain them. (The omitted check is easy: `g\iota(k)=(k,0)`, `\pi_N g=\varphi`. It is also done explicitly in P14(d).)

## P14: AGREE (new (d) and (e) arguments are correct)

- (a), (c) correct. In (a), the uniqueness half is correctly identified as the reason for "check on basis".
- **(d) new argument checked.** `f=\iota\colon M'\to\ker\varphi=:L'`, `g(m)=(m-s\varphi m,\varphi m)`, `h=\id_F`. Square 1: `g\iota(m')=(\iota m',0)=i_{L'}f(m')` because `\varphi\iota=0`. Square 2: `\pi_F g=\varphi=h\varphi`. g is an isomorphism by P13(e). This correctly handles the identification `M'\cong\ker\varphi`, which a bare citation of Prop. III.7.5 would skip. Minor: it cites "Problem 11(d)", which is not in P14's BYS. The fact is immediate (ι injective, `\im\iota=\ker\varphi`), so either add it to BYS or say it inline.
- **(e) new argument checked.** The proof that A is nonempty (zero map and id both extend the empty function, contradicting uniqueness since `\Z/2\Z\ne0`) is correct. So is the contradiction with 12(c) via `\varphi(j(a_0))=1`.
- Gap (minor, but the kind of step this sheet is meant to train): in (b) the solution says "**$F\neq0$ forces $A\neq\emptyset$ (the free module on $\emptyset$ is $0$)**" with no justification. The Hint likewise just says "(here $F\neq0$ is used: $A\neq\emptyset$)". This fact is not in the BYS. Its proof is exactly the argument written out later in (e). Either prove it in (b) (one line: if `A=\emptyset`, then `\id_F` and `0` both extend the empty function, so `\id_F=0`) and point (e) back to it, or add it to the BYS.

## P15: AGREE (new (f) argument is correct)

- (a)-(e) correct. (d) checks both well-definedness (`\ker\beta=\im\alpha`) and surjectivity of beta, plus additivity and R-linearity. In (e), `\alpha^*(f)(1)=f(2)=2f(1)=0` together with `\Hom(\Z,\Z/2)\cong\Z/2\neq0` is correct.
- **(f) checked.** `\rho=f^{-1}\pi_{L'}g` gives `\rho\alpha=\id_M` (P13(a) computation, which uses only the left square), so `\alpha^*(h\rho)=h\rho\alpha=h`. Correct.
- **Notation clash (should fix).** The letters f, g, h are each used for two different things:
  - BYS: "splits via $f,g,h$, then $\rho=f^{-1}\pi_{L'}g$".
  - Hint (f): "Given $h\colon M\to L$, **try $f=h\rho$**". Here f is defined using ρ, which itself contains `f^{-1}`.
  - Solution (f): "If the sequence splits via $f,g,h$ ... For **$h\in\Hom(M,L)$**, $\alpha^*(h\rho)=h\rho\alpha=h$". Here h is both the splitting isomorphism and an arbitrary map.
  - Also in (d), "construct $g\colon P\to L$" reuses g.

  Rename the Hom elements, e.g. `u\colon M\to L` and `\alpha^*(u\rho)=u`, and keep f, g, h for the splitting only.
- Wording nit, solution (e): "(Concretely: **$\id$-like map** $\Z\to\Z/2\Z$, $1\mapsto\bar1$ ...)". This is just the projection π, so call it that.

## P23: AGREE

- (a) correct: existence and uniqueness are both invoked; 5 x 2 = 10 classes.
- All 10 invariant-factor rows recomputed and correct: 400; 5 + 80; 2 + 200; 10 + 40; 4 + 100; 20 + 20; 2 + 2 + 100; 2 + 10 + 20; 2 + 2 + 2 + 50; 2 + 2 + 10 + 10. Divisibility chains hold, and the products are 400. The row-8 example and Hint (c) (20, 10, 2) are consistent.
- (d) cyclic part correct (`d_s<400` when `s\ge2`). The three groups of exponent dividing 20 are correct.
- Gap (minor): the solution proves only one direction of "every element has order dividing 20 **iff** $d_s\mid20$". It says "exactly the groups whose largest invariant factor divides 20" but never gives the converse: `(0,\dots,0,\bar1)` has order `d_s`, so if `d_s\nmid20` some element's order does not divide 20. Use (d) lists this fact ("$\bar1$ in $\Z/d_s\Z$ has order $d_s$"), and the Complete box says "justified as above", but "above" covers only the "killed by $d_s$" direction.
- Nit: the third group is given as "(and $\Z_2^{\oplus2}\oplus\Z_{10}^{\oplus2}$, whose exponent is 10)", which reads like an aside. Saying "three groups:" would be clearer.
- (e) correct.

## P24: AGREE

- Matrix arithmetic verified by multiplication:
  - `AQ = [[1,0],[2,-3],[5,-6]]` with `Q=[[1,-3],[0,1]]`.
  - `P(AQ) = [[1,0],[0,-3],[0,-6]]` with `P=[[1,0,0],[-2,1,0],[-5,0,1]]`. P is the product of the two elementary row matrices, which commute here.
  - det P = det Q = 1.
  - `[[1,0],[-2,1]]·(-3,-6)^T = (-3,0)^T`, then `diag(-1,1)` gives `(3,0)^T`.
  - Smith-form cross-check: 2x2 minors are -3, -6, 3, gcd 3, rank 2, so the cokernel is Z/3 + Z. Agrees.
- (a), (b) correct. (b) gives both composites via `p^{-1}`. (d) correctly identifies the matrix as `\id_\Z\oplus\psi` and uses `\coker\id=0`. (e) uses Problem 9 with `\Z/0\cong\Z`.
- Gap (minor): (d) applies (b) to row operations on a **2x1** matrix (a 2x2 P acting on `\Z^2`): "isomorphic cokernel by (b)". But statement (b) is set up for "an invertible **$3\times3$** integer matrix, $p\colon\Z^3\to\Z^3$", and Use (d) says "(b) for the remaining row operations". Add "(b) holds for any $n\times n$ invertible $P$, same proof" to (b) or (d).
- Nit: (c) asks to "record the matrices of the operations", but the solution gives only the combined P, not the two elementary matrices. Acceptable.

## P26: AGREE

- (a) correct, including the dictionary `H_1=H^{-1}` and the shift. (b) well-definedness and `d^{i+1}d^i=\cdot4=0`, `d^0d^{-1}=\cdot4=0`. (c) every spot, including `C^{-1}` (injectivity) and `i<-1`. (d) `H^0\cong H^1\cong\Z/2`. (e) `H^0=0`, `H^1=\Z/2`; only `C^\bullet` exact. All correct.
- The Remark ("injective resolution of Z/2Z over Z/4Z") is correct (Z/4 is self-injective).
- Nit: Use (a) relies on "$\im(0\to X)=0$, $\ker(X\to0)=X$". These are listed in Problem 11's Results, not in P26's BYS. They are trivial; mention only for consistency with the "BYS is complete" policy.

## P28: AGREE

- (a) direction correct: `\beta^i z-\alpha^i z=d^{i-1}_M h^i z`. (b) correct via functoriality. (c) checked in degrees 0 and 1 and elsewhere: `h^1=\id`, and `\id-0=dh+hd` means `0\sim\id`, matching Def. IX.4.8 with alpha = 0, beta = id. (d) direction matches Def. IX.4.9: `\beta\alpha=0\sim\id_T` is exactly (c).
- Nit: (d) writes "$\alpha\beta=\id_0$" where Def. IX.4.9 needs `\alpha\beta\sim\id_0`. This is trivial (h = 0, or reflexivity), but P29(b) comes after P28, so say "h = 0" explicitly.
- Unverified citation (low): the Remark cites "Remark IX.4.12" and "**Example** IX.4.6", while P29 cites "**Ex.** IX.4.6" (an exercise). Aluffi numbers examples and exercises separately, so both may exist; I could not check this against the book.

## P29: AGREE

- (a) correct, and so is the parenthetical: the reverse form `\beta-\alpha\sim0` needs −h, not h.
- (b): reflexive h = 0; symmetric −h (`\alpha-\beta=d(-h)+(-h)d`, which is the identity for beta ~ alpha); transitive h + h'. All directions correct.
- (c) both halves re-derived. `H^i=\beta^{i-1}h^i\colon L^i\to N^{i-1}` using `\beta^id_M^{i-1}=d_N^{i-1}\beta^{i-1}`, with `H^{i+1}=\beta^ih^{i+1}` consistent. `K^i=k^i\alpha^i` using `d_M^i\alpha^i=\alpha^{i+1}d_L^i`. Both give "0 ~ beta alpha" in the correct direction.
- (d): `\alpha_0\sim\alpha_1\Rightarrow0\sim\alpha_1-\alpha_0` (a); (c) applied with (alpha_1 − alpha_0, beta_1) and with (alpha_0, beta_1 − beta_0); then add; then (a) backwards gives `\beta_0\alpha_0\sim\beta_1\alpha_1`. Correct.
- (e): `(\alpha'\alpha)(\beta\beta')=\alpha'(\alpha\beta)\beta'\sim\alpha'\beta'\sim\id_N` and symmetrically. Correct. (d) is applied twice, with reflexivity used implicitly. Reflexivity and symmetry of homotopy equivalence are noted, which covers the Goal's "second half".
- Nit: (a) silently uses that beta − alpha is a morphism of complexes (degreewise sums and negatives of morphisms are morphisms). This is harmless.

---

## ACTION ITEMS (ranked)

1. **P15 notation clash.** Hint (f) "try $f=h\rho$" (with ρ defined from f) and Solution (f) "For $h\in\Hom(M,L)$" both reuse the splitting letters f, h (and (d) reuses g). Rename the Hom elements, e.g. `u\colon M\to L`, `\alpha^*(u\rho)=u`.
2. **P14(b) unjustified step.** "$F\neq0$ forces $A\neq\emptyset$ (the free module on $\emptyset$ is $0$)" is not in the BYS and is not proved there. Add the one-line uniqueness argument (`\id_F` and 0 both extend the empty function) in (b), or to the BYS, and let (e) refer back to it. Adjust Hint (b) to match.
3. **P23(d) missing converse.** Add: `(0,\dots,0,\bar1)` has order `d_s`, so "all orders divide 20" forces `d_s\mid20`. Optionally say "three groups" explicitly.
4. **P12 Use (e) wording.** "(only the middle isomorphism $g$ is needed)" contradicts the solution, which uses h, and the Hint, which uses f and h. Reword to "(the commuting squares are not needed; only that f, g, h are isomorphisms)" or similar.
5. **P13(e) vs Complete box.** The statement says the commutativity check "may be omitted"; the Complete box requires "for 'split' the two squares". Align them, either by requiring the two one-line squares in (e) or by excepting (e) in the Complete box.
6. **P24(b) scope.** (b) is stated for 3x3 P on Z^3 but used in (d) for a 2x2 row operation on Z^2. Generalise (b) to any n x n invertible P, or add "same proof" in (d).
7. **P14(d) citation.** Problem 11(d) is cited but not in P14's BYS. Add it, or replace it with the inline one-liner (ι injective and `\im\iota=\ker\varphi`).
8. **P15(e) wording.** Replace "$\id$-like map" with "the projection π".
9. **P28(d).** Write `\alpha\beta=\id_0\sim\id_0` (h = 0) instead of only "$\alpha\beta=\id_0$".
10. (Optional) **P26 Use (a)** cites `\im(0\to X)=0`, `\ker(X\to0)=X`, which are not in P26's BYS. Also optional: the P12(c) "used again" wording, and checking the P28 Remark's "Example IX.4.6" / "Remark IX.4.12" numbers against the book.

---
## Applied (2026-11-03)
Items 1–9 applied: P15 maps into L renamed u; P14(b) proves A ≠ ∅; P23(d) converse via (0,…,0,1̄); P12 Use (e) reworded; P13(e) now asks for and the solution checks both squares; P24(d) notes "same proof as (b) on Z²"; P14 BYS lists Problem 11(d); P15(e) wording; P28(d) states αβ ∼ id with h = 0. Item 10: P12(c) phrase reworded; Example IX.4.6 and Remark IX.4.12 checked against the IX extract (both exist with that numbering). These are wording/completeness fixes; no further re-verification needed.
