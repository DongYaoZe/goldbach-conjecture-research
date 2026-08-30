# G209 RESULT — prime-times-dense sector has an elementary major but a genuine post-BC binary-prime minor

**Classification:** `negative_certificate` for closing the strict post-Bettin–Chandee prime-prime arithmetic anatomy with the audited current inputs, together with several `proved_lemma` structural simplifications.

## Verdict

Let

\[
P=N^t,
\qquad B=N^{1-t},
\qquad \frac{17}{33}<t<\frac9{17},
\qquad PB\asymp N,
\]

and, on a fixed smooth product box, define

\[
F_t(x)=\sum_{\substack{x=pb\\p\asymp P\ \mathrm{prime}\\b\asymp B}}
(\log b)\,W(p/P,b/B).
\]

Then the prime-prime Route086 anatomy is

\[
C_t(N):=(F_t*F_t)(N)
=\sum_{pb+qd=N}(\log b)(\log d)\,W_1W_2,
\]

with `p,q` prime in the `P`-box and `b,d` dense in the `B`-box.

The hostile audit gives the following precise picture.

1. Because `t>1/2`, the representation `x=pb` in the selected prime box is unique. Hence
   \[
   \boxed{\|F_t\|_1\asymp N,
   \qquad \|F_t\|_2^2\asymp N\log N,
   \qquad \|F_t\|_\infty\ll\log N.}
   \tag{1}
   \]
   The support has size `asymp N/log N`.
2. The physical / zero-frequency scale of `C_t(N)` is
   \[
   \boxed{N.}
   \tag{2}
   \]
   In a standard smooth circle decomposition the denominator-1 arc contributes
   \[
   \boxed{\mathcal M_{t,1}(N)=\kappa_t(W)N+o(N),}
   \tag{3}
   \]
   with a positive archimedean constant whenever the product-share boxes meet `x+y=N`.
3. There is a **real simplification of the ordinary major arcs**: every fixed/polylogarithmic denominator `r>1` has zero leading local Fourier coefficient, because `p` is invertible modulo `r` and the dense `b` variable fills complete residue classes:
   \[
   \sum_{u\bmod r}e(apu/r)=0.
   \tag{4}
   \]
   Thus this arithmetic anatomy has no nontrivial small-denominator singular series. The only `N`-scale standard major is `r=1`.
4. This does **not** make the binary convolution easy. Parseval gives
   \[
   \int_0^1|S_t(\alpha)|^2d\alpha
   =\|F_t\|_2^2\asymp N\log N,
   \tag{5}
   \]
   so a black-box two-factor minor-arc absolute-value argument remains a logarithm above the `N` main. The internal factorization must be used before destructive absolute values.
5. Poisson summation in the dense variable converts the unresolved part into the prime-prime reciprocal family
   \[
   \boxed{
   \frac BP(\log B)^2
   \sum_{0<|h|\ll H}\nu_h
   \sum_{p\asymp P}^{\rm prime}
   \sum_{q\asymp P}^{\rm prime}
   e\!\left(Nh\frac{\bar p}{q}\right),
   \qquad
   H\asymp\frac PB=N^{2t-1}.}
   \tag{6}
   \]
   The `h=0` term is exactly the `N`-scale major (3).
6. Specializing the primary Bettin–Chandee trilinear theorem to (6), including the prime coefficient norms and the missing Poisson prefactor, gives
   \[
   E_{BC,1}(t)=\frac3{20}+\frac{33t}{20},
   \qquad
   E_{BC,2}(t)=\frac{15t}{8}.
   \tag{7}
   \]
   The first term binds. Therefore
   \[
   E_{BC,1}(t)<1\iff t<\frac{17}{33},
   \]
   and throughout the strict G209 corridor the published bound is too large by
   \[
   \boxed{\Delta(t)=\frac{33t-17}{20}>0.}
   \tag{8}
   \]
   Restricting both long variables to primes improves only logarithmic norms, so it cannot overcome this fixed power deficit.
7. Current theorem interfaces audited independently do not repair the gap:
   - Assing–Blomer–Li has the wrong shifted coefficient / modulus-average interface;
   - Maynard's Zhang-type gain requires a nontrivial factorization of the modulus and therefore does not contain the prime modulus anatomy;
   - Wright's 2026 refinement requires a common fixed denominator factor `R`, while `R=1` returns the Bettin–Chandee baseline.
8. Elementary/sieve methods reach the correct **upper-bound power scale** but stop there. Uniformly one obtains
   \[
   \boxed{C_t(N)\ll_t N(\log\log N)^{O(1)}}
   \tag{9}
   \]
   from a two-dimensional upper-bound sieve after fixing `b,d`. This is not an asymptotic and gives no `o(N)` saving.

So the answer is mixed but decisive:

> **The prime-times-dense restriction genuinely simplifies the local major arcs, but it does not eliminate the binary parity/correlation obstruction. In the first strict post-BC corridor, the unresolved minor is an averaged two-prime fixed-target reciprocal correlation. No audited published theorem gives the required fixed-power or logarithmic saving on the complete prime-prime arithmetic anatomy.**

This is not a Goldbach proof.

---

## 1. Exact norm ledger

For fixed smooth dyadic weights, write

\[
F_t(x)=\sum_{pb=x}U(p/P)V(b/B)\log b.
\tag{10}
\]

Since `P^2>>N`, two distinct primes in the `P`-box cannot both divide an `x` in the fixed product box. Therefore each nonzero coefficient has a unique `(p,b)` representation.

The PNT gives

\[
\sum_{p\asymp P}U(p/P)\asymp\frac{P}{\log P},
\]

while elementary summation gives

\[
\sum_{b\asymp B}V(b/B)\log b\asymp B\log B,
\qquad
\sum_{b\asymp B}V(b/B)^2(\log b)^2\asymp B(\log B)^2.
\]

Hence

\[
\sum_xF_t(x)\asymp\frac{PB\log B}{\log P}\asymp N,
\tag{11}
\]

and, using uniqueness,

\[
\sum_xF_t(x)^2
\asymp\frac{PB(\log B)^2}{\log P}
\asymp N\log N.
\tag{12}
\]

For sharp unit dyadic boxes and `PB=N`, the leading logarithmic ratios are

\[
\frac{\log B}{\log P}=\frac{1-t}{t},
\qquad
\frac{(\log B)^2}{\log P}
=\frac{(1-t)^2}{t}\log N.
\]

No random-prime-density hypothesis was used; only the PNT for the one-variable prime count.

---

## 2. The physical main is `N`, not `N/log N`

Write

\[
C_t(N)
=\sum_{\substack{p,q\asymp P\ \mathrm{prime}\\ b,d\asymp B\\pb+qd=N}}
(\log b)(\log d)W(p,q,b,d).
\tag{13}
\]

For one prime pair `(p,q)`, the lattice `pb+qd=N` has average spacing `q~P` in the `b` variable, so the zero-frequency contribution of a `B`-length smooth box is `B/P`. Therefore

\[
\left(\frac{P}{\log P}\right)^2
\frac BP(\log B)^2
\asymp
PB\left(\frac{\log B}{\log P}\right)^2
\asymp N.
\tag{14}
\]

This is not a heuristic prime-pair density assertion: it is exactly the `h=0` Poisson term after the independent one-variable PNT has counted the outer prime families.

Thus any attempt to call the prime-prime sector itself `o(N/log N)` is immediately on the wrong scale. Its local major is much larger and must participate in the Route093 arithmetic recombination.

---

## 3. Why all nontrivial small-denominator circle majors vanish

Let

\[
S_t(\alpha)=\sum_xF_t(x)e(\alpha x).
\]

At a standard major point

\[
\alpha=\frac ar+\beta,
\qquad (a,r)=1,
\qquad r\le(\log N)^A,
\]

we have `p>>r`, so `(p,r)=1`. The main term of the dense `b`-sum is proportional to

\[
\sum_{u\bmod r}e(apu/r),
\]

which is zero for every `r>1`.

With smooth weights, Poisson summation makes the remainder arbitrarily small because `B/r` is polynomially large. The perturbation `beta p` on a polylogarithmic major width is much smaller than `1/r`. With sharp boxes, boundary terms are still polynomially below the denominator-1 main.

Therefore the usual local singular series collapses to the trivial denominator-1 factor.

This is a genuine easier feature. In particular, local parity modulo 2 has been washed out: `p` is odd but the dense variable `b` is evenly distributed over parity classes, so `pb` is locally uniform.

However the hard Fourier mass has not disappeared; it reappears at denominator size comparable with `P`, as Section 5 shows.

---

## 4. Best elementary/sieve scale

Fix `b,d`, let `g=(b,d)`, and assume `g|N`. Put

\[
b=gb_0,
\qquad d=gd_0,
\qquad N=gN_0,
\qquad (b_0,d_0)=1.
\]

The equation becomes a pair of affine linear prime conditions

\[
p=p_0+d_0k,
\qquad
q=q_0-b_0k,
\tag{15}
\]

on an interval of length

\[
K_{b,d}\asymp\frac{P}{d_0}\asymp\frac{gP}{B}.
\tag{16}
\]

This immediately gives:

- no-prime lattice bound: `C_t(N) << N log^2 N (loglog N)^{O(1)}`;
- sieving one form / Brun–Titchmarsh scale: `<<_t N log N (loglog N)^{O(1)}`;
- two-dimensional Selberg/Brun upper sieve:
  \[
  \#\{k:p(k),q(k)\text{ prime}\}
  \ll_t \mathfrak S_{b,d,N}\frac{K_{b,d}}{(\log N)^2}.
  \]

After summing the `b,d` boxes and using

\[
\sum_{g|N}\frac1g\ll\log\log N,
\]

this yields (9).

Thus ordinary sieve already knows the correct **power** `N`; what it cannot do is turn the upper envelope into an asymptotic or a saving below that scale. This is precisely the parity limitation expected for two prime forms.

---

## 5. The hard minor after Poisson

For distinct primes `p,q~P`, the equation forces

\[
b\equiv N\bar p\pmod q,
\qquad d=(N-pb)/q.
\]

Poisson summation of the smooth `b`-sum gives

\[
\sum_{b\equiv N\bar p\,(q)}f_{p,q}(b)
=\frac1q\sum_{h\in\mathbb Z}
\widehat f_{p,q}(h/q)e_q(hN\bar p).
\tag{17}
\]

The Fourier transform is negligible beyond

\[
H\asymp q/B\asymp P/B=N^{2t-1}.
\tag{18}
\]

The zero frequency is (3). The nonzero frequencies produce (6).

This gives a useful conceptual answer to the question “where did the nontrivial major/singular-series structure go?” It was not replaced by randomness. The dense factor kills the **small rational denominators**, but exact discreteness of the sparse prime pair is encoded in a long family of reciprocal phases at denominator `q~P`.

---

## 6. Exact Bettin–Chandee normalization

Use the primary Bettin–Chandee theorem with

\[
M=N_{BC}=P,
\qquad A=H,
\qquad \vartheta=N_{Goldbach}.
\]

Then

\[
\frac{|\vartheta|A}{MN}
\asymp\frac{NH}{P^2}\asymp1.
\]

The coefficient norms on primes are

\[
\|1_{p\sim P}\|_2\asymp(P/\log P)^{1/2},
\]

and `||nu||_2 << H^(1/2)`. Restoring the Poisson factor `B/P` gives the two normalized powers (7).

For the first term,

\[
E_{BC,1}(t)-1=\frac{33t-17}{20}.
\]

Representative points are:

| `t` | `H` as a power of `N` | `H` as a power of `P` | `E_BC,1` | deficit |
|---|---:|---:|---:|---:|
| `17/33` | `N^(1/33)` | `P^(1/17)` | `1` | `0` |
| `21/40` | `N^(1/20)` | `P^(2/21)` | `813/800` | `13/800` |
| `9/17` | `N^(1/17)` | `P^(1/9)` | `87/85` | `2/85` |

The second term stays below `N` throughout the corridor (`15t/8<1` for `t<8/15`), so the first term is the unique binding BC obstruction here.

The prime support saves only logarithms in `||alpha||_2||beta||_2`; no fixed power of `N` is gained. Therefore there is no nonempty fixed subinterval of `(17/33,9/17)` on which the primary BC theorem proves the desired minor saving.

---

## 7. Why the newer theorem candidates do not fix the prime sector

### Assing–Blomer–Li

Their principal shifted-convolution statements keep a fixed Hecke/divisor structure in the shifted slot. Their closest Type-II proposition permits arbitrary coefficients in the product variables but sums a centered kernel over an unweighted/smooth modulus family; it does not supply an L1 absolute discrepancy with an arbitrary prime selector on the modulus family. Restricting the modulus average to primes is not a stated consequence.

**Verdict:** no direct match.

### Maynard Zhang-type Type II

The primary proposition genuinely permits prime-indicator or Möbius Siegel–Walfisz coefficients and gives an L1 discrepancy over factorable moduli `q_1q_2`. This is exactly why Route097 improves the factorable arithmetic subsector.

But the G209 long coordinate itself is prime. It has no divisor in the required nontrivial factor window. The factorable theorem therefore misses this arithmetic anatomy by support, not merely by a weak exponent.

**Verdict:** certified partial theorem elsewhere, not the prime complement.

### Wright fixed-factor refinement

Wright's primary theorem improves BC when the denominator already contains a fixed factor `R`. The source explicitly notes that `R=1` returns the relevant BC bound. The G209 prime denominator has no common power-sized fixed factor across the prime family. Treating each varying prime as `R` separately leaves the entire prime family to be restored outside the theorem and is not the stated result.

**Verdict:** no certified G209 gain.

---

## 8. Relation to a binary Goldbach-type obstruction

For a generic fixed `b,d`, the progression length in (15) is

\[
K\asymp P/B.
\]

Since

\[
B=P^{(1-t)/t},
\qquad
K=P^{(2t-1)/t},
\]

the G209 corridor corresponds to

\[
P^{8/9}\lesssim B\lesssim P^{16/17},
\qquad
P^{1/17}\lesssim K\lesssim P^{1/9}.
\]

A pointwise asymptotic for one fixed `(b,d)` would therefore be a Hardy–Littlewood two-linear-form prime problem in a very short progression with an enormous modulus. That is much stronger than current pointwise binary-prime technology.

The full G209 object is **not literally equivalent** to one such fixed problem, because the `b,d` average is substantial. That average is real analytic leverage: it is precisely what produces reciprocal-dispersion theorems such as Bettin–Chandee and explains why the region `t<17/33` is already tractable at the power level.

But the first strict post-BC collar is still a genuine binary-prime obstruction in the following robust sense:

- two prime conditions remain at one prescribed additive target `N`;
- an upper-bound sieve stops at the `N` main scale;
- a black-box binary circle estimate has `L2^2~N log N`;
- the exact pre-absolute-value averaging reduces to (6);
- the strongest directly matching audited reciprocal theorem is too large by the fixed power (8).

So G209 certifies **not an exact equivalence to classical binary Goldbach**, but a precise averaged binary-Goldbach/parity bottleneck.

---

## 9. Route093 bookkeeping: partial major deletion is illegal

The prime-prime sector is positive and has a genuine `N`-scale zero mode. It is therefore a textbook example of why Route093's deletion rule is necessary.

One may **not** argue:

> “The complete high-high two-Möbius shell has a tiny zero mode, therefore the prime-prime sector's major is tiny.”

That inference is false. The complete-shell cancellation uses signs and arithmetic anatomies absent from the prime-prime restriction.

The legal sequence is:

1. retain the prime-prime `h=0` term;
2. control its `h!=0` discrepancy;
3. control every complementary arithmetic anatomy similarly;
4. recombine all zero modes into the complete smooth two-Möbius shell;
5. only then invoke Route093 to cancel the complete-shell zero mode.

Step 2 is not currently proved in the strict G209 corridor by the audited inputs, so no shell deletion follows.

---

## 10. What is genuinely easier, and what remains open

### Certified easier features

1. `F_t` has exact prime-box representation uniqueness for `t>1/2`.
2. Its L1/L2 scales are elementary and explicit.
3. Every nontrivial small/polylogarithmic circle major has zero leading local factor.
4. The denominator-1 main is a one-variable-PNT / archimedean calculation, not a binary-prime theorem.
5. A two-dimensional upper sieve already gives the correct `N` power upper bound.

### Still open in this corridor

A fixed-target estimate strong enough to show that the nonzero-frequency expression (6) is `o(N)`—or the stronger Route-facing logarithmic margin needed after all bookkeeping—through any nonempty fixed subinterval of

\[
\frac{17}{33}<t<\frac9{17}
\]

for the **complete prime-prime arithmetic anatomy**.

The minimal new input could be phrased as a prime-supported refinement of the BC trilinear reciprocal theorem gaining more than

\[
N^{-\Delta(t)},
\qquad
\Delta(t)=\frac{33t-17}{20},
\]

beyond the generic L2-norm bound, or an equivalent averaged two-linear-prime theorem over the full dense `(b,d)` family. Merely saving additional powers of `log N` cannot cover a fixed interior `t`.

---

## Primary-source provenance

Independently inspected during G209:

- Assing–Blomer–Li primary TeX, `literature/assing_blomer_li_2005.13915.tex`, SHA-256 `5805686CB7BF581FF50DC8BA02893F41D91DE3876DF944AA01827421C3B53A7F`.
- Bettin–Chandee primary TeX copy, `outputs/G55/bettin_chandee_primary.tex`, SHA-256 `6DF1439B3E777A73D62134B432490B55BB6210CDFECC280FD6C07D09803C039E`.
- Maynard III primary TeX, `outputs/G127/sources/maynard_III/Uniform.tex`, SHA-256 `E7C53EAF47783EC05F6A589A677038831CFD131E17DE91E9B8AB81AD87133DE1`.
- Thomas Wright 2026 primary TeX, `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, SHA-256 `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`.

Project bookkeeping sources: Routes085/086/093/094/096/097 and G196; G178/G164 were used only as post-hoc cross-checks.

---

## Final status

- `F_t` support uniqueness: **PROVED LEMMA**.
- `||F_t||_1~N`, `||F_t||_2^2~N log N`: **PROVED SCALE**.
- physical / zero-mode main scale: **`N`**.
- nontrivial polylog small-denominator major main: **ZERO**.
- denominator-1 major: **`kappa_t(W)N+o(N)`** on standard smooth boxes.
- best elementary/sieve upper power: **`N` up to harmless local polylogarithms**, no asymptotic.
- post-Poisson hard object: **prime-prime reciprocal trilinear form with `H=N^(2t-1)`**.
- Bettin–Chandee coverage for fixed interior `t>17/33`: **NO**; fixed power deficit `(33t-17)/20`.
- ABL direct match: **NO**.
- Maynard factorable-modulus absorption of prime anatomy: **NO**.
- Wright fixed-factor absorption of prime anatomy: **NO**.
- complete prime-prime minor theorem on any certified fixed subinterval of `(17/33,9/17)`: **NO AUDITED INTERVAL**.
- separate deletion of the prime-prime major: **ILLEGAL BY ROUTE093**.
- Goldbach closure: **NO**.
