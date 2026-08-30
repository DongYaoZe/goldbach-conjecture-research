# G340 TRACE — second exact / iterative logarithmic lift

Session: `s_a82f4fd1de71218365fb6b35`  
Durable child: `goldbach-g340-260830`  
Task: test a second exact convolution/log lift in the Route125 large-`M` / short-`f` exterior, with fixed adversarial even target `N`, preserving signs until a legal theorem takes absolute values.

## 0. Scope and source provenance

No sibling `RESULT.md` or `TRACE.md` was read.  The task did not designate G340 as an independent duplicate, but the derivation below was made directly from the task, parent synthesis files, and primary theorem sources.

Read project sources (SHA-256):

- `00_RESEARCH_PROTOCOL.md` — `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.
- `tasks/G340.md` — `ED81504A7DAE1EFE8C242E82D285FEBBFCDC842495B74C6351E623F22A00973D`.
- Route097 — `D89A9B65A7F34300E2E72EC0B47D1223D9246E8C5581CE3CB955A2FA14477261`.
- Route111 — `FD13A3E30755E0222C2B477323A76A60B358BCEDA04FF275AE018334FA1E85EA`.
- Route125 — `353B9BB5DB297026A632DF367FC4C7D6C4829AC9A7F8602CA799938E681BA085`.
- Route128 — `5D3710EB983071CAB6B1311675622E895C71DFC4773FC19405957738D8985918`.
- Route135 — `024CD34B8D0C0BFFA2161C9D5B1D18CC1AE04AE22444FE38C212A4CFDD38C153`.
- Route136 — `0579F15EA07F8C6AF1BA8FA8795E763C97BAA0D95D02F37F04F6FFFAF19A501C`.
- Route138 — `500F1C78AFE7E50B626CF43364F5996CAC2C0DA1D51BDCA1CAB81542D2D91842`.
- Route096 — `9D0C1A824AC1671C05D500B6622066CAFC3E24A21CF3C1082B59D38B8EF7DADF`.
- Route117 — `0327A2BA1C239A9C366B7A7AC6196FEF4E1876C20FAAA404DF8A2D26930DD3BA`.
- Route118 — `39D2753D51674A508FDF45CC87417FDA1809D127184A74589E9663020730401F`.
- Route127 — `82F91B3CD33BB7124FFC5DD26D953FA45B71B61FCE7AF0D5E12D474DB5C8AC0F`.

Primary theorem sources read directly:

- James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, cached arXiv source `literature/maynard_2006.08250_source.tar`, SHA-256 `C7AD67993081A9901AE8C7A6C2D6641AFAB3B3E645BB1DBF2CDFCB73F0550AF0`.  Exact source items used: Definition `eq:SiegelWalfisz`, Propositions `prpstn:MainProp`, `prpstn:SecondProp`, `prpstn:Zhang`, and `prpstn:Triple` in `Uniform.tex`.
- Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, cached source `literature/bettin_chandee_1502.00769_source`, SHA-256 `2755E3FDBF4F5E12E5EC1763FB3FCFFF2BFC5D5874657E8A105FCE8BC49CBB22`.  Exact theorem read: Theorem `thm:boundTri` and its smooth phase-perturbation remark.
- Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, SHA-256 `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`.  Exact theorem used for the negative post-Poisson audit: Theorem `BCimprovement` (source lines 119–124).

The withdrawn Dong–Robles–Zeindler arXiv:2601.00292 v1 was not used.

## 1. Starting point: Route125

Put

\[
\kappa=\mu*\mu.
\]

A Route125 lifted smooth box is

\[
\mathcal S
=-\sum_{ab+mf=N}\mu(a)\kappa(m)
 \frac{\log b\,\log f}{\log(mf)}W(a,b,m,f),
\tag{1.1}
\]

with `mf>1`; in the live exterior one has `m~M`, `f~F`, `MF\asymp N`, `A\asymp N^{1/2}`, and `M\ge N^{10/19+o(1)}`.  Route128/135 already closes the Poisson zero mode and all nonzero frequencies inside the strict Bettin–Chandee polygon.  G340 therefore does not reopen the zero mode.

Write exponents

\[
A=X^\alpha,\qquad M=X^\beta,\qquad F=X^{1-\beta},
\tag{1.2}
\]

where `X` is the size of the product/additive-share box and is comparable to the fixed Goldbach target `N` in the central/macroscopic geometry.

## 2. Exact logarithmic derivative identities

Let

\[
c_r:=\mu^{*r},\qquad L(n):=\log n,\qquad (Dg)(n):=g(n)\log n.
\]

The convolution derivative obeys `D(f*g)=Df*g+f*Dg`.  Since

\[
\mu*\Lambda=-\mu L,\qquad \Lambda=\mu*L,
\]

one gets, for every integer `r>=1`,

\[
\boxed{Dc_r=-r(c_r*\Lambda)=-r(c_{r+1}*L).}
\tag{2.1}
\]

Consequently, for `n>1`,

\[
\boxed{
c_r(n)=-\frac r{\log n}\sum_{uv=n}c_{r+1}(u)\log v
=-\frac r{\log n}\sum_{uv=n}c_r(u)\Lambda(v).
}
\tag{2.2}
\]

For `r=2` this is the desired second Route125 lift:

\[
\boxed{
\kappa(m)=-\frac2{\log m}\sum_{rs=m}c_3(r)\log s.
}
\tag{2.3}
\]

It also has the prime/prime-power version

\[
\boxed{
\kappa(m)=-\frac2{\log m}\sum_{rs=m}\kappa(r)\Lambda(s).
}
\tag{2.4}
\]

The logarithmic version (2.3) is preferable here because its new `s` coefficient is smooth rather than prime-weighted; Maynard treats both only through a Siegel–Walfisz hypothesis, so (2.4) yields no better exponent polygon but introduces extra prime-main-term bookkeeping.

### 2.1 Exact second derivative identity

Differentiating (2.1) once more gives

\[
\boxed{
D^2c_r=r(r+1)(c_{r+2}*L*L)-r(c_{r+1}*L^2),
}
\tag{2.5}
\]

where `L^2(n)=(log n)^2` pointwise.  In particular

\[
\boxed{
\kappa(n)(\log n)^2=6(c_4*L*L)(n)-2(c_3*L^2)(n).
}
\tag{2.6}
\]

This is an exact warning against the naive idea that a second derivative creates two smooth variables with no price: the two-log term comes with a lower-dimensional correction term.  Sequential lifts have the analogous endpoint face when the residual factor reaches `1` and `log 1=0` prevents another division by its logarithm.

## 3. Second lift of the Route125 `kappa(m)` factor

Substituting (2.3) into (1.1), with `m=rs`, gives exactly

\[
\boxed{
\mathcal S
=2\sum_{ab+rsf=N}
\mu(a)c_3(r)
\frac{\log b\,\log s\,\log f}
     {\log(rs)\,\log(rsf)}
W(a,b,rs,f).
}
\tag{3.1}
\]

The sign is `+2`: the minus in Route125 and the minus in (2.3) cancel.  No absolute value has been taken.  The residual arithmetic sign is `mu(a)c_3(r)` and remains intact until a theorem is invoked.

### 3.1 Endpoints

- `m=rs=1` is excluded by the live large-`M` box and is in any event the only place where `1/log(rs)` is singular.
- `s=1` contributes zero because `log s=0`.
- The `r=1` face does **not** vanish and will be important below.
- `f=1` and `b=1` are killed by `log f` and `log b`, respectively.
- On the reduced layer `(a,N)=1`, every solution to (3.1) has `(rsf,a)=1`, so the product residue is primitive.  Nonreduced `(a,N)>1` layers are retained as a separate arithmetic layer; no theorem below silently removes them.

### 3.2 Exact denominator separation

For positive integers `rs>1` and `rsf>1`,

\[
\frac1{\log(rs)}=\int_0^\infty (rs)^{-u}\,du,
\qquad
\frac1{\log(rsf)}=\int_0^\infty (rsf)^{-v}\,dv.
\tag{3.2}
\]

Thus both denominators admit an exact factorization into an `r` weight, an `s` weight and an `f` weight.  Smooth product cutoffs such as `W_M(rs)` are separated by ordinary Mellin inversion; their Mellin transforms have rapid decay.  For theorem application the `(u,v)` and Mellin integrals may be truncated with arbitrary-log error, because `(rs)^{-u}` and `(rsf)^{-v}` give exponential decay in the rescaled variables `u log X`, `v log X`.  The full identities (3.1)–(3.2), before such truncation, are exact.

The remaining fixed-share quotient weight in `b=(N-rsf)/a` is the same type of smooth/log quotient weight already handled by the hostile-certified Route097 tensor/partial-summation attachment.  No new nonsmooth quotient arithmetic is introduced by opening `kappa(m)`.

## 4. The genuinely new theorem-facing variable

Take one smooth dyadic split

\[
r\asymp R=X^\eta,\qquad
s\asymp S=X^\sigma,\qquad
\eta+\sigma=\beta,
\tag{4.1}
\]

and keep

\[
f\asymp F=X^{1-\beta}.
\]

Set

\[
t=sf,\qquad T=SF=X^\gamma,\qquad
\boxed{\gamma=1-\eta.}
\tag{4.2}
\]

After (3.2), Mellin separation and harmless normalization by powers of `log X`, the `t` coefficient has the form

\[
\beta_t=\sum_{sf=t}w_S(s)w_F(f),
\tag{4.3}
\]

where `w_S,w_F` are bounded smooth dyadic weights, possibly carrying `log` factors and the separated real/imaginary Mellin twists.  Therefore `|beta_t|\ll \tau(t) L^{O(1)}` before normalization and is divisor-bounded after normalizing the explicit log powers.  The `r` coefficient is `c_3(r)` times a bounded smooth twist, hence `|c_3(r)|<=tau_3(r)`.

The equation is now

\[
\boxed{ab+rt=N.}
\tag{4.4}
\]

This is the point where the second lift differs from a mere relabeling: `t=sf` is one legal product variable of adjustable exponent `gamma=1-eta`, while the residual signed variable has exponent `eta`, independent of the original `beta` as long as `sigma=beta-eta>0`.

## 5. Elementary Siegel–Walfisz lemma for the new `t=sf` coefficient

Maynard’s Definition `eq:SiegelWalfisz` requires, for every `d,q>=1`, every `(a,q)=1`, and every fixed `A_0>1`,

\[
\sum_{\substack{t\sim T\\t\equiv a\pmod q\\(t,d)=1}}\beta_t
-\frac1{\phi(q)}
\sum_{\substack{t\sim T\\(t,dq)=1}}\beta_t
\ll_{A_0}\frac{T\tau(d)^{O(1)}}{(\log T)^{A_0}}.
\tag{5.1}
\]

For (4.3), fix `f`.  The reduced residue condition forces `(f,q)=1`, and then

\[
s\equiv a\bar f\pmod q.
\]

Expand `(s,d)=1` by Möbius inversion over `e|d`.  Terms with `(e,q)>1` vanish on both the reduced progression and the corresponding coprime main term.  For `(e,q)=1`, smooth counting in the unique progression modulo `eq` gives

\[
\sum_{\substack{s\sim S\\s\equiv a\bar f\,(q)\\e\mid s}}w_S(s)
-\frac1{\phi(q)}
\sum_{\substack{s\sim S\\(s,q)=1\\e\mid s}}w_S(s)
=O(L^{C}),
\tag{5.2}
\]

uniformly in `q,e,f`; the separated Mellin twists only change `C` by an integrable polynomial factor.  Summing over `e|d` and `f` gives

\[
O(F\tau(d)L^C)=O\left(\frac{T}{S}\tau(d)L^C\right).
\tag{5.3}
\]

Hence whenever

\[
\boxed{S\ge X^{\sigma_0}}
\tag{5.4}
\]

for a fixed `sigma_0>0`, (5.3) is smaller than the right side of (5.1) for every prescribed fixed `A_0` once `X` is large.  Thus the newly manufactured `t` coefficient is genuinely Siegel–Walfisz by an elementary proof; no prime theorem is being smuggled in here.

This proof is also why the new dimension is useful only in fixed-positive-power `s` cells.  The limiting `sigma=0` face is not claimed to satisfy (5.4) by this argument.

## 6. Maynard Zhang-type attachment and exponent ledger

Use Maynard Proposition `prpstn:Zhang` directly from the primary source.  In its notation:

- theorem scale: `x\asymp X`;
- SW variable: `n=t\asymp X^gamma`;
- arbitrary divisor-bounded variable: `m=r\asymp X^eta`;
- product: `rt\asymp X`;
- modulus: `a=q_1q_2\asymp X^alpha` on the reduced squarefree ordered-factorable anatomy;
- `Q_1=X^rho`, `Q_2=X^{alpha-rho}`;
- `delta=alpha-1/2`;
- fixed Goldbach residue `N mod a`: legal because the proposition takes suprema over primitive residues.

The exact source hypotheses are

\[
Q_1^7Q_2^{12}<X^{4-10\varepsilon},
\qquad
X^{2\delta+\varepsilon}Q_1<T<\frac{X^{1-\varepsilon}}{Q_1}.
\tag{6.1}
\]

In exponent form:

\[
12\alpha-5\rho<4-10\varepsilon,
\tag{6.2}
\]
\[
2\alpha-1+\varepsilon+\rho<\gamma<1-\varepsilon-\rho.
\tag{6.3}
\]

Eliminating `rho` gives exactly

\[
\boxed{22\alpha-5\gamma<9-15\varepsilon,}
\qquad
\boxed{12\alpha+5\gamma<9-15\varepsilon.}
\tag{6.4}
\]

Using `gamma=1-eta`, this is

\[
\boxed{
\frac{12\alpha-4}{5}+3\varepsilon
<\eta<
\frac{14-22\alpha}{5}-3\varepsilon.
}
\tag{6.5}
\]

The interval is nonempty exactly when `alpha<9/17` with fixed margin.  At the important Route125 slice `alpha=1/2`,

\[
\boxed{\frac25+3\varepsilon<\eta<\frac35-3\varepsilon.}
\tag{6.6}
\]

The original exponent `beta` is now constrained only by

\[
\eta<\beta<1,
\tag{6.7}
\]

with a fixed positive gap `sigma=beta-eta` so that the elementary SW proof applies.

### 6.1 Why this is a genuine gain over the first lift

Route138, before the second split, feeds `f` itself to Maynard.  Its SW exponent is `gamma=1-beta`, equivalent to setting the residual exponent `eta=beta`; at `alpha=1/2` this gives only

\[
2/5<\beta<3/5.
\]

After the second lift, `eta` can remain in the good band (6.6) even if `beta>3/5`, because the excess `beta-eta` is transferred into the new smooth factor `s` and hence into `t=sf`.

### 6.2 Exact rational witness beyond Route138

Take

\[
\alpha=\frac12,\qquad
\beta=\frac23,\qquad
\eta=\frac12,\qquad
\sigma=\frac16,\qquad
\gamma=\frac12.
\tag{6.8}
\]

Thus

\[
A=X^{1/2},\quad M=X^{2/3},\quad F=X^{1/3},\quad
R=X^{1/2},\quad S=X^{1/6},\quad T=SF=X^{1/2}.
\]

Choose

\[
\rho=\frac9{20},\qquad Q_2=X^{1/20},\qquad \varepsilon=\frac1{100}.
\]

Then

\[
7\rho+12(1/2-\rho)=\frac{15}{4}<\frac{39}{10}=4-10\varepsilon
\]

with margin `3/20`, and

\[
\rho+\varepsilon=\frac{23}{50}<\frac12<\frac{27}{50}=1-\varepsilon-\rho
\]

with margin `1/25` on each side.  This cell has

\[
\beta=2/3>3/5>10/19,
\]

so it lies strictly beyond both the Route125 BC wall and Route138’s first-lift Maynard endpoint.

**Classification:** on the reduced ordered-factorable modulus anatomy, the **centered product-progression discrepancy** of this second-lift cell is `O_A(X log^{-A}X)` after requesting enough spare log powers for dyadic/Mellin/partial-summation families.  This is a real new partial theorem-facing region.

## 7. Family-count and principal-term ledger

The positive statement is deliberately not a whole-box deletion.

- Opening `m=rs` and applying a dyadic partition costs at most `log^{O(1)}X` boxes.
- The exact denominator integrals (3.2) and Mellin separation have integrable/exponentially decaying tails; fixed log-power losses are absorbed by increasing Maynard’s requested `A`.
- The `q_1,q_2` family is already summed in Maynard’s L1 theorem.  There is no polynomial restoration factor after the theorem.
- The fixed-target residue is not averaged over `N`; it is covered by Maynard’s residue supremum.
- The theorem is applied only on `(a,N)=1` and on the selected reduced factorable `a=q_1q_2` anatomy.  Nonreduced layers and nonfactorable moduli remain explicit remainders.
- Most importantly, Maynard estimates the **centered discrepancy**.  Its principal `1/phi(a)` term is retained with its sign.  It may not be deleted sectorwise.  Only after all second-lift cells and modulus anatomies are recombined can one identify the complete principal/zero contribution with the already hostile-certified Route125 whole-box zero-mode bookkeeping.  G340 does not claim that anatomy completion.

## 8. Exact recombination and the unavoidable bad remainder

Let `chi_G(r,s)` select any union of the good dyadic cells satisfying (5.4), (6.5), and the chosen modulus anatomy.  Define

\[
\kappa_G(m)
:=-\frac2{\log m}
\sum_{rs=m}c_3(r)\log s\,\chi_G(r,s),
\tag{8.1}
\]

and

\[
\kappa_B:=\kappa-\kappa_G.
\tag{8.2}
\]

The exact global recombination is

\[
\boxed{
\sum_{rs=m}c_3(r)\log s=-\frac12\kappa(m)\log m.
}
\tag{8.3}
\]

Therefore good plus bad cells reproduce the original Route125 coefficient exactly.  No estimate for the good part makes the bad part small automatically.

### 8.1 Concrete prime-`m` negative certificate

If `m=p` is prime, the divisor pairs are `(r,s)=(1,p)` and `(p,1)`.  The second pair is killed by `log1=0`, so

\[
\sum_{rs=p}c_3(r)\log s=\log p,
\qquad
\kappa(p)=-2.
\tag{8.4}
\]

The only surviving split has residual exponent `eta=0`, outside the Maynard band (6.6).  Thus every good selector based on a fixed positive residual band has

\[
\kappa_G(p)=0,\qquad \kappa_B(p)=\kappa(p)=-2.
\tag{8.5}
\]

This is an exact, non-asymptotic certificate that the second lift does **not** delete the whole large-`M` coefficient.  Prime/rough `m` values and more generally integers with no divisor in the good residual band remain in the hard remainder.

## 9. Lifting the outer `mu(a)` instead

The analogous exact identity is

\[
\mu(a)=-\frac1{\log a}\sum_{uv=a}\kappa(u)\log v.
\tag{9.1}
\]

Substitution into (1.1) yields

\[
\boxed{
\mathcal S
=\sum_{uvb+mf=N}\kappa(u)\kappa(m)
\frac{\log v\,\log b\,\log f}
{\log(uv)\,\log(mf)}W.
}
\tag{9.2}
\]

This superficially seems to lower the modulus from `a=uv` to `u` if one groups `x=vb` and writes `ux+mf=N`.  That is not a legal theorem reduction.  From the original equation one also has

\[
\frac{N-mf}{u}\equiv0\pmod v,
\tag{9.3}
\]

so the missing `v` congruence is exactly the arithmetic condition hidden inside the quotient coefficient `x=vb`.  That coefficient is a divisor-localized convolution, not the smooth quotient weight used in Route097/138.  Dropping (9.3) changes the sum; retaining it restores the full modulus `uv` (or an equivalent hard quotient coefficient).

The prime-modulus face makes the same point sharply: if `a=p` is prime, the only nonzero log-lift pair is `(u,v)=(1,p)`.  Thus any attempted gain requiring a medium positive-power `u` misses the prime/nonfactorable modulus anatomy exactly.

**Conclusion for outer lift:** exact and useful as a decomposition, but no new theorem-facing averaging dimension was found with the currently audited AP/reciprocal inputs.

## 10. Post-Poisson fixed-factor audit: Wright does not monetize the new factor

A possible objection is to keep the new factor until after Poisson and use Wright’s Theorem `BCimprovement`, whose denominator has a fixed factor `R`.  I checked both exact orientations and restored the outer fixed-factor family before comparing with the `X^1` target.

### 10.1 Split `kappa(m)` and use reciprocity

After Poisson in `f`, the phase is schematically

\[
e\!\left(Nh\frac{\overline{rs}}a\right).
\]

Reciprocity converts it, up to Wright’s allowed smooth perturbation, to a phase with inverse variable `a` and denominator `sr`.  For a fixed `r=X^eta`, map Wright’s variables as

\[
M_W=X^\alpha\;(a),\quad
N_W=X^{\beta-\eta}\;(s),\quad
A_W=X^{\alpha+\beta-1}\;(h),\quad
R_W=X^\eta\;(r).
\]

The Poisson prefactor is `F/A=X^{1-beta-alpha}`.  Wright applies separately for each exact `r`, so restoring the `r` family costs `X^{eta+o(1)}`.  The theorem’s explicit `R^{1/4}` and phase-size factor contribute another net `X^{eta/2}` at the base level.  After all L2 norms, Poisson prefactor and family restoration, the five source terms have exponents

\[
\begin{aligned}
E_1&=\alpha+\frac78\beta+\frac58\eta,\\
E_2&=\frac34\alpha+\frac98\beta+\frac12\eta,\\
E_3&=\frac{21}{20}\alpha+\frac45\beta+\frac12\eta+\frac1{20},\\
E_4&=\frac{13}{20}\alpha+\beta+\frac7{20}\eta+\frac3{20},\\
E_5&=\frac12\alpha+\frac{11}{8}\beta+\frac18\eta.
\end{aligned}
\tag{10.1}
\]

Every coefficient of `eta` is positive.  Thus the fixed factor only worsens this fully restored bound; the best case is the degenerate `eta=0` limit.  At `alpha=1/2`, `beta=10/19`, the largest source exponent is already `761/760>1`; at the new witness `beta=2/3` it is `7/6`.  Wright’s additional hypothesis `M_W\ll N_W^2` only restricts the region further.

### 10.2 Split the outer `mu(a)`

If `a=uv` and one Poissons before hiding the `v` congruence, then for fixed `u=X^zeta` Wright maps as

\[
M_W=X^\beta\;(m),\quad
N_W=X^{\alpha-\zeta}\;(v),\quad
A_W=X^{\alpha+\beta-1}\;(h),\quad
R_W=X^\zeta\;(u).
\]

Restoring the exact `u` family gives

\[
\begin{aligned}
E_1&=\frac78\alpha+\beta+\frac58\zeta,\\
E_2&=\frac98\alpha+\frac34\beta+\frac12\zeta,\\
E_3&=\frac45\alpha+\frac{21}{20}\beta+\frac12\zeta+\frac1{20},\\
E_4&=\alpha+\frac{13}{20}\beta+\frac7{20}\zeta+\frac3{20},\\
E_5&=\frac{11}{8}\alpha+\frac12\beta+\frac18\zeta.
\end{aligned}
\tag{10.2}
\]

Again every new-factor coefficient is positive.  No post-Poisson exponent gain is obtained from Wright after the required family restoration.

These are theorem-facing negative ledgers, not statements that no future varying-`R` theorem could help.  A theorem averaging the fixed factor jointly before taking absolute values would be genuinely new.

## 11. Finite/exact checker

Created `outputs/G340/check_iterative_lift.py`.  It computes Möbius and convolution powers exactly, treats distinct `log p` as algebraically independent formal symbols, and checks for every `n<=400`:

1. `D c_r=-r(c_{r+1}*L)=-r(c_r*Lambda)` for `r=1,2,3`;
2. the exact second derivative identity (2.5);
3. the Route125 recombination identity (8.3);
4. the exact rational witness (6.8) with `rho=9/20`, `epsilon=1/100`.

The first two executions found only checker-normalization issues where one dictionary retained an explicit zero monomial while the other omitted it; after deleting zero coefficients the final run was

```text
PASS exact formal convolution/log identities for n<= 400
PASS second-lift exponent witness: alpha=1/2, beta=2/3, eta=1/2, sigma=1/6, gamma=1/2, q1=9/20, q2=1/20, eps=1/100
```

This is finite verification of the symbolic identities/check arithmetic; the general identities are proved algebraically above.

## 12. Final classification

### Proved internally

- convolution/log identities (2.1)–(2.6);
- exact second Route125 lift (3.1), denominator separation (3.2), endpoints and recombination (8.3);
- elementary SW property of the manufactured `t=sf` coefficient for fixed-positive-power `S`;
- exact Maynard exponent translation (6.2)–(6.6), conditional only on the cited literature theorem itself;
- explicit witness beyond `beta=3/5`;
- prime-`m` bad-face certificate (8.4)–(8.5);
- outer-`mu` hidden-congruence obstruction (9.3);
- Wright exponent ledgers (10.1)–(10.2).

### Literature-dependent

- Maynard `prpstn:Zhang` supplies the arbitrary-log centered discrepancy estimate on the reduced ordered-factorable modulus anatomy.
- Bettin–Chandee / Route125 supplies the already-certified original off-zero polygon being compared against.
- Wright `BCimprovement` is used only for the negative post-Poisson audit.

### Still open

- nonfactorable and nonreduced modulus anatomy outside the positive Maynard subsector;
- principal-term recombination if one estimates only a subset of second-lift cells;
- second-lift bad cells, including the exact prime-`m` face and integers without a residual divisor in the Maynard band;
- the full Route125 large-`M`/short-`f` exterior and therefore binary Goldbach.

**Net result:** the second `kappa(m)` log lift is not merely a tautological refinement: it creates a genuine new SW averaging dimension and a nonempty centered-discrepancy gain beyond Route138.  But exact recombination and explicit endpoint faces show that iterative lifting alone does not close the hard coefficient or the Goldbach problem.
