# G40 TRACE — Pan's high-high remainder R3 after 1982

Date: 2026-08-31

Task: `goldbach-g40-260828`

Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`

Output ownership: only `outputs/G40` was written by this child.

No Lean/lake compilation was run. No push was performed.

---

## 0. Durable-session note

The durable G40 logical session already existed when this worker took over. A fresh unbound Local Shell logical session was initially created, but the LWS registry rejected rebinding with the explicit error that the child already belonged to a different durable logical session and that a replacement worker must reuse the existing session. The unbound session was cancelled. The already-bound session

` s_a389ad66e359ce246db619d1 `

was resumed with takeover and used for the research below. The registry history shows that this session had previously been bound successfully to `goldbach-g40-260828`.

This preserves, rather than overwrites, the durable-child contract.

---

## 1. Protocol and task packet

Read before substantive research:

- `00_RESEARCH_PROTOCOL.md`
  - SHA-256: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G40.md`
  - SHA-256: `5897264c83f952a41707d684e51ecd3a6f2ccebc61bb0b984fbbb0666d553543`

The operative research standard is adversarial: exact hypotheses, fixed target `N`, no promotion of an average-over-target theorem to a fixed-target theorem, and explicit recording of theorem mismatches and blockers.

---

## 2. Primary sources recovered and cached

All cached copies below are under `outputs/G40`.

### 2.1 Pan 1982

Cheng-Dong Pan, *A New Attempt on Goldbach Conjecture*, Chinese Annals of Mathematics 3(4) (1982), pp. 555–560.

Official Fudan scan recovered from:

`https://camath.fudan.edu.cn/cambcn/ch/reader/create_pdf.aspx?falg=1&file_no=03B414&quarter_id=4&year_id=1982`

Cached as `pan_1982.pdf`.

SHA-256:

`A631FB8E937E31E0A1734711BD5CCC493F37295C3959DFB2709DFD205F5EB0E2`

The PDF is image-only: `pdftotext` produced essentially no usable text. I therefore rendered all six pages at 180 dpi (`pan82_page-1.png` through `pan82_page-6.png`) and visually inspected the theorem/formula pages. In particular I inspected the introduction/decomposition on p. 556 and the proof pages p. 557–558 rather than relying on OCR.

### 2.2 Huang–Li source

Jing-Jing Huang and Huixi Li, *On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture*.

Project-cached LaTeX source:

`outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`

SHA-256:

`9b9a204484ea053eac27eca53ff515075fb6c48bf29f7550711cfb2983f8ee4f`

This was used to cross-check the exact `R_0,...,R_3` transcription, signs, gcd restriction, and the later complementary-divisor/Möbius formulation.

### 2.3 Friedlander–Iwaniec asymptotic sieve

John Friedlander and Henryk Iwaniec, *Asymptotic sieve for primes*, arXiv `math/9811186` / Annals of Mathematics.

- `fi_asymptotic_sieve.pdf`
- PDF SHA-256: `D39F5249D9003A8A7CE121C93E785DCFFA2DFB5CCC9E728820A705826D953D1F`
- extracted text SHA-256: `f02b3311575b9dede51011746eca80dfa15f5d88038656c2659fe63073cd066f`

### 2.4 Maynard 2020

James Maynard, *Primes in arithmetic progressions to large moduli II: well-factorable estimates*, arXiv `2006.07088`.

- `maynard_well_factorable.pdf`
- PDF SHA-256: `04516B141DFAC689F317D533189EABF9B50CEC200706159AAA3D8DBE1E25BFB4`

### 2.5 Lichtman 2023

Jared Duker Lichtman (appendix with Sary Drappeau), *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv `2309.08522`.

- `lichtman_2023.pdf`
- PDF SHA-256: `665693AF46AEE2D743E0A1F61C6E35464DC8113E3083B9F3546BFA7DE98C55B5`

### 2.6 Pascadi 2025

Alexandru Pascadi, *On the exponents of distribution of primes and smooth numbers*, arXiv `2505.00653v2`, 29 Jun 2025.

- `pascadi_2025.pdf`
- PDF SHA-256: `2D0BA49950C69EA94B67D3F45E432F4A7FC7DC8DBB0D5C911E99DB8C5F2F13B3`

### 2.7 Runbo Li 2026

Runbo Li, *Primes in arithmetic progressions to large moduli and refinements of Harman's sieve*, arXiv `2602.20917v6`, 27 May 2026.

- `runbo_li_2026.pdf`
- PDF SHA-256: `0E9DC0DEBAB58E63DC117A55DECBA901205D26B9DA0610D9F810B59D8334999E`

### 2.8 Bettin–Chandee

Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, arXiv `1502.00769`.

- `bettin_chandee_2015.pdf`
- PDF SHA-256: `439665281E775E8369E222C959F2CAD0221AA57DC7D1338EFDAE1C99029D7F20`

### 2.9 Thomas Wright 2026

Thomas Wright, *Trilinear Kloosterman Fractions I: Partially Fixed Moduli and Unbalanced Convolutions*, arXiv `2604.25177v2`, 7 Aug 2026.

- `wright_2026.pdf`
- PDF SHA-256: `C2DFE4E9C470D483E1A8FD2929A5124739E9EC97EA403F4DEBF5F42C1AB31229`

### 2.10 Lichtman shifted-prime Möbius

Jared Duker Lichtman, *Averages of the Möbius function on shifted primes*, arXiv `2009.08969v2`, 20 Oct 2021; later published in QJM.

- `lichtman_shifted_mobius.pdf`
- PDF SHA-256: `7F7421C328F01DCF18565B1840A0D9E66E9F901EE966B414C8BDE5F9E49A4456`

This source is especially useful as a guardrail: it explicitly describes cancellation of Möbius on shifted primes for one fixed shift as a folklore conjecture and proves an average-over-shifts theorem.

---

## 3. Exact recovery of Pan's `R_3`

Put

\[
\widetilde r(N):=\sum_{n<N}\Lambda(n)\Lambda(N-n),
\qquad
Q:=N^{1/2}(\log N)^{-20}.
\]

Pan writes `a(m)=mu(m) log m` and expands each von Mangoldt factor by Möbius inversion, with the second divisor factor carrying the local restriction `(d_2,N)=1`. Huang–Li reproduce the decomposition cleanly.

With

\[
H_{\le Q}(m):=\sum_{\substack{d\mid m\\d\le Q}}\mu(d)\log d,
\qquad
H_{>Q}(m):=\sum_{\substack{d\mid m\\d>Q}}\mu(d)\log d,
\]

and remembering that the second factor is additionally restricted by `(d,N)=1`, Pan's four pieces are:

\[
R_0(N)=\sum_{n<N} H_{\le Q}(n)
\sum_{\substack{d\mid N-n\\(d,N)=1\\d\le Q}}\mu(d)\log d,
\]

\[
R_1(N)=\sum_{n<N} H_{\le Q}(n)
\sum_{\substack{d\mid N-n\\(d,N)=1\\d>Q}}\mu(d)\log d,
\]

\[
R_2(N)=\sum_{n<N} H_{>Q}(n)
\sum_{\substack{d\mid N-n\\(d,N)=1\\d\le Q}}\mu(d)\log d,
\]

\[
\boxed{
R_3(N)=\sum_{n<N} H_{>Q}(n)
\sum_{\substack{d\mid N-n\\(d,N)=1\\d>Q}}\mu(d)\log d.
}
\tag{3.1}
\]

Pan's Theorem I and proof give

\[
\widetilde r(N)
=\mathfrak S(N)N+R_1(N)+R_2(N)+R_3(N)
+O\!\left(\frac{N}{\log N}\right),
\tag{3.2}
\]

where for even `N`

\[
\mathfrak S(N)
=2\prod_{p>2}\left(1-\frac{1}{(p-1)^2}\right)
\prod_{\substack{p\mid N\\p>2}}
\left(1+\frac1{p-2}\right).
\tag{3.3}
\]

Pan's Theorem II proves

\[
R_1(N),R_2(N)=O\!\left(\frac N{\log N}\right).
\tag{3.4}
\]

Thus the exact unresolved piece is

\[
\boxed{
\widetilde r(N)=\mathfrak S(N)N+R_3(N)
+O\!\left(\frac N{\log N}\right).
}
\tag{3.5}
\]

This is the correct baseline for every attempted one-sided estimate below.

---

## 4. Exact four-variable high-high form

Starting from (3.1), interchange the `n,d_1,d_2` summations. Then

\[
R_3(N)
=\sum_{\substack{d_1>Q\\d_2>Q\\(d_2,N)=1}}
\mu(d_1)\mu(d_2)\log d_1\log d_2\,
\#\left\{
\begin{array}{l}
1\le n<N,\\
d_1\mid n,\\
d_2\mid N-n
\end{array}
\right\}.
\tag{4.1}
\]

The two congruences are

\[
n\equiv0\pmod{d_1},\qquad n\equiv N\pmod{d_2}.
\]

Solvability requires `(d_1,d_2)|N`. But `(d_2,N)=1`, hence every nonzero term automatically has

\[
(d_1,d_2)=1.
\tag{4.2}
\]

Write `n=d_1m_1` and `N-n=d_2m_2`. Then exactly

\[
\boxed{
R_3(N)=
\sum_{\substack{d_1,d_2>Q\\(d_2,N)=1}}
\mu(d_1)\mu(d_2)\log d_1\log d_2
\sum_{\substack{m_1,m_2\ge1\\d_1m_1+d_2m_2=N}}1.
}
\tag{4.3}
\]

The gcd `(d_1,d_2)=1` may be inserted without changing the sum. There is another forced condition:

if `d_2 | N-d_1m_1`, `(d_2,N)=1`, and `(d_1,d_2)=1`, then

\[
(d_2,m_1)=1.
\tag{4.4}
\]

On Möbius support `d_1,d_2` are squarefree.

Because `d_i>Q`, every complementary factor obeys

\[
m_i<\frac NQ=N^{1/2}(\log N)^{20}.
\tag{4.5}
\]

Thus `R_3` really is a high-high divisor / short-complement additive-product correlation.

### 4.1 Reproducible finite identity check

Created `outputs/G40/finite_r3_check.py`, which computes both the original divisor expression and (4.3) by direct enumeration. It also checks the forced gcd conditions for each solution.

Output:

```text
N=200 Q=7 direct=-134.935203942105 quadruple=-134.935203942105 diff=-2.842e-14 solutions=270 bad_local=0
N=500 Q=13 direct=-768.647215964694 quadruple=-768.647215964694 diff=-2.274e-13 solutions=930 bad_local=0
N=1000 Q=20 direct=-1066.550332370442 quadruple=-1066.550332370439 diff=-3.183e-12 solutions=2291 bad_local=0
```

The tiny differences are floating-point summation error. No test solution violated (4.2) or (4.4).

---

## 5. First one-sided bound: what is already unconditional

Since every term of `\widetilde r(N)` is nonnegative,

\[
\widetilde r(N)\ge0.
\]

Combining with (3.5) gives the unconditional lower bound

\[
\boxed{
R_3(N)\ge-\mathfrak S(N)N-O\!\left(\frac N{\log N}\right).
}
\tag{5.1}
\]

For even `N`, `\mathfrak S(N)` is bounded below by an absolute positive constant, so equivalently

\[
R_3(N)\ge-
\left(1+O\!\left(\frac1{\log N}\right)\right)
\mathfrak S(N)N.
\tag{5.2}
\]

This is the natural `c=1` one-sided coefficient.

### 5.1 Why any fixed `c<1` would already be a major breakthrough

Suppose, uniformly for all sufficiently large even `N`, one could prove from existing tools that for some fixed `c<1`

\[
R_3(N)\ge-c\,\mathfrak S(N)N+o(N).
\tag{5.3}
\]

Then (3.5) would imply

\[
\widetilde r(N)
\ge(1-c)\mathfrak S(N)N+o(N)\gg N.
\tag{5.4}
\]

If `N` had no representation as a sum of two genuine primes, every nonzero term in `\widetilde r(N)` would contain at least one proper prime power `p^j`, `j\ge2`. There are `O(\sqrt N)` such possible values up to `N` (with harmless logarithmic multiplicity), and each von Mangoldt product is `O((\log N)^2)`. Hence under a Goldbach counterexample

\[
\widetilde r(N)=O(\sqrt N(\log N)^2)=o(N),
\tag{5.5}
\]

contradicting (5.4). Therefore a uniform fixed `c<1` in Pan's literal `R_3` normalization would prove not merely existence but weighted Goldbach abundance for all sufficiently large even `N`.

Conversely, a hypothetical sufficiently large Goldbach counterexample would force from (3.5) and (5.5)

\[
R_3(N)
=-\mathfrak S(N)N
+O\!\left(\frac N{\log N}\right),
\tag{5.6}
\]

so `c=1` is exactly the extremal scale that a counterexample would occupy.

This observation is a useful hostile check on every claimed one-sided improvement: if a theorem match appears to give a fixed coefficient below one without importing a parity-sensitive hypothesis, some hypothesis has almost certainly been misread.

---

## 6. Huang–Li's complementary-divisor formulation: the parity variable becomes explicit

Huang–Li split

\[
\Lambda(m)=\sum_{d\mid m}\mu(d)\log(1/d)
\]

at a real cutoff `\alpha`. On the high-divisor side, after restricting the reflected number `m=N-n` to be squarefree and writing the complementary divisor `k=m/d`, they use

\[
\mu^2(m)\mu(m/k)=\mu(m)\mu(k).
\]

The exact high part becomes, up to their separately controlled noncoprime/prime-power terms,

\[
S_2(\alpha)=
\sum_{k<(N-1)/\alpha}\mu(k)
\sum_{\substack{n<N\\n\equiv N\pmod k}}
\Lambda(n)\mu(N-n)
\log\frac{k}{N-n}.
\tag{6.1}
\]

Keeping the exact high-divisor inequality gives the moving endpoint `n<N-\alpha k`; this is the triangular version used later in the project.

The important structural point for G40 is that the high-high remainder has not become ordinary prime distribution. Its oscillation is the reflected factor

\[
\boxed{\Lambda(n)\mu(N-n).}
\tag{6.2}
\]

Huang–Li therefore introduce a Möbius-twisted Elliott–Halberstam hypothesis. Under ordinary EH on the low-divisor side and twisted `EH_\mu` on this high side they derive, schematically,

\[
S_2(\alpha)
=-\mathfrak S(N)
\sum_{n<N}\Lambda(n)\mu(N-n)
+O_A(N(\log N)^{-A}).
\tag{6.3}
\]

Their final identity is

\[
\sum_{n<N}\Lambda(n)\Lambda(N-n)
=
\mathfrak S(N)
\left(
N-\sum_{n<N}\Lambda(n)\mu(N-n)
\right)
+O_A(N(\log N)^{-A}),
\tag{6.4}
\]

under those distribution hypotheses.

This is a direct parity diagnosis: modern ordinary prime-AP distribution theorems can improve how far the low/divisor or sieve-weighted part is controlled, but a fixed-target estimate for (6.2) is a different input.

---

## 7. Attempted theorem match A: Friedlander–Iwaniec asymptotic sieve

### 7.1 Exact hypotheses inspected

Friedlander–Iwaniec assume a nonnegative sequence `a_n` with congruence remainder terms and require

\[
\sum_{d\le D}\mu^2(d)|r_d(t)|
\le A(x)(\log x)^{-2^{22}}
\tag{R}
\]

for all `t\le x`, with

\[
x^{2/3}<D(x)<x.
\tag{R1}
\]

The parity-breaking input is the bilinear form

\[
\sum_m\sum_{N_0<n\le2N_0\atop mn\le x}
\gamma(n)\mu(mn)a_{mn}
\ll A(x)(\log x)^{-2^{22}},
\tag{B}
\]

where

\[
\gamma(n)=\sum_{d\mid n,d\le C}\mu(d)
\]

and `N_0,C` lie in the printed ranges (B1)–(B3).

The paper explicitly states that the source of cancellation in (B) is the sign change of `\mu(mn)`, and later says that for the twin-prime sequence they have no idea how to prove the relevant (B); even the required high-level (R) is beyond reach.

### 7.2 Mapping to the Goldbach reflection

The natural nonnegative sequence for a fixed target `N` would be

\[
a_m:=\Lambda(N-m)\,1_{m<N}.
\tag{7.1}
\]

Then the FI bilinear input becomes a sum containing

\[
\mu(mn)\Lambda(N-mn),
\tag{7.2}
\]

up to the additional short divisor coefficient `\gamma(n)`.

That is not an ordinary prime-AP error. It is a fixed-reflection Möbius–prime bilinear correlation of the same parity type exposed by Huang–Li.

### 7.3 First blocker

Two independent blockers arise:

1. FI `(R)` asks unweighted remainder control to a depth `D>x^{2/3}`, which is stronger than the generic/special-weight prime distribution ranges currently available for this fixed reflected sequence.
2. More importantly, `(B)` is itself the parity-breaking Möbius bilinear statement. It does not follow from `(R)` and is not supplied by the modern AP theorems below.

**Verdict:** the asymptotic sieve is an excellent conceptual reformulation but does not bound Pan's `R_3` unconditionally. It relocates the obstruction to an explicit Möbius bilinear form.

---

## 8. Attempted theorem match B: Maynard / Lichtman / Pascadi beyond the square-root barrier

These are the most obvious candidates if one looks only at the numerical comparison `Q\approx\sqrt N`.

### 8.1 Maynard 2020

Maynard's Theorem 1.1 gives prime AP distribution to

\[
Q\le x^{3/5-\varepsilon}
\]

when the outer modulus weights `\lambda_q` are **triply well-factorable**. His Theorem 1.2 treats specific well-factorable upper-bound linear-sieve weights to `x^{7/12-\varepsilon}`.

Triply well-factorable means, for *every* split `Q=Q_1Q_2Q_3`, the sequence can be expressed as a triple convolution of 1-bounded sequences supported within the corresponding factor ranges.

### 8.2 Structural non-match of the raw R3 coefficient

The literal R3 divisor coefficient on a high shell is

\[
\lambda_d=\mu(d)\log d\,1_{d\sim D}
\tag{8.1}
\]

(up to smooth localization and fixed local coprimality).

This is not a well-factorable sequence of level `D`: its support contains primes `p\sim D` with coefficient `-\log p`. For a split `D=D^{1/2}D^{1/2}` (or a balanced triple split), such a prime cannot be represented as a product of factors each constrained to the prescribed smaller support. Thus the defining support-factorization property fails before any analytic estimate is applied.

The same objection applies a fortiori to treating the whole signed Möbius shell as one of the standard upper linear-sieve weights.

### 8.3 Lichtman 2023

Lichtman improves the triply well-factorable prime level to

\[
66/107\approx0.6168
\]

for fixed residue, and his Theorem 1.7 contains an important large-residue form. With current `\theta=7/32`, the latter reaches

\[
153/256\approx0.5977
\]

with residue uniformity as large as `|a|<x^{1+\varepsilon}`.

This **does** fix one common Goldbach mismatch: residue `a=N` is allowed when `x\asymp N`.

But the modulus coefficients are still triply well-factorable. The raw Möbius-log R3 shell (8.1) is not. Moreover the theorem distributes ordinary primes, not the reflected signed correlation `\Lambda(n)\mu(N-n)`.

Lichtman's Goldbach application is an improved **upper bound** for the number of Goldbach representations; it is not a positive lower bound for every fixed target.

### 8.4 Pascadi 2025

Pascadi Theorem 1.3 gives:

- triply well-factorable prime weights to `x^{5/8-\varepsilon}`;
- upper-bound well-factorable linear-sieve weights to `x^{3/5-\varepsilon}`.

Theorem 5.4 also handles special factorization support for either sign `\widetilde\lambda_d^\pm` of the well-factorable linear sieve, with a variable exponent reaching `5/8` in favorable factorizations.

This is the strongest superficially relevant numerical exponent I found. It still does not match `R_3`:

- `\widetilde\lambda^-` is a special lower-bound **sieve modulus weight**, not the raw coefficient `\mu(d)\log d`;
- the theorem controls a signed *outer average of prime AP discrepancies*, not a pointwise lower minorant for the two-prime convolution;
- Theorem 1.3's constant depends on a fixed residue `a`; it does not by itself license the growing choice `a=N`;
- no reflected Möbius twist `\mu(N-n)` is present.

Pascadi's comparison with smooth numbers is instructive: arbitrary-weight absolute-value distribution beyond root is possible for smooth numbers because their support has flexible factorization. The primes require special factorable weights. Pan's high Möbius shell has precisely the wrong support rigidity (large prime factors are allowed).

### 8.5 Verdict for ordinary beyond-root distribution

The obstacle is **not** the decimal inequality `0.5<0.597<0.625`. The first failed hypothesis is the coefficient class and, after complementary-divisor conversion, the absence of a fixed-target prime–Möbius twisted theorem.

No theorem above produces a lower bound

\[
R_3(N)\ge-c\mathfrak S(N)N
\]

with any fixed `c<1`.

---

## 9. Attempted theorem match C: one-sided Harman majorants/minorants (Runbo Li 2026)

This was checked specifically because the task asks for one-sided bounds rather than only asymptotics.

### 9.1 What the paper actually supplies

Runbo Li refines Harman's sieve and constructs functions `\rho_0,\rho_1` satisfying

\[
\rho_0(n)\le1_{\mathbb P}(n)\le\rho_1(n),
\tag{9.1}
\]

with positive global density constants and Bombieri–Vinogradov-type distribution in fixed residue classes for the allowed moduli. The paper also derives upper and lower bounds for `\pi(x;q,a)` for almost all moduli.

The introductory Theorem 1.1 gives an especially flexible bilinear-modulus theorem for divisor-bounded complex coefficients when

\[
Q_1^2Q_2<x^{1-\varepsilon},
\qquad
Q_1^7Q_2^{12}<x^{4-\varepsilon},
\tag{9.2}
\]

but the paper explicitly fixes `a\in\mathbb Z\setminus\{0\}`.

### 9.2 Why the lower minorant does not multiply into a Goldbach lower bound

A tempting but invalid step is

\[
\rho_0(n)\rho_0(N-n)
\stackrel{?}{\le}
1_{\mathbb P}(n)1_{\mathbb P}(N-n).
\]

The theorem states only (9.1); it does not state `\rho_0\ge0`. Harman/Buchstab minorants are signed in general. The product of two signed pointwise inequalities need not preserve order.

A valid one-sided multiplication is possible with one *nonnegative true prime indicator*, for example

\[
1_{\mathbb P}(n)\rho_0(N-n)
\le
1_{\mathbb P}(n)1_{\mathbb P}(N-n).
\tag{9.3}
\]

But to make (9.3) useful one must prove a positive lower bound for the mixed fixed reflection

\[
\sum_n1_{\mathbb P}(n)\rho_0(N-n).
\tag{9.4}
\]

The marginal AP distribution of `\rho_0` does not evaluate (9.4). Expanding/sieving the remaining true prime variable creates the same second parity-sensitive correlation that the two-prime problem started with.

There is also a direct residue issue: the relevant Goldbach residue grows like `a=N`, while the paper's general statements are formulated for fixed nonzero `a`. “Almost all moduli” lower bounds cannot be promoted to “every even target N”.

Finally, the `R_3` summands are themselves signed by `\mu(d_1)\mu(d_2)`. Substituting a pointwise lower prime minorant into a factor multiplied by an uncontrolled signed coefficient does not preserve a lower inequality for the total `R_3` sum.

### 9.3 Verdict

Runbo Li 2026 is a genuine new one-sided tool for large-modulus prime questions, but it does not improve Pan's global `c=1` lower bound at fixed target `N` without an additional parity-sensitive mixed-correlation theorem.

---

## 10. Attempted theorem match D: symmetric Poisson + Bettin–Chandee

This is the most productive post-1982 route found in G40. It gives a genuine theorem match for an **oscillatory subpiece** of the high-high geometry.

### 10.1 Smooth macroscopic dyadic box

Localize (4.3) smoothly to

\[
d_1\asymp D_1,\quad
m_1\asymp M_1,\quad
d_2\asymp D_2,\quad
m_2\asymp M_2,
\tag{10.1}
\]

with both additive products a fixed positive share of `N`, so

\[
D_1M_1\asymp N,
\qquad
D_2M_2\asymp N.
\tag{10.2}
\]

The coefficients on `d_1,d_2` are arbitrary signed Möbius-log weights, which Bettin–Chandee permits.

Fix coprime `d_1,d_2`. From

\[
d_1m_1+d_2m_2=N
\]

we have

\[
m_2\equiv N\overline{d_2}\pmod{d_1}.
\tag{10.3}
\]

For the smooth `m_2` amplitude `F_{d_1,d_2}`, Poisson modulo `d_1` gives

\[
\sum_{m_2\equiv N\bar d_2\,(d_1)}F_{d_1,d_2}(m_2)
=
\frac1{d_1}\sum_{h\in\mathbb Z}
\widehat F_{d_1,d_2}(h/d_1)
 e\!\left(\pm hN\frac{\bar d_2}{d_1}\right).
\tag{10.4}
\]

(The Fourier-sign convention is immaterial.)

Smooth decay restricts nonzero frequencies to

\[
H\asymp\frac{D_1}{M_2}
\asymp\frac{D_1D_2}{N}.
\tag{10.5}
\]

The phase

\[
\boxed{
e\!\left(\pm N h\frac{\bar d_2}{d_1}\right)}
\tag{10.6}
\]

is exactly a Bettin–Chandee trilinear Kloosterman-fraction phase with

- frequency variable `h\asymp H`,
- numerator-inverse variable `d_2\asymp D_2`,
- denominator `d_1\asymp D_1`,
- phase parameter `\vartheta=\pm N`.

The potentially dangerous conductor ratio is normalized automatically:

\[
\frac{|\vartheta|H}{D_1D_2}
\asymp1.
\tag{10.7}
\]

This exact normalization is the key positive observation.

### 10.2 Bettin–Chandee input

Their theorem bounds

\[
\mathcal B(M_1,M_2,A)
=
\sum_{a,m,n}\nu_a\alpha_m\beta_n
 e\!\left(\vartheta a\frac{\bar m}{n}\right)
\]

by

\[
\begin{aligned}
\|\alpha\|_2\|\beta\|_2\|\nu\|_2
\left(1+\frac{|\vartheta|A}{M_1M_2}\right)^{1/2}
\big[&(AM_1M_2)^{7/20+\varepsilon}(M_1+M_2)^{1/4}\\
&+(AM_1M_2)^{3/8+\varepsilon}(AM_1+AM_2)^{1/8}\big].
\end{aligned}
\tag{10.8}
\]

Arbitrary coefficients are allowed. Möbius-log weights therefore cost only their `L^2` norms and logarithms.

### 10.3 Exponent calculation

Write target size as `X=N` for this calculation and

\[
D_1=X^\alpha,\qquad D_2=X^\gamma,
\qquad \alpha\ge\gamma,
\qquad s=\alpha+\gamma.
\tag{10.9}
\]

Then

\[
H=X^{s-1},
\qquad
\frac{M_2}{D_1}=X^{1-s}.
\]

After factoring the Poisson amplitude `M_2/D_1` and using coefficient norms

\[
D_1^{1/2},\quad D_2^{1/2},\quad H^{1/2}
\]

(up to `\log^{O(1)}X`), the two Bettin–Chandee contributions have exponents

\[
\boxed{
E_1(\alpha,\gamma)
=\frac3{20}+\frac7{10}(\alpha+\gamma)+\frac14\alpha,
}
\tag{10.10}
\]

and

\[
\boxed{
E_2(\alpha,\gamma)
=\frac78(\alpha+\gamma)+\frac18\alpha.
}
\tag{10.11}
\]

At the double-root point

\[
\alpha=\gamma=\frac12,
\]

these are

\[
E_1=\frac{39}{40},
\qquad
E_2=\frac{15}{16}.
\tag{10.12}
\]

Hence the nonzero-frequency remainder in a separated smooth central box is

\[
\ll X^{39/40+\varepsilon}(\log X)^{O(1)},
\tag{10.13}
\]

which is power-saving and far below `X/\log^A X` for every fixed `A`.

On the root line `\alpha+\gamma=1`, condition `E_1<1` gives

\[
\alpha<\frac35.
\]

By symmetry, the open root-line segment

\[
\boxed{
\frac25<\alpha,\gamma<\frac35,
\qquad \alpha+\gamma=1
}
\tag{10.14}
\]

has a power-saving nonzero-frequency bound.

On the symmetric line `\alpha=\gamma=t`, the first term remains power-saving for

\[
t<\frac{17}{33}\approx0.51515.
\tag{10.15}
\]

Thus the method even enters a small power-above-root collar.

### 10.4 First quantitative failure

At `\alpha=\gamma=0.6`,

\[
E_1=\frac3{20}+\frac7{10}(1.2)+\frac14(0.6)
=0.15+0.84+0.15
=1.14.
\]

The published BC bound is then larger than the target main scale and yields no cancellation sufficient for `R_3`.

So this is a **local bridge**, not a global high-high theorem.

### 10.5 Zero mode and amplitude warning

The `h=0` Poisson term in (10.4) is not controlled by Bettin–Chandee. It is a local lattice main/zero mode and must be retained and recombined exactly; discarding it boxwise would be invalid.

There is a plausible additional route for the zero mode: after smooth separation it contains two Möbius-log variables with reciprocal factors and should be approachable by zero-free-region/Mellin arguments. However, the full coprimality constraints `(d_1,d_2)=1`, `(d_2,N)=1`, moving endpoints, and partition-level recombination were **not** fully proved within G40. I therefore do not promote this candidate to a theorem here.

Likewise, a direct application of (10.8) to the actual Poisson amplitude requires the smooth `d_1,d_2,h` dependence of `\widehat F` to be separated by partial summation/Mellin/Fourier decomposition with only logarithmic cost. The exact phase and exponent arithmetic above were checked in G40; independent later project route `PARENT_ROUTE_088` records hostile certification of the analogous smooth fixed-share off-zero reduction. I use that only as a consistency check, not as a replacement for the primary Bettin–Chandee theorem.

### 10.6 What this positive result really says

The high-high Möbius signs are not uniformly intractable. If one preserves both high divisor variables before complementary-divisor collapse, the central oscillatory geometry has enough reciprocal structure for a spectral/Kloosterman theorem to see it.

What remains hard is the zero-mode/global recombination and the power-above-root/short-complement sector where the BC exponents cease to save a power.

---

## 11. Attempted theorem match E: Wright 2026 unbalanced convolutions

Wright improves Fouvry–Radziwill-style distribution of convolutions using a fixed factor in the Kloosterman denominator.

A natural way to read one R3 dyadic block is: for fixed `d_2`, sum a convolution in `d_1m_1` subject to

\[
d_1m_1\equiv N\pmod{d_2}.
\tag{11.1}
\]

The coefficient `\alpha_{d_1}=\mu(d_1)\log d_1` is divisor-bounded, while the short complementary coefficient `\beta_{m_1}=1` is Siegel–Walfisz. This looks close to Wright's generic convolution theorem.

The first hypothesis fails, however. Corollary 2.2 requires residue sizes such as

\[
1\le |a|\le X/12
\]

(and Theorem 2.3 uses `|a|\le X/3`), where `X` is the size of the product variable in the convolution. In the Goldbach block, `a=N` while

\[
X=d_1m_1<N.
\]

Therefore `N\le X/3` is impossible. Replacing `N` by its least residue modulo each `d_2` makes the residue depend on the modulus, which is not the fixed-`a` theorem.

**Verdict:** Wright's theorem is structurally close to the unbalanced high-high region, but its large-residue hypothesis fails exactly in the fixed-target Goldbach geometry. Lichtman's large-residue theorem repairs residue uniformity for *prime AP with special triply factorable modulus weights*, not for this generic convolution with raw Möbius coefficients.

---

## 12. Fixed-shift Möbius literature: why averaging cannot be silently promoted

Lichtman's *Averages of the Möbius function on shifted primes* begins by calling

\[
\sum_{p\le X}\mu(p+h)=o(\pi(X))
\tag{12.1}
\]

for each fixed shift `h>0` a folklore conjecture. His Theorem 1.1 proves cancellation **on average over shifts** `h\le H`, with `H` growing sufficiently, and further quantitative average results for `H=X^\theta`.

The high-divisor Huang–Li correlation

\[
C_\mu(N)=\sum_{n<N}\Lambda(n)\mu(N-n)
\tag{12.2}
\]

is a reflected affine fixed-target analogue. An average over the target/shift variable is not a theorem for one specified even `N`.

During literature screening I also encountered arXiv claims purporting to prove fixed-shift Möbius cancellation. I did not use those as an input: the peer-reviewed Lichtman paper contemporaneously describes the fixed-shift statement as conjectural, and I found no independent accepted theorem that would justify replacing that status. Under the project protocol, an unverified preprint claim cannot be used to close a parity barrier whose resolution would have major consequences.

---

## 13. Comparison with the project's exact triangular criterion

For context and adversarial cross-check, I read:

- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
  - SHA-256 `6bcffb24af24b915d092c036db7788ac6fba077b092f6ed3f1b73ec0a5ccb63e`
- `synthesis/PARENT_ROUTE_007_counterexample_dyadic_witness.md`
  - SHA-256 `5ebbeb7c345b3aac6f8f86356f32177b3110812f0d63508d30bec54d16d10e09`

Route 006 keeps the exact moving high-divisor triangle with

\[
\alpha=\frac{N^{1/2}}{(\log N)^L},
\qquad
K\asymp N^{1/2}(\log N)^L
\]

and defines one signed discrepancy scalar

\[
\mathcal E_\triangle(N;\alpha)
=\sum_{k<K,(k,N)=1}\mu(k)D_k(N).
\]

Its decomposition is

\[
\widetilde r(N)
=\mathfrak S(N)(N-C_\mu(N))
+\mathcal E_\triangle(N;\alpha)
+O_A(N(\log N)^{-A}).
\tag{13.1}
\]

Using the unconditional squarefree baseline, that route isolates a positive margin

\[
M(N)=\mathfrak S(N)(1-\mathcal A(N))N\gg\frac N{\log N}.
\tag{13.2}
\]

A one-sided sufficient criterion is therefore not `R_3>-c\mathfrak S N` with a fixed `c<1`, but a much more localized lower-tail condition on `\mathcal E_\triangle` at the natural `N/\log N` margin.

Route 007 records the contrapositive: a sufficiently large Goldbach counterexample forces

\[
\mathcal E_\triangle(N;\alpha)
\le-(1-o(1))M(N),
\tag{13.3}
\]

and hence some dyadic complementary-modulus block has a negative contribution of magnitude at least

\[
\gg\frac N{(\log N)^2}.
\tag{13.4}
\]

This comparison sharpens the G40 interpretation:

- the literal Pan `R_3` lower-bound scale is `N`, so a fixed `c<1` is already essentially strong Goldbach;
- the triangular signed formulation subtracts/recombines more of the deterministic parity mass and exposes a smaller `N/\log N` obstruction;
- the symmetric Bettin–Chandee calculation shows a real power saving for central **off-zero** high-high boxes, so a counterexample-sized negative obstruction cannot be explained merely by uncontrolled oscillatory noise at the exact balanced root;
- but the triangular dyadic block is not identical to one symmetric `d_1,d_2` box, and local zero modes/global recombination cannot be dropped. No contradiction is obtained.

I also read later synthesis Routes 088–090 as a consistency check. They independently describe the same phase diagram: BV handles low-divisor sectors, Bettin–Chandee bridges the double-root off-zero region, and the surviving post-root sector is a two-Möbius/high-high short-factor dispersion problem. They do not claim Goldbach closure.

---

## 14. Residual high-high geometry after the successful local BC match

Take a macroscopic box with

\[
D_1D_2=N^{1+\delta},
\qquad
M_1M_2=N^{1-\delta},
\qquad \delta>0.
\tag{14.1}
\]

The complement variables are now shorter. A natural attempt is Cauchy over the short factors. The corresponding second moment expands two solutions

\[
d_1m_1+d_2m_2=N,
\qquad
d_1'm_1+d_2'm_2=N
\]

or, in the alternative short-factor organization, two Möbius solutions with a shared pair of short coefficients. Subtracting the equations produces an off-diagonal relation between two long Möbius variables. The diagonal is manageable, but the off-diagonal is a fixed-target multi-Möbius correlation.

No primary theorem inspected in G40 supplies the required diagonal-order second moment uniformly for every fixed `N`.

This is why stronger Kloosterman large-sieve estimates do not automatically finish the task: one first has to transform the residual correlation into the exact family covered by the spectral theorem, preserve all main/zero modes, and remain below the diagonal budget. The available root calculation accomplishes this only in a restricted exponent region.

---

## 15. Failed routes and exact first blockers — compact ledger

| Route | What looked promising | First failed hypothesis / blocker | Status |
|---|---|---|---|
| Pan + ordinary BV | cutoff only a log below `sqrt N` | both divisors high; BV controls `R1,R2`, not simultaneous signed `R3` | fails globally |
| Friedlander–Iwaniec asymptotic sieve | designed to break parity using bilinear forms | required `(B)` becomes `mu(mn) Lambda(N-mn)`-type fixed-reflection correlation; `(R)` also needs `D>x^(2/3)` | reformulates blocker |
| Maynard 2020 | prime level `3/5` | raw `mu(d) log d` shell is not triply well-factorable | theorem mismatch |
| Lichtman 2023 | large residue `a~N` and level `153/256` | still triply well-factorable modulus weights; no reflected Möbius twist | theorem mismatch |
| Pascadi 2025 | `5/8`, spectral improvement, ± linear-sieve weights | special factorable sieve weights are not raw Möbius-log; fixed-a issue for generic statement | theorem mismatch |
| Runbo Li 2026 | actual one-sided prime majorant/minorant | signed minorant cannot be multiplied twice; mixed prime–minorant correlation remains; fixed residue / almost-all-moduli issues | no `c<1` bound |
| Bettin–Chandee | arbitrary coefficients; reciprocal phase emerges exactly after Poisson | works for nonzero frequencies only in exponent region; zero mode/global recombination remains; post-root exponent eventually `>1` | **real local success** |
| Wright 2026 | generic unbalanced convolution with arbitrary one-side coefficients | requires `|a|<=X/3` (or smaller), but Goldbach residue `a=N>X` for the product block | theorem mismatch |
| average shifted-prime Möbius | directly studies Möbius on primes | averages over shifts; fixed shift remains conjectural in peer-reviewed source | averaging mismatch |
| naive one-sided `R3 >= -c SN`, c<1 | exactly what task asks to test | would itself imply `tilde r >> N` and Goldbach abundance | logically too strong for current tools |

---

## 16. Strongest conclusions justified by this child

1. Pan's exact high-high remainder is the signed four-variable additive-product form (4.3), with forced gcd restrictions and short complementary factors.
2. Ordinary post-1982 prime distribution beyond the square-root barrier does not automatically touch this signed object. The issue is coefficient/factorability and the reflected Möbius parity sign, not merely the exponent `1/2`.
3. Friedlander–Iwaniec's asymptotic sieve confirms this diagnosis: its extra bilinear hypothesis is exactly where Möbius sign cancellation enters.
4. Modern Harman minorants are genuinely one-sided but do not turn into a fixed-target Goldbach/R3 lower bound without a new mixed-correlation theorem.
5. Symmetric Poisson summation exposes a genuine Bettin–Chandee Kloosterman-fraction interface. The central nonzero-frequency high-high block admits a power saving `N^(39/40+epsilon)` (up to logarithms) under the standard smooth-separation bookkeeping, with root-line exponent window `2/5<alpha,gamma<3/5`; a small symmetric post-root collar extends to `t<17/33`.
6. This local success does not control the whole `R_3`: the zero mode and the power-above-root short-factor sector remain. At `alpha=gamma=0.6`, the BC exponent is already `1.14`.
7. The unconditional global one-sided bound remains the sharp trivial-coefficient statement

   `R3 >= -S(N) N - O(N/log N)`.

   Any fixed uniform improvement to coefficient `c<1` would itself imply strong Goldbach abundance.
8. The weakest credible surviving theorem target is therefore not “raise the prime level of distribution a little more,” but a fixed-`N` parity-sensitive high-high dispersion / Möbius-prime correlation estimate, or the signed triangular lower-tail criterion already isolated by Route 006/007.

No proof or disproof of Goldbach is claimed.
