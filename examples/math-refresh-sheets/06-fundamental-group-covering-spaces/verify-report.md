# Unit 06 — independent verification report

Two fresh reviewers (problems 1–15 and 16–30) first solved every sub-part using only the Before-you-start blocks (`verification/verify-own-solutions-A.md`, `verification/verify-own-solutions-B.md`), then compared with the solutions.

**Outcome.** No problem statement was false and no solution reached a wrong conclusion. Found and fixed:
- Problems 1–15: 2 false sentences (P1 remark; P12(e) continuity justification for k < 0), 1 false citation (P15(d)), missing Before-you-start facts in P4, P6, P10, P14, P15, 4 misleading hints/remarks, 6 cosmetic items.
- Problems 16–30: 4 rigour gaps (P16(e), P21(b),(d), P25(e), P29(a)), 3 misleading hints (P17(d), P24(e), P27(e)), missing Before-you-start facts in P17, P18, P26–P30, 9 cosmetic items. Item 14 (Hatcher Ex. 0.8/0.11 citation) was checked against Hatcher Ch. 0 and kept.

All action items below were applied. The problems whose mathematics changed (4, 12, 14, 15, 16, 21, 25, 29) were re-verified by a third fresh reviewer; see the last section.

---

# Part A — Problems 1–15

## Verification report A: Problems 1–15

Method: Phase 1 (independent solutions, written before any solution file was opened) is in
/home/claude/u06/verify-own-solutions-A.md. This report compares those solutions with
sol-01-10.tex and sol-11-20.tex (Solutions 11–15). Quotes are exact strings from the files;
each was checked with grep.

Overall: the mathematics in the solutions is sound. Every homotopy formula, endpoint, basepoint and direction of beta that I checked is correct, including:
- P1(b),(e); P2(c) φ and the branch checks;
- P3(c) H, including H(·,0)=f·f̄ via f̄(2s-1)=f(2-2s);
- P5(e) the exact inverse of h·k, and the Lee-convention remark Φ_{g·h}=Φ_hΦ_g;
- P7(d) the domains of naturality;
- P9(c) the gluing at s=1/2 and the endpoints;
- P10 the direction in Lemma 1.19;
- P15(c) the direction of β_k.

No solution reaches a false conclusion. Problems found:
- 2 false sentences, one in a Remark (P1) and one a wrong justification (P12(e));
- 1 false citation ("given" when it is not given, P15(d));
- several facts used that the Before-you-start (BYS) blocks do not supply;
- one misleading hint (P4);
- two misleading Remarks (P6, P14) and one imprecise Remark (P15).

---------------------------------------------------------------------------
### Problem 1

**Verdict:** agree.

**Errors in the solution:** none in (a)–(e).

**Facts not in the BYS:**
- (e) uses continuity of (s,t)->(s,2t) and (s,t)->(s,2t-1). The BYS lists only (2s,t) and (2s-1,t). Trivial.

**Statement/hint issues:**
- The setup has paths x0->x1->x2, but (d) concludes about pi1(X,x0) without saying "take x0=x1=x2". The solution handles this ("For loops at x_0"). Cosmetic.

**Remark (false):**
> "This is the only place where the group operation on $\pione$ needs the topology; associativity, identity and inverses (Problems 2--3) are then statements about representatives."

This is false. Problems 2(a) and 3(c) each need a genuine continuity argument, for the reparametrization homotopy and for H(s,t)=f(min(...)). They are statements about homotopies of representatives, which are topological. It also contradicts the Rigour notes of Solutions 2 and 3, which stress exactly those continuity checks.

**"What counts as complete":** fine. The separate-vs-joint continuity remark is correct.

---------------------------------------------------------------------------
### Problem 2

**Verdict:** agree.

**Errors in the solution:** none. φ is correct (s/2, s-1/4, 2s-1). The matching of pieces and all three identities check out.

**Facts not in the BYS:**
- "Compositions are continuous" is not repeated here (it is in Problem 1's BYS). Trivial.

**Statement/hint issues:** none.

**Complete/Remark:** fine.

---------------------------------------------------------------------------
### Problem 3

**Verdict:** agree.

**Errors in the solution:** none. All four boundary checks of H are correct.

**Facts not in the BYS:**
- (b) uses continuity of max. Only min is listed: "The function $\min:\R^2\to\R$ is continuous (standard)." Trivial: max(a,b)=-min(-a,-b), or use pasting.

**Statement/hint issues:** none.

**Complete/Remark:** fine.

---------------------------------------------------------------------------
### Problem 4

**Verdict:** agree.

**Errors in the solution:** none. The endpoint paragraph is correct (f0(0)=f1(0) follows from the hypothesis), and so is g0·ḡ0≃c_{x1}.

**Facts not in the BYS:**
- Prop. 1.2 (symmetry and transitivity of ≃). It is used for every reversed link in (a), (b), (f), for (e) explicitly, and for the final "By transitivity\why{Prop.~1.2}". Prop. 1.2 is not in Problem 4's BYS, which imports only definitions from Problem 1.
- Cosmetic citation: "Associativity for paths\why{Problem 2(c)}". The homotopy comes from Problem 2(a) applied to the identity of 2(c).

**Statement/hint issues:**
- The hint "Each step uses Problem 1 with one factor held fixed by the constant homotopy." is inaccurate.
  - Steps (b) and (d) are associativity (Problem 2), not Problem 1.
  - Step (e) uses Problem 1 twice, with different factors fixed.
  - The BYS bullet "inverse of a homotopy is a homotopy of inverses" is never needed, since only ḡ0 appears. Harmless, but it suggests a wrong route.

**Complete/Remark:** fine.

---------------------------------------------------------------------------
### Problem 5

**Verdict:** agree.

**Errors in the solution:** none.
- (b): "Problem 3(d): $\inv h\cdot h\simeq c_{x_1}$" is correct (3(d) applied with f=h).
- (e): both branches of the inverse of h·k are verified correctly.
- The Rigour note on Lee's Φ_{g·h}=Φ_h∘Φ_g is correct (Φ_g=β_ḡ).

**Facts not in the BYS:** none beyond what is listed.

**Statement/hint issues:** none. The direction β_h: pi1(X,x1)->pi1(X,x0) is stated correctly. The source line's translation of Lee's Φ_g=β_ḡ is correct.

**Complete/Remark:** fine.

---------------------------------------------------------------------------
### Problem 6

**Verdict:** agree.

**Errors in the solution:** none.

**Facts not in the BYS:**
- [γ̄]=[γ]^{-1} in pi1(X,x0) (Problem 3(d)). It is used in (a) ("\why{Problem 3: $[\inv\gamma]=[\gamma]^{-1}$}") and in (c).
- β_c=id via c·g≃g≃g·c (Problem 3(a),(b)).

Problem 3 is not in Problem 6's BYS. Minor.

**Statement/hint issues:** none.

**Remark (misleading):**
> "this is why $H_1$ (unit 07) needs no basepoint."

H_1 needs no basepoint because singular homology is defined without one, not because of canonical identifications of abelian pi1. The true connection, H_1≅pi1^ab for path-connected X (Hatcher 2A.1), is not what the sentence says. Unsupported.

---------------------------------------------------------------------------
### Problem 7

**Verdict:** agree.

**Errors in the solution:** none. The domains and codomains in (d) are correct.

**Facts not in the BYS:** none.

**Statement/hint issues (cosmetic):**
- The BYS lists, as Results, exactly the claims that (c) and (e) ask the student to prove: "Functoriality (Hatcher §1.1)" and "If $\varphi_t$ is basepoint-preserving then $\varphi_{0*}=\varphi_{1*}$". A student could just cite them. Mark them "(proved in (c))" / "(proved in (e))".

**Complete/Remark:** fine.

---------------------------------------------------------------------------
### Problem 8

**Verdict:** agree.

**Errors in the solution:** none. Remark (d) on path-connectedness is correct.

**Facts not in the BYS:**
- Continuity of p1, p2 (from the criterion applied to 1). Implicit, trivial.

**Statement/hint issues (cosmetic):**
- Prop. 1.12 is listed as a Result while being proved. Same issue as Problem 7.

**Complete/Remark:** fine.

---------------------------------------------------------------------------
### Problem 9

**Verdict:** agree.

**Errors in the solution:** none.
- (b) has the correct based nullhomotopy toward (1,0), not toward 0.
- (c) gluing: (0,-1)~(1,1) is correct, and γ(0)=[0,1]=[1,-1]=γ(1) is correct.
- (d) handles the basepoint b∉C correctly via Prop. 1.18. The Rigour note about this is correct.

**Facts not in the BYS:** none.

**Statement/hint issues:** none.

**Complete/Remark:** fine. The "Common gap" about (1-t)ω(s) moving the basepoint is correct.

---------------------------------------------------------------------------
### Problem 10

**Verdict:** agree.

**Errors in the solution:** none. The direction of β_h in Lemma 1.19 is used correctly.

**Facts not in the BYS:**
- [h̄]=[h]^{-1} (Problem 3), used in "[g]=[h\cdot g\cdot\inv h]=[h][g][h]^{-1}".
- id_*=id (functoriality, Problem 7). Only the Use line mentions it; the BYS does not.
- Continuity of t->(x0,t) (product topology).

All minor.

**Statement/hint issues:** none.

**Remark:** the topological-group argument is correct. I did not check the Lee number (2nd edition not available, per instructions).

---------------------------------------------------------------------------
### Problem 11

**Verdict:** agree.

**Errors in the solution:** none.

**Cosmetic:**
- (a) "call this $U_z$ $U_i$" is garbled. Change it to "and call this arc $U_i$".

**Facts not in the BYS:** none.

**Statement/hint issues:** none. The BYS description of p^{-1}(U_z) is correct.

**Complete/Remark:** fine. Prop. 1.30 is indeed Hatcher's property (c).

---------------------------------------------------------------------------
### Problem 12

**Verdict:** agree, with one wrong justification.

**Errors in the solution:**
> "(e) $\varphi_k(z)=z^k$ is continuous (polynomial in the coordinates)"

This is false for k<0: z^k is then a rational function, not a polynomial in (x,y). The correct justification is that on S^1, z^{-1}=z̄. So for k<0, φ_k(z)=z̄^{|k|}, which is polynomial in (x,y). (For k=0 the map is constant.)

**Facts not in the BYS:** none substantive.

**Statement/hint issues (cosmetic):**
- Thm 1.7 is listed as a Result while (a)–(d) reprove it. The solution says "which is Thm 1.7". Harmless, but it lets (e) bypass (d).

**Complete/Remark:** fine.

---------------------------------------------------------------------------
### Problem 13

**Verdict:** agree.

**Errors in the solution:** none.
- a, b, c are correct.
- The sign of the larger root is correct.
- For |x|=1: b=2(1-<x,h(x)>)≥0, so λ=(-b+|b|)/2a=0.

**Facts not in the BYS:** none.

**Statement/hint issues:** none.

**Complete/Remark:** the Rigour note is correct. I did not check the Lee 8-6 reference (per instructions).

---------------------------------------------------------------------------
### Problem 14

**Verdict:** agree, with BYS gaps.

**Errors in the solution:** no false mathematical step.

**Facts not in the BYS:**
1. The fibres of e and of e×1_I. The solution uses "$e(s)=e(s')$ iff $s=s'$ or $\{s,s'\}=\{0,1\}$" in (b), and "its fibres identify only $(0,t)$ and $(1,t)$" in (c). The BYS describes only Q's fibres: "$Q(z,t)=Q(z',t')$ iff $(z,t)=(z',t')$ or $t=t'=1$". These fibre facts are load-bearing for well-definedness in (b) and (c).
2. (d): homotopy of maps S^1->X is an equivalence relation ("By transitivity all maps"). Prop. 1.2 covers only homotopy of paths, and it is not in this BYS either.
3. (d): "it is nonempty and path-connected". The BYS definition "*Simply-connected*: path-connected with trivial pi1" does not by itself exclude X=∅. Under a vacuous reading, ∅ is simply connected but fails the right-hand side "X≠∅", so (⇒) breaks. This is an edge case, but the problem statement itself introduces "X≠∅", so the definition should match.

**Statement/hint issues:** the empty-set edge case above.

**Remark (imprecise/misleading):**
> "attaching a 2-cell along a loop kills exactly the loops that extend over the disk (Prop.~1.26)."

Prop. 1.26 says the kernel is the normal subgroup generated by the attaching loops, conjugated by paths to the basepoint. Read literally ("the loop that extends over the disk" = the attaching loop), the sentence understates the kernel. Read as "loops that extend over a disk in Y", it is just Problem 14 restated, not Prop. 1.26.

**Complete:** fine. The Rigour note about products of quotient maps is correct.

---------------------------------------------------------------------------
### Problem 15

**Verdict:** agree on (a)–(c); (d) uses a fact cited as "given" that is not given.

**Errors in the solution:**
> "Attaching $D^2$ to $S^1$ by the constant map at the wedge point gives $S^1\vee S^2$\why{given}."

This is not given. The BYS says only "Attaching $D^2$ to a point space via the constant map gives $S^2$ (Hatcher Ex.~0.3)". The fact is true, but it needs its own statement: S^1⊔D^2/(∂D^2->a) ≅ S^1∨(D^2/∂D^2) ≅ S^1∨S^2.

**Facts not in the BYS:**
1. The S^1∨S^2 model (above).
2. The quotient property, used in "(continuous by the quotient property)" for the collapse retraction. It is in Problem 14's BYS, not here.
3. Homeomorphism invariance of pi1, used in "\why{homeomorphic to a convex set; Problem 7(c)}". The BYS has only "convex sets have pi1=0", and e^n is not convex.
4. Functoriality, used in (c) for A ⊂ U1 ⊂ X and in (b) to push nullhomotopies into X.

**Checked and correct:**
- (c): naturality j_*β_k=β_{jk}j_*, with k from a to x1, so β_k: pi1(·,x1)->pi1(·,a). The composite j_*^{(a)}=β^X_k j_*^{(x1)}(β^{U1}_k)^{-1} is surjective.
- The Rigour note "so $x_1\notin A$" is true (x1∈e^n, which is disjoint from A), though terse. Suggest "since $x_1\in U_2=e^n$ and $e^n\cap A=\varnothing$".

**Statement/hint issues:** none. The hint for (d) gives the model of S^1∨S^2 as a hint, but it is not a BYS Result. That is why the solution's "given" is wrong.

**Remark (imprecise):**
> "This is the ``surjectivity half'' of Prop.~1.26(b)"

Prop. 1.26(b) is for n>2 only. The present result also covers n=2, which underlies Prop. 1.26(a). Suggest "the surjectivity part of Prop. 1.26(a),(b)".

---------------------------------------------------------------------------
## ACTION ITEMS (ranked)

### A. Mathematical (false statements, false citations, missing load-bearing facts)

1. **P15, sol-11-20.tex, Solution 15(d).**
   - Change: "Attaching $D^2$ to $S^1$ by the constant map at the wedge point gives $S^1\vee S^2$\why{given}."
   - To: "Attaching $D^2$ to $S^1$ by the constant map at the wedge point gives $S^1\vee S^2$\why{given: attaching a cell by a constant map}."
   - Also in problems-11-20.tex, Problem 15 BYS, "Given (standard)" bullet, append: "More generally, attaching $D^n$ to a space $A$ by the constant map at $a\in A$ gives $A\vee S^n$ (wedge at $a$). The quotient property (full: Problem 14) holds."
   - In the same BYS, Results, add: "Functoriality; homeomorphisms induce isomorphisms (Problem 7(c))."
   - Reason: false citation, and three facts used in (b)–(d) are missing.

2. **P1, sol-01-10.tex, Remark of Solution 1.**
   - Change: "This is the only place where the group operation on $\pione$ needs the topology; associativity, identity and inverses (Problems 2--3) are then statements about representatives."
   - To: "This is where one checks that the operation is defined on classes at all; associativity, identity and inverses (Problems 2--3) then each need one explicit homotopy of representatives, with its own continuity check."
   - Reason: false claim.

3. **P14, problems-11-20.tex, Problem 14 BYS, third Results bullet.** After "$Q(z,t)=Q(z',t')$ iff $(z,t)=(z',t')$ or $t=t'=1$.", add: "$e(s)=e(s')$ iff $s=s'$ or $\{s,s'\}=\{0,1\}$; hence $(e\times\id_I)(s,t)=(e\times\id_I)(s',t')$ iff $t=t'$ and ($s=s'$ or $\{s,s'\}=\{0,1\}$)."
   - Reason: load-bearing for well-definedness in (b) and (c), used by the solution but not provided.

4. **P12, sol-11-20.tex, Solution 12(e).**
   - Change: "is continuous (polynomial in the coordinates)"
   - To: "is continuous (for $k\ge0$ polynomial in the coordinates; for $k<0$, on $S^1$, $z^k=\bar z^{|k|}$, again polynomial)"
   - Reason: false justification for k<0.

5. **P4, problems-01-10.tex, Problem 4 BYS, Results.** Add as the first bullet: "\textbf{Prop.\ 1.2} (full: Problem 1): $\simeq$ is reflexive, symmetric and transitive."
   - Reason: the solution and the chain need it; it is not provided.

6. **P14, problems-11-20.tex, Problem 14 BYS, Definitions bullet.**
   - Change: "\emph{Simply-connected}: path-connected with trivial $\pione$."
   - To: "\emph{Simply-connected}: nonempty, path-connected, with trivial $\pione$."
   - Also add to the BYS Results: "Homotopy of maps $S^1\to X$ is an equivalence relation (Hatcher Ch.~0)."
   - Reason: X=∅ edge case in (d); transitivity is used but not provided.

7. **P6 and P10, problems-01-10.tex, BYS Results of Problems 6 and 10.** Add: "In $\pione(X,x_0)$: $[\inv\gamma]=[\gamma]^{-1}$ and $[c]=1$ (Problem 3(d))."
   - For Problem 10, also add: "$\id_*=\id$ (Problem 7)."
   - Reason: used by both solutions, not provided.

### B. Misleading hints and remarks

8. **P4, problems-01-10.tex, Problem 4 hints.**
   - Change: "Each step uses Problem 1 with one factor held fixed by the constant homotopy."
   - To: "Steps (a), (c), (e), (f) use Problem 1 with one factor held fixed by the constant homotopy ((e) uses it twice); (b), (d) are associativity (Problem 2)."

9. **P14, sol-11-20.tex, Remark of Solution 14.**
   - Change: "attaching a 2-cell along a loop kills exactly the loops that extend over the disk (Prop.~1.26)."
   - To: "a loop in $X$ becomes trivial in $\pione(Y)$ iff it is in the normal subgroup generated by the attaching loops (Prop.~1.26(a))."

10. **P6, sol-01-10.tex, Remark of Solution 6.**
    - Delete: "; this is why $H_1$ (unit 07) needs no basepoint"
    - Or replace with: "; compare $H_1(X)\cong\pione(X)\ab$ (unit 07), which is basepoint-free."

11. **P15, sol-11-20.tex, Remark of Solution 15.**
    - Change: "This is the ``surjectivity half'' of Prop.~1.26(b)"
    - To: "This is the surjectivity part of Prop.~1.26(a),(b)"

### C. Cosmetic

12. **P11, sol-11-20.tex, Solution 11(a).**
    - Change: "call this $U_z$ $U_i$"
    - To: "and call this arc $U_i$"

13. **P4, sol-01-10.tex, Solution 4(b),(d).**
    - Change: "Associativity for paths\why{Problem 2(c)}" and "Associativity\why{Problem 2(c)}"
    - To: "\why{Problem 2(a),(c)}"

14. **P3, problems-01-10.tex, Problem 3 BYS.**
    - Change: "The function $\min:\R^2\to\R$ is continuous (standard)."
    - To: "The functions $\min,\max:\R^2\to\R$ are continuous (standard)."

15. **P1, problems-01-10.tex, Problem 1 BYS "Compositions" bullet.** Add "$(s,t)\mapsto(s,2t)$, $(s,t)\mapsto(s,2t-1)$".
    - Also, in (d), after "Conclude $f_0\cdot g_0\simeq f_1\cdot g_1$, and hence", insert "(taking $x_0=x_1=x_2$)".

16. **P7, P8, P12, problems-01-10.tex / problems-11-20.tex, BYS Results.** Mark the results that the problem itself proves:
    - Functoriality and the basepoint-preserving claim in P7;
    - Prop. 1.12 in P8;
    - Thm 1.7 in P12.

    Suffix each with "(proved in this problem; do not cite)".

17. **P15, sol-11-20.tex, Rigour note.**
    - Change: "so $x_1\notin A$"
    - To: "and $x_1\in U_2=e^n$, which is disjoint from $A$, so $x_1\notin A$"

Counts:
- Mathematical: 2 false statements (items 2, 4); 1 false citation (item 1); 4 missing load-bearing BYS facts (items 3, 5, 6, 7, plus the facts listed with item 1).
- Misleading hints/remarks: 4 (items 8–11).
- Cosmetic: 6 (items 12–17).

---

# Part B — Problems 16–30

## Verification report B: Problems 16–30

**Method.** Phase 1 (own solutions, written blind): `/home/claude/u06/verify-own-solutions-B.md`. Phase 2: compared those against `sol-11-20.tex` (16–20) and `sol-21-30.tex`.

**Checks run:**
- every group computation: presentations, relator checks, abelianizations, the basis change in 21 and 22, the composition law and inverse in 29;
- every van Kampen hypothesis in 17: openness, path-connectedness, basepoint in all sets, triple intersections;
- every lifting argument in 24–30.

Hatcher's covering table (PDF p. 58) was rendered to check the Remark in Problem 30. Lee numbering was not checked, as instructed.

**Summary.**
- No solution contains a false mathematical statement.
- There are 4 rigour gaps in the solutions (well-definedness, basepoints, or a claimed result not fully proved): 16(e), 21(b)/(d), 25(e), 29(a).
- There are 3 hint or statement defects that would mislead a student: 17 hint (d), 24 hint (e), 27 hint (e).
- Several solutions use facts that the Before-you-start block does not provide. These are listed per problem below.

---

### Problem 16: Free products and abelianization
- **Verdict:** agree.
- **Errors:** none in (a)–(d).
- **Rigour gap in (e):** The statement says "so the rank of a finitely generated free group is well defined". The solution only proves "If $F_n\cong F_m$ … $n=m$", which compares two *finite* bases. It does not rule out a finitely generated free group that also has an infinite basis. Either weaken the statement or add one line: an infinite basis $A$ gives abelianization $\bigoplus_A\Z$, which is not finitely generated.
- **Facts not in the block:**
  - "(free products are associative up to isomorphism, standard)", used in (e) to write $F_n=F_{n-1}\ast\Z$.
  - "An isomorphism induces an isomorphism of abelianizations." The solution derives this from the universal property, which is fine.
- **Statement/hint issues:** the single symbol $\pi$ in the statement stands for three different maps. The solution resolves this with $\pi_G,\pi_H,\pi_\ast$. Cosmetic.
- **Complete/Remark:** The Remark says "This is the algebra behind ``abelianize to compare'': Problem 18 and Hatcher's argument". Problem 18 only computes an abelianization; the "abelianize to compare" problem is **Problem 21**. Cosmetic.

### Problem 17: Chain of n tangent circles
- **Verdict:** agree.
- **Errors:** none. I checked:
  - (a): equality in the triangle inequality, and the bound $2n-4-2k\ge2$;
  - (b): the complements;
  - (c): $U$, $V$ open, path-connected, containing $p$; triple intersection is $U\cap V$; $N=1$;
  - (d): the induction with the basepoint moved by $\beta_\delta$ and naturality. $\delta_{n-1}$ does lie in $X_{n-1}$, and $\delta_1$ is constant.
- **Facts not in the block:**
  - In (c), "$\pione(C_{n-1},p)\cong\Z$\why{Thm 1.7}" needs the homeomorphism $C_{n-1}\cong S^1$ sending $p_{n-2}\mapsto(1,0)$ (for example $z\mapsto 2n-2-z$), plus "homeomorphisms induce isomorphisms" (Problem 7(c)). The block cites Problem 7 only for naturality.
  - "A free product of isomorphisms is an isomorphism" is used implicitly (from Problem 16's universal property).
  - Path-connectedness of $X_{n-1}$ is not argued. It follows from the inductive hypothesis or from (a).
- **Hint issue (misleading):** The hint says "Let $\delta_k$ run from $1$ to $p_{k-1}=2k-1$ … take $a_k=\delta_k\cdot\ell_k\cdot\inv{\delta_k}$ with $\ell_k$ once around $C_k$ from $2k-1$." For $k=0$ this needs $p_{-1}=-1$, and $\delta_0$ is undefined. The hint never says what $a_0$ is. The solution fixes this ("$a_0=\ell_0$ once around $C_0$ from $1$"), but the hint should too.
- **Complete/Remark:** fine.

### Problem 18: Complement of n lines through 0
- **Verdict:** agree.
- **Errors:** none.
- **Facts not in the block:**
  - (c) writes $\pione(Y)$ with no basepoint. Dropping it needs $Y$ path-connected plus Prop. 1.5; neither is in the block.
  - (d) cites "Problem 8; $\R^2\setminus\{0\}$ deformation retracts onto $S^1$". Prop. 1.12, "$\pione(\R)=0$" (convexity), the deformation retraction onto $S^1$, and Thm 1.7 are all outside Problem 18's block.
- **Cosmetic:** (d) writes "$\R^3\setminus\R e_3$" without saying "after a rotation". The statement's line is arbitrary.
- **Complete/Remark:** "Lee 10-5 ($n=3$): free of rank $5$" is correct ($2\cdot3-1$).

### Problem 19: $S^2$ with the poles identified
- **Verdict:** agree.
- **Errors:** none. The attaching word $a\inv a$, $N=1$ and $\pione\cong\Z$ are all correct. The rigour note about $a^2$ giving $\Z_2$ is correct.
- **Facts not in the block:** "$\pione(X^1)\cong\Z$\why{Thm 1.7}" needs "homeomorphisms induce isomorphisms". Minor.
- **Statement issue:** (d) asks to "Compare with $S^1\vee S^2$". With the provided tools this can only mean "same $\pione$". The solution does that and leaves the homotopy equivalence to the Remark. Consider rewording to "Compare $\pione$ with that of $S^1\vee S^2$".
- **Remark:** "Hatcher Examples 0.8 and 0.11 prove that a sphere with two points identified is homotopy equivalent to $S^1\vee S^2$". The mathematics is true. **Unsure** about the example numbers: Chapter 0 is not in this folder. Example 0.8 introduces this space; please check that 0.11 is the right second reference (the proof relies on Prop. 0.17).

### Problem 20: Two tori glued along a circle
- **Verdict:** agree.
- **Errors:** none. Presentation $\prs{a,b,c}{[a,b],[a,c]}$, abelianization $\Z^3$, and the map to $F(b,c)$ all check.
- **Cosmetic:** "Gluing along the subcomplex $a$" should read "along the subcomplex $a$ (with its 0-cell)", or "along the circle $a$".
- **Remark:** "$\pione(X)\cong\Z\times F(b,c)$ ($a$ is central), as one expects from $X\cong S^1\times(S^1\vee S^1)$" is true (unsupported, but labelled as a remark).

### Problem 21: Surfaces
- **Verdict:** agree, with one rigour gap.
- **Rigour gap, (b) and (d):** "A homotopy equivalence $M_g\to M_h$ induces an isomorphism $\pione(M_g)\cong\pione(M_h)$\why{Prop.~1.18}". Prop. 1.18 gives $\pione(M_g,v)\cong\pione(M_h,f(v))$, and $f(v)$ need not be the 0-cell where the presentation was computed. You need $M_h$ path-connected plus Prop. 1.5. Neither is in the block. (d) has the same issue ("Prop.~1.18 then rules out homotopy equivalences").
- **Errors:** none in the algebra. The lower-triangular matrix with determinant 1 is correct. The rigour-note examples are correct: $\Z^2/\langle(2,4)\rangle\cong\Z\oplus\Z_2$ and $\Z^2/\langle(1,2)\rangle\cong\Z$.
- **Statement issue:** $N_g$ needs $g\ge1$, which is not stated. Sentence (c), "write $\pione(N_g)$ and its abelianization as $\Z^g/\langle\dots\rangle$", reads as if $\pione(N_g)$ were also that quotient. Reword.
- **Cosmetic:** (d) writes $\Z/2$, while the statement writes $\Z_2$.

### Problem 22: Two presentations of the Klein bottle group
- **Verdict:** agree.
- **Errors:** none. I checked both relator checks, both composites on generators, and $G_1\ab=\Z^2/\langle2b\rangle$, $G_2\ab=\Z^2/\langle2a+2c\rangle$ with the basis $(a,a+c)$. The source-line translation $\alpha\beta\alpha\beta^{-1}\mapsto bab a^{-1}\sim aba^{-1}b$ (cyclic permutation) is correct.
- **Facts not in the block:** the basis-change fact is in Problem 21's block, and Problem 22's block does not point to it (only the Use line does). Minor.

### Problem 23: Restrictions and products of coverings
- **Verdict:** agree.
- **Errors:** none.
- **Remark:** "(c) gives $\R^2\to T^2$ and, with Prop.~1.40, the covering of the torus used in Problem 29." This is vague. Problem 29 gets $\R^2\to\R^2/H$ from Prop. 1.40, not from (c). Suggest: "(c) gives $\R^2\to S^1\times S^1$; Problem 29 obtains a torus covering instead from Prop. 1.40." Cosmetic.

### Problem 24: Unique lifting property
- **Verdict:** agree.
- **Errors:** none.
- **Facts not in the block:** "path-connected $\Rightarrow$ connected" is used in (d). It is standard; fine.
- **Hint issue (misleading):** the hint says "(e) $Y$ = two points, $X$ = a point." With $\Xt=X$ the lift is unique and the example fails. The hint must also say "$\Xt$ = two points (discrete)". The solution does.
- **Remark:** "used in Problems 27 and 28". In 28 only uniqueness of path lifts is used, which is the special case $Y=I$. Acceptable.

### Problem 25: $p_*$ injective; sheets = index
- **Verdict:** agree on (a)–(d). (e) uses facts not in the block.
- **Rigour gap / facts not in the block, (e):** "So $H=\{[\omega]^k:n\mid k\}$, i.e.\ $n\Z$ under $\deg$, of index $n$". This uses three things the block does not give:
  1. $[\omega_k]=[\omega]^k$, i.e. every class is some $[\omega_k]$ and $k\mapsto[\omega_k]$ is the isomorphism. Thm 1.7 as quoted only says "infinite cyclic generated by $[\omega]$"; this identification is Problem 12.
  2. $\deg$, which is defined in Problem 12 and not here.
  3. That $p_n(z)=z^n$ is a covering space at all. The statement takes this for granted, and Props. 1.31/1.32 need it.
- **(d):** "the number of sheets (constant since $X$ is connected)" relies on "the number of sheets is locally constant", which is not in the block. Minor.
- **Complete/Remark:** fine.

### Problem 26: Finite $\pione$ means maps to $S^1$ are nullhomotopic
- **Verdict:** agree.
- **Errors:** none.
- **Facts not in the block:** (a) cites "Thm 1.7, Prop.~1.5"; Prop. 1.5 (and path-connectedness of $S^1$) is only in the hint, not the block.
- **Complete:** "(true here, but the reason is torsion-freeness of $\Z$, not cardinality)" is correct.
- **Remark:** "$\RP^n$ ($n\ge2$) admits no essential map to $S^1$" is correct. It needs $\RP^n$ to be locally path-connected, which is true but not shown on the sheet.

### Problem 27: Coverings with the same subgroup are isomorphic
- **Verdict:** agree.
- **Errors:** none. (e)'s main argument (fibre cardinality) is elementary and correct. The parenthetical Prop. 1.37 route with basepoints $1$ and $f(1)$ is also correct.
- **Facts not in the block:** that $z\mapsto z^n$ is a covering (needed even to state (e)).
- **Hint issue (misleading):** the Use line says "(e): Problem 25(e), Prop.~1.37 (basepoints at $1$)". An isomorphism $f$ need not send $1\mapsto1$, so "basepoints at $1$" proves only the "basepoint-preserving" version. Change it to "(basepoints $1$ and $f(1)$; or count the fibre over $1$)".
- **Statement issue:** the block's Prop. 1.37 does not say $p_1(\xt_1)=p_2(\xt_2)=x_0$, which is needed for $H_1,H_2$ to lie in the same group. Minor.

### Problem 28: $\RP^n$ as an orbit space
- **Verdict:** agree.
- **Errors:** none. In (e), "Prop.~1.40(c) still holds, giving $\Z/2\Z\cong\Z_2$, but it no longer computes $\pione(\RP^1)$ itself" is correct.
- **Facts not in the block:** (e) uses the quotient property (it is in Problem 14's block, not 28's), Thm 1.7, and "homeomorphisms induce isomorphisms".
- **Complete:** "two-to-one is not enough, $(\ast)$ is what gives evenly covered sets" is correct.

### Problem 29: Torus double-covers the Klein bottle
- **Verdict:** agree, with one rigour gap.
- **Composition and inverse checked:** $g_{m,n}g_{m',n'}=g_{m+(-1)^nm',\,n+n'}$ and $g_{m,n}^{-1}=g_{-(-1)^nm,-n}$, in both orders. $g_{1,0}g_{0,1}=g_{1,1}\neq g_{-1,1}=g_{0,1}g_{1,0}$. $(\ast)$ with radius $\tfrac12$: $|n|\le|v-u|<1$. (d) has both well-definedness checks, $(\ast)$ via (b) (correct: $h^{-1}g\in G$ moves a point of $U$ into $U$), and the orbit-space identification. (e) gives the fibre size 2.
- **Rigour gap, (a):** "$g_{m,n}\mapsto n\bmod 2$ is a surjective homomorphism $G\to\Z_2$" is a function on $G$ (a set of homeomorphisms) defined via the label $(m,n)$. It is well defined only if $g_{m,n}=g_{m',n'}\Rightarrow n=n'$. Add "since $g_{m,n}(0,0)=(m,n)$, the label is determined by the map". This is exactly the kind of well-definedness step the sheet aims to train.
- **Facts not in the block:** the quotient property, used in (d) ("it descends by the quotient property"), is not in Problem 29's block.
- **Rigour note:** "For a non-normal subgroup there is no such action, and the covering $\R^2/H\to\R^2/G$ (which still exists) is not normal." This is true here because $\R^2$ is simply connected (Prop. 1.39). That condition is not said; adding "(since $\R^2$ is simply connected, Prop. 1.39)" would make it supported.
- The source line matches Hatcher Ex. 1.42: glide reflections across grid lines and half-lines, and translations by $(m,2n)$.

### Problem 30: Connected 2-sheeted coverings of $S^1\vee S^1$
- **Verdict:** agree.
- **Errors:** none.
- **Facts not in the block:** "connected coverings of a locally path-connected space are path-connected (Hatcher \S1.3)". The block's Thm 1.38 is stated for *path-connected* coverings, while the problem says *connected*.
- **Remark checked against Hatcher's table (p. 58):** entry (1) is $\langle a,b^2,bab^{-1}\rangle$, so $\phi=(0,1)$; entry (2) is $\langle a^2,b^2,ab\rangle$, so $\phi=(1,1)$. The Remark is **correct**.
- **Complete:** "the $(1,0)$ and $(0,1)$ graphs are homeomorphic but are different coverings" is correct.

---

## ACTION ITEMS (most serious first)

### A. Mathematical (rigour gaps, missing load-bearing facts, misleading hints)

1. **Problem 25, `problems-21-30.tex` (block) + `sol-21-30.tex` (e).**
   - Block: after `\item $p_*$ is a homomorphism (Problem 7). Thm 1.7 (full: Problem 8).`, add: `$p_n(z)=z^n$ is a covering space of $S^1$ (Hatcher \S1.3). $k\mapsto[\omega_k]$ is an isomorphism $\Z\to\pione(S^1,1)$, i.e.\ $[\omega_k]=[\omega]^k$ (Problem 12).`
   - Solution: `So $H=\{[\omega]^k:n\mid k\}$, i.e.\ $n\Z$ under $\deg$, of index $n$` → `So $H=\{[\omega_k]:n\mid k\}$, which is $n\Z$ under the isomorphism $k\mapsto[\omega_k]$, of index $n$`.

2. **Problem 29(a), `sol-21-30.tex`.** `$g_{m,n}\mapsto n\bmod 2$ is a surjective homomorphism` → `Since $g_{m,n}(0,0)=(m,n)$, the label $(m,n)$ is determined by the map, so $g_{m,n}\mapsto n\bmod 2$ is a well-defined surjective homomorphism`.

3. **Problem 21(b),(d), `problems-21-30.tex` block + `sol-21-30.tex`.**
   - Block: add `Prop.~1.5 (full: Problem 5); $M_g$, $N_g$ are path-connected (cell complexes with one 0-cell).`
   - Solution (b): `induces an isomorphism $\pione(M_g)\cong\pione(M_h)$\why{Prop.~1.18}` → `induces $\pione(M_g,v)\cong\pione(M_h,f(v))$\why{Prop.~1.18}, and $\pione(M_h,f(v))\cong\pione(M_h,v')$ for the 0-cell $v'$\why{Prop.~1.5, $M_h$ path-connected}`.
   - Use the same wording in (d).

4. **Problem 16(e), `problems-11-20.tex` statement + block.**
   - Statement: `so the rank of a finitely generated free group is well defined` → `so two finite bases of a free group have the same number of elements`. Alternatively, keep the wording and add to the solution: an infinite basis $A$ gives $\bigoplus_A\Z$, which is not finitely generated.
   - Block: add `Free products are associative: $(G_1\ast\cdots\ast G_{n-1})\ast G_n\cong G_1\ast\cdots\ast G_n$ (universal property).`

5. **Problem 17 hint (d), `problems-11-20.tex`.** `take $a_k=\delta_k\cdot\ell_k\cdot\inv{\delta_k}$ with $\ell_k$ once around $C_k$ from $2k-1$.` → `take $a_0=\ell_0$ once around $C_0$ from $1$, and for $1\le k\le n-1$, $a_k=\delta_k\cdot\ell_k\cdot\inv{\delta_k}$ with $\ell_k$ once around $C_k$ from $2k-1$ ($\delta_1$ constant).`

6. **Problem 24 hint (e), `problems-21-30.tex`.** `(e) $Y$ = two points, $X$ = a point.` → `(e) $Y$ = two points, $X$ = a point, $\Xt$ = two points (discrete).`

7. **Problem 27, `problems-21-30.tex`.**
   - Use line: `(e): Problem 25(e), Prop.~1.37 (basepoints at $1$).` → `(e): count the fibre over $1$; or Problem 25(e) and Prop.~1.37 with basepoints $1$ and $f(1)$.`
   - Block: add `$z\mapsto z^n$ is a covering of $S^1$ (Hatcher \S1.3).`

8. **Problem 30 block, `problems-21-30.tex`.** Add `A connected covering space of a locally path-connected space is locally path-connected, hence path-connected (Hatcher \S1.3).`

9. **Problem 26 block, `problems-21-30.tex`.** `\item $p:\R\to S^1$ is a covering (Problem 11). Thm 1.7 (full: Problem 8).` → append ` Prop.~1.5 (full: Problem 5).`

10. **Problems 28 and 29 blocks, `problems-21-30.tex`.**
    - Both: add `Quotient property (full: Problem 14).`
    - 28: also add `Thm 1.7 (full: Problem 8); homeomorphisms induce isomorphisms (Problem 7(c)).`

11. **Problems 17 and 18 blocks, `problems-11-20.tex`.**
    - 17: add `Homeomorphisms induce isomorphisms (Problem 7(c)).`
    - 18: add `Prop.~1.5; Prop.~1.12, convex sets have $\pione=0$, Thm 1.7 (for (d))`. Also name the basepoint in 18(c).

12. **Problem 29 rigour note, `sol-21-30.tex`.** `and the covering $\R^2/H\to\R^2/G$ (which still exists) is not normal.` → append ` (Prop.~1.39, since $\R^2$ is simply connected).`

### B. Cosmetic

13. **Problem 16 Remark, `sol-11-20.tex`.** `Problem 18 and Hatcher's argument` → `Problem 21 and Hatcher's argument`.
14. **Problem 19 Remark, `sol-11-20.tex`.** `Hatcher Examples 0.8 and 0.11` should be checked against Hatcher Ch. 0, which is not in this folder.
15. **Problem 19(d), `problems-11-20.tex`.** `Compare with $S^1\vee S^2$` → `Compare $\pione$ with that of $S^1\vee S^2$`.
16. **Problem 21(c), `problems-21-30.tex`.** `write $\pione(N_g)$ and its abelianization as $\Z^g/\langle 2(a_1+\dots+a_g)\rangle$` → `write $\pione(N_g)$, and write its abelianization as $\Z^g/\langle 2(a_1+\dots+a_g)\rangle$`. State $g\ge1$ for $N_g$.
17. **Problem 21(d), `sol-21-30.tex`.** `$\Z^{g-1}\oplus\Z/2$` → `$\Z^{g-1}\oplus\Z_2$`, to match the statement.
18. **Problem 23 Remark, `sol-21-30.tex`.** `(c) gives $\R^2\to T^2$ and, with Prop.~1.40, the covering of the torus used in Problem 29.` → `(c) gives the covering $\R^2\to S^1\times S^1$; Problem 29 gets a torus as $\R^2/H$ from Prop.~1.40 instead.`
19. **Problem 20(a), `sol-11-20.tex`.** `Gluing along the subcomplex $a$` → `Gluing along the subcomplex consisting of the 0-cell and $a$`.
20. **Problem 18(d), `sol-11-20.tex`.** `$\R^3\setminus\R e_3$` → `after a rotation, $\R^3\setminus\R e_3$`.
21. **Problem 27 block (Prop. 1.37), `problems-21-30.tex`.** Add `with $p_1(\xt_1)=p_2(\xt_2)=x_0$`.

---

# Part C — Re-verification of the changed problems (4, 12, 14, 15, 16, 21, 25, 29)

A third fresh reviewer solved these eight problems again from the Before-you-start blocks (`verification/reverify-own.md`) and checked that the earlier action items were applied correctly. Verdict: agree on all eight; no mathematical errors remain. Its 10 remaining items (missing block facts in P12, P14, P15, P25, P29; two imprecise remarks; cosmetic wording) were all applied.

## Re-verification report: Problems 4, 12, 14, 15, 16, 21, 25, 29

**Method.**
- Phase 1 is in `/home/claude/u06/reverify-own.md`. I solved each problem from its Before-you-start (BYS) block before opening any `sol-*.tex` file.
- Phase 2 compared those solutions with the `\soldef` entries and with the ACTION ITEMS of `verify-report-A.md` (P4, P12, P14, P15) and `verify-report-B.md` (P16, P21, P25, P29).
- Every quoted string was checked with `grep -F`.
- Hatcher's text (`hatcher_ch1.txt`) was used to check three things: Thm 1.7's proof, Cor. 1.27, and the "locally constant" sheet count.
- Both logs (`sheet.log`, `solutions.log`) show 0 LaTeX errors. The PDFs are newer than the .tex files.

**Headline.**
- **0 remaining mathematical errors.** No false statement, wrong formula, wrong direction or wrong citation was found in the 8 problems.
- All prior action items for these problems were applied correctly.
- What remains:
  - 5 small BYS gaps, where a solution uses a fact the block does not give (P12, P14, P15, P25, P29);
  - 2 imprecise Remarks (P14, P15);
  - a few cosmetic points (P16, P21).

---

### Problem 4: Cancellation

**(i) Action items applied.**
- A5 (Prop. 1.2 in the BYS): applied. "\textbf{Prop.\ 1.2} (full: Problem 1): $\simeq$ is reflexive, symmetric and transitive."
- A8 (hint): applied. The hint now separates (a),(c),(e),(f), which use Problem 1, from (b),(d), which use associativity, and notes that (e) uses Problem 1 twice.
- A13 (citation): applied. "Associativity for paths\why{Problem 2(a),(c)}".

**(ii) Errors.** None.
- The endpoint paragraph is correct. In particular, "Homotopic paths have equal endpoints, so $f_0(0)=f_1(0)$" follows from the hypothesis $f_0\cdot g_0\simeq f_1\cdot g_1$.
- (a) is correct: "$g_0\cdot\inv{g_0}\simeq c_{x_1}$\why{Problem 3(c)}", because 3(c) ends at the constant at $g_0(0)=x_1$.
- The new hint sentence "In (e) the homotopy is between $g_1\cdot\inv{g_0}$ and $g_0\cdot\inv{g_0}$; only the first factor moves." is correct.

**(iii) Facts not in the block.** None.
- The BYS bullet "inverse of a homotopy is a homotopy of inverses" is still unused here. It is harmless, and Problem 5 cites it.

**Verdict:** agree.

---

### Problem 12: $\pione(S^1)\cong\Z$, and all endomorphisms are realised

**(i) Action items applied.**
- A4 ($z^k$ continuity): applied. "(for $k\ge0$ polynomial in the coordinates; for $k<0$, on $S^1$, $z^k=\bar z^{|k|}$, again polynomial)". This is correct; $k=0$ is covered as a constant polynomial.
- A16 (mark Thm 1.7): applied. "(proved in this problem; do not cite before (e))".

**(ii) Errors.** None.
- (b) correctly uses uniqueness of lifts to identify the ends of the lifted homotopy.
- (c): $L$ is checked at $\frac12$.
- (d): the kernel argument is correct.
- (e): "$\varphi_{k*}[\omega]=[\omega_k]$, which has degree $k$, i.e. $\varphi_{k*}[\omega]=[\omega]^k$" is correct, because $\deg$ is an isomorphism by (d).
- The source line says the identity $[\omega]^n=[\omega_n]$ is "not written in Hatcher". Hatcher writes "Note that $[\omega]^n=[\omega_n]$" but gives no proof. So "not proved in Hatcher" would be more accurate. This is cosmetic.

**(iii) Facts not in the block.**
- (e) ends with "then $\alpha$ and $\varphi_{k*}$ agree on the generator, so $\alpha=\varphi_{k*}$". This needs $\varphi_{k*}$ to be a homomorphism (Problem 7).
- The P12 block never mentions induced maps. This is minor but load-bearing for that last sentence. See item 1.

**Verdict:** agree.

---

### Problem 14: Maps from $S^1$, three equivalent conditions

**(i) Action items applied.**
- A3 (fibres of $e$ and $e\times\id_I$): applied, and the stated fibre descriptions are correct.
- A6: applied.
  - "nonempty" was added to the definition of simply-connected.
  - "Homotopy of maps $S^1\to X$ is an equivalence relation (Hatcher Ch.~0)" was added.
- A9 (Remark): applied. The Remark now reads "a loop in $X$ becomes trivial in $\pione(Y)$ iff it lies in the normal subgroup generated by the attaching loops (Prop.~1.26(a))."

**(ii) Errors.** None in (a)–(d). Two points remain.
- **(d)($\Rightarrow$) has a basepoint subtlety.**
  - The solution says "If $X$ is simply-connected it is nonempty and path-connected, and (C) holds".
  - The BYS says only "with trivial $\pione$" and does not say at which basepoint. In Hatcher's sense this is one basepoint, and getting (C), which asks for every basepoint, then needs Prop. 1.5. Prop. 1.5 is not in the block.
  - The step is true, but the block does not support it. See item 3.
- **The new Remark is imprecise.**
  - It is mathematically correct, but it reuses "$X$" (which in this problem is an arbitrary space) and introduces "$Y$" without defining it.
  - A reader cannot tell what $Y$ is. See item 7.

**(iii) Facts not in the block.** Prop. 1.5, or an every-basepoint definition of simply-connected (see above).

**Verdict:** agree.

---

### Problem 15: Attaching a cell of dimension $\ge2$ is surjective on $\pione$

**(i) Action items applied.**
- A1: applied. Specifically:
  - the solution now cites "\why{given: attaching a cell by a constant map}";
  - the BYS has "more generally, attaching $D^n$ to a space $A$ by the constant map at $a\in A$ gives $A\vee S^n$ (wedge at $a$). Quotient property (full: Problem 14).";
  - the BYS has "Functoriality; homeomorphisms induce isomorphisms (Problem 7(c))".
- A11 (Remark): applied.
- A17 (Rigour note): applied. "$x_1\in U_2=e^n$, which is disjoint from $A$, so $x_1\notin A$".

**(ii) Errors.** None in (a)–(d).
- (c) is correct. "$j_*:\pione(U_1,a)\to\pione(X,a)$ equals $\beta_k\,j_*\,\beta_k^{-1}$" has the right composite: $\beta_k^{U_1}$ maps $\pione(U_1,x_1)\to\pione(U_1,a)$ because $k$ runs from $a$ to $x_1$.
- **The Remark is imprecise, though not false.**
  - It reads: "This is the surjectivity part of Prop.~1.26(a),(b): cells of dimension $\ge3$ change nothing, 2-cells can only add relations."
  - The colon presents "cells of dimension $\ge3$ change nothing" as a consequence of surjectivity. It is not: that is the injectivity (kernel) half of Prop. 1.26(b), which this problem does not prove.
  - See item 6.

**(iii) Facts not in the block.**
- Thm 1.7, used in (d): "Hence $\pione(S^1\vee S^2)\cong\Z$\why{Thm 1.7}".
- It appears in the Use line but not in the BYS. See item 2.

**Verdict:** agree.

---

### Problem 16: Free products and abelianization

**(i) Action items applied.**
- B4 (statement): applied. The statement now reads "so two finite bases of a free group have the same number of elements".
- B4 (block): applied. The associativity bullet is present.
- The solution also gained the optional infinite-basis parenthetical.
- B13 (Remark): applied. "Problem 21 and Hatcher's argument".

**(ii) Errors.** None.
- (a) is a correct invariance-under-reduction argument.
- (b)–(d) use only universal properties, and the generation claims are justified.
- (e) proves exactly the new statement.
- **One unsupported line.**
  - The added parenthetical says "An infinite basis $A$ would give abelianization $\bigoplus_A\Z$, which is not finitely generated".
  - It is true, but it uses the infinite version of (d), which the sheet does not prove.
  - It also uses the fact that a quotient of a finitely generated group is finitely generated.
  - It now goes beyond the statement, so it is acceptable as a remark. Optional fix: item 9.

**(iii) Facts not in the block.** None needed for the statement.

**Verdict:** agree.

---

### Problem 21: Surfaces, presentations and abelianizations

**(i) Action items applied.**
- B3: applied.
  - The block has "Prop.~1.5 (full: Problem 5). $M_g$ and $N_g$ are path-connected (cell complexes with one 0-cell)."
  - (b) now transfers basepoints via Prop. 1.5.
  - (d) says "Prop.~1.18 together with Prop.~1.5 (as in (b), to compare at the 0-cells)".
- B16: applied. "$g\ge1$" appears for both $M_g$ and $N_g$, and (c) is reworded ("write $\pione(N_g)$, and write its abelianization as ...").
- B17: applied. The solution writes $\Z_2$.

**(ii) Errors.** None.
- Lower triangular, determinant 1, holds with the new vectors as rows, and the solution says so ("the last row is $(1,\dots,1)$").
- For $g=1$ the basis degenerates correctly to $s=a_1$.
- The rank and torsion argument in (d) is correct.
- **Cosmetic 1, grammar in (b).** "so the groups presented in (a) are isomorphic, hence an isomorphism of abelianizations (apply" has no verb. See item 8.
- **Cosmetic 2, Remark.** "this is the first place where ``abelianize to distinguish'' is essential" is debatable, because Problem 16(e) already distinguishes $F_n$ from $F_m$ by abelianizing. It is true if read as "first topological application". See item 10.

**(iii) Facts not in the block.** None.
- The Use line for (b) does not list Prop. 1.5, although the block and the solution do. Cosmetic; see item 8.

**Verdict:** agree.

---

### Problem 25: $p_*$ is injective, and sheets = index

**(i) Action items applied.**
- B1 (block): applied. "$p_n(z)=z^n$ is a covering space of $S^1$ (Hatcher \S1.3). $k\mapsto[\omega_k]$ is an isomorphism $\Z\to\pione(S^1,1)$, i.e.\ $[\omega_k]=[\omega]^k$ (Problem 12)."
- B1 (solution): applied. "So $H=\{[\omega_k]:n\mid k\}$, which is $n\Z$ under the isomorphism $k\mapsto[\omega_k]$, of index $n$".

**(ii) Errors.** None.
- (a): the lifted homotopy is a homotopy of loops ending at a constant path.
- (b): both directions, with uniqueness.
- (c): the two-part well-definedness.
- (d): $H[g_1]=H[g_2]\iff[g_1][g_2]^{-1}\in H$ is correct for right cosets.
- (e): the lift, its endpoint and the index are correct.

**(iii) Facts not in the block.**
- (d) ends with "the number of sheets (constant since $X$ is connected)". This relies on local constancy of $|p^{-1}(x)|$ (Hatcher §1.3: "As x varies over X this number is locally constant").
- "Number of sheets" is not defined in the block either. This was a minor item in report B that was not converted into an action item. See item 5.

**Verdict:** agree.

---

### Problem 29: The torus double-covers the Klein bottle

**(i) Action items applied.**
- B2: applied. "Since $g_{m,n}(0,0)=(m,n)$, the label $(m,n)$ is determined by the map, so $g_{m,n}\mapsto n\bmod 2$ is a well-defined surjective homomorphism".
- B10: applied. "Quotient property (full: Problem 14)" is in the block.
- B12: applied. "(Prop.~1.39, since $\R^2$ is simply connected)".

**(ii) Errors.** None. I rechecked:
- the composition law and the inverse;
- the non-abelian witness: $g_{1,0}g_{0,1}=g_{1,1}$ but $g_{0,1}g_{1,0}=g_{-1,1}$;
- $(\ast)$ with radius $\frac12$;
- both well-definedness checks in (d);
- $(\ast)$ for $G/H$ via $h^{-1}g(U)\cap U\neq\varnothing$;
- the orbit-space identification;
- the fibre size 2.

The new Rigour-note citation is correct. For a non-normal $H'\le G$, $p_*\pione(\R^2/H')$ corresponds to $H'$ under $\pione(\R^2/G)\cong G$ because $\R^2$ is simply connected. Prop. 1.39 is not in P29's block (it is in P30's), which is acceptable for a Rigour note.

**(iii) Facts not in the block.**
- (c) says "$\R^2$ is path-connected, locally path-connected and simply-connected (convex)".
- Prop. 1.40(c) needs all three, and the block gives none of them, not even "convex sets have $\pione=0$", which other blocks list explicitly. See item 4.

**Verdict:** agree.

---

## ACTION ITEMS (ranked)

No mathematical errors remain. Items 1–5 are missing load-bearing facts in the blocks. Items 6–7 are imprecise remarks. Items 8–10 are cosmetic. Each "old" string below occurs exactly once in its file (checked with `grep -cF`).

1. **P12 block, `problems-11-20.tex`.** φ\_\* being a homomorphism is used in the last sentence of (e).
   - Old: `Every homomorphism $\Z\to\Z$ is $m\mapsto km$ with $k$ the image of $1$.`
   - New: `Every homomorphism $\Z\to\Z$ is $m\mapsto km$ with $k$ the image of $1$. For a map $\varphi:(S^1,x_0)\to(S^1,x_0)$, $\varphi_*[f]=[\varphi f]$ is a homomorphism (full: Problem 7).`

2. **P15 block, `problems-11-20.tex`.** Thm 1.7 is used in (d).
   - Old: `Functoriality; homeomorphisms induce isomorphisms (Problem 7(c)).`
   - New: `Functoriality; homeomorphisms induce isomorphisms (Problem 7(c)). Thm 1.7 (full: Problem 8).`

3. **P14 block, `problems-11-20.tex`.** This closes the basepoint gap in (d)(⇒).
   - Old: `\emph{Simply-connected}: nonempty, path-connected, with trivial $\pione$.`
   - New: `\emph{Simply-connected}: nonempty, path-connected, with $\pione(X,x)=0$ for every $x\in X$ (for path-connected $X$ one basepoint suffices, by Prop.~1.5).`

4. **P29 block, `problems-21-30.tex`.** These are the hypotheses of Prop. 1.40(c) used in (c).
   - Old: `\item Prop.~1.40 (full: Problem 28); Prop.~1.32 (full: Problem 25). Quotient property (full: Problem 14).`
   - New: `\item Prop.~1.40 (full: Problem 28); Prop.~1.32 (full: Problem 25). Quotient property (full: Problem 14). $\R^2$ is path-connected, locally path-connected and, being convex, has $\pione=0$ (Hatcher Ex.~1.4).`

5. **P25 block, `problems-21-30.tex`.** "Number of sheets" and its constancy are used in (d).
   - Old: `Right cosets $H[g]$; the \emph{index} is their number.`
   - New: `Right cosets $H[g]$; the \emph{index} is their number. The \emph{number of sheets} over $x$ is $|p^{-1}(x)|$; it is locally constant in $x$, hence constant if $X$ is connected (Hatcher \S1.3).`

6. **P15 Remark, `sol-11-20.tex`.** The current sentence attributes the injectivity half to surjectivity.
   - Old: `This is the surjectivity part of Prop.~1.26(a),(b): cells of dimension $\ge3$ change nothing, 2-cells can only add relations.`
   - New: `This is the surjectivity part of Prop.~1.26(a),(b): attaching cells of dimension $\ge2$ creates no new generators. Prop.~1.26 also computes the kernel: 2-cells add exactly the attaching relations, cells of dimension $\ge3$ add none.`

7. **P14 Remark, `sol-11-20.tex`.** $Y$ is undefined, and $X$ clashes with the problem's $X$.
   - Old: `(B) is the form used for cell complexes: a loop in $X$ becomes trivial in $\pione(Y)$ iff it lies in the normal subgroup generated by the attaching loops (Prop.~1.26(a)).`
   - New: `(B) is the form used for cell complexes: if $Y$ is obtained from a path-connected $Z$ by attaching 2-cells, a loop in $Z$ becomes trivial in $\pione(Y)$ iff it lies in the normal subgroup generated by the attaching loops (Prop.~1.26(a)).`

8. **P21, cosmetic.** Two edits.
   - `sol-21-30.tex`:
     - Old: `so the groups presented in (a) are isomorphic, hence an isomorphism of abelianizations (apply`
     - New: `so the groups presented in (a) are isomorphic, hence so are their abelianizations (apply`
   - `problems-21-30.tex`, Use line:
     - Old: `(b): Prop.~1.18, abelianization is functorial on isomorphisms, rank.`
     - New: `(b): Prop.~1.18, Prop.~1.5, abelianization is functorial on isomorphisms, rank.`

9. **P16 solution (e), `sol-11-20.tex`, optional.** The parenthetical uses an infinite version of (d) that the sheet does not prove.
   - Old: `(An infinite basis $A$ would give abelianization $\bigoplus_A\Z$`
   - New: `(Not needed for the statement: the same argument with infinitely many factors shows that an infinite basis $A$ gives abelianization $\bigoplus_A\Z$`

10. **P21 Remark, `sol-21-30.tex`, optional.** Problem 16(e) already distinguishes free groups by abelianizing.
    - Old: `this is the first place where ``abelianize to distinguish'' is essential.`
    - New: `this is the first topological application of ``abelianize to distinguish'' (Problem 16(e) is the algebraic one).`
