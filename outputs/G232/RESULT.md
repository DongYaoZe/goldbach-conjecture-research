# G232 RESULT — global stopping aggregation and the square-root Möbius-BV collar

Date: 2026-08-30
Status: **substantial structural/analytic advance; Goldbach remains open.**

Let
\[
L=\log N,
\qquad
\ell=\log\log(3N),
\qquad
R=\exp(\ell^3),
\]
and consider the centered Route102/Route106 term
\[
E_R(N)
:=
\sum_{\substack{x+y=N\\y>R}}Q_R(x)\mu(y),
\qquad
Q_R=\mu_{>R}*\log.
\tag{1}
\]
The Route086 term has the extra harmless factor `mathfrak S(N)`, with `mathfrak S(N)<<loglog(3N)`.

The task was to avoid triangle-summing the unique Buchstab first-crossing family `c_*<=R^2` and to preserve the residual Möbius sign until a genuine cancellation theorem can see it.

## 1. Exact global replacement for the first-crossing family

For squarefree `y>R`, order its prime factors increasingly and let `c_*=p_1...p_j` be the unique first product exceeding `R`.  Define the small-prime radical
\[
s_R(y):=\prod_{\substack{p\mid y\\p\le R}}p.
\tag{2}
\]

A correction to G221 is necessary:

> G221 states that `p_j>R` forces `j=1` and hence `y` is `R`-rough.  This is false.

For example,
\[
R=10,\qquad y=22=2\cdot11
\]
has
\[
c_*=22,\qquad p_j=11>R,\qquad j=2.
\]
The correct dichotomy is
\[
p_j\le R\iff s_R(y)>R,
\qquad
p_j>R\iff s_R(y)\le R.
\tag{3}
\]
The pure `R`-rough case is only the subcase `s_R(y)=1`.

Now put
\[
a_R(h):=\mu(h)\mathbf 1_{P^-(h)>R},
\qquad a_R(1)=1,
\]
\[
\mu_{\le R}(d):=\mu(d)\mathbf 1_{d\le R},
\qquad
g_R:=\mu_{\le R}*a_R.
\tag{4}
\]
Then there is the exact coefficient identity
\[
\boxed{
g_R(n)=\mu(n)\mathbf 1_{s_R(n)\le R}.}
\tag{5}
\]
Consequently
\[
\boxed{
b_R(n):=\mu(n)-g_R(n)
=\mu(n)\mathbf 1_{s_R(n)>R}.}
\tag{6}
\]
Thus the whole first-crossing family is aggregated into two global signed sequences:

- `g_R`: crossing prime `>R`, including mixed low-radical prefixes;
- `b_R`: crossing prime `<=R`, hence `c_*<=R^2`.

No `R^2` family factor appears.

Equivalently, if
\[
\mathcal C_R
=\{c>R:c\text{ squarefree},\ c/P^+(c)\le R\},
\]
then exactly
\[
\boxed{
\mu(y)\mathbf 1_{y>R}
=
\sum_{\substack{c\mid y\\c\in\mathcal C_R\\P^-(y/c)>P^+(c)}}
\mu(c)\mu(y/c).
}
\tag{7}
\]
For squarefree `y>R` there is exactly one surviving term: the first crossing.

## 2. Both global stopping branches inherit arbitrary-log Fourier cancellation

Route082/G153 proves, uniformly on macroscopic ranges,
\[
\sup_\theta
\left|\sum_{h\le X}a_R(h)e(h\theta)\right|
\ll_A XL^{-A}.
\tag{8}
\]
Using (4),
\[
\sum_{n\le X}g_R(n)e(n\theta)
=
\sum_{d\le R}\mu(d)
\sum_{h\le X/d}a_R(h)e(dh\theta).
\]
The only aggregation loss is
\[
\sum_{d\le R}\frac1d\ll\log R=\ell^3,
\]
which is absorbed by spare logarithms.  Hence, for every fixed `A`,
\[
\boxed{
\sup_\theta\left|\sum_{n\le X}g_R(n)e(n\theta)\right|
+
\sup_\theta\left|\sum_{n\le X}b_R(n)e(n\theta)\right|
\ll_A XL^{-A}.
}
\tag{9}
\]
The second bound uses ordinary Davenport for `mu` and `b_R=mu-g_R`.

This solves the first-crossing aggregation problem at the one-variable Fourier level with only a poly-`loglog N` loss.  It does **not** by itself estimate the fixed-`N` reflected correlation; an immediate Cauchy/Parseval step still loses too much.

## 3. Both branches also inherit Möbius-BV on every fixed subpower modulus range

Let
\[
\mathcal B_f(X,Q)
:=
\sum_{q\le Q}\max_{r\pmod q}\max_{Y\le X}
\left|\sum_{\substack{n\le Y\\n\equiv r\pmod q}}f(n)\right|.
\tag{10}
\]
Murty--Vatwani Proposition 3 (citing Siebert--Wolke) gives the classical Möbius Bombieri--Vinogradov theorem
\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{r(q)}\max_{y\le x}
\left|\sum_{\substack{n\le y\\n\equiv r(q)}}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\tag{11}
\]

Using the exact rough convolution
\[
a_R=h_R*\mu,
\qquad
h_R(s)=\mathbf 1_{P^+(s)\le R},
\tag{12}
\]
split the smooth divisor `s` at `D=X^{1/4}`.  For `s<=D`, after the standard gcd reduction the modulus remains at most `R^C`, which is far inside the Möbius-BV range for the inner length `X/s`; the multiplicity costs at most `tau(s)`, so the total loss is only `O((log X)^2)` and is absorbed with spare logarithms.  For `s>D`, Rankin with `delta=(2log R)^{-1}` gives
\[
\sum_{\substack{s>D\\P^+(s)\le R}}\frac1s
\le
\exp\!\left(-c\frac{\log X}{\log R}+O(\log R)\right),
\tag{13}
\]
which dominates every negative power of `L`, even after summing `q<=R^C`.

Applying the same gcd decomposition once more to `g_R=mu_{<=R}*a_R` costs only
\[
\sum_{d\le R}\frac{\tau(d)}d\ll(\log R)^2=O(\ell^6).
\]
Therefore for every fixed `C,A>0`,
\[
\boxed{
\mathcal B_{a_R}(X,R^C)
+
\mathcal B_{g_R}(X,R^C)
+
\mathcal B_{b_R}(X,R^C)
\ll_{A,C}XL^{-A}.
}
\tag{14}
\]

In particular the entire `c_*<=R^2` stopping branch can be handled at progression-discrepancy level **without** separately summing the `R^2` stopping data.

## 4. A genuine fixed-`N` gain: the entire square-root Möbius-BV collar is negligible

The strongest new estimate comes from returning to the exact global Route102 divisor coordinate before making the stopping split.  Expanding `Q_R=mu_{>R}*log` in (1),
\[
\boxed{
E_R(N)
=
\sum_{a>R}\mu(a)
\sum_{\substack{b\ge1\\ab<N-R}}
(\log b)\mu(N-ab).
}
\tag{15}
\]

Fix `A`, take `B=B(A+10)` from (11), and set
\[
Q_{\rm BV}=N^{1/2}L^{-B}.
\tag{16}
\]
For fixed `a`, define
\[
B_a(t)=\sum_{\substack{n\le t\\n\equiv N\pmod a}}\mu(n).
\]
Under `n=N-ab`, the weight is
\[
w_a(n)=\log\frac{N-n}{a},
\]
whose endpoint size and total variation are `O(L)`.  Abel summation gives
\[
\left|
\sum_{ab<N-R}(\log b)\mu(N-ab)
\right|
\ll L\max_{t\le N}|B_a(t)|.
\tag{17}
\]
Summing (17) over every `R<a<=Q_BV` and using (11),
\[
\boxed{
E_R^{\,R<a\le Q_{\rm BV}}(N)
=O_A(NL^{-A}).
}
\tag{18}
\]
Since `mathfrak S(N)<<loglog(3N)`, the same is true after restoring the Route086 singular-series prefactor.

This is a **fixed-`N` correlation estimate**, not merely one-variable Fourier cancellation.  Route100 used the same Möbius-BV mechanism only through `a<=R` because that was the geometry of its low-boundary packet.  In the centered Route102 convolution itself the argument extends all the way to the classical square-root Möbius-BV level.

## 5. Precise remaining obstruction

After removing (18), every remaining `a` satisfies `a>Q_BV`, hence
\[
b<N/Q_{\rm BV}=N^{1/2}L^B.
\]
Therefore the unresolved part has the exact form
\[
\boxed{
E_R^{>Q_{\rm BV}}(N)
=
\sum_{2\le b\le N^{1/2}L^B}
(\log b)
\sum_{\substack{Q_{\rm BV}<a<(N-R)/b}}
\mu(a)\mu(N-ba).
}
\tag{19}
\]
The `b=1` term is zero.

This is a pointwise affine **two-Möbius** correlation.  The earlier stopping-family-count problem has disappeared.  If one replaces the second Möbius factor by
\[
\mu=g_R+b_R,
\]
both pieces separately have the strong Fourier and subpower-BV properties (9), (14), but the first coefficient `mu(a)` remains.  Taking an early Cauchy/absolute value destroys exactly the signed cancellation one needs.

Murty--Vatwani Proposition 3 controls pure Möbius sums in progressions, not the doubly oscillating inner sum in (19); their Theorem 1 also does not give a theorem for two unsquared Möbius factors.

Thus a clean next theorem target is
\[
\boxed{
\sum_{2\le b\le N^{1/2}L^B}(\log b)
\sum_{Q_{\rm BV}<a<(N-R)/b}
\mu(a)\mu(N-ba)
=o(N/L),
}
\tag{20}
\]
preferably with `O_A(NL^{-A})`, or a branchwise version with `g_R` and `b_R` replacing the second `mu` while preserving the first `mu(a)` until the dispersion step.

## 6. Wright / Fouvry--Radziwiłł interface

The cited modern dispersion results do not currently certify (19):

1. they estimate outer modulus averages of multiplicative-convolution AP discrepancies, whereas (19) is a fixed additive two-Möbius relation;
2. their clean beyond-square-root unbalanced-convolution corollaries require the short sequence to have length at least `exp((log X)^epsilon)`, much larger than `R=exp((loglog N)^3)`;
3. the general theorem retains a short-sequence `E^*` input rather than automatically upgrading `log R` savings to powers of `log N`;
4. the `d=1` term of `g_R=mu_{<=R}*a_R` is the pure `R`-rough Möbius branch and has no nontrivial short convolution factor to feed into such a theorem.

So Wright/FR remain useful theorem-interface guides, not a closure of the residual sector.

## 7. Classification

- Unique first-crossing identity: **exact**.
- G221 claim `p_j>R => j=1`: **refuted and corrected by (3)**.
- Global small-radical stopping convolution (5)--(6): **proved exact**.
- No-`R^2` Fourier aggregation (9): **proved using Route082/G153**.
- No-`R^2` subpower Möbius-BV aggregation (14): **proved using Murty--Vatwani Prop. 3, the exact smooth-divisor convolution, and a Rankin tail**.
- Full centered collar `R<a<=sqrt(N)/L^B`: **proved arbitrary-log negligible at fixed `N` by Abel + Möbius-BV**.
- Residual `a>sqrt(N)/L^B`: **reduced exactly to the affine two-Möbius correlation (19); open under the cited machinery**.
- Goldbach conjecture: **open**.

## 8. Reproducibility

An independent finite exact checker was preserved as

`outputs/G232/independent_stopping_check.py`

SHA-256:

`02afc6a5784d80a9481ff4b24d0d6ea20218be8c33c5c51f956cb8f7403bbfba`

It verifies finite instances of the exact stopping/convolution identities and records the counterexample `R=10,y=22` to the G221 branch claim.  The proofs above are algebraic/analytic and do not rely on the finite test.

## Bottom line

G232 succeeds at the aggregation problem it was assigned.  The Route106 stopping family is not intrinsically an `R^2`-loss object: it collapses exactly to the small-radical sequences `g_R,b_R`, and both inherit arbitrary-log Fourier cancellation and Möbius-BV on every fixed subpower modulus range.  More significantly, in the original centered Route102 convolution the Möbius-BV theorem removes the entire modulus collar from `R` up to `sqrt(N)/log^B N` at fixed `N`.

The surviving frontier is now the explicit signed affine two-Möbius form (19).  Progress requires a theorem at that correlation level (or an equivalent dispersion that keeps both Möbius signs coupled); further bookkeeping of individual stopping data is no longer the main obstacle.
