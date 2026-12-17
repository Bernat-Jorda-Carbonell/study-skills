# Independent solutions (Phase 1, written before reading solutions.tex)

Conventions as on the sheet: $A$ abelian group, $H_n(X)=H_n(X;\mathbb Z)$, $\partial\sigma=\sigma(0,1)-\sigma(1,0)$ for a 1-simplex (end minus start). "TK" = toolkit as printed in sheet.tex.

Legend per sub-part: **TK sufficient?** (yes / what extra was needed) and **Statement OK?**

---

## Problem 1

**(a)** Every element of $\mathbb Z[M]$ is uniquely $\sum_x a_x x$ (finite support; the $x$ are the indicator functions). Define $\tilde f(\sum a_x x)=\sum a_x f(x)$. Well defined by uniqueness of the representation; additive because addition in $\mathbb Z[M]$ is pointwise, i.e. coefficientwise. Uniqueness: a homomorphism is determined on the generating set $M$, and $\tilde f(\sum a_x x)=\sum a_x\tilde f(x)$ is forced.
TK: yes (Def 1.10). Statement OK.

**(b)** $\partial=\bigoplus\partial^j$ satisfies $\partial\partial=\bigoplus\partial^j\partial^j=0$. $\ker(\bigoplus\partial^j_n)=\bigoplus\ker\partial^j_n$, $\operatorname{im}(\bigoplus\partial^j_{n+1})=\bigoplus\operatorname{im}\partial^j_{n+1}$ (componentwise). The inclusions $\iota^j$ are chain maps; the induced map $\bigoplus_j H_n(C^j)\to H_n(\bigoplus C^j)$ is $([x_j])_j\mapsto[(x_j)_j]$. Surjective: a cycle of $\bigoplus C^j$ is a tuple of cycles. Injective: $(x_j)=\partial(y_j)$ means $x_j=\partial y_j$ for each $j$. Same argument for $n=0$ with $Z_0=C_0$.
TK: yes (Def 2.6, 2.7, 2.10). Statement OK.

**(c)** If $g\colon C\to D$ has a chain-map inverse $h$, functoriality (Lemma 2.11) gives $H_n(g)H_n(h)=H_n(gh)=H_n(\mathrm{id})=\mathrm{id}$ and symmetrically. (If "isomorphism" is taken to mean a chain map bijective in each degree, the levelwise inverse is automatically a chain map: $\partial h=hg\partial h=h\partial gh=h\partial$.)
TK: yes. Statement OK (mild ambiguity in the definition of "isomorphism of chain complexes", harmless).

## Problem 2

**(a)** $\partial_1=2,\ \partial_2=0,\ \partial_3=2,\dots$; $\partial\partial=0$ since consecutive differentials have opposite parity. Hence
- $H_0=R/2R$;
- $n\ge1$ odd: $\ker\partial_n=R[2]=\{r:2r=0\}$, $\operatorname{im}\partial_{n+1}=0$, so $H_n=R[2]$;
- $n\ge2$ even: $\ker\partial_n=R$, $\operatorname{im}\partial_{n+1}=2R$, so $H_n=R/2R$.

| $R$ | $H_0$ | $H_{\text{odd}}$ | $H_{\text{even}\ge2}$ |
|---|---|---|---|
| $\mathbb Z$ | $\mathbb Z/2$ | $0$ | $\mathbb Z/2$ |
| $\mathbb Z/2$ | $\mathbb Z/2$ | $\mathbb Z/2$ | $\mathbb Z/2$ (all $\partial=0$) |
| $\mathbb Q$ | $0$ | $0$ | $0$ |

TK: yes. Statement OK.

**(b)** Put $Z_n=\ker\partial_n$ ($Z_0=C_0$), $B_n=\operatorname{im}\partial_{n+1}$, $B_{-1}=0$. Rank–nullity: $\dim C_n=\dim Z_n+\dim B_{n-1}$; $\dim H_n=\dim Z_n-\dim B_n$. Then $\sum(-1)^n\dim C_n=\sum(-1)^n\dim Z_n+\sum_{n\ge0}(-1)^n\dim B_{n-1}=\sum(-1)^n\dim Z_n-\sum_{m\ge0}(-1)^m\dim B_m=\sum(-1)^n\dim H_n$. All sums are finite ($Z_n=B_n=0$ for $n>N$).
TK: yes + rank–nullity. Statement OK.

## Problem 3

**(a)** Cor 4.14 ends $H_0(X')\xrightarrow{i_*}H_0(X)\xrightarrow{j_*}H_0(X,X')\to0$, so $j_*$ is onto with kernel $\operatorname{im}i_*$; composing with the iso $\psi_X$, the composite is onto with kernel $\psi_X^{-1}(\operatorname{im}i_*)$. Naturality of $\phi$ on 0-simplices: $i_*(\sum a_x\tilde x)=\sum a_x\widetilde{i(x)}$, hence $i_*\circ\psi_{X'}=\psi_X\circ A[\pi_0(i)]$. So $\psi_X^{-1}(\operatorname{im}i_*)=\operatorname{im}\bigl(A[\pi_0(X')]\to A[\pi_0(X)]\bigr)=A[\pi_0(i)(\pi_0(X'))]=A[S]$ (image of $A[\gamma]$ is $A[\gamma(M)]$; and $\pi_0(i)(\pi_0(X'))=S$ by definition of $S$). Finally $A[\pi_0(X)]/A[S]\cong A[\pi_0(X)\setminus S]$ by projecting onto the coordinates outside $S$.
TK: yes (Cor 4.14, Thm 2.16, Def 2.1–2.4 for naturality of $\phi$). Statement OK ($X=\emptyset$ trivial).

**(b)** $A[\pi_0(X)\setminus S]=0\iff\pi_0(X)\setminus S=\emptyset$ (as $A\ne0$) $\iff$ every path component meets $X'$.
TK: yes. Statement OK.

## Problem 4

LES of $(\mathbb R,\mathbb Q)$: $H_1(\mathbb R)\to H_1(\mathbb R,\mathbb Q)\xrightarrow{\delta}H_0(\mathbb Q)\xrightarrow{i_*}H_0(\mathbb R)$. $\mathbb R$ is contractible (Ex 1.5, convex), so $H_1(\mathbb R)=0$ (Cor 4.19, Lemma 2.9), and $\delta$ is an iso onto $\ker i_*$.

Path components of $\mathbb Q$ are singletons: a path $\gamma\colon[0,1]\to\mathbb Q$ is continuous into $\mathbb R$, so its image is connected, hence an interval; an interval containing two distinct points contains an irrational, so the image is a point. (TK point-set facts + "between two rationals lies an irrational".)

Hence $\psi_{\mathbb Q}\colon\mathbb Z[\mathbb Q]\to H_0(\mathbb Q)$ is an iso, $H_0(\mathbb R)\cong\mathbb Z$ via $\varepsilon$, and by naturality (as in Problem 3) $i_*$ corresponds to $\sum a_q q\mapsto\sum a_q$. So
$$H_1(\mathbb R,\mathbb Q)\cong\Bigl\{\sum a_q q\in\mathbb Z[\mathbb Q]:\sum a_q=0\Bigr\},$$
free abelian with basis $\{q-0:\ q\in\mathbb Q\setminus\{0\}\}$ (independent: coefficient of $q$; spanning: $\sum a_qq=\sum_{q\ne0}a_q(q-0)$ when $\sum a_q=0$).

Explicit relative cycles: $\sigma_q\colon\Delta^1\to\mathbb R$, $\sigma_q(1-t,t)=tq$. $\partial\sigma_q=\tilde q-\tilde 0\in C_0(\mathbb Q)$, so $[\sigma_q]\in H_1(\mathbb R,\mathbb Q)$ and by the definition of $\delta$ (Lemma 4.9) $\delta[\sigma_q]=[\tilde q-\tilde 0]=\psi_{\mathbb Q}(q-0)$. Since $\delta$ is an iso onto the kernel, $\{[\sigma_q]:q\in\mathbb Q\setminus\{0\}\}$ is a basis.
TK: yes. Statement OK.

## Problem 5

**(a)** $x\in\ker f_3$. $f_4\alpha_3x=\beta_3f_3x=0\Rightarrow\alpha_3x=0\Rightarrow x=\alpha_2y$. $\beta_2f_2y=f_3\alpha_2y=0\Rightarrow f_2y=\beta_1z$, $z=f_1w$. $f_2(\alpha_1w)=\beta_1f_1w=f_2y\Rightarrow y=\alpha_1w\Rightarrow x=\alpha_2\alpha_1w=0$.

**(b)** $b\in B_3$. $\beta_3b=f_4a_4$. $f_5\alpha_4a_4=\beta_4\beta_3b=0\Rightarrow\alpha_4a_4=0\Rightarrow a_4=\alpha_3a_3$. $\beta_3(b-f_3a_3)=0\Rightarrow b-f_3a_3=\beta_2b_2=\beta_2f_2a_2=f_3\alpha_2a_2$. So $b=f_3(a_3+\alpha_2a_2)$.

**(c)** Top row $0\to0\to\mathbb Z\xrightarrow{\mathrm{id}}\mathbb Z\to0$, bottom row $0\to\mathbb Z\xrightarrow{\mathrm{id}}\mathbb Z\to0\to0$, $f_3=\mathrm{id}_{\mathbb Z}$, all other $f_i=0$ (forced, as source or target is $0$). Rows exact at the three interior spots; every square commutes because in each square one composite goes through a $0$ group or through the zero map (e.g. square 3: $f_4\alpha_3=0$, $\beta_3f_3=0\circ\mathrm{id}=0$).
TK: yes. Statement OK.

## Problem 6

**(a)** $r_*i_*=(ri)_*=\mathrm{id}$, so $i_*$ has a left inverse (injective) and $r_*$ a right inverse (surjective).

**(b)** In the LES, $\operatorname{im}\delta=\ker i_*=0$ in every degree, so $\delta=0$, hence $j_*$ is onto and $0\to H_n(X')\xrightarrow{i_*}H_n(X)\xrightarrow{j_*}H_n(X,X')\to0$ is exact. $\Phi=(r_*,j_*)\colon H_n(X)\to H_n(X')\oplus H_n(X,X')$ is an iso: injective since $j_*x=0\Rightarrow x=i_*y$, then $0=r_*x=y$; surjective since for $(y,z)$ pick $x$ with $j_*x=z$ and take $x'=x-i_*r_*x+i_*y$ (then $j_*x'=z$ as $j_*i_*=0$, $r_*x'=y$).

**(c)** If $r\colon D^m\to S^{m-1}$ were a retraction, reduced homology (functorial, Def 6.1) gives $r_*i_*=\mathrm{id}$ on $\widetilde H_{m-1}(S^{m-1})\cong\mathbb Z$ (Cor 6.5), so $i_*$ injective into $\widetilde H_{m-1}(D^m)=0$ (Cor 6.3). Contradiction. (Unreduced alternative: (b) gives $H_m(D^m)\supseteq H_m(D^m,S^{m-1})\cong\mathbb Z$ by Thm 4.24, but $H_m(D^m)=0$ for $m\ge1$.)
TK: yes. Statement OK.

## Problem 7

**(a)** Thm 3.6: $H_1=\pi_1^{\mathrm{ab}}$. $F_2^{\mathrm{ab}}=\mathbb Z^2$; $(\mathbb Z^2)^{\mathrm{ab}}=\mathbb Z^2$; $\langle a,b\mid abab^{-1}\rangle^{\mathrm{ab}}=\mathbb Z^2/\langle(2,0)\rangle\cong\mathbb Z\oplus\mathbb Z/2$. The abelianization of $\langle S\mid R\rangle$ is $\mathbb Z[S]/\langle$exponent sums$\rangle$ because both have the universal property for homomorphisms to abelian groups.
TK: the "exponent-sum" fact is only in the hint; it needs the universal property of a presentation (standard group theory). Acceptable. Statement OK.

**(b)** $\pi_1^{\mathrm{ab}}=\pi_1/[\pi_1,\pi_1]=0$, so $H_1(X)\cong0$ by Thm 3.6.
TK: yes.

**(c)** $f=a*b*\bar a*\bar b$ (commutator loop). $[f]=aba^{-1}b^{-1}\ne1$ in the free group (nonempty reduced word). $\phi$ is a homomorphism to an abelian group (Cor 3.4), so $\phi([f])=\phi(a)+\phi(b)-\phi(a)-\phi(b)=0$, i.e. $f\circ\iota$ is a boundary.
TK: yes (plus "nonempty reduced words are nontrivial in a free group", standard). Statement OK.

## Problem 8

**(a)** Suppose $f(x)\ne x$ for all $x$. Let $v=x-f(x)\ne0$ and define $r(x)=x+t(x)v$ where $t(x)\ge0$ is the unique nonnegative root of $|x+tv|^2=1$, i.e. of $|v|^2t^2+2\langle x,v\rangle t+(|x|^2-1)=0$:
$$t(x)=\frac{-\langle x,v\rangle+\sqrt{\langle x,v\rangle^2+|v|^2(1-|x|^2)}}{|v|^2}.$$
Continuous (radicand $\ge\langle x,v\rangle^2\ge0$, $|v|>0$), and $t\ge0$ since $\sqrt{\cdot}\ge|\langle x,v\rangle|$. On $|x|=1$: $\langle x,v\rangle=1-\langle x,f(x)\rangle>0$ (Cauchy–Schwarz, equality would force $f(x)=x$), so $t(x)=(-\langle x,v\rangle+|\langle x,v\rangle|)/|v|^2=0$ and $r(x)=x$. So $r\colon D^m\to S^{m-1}$ is a retraction, contradicting 6(c).
TK: yes. Statement OK.

**(b)** Excise $Y=\mathbb R^m\setminus U$ from $(\mathbb R^m,\mathbb R^m\setminus\{x\})$: $Y$ is closed, $x\notin Y$, so $\overline Y=Y\subseteq\mathbb R^m\setminus\{x\}=\operatorname{interior}$. Thm 4.17: $H_k(U,U\setminus\{x\})\cong H_k(\mathbb R^m,\mathbb R^m\setminus\{x\})$. For $m\ge1$, reduced LES (Lemma 6.2) with $\widetilde H_*(\mathbb R^m)=0$ (Cor 6.3) gives $H_k(\mathbb R^m,\mathbb R^m\setminus x)\cong\widetilde H_{k-1}(\mathbb R^m\setminus\{x\})$ for $k\ge1$ and $0$ for $k=0$. Translation + Ex 1.5: $\mathbb R^m\setminus\{x\}\simeq S^{m-1}$, so by Cor 6.5 this is $A$ iff $k-1=m-1$. ($m=0$: $U=\{x\}$, $H_k(\{x\},\emptyset)=H_k(\mathrm{pt})$, also correct.)
TK: yes. Statement OK (implicitly $m\ge1$ for the reduced LES; $m=0$ trivially true).

**(c)** A homeomorphism $h\colon U\to V$ with $y=h(x)$ is an iso of pairs $(U,U\setminus x)\to(V,V\setminus y)$; functoriality gives $H_k(U,U\setminus x)\cong H_k(V,V\setminus y)$ for all $k$. With $A=\mathbb Z$ and (b), $\mathbb Z$ occurs exactly in degree $m$ resp. $n$, so $m=n$.
TK: yes. Statement OK.

## Problem 9

**(a)** $0\to C(X')/C(X'')\to C(X)/C(X'')\to C(X)/C(X')\to0$, maps induced by inclusions. Levelwise: first map injective ($c'\in C''\Rightarrow[c']=0$), second surjective, composite zero, and $\ker(\text{second})=\{[c]:c\in C'_n\}=\operatorname{im}(\text{first})$. Both maps are the chain maps induced by the inclusions of pairs $(X',X'')\to(X,X'')\to(X,X')$. Thm 4.11 gives the LES, ending $H_0(X,X'')\to H_0(X,X')\to0$.
TK: yes.

**(b)** Diagram of SESs with top row $0\to C(X')\to C(X)\to C(X)/C(X')\to0$ and bottom row the one from (a); vertical maps $f,g$ the quotient maps and $h=\mathrm{id}$. Both squares commute ($c'\mapsto[c']\bmod C(X'')$; $c\mapsto[c]\bmod C(X')$). Lemma 4.9 naturality: $\delta\circ h_*=f_*\circ\delta'$, i.e. $\delta=f_*\circ\delta'$, and $f_*$ is the map induced by $(X',\emptyset)\to(X',X'')$ since $C(X',\emptyset)=C(X')$.
TK: yes. Statement OK.

## Problem 10

**(a)** Let $p$ be the wedge point, $q_m\in S^m$, $q_n\in S^n$ the identified points. $U=S^m\vee(S^n\setminus\{-q_n\})$, $V=(S^m\setminus\{-q_m\})\vee S^n$, open (saturated open preimages). $U\simeq S^m$, $V\simeq S^n$, $U\cap V$ contractible: the punctured sphere $S^n\setminus\{-q_n\}$ contracts onto $q_n$ keeping $q_n$ fixed (e.g. via stereographic projection $\cong\mathbb R^n$, or the straight-line-and-renormalize homotopy toward $q_n$), and such a homotopy, being constant at the wedge point, descends to the wedge (quotient map $\times[0,1]$ is a quotient map). MV (Cor 6.16): for $k\ge2$, $H_k(U\cap V)=H_{k-1}(U\cap V)=0$, so $H_k(X)\cong H_k(S^m)\oplus H_k(S^n)$. For $k=1$: $0\to H_1(U)\oplus H_1(V)\to H_1(X)\to H_0(U\cap V)\xrightarrow{\Phi_0}H_0(U)\oplus H_0(V)$ and $\Phi_0$ is injective ($A\to A\oplus A$, $a\mapsto(a,a)$, all spaces path connected, augmentation isos), so $H_1(X)\cong H_1(S^m)\oplus H_1(S^n)$. $H_0(X)=A$.
Answer: $H_0=A$; for $k\ge1$, $H_k(S^m\vee S^n;A)\cong A^{[k=m]+[k=n]}$ (so $A\oplus A$ in degree $m$ if $m=n$; $A$ in degrees $m$ and $n$ if $m\ne n$; $0$ otherwise).
TK: essentially yes; extra: $S^n\setminus\{\mathrm{pt}\}$ contractible (stereographic projection / explicit homotopy — Ex 1.5 only gives $D^n$, convex and star-shaped) and "restriction of a quotient map to a saturated open set is a quotient map". Standard point-set. Statement OK.

**(b)** $U,V$ open, cover $T$. $S^1\setminus\{\mathrm{pt}\}\cong$ open interval, contractible, so $U\simeq S^1\times\{\mathrm{pt}\}\cong S^1$ via $\mathrm{pr}_1$ (TK product fact), same for $V$. $U\cap V=S^1\times(S^1\setminus\{\pm1\})=C_+\sqcup C_-$ (upper/lower half-circle factors), each $C_\pm\simeq S^1$ via $\mathrm{pr}_1$; $H_k(U\cap V)=H_k(C_+)\oplus H_k(C_-)$ (Lemma 2.14).
MV: $k\ge3$: both neighbours vanish, $H_k(T)=0$. Degrees 2,1,0:
$$0\to H_2(T)\to\underbrace{H_1(C_+)\oplus H_1(C_-)}_{\mathbb Z^2}\xrightarrow{\Phi}\underbrace{H_1(U)\oplus H_1(V)}_{\mathbb Z^2}\xrightarrow{\Psi}H_1(T)\to\underbrace{H_0(C_+)\oplus H_0(C_-)}_{\mathbb Z^2}\xrightarrow{\Phi_0}\mathbb Z^2\to H_0(T)\to0.$$
Identify all $H_1$'s with $H_1(S^1)=\mathbb Z$ via $\mathrm{pr}_{1*}$ (an iso in each case). Since $\mathrm{pr}_1\circ i^U|_{C_\pm}=\mathrm{pr}_1|_{C_\pm}$, the component $H_1(C_\pm)\to H_1(U)$ becomes $\mathrm{id}_{\mathbb Z}$, and by Lemma 2.14 the map on the direct sum is the sum of the restrictions. Hence $\Phi(a_+,a_-)=(a_++a_-,\,a_++a_-)$, $\ker\Phi=\{(a,-a)\}\cong\mathbb Z$, $\operatorname{coker}\Phi=\mathbb Z^2/\Delta\cong\mathbb Z$. Likewise $\Phi_0(a_+,a_-)=(a_++a_-,a_++a_-)$, $\ker\Phi_0\cong\mathbb Z$.
So $H_2(T)\cong\ker\Phi\cong\mathbb Z$; $0\to\operatorname{coker}\Phi\to H_1(T)\to\ker\Phi_0\to0$, i.e. $0\to\mathbb Z\to H_1(T)\to\mathbb Z\to0$, splits, $H_1(T)\cong\mathbb Z^2$; $H_0(T)=\mathbb Z$; $H_k(T)=0$ for $k\ge3$.
Sign remark: the result uses only $\ker\Phi$, $\operatorname{coker}\Phi$, $\ker\Phi_0$ and exactness; replacing $(i^U_*,i^V_*)$ by $(i^U_*,-i^V_*)$ or $j^U_*-j^V_*$ by $j^U_*+j^V_*$ changes none of these isomorphism types. What matters is that both components of $\Phi$ are computed with the *same* identification of $H_1(C_\pm)$ with $\mathbb Z$ (via $\mathrm{pr}_1$); a sign slip there would wrongly give $\ker\Phi=0$.
TK: yes (Cor 6.16, Lemma 2.14, Thm 4.24, product-with-contractible fact, Ex 1.5 for the interval; splitting of $0\to\mathbb Z\to H\to\mathbb Z\to0$ is standard algebra). Statement OK.

## Problem 11

**(a)** $p\notin f(S^n)$; $f=\mathrm{incl}\circ f'$ with $f'\colon S^n\to S^n\setminus\{p\}$. $S^n\setminus\{p\}$ is contractible ($H(x,t)=\frac{(1-t)x-tp}{|(1-t)x-tp|}$ is a homotopy from $\mathrm{id}$ to the constant $-p$ inside $S^n\setminus\{p\}$; or stereographic projection). So $\widetilde H_n(S^n\setminus\{p\})=0$ (Cor 6.3, $n\ge1$) and $f_*=\mathrm{incl}_*f'_*=0$, $\deg f=0$.
TK: yes (with the explicit contraction). Statement OK.

**(b)** If $f(x)\ne x$ for all $x$: $(1-t)f(x)-tx\ne0$ (zero would force $t=\tfrac12$, $f(x)=x$), so normalizing gives $f\simeq-\mathrm{id}$ and $\deg f=(-1)^{n+1}\ne0$ (Lemma 6.7, Cor 6.10). If $f(y)\ne-y$ for all $y$: $(1-t)f(y)+ty\ne0$, $f\simeq\mathrm{id}$, $\deg f=1\ne0$. Both contradict $\deg f=0$.
TK: yes. Statement OK.

**(c)** $g=F/|F|\colon D^n\to S^{n-1}$, $f=g|_{S^{n-1}}=g\circ\mathrm{incl}$. Since $\widetilde H_{n-1}(D^n)=0$, $f_*=g_*\mathrm{incl}_*=0$ on $\widetilde H_{n-1}(S^{n-1})\cong\mathbb Z$, so $\deg f=0$. By (b) (applied on $S^{n-1}$; for $n=1$, $S^0$: $\deg f=0$ forces $f$ constant $=c$, which fixes $c$ and sends $-c\mapsto-(-c)$) there are $x$ with $F(x)/|F(x)|=x$, i.e. $F(x)=|F(x)|x$ (outward), and $y$ with $F(y)=-|F(y)|y$ (inward).
TK: yes. Statement OK. Note (b) is stated for $S^n$, $n\ge1$; (c) with $n=1$ needs the $S^0$ case, which is trivial.

**(d)** Write $x=(x',x_{n+1})\in S^n\subset\mathbb R^n\times\mathbb R$, $x=(\cos\theta\,u,\sin\theta)$, $u\in S^{n-1}$, $\theta\in[-\pi/2,\pi/2]$. Define $f(\cos\theta\,u,\sin\theta)=(\cos\psi(\theta)\,u,\sin\psi(\theta))$, $\psi(\theta)=\pi/2-2|\theta|$. In coordinates: $\cos\psi(\theta)=\sin2|\theta|=2|\sin\theta|\cos\theta$ and $\sin\psi(\theta)=\cos2\theta=1-2\sin^2\theta$, so
$$f(x',x_{n+1})=\bigl(2|x_{n+1}|\,x',\ 1-2x_{n+1}^2\bigr),$$
which is manifestly well defined and continuous, and lands in $S^n$ ($4s^2(1-s^2)+(1-2s^2)^2=1$). (Well-definedness of the polar formula: at the poles $\cos\psi(\pm\pi/2)=0$, so $u$ drops out; at the equator $\cos\psi(0)=0$, consistent.) Surjective: $(\cos\varphi\,v,\sin\varphi)$ is hit by $u=v$, $\theta=(\pi/2-\varphi)/2\in[0,\pi/2]$. Degree: for the reflection $\rho(x',x_{n+1})=(x',-x_{n+1})$ one has $f\circ\rho=f$ exactly, so $\deg f=\deg(f\rho)=\deg f\cdot\deg\rho=-\deg f$ (Lemma 6.7, Prop 6.8), hence $\deg f=0$. Valid for all $n\ge1$ (for $n=1$, $u=\pm1$).
TK: yes. Statement OK.

## Problem 12

**(a)** Reflexive: $P=0$. Symmetric: $-P$. Transitive: $P+Q$. All immediate from linearity of Def 5.11.

**(b)** $H_n(g)H_n(f)=H_n(gf)=H_n(\mathrm{id})=\mathrm{id}$ by Prop 5.12 and functoriality; symmetrically. So $H_n(f)$ is an iso with inverse $H_n(g)$.

**(c)** $C_n=A$, $\partial_n=\mathrm{id}$ ($n\ge2$ even), $0$ ($n$ odd), in particular $\partial_1=0$. $D$: $A$ in degree 0. $\varepsilon$ is a chain map ($\varepsilon_0\partial_1=0$, higher degrees trivially). $\eta\colon D\to C$, $\eta_0=\mathrm{id}_A$, $\eta_n=0$: chain map since $D_1=0$. $\varepsilon\eta=\mathrm{id}_D$. $\eta\varepsilon$ is $\mathrm{id}$ in degree 0 and $0$ in degrees $\ge1$. Chain homotopy $P$ from $\eta\varepsilon$ to $\mathrm{id}_C$: $P_n=\mathrm{id}_A$ ($n$ odd), $0$ ($n$ even). Check $\partial_{n+1}P_n+P_{n-1}\partial_n=\mathrm{id}-(\eta\varepsilon)_n$:
- $n=0$: $\partial_1P_0+0=0=\mathrm{id}-\mathrm{id}$. ✓
- $n$ odd: $\partial_{n+1}\circ\mathrm{id}+0\circ\partial_n=\partial_{n+1}=\mathrm{id}$ ($n+1\ge2$ even). ✓
- $n\ge2$ even: $\partial_{n+1}\circ0+\mathrm{id}\circ\partial_n=\partial_n=\mathrm{id}$. ✓
So $\eta\varepsilon\simeq\mathrm{id}_C$ and $\varepsilon$ is a chain homotopy equivalence.

**(d)** $(\underline\Delta^1)_m=\mathrm{Hom}_\Delta([m],[1])$. An order-preserving $\gamma\colon[m]\to[1]$ is determined by $\gamma^{-1}(0)$, which is an initial segment $\{0,\dots,j-1\}$, $j\in\{0,\dots,m+1\}$. So exactly $m+2$ simplices $\gamma_j$ ($\gamma_j(i)=0$ iff $i<j$); $\gamma_0\equiv1$ and $\gamma_{m+1}\equiv0$ are the degenerate constant ones, the rest "jump" between $j-1$ and $j$.
TK: yes for all parts. Statements OK.

---

## Summary of toolkit sufficiency (Phase 1)

Everything is solvable from the toolkit plus standard undergraduate material. Minor additions I needed:
- 7(a): the universal property of a group presentation (to justify the exponent-sum description of the abelianization that the hint supplies).
- 10(a), 11(a): contractibility of a punctured sphere (not in the toolkit; needs stereographic projection or an explicit homotopy), and in 10(a) the fact that restricting a quotient map to a saturated open subset gives a quotient map.
- 2(b): rank–nullity.
- 11(c) with $n=1$: the $S^0$ case of (b)/(c) (trivial).

No problem statement is incorrect. Minor ambiguities: 1(c) (definition of "isomorphism of chain complexes"); 8(b) ($m=0$ allowed by the wording, trivially true).
