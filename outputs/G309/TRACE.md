# G309 TRACE — signed slope aggregate without b-localization

Date: 2026-08-30
Durable child: `goldbach-g309-260830`
Logical session: `s_be1ab907d5827851cbbf5bd5`
Run: `r_4362e5b75c57d86e73bf7de6`

## 0. Discipline and provenance

Task: attack the Route111 residual

\[
\sum_b (\log b)\sum_a \mu(a)\mu(N-ab)
\]

as one signed, nonlocalized slope aggregate. No per-`b` theorem and no positive `b`-second moment is allowed to substitute for the requested mechanism.

Read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G309.md`;
- `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`;
- current parent Routes116--126.

No sibling G3xx `RESULT.md` or `TRACE.md` was read. No Lean/lake command and no Git push/reset/clean/rebase was used. Project writes are confined to `outputs/G309`.

A concurrency recheck found that Routes123--125 changed while the literature audit was running. They were reread after the change. Current hashes used in this child include:

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- G309 packet: `9cd29380c26289ba60210c7ce0f3cc161338c7df42825d3f49b1984fe5dcc9be`;
- Route111: `fd13a3e30755e0222c2b477323a76a60b358bceda04ff275ae018334fa1e85ea`;
- Route122: `1370455d5a8841fde8fab1c2cb4c6e11b13185162fd34378752960187f20c801`;
- Route123 current: `2e2695554de60a9cb3ca008c9dfdca848497d2954b2b099e3e712b6e3cab14d5`;
- Route124 current: `81dd5ecb3d0a811a1e9f39d1c779571068ee960e1a56e8665b18d73d54d2d8b0`;
- Route125 current: `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`;
- Route126: `41caade004bc47cdfbe41436e2476382cc5d2db4f47a066aac678aaab6f59229`.

The current Route126 map names G309's intended possibility as H3: one exact non-localization-stable signed slope aggregate, with cross-slope cancellation exposed before squaring.

---

## 1. Starting point and notation

Let

\[
L=\log N,\qquad R=\exp((\log\log(3N))^3).
\]

Route111 deletes the original high-divisor collar through

\[
Q=Q_{\rm BV}=N^{1/2}L^{-B}
\]

for sufficiently large `B=B(A)`, leaving exactly

\[
\mathcal R_Q(N)
=\sum_{b\ge 2}(\log b)
 \sum_{\substack{a>Q\\ab<N-R}}
 \mu(a)\mu(N-ab).
\tag{1.1}
\]

All sums below are finite. The `b=1` term is identically zero because `log 1=0`.

Define

\[
F_Q(x)=\sum_{\substack{a\mid x\\a>Q}}\mu(a)\log(x/a),
\qquad
G_Q(x)=\sum_{\substack{a\mid x\\a\le Q}}\mu(a)\log(x/a).
\tag{1.2}
\]

Changing variables `x=ab`, `y=N-x` gives the already exact Route117-style nonlocal reassembly

\[
\boxed{
\mathcal R_Q(N)=\sum_{\substack{x+y=N\\y>R}}F_Q(x)\mu(y).
}
\tag{1.3}
\]

No `b`-localization and no Cauchy inequality has occurred.

---

## 2. Exact cross-b cancellation: it is precisely `mu * log = Lambda`

Coefficientwise,

\[
F_Q(x)+G_Q(x)
=\sum_{a\mid x}\mu(a)\log(x/a)
=(\mu*\log)(x)
=\Lambda(x).
\tag{2.1}
\]

Thus

\[
\boxed{F_Q(x)=\Lambda(x)-G_Q(x).}
\tag{2.2}
\]

This is the decisive nonlocal slope identity. The cancellation among different divisor/slope presentations `x=ab` is real and occurs before any positive norm, but its exact output is the von Mangoldt coefficient. In particular the original `mu(a)` sign is not converted into a new oscillatory family; it is compressed into `Lambda(x)`.

Substituting (2.2) into (1.3),

\[
\mathcal R_Q(N)
=\sum_{\substack{x+y=N\\y>R}}\Lambda(x)\mu(y)
-\sum_{\substack{x+y=N\\y>R}}G_Q(x)\mu(y).
\tag{2.3}
\]

The second term is exactly the low-`a` collar written back in the original variables:

\[
\sum_{\substack{x+y=N\\y>R}}G_Q(x)\mu(y)
=
\sum_{a\le Q}\mu(a)
\sum_{\substack{b\ge1\\ab<N-R}}(\log b)\mu(N-ab).
\tag{2.4}
\]

Therefore the same maximal Möbius-Bombieri--Vinogradov theorem that underlies Route111 estimates it directly.

---

## 3. Low-a error, with all family counts restored

For fixed `a`, put `n=N-ab`. Then `n\equiv N\pmod a` and the weight

\[
w_a(n)=\log\frac{N-n}{a}
\]

has endpoint size plus total variation `O(L)` on the relevant interval. Abel summation gives

\[
\left|
\sum_{\substack{b\ge1\\ab<N-R}}(\log b)\mu(N-ab)
\right|
\ll
L\max_{t\le N}
\left|
\sum_{\substack{n\le t\\n\equiv N\pmod a}}\mu(n)
\right|.
\tag{3.1}
\]

Murty--Vatwani Proposition 3 is maximal in the endpoint and maximizes over **all** residue classes `a (mod q)`; no reduced-residue condition is present. Choose its logarithmic exponent with one spare `L` for (3.1), and choose `B` so that `Q<=N^{1/2}L^{-B}` lies in its modulus range. Then for every fixed desired `A`,

\[
\boxed{
\sum_{\substack{x+y=N\\y>R}}G_Q(x)\mu(y)
=O_A(NL^{-A}).
}
\tag{3.2}
\]

There is no dyadic `b` family-count loss: the slope family was reassembled exactly before this estimate. The only explicit analytic cost is the `O(L)` Abel variation, absorbed by asking Proposition 3 for a spare logarithm.

The omitted endpoint `1<=y<=R` in the prime--Möbius convolution costs only

\[
\left|\sum_{1\le y\le R}\mu(y)\Lambda(N-y)\right|
\le R L
=N^{o(1)}L=o(N/L).
\tag{3.3}
\]

Combining (2.3), (3.2), and (3.3) gives the main G309 lemma:

\[
\boxed{
\mathcal R_Q(N)
=
\sum_{1\le y<N}\mu(y)\Lambda(N-y)
+O_A(NL^{-A})+O(RL).
}
\tag{3.4}
\]

The right side is exactly the fixed-target `q=1` reflected prime--Möbius face `S_1(N)` of Route118, up to the harmless convention at the endpoints.

Classification of (3.4): algebraic part **proved_lemma**; the arbitrary-log low-`a` estimate is **literature-dependent** on the independently rechecked maximal Möbius-BV theorem.

---

## 4. Finite checker

A dependency-free Python check was run as bug detection only, not as a proof input.

It represented logarithms formally in a prime-log basis and verified

\[
\sum_{a\mid x}\mu(a)\log(x/a)=\Lambda(x)
\]

for `x<=100`, and verified exact splitting into `a<=Q` plus `a>Q` for every `Q<12` in that range. It also numerically verified

\[
\text{direct double sum}
=\sum_{x+y=N}F_Q(x)\mu(y)
=\sum_{x+y=N}\Lambda(x)\mu(y)-\sum_{x+y=N}G_Q(x)\mu(y)
\]

for every even `N<=80` and `Q<=7`.

Output:

`formal divisor identity: PASS n<=100, all Q<12`

`nonlocalized slope regrouping: PASS even N<=80, Q<=7`

---

## 5. Fourier stress test

Define finite additive transforms on `[1,N)` by

\[
\widehat f(\alpha)=\sum_{n<N}f(n)e(n\alpha).
\]

The exact additive convolution form gives

\[
\mathcal R_Q(N)
=
\int_0^1\widehat{F_Q}(\alpha)\widehat\mu(\alpha)e(-N\alpha)\,d\alpha
+O(RL).
\tag{5.1}
\]

By (2.2)--(3.2), this is, to arbitrary logarithmic error,

\[
\boxed{
\int_0^1\widehat\Lambda(\alpha)\widehat\mu(\alpha)e(-N\alpha)\,d\alpha.
}
\tag{5.2}
\]

So Fourier does preserve the full signed slope aggregate, but after the exact divisor compression there is **no slope variable left to average**. It is simply the Fourier coefficient at the adversarial fixed target `N` of the prime--Möbius additive convolution.

A coefficient-blind Parseval/Cauchy bound is far too large. Elementarily,

\[
\sum_{n<N}\Lambda(n)^2\le NL^2,
\qquad
\sum_{n<N}\mu(n)^2\le N,
\]

so

\[
\int_0^1|\widehat\Lambda\widehat\mu|
\le \|\widehat\Lambda\|_2\|\widehat\mu\|_2
\le NL.
\tag{5.3}
\]

The target is `o(N/L)`, hence this loses at least `L^2` relative to the needed scale. Even combining arbitrary-log uniform exponential-sum cancellation for Möbius with the elementary `L^1<=L^2` estimate for `Lambda` does not repair the power mismatch: a bound of the schematic form `sup |mu_hat| <<_C N L^{-C}` yields at best `N^{3/2}L^{1-C}`, whose ratio to `N/L` is `N^{1/2}L^{2-C}->infinity` for every fixed `C`.

This is a quantitative no-go for ordinary one-dimensional Fourier norm bounds, not a no-go for a future theorem exploiting the joint prime--Möbius structure in (5.2).

---

## 6. Mellin stress test

For `Re s>1`, the full divisor/slope coefficient has Dirichlet series

\[
\sum_{x\ge1}\frac1{x^s}
\sum_{ab=x}\mu(a)\log b
=
\left(\sum_a\frac{\mu(a)}{a^s}\right)
\left(\sum_b\frac{\log b}{b^s}\right)
=
\frac1{\zeta(s)}(-\zeta'(s))
=-\frac{\zeta'(s)}{\zeta(s)}.
\tag{6.1}
\]

Thus Mellin diagonalization exposes exactly the same fact as (2.1): the signed slope aggregate is the von Mangoldt function. Near `s=1`, `-zeta'/zeta` has the prime pole rather than a zero. There is therefore no analogue of Route120's selector harmonic zero in this slope variable.

For the sharp high-`a` part,

\[
\left(\sum_{a>Q}\frac{\mu(a)}{a^s}\right)(-\zeta'(s))
=
-\frac{\zeta'(s)}{\zeta(s)}
-
\left(\sum_{a\le Q}\frac{\mu(a)}{a^s}\right)(-\zeta'(s)),
\tag{6.2}
\]

which is the Mellin version of `F_Q=Lambda-G_Q`. The second term is precisely the BV-controlled collar. Mellin therefore gives an exact compression, not a small signed moment. It also does not diagonalize the additive reflection `mu(N-x)`.

---

## 7. Additive reciprocity / dispersion audit

There are two mutually exclusive ways to proceed from `ab+y=N`.

1. **Keep all slopes together.** Reassemble by `x=ab`. Then (2.1) is exact and the whole `b` family disappears into `Lambda(x)`. This is G309's requested sign-preserving, pre-Cauchy route, and it lands at H2.
2. **Create a reciprocal family before full reassembly.** One must introduce gcd/quotient variables, smooth scale localization and Poisson/reciprocity. The current parent Routes124/125 are precisely such theorem-facing architectures. Route124's attachment is now strategically redundant for its literal endpoint block; Route125's off-zero polygon is hostile-certified but still has the large-`M` short-`f` region and a zero-mode issue/candidate under separate audit. These are localized reciprocal mechanisms, not a theorem for the single global nonlocalized slope aggregate.

Ordinary dispersion across slopes would square the `b` family and produce a positive `(b_1,b_2)` moment. That is deliberately not used here: Route126's positive-quadraticization guardrail says such a step either exposes the `b=2` atom or loses the two Möbius signs at an unaffordable scale.

No gcd layer or Poisson zero mode is hidden in (3.4): the divisor reassembly is coefficientwise exact. The only endpoints are the explicit `y<=R` terms in (3.3).

---

## 8. Primary-source ledger

### 8.1 External theorem actually used

**M. Ram Murty and Akshaa Vatwani, _A remark on a conjecture of Chowla_, J. Ramanujan Math. Soc. 33(2) (2018), 111--123.** Local primary PDF SHA-256 `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`.

Exact result: **Proposition 3, journal p.115 (PDF p.5)**, visually checked from the rendered primary page. For every `A>0` there is `B>0` such that the sum over `q<=x^{1/2}/(log x)^B` of

\[
\max_{a\pmod q}\max_{y\le x}
\left|\sum_{n\le y,\ n\equiv a\pmod q}\mu(n)\right|
\]

is `ll x/(log x)^A`.

Hypothesis audit:

- coefficients: exactly Möbius `mu(n)`;
- residue classes: maximum over **all** `a mod q`, so nonprimitive residues are allowed;
- endpoint: maximum over every `y<=x`;
- averaging variable: modulus `q` up to square-root/log collar;
- fixed target: our residue `N mod a` may depend on the adversarial fixed `N` because the theorem maximizes over residue classes;
- family count: one modulus sum; the additional G309 weight costs only an Abel variation `O(log N)`.

### 8.2 Closest current polynomial theorem: MRTTZ, not applicable

**K. Matomäki, M. Radziwill, T. Tao, J. Teräväinen, T. Ziegler, _Higher uniformity of bounded multiplicative functions in short intervals on average_, arXiv:2007.15644v3 / Annals of Mathematics 197 (2023).** Primary PDF inspected; downloaded copy SHA-256 `fef1a239e616f40c57aa45e7df3397aebe880cde8ce5763acb815a24a171f6aa`.

- **Theorem 1.10, PDF p.10**: averages products `lambda(n+P_i(m))` over a macroscopic common shift `n` and short polynomial parameters `m`, with an absolute value outside the `n` average; multivariate polynomial parameter is allowed.
- **Theorem 1.12, PDF p.11**: analogous common-shift average with one Liouville factor and von Mangoldt factors.
- no residue-class primitivity issue: these are polynomial-value theorems rather than AP theorems.

Failure of mapping: setting the common shift to `n=a` would require

\[
N-ab=n+P(b),
\]

but the left side has coefficient `-b` on `n`, whereas the theorem requires coefficient `+1` independent of the parameter. Freezing `n=N` removes the indispensable common-shift average. Replacing `n` by `ab` makes the first factor `mu(n/b)` with a `b`-dependent divisibility constraint, outside the theorem's fixed functions of `n+P_i(b)`.

Hence MRTTZ does not supply an every-fixed-`N` estimate for (3.4) or the original G309 slope sum.

### 8.3 Closest quantitative theorem: MTW, still not applicable

**L. Matthiesen, J. Teräväinen, M. Wang, _Quantitative asymptotics for polynomial patterns in the primes_, arXiv:2405.12190v2** (the current parent Route122 records the 2026 Mathematika publication). Primary PDF inspected; downloaded copy SHA-256 `33f98e88be5b8e015d6b4e53b1579505d79f134e1ac0c2066c1ab1e8b4c414a0`.

- **Theorem 1.1, PDF p.2**: quantitative prime patterns `Lambda(n+P_i(m))` for fixed one-variable polynomials, with arbitrary-log error and a full `n,m` average.
- **Theorem 1.2, PDF pp.2--3**: quantitative Möbius polynomial patterns, again with a common additive shift.
- **Proposition 3.1, PDF p.6**: a generalized von Neumann estimate for
  \[
  N^{-d-1}\sum_{n,m}\theta(m)f_0(n)\prod_j f_j(n+P_j(m)),
  \]
  where `|theta(m)|<=1`. Coefficients of the `P_j` must be fixed/comparable as stated, with leading coefficient `|c_k|<=N^eta`; the controlling norm is a `U^s` norm of one fixed `f_j`.

The arbitrary `theta(m)` means a normalized `log b` weight could be absorbed. The obstruction is therefore **not** the logarithmic slope weight. It is the geometry: `N-ba` has a parameter-dependent coefficient on the putative common shift. Proposition 3.1 cannot be specialized to one adversarial `N` by removing its `n` average, nor can its fixed translates represent `N-bn`.

Thus the strongest audited quantitative common-shift theorem also does not match G309.

---

## 9. Conclusion of the exploration

G309 does expose genuine cross-`b` cancellation before Cauchy, but it is exactly the elementary divisor cancellation

\[
\mu*\log=\Lambda.
\]

After the certified square-root Möbius-BV collar this gives the asymptotic equivalence (3.4) between the H1 nonlocalized slope aggregate and the H2 fixed-target prime--Möbius face. Fourier and Mellin make this equivalence more transparent but create no new averaging family. Current common-shift polynomial/Gowers theorems do not accommodate the parameter-dependent dilation `N-ba` at one prescribed target.

This is a **negative theorem-interface certificate**, not an impossibility theorem for every conceivable H3 mechanism. A future H3 theorem would have to exploit the prime--Möbius convolution itself (or another transformation not equivalent to the divisor reassembly) while retaining every fixed `N` and without localization-stable positive quadraticization.

Goldbach remains **OPEN**.

---

## 10. Finalization evidence

- `RESULT.md` was finalized and then set read-only before hashing.
- Frozen RESULT SHA-256: `2ae32d9a6343f8ddfbd9aa15aaf08efd9535b018e9d9d5737dd20a1c35d5daf6`.
- Intended final child write set: exactly `outputs/G309/RESULT.md` and `outputs/G309/TRACE.md`.
- Child-owned temporary primary-source copies/renderings were deleted before final scope validation.
- No Lean/lake command was run. No Git push/reset/clean/rebase was run.
