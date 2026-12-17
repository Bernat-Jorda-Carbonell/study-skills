# Phase 1 — own solutions (written before opening solutions.tex)

Source of statements: /home/claude/verify/input/problems.tex. For each sub-part: **Sol** = sketch; **Suff** = were the Before-you-start (BYS) facts sufficient; **Stmt** = correctness/ambiguity of statement. "OK" = no issue. ">5 min" flags are noted explicitly where they apply.

---

## Problem 1 (module axioms; ker/im)

- (a) Sol: 0m=(0+0)m=0m+0m; cancellation gives 0m=0. Suff: OK. Stmt: OK.
- (b) Sol: m+(-1)m=1m+(-1)m=(1+(-1))m=0m=0, so (-1)m=-m. Then (-r)m=((-1)r)m=(-1)(rm)=-(rm). Suff: the last step needs (-1)r=-r **in R**, a ring fact not listed (Use block points to (rs)m=r(sm), which presupposes it). Alternative with no extra fact: (-r)m+rm=(-r+r)m=0m=0. Stmt: OK.
- (c) Sol: 0∈ker; φ(x-y)=φ(x)-φ(y)=0; φ(rx)=rφ(x)=r·0_N. Suff: **needs r·0_N=0_N**, which is NOT what (a) proves (that is 0_R·m=0). It does follow from listed facts (m↦rm is additive by axiom 1, so it sends 0 to 0), but neither BYS nor Use/Hint points that out. Small gap. Stmt: OK.
- (d) Sol: φ(0)∈im; φ(x)-φ(y)=φ(x-y); rφ(x)=φ(rx). Suff: OK.
- (e) Sol: (⇒) φ(x)=0=φ(0) ⇒ x=0. (⇐) φ(x)=φ(y) ⇒ φ(x-y)=0 ⇒ x=y. Suff: OK.

## Problem 2 (quotient modules, universal property)

- (a) Sol: m-m'=n∈N ⇒ rm-rm'=r(m-m')=rn∈N. Suff: uses r(m-m')=rm-rm' (i.e. r(-m')=-(rm')), from Problem 1(b) or additivity of m↦rm; Problem 1(b) is not pointed to in BYS (only Problem-1 *definitions* are). Minor. Stmt: OK.
- (b) Sol: each axiom on representatives, e.g. r((m+N)+(m'+N))=r(m+m')+N=(rm+N)+(rm'+N). Suff OK.
- (c) Sol: π(rm)=rm+N=r(m+N); surjective and ker π=N from quotient-group facts. OK.
- (d) Sol: m+N=m'+N ⇒ m-m'∈N⊆kerφ ⇒ φ(m)=φ(m'). Hom: φ̃((m+N)+(m'+N))=φ(m+m'), φ̃(r(m+N))=φ(rm)=rφ(m). φ̃π=φ by definition. OK.
- (e) Sol: ψπ=φ forces ψ(m+N)=φ(m) for all cosets (π onto). ker φ̃={m+N: m∈kerφ}; if N=kerφ this is {N}; conversely φ̃ injective and m∈kerφ ⇒ m+N=0 ⇒ m∈N, so kerφ⊆N; with N⊆kerφ get equality. Suff: Problem 1(e) cited in Use; OK. Stmt OK.

## Problem 3 (canonical decomposition, first iso thm)

- (a) Sol: y_i=φ(x_i); φ(x1+x2)=y1+y2 ⇒ φ⁻¹(y1+y2)=x1+x2; likewise φ⁻¹(ry)=rφ⁻¹(y). Suff OK. Stmt: **Hint (a) says "For y1,y2∈N"; in Problem 3 the codomain is M′** (N is not in play here). Notational slip.
- (b) Sol: im φ is a submodule (1(d)), so φ′:M→imφ is a hom; ker φ′=kerφ; Thm III.5.14 with N=kerφ, P=imφ. OK.
- (c) Sol: φ̃(m+kerφ)=0 ⇒ φ(m)=0 ⇒ m∈kerφ ⇒ class is 0; by 1(e) injective. Suff: Use cites Problem 2(e) / Problem 1(e) — 1(e) is not listed in 3's BYS (only Problem-1 definitions). Minor.
- (d) Sol: every φ(m)=φ̃(m+kerφ); bijective ⇒ iso by (a). OK.
- (e) Sol: ι φ̃ π(m)=φ(m). If φ onto, imφ=M′, so φ̃:M/kerφ≅M′. OK.

## Problem 4 (second iso thm)

- (a) Sol: (n+p)-(n'+p')=(n-n')+(p-p') (commutativity of +), r(n+p)=rn+rp; N⊆N+P via n=n+0. N∩P: subgroup criterion + closure in both. OK.
- (b) Sol: f=π∘incl, composite of homs. Suff: needs π a hom (Problem 2(c)); fine via "Quotient module: Problem 2".
- (c) Sol: (n+p)+N=p+N since difference n∈N. OK.
- (d) Sol: p+N=N ⇔ p∈N; with p∈P: kerf=N∩P. OK.
- (e) Sol: Cor III.5.16: P/(N∩P)≅(N+P)/N, p+(N∩P)↦p+N; inverse (n+p)+N↦p+(N∩P). Stmt: direction of the iso is opposite to Cor's output; trivial (inverse of iso). OK.

## Problem 5 (third iso thm)

- (a) Sol: P/N=π(P), image of a submodule under a hom (1(d) for π|_P). OK.
- (b) Sol: π_P:M→M/P has kernel P⊇N; Thm III.5.14 gives g; N⊆P used exactly to get N⊆kerπ_P (well-definedness: m-m'∈N⊆P). OK.
- (c) Sol: g∘π_N=π_P onto. OK.
- (d) Sol: ⊆: g(m+N)=m+P=0 ⇒ m∈P ⇒ m+N∈P/N. ⊇: x∈P/N means x=p+N, g(x)=p+P=0. Stmt: the "Careful" sentence in the Hint is slightly misdirected: for ⊇ one never needs "m∈P" — g is evaluated on the representative p, which is legitimate by well-definedness. (m∈P does hold, since m-p∈N⊆P, but it is not needed.) Not wrong, just a red herring.
- (e) Sol: Cor III.5.16 on g. OK.

## Problem 6 (Hom(R/I,N)≅N[I])

- (a) Sol: 0∈N[I]; a(n-n')=an-an'=0; a(rn)=(ar)n=(ra)n=r(an)=0. Suff: **Use cites "subgroup criterion", which is not in Problem 6's BYS (no pointer to Problem 1)**. Also r·0=0 needed (cf. 1(c) remark). Stmt: OK (commutativity could even be avoided via ar∈I).
- (b) Sol: aφ(1+I)=φ(a(1+I))=φ(a+I)=φ(0)=0. Suff: uses a(1+I)=a·1+I (quotient action) OK.
- (c) Sol: ρ:R→N, r↦rn is R-linear ((sr)n=s(rn)); I⊆kerρ since n∈N[I]; Thm III.5.14 gives φ_n. OK.
- (d) Sol: Φ additive and R-linear (pointwise ops); Φ(φ)∈N[I] by (b). Injective: φ(r+I)=rφ(1+I), so Φ(φ)=0 ⇒ φ=0. Surjective: Φ(φ_n)=n. Ex III.5.12. OK.
- (e) Sol: N[aZ]={x̄: k·a·x̄=0 ∀k}={x̄: b|ax}={x̄: (b/g)|x} = ⟨\overline{b/g}⟩, which has b/(b/g)=g elements, ≅Z/gZ. a=30,b=21: g=3, N[I]={0̄,7̄,14̄}≅Z/3Z. Suff: OK (note "b|ax" is independent of representative — worth one line). Stmt: OK. Check against Aluffi Ex III.6.17: matches (Aluffi has no commutativity hypothesis and gets only an iso of groups; sheet adds commutativity for the R-module version — fine).

## Problem 7 (products, coproducts, Hom)

- (a) Sol: supp(0)=∅; supp(x-y)⊆supp x∪supp y; supp(rx)⊆supp x; π_b, i_b componentwise ⇒ homs; i_b lands in ⊕. OK.
- (b) Sol: φ(p)=(φ_a(p))_a forced, componentwise hom, uniqueness since a family is determined by its components. OK.
- (c) Sol: finite sum since support finite; rewrite over any finite S⊇supp; additivity with S=supp x∪supp y; R-linearity since supp(rx)⊆supp x and r distributes over finite sums; ψ i_b=ψ_b; uniqueness: ψ′(x)=ψ′(Σ_S i_a(m_a))=Σψ_a(m_a). Suff: OK (the uniqueness clause of the "finite support" fact is never needed — only existence of the decomposition). Stmt OK.
- (d) Sol: Ψ(ψ)=(ψ i_a)_a; additive; bijective by (c). Suff: "isomorphism of abelian groups" requires bijective group hom ⇒ iso; **Ex III.5.12 not listed in 7's BYS** (standard group theory, acceptable). Also the abelian-group structure on ∏_a Hom(M_a,N) is the product of abelian groups (Z-modules) — implicit, OK.
- (e) Sol: same with (b). OK.

## Problem 8 (idempotents)

- (a) Sol: σ additive and R-linear componentwise; onto since K+L=M; k+l=0 ⇒ k=-l∈K∩L=0. Ex III.5.12. OK.
- (b) Sol: p(m-p(m))=p(m)-p²(m)=0; m=(m-p(m))+p(m). OK.
- (c) Sol: x=p(y) ⇒ p(x)=p²(y)=x; x∈ker∩im ⇒ x=p(x)=0. OK.
- (d) Sol: σ:ker p⊕im p→M iso; inverse m↦(m-p(m),p(m)) since σ of it is m and σ bijective. OK.
- (e) Sol: (1-p)(m-p(m))=m-2p(m)+p²(m)=m-p(m). im(1-p)⊆ker p by (b); m∈ker p ⇒ m=(1-p)m. ker(1-p)={m: m=p(m)}=im p by (c). OK. Stmt OK.

## Problem 9 (quotient of a direct sum)

- (a) Sol: componentwise subgroup criterion. Suff: **Use cites subgroup criterion; not in 9's BYS** (minor).
- (b) Sol: f=(π1∘pr1)×(π2∘pr2) via Prop III.6.1; onto trivially. Suff: pr_i being homs is from Problem 7(a)/Prop III.6.1, fine.
- (c) Sol: f(a1,a2)=0 ⇔ a_i∈B_i. OK.
- (d) Sol: Cor III.5.16: (a1,a2)+(B1⊕B2)↦(a1+B1,a2+B2); direct check: difference in B1⊕B2 ⇒ componentwise differences in B_i. OK.
- (e) Sol: A_i=Z, B1=2Z, B2=3Z. For Z^r/2Z^r: Stmt: **"2Z^r" is not defined; must be read as {2x}=2Z⊕…⊕2Z** (one line would fix). OK otherwise.

## Problem 10 (free modules of finite rank)

- (a) Sol: (r_i)=Σr_ie_i coordinatewise; uniqueness by comparing coordinates. OK.
- (b) Sol: additivity via (r_i+s_i)f(i)=…; R-linearity via (rr_i)f(i)=r(r_if(i)) and r(Σ)=Σr(…). φ(e_i)=Σ_j δ_ij f(j)=f(i). Suff: **φ(e_i)=f(i) uses 0_R·f(j)=0_M (Problem 1(a)), not cited**. Minor.
- (c) Sol: ψ(Σr_ie_i)=Σr_iψ(e_i)=Σr_if(i). OK.
- (d) Sol: Φ additive, R-linear if R commutative; onto by (b) (take f(i)=m_i), injective by (c). Ex III.5.12. OK.
- (e) Sol: im φ={Σr_if(i)} = ⟨f(1),…,f(n)⟩ (definition "all finite sums"); generated ⇔ im=M ⇔ onto. OK.

## Problem 11 (exactness spot by spot)

- (a) Sol: exact at L ⇔ kerα=im(0→L)=0 ⇔ injective (1(e)); exact at N ⇔ imβ=ker(N→0)=N ⇔ onto. OK.
- (b) Sol: im(0→M)=0=ker(M→0)=M. OK.
- (c) Sol: injective (at M) and surjective (at M′), Ex III.5.12. OK. Matches Aluffi Ex III.7.2 (Aluffi: M≅M′).
- (d) Sol: α:L→kerφ (corestriction, hom since kerφ submodule) injective, image=kerφ ⇒ bijective ⇒ iso. OK.
- (e) Sol: β onto, kerβ=imφ, Cor III.5.16 ⇒ M′/imφ≅N via m′+imφ↦β(m′). OK. Matches Aluffi Ex III.7.3.

## Problem 12 (SES; non-split)

- (a) Sol: ι injective; im ι=kerφ=kerφ′; φ′ onto. OK.
- (b) Sol: ·2 injective (2x=0⇒x=0), π onto, im(·2)=2Z=kerπ. OK.
- (c) Sol: 2s(1̄)=s(2·1̄)=s(0̄)=0 ⇒ s(1̄)=0 (Z torsion-free); s(0̄)=0. OK.
- (d) Sol: (0,1̄) has order 2; in Z, 2x=0 ⇒ x=0, so no element of order 2. OK.
- (e) Sol: splitting gives g:Z≅L′⊕N′ and h:Z/2Z≅N′; (0,h(1̄)) has order 2 in L′⊕N′ (h preserves order); g⁻¹ of it has order 2 in Z — contradiction. Suff: the Hint's route "L′⊕N′≅Z⊕Z/2Z" needs "direct sum of isomorphisms is an isomorphism" (not provided); the route via (0,h(1̄)) avoids it. Stmt: OK. Remark: **(c) is never used**; it would give a second proof via Prop III.7.5 (no right inverse), but Prop III.7.5 is not in 12's BYS. Worth a sentence saying what (c) is for.

## Problem 13 (split mono/epi)

- (a) Sol: ψφ=f⁻¹π_{L′}gφ=f⁻¹π_{L′}i_{L′}f=id. Stmt: π_{L′} is not defined in Problem 12 (only π_{N′}); obvious analogue. OK.
- (b) Sol: θ is a hom (coproduct map); ψ(n-φψ(n))=0; θτ(n)=n; τθ(m,k)=(m+ψ(k), φ(m)+k-φ(m+ψ(k)))=(m,k) using ψ(k)=0, ψφ=id. τ is a hom ⇒ iso. Suff: Prop III.6.1 (θ hom) not cited in 13's BYS — minor.
- (c) Sol: injective: k=φ(m) ⇒ m=ψφ(m)=ψ(k)=0; onto: n+imφ=(n-φψ(n))+imφ. Ex III.5.12. OK.
- (d) Sol: left square θ⁻¹(φ(m))=(m,0); right square π₂θ⁻¹(n)=n-φψ(n)=κ⁻¹(n+imφ). Stmt: **to conclude "split" one must also know 0→M→N→cokerφ→0 is exact, i.e. φ injective (immediate from ψφ=id). Not asked anywhere.** Minor omission.
- (e) Sol: φ(m-sφ(m))=0; τ∘inv(k,n)=(k+s(n)-sφ(k+s(n)),φ(k+s(n)))=(k,n); inv∘τ(m)=m. Stmt: "surjective with a right inverse" — surjectivity is implied by φs=id; redundant hypothesis.
- Goal-level Stmt: **"Goal: prove Prop. III.7.5" overclaims: the direction "0→kerφ→M→N→0 split ⇒ φ has a right inverse" is never asked** (it is s=g⁻¹i_{N′}h, mirror of (a)). Aluffi's Ex III.7.6 asks for the whole split-epi part.

## Problem 14 (free ⇒ splits)

- (a) Sol: choose m_a with φ(m_a)=α(j(a)); β induced by a↦m_a; φβ and α agree on j(A) ⇒ equal by uniqueness. OK.
- (b) Sol: A≠∅ (else F=0: id_F and 0 agree vacuously on j(∅), so id=0); pick a0, α induced by a0↦n, others ↦0; lift ⇒ n=φ(β(j(a0))). Suff: the implication F≠0 ⇒ A≠∅ is asserted in the Hint without proof; one line (above). Minor.
- (c) Sol: N=F, α=id_F. OK.
- (d) Sol: Prop III.7.5 gives splitting of 0→kerφ→M→F→0. Suff: **the sequence in (c) is 0→M′→M→F→0, not 0→kerφ→M→F→0; transferring the splitting needs M′≅kerφ via the given injection (Problem 11(d)) plus composing the diagrams.** Easiest: define g(m)=(m-sφ(m),φ(m)) into kerφ⊕F... or directly prove splitting with L′=M′. One-line gap, but it is exactly the kind of identification the sheet otherwise insists on.
- (e) Sol: Cleanest with provided facts: if Z/2Z were free on A with j, A≠∅; f:A→Z, a0↦1 gives a hom Z/2Z→Z sending j(a0)↦1≠0, contradicting Problem 12(c). The Use/Hint route instead asserts "every nonzero element of Z^{⊕A} has infinite order" and implicitly **identifies an arbitrary free module on A with Z^{⊕A}** (uniqueness of free modules up to iso — not in BYS; BYS only says Z^{⊕A} *is* free). Also "consistent with Problem 12": if Z/2Z were free, (d) would split the non-split sequence of 12(b). Flag: missing fact (uniqueness of free module) in the suggested route; also hint wording "j(a0) would have order 2" is loose (its image in Z/2Z would have order ≤2 while j(a0) has infinite order).

## Problem 15 (Hom(-,L) left exact)

- (a) Sol: (f+f′)∘α=f∘α+f′∘α. OK.
- (b) Sol: gβ=0 ⇒ g(β(n))=0 ∀n, β onto ⇒ g=0. OK.
- (c) Sol: gβα=0 since βα=0. OK.
- (d) Sol: g(p)=f(n) for any n with β(n)=p; n-n′∈kerβ=imα ⇒ f(n)=f(n′); additivity/R-linearity by choosing n+n′, rn. Suff: OK by hand (Thm III.5.14/Cor III.5.16 not in 15's BYS, not needed). Stmt OK.
- (e) Sol: α*(f)(1)=f(2)=2f(1)=0 ⇒ α*(f)=0 (hom from Z determined by f(1)); Hom(Z,Z/2Z)≅Z/2Z≠0. OK.
- (f) Sol: split ⇒ left inverse ρ of α (computation of 13(a) works for any split SES); given h, f=hρ, α*(f)=h. Suff: BYS paraphrases Prop III.7.5 as "a split injection α has a left inverse" — Aluffi's statement concerns 0→M→N→cokerα→0, not 0→M→N→P→0; the paraphrase is true (by the 13(a) computation) but is not literally Prop III.7.5. Minor.

## Problem 16 (snake I)

- (a) Sol: μ(α1ℓ)=α0(λℓ)=0; ν(β1m)=β0(μm)=0. OK.
- (b) Sol: α0(λx)=μ(α1x)∈imμ, so L0→M0→cokerμ kills imλ ⇒ Thm III.5.14; similarly β0(μx)=ν(β1x)∈imν. OK.
- (c) Sol: restriction of injective map. OK.
- (d) Sol: β1α1=0. OK.
- (e) Sol: m∈kerμ, β1m=0 ⇒ m=α1ℓ; α0(λℓ)=μ(m)=0 ⇒ λℓ=0 (α0 injective) ⇒ ℓ∈kerλ. OK.

## Problem 17 (connecting map)

- (a) Sol: β1 onto; β0(μc)=ν(β1c)=ν(a)=0; ker β0=imα0; α0 injective ⇒ e unique. OK.
- (b) Sol: c′-c=α1(g); μc′=μc+α0λg ⇒ α0e′=α0(e+λg) ⇒ e′=e+λg. OK.
- (c) Sol: c1+c2 lifts a1+a2, rc1 lifts ra1; μ(c1+c2)=α0(e1+e2), μ(rc1)=α0(re1). OK.
- (d) Sol: μα1=·4=α0λ; β0μ(x)=π(2x)=0=νβ1(x). kerν=Z/2Z, cokerλ=Z/2Z. c=1, d=2, e=1: δ(1̄)=1+2Z≠0 ⇒ δ bijective (2-element sets) ⇒ iso. Consistency: kerλ=kerμ=0, ᾱ0=0, β̄0 iso, sequence 0→0→0→Z/2→Z/2→Z/2→Z/2→0 exact. OK.

## Problem 18 (snake III)

- (a) Sol: choose c∈kerμ: d=0, e=0. OK.
- (b) Sol: e=λg; μ(c-α1g)=α0e-α0λg=0; β1(c-α1g)=a. Suff OK. Stmt/Use: **Use (b) lists "α0 injective" but the argument never uses it** (μ(α1g)=α0λg=α0e directly). Over-listed hypothesis; harmless.
- (c) Sol: ᾱ0δ(a)=α0(e)+imμ=μ(c)+imμ=0. OK.
- (d) Sol: α0ℓ=μc; a=β1c; ν(a)=β0μc=β0α0ℓ=0; with this c, e=ℓ, δ(a)=ℓ+imλ. Uses only β0α0=0 and uniqueness of e. Use lists "kerβ0=imα0" — only the ⊇ (complex) half needed. Minor.

## Problem 19 (snake IV, short five)

- (a) Sol: β̄0ᾱ0=0 from β0α0=0. If β0m=νn, n=β1c, then β0(m-μc)=0 ⇒ m-μc=α0ℓ ⇒ m+imμ=ᾱ0(ℓ+imλ). OK.
- (b) Sol: β0 onto. OK.
- (c) Sol: cokerμ=0, kerν=0 ⇒ 0→cokerλ→0 and 0→cokerν→0 exact ⇒ both 0 (Ex III.7.1) ⇒ λ, ν onto; ν injective ⇒ bijective ⇒ iso. Suff: **"bijective ⇒ isomorphism" (Ex III.5.12) not in 19's BYS.** Minor. Matches Aluffi Cor III.7.12 and its proof.
- (d) Sol: kers and cokers of λ, ν vanish ⇒ 0→kerμ→0, 0→cokerμ→0 ⇒ μ bijective ⇒ iso. Same Ex III.5.12 remark.

## Problem 20 (four lemma, mono)

- (a) Sol: δ(h1c)=h0(γc)=0 ⇒ h1c=0. OK.
- (b) Sol: c=g1b (exact at C1); g0(βb)=γ(c)=0 ⇒ βb=f0a0 (exact at B0). OK.
- (c) Sol: a0=αa1; β(f1a1)=f0αa1=βb ⇒ b=f1a1. OK.
- (d) Sol: c=g1f1a1=0. OK.
- (e) Sol: not used: exactness of bottom row at C0, and the "ker⊆im" half at B1 of top row. Stmt OK. BYS pointer: Prop III.6.2 "(full statement: Problem 19)" — **Problem 19's version omits the mono/epi clauses quoted here**, so the pointer does not lead to the version used. Minor.

## Problem 21 (four lemma epi; five lemma)

- (a) Sol: h0c0=δd1; ε(k1d1)=k0δd1=k0h0c0=0 ⇒ k1d1=0. OK.
- (b) Sol: d1=h1c1 (exact at D1); h0(γc1)=δh1c1=h0c0. OK.
- (c) Sol: c0-γc1=g0b0 (exact at C0), b0=βb1, g0βb1=γg1b1 ⇒ c0=γ(c1+g1b1). OK.
- (d) Hypotheses: (a) δ onto, 3rd square, k0h0=0, ε injective; (b) exact D1, 2nd square; (c) exact C0, β onto, 1st square. Unused: exactness of top row at C1, bottom row at D0 beyond complex.
- (e) Sol: left block ABCD: α onto, β,δ injective ⇒ γ injective (Problem 20); right block BCDE: β,δ onto, ε injective ⇒ γ onto; Ex III.5.12. Name conventions of 20/21 consistent (g: B→C, h: C→D). OK. Matches Aluffi Ex III.7.12–7.14.

## Problem 22 (Z/mn ≅ Z/m ⊕ Z/n)

- (a) Sol: f = product of the two projections (Prop III.6.1). Suff: **Use cites Prop III.6.1, not in 22's BYS** (only "Direct sum: Problem 7" pointer; Prop III.6.1 is stated in Problem 7, so reachable). Minor.
- (b) Sol: f(k)=0 ⇔ m|k and n|k ⇔ lcm|k. gcd=1 ⇒ lcm=mn. OK.
- (c) Sol: f̄ well defined and injective (Thm III.5.15 / 2(e)); |Z/mn|=mn=|Z/m⊕Z/n| ⇒ bijective; iso by Ex III.5.12 (not in BYS; or: f̄ bijective ⇒ f onto ⇒ Cor III.5.16). Suff: sizes "mn elements" of Z/m⊕Z/n standard. OK.
- (d) Sol: L=lcm=mn/g<mn kills every (x,y) ⇒ every element has order ≤L<mn; 1̄∈Z/mn has order mn; iso preserves orders ⇒ not iso. OK.
- (e) Sol: Z/12≅Z/4⊕Z/3 yes; Z/12≇Z/2⊕Z/6 (g=2). OK.

## Problem 23 (abelian groups of order 400)

- (a) Sol: by (1) of Thm IV.6.6 and unique factorisation, only p=2,5 occur and the 2-exponents sum to 4, 5-exponents to 2; uniqueness ⇒ classes ↔ (partition of 4, partition of 2); every pair realised. 5·2=10 classes. OK.
- (b),(c) Sol (elementary divisors → invariant factors):
  1. 16,25 → Z/400
  2. 16; 5,5 → Z/5⊕Z/80
  3. 8,2; 25 → Z/2⊕Z/200
  4. 8,2; 5,5 → Z/10⊕Z/40
  5. 4,4; 25 → Z/4⊕Z/100
  6. 4,4; 5,5 → Z/20⊕Z/20
  7. 4,2,2; 25 → Z/2⊕Z/2⊕Z/100
  8. 4,2,2; 5,5 → Z/2⊕Z/10⊕Z/20
  9. 2,2,2,2; 25 → Z/2⊕Z/2⊕Z/2⊕Z/50
  10. 2,2,2,2; 5,5 → Z/2⊕Z/2⊕Z/10⊕Z/10
  Hint example (2²,2,2 & 5,5 → 2, 10, 20) matches #8. OK.
- (d) Sol: cyclic only #1. Exponent | 20: #6, #8, #10 (three groups). OK.
- (e) Sol: Z/100≅Z/4⊕Z/25 (Problem 22), then Z/4⊕Z/100≅Z/4⊕(Z/4⊕Z/25). Suff: **needs "A⊕B≅A⊕B′ if B≅B′" (id⊕iso is iso), not provided**; Use mentions only associativity. Minor. Stmt OK. Thm IV.6.6 statement matches Aluffi (checked).

## Problem 24 (reading a presentation)

- (a) Sol: q bijective, so φ(q(Z²))=φ(Z²); im(φq)=imφ; coker equal. Suff: uses matrix of φ∘q is AQ (composition ↔ product) — not stated in BYS; standard. OK.
- (b) Sol: Z³→Z³→coker(pφ) kills imφ since p(φx)∈im(pφ); Thm III.5.14; inverse from p⁻¹ similarly; composites identity on representatives. OK.
- (c) Sol: C2←C2−3C1 gives [[1,0],[2,−3],[5,−6]]; R2←R2−2R1, R3←R3−5R1 give [[1,0],[0,−3],[0,−6]]. Q=[[1,−3],[0,1]], P1=[[1,0,0],[−2,1,0],[0,0,1]], P2=[[1,0,0],[0,1,0],[−5,0,1]]. OK.
- (d) Sol: matrix = id_Z ⊕ ψ with ψ(1)=(−3,−6); Ex VI.4.16 ⇒ coker ≅ coker(id_Z)⊕cokerψ = 0⊕cokerψ ≅ cokerψ. Then (−3,−6)→(3,0). Suff: **φ⊕ψ (the map on direct sums) is used but not defined in BYS** (Aluffi's Ex VI.4.16 defines it). Stmt: **ERROR in Hint (d): "Then R1←−R1, R2←R2−2R1" applied in that order gives (−3,−6)→(3,−6)→(3,−12), not (3,0).** Correct: R2←R2−2R1 first [(−3,0)] then R1←−R1; or R1←−R1 then R2←R2+2R1; or (Aluffi's wording "change the sign") C1←−C1 then R2←R2−2R1.
- (e) Sol: im={(3k,0)}=3Z⊕0; Problem 9 ⇒ Z/3Z⊕Z/0 ≅ Z/3⊕Z. Chain of isos gives G≅Z/3⊕Z. Cross-check: gcd of entries 1, gcd of 2×2 minors (−3,−6,3)=3 ⇒ Smith form diag(1,3) ⇒ G≅Z/3⊕Z. OK.

## Problem 25 (torsion and rank)

- (a) Sol: 0 torsion (1≠0); rm=0, sn=0 ⇒ (rs)(m−n)=s(rm)−r(sn)=0 with rs≠0 (domain); t·m: r(tm)=t(rm)=0. Suff OK.
- (b) Sol: in Z/6, 2̄ (3̄·2̄=0), 3̄ (2̄·3̄=0) torsion, 2̄+3̄=5̄ a unit ⇒ r·5̄=0 ⇒ r=0 ⇒ not torsion. OK.
- (c) Sol: k(x,t)=0, k≠0 ⇒ kx=0 ⇒ x=0; conversely (0,t) killed by t's k. OK.
- (d) Sol: Problem 9 with B1=0, B2=T: (Z^r⊕T)/(0⊕T)≅Z^r/0⊕T/T≅Z^r. f(Tor M)⊆Tor M′ (kf(m)=f(km)=0), same for f⁻¹ ⇒ equality; restriction iso; induced iso on quotients via Thm III.5.14 both ways. Suff: Z^r/0≅Z^r and T/T=0 trivial. Stmt: (c),(d) are stated for M **equal** to Z^r⊕T; for M≅Z^r⊕T one composes with (d) — fine, but the goal "Tor(M) and r depend only on M" needs that combination spelled out once. Minor.
- (e) Sol: f(2x)=2f(x) ⇒ f(2Z^r)⊆2Z^s; ⊇ by surjectivity; induced iso Z^r/2Z^r≅Z^s/2Z^s; 2^r=2^s ⇒ r=s. OK. Same "2Z^r" notation remark as Problem 9.

## Problem 26 (cohomology of small complexes)

- (a) Sol: H1=kerφ/im(0→M1)=kerφ/0≅kerφ; H0=ker(M0→0)/imφ=cokerφ. Dictionary M^{-i}=M_i: complex is 0→M^{-1}→M^0→0 with d^{-1}=φ, so H^{-1}≅kerφ, H^0≅cokerφ. Stmt: **the dictionary yields degrees −1,0, whereas the Results bullet presents the §IX.3.3 statement for 0→M^0→M^1→0 (degrees 0,1) as if it were the translation. Getting degrees 0,1 needs a shift (or just redo the computation).** Ambiguous / off-by-one in what "translate" should produce. Should say: "the dictionary gives H^{-1}=kerφ, H^0=cokerφ for the complex in degrees −1,0; shifting degrees by one (or the same computation) gives the §IX.3.3 form."
- (b) Sol: x≡x′ (2) ⇒ 2x≡2x′ (4): d^{-1} well defined, additive. d^0d^{-1}(x̄)=4x̄=0; d^{i+1}d^i=·4=0 on Z/4; maps out of/into 0 are 0. Stmt: d^i for i<−1 not specified (forced 0) — fine.
- (c) Sol: C^{-1}: ker d^{-1}={x̄: 4|2x}={0̄}=im(0); C^0: im d^{-1}={0̄,2̄}=ker(·2); C^i (i≥1): im(·2)=ker(·2)={0̄,2̄}; C^i (i<−1): 0. Exact. OK.
- (d) Sol: H^0=ker(·2)={0̄,2̄}≅Z/2, H^1=Z/4/{0̄,2̄}≅Z/2 (group of order 2), other H^i=0. OK.
- (e) Sol: H^0=ker(·2 on Z)=0, H^1=Z/2Z. Only C^• is exact. Stmt: name E^• reused in Problem 28 for a different complex (0→Z→id Z→0). Minor clash.

## Problem 27 (H^i functorial)

- (a) Sol: d_M^iα^i z=α^{i+1}d_L^i z=0. OK.
- (b) Sol: α^i d_L^{i-1}y=d_M^{i-1}α^{i-1}y. OK.
- (c) Sol: ker d_L^i →α^i ker d_M^i → H^i(M) kills im d_L^{i-1} by (b); Thm III.5.14. OK.
- (d) Sol: [z]↦[z]; [β^iα^iz]=H(β)[α^iz]; [(α+α′)^i z]=[α^iz]+[α′^iz]. Suff: α+α′ is a morphism (BYS says sums are degreewise; that the sum commutes with d is implicit — one line). OK.
- (e) Sol: H(α)H(α⁻¹)=H(id)=id both ways. OK. Lemma IX.3.4 matches Aluffi (additive covariant functor).

## Problem 28 (homotopy ⇒ same cohomology)

- (a) Sol: β^iz−α^iz=d_M^{i-1}h^iz+h^{i+1}d_L^iz=d_M^{i-1}(h^iz)∈im d_M^{i-1}. OK.
- (b) Sol: H(α)H(β)=H(αβ)=H(id)=id and H(β)H(α)=id. OK.
- (c) Sol: h^1=id:E^1→E^0, others 0. Degree 0: d^{-1}h^0+h^1d^0=0+id=id. Degree 1: d^0h^1+h^2d^1=id+0=id. Other degrees: 0=0. OK.
- (d) Sol: H^i(id)=H^i(0) ⇒ id=0 on H^i(E) ⇒ H^i=0. Homotopy equivalence to 0: E→0→E composite is 0 ~ id_E (by (c), direction 0→id matches Def IX.4.9's βα~id); 0→E→0 is id_0. OK. Def IX.4.8/4.9, Prop 4.10, Cor 4.11 match Aluffi (checked).

## Problem 29 (homotopy is an equivalence relation)

- (a) Stmt: **SIGN/DIRECTION ERROR. Under Def IX.4.8, "β−α ∼ 0" means there is h′ with 0−(β−α)=dh′+h′d, so h′=−h, not "the same h". With the same h the correct statement is "α∼β ⇔ 0∼β−α".** The Use line ("β−α versus (β−α)−0") confirms 0∼(β−α) was intended. Also, symmetry is only proved in (b), so (a) cannot appeal to it. Sol (corrected): α∼β via h ⇔ β−α=dh+hd ⇔ (β−α)−0=dh+hd ⇔ 0∼β−α via h.
- (b) Sol: reflexive h=0; symmetric −h; transitive h+h′. OK.
- (c) Sol: α^i=d^{i-1}h^i+h^{i+1}d^i ⇒ β^iα^i=d^{i-1}(β^{i-1}h^i)+(β^ih^{i+1})d^i, so H^i=β^{i-1}h^i works (H^{i+1}=β^ih^{i+1}). Second: β^iα^i=d^{i-1}(k^iα^i)+(k^{i+1}α^{i+1})d^i. OK. Stmt: (c) uses "homotopy from 0 to α" (0∼α) while the cited Ex IX.4.6(i) says "α∼0"; consistent only after symmetry (b). Minor.
- (d) Sol: by (a) 0∼α1−α0 and 0∼β1−β0; by (c) 0∼β1(α1−α0) and 0∼(β1−β0)α0; sum of null-homotopic maps is null-homotopic (add homotopies; or via transitivity: f∼f+g using g's homotopy); so 0∼β1α1−β0α0, i.e. β0α0∼β1α1 by (a). Suff: "sum of two null-homotopic morphisms is null-homotopic" not stated; derivable from (b)'s computation. Minor.
- (e) Sol: (α′α)(ββ′)=α′(αβ)β′ ∼ α′β′ ∼ id (using (d) with the fixed factors homotopic to themselves, then transitivity); similarly (ββ′)(α′α)=β(β′α′)α ∼ βα ∼ id. OK. Stmt: goal says "the second half" of Ex IX.4.4 but only transitivity is asked; reflexivity (id) and symmetry (swap α,β) are trivial but unmentioned.

---

## Phase-1 summary of statement-level issues (before reading solutions)

1. **P24 Hint (d)**: row-operation sequence "R1←−R1, R2←R2−2R1" is wrong in the stated order (gives (3,−12)).
2. **P29(a)**: "β−α ∼ 0 with the same h" is false under Def IX.4.8 (needs −h, or read as 0 ∼ β−α).
3. **P26(a)/Results**: Example III.7.7 via the dictionary gives degrees −1,0; the quoted §IX.3.3 form is in degrees 0,1 — needs an explicit shift remark.
4. **P13 Goal**: "prove Prop. III.7.5" — direction "split ⇒ right inverse" never asked; also exactness (φ injective) in (d) not asked.
5. **P14(d)**: Prop III.7.5 is about 0→kerφ→M→N→0; the sequence in (c) has M′; identification M′≅kerφ and transfer of splitting not addressed. **P14(e)** suggested route needs "free module on A ≅ Z^{⊕A}" (uniqueness), not provided; a route via Problem 12(c) avoids it.
6. **P1(c)**: needs r·0=0, not proved in (a) (it's derivable but not indicated).
7. **P3 Hint (a)**: "y1,y2∈N" should be "∈M′".
8. Missing pointers to facts used in Use blocks: subgroup criterion in P6, P9; Prop III.6.1 in P13, P22; Ex III.5.12 in P7, P19, P22; Problem 1(a) in P10(b); id⊕iso in P12(e) (hint route), P23(e); φ⊕ψ undefined in P24(d).
9. P20 pointer "Prop III.6.2 (full statement: Problem 19)": P19's version lacks the mono/epi clauses quoted in P20.
10. P18 Use (b) lists "α0 injective" which is not needed; P12(c) unused in P12(e); P5 Hint "careful" note misdirected; "2Z^r" undefined (P9, P25).
