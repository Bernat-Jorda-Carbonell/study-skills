# Phase 1: blind solutions (written before opening after/)

Format per problem: sub-parts with (i) my solution, (ii) sufficiency of the Before-you-start (BYS) block, (iii) statement issues. "OK" means no issue found. "Missing" lists facts I used that are neither in the BYS nor in a block it points to.

---

## Problem 1 (inversion and squaring)
- (a) (i) For all g,h: ι(gh)=ι(g)ι(h), i.e. (gh)^{-1}=g^{-1}h^{-1}. Equivalently h^{-1}g^{-1}=g^{-1}h^{-1} for all g,h. (ii) OK. (iii) OK.
- (b) (i) If G is commutative, h^{-1}g^{-1}=g^{-1}h^{-1}. (ii) OK. (iii) OK.
- (c) (i) Given a,b, put g=a^{-1}, h=b^{-1}. Then h^{-1}g^{-1}=ba and g^{-1}h^{-1}=ab, so ab=ba. (ii) This only needs (g^{-1})^{-1}=g, which is in the BYS. The Use line says "inversion is a bijection", which is more than needed but harmless. (iii) OK.
- (d) (i) s is a hom iff for all g,h: ghgh=gghh. Cancelling g on the left and h on the right gives hg=gh. Conversely, commutativity gives ghgh=gghh. (ii) OK. (iii) OK.

## Problem 2 (reduction maps)
- (a) (i) n | a'−a and m | n give m | a'−a, so [a]_m=[a']_m. (ii) OK. (iii) OK.
- (b) (i) π^n_m(π_n(a))=π^n_m([a]_n)=[a]_m=π_m(a). (ii) OK.
- (c) (i) π^n_m([a]_n+[b]_n)=π^n_m([a+b]_n)=[a+b]_m=[a]_m+[b]_m. (ii) OK.
- (d) (i) [0]_n=[n]_n, but [0]_m≠[n]_m because m∤n. (ii) OK.
- (e) (i) Thm II.7.12 with G=Z, N=nZ (normal since Z is commutative), φ=π_m. The check is nZ ⊆ ker π_m = mZ, i.e. m | n. This gives φ̃: Z/nZ→Z/mZ with φ̃∘π_n=π_m, which is π^n_m. Here §II.7.5 identifies the quotient group with Z/nZ. (ii) ker π_m=mZ is given in §II.7.5. OK. (iii) OK.

## Problem 3 (CRT)
- (a) (i) Both components are homs by Problem 2 (m | mn, n | mn). Prop II.3.4 gives φ([a]_{mn})=([a]_m,[a]_n). (ii) OK.
- (b) (i) φ([a])=0 iff m|a and n|a iff mn|a (the divisibility fact; the converse is trivial) iff [a]_{mn}=0. So ker φ={0}. (ii) OK.
- (c) (i) Injective by Prop II.6.12. Both sides have mn elements, so φ is bijective. (ii) **Missing:** |Z/nZ|=n is used but never stated in this BYS or the Problem 2 block. (iii) OK.
- (d) (i) Prop II.4.3. OK.
- (e) (i) φ: 0↦(0,0), 1↦(1,1), 2↦(0,2), 3↦(1,0), 4↦(0,1), 5↦(1,2). So φ^{-1}([1]_2,[0]_3)=[3]_6. OK.
- (f) (i) [1]_4 has order 4. In Z/2×Z/2, 2(u,v)=(0,0), so every element has order ≤2. Prop II.4.8 then rules out an isomorphism. (ii) OK.

## Problem 4 (G×H coproduct in Ab)
- (a) (i) (a+a',0)=(a,0)+(a',0). OK.
- (b) (i) σ((a,b)+(a',b'))=f(a)+f(a')+g(b)+g(b'). Swapping f(a') and g(b) needs K commutative. OK.
- (c) (i) σ(a,0)=f(a)+g(0)=f(a), using Prop II.3.2. OK.
- (d) (i) τ(a,b)=τ(i_G a + i_H b)=f(a)+g(b). OK.
- (iii) No issues.

## Problem 5 (C2×C3 not a coproduct in Grp)
- (a) (i) u: the only nontrivial check is u(c·c)=u(e)=e=x². Injective since x≠e. For v: v(d^a d^b)=v(d^{(a+b) mod 3})=y^{(a+b) mod 3}=y^{a+b} because y³=e. Injective since e,y,y² are distinct (the six listed elements are distinct). OK.
- (b) (i) A unique hom σ: C2×C3→S3 with σ∘i_2=u and σ∘i_3=v. OK.
- (c) (i) xy=yx=xy² gives y=y² (cancel x), then e=y (cancel y), a contradiction. OK.
- (d) (i) xy=σ(i_2 c)σ(i_3 d)=σ(i_2(c)i_3(d))=σ(i_3(d)i_2(c))=yx. This contradicts (c). OK.

## Problem 6 (inner automorphisms)
- (a)–(e) are standard. (b) γ_gγ_h(a)=gh a h^{-1}g^{-1}=(gh)a(gh)^{-1}, and γ_{g^{-1}} is the two-sided inverse. (e) g∈ker γ ⟺ gag^{-1}=a for all a ⟺ g∈Z(G). (ii) OK. "A function with a two-sided inverse is bijective" is a standard set fact. (iii) OK.

## Problem 7 (j injective)
- (a) (i) If j(a)=j(b) with a≠b, take G,f with f(a)≠f(b). Then f(a)=φj(a)=φj(b)=f(b), a contradiction. OK.
- (b) (i) G=Z/2Z, f(a)=[1], everything else ↦[0]. OK.
- (c) OK.

## Problem 8 (F({x,y}) = Z*Z)
- (a) (i) f(x)=φ_1(1), f(y)=φ_2(1); σ comes from the UP of F. OK.
- (b) (i) σ∘i_1 is a hom Z→G with value σ(j(x))=φ_1(1) at 1, so it equals φ_1. (ii) Uses "a composite of homs is a hom" (standard, not listed). Negligible.
- (c) (i) σ'(j(x))=σ'(i_1(1))=φ_1(1)=f(x), and likewise for y. Uniqueness in the UP gives σ'=σ. OK.

## Problem 9 (F(A) non-abelian)
- (a) φ(j(a))=x, φ(j(b))=y. (b) Apply φ to both products to get xy≠yx. OK.

## Problem 10 (Z^n free abelian)
- (a) (i) m_ie_i=(0,…,m_i,…,0) because multiples are computed componentwise; summing gives the tuple. Coefficients are the coordinates. (ii) "Multiples in Z^{⊕n} are componentwise" is implicit (induction). Negligible.
- (b) (i) The hom property is regrouping of a finite sum in abelian G. φ(e_i)=f(i). OK.
- (c) (i) ψ(Σm_ie_i)=Σm_iψ(e_i)=Σm_if(i). OK.
- (d) (i) Commutativity is used in (b). For S3: the formula is φ(m_1,m_2)=x^{m_1}y^{m_2}. Then φ(e_2+e_1)=φ(1,1)=xy ≠ yx=φ(e_2)φ(e_1). Better: any hom from an abelian group has abelian image, but x and y don't commute. OK.

## Problem 11 (rank via mod 2)
- (a) (i) 2F is a subgroup: 2g−2g'=2(g−g'), and 0=2·0. ∼ is an equivalence relation via the usual three checks. Compatibility: (g+f)−(g+f')=f−f'. OK.
- (b) (i) ρ is componentwise π_2. It is surjective, and its kernel is "all coordinates even" = 2F (componentwise multiples). OK.
- (c) (i) Cor II.8.2 gives F/2F≅(Z/2)^n. The ∼-classes are the cosets f+2F (f'∼f ⟺ f'∈f+2F, using −2F=2F), and the operations agree. Size 2^n. OK.
- (d) (i) α(2g)=2α(g). Apply Thm II.7.12 to π'∘α, whose kernel contains 2F. Get ᾱ(g+2F)=α(g)+2F', and similarly for α^{-1}. The composites are identities on representatives. So 2^n=2^m and n=m. (ii) Uses that α^{-1} is a hom (definition of isomorphism; not in this BYS but standard). OK.

## Problem 12
- (a)–(d) are standard via Prop II.6.2 and II.3.2. In (d) ⇐: φ(a^{-1}b)=e ⇒ a^{-1}b=e ⇒ a=b. OK, no issues.

## Problem 13
- (a) (i) Reflexive: e∈H. Symmetric: (a^{-1}b)^{-1}=b^{-1}a. Transitive: as in the hint. (ii) Closure under inverses and products and e∈H follow from Def II.6.1. Strictly, the identity of H equals e_G and inverses in H are inverses in G; this is standard but not stated. Negligible.
- (b) (ga)^{-1}(gb)=a^{-1}b. OK.
- (c) [a]={b: b=ah}=aH. aH=bH ⟺ [a]=[b] ⟺ a∼b. OK.
- (d) Both inclusions, as in the hint. OK.
- (e) (i) ι(aH)=Ha^{-1} is a right coset, so L lands in right cosets. L is defined on the set X with no representative chosen, so it is automatically well defined. Inverse: Y↦ι(Y). This needs the mirror of (d), ι(Ha)=a^{-1}H, to land in left cosets, plus ι∘ι=id. If L(aH):=Ha^{-1}, one must check aH=bH ⇒ Ha^{-1}=Hb^{-1}. That holds since a^{-1}b∈H, and Ha^{-1}=Hb^{-1} ⟺ a^{-1}(b^{-1})^{-1}∈H. (ii) The mirror statement and the right-coset criterion are not in the BYS but follow by the same computation. Minor.

## Problem 14
- (a) (i) H∩K is a subgroup of both H and K. Lagrange in H and in K: |H∩K| divides gcd=1. OK.
- (b) (i) uk+vn=1. g=h^u gives g^k=h^{1−vn}=h·(h^n)^{−v}=h. OK.
- (c) (i) Surjective self-map of a finite set ⇒ bijective. Is it a hom in general? **No.** But the hint ("Problem 1 answers the homomorphism question for k=2") is insufficient. For k=2 the hypothesis gcd(2,|G|)=1 forces |G| odd. Problem 1 then says p_2 is a hom iff G is commutative, so a counterexample needs a *non-commutative group of odd order*. The smallest has order 21, and the sheet provides none. A counterexample available within the sheet: G=S_3, k=5 (gcd(5,6)=1). There p_5(g)=g^{-1} because g^6=e (Example II.8.15), and inversion is not a hom on non-commutative S_3 (Problem 1(c) with Problem 5(c)). Or take k=−1 (or k=n−1) in any non-commutative finite group. (iii) **Statement/hint issue:** "Problem 1 answers the homomorphism question for k=2" is misleading. It answers it only conditionally, and no odd-order non-abelian group is available.
- (d) (i) Odd n ⇒ gcd(2,n)=1 ⇒ p_2 is surjective. OK.

## Problem 15
- (a)–(d) Standard. (c): split into g∈H (gH=H=Hg) and g∉H (both equal G∖H). (d): gn=n'g. OK.

## Problem 16
- (a) (i) Orders: e:1, x:2, y:3, y²:3. (xy)²=x(yx)y=x·xy²·y=e, and xy≠e, so |xy|=2. y²x=y(yx)=yxy²=xy⁴=xy, so (xy²)²=x(y²x)y²=x·xy·y²=e, and |xy²|=2. OK.
- (b) (i) {e}, ⟨x⟩, ⟨xy⟩, ⟨xy²⟩, ⟨y⟩, S3. OK.
- (c) (i) ⟨y⟩ has index 2, so it is normal. yxy²=xy⁴=xy∉⟨x⟩. y(xy)y²=yx=xy²∉⟨xy⟩. y(xy²)y²=yxy=xy³=x∉⟨xy²⟩. OK.
- (d) (i) The inclusion ⟨x⟩→S3 has non-normal image. ⟨x⟩ is not a kernel, by Lemma II.7.2. OK.

## Problem 17
- (a) g↦g^n is a hom since G is commutative, and G^n is its image. (b) Standard. (c) (ga)(ga')^{-1}=aa'^{-1}; right translation works even without commutativity. Prop II.7.3. (d) The class of e is {a: a∈G^n}=G^n. Prop II.7.4 with the commutative rewrite gives classes = cosets. (e) a∼b ⟺ a−b∈nZ; quotient Z/nZ. (ii) In (d), Prop II.7.4 needs (†), which follows from compatibility. OK. (iii) OK.

## Problem 18
- (a) Z=ker γ is normal. (b) gZ=x^aZ ⇒ x^{-a}g∈Z. (c) gh=x^{a+b}zw=hg. (d) G is commutative, so Z(G)=G. OK.

## Problem 19
- (a) ker p_B=A×{e}, and p_B is surjective. Cor II.8.2. OK.
- (b) δ is a hom by commutativity, surjective via δ(a,0)=a, with kernel Δ. OK.
- (c) (x,e)(y,y)(x,e)^{-1}=(xyx,y)=(y²,y)∉Δ. OK.
- (d) (a,b)↦ab^{-1} is not a hom. Restricted to {e}×A it is inversion (Problem 1). OK.

## Problem 20
- (a) Compose the projections with the quotient maps; Prop II.3.4. (b) Surjective; ker: g_iH_i=H_i ⟺ g_i∈H_i. (c) Cor II.8.2 (its statement in Problem 11 includes kernel normal). (d) Kernel M∩N. Surjective: a^{-1}b=mn, g=am. Then gM=aM, and am=bn^{-1} gives gN=bN. (e) Z/6Z≅Z/2Z×Z/3Z. (ii) OK. (iii) OK.

## Problem 21
- (a) H⊆N=ker π_N. By hand: g^{-1}g'∈H⊆N. (ii) Uses ker π_N=N (gN=N ⟺ g∈N, which follows from the coset fact). OK.
- (b) Surjective. ker: gH∈ker ⟺ g∈N. And {gH: g∈N}=N/H (if gH=nH with n∈N then g∈nH⊆N). OK.
- (c) Cor II.8.2. OK.
- (d) (gng^{-1})H∈N/H. OK.
- (e) gng^{-1}H=n'H ⇒ gng^{-1}∈n'H⊆N. OK.
- (f) N/H={[0],[4],[8]}. The quotient is ≅Z/4Z. OK.
- (iii) **Statement inconsistency:** the stem says "Let H⊆N be normal subgroups of G", but (e) is the converse, where N must *not* be assumed normal. (e) should explicitly drop that assumption ("Now assume only that N is a subgroup with H⊆N").

## Problem 22
- (a) As in the hint. H is normal in HK since conjugation by elements of HK⊆G preserves H. OK.
- (b) φ = projection ∘ inclusion. Surjective: (hk)H=kH. (ii) **Missing:** the coset criterion aH=bH ⟺ a^{-1}b∈H is used in (b) and (c) (Use line: "(c): cosets") but is not listed in this BYS.
- (c) ker φ={k∈K: kH=H}=H∩K. OK.
- (d) Cor II.8.2. OK.
- (e) |bZ/lZ|=l/b and |dZ/aZ|=a/d, so ab=dl. OK.

## Problem 23
- (a)–(c) Standard. (d) M·SL_n = {M': det M'=det M}. (ii) **Missing:** Use cites Problem 13(c) for (d), but the BYS does not list it. Minor.

## Problem 24
- (a) ε_{x̄} kills 2Z since x̄²=π(x²)=e. (ii) Uses ker π=R, i.e. π(r)=e for r∈R. This is standard (gN=N iff g∈N) but not listed in this BYS. Minor.
- (b) UP of F. (c) Φ(x²)=φ_2([2]_2)=e and Φ(y³)=e. ker Φ is normal (Lemma II.7.2) and contains 𝓡, hence R. (d) Both are homs out of Z/2Z with the same value on [1]. (e) Compare on j(x), j(y), then cancel π. OK.
- (iii) Notation: C_2 is additive here but multiplicative in Problem 5. It is flagged in the BYS, so harmless.

## Problem 25
- (a) φ(ghg^{-1}h^{-1})=φ(g)φ(h)φ(g)^{-1}φ(h)^{-1} (Prop II.3.2, not listed here but standard). The image of a product of commutators^{±1} is again such a product. OK.
- (b) γ_g(N)⊆N. (c) [gN,hN]=[g,h]N=N. (d) α kills commutators, so N⊆ker α. Thm II.7.12. (e) ⇒ via (d) for π_M; ⇐ as in (c). (f) N⊆A∩B, which is normal. (ii) **Missing (minor):** "intersection of normal subgroups is normal" is used in (f). It appears only in the hint (and in Problem 24's BYS), not in this BYS. Commutator translation remark checked: [x^{-1},y^{-1}]=x^{-1}y^{-1}xy is correct, and the two *sets* of commutators coincide.

## Problem 26
- (a) φ from the UP of F, then 25(d) gives φ̄. φ̄∘k=φ∘j=f. (b) ψ̄∘p∘j=f ⇒ ψ̄∘p=φ=φ̄∘p ⇒ ψ̄=φ̄. (c) F/N is abelian (25(c)), and the morphisms out of (k,F/N) are exactly such φ̄. (d) Prop I.5.4; an iso in F^ab_A is a group iso compatible with the maps. Prop II.5.6 is in Problem 10's block. OK.

## Problem 27
- (a) ρε(r)=0 for r∈𝓡. ker(ρε) is normal (Lemma II.7.2; reached only through the pointer to Problem 24) and contains 𝓡, hence R. Thm II.7.12 (L is normal since the group is abelian). OK.
- (b) 25(d) applied to Ψ (the target is abelian). OK.
- (c) Θ comes from the UP of Z^{⊕A} (Prop II.5.6 for general A). Θε and qπ agree on j(a), so by uniqueness in the UP of F(A) they are equal. OK.
- (d) Θ(ε(r))=qπ(r)=e since r∈R=ker π. So ker Θ ⊇ generators of L ⊇ L. Thm II.7.12. (ii) Uses ker π=R (as in 24). Minor.
- (e) As in the hint; both composites are identities. OK.
- (iii) OK. The ≤5 min per step budget is plausible given the hints.

## Problem 28
- (a) 2u=0, so N={0,u}. |Q|=16/2=8 (Lagrange / index). (ii) ⟨u⟩={ku} is not defined in this BYS (it is in Problem 16). Minor.
- (b) Reduce b∈{2,3} by subtracting u. Distinctness: b−b'∈{−1,0,1} can't be ≡2 mod 4. OK.
- (c) |x̄|=4 (k(1,0)∈N ⟺ 4|k). |ȳ|=4 ((0,2)∉N). |x̄+ȳ|=2 ((2,2)∈N). 4ξ=0 for all ξ, so no element of order 8. Not ≅Z/8Z by order preservation. (ii) **Missing:** Prop II.4.8 (isomorphisms preserve order) is used in (c) but is not in this BYS (it is in Problem 3's).
- (d) Well defined: a−b mod 4 and b mod 2 depend only on the classes (Problem 2). ker: a≡b (mod 4) with b even ⇒ (0,0),(2,2). OK.
- (e) Surjectivity is easiest directly: ([c]_4,[d]_2)=ψ([c+d]_4,[d]_4). The hint's "|im ψ|=|P|/|N|" requires applying Cor II.8.2 to the corestriction P→im ψ. As stated in Problem 11, Cor II.8.2 only covers surjective maps, so the hint is slightly circular unless the corestriction step is mentioned. Minor.

## Problem 29
- (a) L=⟨(2,0),(0,3),(2,2)⟩=⟨(2,0),(0,1)⟩=2Z×Z. Z²/L≅Z/2Z×Z/Z≅Z/2Z (Claim II.8.4). [S3,S3] has index 2, so order 3, so it equals ⟨y⟩ (the unique subgroup of order 3, Problem 16). OK.
- (b) n even: L=⟨(2,0),(0,2)⟩, Z²/L≅(Z/2)². n odd: (1,1)=(n,n)−((n−1)/2)((2,0)+(0,2))∈L, so L=⟨(2,0),(1,1)⟩=ker θ, and Z²/L≅Z/2Z. (iii) Use line says "(b): Cor II.8.2", but the n-even case needs Claim II.8.4. Minor.
- (c) Vectors (2,−2),(0,2). L=⟨(2,0),(0,2)⟩, so Q8^ab≅(Z/2)². OK.
- (d) θ(1,−1)=1, so θ is surjective. 3u+2v=0 ⇒ 2|u (needs Euclid's lemma / gcd(2,3)=1, not listed; Problem 3's divisibility fact is a different statement). u=2t ⇒ v=−3t. ker θ=⟨(2,−3)⟩=L, so G^ab≅Z. OK.
- Presentations checked: S3 relation xyxy ⟺ yx=xy². Q8 presentation ⟨a,b|a²=b², a^{-1}ba=b^{-1}⟩ is correct (it forces a⁴=1, order 8). D_{2n} Coxeter presentation is correct.

---
## Phase 1 summary of issues found blind
1. P14(c): the hint via Problem 1 (k=2) cannot produce a counterexample with the sheet's material (it needs a non-abelian group of odd order, min order 21). Use S3 with k=5 (p_5 = inversion), or k=−1.
2. P21: the stem assumes N normal, but (e) is the converse. Hypotheses need splitting.
3. Missing BYS facts: |Z/nZ|=n (P3c); coset criterion (P22b,c; P23d); Prop II.4.8 (P28c); intersection of normal subgroups is normal (P25f); ker(G→G/N)=N (P24a, P27d); Euclid's lemma (P29d); Lemma II.7.2 only via pointer (P27a); Prop II.3.2 (P25a).
4. P28(e) hint: needs corestriction / Cor II.8.2 in non-surjective form, or a direct surjectivity check.
5. P29(b) Use line: n even needs Claim II.8.4, not Cor II.8.2.
6. P13(e): inverse map needs the mirror statement ι(Ha)=a^{-1}H (not in the BYS).
