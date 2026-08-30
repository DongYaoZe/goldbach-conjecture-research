# G425 PROVISIONAL — blind verdict on size-biased first-high collapse

Date: 2026-08-30
Status: **BLIND PROVISIONAL PASS. Goldbach OPEN.**

This file was written and frozen before reading `outputs/G413/*` or any synthesis derived from G413.

## Verdict

The full ordered low-prime recursion for the squarefree reflected Möbius factor **does collapse exactly** to the first prime `s>R`; every low-prefix product disappears before any analytic theorem is called.

Let

\[
H_R(y)=\prod_{p\mid y,\ p>R}p.
\]

For squarefree `y` with `H_R(y)>1`, the exact collapsed identity is

\[
\boxed{
\mu(y)=-\sum_{s\mid y\atop s>R,\ s\text{ prime}}
\frac{\log s}{\log H_R(y)}\mu(y/s).
}
\tag{P1}
\]

The coefficient is the total size-biased recursion-path mass for the event that `s` is the **first high prime** selected. It is independent of every ordered low prefix.

For all integers `y`, the exact decomposition is

\[
\boxed{
\mu(y)=\mu(y)1_{H_R(y)=1}
-\mu^2(y)1_{H_R(y)>1}
\sum_{s\mid y\atop s>R}
\frac{\log s}{\log H_R(y)}\mu(y/s).
}
\tag{P2}
\]

Thus the true all-low remainder is exactly the squarefree `R`-smooth share.

## Scalar separation

Writing `y=s\ell`,

\[
\boxed{
\frac{\log s}{\log(sH_R(\ell))}
=\int_0^\infty (\log s)s^{-u}H_R(\ell)^{-u}\,du,
}
\tag{P3}
\]

and

\[
\boxed{b_u(n)=\mu(n)H_R(n)^{-u}.}
\tag{P4}
\]

On `s~S`, the entire fixed-`u` Route166 estimate gains `S^{-u}` and

\[
\int_0^\infty S^{-u}du=1/\log S.
\]

Hence there is no hidden continuum-family mass.

## Weighted Möbius AP theorem is derivable from plain Möbius-BV

No weighted theorem is assumed. Put `a_u(n)=mu(n)n^{-u}`. Abel summation bounds every AP sum of `a_u` by the corresponding maximal AP sum of plain `mu`, uniformly in `u>=0`.

There is the exact convolution

\[
\boxed{b_u=c_u*a_u,}
\]

where `c_u` is supported on `R`-smooth integers and

\[
c_u(p^k)=-(1-p^{-u})p^{-(k-1)u}\quad(p\le R,k\ge1),
\qquad c_u(p^k)=0\quad(p>R).
\]

Uniformly in `u`,

\[
\sum_d |c_u(d)|\tau(d)/d\ll(\log R)^{O(1)}.
\]

Splitting `d<=X^(1/2)` and the Rankin-small tail, and reducing `q` to `q/(d,q)`, Murty–Vatwani Proposition 3 / Siebert–Wolke Corollary 1 yields for fixed `C,A,kappa>0`, `X>=N^kappa`,

\[
\boxed{
\sum_{q\le R^C}\max_r\max_{Y\le X}
\left|\sum_{n\le Y\atop n\equiv r(q)}b_u(n)\right|
\ll_{A,C,kappa}X(\log N)^{-A},
}
\tag{P5}
\]

uniformly in `u>=0`. The residue may be nonprimitive because the primary theorem maximizes over **all** residue classes.

## True all-low remainder

Rankin gives

\[
\Psi(N,R)\ll N\exp(-\log N/\log R)(\log R)^{O(1)}.
\]

For fixed `d<=R` and reflected `y`, `(N-y)/d<N` has at most one prime factor `p>sqrt N`; then `b` is forced. Hence the whole all-low Route166 remainder is

\[
\boxed{O_A(N(\log N)^{-A})}
\]

for every fixed `A`.

## Route166 replay

After multiplying the exact full-`Q_R` coefficient with (P1), the high component has

\[
\boxed{dpb+s\ell=N}
\]

and coefficient

\[
\boxed{
\mu(d)\mu(\ell)\log(pb)
\frac{\log s}{\log(sH_R(\ell))}.
}
\]

At fixed `u`, this is the Route166 family with `mu(ell)` replaced by `b_u(ell)` and `log s` replaced by `(log s)s^{-u}`.

The complete replay passes:

- **principal:** `(s,d)=1` for `s>R`, `d<=R`; (P5) kills the aggregate `d` family before Cauchy;
- **Cauchy:** `|b_u|<=1`, so coefficient norms only improve;
- **endpoint diagonal:** same `[d_1,d_2]` harmonic sum and Route166 bound, times `S^{-u}`;
- **zero frequency:** same exact `1-1-1+1` cancellation;
- **off-zero CRT:** same literal compatibility `(d_1,d_2)|N(s_1-s_2)` and same phase;
- **Bettin–Chandee:** Theorem 1 accepts arbitrary coefficient arrays and every nonzero real phase parameter; the new arrays have smaller `L2` norms;
- **squarefree repair:** `b_u(sm)=-s^{-u}b_u(m)`, so Route166's `s^2` secondary repair plus `O(NR/S^2)` remainder is unchanged or smaller;
- **frequency normalization:** support lengths and Poisson prefactors are unchanged;
- **u-integration:** costs at most `1/log S` (or the same with any fixed polynomial in `u`).

Therefore the fixed-positive-power polygon is unchanged:

\[
\boxed{33\alpha+36\nu<17,
\qquad \alpha+\nu<8/15,}
\tag{P6}
\]

with fixed margin.

For compact

\[
\frac12+\delta_\alpha\le\alpha\le\frac{17}{33}-\delta_1,
\]

every subpower reflected-prime block supported pointwise on the literal strict range `s>R` is arbitrary-log negligible. In particular

\[
\boxed{R<s\le2R}
\]

is covered with no `S/R->infinity` assumption.

Combining that with the true all-low bound exhausts the complete subpower low end. Fixed positive-power cells outside (P6) remain open.

## Blind classification

**PASS** for the claimed size-biased first-high collapse and its Route166 end-to-end inheritance, with scope restricted exactly as above. No hidden low-prefix family, `u`-family mass, nonprimitive-residue obstruction, squarefree-repair loss, or logarithmic restoration was found.

Goldbach remains **OPEN**.
