# G765 — Bettin–Chandee / Fouvry–Shparlinski upper bound on the Li–Liu semiprime mass

**Status:** `proved_interface_barrier + conditional quantitative upper-sieve envelope`; **no Goldbach proof**.  The requested route does not produce an upper bound on the actual positive Li–Liu semiprime contribution small enough to separate the prime branch.  The obstruction is the positive zero-frequency / sieve main term, not the presently available strength of the nonzero-frequency Kloosterman estimates.

## 1. Exact fixed-target object

Fix one sufficiently large adversarial even integer `N`.  Li–Liu define

\[
D_{1,a}(N)=\#\{p\le N:N-p=rq,\ r\le q^{a-1}\},
\]

where `p,q` are prime and `r` is either `1` or prime.  At `a=1.9`, write

\[
D_{1,1.9}(N)=D_{\rm prime}(N)+D_{\rm sp}(N),
\]

with

\[
D_{\rm sp}(N)
=\#\{(p,r,q):p,r,q\ \hbox{prime},\ N=p+rq,\ r\le q^{9/10}\}.
\]

If `m=rq`, then the semiprime restriction is exactly

\[
r\le m^{9/19},\qquad q\ge m^{10/19}.
\]

Since `r<q` in this corridor, the ordered factorization is unique.  Thus this is a **positive one-count object**.  There is no Möbius, kappa, root-number, or other sign available in `D_sp` itself.

Li–Liu's Proposition 4.1 introduces the auxiliary physical weight

\[
\begin{aligned}
w(n)=&\,\mathbf 1_{P^-(n)\ge N^\alpha}
-\mathbf 1_{\Omega(n)=2}\mathbf 1_{P^-(n)\ge N^\tau}\\
&+\mathbf 1_{\Omega(n)\ge3}\mathbf 1_{P^-(n)\ge N^\tau}
-\mathbf 1_{\Omega(n)\ge3}\mathbf 1_{P^-(n)\ge N^\alpha}.
\end{aligned}
\]

Their proof observes that `w(n)` is literally `0` or `1`, and on the semiprime branch it is `1` exactly when

\[
N^\alpha\le r<N^\tau,\qquad q>\varepsilon N^{1-\tau}.
\]

For the unconditional `(1+1.9)` theorem,

\[
\alpha=\frac4{53},\qquad \beta=\frac4{33},\qquad
\gamma=\frac3{11},\qquad \tau=\frac9{19}-\varepsilon.
\]

This distinction matters.  The final twelve-term Proposition 4.3 inequality is obtained by adding two different earlier weighted inequalities and then applying Buchstab decompositions.  Its signed combination of `G_j` is **not itself an exact signed formula for `D_sp`**.  Any attempt to recover a physical sign from that final combination after a positive norm would therefore be invalid.

## 2. What additive reciprocity actually sees

Localize the semiprime branch at `r\asymp R`, and introduce a sieve/progression modulus `d`.  The relevant prime progression has the shape

\[
q\equiv N\bar r\pmod d,
\]

so its discrepancy can be written schematically as

\[
E_d(R)=
\sum_{\substack{r\asymp R\\r\ {m prime}}}
\left(
\pi(I_r;d,N\bar r)
-\frac{\pi(I_r;(\cdot,d)=1)}{\varphi(d)}
\right),
\]

where `I_r` is the interval forced by `N=p+rq` and the localization of `p`.

After additive completion, Vaughan/Heath–Brown decomposition, or dispersion, every **nonzero** frequency contains reciprocal phases of the schematic form

\[
e\!\left(\frac{hN\bar r}{d}\right),
\]

or completed Kloosterman sums generated from such phases.  This is exactly the interface at which Bettin–Chandee, Duke–Friedlander–Iwaniec, Fouvry–Shparlinski, or Blomer–Pascadi can help.

But the frequency `h=0` is the positive progression main term.  It is the term

\[
\frac{1}{\varphi(d)}\times\{\hbox{number of eligible }q\},
\]

and none of the cited reciprocal/Kloosterman estimates cancels it.  Cauchy–Schwarz or an `L^2` norm may legally bound the nonzero-frequency remainder, but once that positive norm is taken one cannot re-use any former arithmetic sign to subtract the zero mode from `D_sp`.

This yields the central interface lemma.

> **Zero-mode barrier lemma.**  In a fixed-`N` positive upper-bound treatment of the Li–Liu semiprime branch, the standard additive-reciprocity/dispersion transforms split the count into a positive sieve main term plus oscillatory nonzero-frequency errors.  Bettin–Chandee, DFI, Fouvry–Shparlinski, and Blomer–Pascadi estimates apply only to the oscillatory component.  Therefore stronger versions of these estimates can improve the error or the admissible distribution level, but cannot turn the physical semiprime count into an error-only quantity.

This is an interface statement, not a conjectural asymptotic.

## 3. Direct primary-source theorem checks

### Bettin–Chandee

Bettin–Chandee, *Trilinear forms with Kloosterman fractions* (arXiv:1502.00769; published Adv. Math. 328 (2018)), Theorem 1 controls

\[
\sum_{a,m,n}\alpha_m\beta_n\nu_a
 e\!\left(\vartheta a\bar m/n\right)
\]

for arbitrary complex coefficient sequences, with a power-saving trilinear bound.  This is a strong match for a nonzero reciprocal-frequency block after the physical variables have been retained into the coefficient slots.  It is nevertheless an oscillatory theorem; it supplies no cancellation for the zero frequency.

### Fouvry–Shparlinski

Fouvry–Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150 (2011), Theorem 3.3 gives, uniformly for `1\le x\le Q^{3/2}`,

\[
\sum_{q\asymp Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
\left(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6}\right)Q^\varepsilon,
\]

where `S_q(a;x)` is a reciprocal-prime exponential sum.  This is especially well aligned with an unbalanced prime `r` after reciprocity, but again it controls a nonzero exponential mode rather than the positive principal density.

### Blomer–Pascadi

The cached primary source `literature/blomer_pascadi_2607.24311/main.tex`, Theorem `bilinear-forms-balanced-lengths`, proves for arbitrary sequences

\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c)
\ll \|\alpha\|\|\beta\|c^{1+o(1)}
\left(
\frac{L^{1/8}}{c^{3/32}}+
\frac{L^{5/16}}{c^{3/16}}+
\frac{L^{2/3}}{c^{7/18}}
\right)
\]

in its balanced-length notation.  At length `L\asymp c^{1/2}` this saves `c^{-1/32}` over the critical trivial scale.  It is a post-completion bilinear Kloosterman theorem and therefore has the same zero-mode limitation.

### DFI

Duke–Friedlander–Iwaniec, *Bilinear forms with Kloosterman fractions*, Invent. Math. 128 (1997), 23–43, is the classical bilinear reciprocal-fraction input.  For G765 I use it only as an interface comparison, not as a new positive theorem input: the modern Bettin–Chandee source explicitly records the relevant DFI-type bilinear estimate.  Its structural role is again confined to oscillatory reciprocal fractions.

**Conclusion of the theorem test:** all four technologies are potentially useful for the same part of the calculation — the nonzero-frequency remainder — but none addresses the positive main term that must be bounded if the final target is the actual `D_sp`.

## 4. Quantitative positive corridor calculation

The obstruction can be made numerical on the actual Proposition 4.1 semiprime corridor.  Ignore endpoint `\varepsilon` losses for the displayed limiting constant and set

\[
\alpha=\frac4{53},\qquad \tau=\frac9{19}.
\]

For the positive semiprimes with `N^\alpha\le r<N^\tau`, a switching upper sieve starts from a population of prime pairs whose principal size is

\[
X_{\alpha,\tau}
=(1+o(1))\frac{N}{\log N}
\int_\alpha^\tau\frac{du}{u(1-u)}.
\]

The integral is exactly

\[
I_{\alpha,\tau}
=\log\!\left(
\frac{\tau/(1-\tau)}{\alpha/(1-\alpha)}
\right)
=\boxed{\log(441/40)}
=2.4001654213\ldots .
\]

The factor `1/[u(1-u)]` has a transparent origin: prime density for `r=N^u` contributes `du/u`, while the prime `q\asymp N/r` contributes the reciprocal logarithmic factor `1/(1-u)`.

Grant the same weighted level-`1/2` mean-value input used by Li–Liu.  A standard dimension-one upper linear sieve with final primality cutoff `z=N^{1/2}` has `s=1` and the principal Goldbach sieve factor `8C(N)/\log N`.  Consequently its principal upper-sieve envelope for this **actual positive corridor** is

\[
D_{\rm sp}^{[\alpha,\tau]}(N)
\ \lesssim\ 
8I_{\alpha,\tau}\,C(N)\frac{N}{\log^2N}
\]

before harmless endpoint/local-factor corrections, namely

\[
\boxed{8I_{\alpha,\tau}=19.2013233707\ldots .}
\]

This displayed bound is classified **conditional on the weighted mean-value input as stated and used in Li–Liu Lemma 3.1**; I did not promote it to a new independently source-audited Pan–Ding theorem in this child because the original scan was not retrievable during this run.  The zero-mode conclusion itself does not depend on this provenance issue.

There is an even stronger architecture test.  Suppose, unrealistically favorably, that all reciprocal/Kloosterman work supplied a full distribution level `\theta` up to `1`.  For `1/2\le\theta\le1`, with `z=N^{1/2}`, the linear-sieve parameter is `s=2\theta`; in the relevant range `F(s)=2e^\gamma/s`.  The zero-mode envelope becomes

\[
\boxed{\frac{4I_{\alpha,\tau}}{\theta}
 C(N)\frac{N}{\log^2N}}.
\]

Numerically:

| assumed distribution level `\theta` | principal constant `4I/\theta` |
|---:|---:|
| `1/2` | `19.20132337` |
| `4/7` | `16.80115795` |
| `3/5` | `16.00110281` |
| `1` | `9.600661685` |

Li–Liu's theorem concludes only

\[
D_{1,1.9}(N)>0.0004\,C(N)\frac{N}{\log^2N}.
\]

Thus even the **idealized level-one** version of this same positive upper-sieve architecture leaves a principal constant about `9.60066`, over four orders of magnitude larger than `0.0004`.  No fixed power saving on the nonzero modes can repair that constant mismatch because the `9.60066` is the zero mode itself.

This numerical phenomenon is consistent with Li–Liu's own calculations: when they replace an unconditional level-`1/2` input by a near-Elliott–Halberstam input in one of their upper-sieve terms, the relevant principal constant is approximately halved rather than annihilated.  Better distribution improves `F(s)`; it does not remove `V(z)X`.

## 5. The full physical semiprime branch is even less suitable for a tiny upper bound

The preceding calculation deliberately removed the very small `r` range and only considered the certificate corridor `r\ge N^{4/53}`.  For the full physical branch, a Hardy–Littlewood/sieve-main-term model at fixed `r` gives the scale

\[
\asymp C(N)\frac{N}{r\log^2N}
\]

(up to the `1/(1-u)` and local factors).  Summing over prime `r\le N^{9/19}` introduces

\[
\sum_{r\le N^{9/19}\atop r\ {m prime}}\frac1r
\sim\log\log N.
\]

Therefore the expected positive size of the **full** `D_sp` is of order

\[
C(N)\frac{N\log\log N}{\log^2N},
\]

not a tiny fixed multiple of `C(N)N/\log^2N`.

This paragraph is explicitly **heuristic/main-term guidance**, not a proved lower bound for `D_sp(N)`.  It explains why trying to prove `D_sp<0.0004 C(N)N/\log^2N` is not merely technically ambitious but points in the wrong size direction.

## 6. Consequence for the Li–Liu branch-separation program

The requested strategy does not close the `(1+1.9)` gate:

\[
\boxed{
\text{stronger reciprocity/dispersion can shrink the semiprime error,}
\quad
\text{but not the positive semiprime main mass.}
}
\]

In particular, it is invalid to argue

1. expand the positive semiprime branch;
2. use Cauchy/dispersion and a Kloosterman theorem to save a power on nonzero modes;
3. conclude the entire `D_sp` is power-saving.

Step 3 drops the zero mode.  Nor can one recover a pre-Cauchy Möbius/kappa/root-number sign afterward, because the physical Li–Liu semiprime branch being bounded has coefficient `+1`.

The viable successor architecture must therefore alter the **certificate before positivity**, rather than merely strengthen the dispersion estimate after the positive semiprime count is formed.  Examples of theorem targets that are not ruled out by G765 are:

- a new weighted-sieve identity in which the undesired semiprime configurations carry a genuinely signed coefficient while the prime branch remains positive;
- a direct positive lower bound for the `r=1` prime branch inside a refined certificate;
- a coupled inequality comparing semiprime mass to another negatively weighted physical branch before any `L^1/L^2` norm erases signs;
- a structural restriction forcing a much thinner semiprime corridor than Li–Liu's current `4/53\le\log r/\log N<9/19` range.

Merely replacing the current nonzero-frequency estimate by Bettin–Chandee, Fouvry–Shparlinski, Blomer–Pascadi, DFI, or even an ideal level-one distribution theorem is insufficient within the positive-upper-bound architecture studied here.

## 7. Claim ledger

- Exact Li–Liu definition of `D_{1,1.9}` and semiprime corridor: **literature / primary-source checked**.
- Proposition 4.1 semiprime weight is positive unit weight on `N^\alpha\le r<N^\tau`: **literature / primary-source checked**.
- Final Proposition 4.3 twelve-term RHS is not an exact signed formula for `D_sp`: **proved by reading the construction of the inequality**.
- Reciprocal/Kloosterman inputs act on nonzero-frequency oscillatory pieces and leave the zero mode: **proved interface lemma**.
- `I_{\alpha,\tau}=\log(441/40)`: **proved elementary calculation**.
- `8I=19.2013233707...` and ideal-level-one `4I=9.600661685...`: **exact/diagnostic arithmetic from the displayed sieve model**.
- The `8I` unconditional-envelope implementation: **conditional on Li–Liu Lemma 3.1 / the Pan–Ding weighted mean-value input as quoted by Li–Liu; original-source scan not independently retrieved in this run**.
- Full-branch `N\log\log N/\log^2N` size: **heuristic main-term guidance only**.
- Goldbach conjecture: **OPEN**.

## 8. Primary references inspected

1. Jiamin Li and Jianya Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224v2 (2026): definition of `D_{1,a}`, Proposition 4.1 weight, Proposition 4.3 construction, linear-sieve lemmas, and final theorem constant.
2. Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769 / Adv. Math. 328 (2018), Theorem 1.
3. Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150 (2011), 285–314, Theorem 3.3.
4. Valentin Blomer and Alexandru Pascadi, cached 2026 primary TeX `literature/blomer_pascadi_2607.24311/main.tex`, theorem `bilinear-forms-balanced-lengths`.
5. W. Duke, J. Friedlander and H. Iwaniec, *Bilinear forms with Kloosterman fractions*, Invent. Math. 128 (1997), 23–43; used here only for theorem-interface comparison.

No withdrawn/corrected theorem was used positively.  No target averaging was used to infer a fixed-`N` result.
