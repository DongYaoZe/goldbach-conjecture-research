# G259 TRACE — Vaughan identity attack A

Date: 2026-08-30
Role: research / independent exploration child
Durable child: `goldbach-g259-260830`
Logical session: `s_63241cb15e3ea689495190bf`

## Independence / scope

Read independently:

- `00_RESEARCH_PROTOCOL.md`.
- task packet `tasks/G259.md`.
- parent Routes 111, 116, 117, 118, 120, 121, 122.
- Murty–Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111–123, especially Proposition 3 on printed p.115.
- Fouvry–Radziwiłł, *Level of distribution of unbalanced convolutions*, arXiv:1811.08672 source, especially Corollary 1.1 (`cor:Main`, `eq:dispmain`) and Theorem 1.1 (`Generalresult`).

Did **not** read G260 RESULT/TRACE.

All writes are under `outputs/G259/`.

---

## 1. Starting point

Use Route118 as an already-certified parent reduction. Put

\[
R=\exp((\log\log(3N))^3),\qquad
\nu_R=c_R*\mu,
\]

and for every fixed desired logarithmic saving exponent `J`, truncate the selector coefficient at

\[
Q=Q_J=\exp(O_J((\log\log N)^4))=N^{o(1)}
\]

so that

\[
\mathcal P_R(N)
 =\sum_{q\le Q} c_R(q)S_q(N)+O_J(N(\log N)^{-J}),
\]

where

\[
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm).
\]

On the surviving q-support, `q=1` or `R<q<=Q`; there is no support in `2<=q<=R`. Parent coefficient budgets used below are

\[
\sum_q\frac{|c_R(q)|}{q}\ll(\log R)^2,
\qquad
\sum_q\frac{|c_R(q)|\tau(q)}q\ll(\log R)^4.
\]

The target is `o(N/log N)`, preferably arbitrary-log error for the pieces that can be removed.

---

## 2. Exact Vaughan identity used

For cutoffs `U,V>=1`, define

\[
\mu_{\le U}(n)=\mu(n)1_{n\le U},\qquad
\Lambda_{\le V}(n)=\Lambda(n)1_{n\le V}.
\]

The following identity is proved directly from convolution algebra, not imported:

\[
\boxed{
\Lambda
=\mu_{\le U}*\log
-\mu_{\le U}*\Lambda_{\le V}*1
+\Lambda_{\le V}
+\mu_{>U}*\Lambda_{>V}*1.
}
\tag{T2.1}
\]

Proof: `Lambda=mu*log=mu*(Lambda*1)`. Split `mu=mu_{<=U}+mu_{>U}` and `Lambda=Lambda_{<=V}+Lambda_{>V}` in the `mu_{>U}*(Lambda*1)` part; then

\[
\mu_{>U}*\Lambda_{\le V}*1
=(\mu-\mu_{\le U})*\Lambda_{\le V}*1
=\Lambda_{\le V}-\mu_{\le U}*\Lambda_{\le V}*1,
\]

because `mu*1=epsilon`.

Applying (T2.1) at `n=N-qm` gives exactly

\[
S_q=A_q+B_q+C_q+D_q,
\tag{T2.2}
\]

with

\[
A_q=\sum_{d\le U}\mu(d)
\sum_{dk+qm=N}\mu(m)\log k,
\tag{T2.3}
\]

\[
B_q=-\sum_{d\le U}\mu(d)
\sum_{\ell\le V}\Lambda(\ell)
\sum_{d\ell r+qm=N}\mu(m),
\tag{T2.4}
\]

\[
C_q=\sum_{m<N/q}\mu(m)\Lambda(N-qm)1_{N-qm\le V},
\tag{T2.5}
\]

and

\[
D_q=\sum_{d>U}\mu(d)
\sum_{\ell>V}\Lambda(\ell)
\sum_{d\ell r+qm=N}\mu(m).
\tag{T2.6}
\]

No absolute value/Cauchy has been used in deriving this decomposition.

---

## 3. Primary-source check: maximal Möbius BV

Murty–Vatwani, printed p.115, Proposition 3 (they attribute it to Siebert–Wolke Corollary 1) states:

for every `A>0` there exists `B=B(A)>0` such that

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv a\ (q)}\mu(n)\right|
\ll_A \frac{x}{(\log x)^A}.
\tag{T3.1}
\]

Audit points:

- maximum is over **all** residue classes `a mod q`, not only reduced classes;
- maximum is over all endpoints `y<=x`;
- modulus range is square-root divided by a log power;
- `B` depends only on requested `A`;
- this is therefore legal for the N-dependent and possibly nonprimitive residue classes below.

---

## 4. Symmetric parameter choice

Let `L=log N` and

\[
X_*=N/Q.
\]

Request Proposition 3 with a much stronger exponent than ultimately needed, and let `B_0` be the resulting modulus log-loss. Put

\[
H=X_*^{1/2}L^{-B_0-3},
\qquad
U=V=H^{1/2}.
\tag{T4.1}
\]

Since `Q=N^{o(1)}`,

\[
U=V=N^{1/4-o(1)},\qquad UV=H=N^{1/2-o(1)}.
\tag{T4.2}
\]

For every `q<=Q`, `X_q=N/q>=X_*` and, for N large,

\[
H\le X_q^{1/2}(\log X_q)^{-B_0}.
\tag{T4.3}
\]

Thus both Type-I modulus families below fit inside the maximal Möbius-BV range.

This symmetric choice is the main structural gain of the Vaughan split: it maximizes the minimum of the two eventual Type-II factor lengths under the constraint `UV <= square-root BV level`.

---

## 5. Type I-A: exact actual modulus and BV deletion

Fix `(q,d)` in (T2.3), write

\[
g=(d,q),\qquad a=d/g.
\]

If `g` does not divide `N`, there are no solutions. Otherwise, after dividing by `g`, the variable `m` lies in one residue class modulo `a`. As `m` moves in that class, the weight

\[
\log k=\log\frac{N-qm}{d}
\]

is monotone with endpoint size and total variation `O(L)`. Abel summation gives

\[
\left|\sum_{dk+qm=N}\mu(m)\log k\right|
\ll L\max_{Y\le X_q}
\left|\sum_{m\le Y\atop m\equiv r\ (a)}\mu(m)\right|.
\tag{T5.1}
\]

For fixed `q` and actual modulus `a`, possible `d=ag` arise from `g|q`, so the multiplicity is at most `tau(q)`. Since `a<=d<=U<=H`, Proposition 3 gives, for arbitrarily large fixed `K`,

\[
|A_q|\ll_K L\tau(q)\frac{X_q}{(\log X_q)^K}.
\tag{T5.2}
\]

Summing only now in absolute value over selector coefficients,

\[
\sum_{q\le Q}|c_R(q)A_q|
\ll_K N L^{-K+O(1)}
\sum_{q\le Q}\frac{|c_R(q)|\tau(q)}q
\ll_K N L^{-K+O(1)}(\log R)^4.
\tag{T5.3}
\]

Choosing `K` with spare powers yields

\[
\boxed{\sum_{q\le Q}c_R(q)A_q=O_J(NL^{-J}).}
\tag{T5.4}
\]

**Averaging source:** the divisor variable `d` supplies an average over the actual progression moduli `a=d/(d,q)`. Fixed `N` only chooses the residue class, which Proposition 3 already maximizes over.

---

## 6. Type I-B: collapse before estimating

Do not sum the `(d,ell)` pair termwise. Collapse

\[
h=d\ell,
\qquad
\eta_{U,V}(h)=
\sum_{d\ell=h\atop d\le U,\ \ell\le V}\mu(d)\Lambda(\ell).
\tag{T6.1}
\]

Then

\[
B_q=-\sum_{h\le UV}\eta_{U,V}(h)
\sum_{hr+qm=N}\mu(m).
\tag{T6.2}
\]

Crucially,

\[
|\eta_{U,V}(h)|
\le\sum_{\ell|h}\Lambda(\ell)=\log h\le L.
\tag{T6.3}
\]

For fixed `(q,h)`, the actual modulus of the `m` progression is

\[
a=h/(h,q).
\]

Grouping by `(a,g)` with `g=(h,q)` costs at most `tau(q)`, exactly as above. Since `h<=UV=H`, every actual modulus lies in (T4.3), so Proposition 3 yields

\[
\boxed{\sum_{q\le Q}c_R(q)B_q=O_J(NL^{-J}).}
\tag{T6.4}
\]

This removes the whole Vaughan second Type-I term without a `UV` multiplicity loss; the logarithmic divisor identity (T6.3) is essential.

**Averaging source:** the collapsed product `h=d ell` supplies the actual modulus family `h/(h,q)` up to the BV square-root level.

---

## 7. Small-Lambda endpoint

The term (T2.5) has at most `V/q+1` admissible values and `Lambda<=log V`. Hence

\[
|C_q|\ll L(V/q+1).
\]

Using

\[
\sum_{q\le Q}|c_R(q)|/q\ll(\log R)^2,
\qquad
\sum_{q\le Q}|c_R(q)|
\le Q\sum_{q\le Q}|c_R(q)|/q
\ll Q(\log R)^2,
\]

we get

\[
\sum_{q\le Q}|c_R(q)C_q|
\ll L(V+Q)(\log R)^2
=N^{1/4+o(1)}.
\tag{T7.1}
\]

Thus for every fixed `J`, this is `O_J(NL^{-J})`.

---

## 8. Exact Type-II survivor

Collapse `ell*r=b` in (T2.6) and define

\[
\beta_V(b)=\sum_{\ell|b\atop \ell>V}\Lambda(\ell).
\tag{T8.1}
\]

Then

\[
0\le \beta_V(b)\le\log b,
\qquad
\beta_V(b)\ne0\Longrightarrow b>V.
\tag{T8.2}
\]

Exactly,

\[
D_q=
\sum_{d>U}\mu(d)
\sum_{b>V\atop db<N,\ q\mid N-db}
\beta_V(b)
\mu\!\left(\frac{N-db}{q}\right).
\tag{T8.3}
\]

Therefore the Vaughan-BV reduction is

\[
\boxed{
\mathcal P_R(N)=
\sum_{q\le Q}c_R(q)
\sum_{d>U}\mu(d)
\sum_{b>V\atop db<N,\ q\mid N-db}
\beta_V(b)
\mu\!\left(\frac{N-db}{q}\right)
+O_J(NL^{-J}).
}
\tag{T8.4}
\]

The q-sum still has its exact sign; no norm inequality has been applied to the survivor.

Because `d>U`, `b>V`, `db<N`, and `U=V=N^{1/4-o(1)}`,

\[
N^{1/4-o(1)}<d,b<N^{3/4+o(1)},
\qquad
db>UV=N^{1/2-o(1)}.
\tag{T8.5}
\]

So the surviving region is a central bilinear annulus. This is stronger structurally than the direct `Lambda=mu*log` coordinate, where a fixed `k=2` unbalanced slice survives. Vaughan's recombination cancels all `b<=V` contributions into the already-controlled Type-I/endpoint pieces; it is not stable under localizing the old `k` coordinate.

Dyadically for `d~D`, `b~B`,

\[
\|\mu\|_2\le D^{1/2},
\qquad
\|\beta_V\|_\infty\le L,
\qquad
\|\beta_V\|_2\le B^{1/2}L,
\tag{T8.6}
\]

with

\[
D,B\in[N^{1/4-o(1)},N^{3/4+o(1)}],
\qquad
N^{1/2-o(1)}\ll DB\ll N.
\tag{T8.7}
\]

There are only `O(L^2)` dyadic `(D,B)` boxes, so any theorem giving `N L^{-C}` per box with enough spare logs would suffice.

---

## 9. Fixed-N and q-average audit

### 9.1 q=1 remains an atom

The exact q=1 slice of (T8.4) is

\[
T_{II,1}(N)=
\sum_{d>U}\mu(d)
\sum_{b>V\atop db<N}
\beta_V(b)\mu(N-db).
\tag{T9.1}
\]

This is a pointwise, fixed-target two-Möbius bilinear correlation. It no longer contains the old `b=2` diagnostic, but it is still not a one-variable AP sum.

The selector q-support gap from Route121 remains relevant: ordinary q-localizers can isolate the q=1 atom because there is no support on `2<=q<=R`. Thus any theorem uniform under standard q-localization still has to estimate (T9.1) separately. Only a theorem tailored to the one fixed signed `c_R(q)` aggregate could hope to use cross-q cancellation without also solving the atom.

### 9.2 Cauchy diagnostic and exact loss

For a q=1 dyadic box, schematically

\[
T_{D,B}=\sum_{d\sim D}\mu(d)
\sum_{b\sim B}\beta_V(b)\mu(N-db)W(d,b).
\]

Cauchy in `d` gives

\[
|T_{D,B}|^2
\le D\sum_{b_1,b_2\sim B}
|\beta_V(b_1)\beta_V(b_2)|
\left|\sum_{d\sim D}
\mu(N-b_1d)\mu(N-b_2d)W_{b_1,b_2}(d)\right|.
\tag{T9.2}
\]

This is used only as a diagnostic, not as a claimed bound.

The diagonal `b1=b2` contributes at most

\[
D^2BL^2,
\]

hence at most

\[
D\sqrt B\,L
\le N^{7/8+o(1)}
\tag{T9.3}
\]

to `|T_{D,B}|`, using `DB<=N` and `D<=N^{3/4+o(1)}`. So the diagonal is comfortably below `N/L`.

The off-diagonal requires averaged cancellation in

\[
\sum_{d\sim D}\mu(N-b_1d)\mu(N-b_2d),
\tag{T9.4}
\]

uniformly for growing slopes `b1,b2` and a fixed intercept `N`, with `D` as short as `N^{1/4-o(1)}`. Trivial treatment of the off-diagonal returns essentially `DBL`, as large as `NL`, losing roughly two logarithms relative to the target `N/L`; therefore destructive Cauchy does **not** close the problem.

This identifies the exact post-Vaughan theorem interface: a quantitative, every-fixed-N average two-Möbius linear-forms estimate over the central slope box.

---

## 10. Dispersion theorem check: Fouvry–Radziwill does not match

Primary source inspected: Fouvry–Radziwiłł, arXiv:1811.08672, Corollary 1.1 and Theorem 1.1.

Their basic discrepancy is

\[
E(\alpha,\beta,M,N,q,a)
=\sum_{m\sim M,n\sim N\atop mn\equiv a\ (q)}\alpha_m\beta_n
-\frac1{\varphi(q)}
\sum_{m\sim M,n\sim N\atop(mn,q)=1}\alpha_m\beta_n,
\]

and they average `|E|` over a full dyadic family `q~Q`, with `(q,a)=1`. Corollary 1.1 requires one separated coefficient sequence to be Siegel-Walfisz; Theorem 1.1 has the same multiplicative-convolution/AP architecture and explicit support/range conditions.

Our survivor is instead

\[
\sum_q c_R(q)
\sum_{db\equiv N\ (q)}
\mu(d)\beta_V(b)
\mu((N-db)/q).
\tag{T10.1}
\]

It fails to fit that interface for several independent reasons:

1. the quotient Möbius factor `mu((N-db)/q)` depends jointly on `(d,b,q,N)` and is not a separated coefficient of the multiplicative convolution `db`;
2. absorbing it into one coefficient would make that coefficient depend on the other variable and on `q`, violating the theorem's separated-sequence hypothesis;
3. the theorem controls a discrepancy after averaging absolute values over a dyadic modulus interval, whereas our q-family is the atom `1` plus a sparse smooth band `R<q<=Q=N^{o(1)}` with a very specific signed coefficient `c_R(q)`;
4. the dispersion statements impose `(q,a)=1`, while the relevant residue is `a=N` and selector-supported q may share factors with N;
5. most decisively, the q=1 atom (T9.1) has no modulus average at all.

Dropping `mu((N-db)/q)` by absolute values would destroy the only remaining quotient cancellation and gives a sum of order up to `NL`, far above `N/L`. So the Fouvry–Radziwill dispersion estimate is a theorem near-miss, not a legal bound for (T8.4).

---

## 11. What the available averages really accomplish

- **Actual-modulus divisor average:** succeeds for both Vaughan Type-I pieces because, after gcd reduction, one is summing one Möbius function in an AP and Proposition 3 averages precisely those moduli.
- **q average:** does not by itself resolve Type II. The supported q-family is subpower and contains an isolated q=1 atom. Cross-q cancellation remains logically possible only for the single fixed `c_R` aggregate, but no audited theorem estimates it.
- **slope/divisor average `(d,b)`:** after Cauchy it exposes off-diagonal correlations (T9.4), a fixed-intercept two-Möbius problem outside the one-Möbius BV and standard multiplicative-convolution dispersion interfaces.
- **fixed N:** harmless in Type I because the external theorem maximizes over residues; fatal/unsolved in Type II because it becomes the common intercept of the two Möbius forms and is not averaged.

---

## 12. Reusable lemma / no-go interface

### Lemma (Vaughan–BV central-annulus reduction)

For every fixed `J>0`, with `Q=Q_J=N^{o(1)}` as in Route118 and with `U=V=N^{1/4-o_J(1)}` chosen by (T4.1),

\[
\mathcal P_R(N)=T_{II}^{(V)}(N)+O_J(N(\log N)^{-J}),
\]

where

\[
T_{II}^{(V)}(N)=
\sum_{q\le Q}c_R(q)
\sum_{d>U,b>V\atop db<N,\ q\mid N-db}
\mu(d)\beta_V(b)
\mu((N-db)/q),
\]

`0<=beta_V(b)<=log b`, and every surviving pair satisfies

\[
N^{1/4-o(1)}<d,b<N^{3/4+o(1)},
\qquad db>N^{1/2-o(1)}.
\]

The proof uses only exact Vaughan convolution algebra, Route118's certified selector truncation/coefficient budgets, and Murty–Vatwani Proposition 3.

### No-go statement for presently checked dispersion machinery

A multiplicative-convolution AP dispersion theorem of Fouvry–Radziwiłł type does not estimate `T_{II}^{(V)}` because of the quotient Möbius factor and, independently, because q=1 has no modulus average. After Cauchy on a q=1 dyadic box the first unsupplied input is uniform average cancellation for the fixed-intercept family

\[
\mu(N-b_1d)\mu(N-b_2d)
\]

with `d>=N^{1/4-o(1)}` and growing slopes `b_i` up to `N^{3/4+o(1)}`.

This is the first exact obstruction frozen by G259.

Goldbach remains **OPEN**.
