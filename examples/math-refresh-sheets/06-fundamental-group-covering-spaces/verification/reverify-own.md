# Re-verification, Phase 1: own solutions (written before reading sol-*.tex)

Scope: Problems 4, 12, 14, 15, 16, 21, 25, 29. For each one I used only the Before-you-start block, the blocks of earlier problems it explicitly names, and standard undergraduate facts.

---

## Problem 4: Cancellation

Set-up: $f_i$ runs from $x_0$ to $x_1$ and $g_i$ from $x_1$ to $x_2$.

- **Endpoints.** $f_0\cdot g_0\simeq f_1\cdot g_1$ forces equal start and end points, so $f_0(0)=f_1(0)$ and $g_0(1)=g_1(1)$. Also $g_0\simeq g_1$ gives $g_0(0)=g_1(0)$, so $f_0(1)=g_0(0)=g_1(0)=f_1(1)$. Then $\inv{g_0}$ runs from $x_2$ to $x_1$, and $g_0\cdot\inv{g_0}$ and $g_1\cdot\inv{g_0}$ are defined. Every product in the chain is defined.
- **(a)** $f_0\simeq f_0\cdot c_{x_1}$ (Problem 3 plus symmetry). $c_{x_1}\simeq g_0\cdot\inv{g_0}$ (Problem 3, symmetry). Problem 1 with $f_0$ held fixed gives $f_0\cdot c\simeq f_0\cdot(g_0\cdot\inv{g_0})$. Transitivity finishes.
- **(b), (d)** Associativity for paths (Problem 2), using symmetry where needed.
- **(c)** Problem 1 applied to the hypothesis $f_0\cdot g_0\simeq f_1\cdot g_1$, with $\inv{g_0}$ held fixed by the constant homotopy (reflexivity).
- **(e)** First $g_1\simeq g_0$ (symmetry). Then Problem 1 with $\inv{g_0}$ fixed gives $g_1\cdot\inv{g_0}\simeq g_0\cdot\inv{g_0}$. Then Problem 1 again with $f_1$ fixed. So Problem 1 is used twice, as the hint says.
- **(f)** Mirror of (a).

**Block sufficiency:** sufficient. One bullet is not used in this problem: "inverse of a homotopy is a homotopy of inverses". It is harmless, and Problem 5's block cites it.

**False or ambiguous statements:** none. "$g\cdot\inv g\simeq c$" does not say which constant path is meant; it is the constant at $g(0)$, and this is clear from context.

---

## Problem 12: $\pione(S^1)\cong\Z$, and all endomorphisms are realised

- **(a)** $p\lift f(1)=f(1)=x_0$, so $\lift f(1)\in p^{-1}(x_0)=\Z$.
- **(b)** Take a homotopy of loops $f_t$ from $f_0$ to $f_1$. Fact (b) gives a lift $\lift f_t$ starting at $0$.
  - Each $\lift f_t$ is a lift of $f_t$ starting at $0$, so by uniqueness (Fact (a)) it is the lift of $f_t$ from $0$.
  - $\lift f_t(1)$ does not depend on $t$, so $\deg[f_0]=\deg[f_1]$.
- **(c)** Put $m=\lift f(1)\in\Z$.
  - $\lift f\cdot(\lift g+m)$ is defined because $\lift f(1)=m=\lift g(0)+m$.
  - It covers $f\cdot g$ because $p(x+m)=p(x)$, and it starts at $0$.
  - By uniqueness it is the lift of $f\cdot g$. Its endpoint is $\lift g(1)+m$, so $\deg$ is additive.
- **(d)** Surjective: the lift of $\omega_n$ is $s\mapsto ns$, so $\deg[\omega_n]=n$.
  - Injective: suppose $\deg[f]=0$. Then $(1-t)\lift f$ is a homotopy of loops at $0$ in $\R$. Composing with $p$ gives a nullhomotopy of $f$.
  - So the kernel is trivial and $\deg$ is injective (it is a homomorphism).
- **(e)** $z\mapsto z^k$ is continuous on $S^1$ (it is $\bar z^{|k|}$ when $k<0$), fixes $1$, and $\varphi_k\omega=\omega_k$.
  - Under $\deg$: $\deg[\omega_k]=k=\deg([\omega]^k)$, so $[\omega_k]=[\omega]^k$.
  - A homomorphism $h$ is fixed by $h[\omega]=[\omega]^k$, and $\varphi_{k*}[\omega]=[\omega]^k$. Two homomorphisms that agree on a generator are equal.

**Block sufficiency:** one small gap. Step (e) uses the induced map $\varphi_*$ (its definition, and the fact that it is a homomorphism, Problem 7). The block does not mention either. Without the homomorphism property, "$\varphi_{k*}$ and $h$ agree on the generator" does not give $h=\varphi_{k*}$.

**False or ambiguous statements:** none.

---

## Problem 14: Maps from $S^1$, three equivalent conditions

- **(a) (A)⇒(B).**
  - $Q$ is a quotient map: a continuous surjection from compact to Hausdorff (closed map lemma).
  - Well defined: $Q$ identifies points only when $t=t'=1$, and $F(\cdot,1)$ is constant there.
  - $gQ=F$ is continuous, so $g$ is continuous. Also $g(z)=g(Q(z,0))=F(z,0)=f(z)$.
- **(b) (B)⇒(C).**
  - $\gamma$ is constant on the fibres of $e$ (because $\gamma(0)=\gamma(1)$), and $e$ is a quotient map, so $f$ is continuous with $fe=\gamma$.
  - Convexity puts the argument of $g$ in $D^2$. Then $G(\cdot,0)=\gamma$, $G(\cdot,1)\equiv g(1,0)$, and $G(0,t)=G(1,t)=g(1,0)=x_0$.
- **(c) (C)⇒(A).**
  - $e\times\id_I$ is a quotient map (closed map lemma), and its fibres are as stated.
  - $G(0,t)=G(1,t)=x_0$ makes $F$ well defined. Then $F(\cdot,0)=f$ and $F(\cdot,1)\equiv x_0$.
- **(d)** (⇒)
  - (C) gives (A), so every map is homotopic to a constant map.
  - Constant maps $c_x$ and $c_y$ are homotopic via a path from $x$ to $y$.
  - So all maps are homotopic, by transitivity.
- **(d)** (⇐)
  - $X\neq\varnothing$, so a constant map exists and (A) holds. Then (A)⇒(B)⇒(C) gives trivial $\pione$ at every basepoint.
  - Path-connected: a homotopy $c_x\simeq c_y$, restricted to the point $(1,0)$, is a path from $x$ to $y$.

**Block sufficiency:** one small gap or ambiguity, in (d)(⇒). The block defines "Simply-connected" as "nonempty, path-connected, with trivial $\pione$".
- Read in Hatcher's sense (trivial $\pione$ at one basepoint), getting (C) needs Prop. 1.5. That is not in the block.
- Read as "trivial at every basepoint", nothing is missing.

Fix: add Prop. 1.5, or write "trivial $\pione(X,x)$ for every $x$".

**False or ambiguous statements:** none besides the one above. The facts about the fibres of $Q$ and of $e\times\id_I$ are correct.

---

## Problem 15: Attaching a cell of dimension $\ge 2$ is surjective on $\pione$

- **(a)** Both sets are open (given), and $U_1\cup U_2=X$ because $y\in e^n$.
  - $U_2$ is homeomorphic to an open disk, so it is path-connected.
  - $U_1$ is path-connected: join $x$ to $r_1(x)\in A$, and $A$ is path-connected.
  - $U_1\cap U_2=e^n\setminus\{y\}$ is homeomorphic to an open disk minus a point, which is path-connected for $n\ge2$.
- **(b)** By Lemma 1.15, a loop at $x_1$ is homotopic to a product of loops in $U_1$ or in $U_2$.
  - Loops in $U_2$ are nullhomotopic: the open disk is convex, and a homeomorphism carries this to $U_2$.
  - What remains is a product of images of elements of $\pione(U_1,x_1)$. That image is a subgroup.
- **(c)** The square $i_*\beta_k=\beta_{ik}i_*$ commutes, with $\beta_k:\pione(U_1,x_1)\to\pione(U_1,a)$. Both $\beta$ maps are isomorphisms, so $\pione(U_1,a)\to\pione(X,a)$ is onto.
  - $\pione(A,a)\to\pione(U_1,a)$ is an isomorphism (Prop. 1.17, deformation retract).
  - Compose (functoriality).
- **(d)** $S^1\vee S^2$ is $S^1$ with $D^2$ attached by a constant map (given). So (c) gives a surjection $\pione(S^1)\to\pione(S^1\vee S^2)$.
  - Collapsing $S^2$ is a retraction. It is continuous by the quotient property, using $\id$ on $S^1$ and the constant map on $D^2$.
  - So the map is injective (Prop. 1.17) and hence an isomorphism. Then $\cong\Z$.

**Block sufficiency:** one small gap. Step (d) needs Thm 1.7 ($\pione(S^1)\cong\Z$), which is in the Use line but not in the block. Everything else is present.

**False or ambiguous statements:** none. The hint's square for (c) has the correct direction for $\beta_k$.

---

## Problem 16: Free products and abelianization

- **(a)** Define $\varphi$ on all words, reduced or not, by the product formula. Then $\varphi$ of a juxtaposition is the product of the two values.
  - The two reduction moves do not change the value: merging two letters uses $\varphi_\alpha(g)\varphi_\alpha(g')=\varphi_\alpha(gg')$, and deleting $e$ uses $\varphi_\alpha(e)=e$.
  - So $\varphi(w\cdot w')=\varphi(\mathrm{red}(ww'))=\varphi(w)\varphi(w')$.
  - Uniqueness: any extension must satisfy the formula, because $g_1\cdots g_n$ is a product of one-letter words.
- **(b)** Apply the universal property of $\ast$ to $g\mapsto(\pi g,0)$ and $h\mapsto(0,\pi h)$. The target is abelian, so the result factors through $(G\ast H)\ab$.
- **(c)** $G\to G\ast H\to(G\ast H)\ab$ factors through $G\ab$, giving $u$; similarly $H$ gives $v$. Then $\Psi(a,b)=u(a)+v(b)$.
- **(d)** Check on generators. $G\ab\oplus H\ab$ is generated by the elements $(\pi g,0)$ and $(0,\pi h)$. $(G\ast H)\ab$ is generated by $\pi(G)\cup\pi(H)$, since $G\ast H$ is generated by its one-letter words and $\pi$ is onto.
- **(e)** By induction and associativity: $(\ast_n\Z)\ab\cong(\ast_{n-1}\Z)\ab\oplus\Z\ab\cong\Z^n$.
  - This uses the fact that isomorphic groups have isomorphic abelianizations. That is immediate from the universal property and fine to leave implicit.
  - Two finite bases of sizes $n$ and $m$ give $\Z^n\cong\Z^m$, so $n=m$.

**Block sufficiency:** sufficient.

**False or ambiguous statements:** none. The hint for (a) is correct.

---

## Problem 21: Surfaces, presentations and abelianizations

- **(a)** The 1-skeleton is a wedge of $2g$ circles, so its $\pione$ is free on the $a_i,b_i$ (Ex. 1.21). There is one 0-cell, so $\gamma$ can be constant.
  - $\pione(M_g)=\prs{a_1,b_1,\dots,a_g,b_g}{[a_1,b_1]\cdots[a_g,b_g]}$.
  - The relator abelianizes to $0$, so $\pione(M_g)\ab\cong\Z^{2g}$.
- **(b)** Suppose $\varphi:M_g\to M_h$ is a homotopy equivalence. Prop. 1.18 gives an isomorphism on $\pione$, and Prop. 1.5 moves it to the 0-cell basepoint.
  - Abelianizing gives $\Z^{2g}\cong\Z^{2h}$, so $g=h$ by uniqueness of $r$.
- **(c)** $\pione(N_g)=\prs{a_1,\dots,a_g}{a_1^2\cdots a_g^2}$, with abelianization $\Z^g/\langle2(a_1+\dots+a_g)\rangle$.
  - In the row convention, the rows are $e_1,\dots,e_{g-1},(1,\dots,1)$. This matrix is lower triangular with unit diagonal, so its determinant is $1$.
  - With $g=1$ the basis is just $s=a_1$.
- **(d)** In the new basis the subgroup is $\langle2s\rangle$, so the quotient is $\Z^{g-1}\oplus\Z_2$.
  - $N_g$ against $N_h$: the ranks $g-1$ and $h-1$ differ.
  - $N_g$ against $M_h$: the torsion parts $\Z_2$ and $0$ differ.

**Block sufficiency:** sufficient. "Isomorphic groups have isomorphic abelianizations" is again implicit and harmless.

**False or ambiguous statements:** "lower triangular" in hint (c) is true when the new vectors are written as rows; as columns the matrix is upper triangular. Either way the determinant is $1$. This is not an error.

---

## Problem 25: $p_*$ is injective, and sheets = index

- **(a)** Suppose $p_*[\lift f_0]=1$. Lift the nullhomotopy $f_t$ starting at $\lift f_0$.
  - The endpoints are fixed at $\xt_0$.
  - $\lift f_1$ lifts a constant path, so it is constant.
  - So $[\lift f_0]=1$. The kernel is trivial and $p_*$ is a homomorphism, so $p_*$ is injective.
- **(b)** (⊇) If the lift $\lift f$ is a loop, then $[f]=p_*[\lift f]\in H$.
  - (⊆) Suppose $[f]=p_*[\lift g]$. Lift the homotopy from $p\lift g$ to $f$, starting at $\lift g$.
  - Its endpoints stay at $\xt_0$. By uniqueness, its final stage is the lift of $f$, which is therefore a loop.
  - The same argument shows the condition depends only on the class.
- **(c)** $H[g]=H[g']$ means $[g']=[h][g]$ with $[h]\in H$.
  - The lift of $h\cdot g$ is $\lift h\cdot\lift g$, where $\lift h$ is a loop by (b). So it ends at $\lift g(1)$.
  - $g'\simeq h\cdot g$, and lifted homotopies keep endpoints fixed, so the lift of $g'$ also ends at $\lift g(1)$.
- **(d)** Onto: take a path in $\Xt$ from $\xt_0$ to $\xt$ and project it.
  - One-to-one: if $\lift g_1(1)=\lift g_2(1)$, then $\lift g_1\cdot\inv{\lift g_2}$ is a loop lifting $g_1\cdot\inv{g_2}$. So $[g_1][g_2]^{-1}\in H$.
- **(e)** $p_n(e^{2\pi iks/n})=e^{2\pi iks}=\omega_k(s)$, and this lift starts at $1$, so it is the lift. Its endpoint is $e^{2\pi ik/n}$, which equals $1$ iff $n\mid k$.
  - By Thm 1.7, every class is some $[\omega_k]$. So $H=\{[\omega_k]:n\mid k\}$, which corresponds to $n\Z$ under $k\mapsto[\omega_k]$.
  - The index is $n$, and $|p_n^{-1}(1)|=n$ (the $n$th roots of unity).

**Block sufficiency:** sufficient, apart from two cosmetic points.
1. "Number of sheets" (the cardinality of a fibre) is not defined in the block, although Prop. 1.32 and (e) use it.
2. $\omega_k$ is used but only defined by reference to Problem 12. The block does say "(Problem 12)", so this is acceptable.

**False or ambiguous statements:** none.

---

## Problem 29: The torus double-covers the Klein bottle

- **(a)** $g_{m,n}g_{m',n'}=g_{m+(-1)^nm',n+n'}$ (checked). The identity is $g_{0,0}$, and $g_{m,n}^{-1}=g_{-(-1)^nm,-n}$, checked on both sides.
  - $(m,n)\mapsto g_{m,n}$ is injective.
  - $g_{m,n}\mapsto n\bmod 2$ is a surjective homomorphism onto $\Z_2$ with kernel $H$. So $H$ is normal of index 2.
- **(b)** Two points of an open disk of radius $\frac12$ are less than $1$ apart. So $|n|<1$, hence $n=0$, and then $|m|<1$, hence $m=0$.
- **(c)** Prop. 1.40(c) gives $G\cong\pione(K)/p_*\pione(\R^2)$, and $\pione(\R^2)=0$.
  - Non-abelian: $g_{1,0}g_{0,1}=g_{1,1}$ but $g_{0,1}g_{1,0}=g_{-1,1}$.
- **(d)** Well defined: $g'x'=(ghh'g^{-1})gx$ with $ghh'g^{-1}\in H$ by normality.
  - Each $gH$ acts continuously, by the quotient property applied to $x\mapsto H(gx)$. So this is an action.
  - $(\ast)$: use $q_H(U)$. It is open because its saturation $\bigcup_hh(U)$ is open.
  - If $H(gu)=H(u')$ for $u,u'\in U$, then some element of $G$ moves a point of $U$ into $U$. By (b) that element is $1$, so $g\in H$.
  - Orbit space: $q'\circ q_H$ is a quotient map with the same fibres as $q_G$ (the $G$-orbits). So the quotients are homeomorphic.
- **(e)** Prop. 1.40(a),(b) give a normal covering with deck group $G/H\cong\Z_2$. It uses that $\R^2/H$ is path-connected, being a continuous image of $\R^2$.
  - The fibres are free $G/H$-orbits, so they have 2 points.

**Block sufficiency:** small gap. Step (c) needs $\pione(\R^2)=0$ ($\R^2$ convex, Hatcher Ex. 1.4), and that $\R^2$ is path-connected and locally path-connected (hypotheses of Prop. 1.40(c)). None of these is in the block.
- Path-connected and locally path-connected count as undergraduate facts.
- "Convex sets have $\pione=0$" is a Hatcher fact that other blocks list explicitly.
- Also used implicitly: $q_H(U)$ is open, because orbit-space projections are open maps. This is standard and short.

**False or ambiguous statements:** none. The composition formula, the $(\ast)$ hint and the non-abelian witness are all correct.

---

## Summary of Phase 1

- Mathematical errors found in the statements and hints: **0**.
- Block gaps (all minor):
  - P12: $\varphi_*$ and the fact that it is a homomorphism.
  - P14(d): Prop. 1.5, or a sharper definition of simply-connected.
  - P15: Thm 1.7.
  - P25: definition of "number of sheets" (cosmetic).
  - P29: $\pione(\R^2)=0$ (convexity) and local path-connectedness.
