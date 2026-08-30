# G225 RESULT — hostile exact-algebra audit of Route102

Date: 2026-08-30
Durable child: `goldbach-g225-260830`

## Verdict

**PASS WITH PRECISE REPAIRS.** The core Route102 truncated Möbius–log compression is exact. Starting from the definitions, I independently rederived

\[
Q_R=(\mu 1_{>R})*\log=\Lambda-(M_R*\Lambda),
\qquad
M_R=(\mu 1_{\le R})*\mathbf 1,
\]

the divisor form, the high-prime recursion, the large-prime/small-total-cofactor collar including repeated powers of the large prime, the strict high-high regrouping, its `M_R`–`Lambda` expansion, and the Route086 centered `d=1` boundary term.

No counterexample exists to the main identities in the tested finite range, and the proofs below are coefficientwise exact for arbitrary real `R>=1`; they do not require `R` to be an integer.

Two repairs are required:

1. Route102 equation (102.27) must be stated with **`p || m`** (equivalently `v_p(m)=1`) or after first replacing `m` by `rad(m)`. If it is read as valid when `p^2|m`, it is false. Explicit counterexample:
   \[
   R=3,\quad m=4,\quad p=2:
   \]
   \[
   M_3(4)=0,
   \qquad
   M_3(2)-M_{3/2}(2)=0-1=-1.
   \]
2. The compressed kernels are literally **von-Mangoldt / prime-power kernels**, not pure-prime kernels. Proper prime powers are retained exactly by `Lambda` and must not be dropped without a separate error estimate.

The Route102 scope warning about a large prime factor of the **total additive summand** rather than the original Möbius modulus is essential and correct.

Goldbach remains **OPEN**.

## 1. Exact truncated convolution

Define

\[
\mu_{\le R}(d)=\mu(d)1_{d\le R},
\qquad
\mu_{>R}=\mu-\mu_{\le R},
\]

\[
Q_R(n)=\sum_{\substack{a\mid n\\a>R}}\mu(a)\log(n/a),
\qquad
M_R(m)=\sum_{\substack{d\mid m\\d\le R}}\mu(d).
\]

Using the exact arithmetic identity

\[
\log=\mathbf 1*\Lambda,
\]

and `mu*1=delta_1`, associativity of finite Dirichlet convolution gives

\[
\begin{aligned}
Q_R
&=(\mu-\mu_{\le R})*\log\\
&=\mu*(\mathbf 1*\Lambda)-(\mu_{\le R}*\mathbf 1)*\Lambda\\
&=\Lambda-M_R*\Lambda.
\end{aligned}
\]

Thus for every positive integer `n`,

\[
\boxed{
Q_R(n)=\Lambda(n)-\sum_{m\mid n}M_R(m)\Lambda(n/m)
}
\]

and because `M_R(1)=1`,

\[
\boxed{
Q_R(n)=-\sum_{\substack{m\mid n\\m>1}}M_R(m)\Lambda(n/m).
}
\]

No convergence, distribution theorem, or primality heuristic is involved.

## 2. Support and cutoff facts

The strict/non-strict endpoints are exactly complementary for integer divisors even when `R` is nonintegral.

- `M_R(1)=1`.
- If `1<m<=R`, every divisor of `m` is `<=R`, hence
  \[
  M_R(m)=\sum_{d\mid m}\mu(d)=0.
  \]
- Consequently `Q_R(n)=0` for every integer `n<=R`.
- If `m>R` is `R`-rough, the only divisor `<=R` is `1`, hence `M_R(m)=1`.
- If `m=p^k s` with `p>R`, `1<s<=R`, then no divisor containing `p` is `<=R`; therefore
  \[
  M_R(p^k s)=\sum_{d\mid s}\mu(d)=0.
  \]
  The condition `(p,s)=1` is automatic because `s<=R<p`.
- Since only squarefree divisors contribute,
  \[
  \boxed{M_R(m)=M_R(\operatorname{rad}m)}.
  \]
  This is the clean way to handle repeated prime powers in the boundary coefficient.

Non-squarefree factors do not create hidden multiplicities: they are present as ordinary divisors, but every divisor with a repeated prime has Möbius weight zero.

## 3. High-prime recursion

Let `p>R` be prime, `(p,m)=1`, and `m>1`. Split divisors of `pm` according to whether they contain `p`.

Divisors not containing `p` contribute

\[
Q_R(m)+\log p\sum_{\substack{d\mid m\\d>R}}\mu(d).
\]

Divisors containing `p` are `pd` with `d|m`; because `(p,d)=1`, `mu(pd)=-mu(d)`, so they contribute

\[
-\sum_{d\mid m}\mu(d)\log(m/d)=-\Lambda(m).
\]

Since `m>1`,

\[
\sum_{\substack{d\mid m\\d>R}}\mu(d)
=-\sum_{\substack{d\mid m\\d\le R}}\mu(d)
=-M_R(m).
\]

Therefore

\[
\boxed{
Q_R(pm)=Q_R(m)-\Lambda(m)-\log p\,M_R(m).
}
\]

The adjective “largest-prime recursion” is unnecessary: the proof requires only `p>R` and `(p,m)=1`, not that `p` be the largest prime factor of `pm`.

For `m=1`, the cancellation `sum_{d|m}mu(d)=0` is unavailable, and separately

\[
Q_R(p)=0.
\]

## 4. Large-prime / small-total-cofactor collar, including prime powers

Let `p>R`, `1<m<=R`, and `k>=1`. Since `p>m`, `(p,m)=1` automatically.

In

\[
Q_R(p^k m)=\sum_{\substack{a\mid p^k m\\a>R}}\mu(a)\log\frac{p^k m}{a},
\]

any nonzero Möbius divisor `a>R` must contain `p` exactly once, so write `a=pd` with `d|m`. Then

\[
\begin{aligned}
Q_R(p^k m)
&=-\sum_{d\mid m}\mu(d)
\left((k-1)\log p+\log(m/d)\right)\\
&=-(k-1)\log p\sum_{d\mid m}\mu(d)
  -\sum_{d\mid m}\mu(d)\log(m/d)\\
&=-\Lambda(m),
\end{aligned}
\]

because `m>1`.

Hence

\[
\boxed{Q_R(p^k m)=-\Lambda(m)\qquad(1<m\le R).}
\]

This handles arbitrary repeated powers of the large prime. In particular:

- if the small total cofactor `m` is not a prime power, `Q_R(p^k m)=0` exactly;
- if `m=q^j` is a small prime power, `Q_R(p^k q^j)=-\log q`;
- for `m=1`,
  \[
  \boxed{Q_R(p^k)=-(k-1)\log p,}
  \]
  so a pure large-prime power is the separate exception.

The word **total** is indispensable. Here `p` is a prime factor of the complete summand `n=p^k m`. Nothing in this collar says that `p` belonged to the original Möbius modulus `a` before the divisor representations were recombined.

## 5. Exact strict-high-high regrouping

For the ordinary log–log strict-high-high packet

\[
\mathcal H_R^{(0)}(N)
=\sum_{\substack{ab+cd=N\\a>R,\ c>R}}
\mu(a)\mu(c)\log b\log d,
\]

put `x=ab`, `y=cd`. For fixed `x`, every ordered factorization `(a,b)` with `a>R` corresponds to exactly one divisor `a|x`, with `b=x/a`. Therefore

\[
\sum_{\substack{ab=x\\a>R}}\mu(a)\log b=Q_R(x),
\]

and similarly for `y`.

There is no missing symmetry factor and no double counting: the original sum is over ordered pairs `(a,b)` and `(c,d)`, while each divisor determines exactly one complementary factor.

Thus

\[
\boxed{
\mathcal H_R^{(0)}(N)=\sum_{x+y=N}Q_R(x)Q_R(y).
}
\]

The boundary cases are automatic:

- `b=1` contributes `log 1=0` and is retained harmlessly inside `Q_R`;
- `d=1` similarly vanishes in the ordinary packet;
- non-squarefree `a` or `c` have Möbius weight zero;
- repeated prime powers in `x,y` are represented through their ordinary divisor sets, with no combinatorial multiplicity beyond one occurrence per divisor.

## 6. Exact `M_R`–`Lambda` expansion

Using

\[
Q_R(x)=-\sum_{\substack{m_1\mid x\\m_1>1}}M_R(m_1)\Lambda(x/m_1)
\]

on both sides, write `x=m_1r`, `y=m_2s`. The two minus signs cancel and the divisor/quotient parametrization is bijective, giving

\[
\boxed{
\mathcal H_R^{(0)}(N)
=
\sum_{m_1,m_2>1}M_R(m_1)M_R(m_2)
\sum_{\substack{r,s\ge1\\m_1r+m_2s=N}}
\Lambda(r)\Lambda(s).
}
\]

This is exact and finite.

The inner weights are von Mangoldt weights. Therefore `r,s` may be primes **or proper prime powers**. Calling this a “prime–prime kernel” is acceptable only as shorthand if the prime-power support is explicitly retained.

## 7. Route086 centered atom

Route086 has

\[
G_N(d)=\log d+\mathfrak S(N)1_{d=1}.
\]

For fixed total `y=cd`, define

\[
Q_R^G(y)=\sum_{\substack{c\mid y\\c>R}}\mu(c)G_N(y/c).
\]

The extra atom occurs iff `d=y/c=1`, equivalently `c=y`; the strict high condition then requires `y>R`. Hence

\[
\boxed{
Q_R^G(y)=Q_R(y)+\mathfrak S(N)\mu(y)1_{y>R}.
}
\]

This endpoint is exact even for noninteger `R`. If `y` is non-squarefree, the centered term vanishes automatically because `mu(y)=0`.

Consequently the asymmetric Route086 packet is

\[
\boxed{
\mathcal H_R(N)
=\sum_{x+y=N}Q_R(x)Q_R^G(y)
=\mathcal H_R^{(0)}(N)+\mathfrak S(N)\mathcal E_R(N),
}
\]

with

\[
\mathcal E_R(N)=\sum_{\substack{x+y=N\\y>R}}Q_R(x)\mu(y).
\]

Substitution of the boundary form for `Q_R` yields

\[
\boxed{
\mathcal E_R(N)
=-\sum_{m>1}M_R(m)
\sum_{\substack{r,y\ge1\\mr+y=N\\y>R}}
\Lambda(r)\mu(y).
}
\]

Again, this is literally a **von-Mangoldt/prime-power–Möbius** shifted kernel.

## 8. Repair of the `M_R` recursion

Route102 writes a Buchstab-type identity of the form

\[
M_R(m)=M_R(m/p)-M_{R/p}(m/p).
\]

The exact hypothesis is

\[
\boxed{p\parallel m.}
\]

Indeed, writing `m=pn` with `(p,n)=1`, squarefree divisors of `m` split disjointly into `e|n` and `pe` with `e|n`, giving

\[
M_R(m)
=\sum_{\substack{e\mid n\\e\le R}}\mu(e)
-
\sum_{\substack{e\mid n\\e\le R/p}}\mu(e)
=M_R(n)-M_{R/p}(n).
\]

If `p^2|m`, the naive split is not valid because `pe` can contain `p^2`, where `mu(pe)=0` is not equal to `-mu(e)`.

A repetition-safe formulation is

\[
M_R(m)=M_R(\operatorname{rad}m),
\]

followed by, for `p|rad(m)`,

\[
\boxed{
M_R(m)
=M_R\!\left(\frac{\operatorname{rad}m}{p}\right)
-M_{R/p}\!\left(\frac{\operatorname{rad}m}{p}\right).
}
\]

This is the corrected canonical threshold-crossing recursion.

## 9. Independent finite audit

A separate checker was written at

`outputs/G225/independent_check.py`.

It does **not** import or reuse `audit/route102_truncated_mu_log_check.py`. To avoid floating-point masking, it represents every logarithm exactly as a formal integer combination of the basis symbols `log p`, and every log–log product as a formal quadratic monomial.

It checks:

- direct `Q_R` against both `Lambda-M_R*Lambda` and the `m>1` divisor formula;
- support facts for `M_R` and `Q_R`;
- the high-prime recursion;
- `Q_R(p^k m)=-Lambda(m)` for small total cofactors, including repeated `p` powers;
- `Q_R(p^k)=-(k-1)log p`;
- direct four-variable `H_R^(0)` against `sum Q_R(x)Q_R(y)`;
- the complete `M_R`–`Lambda` expansion;
- the Route086 centered regrouping and its boundary kernel;
- integer and noninteger cutoffs `R`;
- validity of the `M_R` recursion when `p||m`;
- explicit failure of the naive repeated-prime extension at `(R,m,p)=(3,4,2)`.

The preserved checker passes.

## 10. Scope relative to Routes086/100/101 and G219

G225 certifies the **algebraic** Route102 coordinate change. The further statement that the strict-high-high Route086 packet represents the centered minor remainder up to arbitrary-log error uses Route100 together with its G219-audited analytic low-boundary theorem; that analytic theorem is an imported dependency here, not re-proved by this exact-algebra audit.

I independently spot-checked the Murty–Vatwani primary source used by G219. The cached PDF hash is

`8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`,

and Proposition 3 on PDF page 5 has the all-residue-class, maximal-`y`, square-root-level Möbius Bombieri–Vinogradov statement recorded by G219.

Route101's `N`-scale opposite-parity mass is therefore not contradicted: Route102 cancels those divisor representations inside `Q_R` **before** absolute values are taken.

## Classification

- `Q_R=Lambda-M_R*Lambda`: **EXACT / PROVED**.
- Equivalent `m>1` divisor formula: **EXACT / PROVED**.
- Strict endpoint/support facts: **EXACT / PROVED**, including noninteger `R`.
- High-prime recursion: **EXACT / PROVED**; no largest-prime hypothesis needed.
- Large-prime/small-total-cofactor collar including repeated large-prime powers: **EXACT / PROVED**.
- Pure large-prime-power formula: **EXACT / PROVED**.
- Strict-high-high regrouping: **EXACT / PROVED** with ordered multiplicities checked.
- `M_R`–`Lambda` double boundary expansion: **EXACT / PROVED**.
- Route086 centered atom and shifted boundary kernel: **EXACT / PROVED**.
- Route102 (102.27) as a `p||m` recursion: **EXACT / PROVED**.
- Any extension of (102.27) to `p^2|m` without radicalization: **REFUTED** by `(R,m,p)=(3,4,2)`.
- Replacement of von Mangoldt kernels by pure-prime kernels without controlling proper prime powers: **NOT LEGAL**.
- Inference from a large prime factor of the total product to a large prime in the original modulus: **NOT LEGAL**.
- Analytic control of the resulting boundary kernels at Goldbach scale: **OPEN**.
- Goldbach conjecture: **OPEN**.
