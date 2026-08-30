# G425 RESULT — hostile end-to-end duplicate of the size-biased first-high collapse

Date: 2026-08-30
Durable child: `goldbach-g425-260830`

## Verdict

**PASS.** G425 independently reproduces the G413 size-biased first-high mechanism before unblinding and finds no hidden low-prefix, weighted-Möbius, nonprimitive-CRT, squarefree-repair, frequency-normalization, or exponent loss in the complete Route166 replay.

The precise conclusion is local to the already-certified Route166 theorem region. It does **not** enlarge the fixed-positive-power polygon, does not solve positive-power high exits outside that polygon, does not close Route119/H4/H5, and does not prove Goldbach.

Blind `PROVISIONAL.md` was frozen before any G413-derived material was read:

`SHA-256 7a0428870df27de20f164c3dd61c94ca93427b7e50e6f098bb5386026fa8ab71`.

## 1. Exact first-high collapse

Let

\[
R=\exp((\log\log(3N))^3),
\qquad
H_R(y):=\prod_{p\mid y,\ p>R}p,
\]

with `H_R(y)=1` if no prime factor exceeds `R`.

For squarefree `z>1`,

\[
\mu(z)=-\sum_{q\mid z\atop q\ {m prime}}
\frac{\log q}{\log z}\mu(z/q).
\tag{425.1}
\]

The factors `log q/log z` form a size-biased sampling law on the prime divisors. If one sums the **entire ordered low-prime recursion tree** until its first selected high prime `s>R`, the probability that a fixed high prime `s` is the first high prime is exactly

\[
\frac{\log s}{\sum_{r\mid y,\ r>R}\log r}
=\frac{\log s}{\log H_R(y)}.
\]

Therefore, for squarefree `y` having at least one high prime,

\[
\boxed{
\mu(y)=-\sum_{s\mid y\atop s>R\ {m prime}}
\frac{\log s}{\log H_R(y)}\mu(y/s).
}
\tag{425.2}
\]

Every ordered low-prefix product `c` has disappeared before any analytic theorem is called. This is not a finite-depth approximation: it is an exact summation of the finite recursion tree attached to each `y`.

A globally safe formulation is

\[
\boxed{
\mu(y)=
\mu(y)1_{H_R(y)=1}
-\mu^2(y)1_{H_R(y)>1}
\sum_{s\mid y\atop s>R\ {m prime}}
\frac{\log s}{\log H_R(y)}\mu(y/s).
}
\tag{425.3}
\]

The first term is the genuine all-low remainder.

Finite diagnostics independently checked the collapse, the explicit ordered recursion probabilities, and the strict `<=R` / `>R` endpoint split before unblinding.

## 2. Route166 equation and scalar separation

Route166 has

\[
Q_R(pt)=-\sum_{d\mid t,\ d\le R}\mu(d)\log(pt/d).
\]

Writing `t=db` and `y=s\ell`, the two minus signs from the full-`Q_R` coefficient and (425.2) produce

\[
\boxed{dpb+s\ell=N}
\tag{425.4}
\]

with coefficient

\[
\boxed{
\mu(d)\mu(\ell)\log(pb)
\frac{\log s}{\log(sH_R(\ell))},
}
\tag{425.5}
\]

subject to the inherited squarefree condition `s\nmid\ell`.

The denominator separates exactly:

\[
\boxed{
\frac{\log s}{\log(sH_R(\ell))}
=\int_0^\infty (\log s)s^{-u}H_R(\ell)^{-u}\,du.
}
\tag{425.6}
\]

Define

\[
\boxed{b_u(n)=\mu(n)H_R(n)^{-u}.}
\tag{425.7}
\]

For each fixed `u`, the theorem-facing prime and long-variable coefficients are separate one-variable sequences:

\[
(\log s)s^{-u},
\qquad b_u(\ell).
\]

### Continuous-family mass

There is no hidden `u`-family loss. On `s\asymp S`,

\[
\int_0^\infty \log(2S)S^{-u}\,du
=\frac{\log(2S)}{\log S}=O(1).
\tag{425.8}
\]

A clarification to G425's frozen provisional wording: integrating the damping factor alone gives `1/log S`, but after the actual prime factor `log s` is restored, the safe full dyadic family mass is `O(1)`. No extra `1/log S` gain is required or claimed in the final theorem. Any fixed polynomial `(1+u)^C` arising from smooth partial summation remains integrable with the same exponent-free conclusion.

## 3. Weighted Möbius BV derived from plain Möbius BV

The residual sequence (425.7) is not covered automatically by a theorem for plain `mu`; G425 derives the needed result.

Put

\[
a_u(n)=\mu(n)n^{-u}.
\]

Abel summation in any residue class gives uniformly for `u\ge0`

\[
\left|\sum_{n\le Y\atop n\equiv r(q)}a_u(n)\right|
\le
\max_{T\le Y}
\left|\sum_{n\le T\atop n\equiv r(q)}\mu(n)\right|,
\tag{425.9}
\]

because the endpoint plus total variation of `t^{-u}` is exactly bounded by one.

There is an exact convolution

\[
\boxed{b_u=c_{R,u}*a_u,}
\tag{425.10}
\]

where `c_{R,u}` is multiplicative, supported on `R`-smooth integers, and

\[
\boxed{
c_{R,u}(p^k)=-(1-p^{-u})p^{-(k-1)u}
\quad(p\le R,k\ge1),
}
\tag{425.11}
\]

with `c_{R,u}(p^k)=0` for `p>R`. Uniformly in `u`,

\[
\sum_d\frac{|c_{R,u}(d)|\tau(d)}d
\ll(\log R)^C.
\tag{425.12}
\]

For a convolution term `n=dm` and progression modulus `q`, let `g=(d,q)`. If the target residue is compatible, the `m` variable lies in one residue class modulo

\[
q'=q/g.
\]

For `d\le X^{1/2}`, the reduced modulus is safely inside the ordinary Möbius-BV range on scale `X/d`; the map from physical `q` to reduced `q'` has at most a divisor-type multiplicity, absorbed by (425.12). Equation (425.9) handles the factor `m^{-u}`.

For `d>X^{1/2}`, Rankin with exponent comparable to `1/log R` gives an exponentially small smooth-number tail, uniformly in `u`.

Consequently, for fixed `A,C,\kappa>0`, `X\ge N^\kappa`, uniformly for `u\ge0`,

\[
\boxed{
\sum_{q\le R^C}
\max_{r\pmod q}\max_{Y\le X}
\left|
\sum_{n\le Y\atop n\equiv r(q)}b_u(n)
\right|
\ll_{A,C,\kappa}
\frac{X}{(\log N)^A}.
}
\tag{425.13}
\]

The external input is only the already-audited plain-Möbius theorem:

- Siebert–Wolke, Corollary 1, original p.328;
- Murty–Vatwani, Proposition 3, journal p.115 / PDF p.5.

Both maximize over **all residue classes**, so nonprimitive classes after the gcd reduction are legal. G425 does not assume a generalized weighted BV theorem.

## 4. True all-low remainder

The complement of the first-high decomposition consists exactly of squarefree `R`-smooth integers. Rankin gives

\[
\Psi(N,R)
\ll N\exp\!\left(-c\frac{\log N}{\log R}\right)(\log R)^C.
\tag{425.14}
\]

For fixed `d\le R` and reflected `y`, the integer `(N-y)/d<N` contains at most one prime factor `p>\sqrt N`; when it exists, `b` is forced. Hence the complete all-low Route166 contribution is

\[
\boxed{O_A(N(\log N)^{-A})}
\tag{425.15}
\]

for every fixed `A`.

Thus the global first-high collapse removes the need for a finite-depth all-low truncation in this macroscopic Route166 application.

## 5. End-to-end Route166 replay

Fix a dyadic high-prime block `s\asymp S`, `S>R`, and `u\ge0`.

### Principal term

Because `s>R` and `d\le R`, `(s,d)=1`. The progression in `\ell` is one possibly nonprimitive residue class modulo `d`. The weighted theorem (425.13) kills the complete low-modulus family **before Cauchy**, with arbitrary logarithmic saving, uniformly in `u`.

### Cauchy and diagonal

Since

\[
|b_u(n)|\le1,
\]

every coefficient-blind `L^2` norm in the Route166 long-variable Cauchy step is no worse than for ordinary Möbius. Keeping both `d_1,d_2` inside the Cauchy step gives the same endpoint harmonic sum

\[
\sum_{d_1,d_2\le R}\frac1{[d_1,d_2]}
\ll(\log R)^3.
\]

Thus the endpoint diagonal is no larger than the certified Route166 bound, with the expected fixed-`u` damping and no new family factor.

### Unequal-prime CRT and nonprimitive compatibility

For `s_1\ne s_2`, put

\[
g=(d_1,d_2),\qquad d_i=g\delta_i,
\qquad W=[d_1,d_2]p_1p_2.
\]

The support compatibility remains literally

\[
\boxed{g\mid N(s_1-s_2).}
\tag{425.16}
\]

The phase remains

\[
\boxed{
\frac\rho W
\equiv
\frac{N}{Ws_1}
+\frac{N(s_1-s_2)}g
\frac{\overline{\delta_1p_1s_2}}
{s_1\delta_2p_2}
\pmod1.
}
\tag{425.17}
\]

No prefix modulus survives, and G425 does not replace (425.16) by a stronger coprimality statement.

### Zero frequency and Bettin–Chandee off-zero term

The four zero-frequency densities remain identical and cancel as

\[
1-1-1+1.
\]

For nonzero frequencies, Bettin–Chandee Theorem 1 (`thm:boundTri`, printed pp.2–3) permits arbitrary complex coefficient sequences. The new arrays have no larger `L^2` norms. The theorem requires reciprocal variables to be coprime and `\vartheta\ne0`; it does not impose a primitive-numerator hypothesis. Its perturbation remark covers the inherited flat phase term in (425.17).

Therefore the complete off-zero power calculation is unchanged.

### Squarefree repair

The first-high identity is used on squarefree `y`, so `s\nmid\ell` must be restored if temporarily removed. For `(s,m)=1`,

\[
\boxed{b_u(sm)=-s^{-u}b_u(m).}
\tag{425.18}
\]

Hence Route166's endpoint-safe two-level repair remains valid: an `s^2` secondary component plus an `O(NR/S^2)` remainder. The secondary component is only smaller, and the absolute remainder is unchanged. In particular, at `S\asymp R`, it is `O(N/R)` up to harmless factors and beats every fixed logarithmic power.

### Frequency normalization

Poisson prefactors and frequency lengths depend on support geometry, not on multiplication of the arithmetic coefficients by `s^{-u}` or `H_R(\ell)^{-u}`. Hence the Route166 frequency normalization is unchanged. The complete `u` restoration costs only `O(1)` by (425.8).

## 6. Endpoint and exact power region

The partition is literal:

- all-low: every prime factor is `\le R`;
- first-high: `s>R`.

There is no equality ambiguity at `s=R`.

For compact

\[
\frac12+\delta_\alpha
\le\alpha\le
\frac{17}{33}-\delta_1,
\]

the inherited Route166 subpower theorem therefore survives the collapse unchanged. Every smooth block supported pointwise on `s>R` is arbitrary-log negligible, including

\[
\boxed{R<s\le2R.}
\tag{425.19}
\]

Together with the all-low estimate (425.15), this exhausts the complete **subpower low end** inside the inherited post-root Route166 geometry.

For fixed positive-power

\[
s\asymp N^\nu,
\]

the hostile replay introduces no new exponent. The certified region remains exactly

\[
\boxed{33\alpha+36\nu<17,}
\qquad
\boxed{\alpha+\nu<\frac8{15},}
\tag{425.20}
\]

with fixed positive margins.

G425 does **not** claim any fixed-power extension beyond (425.20).

## 7. Post-freeze comparison with G413

Only after the independent `PROVISIONAL.md` was frozen did G425 read:

- `outputs/G413/RESULT.md`, SHA-256 `3737248e515a84e57799d4a66cef816d84b438615f9810455da1875b7e0b7734`;
- `outputs/G413/TRACE.md`, SHA-256 `eb44551cd2aee8fa32c4823c05aa3d47d6433e347dba3d23d2e42dc3aac285c0`;
- Route176, SHA-256 `2152659aeebc81c47bf69df9056dc476e0c36ae5f2711c9c84506c08fdf63063`;
- Route177, SHA-256 `a95383668118bc5c7cdbaf3b0a01306e63d9433b664ce72dcc2ecd90a1d36377`.

The duplicate agrees on all substantive points:

1. exact log-size-biased first-high collapse;
2. disappearance of the prefix `c|L` before CRT/Cauchy;
3. scalar `u` separation and the coefficient `b_u`;
4. exact low-prime convolution reducing `b_u` to shifted ordinary Möbius;
5. derivation of weighted low-modulus BV from plain Möbius-BV;
6. Rankin-negligible true all-low branch;
7. unchanged Route166 Cauchy/diagonal/off-zero/squarefree interfaces;
8. unchanged literal `s>R` endpoint and fixed-power polygon.

G425 independently obtains the slightly more flexible statement (425.13) for moduli `q\le R^C`, whereas G413 only needed `q\le R`.

The only adjustment after comparison is the normalization clarification already recorded after (425.8): the actual prime-weighted continuous family has `O(1)` mass. This strengthens the bookkeeping discipline but does not change the theorem or classification.

## 8. Final classification

| Claim | G425 verdict |
|---|---|
| Ordered low-prime recursion sums exactly to first high prime | **PASS / PROVED LEMMA** |
| First-high weight `log s / log H_R(y)` | **PASS / EXACT** |
| Low prefix `c` survives theorem-facing equation | **NO** |
| Scalar integral separation | **PASS / EXACT** |
| Hidden positive-power or logarithmically growing `u` family | **NO; O(1) dyadic mass** |
| `b_u(n)=mu(n)H_R(n)^{-u}` weighted AP input | **PASS; DERIVED FROM PLAIN-MU BV** |
| Nonprimitive AP residues | **SAFE: primary BV theorem is all-residue** |
| True all-low branch | **ARBITRARY-LOG NEGLIGIBLE** |
| Route166 principal/Cauchy/diagonal | **PASS** |
| Zero-frequency cancellation | **PASS / UNCHANGED** |
| Off-zero Bettin–Chandee mapping | **PASS / UNCHANGED** |
| Squarefree repair | **PASS / UNCHANGED OR SMALLER** |
| Frequency normalization | **PASS / UNCHANGED** |
| Literal `s>R`, including `(R,2R]` | **PASS** |
| Fixed-power polygon | **UNCHANGED: (425.20)** |
| Complete subpower low end inside inherited Route166 compact post-root cells | **DELETED** |
| Fixed-power high exits outside (425.20) | **OPEN** |
| Route119 / H4 / H5 | **OPEN / DISTINCT** |
| Goldbach conjecture | **OPEN** |

**Overall hostile-duplicate classification: PASS.**

This upgrades G413/Route176's specific prefix-CRT mechanism from a single-child candidate to an independently reproduced end-to-end Route166 attachment. It remains a local theorem inside the already-certified Route166 exponent geometry, not a proof of binary Goldbach.
