# G295 TRACE — Type I/II decomposition of the one-toggle radical boundary

Date: 2026-08-30
Durable child: `goldbach-g295-260830`
Logical session: `s_fdc1212c03d47779193e42e8`
Scope: only `outputs/G295` was written by this child.

## 0. Protocol / source discipline

Read before research:

- `00_RESEARCH_PROTOCOL.md`.
- `tasks/G295.md`.
- `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`.
- parent synthesis Routes 116–126, as required by G295.
- for relevant subpower infrastructure only: Routes 081, 082, 083, 109, 110.
- `synthesis/PARENT_ROUTE_100_low_boundary_union_physical_parity_candidate.md` only to locate the already-audited primary Möbius-BV citation.
- primary source `literature/murty_vatwani_chowla.pdf` independently, not merely the parent summary.

No sibling `outputs/G*/RESULT.md` or `TRACE.md` was opened. In particular, Route123's citation to G252 was not followed into the child output.

No Lean/lake command was run. No push/reset/clean/destructive Git operation was run.

## 1. Primary external theorem audit

Primary paper:

M. Ram Murty and Akshaa Vatwani, “A remark on a conjecture of Chowla”, *J. Ramanujan Math. Soc.* 33 (2018), 111–123.
Cached project copy: `literature/murty_vatwani_chowla.pdf`.

Directly checked Proposition 3 on journal p.115 (PDF page 5). It states: for every fixed `A>0` there exists `B>0` such that

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv a\pmod q}\mu(n)\right|
\ll_A \frac{x}{(\log x)^A}.
\]

Important hypotheses checked from the primary statement:

- averaging variable: modulus `q`;
- all residue classes `a mod q`, not only reduced classes;
- maximal in the endpoint `y<=x`;
- coefficient exactly the ordinary Möbius function;
- no primitive-character or nonprimitive-character hypothesis occurs, because this is stated directly in residue classes;
- uniformity: all moduli through `x^(1/2)/(log x)^B` with `B=B(A)`.

The paper attributes the result to Siebert–Wolke, Corollary 1.

## 2. Exact convolution derivation

Route118 notation:

\[
b_R(s)=\mu(s)1_{s\le R},\qquad
h_R(h)=1_{P^+(h)\le R},\qquad
c_R=b_R*h_R.
\]

Define the rough Möbius sequence

\[
r_R(z):=(h_R*\mu)(z)=\mu(z)1_{P^-(z)>R},
\]
with the convention `P^-(1)=+infinity`.

Also define the prime-power von Mangoldt packet supported on primes at most `R`:

\[
\Lambda_{\le R}(n)=\Lambda(n)1_{n=p^j,\ p\le R}.
\]

Coefficientwise,

\[
h_R\log=h_R*\Lambda_{\le R}.
\]

Using `(f*g)log=(f log)*g+f*(g log)`, the Route123 coefficient

\[
D_R=((c_R\log)*\mu)
\]
becomes

\[
D_R=\beta_R*r_R,
\qquad
\beta_R:=(b_R\log)+b_R*\Lambda_{\le R}.
\]

This was derived without using Route123's child proof.

## 3. Pivotal-prime coefficient formula

For `p^e || u`, put `v=u/p^e`. Directly collecting the `log p` coefficient in `beta_R(u)` gives

\[
\beta_R(u)ig|_{\log p}
=b_R(v)+b_R(pv)
=\mu(v)\bigl(1_{v\le R}-1_{pv\le R}\bigr).
\]

Therefore the contribution is nonzero exactly when

\[
R/p<v\le R,\qquad (v,p)=1,\qquad \mu(v)\ne0.
\]

Let

\[
P_p(n)=1_{n=p^e,\ e\ge1},
\qquad
\eta_{p,R}(v)=\mu(v)1_{R/p<v\le R}1_{(v,p)=1}.
\]

Then the exact reusable factorization is

\[
\boxed{
\beta_R=\sum_{p\le R}(\log p)(P_p*\eta_{p,R}),
\qquad
D_R=\sum_{p\le R}(\log p)(P_p*\eta_{p,R}*r_R).
}
\]

Equivalently,

\[
\boxed{
D_R(y)=
\sum_{p^e v z=y\atop
p\le R,\ e\ge1,\ R/p<v\le R,\ (v,p)=1,\ P^-(z)>R}
(\log p)\mu(v)\mu(z).
}
\]

Because `mu(v)!=0`, `v` is squarefree; because `v<=R`, all its primes are `<=R`. Thus each nonzero pivotal term has

\[
s_R(y)=pv,\qquad R<pv\le pR\le R^2.
\]

Extra refinement found during the derivation: if the full `R`-smooth part of `y` contains at least two distinct small primes with exponent at least 2, then `D_R(y)=0`. If exactly one small prime is repeated, only that prime can be pivotal. If the small part is squarefree, all threshold-crossing pivotal primes contribute.

## 4. Exact finite checker

An exact formal-log checker was run before writing the final result. It represents a linear combination of logarithms as an integer dictionary of the coefficients of `log p`; it therefore uses no floating approximation.

It checked, for `R=3,5,7,10,17` and every `1<=n<=2000`:

1. the direct definition of `beta_R` against the pivotal-prime formula;
2. `c_R log = beta_R*h_R`;
3. the original definition `D_R=((c_R log)*mu)` against the pivotal/rough formula above.

All checks passed. The persistent checker is `outputs/G295/CHECKER.py`.

## 5. Reassembly into the theorem-facing q-coordinate

Since `r_R=h_R*mu`, comparison of

\[
D_R=\beta_R*h_R*\mu=(c_R\log)*\mu
\]
(and convolution by the Dirichlet inverse of `mu`) gives

\[
\boxed{c_R\log=\beta_R*h_R.}
\]

Hence the first derivative correlation is exactly

\[
\mathcal B_1(N)
=\sum_{dk<N}\mu(d)\log k\,D_R(N-dk)
=\sum_{q<N}c_R(q)\log q\,S_q(N),
\]
where

\[
S_q(N)=\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
\]

This coordinate is the legal place to apply maximal Möbius-BV because the final Möbius variable is unrestricted. The physical pivotal formula remains useful for support and anatomy, while the `q` regrouping prevents an illegal triangle over smooth convolution representations.

Crucial Route126 interaction: the derivative kills `q=1` exactly since `log 1=0`. Moreover Route118 gives `c_R(q)=0` for `2<=q<=R`; so every derivative slope obeys

\[
q>R,\quad P^+(q)\le R,\quad rad(q)>R.
\]

Thus the Route121 singleton `q=1` atom is genuinely absent from `B_1`.

## 6. Actual-modulus Type-I deletion

For fixed `q,d`, write

\[
g=(d,q),\quad a=d/g,\quad q=gc.
\]

If `g` does not divide `N` there is no solution. Otherwise `(a,c)=1` and

\[
a k+c m=N/g,
\]
so `m` lies in one residue class modulo the actual modulus `a=d/(d,q)`.

The weight

\[
\log k=\log\frac{N-qm}{d}
\]
monotonically varies by `O(log N)` on the admissible interval, ending at `log 1=0`; Abel summation therefore costs only one factor `L=log N`.

For `X_q=N/q`, Murty–Vatwani Proposition 3 deletes, after summing `a`, the full range

\[
\boxed{
\frac{d}{(d,q)}\le
\frac{X_q^{1/2}}{(\log X_q)^B}.
}
\]

The exact family ledger is:

- for fixed `q`, regroup by `(a,g)` with `g|q`; at most `tau(q)` physical endpoint/residue families;
- primary BV gives `X_q/(log X_q)^C` after the modulus sum;
- Abel costs `L`;
- Route118's already-proved coefficient ledger gives
  `sum |c_R(q)| tau(q)/q << (log R)^4`;
- on the truncated derivative slope range `q<=Q_partial=N^{o(1)}`, `log q<=log Q_partial=O_A((loglog N)^4)` and `log X_q~L`;
- choosing the BV saving exponent with fixed spare powers absorbs all of these poly-`loglog N` costs.

The Route118 absolute Rankin high-`q` tail can be rerun with two spare powers because `log q<=L` for `q<N`; therefore the derivative high-`q` tail is also arbitrary-log negligible after increasing its constant.

## 7. Comparison with Route111 and the first exact obstruction

Route111 removes the naked `q=1` collar `d<=N^(1/2)L^{-B0}`.

For the derivative and `q>R`, the new Type-I condition is

\[
d\le (d,q)\sqrt{N/q}\,(\log(N/q))^{-B}.
\]

This really removes terms beyond the Route111 collar when `(d,q)` is large enough; for example a squarefree derivative slope `q` with `q|d` allows `d` up to about `sqrt(Nq)` times logarithmic losses. So there is a genuine new gcd-heavy above-square-root Type-I region.

But it is not a full deletion. In the coprime sector `(d,q)=1`, the condition is only

\[
d\le\sqrt{N/q}\,(\log(N/q))^{-B},
\]
which is smaller than the Route111 square-root scale. Consequently the first exact survivor is the complete signed aggregate

\[
\sum_{R<q\le Q_\partial}c_R(q)\log q
\sum_{dk+qm=N\atop
d/(d,q)>\sqrt{N/q}(\log(N/q))^{-B}}
\mu(d)\mu(m)\log k.
\]

No positive quadraticization was used. No ordinary `q`/`k` localization is asserted as a way to estimate this aggregate.

If one *does* localize `k=2` only as a diagnostic, the survivor contains a fixed-target affine two-Möbius form in `(d,m)`. Thus a theorem stable under ordinary `k` localization would still confront the Route126 `b=2` type no-go. This is not a lower bound on the full aggregate: cross-`q`, cross-pivotal-prime, and cross-`k` cancellation remains logically open.

## 8. Final research classification

- pivotal-prime / rough-cofactor factorization: PROVED exactly;
- support `R<s_R(y)<=R^2`: rederived, with an extra repeated-prime refinement;
- derivative `q=1` atom: exactly absent;
- derivative actual-modulus Type-I region: PROVED negligible from the primary all-residue maximal Möbius-BV theorem plus the Route118 coefficient/tail ledgers;
- genuinely new region beyond Route111: YES, but only the gcd-heavy part;
- full Type-I deletion of `B_1`: NO;
- first exact obstruction: the signed Type-II survivor displayed above;
- Goldbach conjecture: OPEN.
## 9. Freeze record

- RESULT frozen read-only at: 2026-08-30T13:44:06+08:00
- RESULT SHA-256: `f782990cc2737d41c8caf3034ba816de6b9e6fa4610528f9d52f75da00f74e29`
- Persistent checker rerun before freeze: PASS.

