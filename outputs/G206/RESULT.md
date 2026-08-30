# G206 RESULT — complete prime–prime cell

## Verdict

**Positive.** For the complete prime–prime cell
\[
p,q\asymp P=N^t,\qquad b,d\asymp D=N^{1-t},\qquad pb+qd=N,
\]
there is a nonempty post-Bettin–Chandee interval in which the full family-restored **off-zero / centered Poisson discrepancy** is `o(N/log N)`:
\[
\boxed{\frac{17}{33}<t<\frac{12}{23}}.
\]
Its exact width is
\[
\frac{12}{23}-\frac{17}{33}=\frac5{759}>0.
\]
Numerically,
\[
0.515151\ldots<t<0.521739\ldots .
\]

The decisive input is Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. **156.4** (2012), Theorem 2, whose outer sum already averages over the **complete modulus family**. This avoids the fatal outer-family loss in pointwise trace-function estimates.

## 1. Exact reduction

For distinct primes `p,q`, `(p,q)=1` and
\[
d\equiv N\bar q\pmod p.
\]
Poisson summation in `d` gives
\[
\sum_{d\equiv N\bar q\,(p)}F_{p,q}(d)
=\frac1p\sum_{h\in\mathbb Z}\widehat F_{p,q}(h/p)e_p(Nh\bar q).
\]
The `h=0` term is **retained**. For the nonzero frequencies,
\[
|h|\ll HN^\varepsilon,
\qquad
H=\frac{P}{D}=N^{2t-1},
\qquad
\frac1p\widehat F_{p,q}(h/p)
=\frac{D}{P}\,W_{p,h}(q/P),
\]
with normalized smooth weights of `log(N)^O(1)` sup norm and total variation. Hence
\[
E_{pp}^{\ne0}
\ll
\frac{D}{P}
\sum_{0<|h|\ll HN^\varepsilon}
\sum_{p\asymp P\atop p\ {m prime}}
\left|
\sum_{q\asymp P\atop q\ {m prime}}
W_{p,h}(q/P)e_p(Nh\bar q)
\right|
\log(N)^{O(1)}.
\tag{1}
\]
The diagonal `p=q` forces `p\mid N`; since `p>N^{1/2}`, at most one such prime occurs. Likewise `(Nh,p)>1` can occur only for at most one `p\mid N`, because `|h|<P` in this range. These exceptional pieces are negligible by trivial estimates.

## 2. Baker's theorem matches the complete family

Baker Theorem 2 states, with
\[
S_q(a;x)=\sum_{x<r\le2x\atop r\ {m prime},\ (r,q)=1}e(a\bar r/q),
\]
that for `Q^{1/2}\le x\le2Q`,
\[
\boxed{
\sum_{q\asymp Q}\max_{(a,q)=1}|S_q(a;x)|
\ll
\left(Q^{11/10}x^{4/5}+Qx^{11/12}\right)Q^\varepsilon .
}
\tag{2}
\]
The proof of Theorem 2 also works with the interval sum `S_q(a;x,\beta)` on `(x,(1+\beta)x]` (equation (3.1)); partial summation therefore supplies the fixed smooth dyadic weights in (1) with only `log(N)^O(1)` cost.

Apply (2) with
\[
Q=x=P,\qquad a=Nh.
\]
Because Baker already sums over every modulus `p\asymp P`, restricting the outer family to prime `p` only decreases the left side. Thus, uniformly for every admissible nonzero `h`,
\[
\sum_{p\asymp P\atop p\ {m prime}}
\left|
\sum_{q\asymp P\atop q\ {m prime}}
W_{p,h}(q/P)e_p(Nh\bar q)
\right|
\ll
P^{23/12+\varepsilon}\log(N)^{O(1)},
\tag{3}
\]
since `P^{23/12}` dominates `P^{19/10}`.

Restoring the whole frequency family in (1) now costs `H`, but the Poisson amplitude contributes exactly `D/P=H^{-1}`. Therefore
\[
\boxed{
E_{pp}^{\ne0}
\ll
P^{23/12+o(1)}
=N^{(23/12)t+o(1)}.
}
\tag{4}
\]
There is no missing `#\{p\}`, `#\{q\}`, or `#\{h\}` factor in (4).

For every fixed `t<12/23`, (4) is `N^{1-\delta}` for some `\delta(t)>0`, hence
\[
E_{pp}^{\ne0}=o(N/\log N).
\]
Combining with Route094's left endpoint gives the asserted new interval
\[
\boxed{17/33<t<12/23}.
\]

## 3. Exact first mismatch after the new interval

At `Q=x=P`, Baker's two terms are
\[
P^{19/10}\quad\text{and}\quad P^{23/12}.
\]
The first alone would remain useful up to `t<10/19`, but the second dominates. It reaches `N` exactly when
\[
\frac{23}{12}t=1
\quad\Longleftrightarrow\quad
\boxed{t=\frac{12}{23}}.
\]
Thus the **first quantitative theorem mismatch above the positive strip** is Baker Theorem 2's term
\[
\boxed{Qx^{11/12}}.
\]
At `t=12/23` the unavoidable `P^\varepsilon` / polylogarithmic losses also rule out the desired `o(N/log N)` endpoint estimate.

A suitable next theorem would need an improved complete-modulus average, for example a replacement of `Qx^{11/12}` by `Qx^{11/12-\delta}` in the balanced `x\asymp Q` range (or an equivalent gain exploiting the prime-modulus subfamily).

## 4. Why the other requested interfaces do not supersede this

- **Bettin–Chandee:** direct symmetric trilinear substitution stops at `t<17/33`.
- **Maynard:** reaches toward `t<9/17` only for a modulus admitting the required `q=q_1q_2` factorization; a prime modulus has no such nontrivial factor.
- **Fouvry–Kowalski–Michel:** its smooth prime-trace theorem gives at best a pointwise `P^{-1/24+o(1)}` saving at length `P`. Restoring the complete outer `p` family yields `P^{2-1/24+o(1)}`, requiring `t<24/47<17/33`; hence no overlap.
- **Korolev (arXiv:1610.09171):** the power-saving theorem is for multiplicative coefficients such as `\mu`, not the required prime-indicator inner sum with a complete outer modulus average.
- **Pascadi (arXiv:2505.00653):** the `5/8` prime-distribution theorem requires triply-well-factorable modulus weights; the selector of prime moduli is not triply well factorable.
- **Wright (2026):** the progression theorem is for a genuinely short convolution factor, while here the shorter pre-Poisson factor has size `N^{1-t}`; the separate Kloosterman-fraction theorem exploits a fixed denominator factor rather than averaging a full varying prime-modulus family.

## 5. Principal/zero-mode bookkeeping

The result above is deliberately an **off-zero / centered** statement. The prime–prime `h=0` Poisson term is not discarded sectorwise. It must be retained and recombined with the zero/principal terms from all other arithmetic sectors of the complete smooth shell; only after that recombination may Route093's shell-level zero-mode deletion be invoked.

Therefore G206 establishes a genuine new covered strip for the complete prime–prime arithmetic cell, but **does not claim closure of the full Goldbach shell or of the Goldbach conjecture**.

## Primary files inspected

- `outputs/G206/sources/baker_2012_prime_kloosterman.pdf` — Baker 2012, Theorem 2 and proof equation (3.1).
- `outputs/G206/sources/fkm_1211.6043.tar.ungz` — Fouvry–Kowalski–Michel, `primesumthm`.
- `outputs/G206/sources/korolev_1610.09171.tar.ungz` — Korolev, Theorem 5.
- `outputs/G55/bettin_chandee_primary.tex` — Bettin–Chandee, `thm:boundTri`.
- `outputs/G127/sources/maynard_III/Uniform.tex` — Maynard, `prpstn:Zhang`.
- `outputs/G38/pascadi_2505.00653.txt` — Pascadi, Proposition 4.5 / Theorem 1.3(i).
- `literature/wright_2604.25177/b-c_with_fixed_R_4.tex` — Wright.

Full derivation and source audit: `outputs/G206/TRACE.md`.
