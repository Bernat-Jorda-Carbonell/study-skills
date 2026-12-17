# Verification A, Phase 1: independent solutions, Problems 1–15

Written before opening any sol-*.tex / solutions.* file. Only the problem's own
Before-you-start (BYS) block, the earlier problems it points to, and standard
undergraduate facts are used. Conventions follow Hatcher: f·g means f first, then g.
beta_h[f]=[h·f·h̄] for h from x0 to x1, mapping pi1(X,x1)->pi1(X,x0).

---------------------------------------------------------------------------
## Problem 1: the product is well defined on classes

Setup: F: f0≃f1 (paths x0->x1), G: g0≃g1 (paths x1->x2).

(a) Condition (1) for F gives f_t(1)=F(1,t)=x1 for all t. Condition (1) for G gives
g_t(0)=G(0,t)=x1. So f_t(1)=g_t(0), and f_t·g_t is defined for every t.
- SUFFICIENT: yes. STATEMENT: yes.

(b) H(s,t)=F(2s,t) on [0,1/2]×I, and H(s,t)=G(2s-1,t) on [1/2,1]×I.
- SUFFICIENT: yes. STATEMENT: yes.

(c) On A=[0,1/2]×I, H|_A = F∘a, where a(s,t)=(2s,t) maps A into I×I. This is continuous as a composition. On B=[1/2,1]×I, H|_B = G∘b with b(s,t)=(2s-1,t), mapping B into I×I. A and B are closed in I×I and A∪B=I×I. What must be checked on A∩B={s=1/2} is that the two formulas agree there, so that H is a single function: F(1,t)=x1=G(0,t). The pasting lemma then gives continuity.
- SUFFICIENT: yes. STATEMENT: yes.

(d) H(0,t)=F(0,t)=x0 and H(1,t)=G(1,t)=x2 for all t. H(s,0)=(f0·g0)(s) and H(s,1)=(f1·g1)(s). So H is a homotopy of paths and f0·g0≃f1·g1. For loops (x0=x1=x2), if f0,f1∈[f] and g0,g1∈[g], then [f0·g0]=[f1·g1], so the operation is well defined.
- SUFFICIENT: yes.
- STATEMENT: essentially yes. Cosmetic issue: the setup has paths x0->x1->x2, but the conclusion is about pi1(X,x0). It should say "specialise to x0=x1=x2".

(e) K(s,t)=F(s,2t) for t≤1/2 and F'(s,2t-1) for t≥1/2. On t=1/2: F(s,1)=f1(s)=F'(s,0), so K is a function. Each piece is a composition with (s,t)->(s,2t) or (s,t)->(s,2t-1), which map the closed half-squares into I×I. The pasting lemma gives continuity. K(0,t)=x0 and K(1,t)=x1 on both halves. K(·,0)=f0 and K(·,1)=f2.
- SUFFICIENT: essentially yes. The BYS "Compositions" bullet lists only (s,t)->(2s,t) and (2s-1,t), not (s,2t) and (s,2t-1). This is a trivial gap, covered by the same polynomial argument.
- STATEMENT: yes.

---------------------------------------------------------------------------
## Problem 2: reparametrization and associativity

(a) φ(s), s∈I, so φ_t(s) is a convex combination of points of I and lies in I. The map (s,t)->φ(s) is φ∘pr1, and (s,t)->ts is a product, so (s,t)->φ_t(s) is continuous. Then (s,t)->f(φ_t(s)) is continuous as a composition. φ_t(0)=0 and φ_t(1)=1, so the endpoints f(0) and f(1) are fixed. At t=0 the map is fφ, and at t=1 it is f. So this is a homotopy of paths fφ≃f.
- SUFFICIENT: yes. "Compositions" is only in Problem 1's BYS, but it is standard.
- STATEMENT: yes.

(b) ((f·g)·h)(u) = f(4u) on [0,1/4], g(4u-1) on [1/4,1/2], h(2u-1) on [1/2,1].
(f·(g·h))(s) = f(2s) on [0,1/2], g(4s-2) on [1/2,3/4], h(4s-3) on [3/4,1].
- SUFFICIENT: yes. STATEMENT: yes.

(c) φ(s)=s/2 on [0,1/2], s-1/4 on [1/2,3/4], 2s-1 on [3/4,1]. At 1/2 both formulas give 1/4, and at 3/4 both give 1/2, so φ is continuous by the pasting lemma (applied twice). φ(0)=0 and φ(1)=1. The pieces map [0,1/2]->[0,1/4], [1/2,3/4]->[1/4,1/2] and [3/4,1]->[1/2,1], so on each piece the matching branch of (b) applies:
- f(4·s/2)=f(2s);
- g(4(s-1/4)-1)=g(4s-2);
- h(2(2s-1)-1)=h(4s-3).

Note that the check "φ maps piece k into piece k" is load-bearing.
- SUFFICIENT: yes. STATEMENT: yes.

(d) f·(g·h)=((f·g)·h)φ≃(f·g)·h by (a). For loops, [f]([g][h])=[f·(g·h)]=[(f·g)·h]=([f][g])[h]. Problem 1(d) (well-definedness) is what makes [f]([g][h]) meaningful: [g][h] is a class, and multiplying it by [f] must not depend on the representative chosen.
- SUFFICIENT: yes. STATEMENT: yes.

---------------------------------------------------------------------------
## Problem 3: identity and inverses

(a) Take φ(s)=min(2s,1). It is continuous (min and composition), with φ(0)=0 and φ(1)=1.
- s≤1/2: fφ(s)=f(2s).
- s≥1/2: fφ(s)=f(1)=x1=c(2s-1).

So f·c=fφ≃f by Problem 2(a).
- SUFFICIENT: yes. STATEMENT: yes.

(b) Take φ(s)=max(0,2s-1).
- s≤1/2: fφ(s)=f(0)=x0=c(2s).
- s≥1/2: fφ(s)=f(2s-1).

So c·f=fφ≃f.
- SUFFICIENT: yes, but continuity of max is NOT in the BYS (only min is). Either prove it by pasting (0 on [0,1/2], 2s-1 on [1/2,1], agreeing at 1/2) or use max(a,b)=-min(-a,-b). Trivial gap.
- STATEMENT: yes.

(c) The arguments lie in I: 2s∈[0,1] for s≤1/2, 2-2s∈[0,1] for s≥1/2, and 1-t∈I, so each min lies in I. Both pieces are continuous (min, compositions). At s=1/2 both formulas give f(min(1,1-t))=f(1-t), so the pasting lemma applies.
- t=0, s≤1/2: f(min(2s,1))=f(2s).
- t=0, s≥1/2: f(min(2-2s,1))=f(2-2s)=f̄(2s-1).

So H(·,0)=f·f̄. At t=1 we get f(min(·,0))=f(0)=x0, the constant path. At s=0: f(min(0,1-t))=f(0)=x0. At s=1: f(min(0,1-t))=x0.
- SUFFICIENT: yes. STATEMENT: yes.

(d) f̄ is a path x1->x0, and the inverse of f̄ is f. Applying (c) to f̄ gives f̄·f≃constant at f̄(0)=x1. For loops at x0 (x1=x0):
- associativity: Problem 2(d);
- the operation is well defined: Problem 1(d);
- [c] is a two-sided identity: (a), (b);
- [f̄] is a two-sided inverse: (c), (d).

So pi1(X,x0) is a group.
- SUFFICIENT: yes (with Problems 1 and 2 as the statement says).
- STATEMENT: yes.

---------------------------------------------------------------------------
## Problem 4: cancellation

Endpoints. Say g0,g1 run x1->x2. Then f_i(1)=x1, and f0·g0≃f1·g1 forces f0(0)=f1(0)=x0. So f0,f1 run x0->x1, ḡ0 runs x2->x1, g_i·ḡ0 is a loop at x1, and all products in the chain are defined.

(a) f0≃f0·c_{x1} (Problem 3 plus symmetry). Also c_{x1}≃g0·ḡ0 (Problem 3 plus symmetry). Holding f0 fixed, Problem 1 gives f0·c≃f0·(g0·ḡ0). Transitivity finishes the step.

(b) Problem 2 associativity, read right to left (symmetry).

(c) Problem 1 with f0·g0≃f1·g1 (hypothesis) and ḡ0≃ḡ0 (constant homotopy). The products are defined since (f1·g1)(1)=x2=ḡ0(0).

(d) Problem 2.

(e) g1≃g0 (symmetry). Problem 1 with ḡ0 fixed gives g1·ḡ0≃g0·ḡ0. Problem 1 again with f1 fixed gives the step.

(f) Problem 3 (g0·ḡ0≃c) plus Problem 1 (f1 fixed), then f1·c≃f1.

Conclude by transitivity.

- SUFFICIENT: NO, strictly. The chain needs symmetry and transitivity of ≃ (Prop 1.2), and Prop 1.2 is not in Problem 4's BYS. The BYS only imports *definitions* from Problem 1 and the single result "products respect ≃". The Use line mentions "symmetry, Prop. 1.2" for (e), but symmetry is also needed in (a), (b) and (f), and transitivity is needed for the conclusion. The bullet "inverse of a homotopy is a homotopy of inverses" is not needed, since only ḡ0 appears. That is harmless.
- STATEMENT: correct.
- HINT: "Each step uses Problem 1 with one factor held fixed by the constant homotopy" is inaccurate. Steps (b) and (d) use Problem 2 (associativity), not Problem 1. Step (e) uses Problem 1 twice, with a different factor held fixed each time. This is cosmetic but mildly misleading.

---------------------------------------------------------------------------
## Problem 5: change of basepoint

(a) f0≃f1 (loops at x1). Problem 1 with h̄ fixed gives f0·h̄≃f1·h̄. Problem 1 again with h fixed gives h·(f0·h̄)≃h·(f1·h̄).
- SUFFICIENT: yes. STATEMENT: yes.

(b) For f,g loops at x1, using groupoid laws with brackets freely (Problem 2):
f·g ≃ f·c ≃ f·(h̄·h)·g. Here h̄·h≃c_{x1} comes from Problem 3 applied to the path h̄. So
h·(f·g)·h̄ ≃ (h·f·h̄)·(h·g·h̄), that is, β_h([f][g])=β_h[f]β_h[g].
- SUFFICIENT: yes. The BYS states "h·h̄≃c". The version h̄·h≃c needed here follows from it applied to h̄, using that the inverse of h̄ is h (definition).
- STATEMENT: yes.

(c) β_{h̄}: pi1(X,x0)->pi1(X,x1), β_{h̄}[f]=[h̄·f·h], since the inverse of h̄ is h.
- β_{h̄}β_h[f]=[h̄·h·f·h̄·h]=[c·f·c]=[f].
- β_hβ_{h̄}[g]=[h·h̄·g·h·h̄]=[g].

So β_h is a bijective homomorphism, which is Prop 1.5.
- SUFFICIENT: yes. STATEMENT: yes.

(d) Take h_t: h≃h'. Then h̄_t: h̄≃h̄' (BYS bullet from Problem 4). Problem 1 applied to h_t, the constant homotopy on f, and h̄_t (twice, with brackets) gives h·f·h̄≃h'·f·h̄'.
- SUFFICIENT: yes. STATEMENT: yes.

(e) The inverse of h·k is k̄·h̄ *exactly*: for s≤1/2 both sides equal k(1-2s), and for s≥1/2 both equal h(2-2s). So
β_{h·k}[f]=[(h·k)·f·(k̄·h̄)]=[h·(k·f·k̄)·h̄]=β_h(β_k[f]).
Domains: β_k: pi1(x2)->pi1(x1), and β_h: pi1(x1)->pi1(x0). This matches β_{h·k}: pi1(x2)->pi1(x0).
- SUFFICIENT: yes. STATEMENT: yes.
- Source remark: "Lee's Φ_g[f]=[ḡ·f·g] for g from p to q is Hatcher's β_ḡ" checks out. ḡ runs q->p, so β_ḡ: pi1(p)->pi1(q) with β_ḡ[f]=[ḡ·f·g].

---------------------------------------------------------------------------
## Problem 6: pi1 abelian iff β_h depends only on endpoints

(a) β_{h'}^{-1}=β_{h̄'}: pi1(x0)->pi1(x1). By 5(e) (h̄' runs x1->x0), β_h∘β_{h̄'}=β_{h·h̄'}. Here γ:=h·h̄' is a loop at x0, and the inverse of γ is h'·h̄ (exactly). So β_γ[f]=[γ][f][γ̄]=[γ][f][γ]^{-1}, which is conjugation by [h·h̄'].
- SUFFICIENT: NO, strictly. The identification [γ̄]=[γ]^{-1} in pi1(X,x0) (Problem 3(d)) is not in Problem 6's BYS. It is needed to turn [γ][f][γ̄] into a conjugation. Minor.
- STATEMENT: yes.

(b) If pi1(X,x0) is abelian, conjugation is the identity. So β_hβ_{h'}^{-1}=id, which gives β_h=β_{h'}. For paths h,h' from any x to any y: pi1(X,x)≅pi1(X,x0) by Prop 1.5 (path-connected), so it is abelian. Running the same argument with x in place of x0 gives β_h=β_{h'}.
- SUFFICIENT: yes. STATEMENT: yes.

(c) A loop γ at x0 and the constant path c are both paths x0->x0, so β_γ=β_c=id (β_c[g]=[c·g·c]=[g]). By (a) (h=γ, h'=c), β_γ is conjugation by [γ·c̄]=[γ]. So [γ][g][γ]^{-1}=[g].
- SUFFICIENT: as for (a), needs [γ̄]=[γ]^{-1} and γ·c≃γ (Problem 3), not listed.
- STATEMENT: yes.

---------------------------------------------------------------------------
## Problem 7: induced homomorphisms, naturality

(a) If F: f0≃f1 (loops at x0), then φ∘F is continuous, φF(0,t)=φ(x0)=y0 and φF(1,t)=y0. So φf0≃φf1, and φf is a loop at y0.
- SUFFICIENT: yes. STATEMENT: yes.

(b) φ(f·g)(s)=φ(f(2s)) for s≤1/2 and φ(g(2s-1)) for s≥1/2, which is ((φf)·(φg))(s). So φ_*([f][g])=[φ(f·g)]=[(φf)·(φg)]=φ_*[f]φ_*[g].
- SUFFICIENT: yes. STATEMENT: yes.

(c) (φψ)_*[f]=[φψf]=φ_*[ψf]=φ_*ψ_*[f], and 1_*[f]=[f]. For a homeomorphism φ:(X,x0)->(Y,y0), ψ=φ^{-1} satisfies ψ(y0)=x0. Then φ_*ψ_*=1 and ψ_*φ_*=1, so φ_* is bijective, hence an isomorphism.
- SUFFICIENT: yes.
- STATEMENT: yes. Cosmetic: the BYS lists functoriality as a *Result*, and (c) asks to prove it. (e) has the same issue: the basepoint-preserving claim is listed as a Result. A student could just cite them. Suggest marking them "(to be proved in (c)/(e))".

(d) φ(h·f·h̄)=(φh)·(φf)·(φh̄) by (b), applied twice with a fixed bracketing. Also φh̄ is exactly the inverse of φh. So φ_*β_h[f]=[(φh)·(φf)·(inverse of φh)]=β_{φh}φ_*[f].
Domains and codomains:
- β_h: pi1(X,x1)->pi1(X,x0), then φ_*: ->pi1(Y,φ(x0)).
- φ_*: pi1(X,x1)->pi1(Y,φ(x1)), then β_{φh}: ->pi1(Y,φ(x0)), since φh runs φ(x0)->φ(x1).

This matches the stated maps.
- SUFFICIENT: yes.
- STATEMENT: yes (φ_* is used at both basepoints x0 and x1; implicit, fine).

(e) The homotopy is (s,t)->Φ(f(s),t)=Φ∘(f×1_I), which is continuous. Endpoints: Φ(x0,t)=φ_t(x0)=y0. At t=0 the map is φ0f, and at t=1 it is φ1f. So [φ0f]=[φ1f].
- SUFFICIENT: yes. STATEMENT: yes.

---------------------------------------------------------------------------
## Problem 8: pi1 of a product

(a) p1,p2 are continuous (apply the criterion to 1_{X×Y}) and send (x0,y0) to x0 and y0. By Problem 7, p_{i*} are well-defined homomorphisms. A map into a direct product with homomorphic components is a homomorphism.
- SUFFICIENT: yes. STATEMENT: yes.

(b) Given loops g at x0 and h at y0, set f=(g,h). It is continuous by the criterion, is a loop at (x0,y0), and p1f=g, p2f=h. So Ψ[f]=([g],[h]).
- SUFFICIENT: yes. STATEMENT: yes.

(c) Suppose Ψ[f]=(1,1), with G: p1f≃c_{x0} and H: p2f≃c_{y0}. Set K=(G,H): I×I->X×Y. It is continuous by the criterion. K(s,0)=f(s), K(s,1)=(x0,y0), and K(0,t)=K(1,t)=(x0,y0). So [f]=1. A homomorphism with trivial kernel is injective.
- SUFFICIENT: yes. STATEMENT: yes.

(d) pi1(S^1×S^1,(x0,x0))≅pi1(S^1)×pi1(S^1)≅Z×Z. Under this identification:
- (1,0) corresponds to the loop s->(ω(s),x0);
- (0,1) corresponds to s->(x0,ω(s)).

Path-connectedness of X and Y was not used. With basepoints fixed, Ψ is an isomorphism for arbitrary spaces. It is only needed to drop basepoints.
- SUFFICIENT: yes. STATEMENT: yes. Cosmetic: Prop 1.12 is listed as a Result although it is being proved.

---------------------------------------------------------------------------
## Problem 9: retracts

(a) ri=1_A, so r_*i_*=(ri)_*=1. Hence i_* is injective (basepoint x0∈A, r(x0)=x0).
- SUFFICIENT: yes. STATEMENT: yes.

(b) Basepoint (z0,x0) with z0∈S^1 and x0=(1,0).
- pi1(X)≅pi1(S^1)×pi1(D^2)≅Z×0≅Z (Problem 8, convexity, Thm 1.7).
- pi1(A)≅Z×Z.

Let λ(s)=(z0,ω(s)). Then Ψ_A[λ]=([c],[ω])≠1, since [ω] generates an infinite cyclic group and so is ≠1. In X, K(s,t)=(z0,(1-t)ω(s)+t x0) lies in S^1×D^2 (convexity), is continuous (criterion), and has K(0,t)=K(1,t)=(z0,x0), because ω(0)=ω(1)=x0. Also K(·,1) is constant. So i_*[λ]=1 and i_* is not injective. By (a) there is no retraction.
- SUFFICIENT: yes. STATEMENT: yes (z0 arbitrary, unnamed; fine).

(c) Write γ(s)=[2s,1] (s≤1/2) and [2s-1,-1] (s≥1/2).
- At s=1/2: [1,1] versus [0,-1]. The relation (0,y)~(1,-y) with y=-1 gives (0,-1)~(1,1), so the two agree.
- Each piece is q∘(continuous map into the square), so γ is continuous by the pasting lemma.
- γ(0)=[0,1] and γ(1)=[1,-1]=[0,1] (y=1), so γ is a loop at b=[0,1].
- "Once around ∂M": the BYS gives that γ induces a homeomorphism S^1->∂M.
- r_1[x,y]=[x,0], so r_1γ(s)=[2s,0] (s≤1/2) and [2s-1,0] (s≥1/2). This is (c·c)(s) exactly, where c(s)=[s,0] is a loop at [0,0]=[1,0].
- SUFFICIENT: yes. STATEMENT: yes ("once around" is informal, backed by the Given).

(d) Let j: C->M. r_1j=1_C. jr_1 is r_1 as a map M->M, and r_t gives jr_1≃1_M. So r_1 is a homotopy equivalence, and Prop 1.18 makes r_{1*}: pi1(M,b)->pi1(C,r_1(b)=[0,0]) an isomorphism. Then r_{1*}i_*[γ]=[r_1γ]=[c·c]=[c]^2. Put u:=r_{1*}^{-1}[c]. It generates pi1(M,b) (an isomorphism maps generators to generators), and r_{1*}(u^2)=[c]^2, so i_*[γ]=u^2.

If ρ: M->∂M were a retraction, then [γ]=ρ_*i_*[γ]=ρ_*(u)^2. Writing ρ_*(u)=[γ]^k gives [γ]=[γ]^{2k}, which means 1=2k in Z. That is impossible.
- SUFFICIENT: yes.
- STATEMENT: yes. Basepoints are consistent: b∈∂M, r_1(b)=[0,0]=c(0).

---------------------------------------------------------------------------
## Problem 10: loops of maps are central

(a) h(t)=F(x0,t)=F∘ι(t), where ι(t)=(x0,t) is continuous into X×I. h(0)=f0(x0)=x0 and h(1)=f1(x0)=x0.
- SUFFICIENT: essentially. Continuity of t->(x0,t) (product topology) is not in this BYS, but it is standard (and in Problem 8's BYS).
- STATEMENT: yes.

(b) Lemma 1.19 with φ_t=f_t gives φ0_*=β_hφ1_* as maps pi1(X,x0)->pi1(X,x0). Here β_h: pi1(X,h(1))->pi1(X,h(0)), and h(0)=h(1)=x0. Since φ0_*=φ1_*=1, [g]=β_h[g]=[h·g·h̄]=[h][g][h]^{-1}.
- SUFFICIENT: uses [h̄]=[h]^{-1} (Problem 3), which is not in the BYS. Minor.
- STATEMENT: yes.

(c) So [h][g]=[g][h] for all [g], that is, [h]∈Z(pi1(X,x0)).
- SUFFICIENT: yes. STATEMENT: yes.

(d) f_t(z)=e^{2πit}z is continuous on S^1×I, and f0=f1=1. h(t)=f_t(1,0)=(cos2πt,sin2πt)=ω(t). [ω] is central, consistent with pi1(S^1)≅Z being abelian.
- SUFFICIENT: yes. STATEMENT: yes.

---------------------------------------------------------------------------
## Problem 11: path lifting

(a) z∈U_z, so {U_z} covers S^1 and {f^{-1}(U_z)} is an open cover of the compact metric space I. Take a Lebesgue number δ, choose m with 1/m<δ, and set t_i=i/m. Each [t_{i-1},t_i] has diameter 1/m<δ, so it lies in some f^{-1}(U_{z_i}).
- SUFFICIENT: yes. STATEMENT: yes.

(b) f(t_{i-1})∈U_i, so f̃(t_{i-1})∈p^{-1}(U_i). The sheets are disjoint, so exactly one sheet Ũ_i contains it. Since f([t_{i-1},t_i])⊂U_i, g:=(p|_{Ũ_i})^{-1}∘f is defined on [t_{i-1},t_i] and continuous (inverse of a homeomorphism, composition).

At t_{i-1}, g(t_{i-1}) is the unique point of Ũ_i over f(t_{i-1}). f̃(t_{i-1})∈Ũ_i lies over f(t_{i-1}), so the two agree. The pasting lemma on the closed sets [0,t_{i-1}] and [t_{i-1},t_i] of [0,t_i] gives continuity. Also pg=f, since p∘(p|)^{-1}=1_{U_i}. Start the induction with f̃(0)=x̃0 and continue to i=m.
- SUFFICIENT: yes. STATEMENT: yes.

(c) f̃([t_{i-1},t_i]) is connected (image of an interval) and lies in p^{-1}(U_i), since pf̃=f lands in U_i. That set is a disjoint union of open sheets, so f̃([t_{i-1},t_i]) lies in one sheet: the one containing f̃(t_{i-1}), namely Ũ_i. The same holds for f̃', because f̃'(t_{i-1})=f̃(t_{i-1}). p is injective on Ũ_i and pf̃=pf̃'=f, so f̃=f̃' on [t_{i-1},t_i]. Induction gives agreement on all of I. (Use the partition of (a), which depends only on f.)
- SUFFICIENT: yes. STATEMENT: yes.

(d) s->ns is continuous, p(ns)=ω_n(s), and it starts at 0. By uniqueness it is the lift. Its endpoint is n.
- SUFFICIENT: yes. STATEMENT: yes.

---------------------------------------------------------------------------
## Problem 12: pi1(S^1)≅Z, endomorphisms

(a) pf̃(1)=f(1)=x0, so f̃(1)∈p^{-1}(x0)=Z.
- SUFFICIENT: yes. STATEMENT: yes.

(b) Take f_t: f0≃f1 (loops at x0). By fact (b) there is a lifted homotopy f̃_t starting at 0 with f̃_t(1) independent of t. f̃_0 is a lift of f0 starting at 0, so by uniqueness in fact (a) it is the lift of f0. Likewise f̃_1 is the lift of f1. So deg[f0]=f̃_0(1)=f̃_1(1)=deg[f1].
- SUFFICIENT: yes. STATEMENT: yes.

(c) Let m=f̃(1). The path g̃+m is continuous, starts at m, and satisfies p(g̃+m)=g. The product L=f̃·(g̃+m) is defined, continuous (pasting), satisfies pL=f·g (check each half), and has L(0)=0. By uniqueness, L is the lift of f·g. So deg[f·g]=g̃(1)+m=deg[f]+deg[g].
- SUFFICIENT: yes. STATEMENT: yes.

(d) Surjective: deg[ω_n]=n (Problem 11(d)).
Injective: suppose deg[f]=0, so f̃ is a loop at 0 in R. The map (s,t)->(1-t)f̃(s) is continuous, a homotopy of loops at 0 from f̃ to c_0. Composing with p gives a homotopy of loops at x0 from f to the constant. So ker deg=1, and deg is injective.
- SUFFICIENT: yes. STATEMENT: yes.

(e) φ_k(z)=z^k is continuous (complex multiplication; z^{-1}=z̄ on S^1). |z^k|=1, and φ_k(1)=1. φ_kω(s)=(e^{2πis})^k=e^{2πiks}=ω_k(s). So φ_{k*}[ω]=[ω_k], and [ω_k]=[ω]^k because deg is an injective homomorphism and both sides have degree k. A homomorphism ψ: pi1(S^1)->pi1(S^1) has ψ[ω]=[ω]^k for some k. Then ψ and φ_{k*} agree on the generator, so ψ=φ_{k*}.
- SUFFICIENT: yes (continuity of z->z^k is a standard fact, not listed; fine).
- STATEMENT: yes.

---------------------------------------------------------------------------
## Problem 13: Brouwer

(a) |x+λu|^2=|u|^2λ^2+2<x,u>λ+(|x|^2-1). Here a=|u|^2>0 (u≠0) and c=|x|^2-1≤0. By the quadratic-root fact the roots are real, their product is c/a≤0, and the larger root λ(x)=(-b+√(b^2-4ac))/(2a)≥0. Set r(x)=x+λ(x)u(x), which satisfies |r(x)|=1. This is the point where the ray from h(x) through x leaves D^2 (Hatcher's r).
- SUFFICIENT: yes. STATEMENT: yes.

(b) u, a, b, c are continuous. b^2-4ac≥0 (since -4ac≥0), so the square root is continuous on its domain. a≠0. So λ, and hence r, is continuous, with image in S^1.
- SUFFICIENT: yes. STATEMENT: yes.

(c) For |x|=1, c=0 and b=2(1-<x,h(x)>)≥2(1-|x||h(x)|)≥0. Then λ=(-b+|b|)/(2a)=0, so r(x)=x.
- SUFFICIENT: yes. STATEMENT: yes.

(d) r is a retraction D^2->S^1. Prop 1.17 makes i_*: Z≅pi1(S^1)->pi1(D^2)=0 injective, which is impossible.
- SUFFICIENT: yes. STATEMENT: yes.

---------------------------------------------------------------------------
## Problem 14: three equivalent conditions

(a) Take F: S^1×I->X with F(z,0)=f(z) and F(z,1)=x* (reverse the homotopy if it runs the other way).
- Well defined: if Q(z,t)=Q(z',t'), then either (z,t)=(z',t'), or t=t'=1 and F(z,1)=x*=F(z',1).
- Continuous: Q is a quotient map by the closed map lemma, and gQ=F is continuous.
- g(z)=g(Q(z,0))=f(z).
- SUFFICIENT: yes. STATEMENT: yes.

(b) Define f(e(s))=γ(s).
- Well defined: requires e(s)=e(s') ⇒ s=s' or {s,s'}={0,1}, plus γ(0)=γ(1).
- Continuous: e is a quotient map (closed map lemma) and fe=γ.

Extend f to g. The point (1-t)e(s)+t(1,0) lies in D^2 (convex). G is continuous, with:
- G(s,0)=g(e(s))=γ(s);
- G(s,1)=g(1,0)=f(e(0))=x0;
- G(0,t)=G(1,t)=g(1,0)=x0.

So [γ]=1.
- SUFFICIENT: NO, strictly. The fibre description of e (e(s)=e(s') iff s=s' or {s,s'}={0,1}) is NOT in the BYS. Only Q's fibres are described. It is needed for well-definedness of f here and of F in (c). It is an elementary fact (injectivity of s->e^{2πis} on [0,1)), but a sheet that insists on rigour should state it next to Q's fibres.
- STATEMENT: yes.

(c) Set x0=f(1,0). fe is a loop at x0. Take a nullhomotopy G of loops: G(s,0)=fe(s), G(s,1)=x0, G(0,t)=G(1,t)=x0. Define F(e(s),t)=G(s,t).
- Well defined: (e×1)(s,t)=(e×1)(s',t') ⇒ t=t' and (s=s' or {s,s'}={0,1}), and G(0,t)=G(1,t).
- Continuous: e×1 is a quotient map (closed map lemma), and F(e×1)=G.
- F(z,0)=f(z) and F(z,1)=x0.
- SUFFICIENT: same missing fibre fact for e×1_I.
- STATEMENT: yes.

(d) (⇒) Simply connected gives π1(X,x)=0 for all x. By (c)⇒(A), every f is homotopic to some constant c_x. Two constants c_x, c_y are homotopic via (z,t)->γ(t), where γ is a path x->y. So all maps S^1->X are homotopic (symmetry and transitivity of ≃).
(⇐) X≠∅, so a constant map exists, and every map is homotopic to it. That is (A), hence (C). For path-connectedness, a homotopy c_x≃c_y restricted to (1,0)×I is a path x->y.
- SUFFICIENT: NO, strictly. It uses that homotopy of maps S^1->X is an equivalence relation (transitivity and symmetry). Prop 1.2 is only for paths, and neither is in this BYS. Standard (Hatcher Ch. 0), but unlisted.
- STATEMENT: mostly. Edge case: under the BYS definition "path-connected with trivial pi1", X=∅ is vacuously path-connected, and "pi1 trivial at all basepoints" is vacuous. So ∅ would count as simply connected while the right side demands X≠∅, and (⇒) fails for ∅. Hatcher's statement simply omits "X≠∅". Fix by defining simply-connected as "nonempty, path-connected, with trivial pi1", or drop the X≠∅ and note the convention. Cosmetic/edge case.

---------------------------------------------------------------------------
## Problem 15: attaching an n-cell, n≥2

(a) U1=X\{y} is open (Given). It is path-connected: for x∈U1, t->r_t(x) is a path in U1 from x to r_1(x)∈A, and A is path-connected. U2=e^n is open and homeomorphic to the open disk, which is convex, hence path-connected. U1∩U2=e^n\{y} is homeomorphic to the open disk minus 0, which is path-connected for n≥2. U1∪U2=X, and x1∈U1∩U2.
- SUFFICIENT: yes. STATEMENT: yes.

(b) Lemma 1.15 writes [f]=[f_1]...[f_m], with each f_i a loop at x1 in U1 or U2. pi1(U2,x1)=0, because U2 is homeomorphic to a convex set and homeomorphisms induce isomorphisms. So each U2-factor is nullhomotopic in U2, hence in X. The rest are images of classes in pi1(U1,x1), and the image is a subgroup, so [f]∈im.
- SUFFICIENT: strictly NO. Homeomorphism-invariance of pi1 (Problem 7(c)) is not in Problem 15's BYS. The BYS says "convex sets have pi1=0", but e^n is not convex; only the open disk is. Minor.
- STATEMENT: yes.

(c) Let j: U1->X be the inclusion and k a path in U1 from a to x1. Then β_k: pi1(U1,x1)->pi1(U1,a) and β_{jk}: pi1(X,x1)->pi1(X,a) are isomorphisms. Naturality gives j_*β_k=β_{jk}j_*. So j_*^{(a)}=β_{jk}∘j_*^{(x1)}∘β_k^{-1}, a composite of surjections, hence surjective. A is a deformation retract of U1 and a∈A, so pi1(A,a)->pi1(U1,a) is an isomorphism (Prop 1.17). The inclusion A->X is j∘(A->U1). By functoriality, pi1(A,a)->pi1(X,a) is surjective.
- SUFFICIENT: functoriality ((φψ)_*=φ_*ψ_*) is not in this BYS (only naturality is). Minor.
- STATEMENT: yes. Direction check: β_k with k from a to x1 maps pi1(x1)->pi1(a). Correct.

(d) S^1∨S^2 ≅ S^1 with a 2-cell attached by the constant map at the wedge point. By (c), pi1(S^1)->pi1(S^1∨S^2) is surjective. The map collapsing S^2 to the wedge point is a retraction, so the same map is injective by Prop 1.17. So it is an isomorphism, and the group is ≅Z.
- SUFFICIENT: NO, strictly. Two facts are missing.
  - The homeomorphism S^1⊔D^2/(∂D^2 -> point) ≅ S^1∨S^2. The Given only covers "D^2 attached to a *point* gives S^2", not attaching to S^1.
  - Continuity of the collapse map S^1∨S^2->S^1. It needs the quotient property, which is in Problem 14's BYS but not here.

  Both are standard.
- STATEMENT: yes.

---------------------------------------------------------------------------
## Phase 1 summary
No false statements found in Problems 1–15. Sufficiency gaps, all minor and all "standard" facts:
- P4: Prop 1.2 (symmetry/transitivity) not imported.
- P6, P10: [γ̄]=[γ]^{-1} (Problem 3) not imported.
- P14: fibres of e and e×1_I not stated; homotopy of maps is an equivalence relation.
- P15: homeomorphism invariance, functoriality, the S^1∨S^2 model and continuity of the collapse map.
- P3(b): max not listed (pasting suffices).
- P1(e): (s,2t) maps not listed.

Hint inaccuracy: P4 "Each step uses Problem 1 ...". Edge case: P14(d) empty space. Cosmetic: P7/P8 list the result to be proved under "Results".
