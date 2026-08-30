# G114 RESULT — optimizing the hyperbola cutoff against actual theorem interfaces

**Verdict:** no currently audited theorem closes the exact least-prime / rough-parity Möbius–prime packet for any of the requested choices of `alpha`.  The best *theorem-facing* regime is a fixed power just below

\[
\boxed{\alpha=N^{1/10-\varepsilon}}
\]

because this is the largest root-scale least-prime range compatible with Runbo Li's bilinear-modulus inequalities and it is simultaneously the scale closest to Maynard's convenient `x^{1/10}` / `x^{2/5}` factorization.  This is only a geometric near-hit: Runbo Li has a fatal **fixed-residue** hypothesis for the Goldbach residue `a=N\asymp x`, while Maynard does not retain the exact rough/squarefree quotient selector and reflected Möbius weight.  ABL has the complementary advantage (Goldbach-sized residue is legal) but not the arbitrary complement coefficient.  G90's MQW/Pascadi/Wright savings occur on the wrong post-dispersion or multiplicative variable side and cannot be imported.

The strongest hostile correction is that Route065's rough-density gain and Route064's `log p` derivative reduction are **not independent multiplicative bonuses**.  If the `p`-blocks are ultimately recombined by absolute values, then the paired physical coefficient restores an envelope of order `N`, essentially independent of `alpha`.  An `alpha` choice is useful only if an external theorem exploits the joint signed `p,r` structure before that absolute recombination.

Goldbach remains open.

---

## 1. Notation and the two budgets

Put

\[
L=\log N,\qquad L_2=\log\log N,\qquad L_3=\log\log\log N,
\qquad a=\log\alpha.
\]

The parent routes require comparison with two distinct scales:

- global centered margin: `N/L` (Route006 after the Route008/010 joint-margin audit);
- local/dyadic conservative cell scale: `N/L^2` (including the Route010 witness constant `2e^gamma log 2`, which does not change the logarithmic exponent).

The least-prime pairing of Route064 gives, on the physical mutual-high sector, a coefficient bounded by

\[
\log p\le \log\alpha=a,
\]

instead of an unsuppressed `log N`.  Thus the **pointwise derivative gain** relative to the original logarithm is

\[
D_\alpha:=\frac{L}{a}.
\]

This pointwise gain must not be confused with a gain after summing over all least primes.

---

## 2. Rough-packet density and the saving that an external theorem would need

For a fixed least prime `p<=alpha`, the standard upper-sieve envelope used in Route065 is

\[
U_p\ \ll\ \frac{N}{p\,a}
\]

(up to the local singular factor and harmless iterated logarithms).  Mertens' prime reciprocal estimate gives

\[
\sum_{p\le\alpha}\frac1p=\log\log\alpha+O(1)=\log a+O(1),
\]

hence the **unit-weight** rough envelope

\[
\boxed{U_0(\alpha)\ll N\frac{\log a}{a}.}
\]

Therefore, if a signed Möbius–prime theorem is normalized against this unit-weight envelope, its required cancellation factor is

\[
\boxed{F_{\rm global}(\alpha)\asymp \frac{L\log a}{a}}
\]

to beat `N/L`, and

\[
\boxed{F_{\rm local}(\alpha)\asymp \frac{L^2\log a}{a}}
\]

to beat `N/L^2`.

Equivalently, the theorem would need a relative error at most `a/(L log a)` globally and `a/(L^2 log a)` locally, before any extra singular-series loss.

### Hostile correction: restore the actual paired `log p`

If one first proves only a per-`p` bound and then sums `p`-blocks by triangle inequality, the paired physical coefficient contributes `log p`.  Since

\[
\sum_{p\le\alpha}\frac{\log p}{p}=\log\alpha+O(1)=a+O(1),
\]

we instead get

\[
\frac{N}{a}\sum_{p\le\alpha}\frac{\log p}{p}\asymp N.
\]

Thus the coefficient-weighted absolute envelope is

\[
\boxed{U_{\log p}(\alpha)\asymp N,}
\]

and the required saving becomes approximately

\[
\boxed{L\quad\text{globally},\qquad L^2\quad\text{locally},}
\]

with essentially **no first-order dependence on `alpha`**.  This is why one may not multiply the derivative gain `L/a` by the rough-density gain `a/(\log a)` and advertise both as free improvements: the `p`-summation couples them.

A theorem that keeps the signed `p,r` sum joint can still do better; the point is that such a joint theorem is precisely what is missing.  Also, the displays above suppress local singular factors.  If one replaces a normalized local factor by only the crude uniform bound `\mathfrak S(N)\ll L`, an additional logarithm can be lost; a usable theorem should ideally preserve the local normalization rather than pay that worst-case loss.

---

## 3. Standard coefficient/BV/nonprimitive constraints as functions of `alpha`

Route061 + the hostile G106 audit give the sharpened coefficient-core error, at the worst triangular-mean endpoint `R\asymp alpha`, of the form

\[
\delta_{\rm coeff}(\alpha)
\ll a^C L_2^C e^{-c\sqrt a}.
\]

For one fixed cutoff function to give **every fixed logarithmic saving** after finite polylogarithmic losses, the clean G106 condition is

\[
\boxed{\frac{\sqrt a}{L_2}\to\infty}
\qquad\Longleftrightarrow\qquad
\frac{a}{L_2^2}\to\infty.}
\]

For `alpha=N^{eta(N)}`, this is

\[
\boxed{\frac{\eta(N)L}{L_2^2}\to\infty.}
\]

The other standard errors impose a different, much looser upper restriction.  Taking the low-side squarefree cutoff `B=L^K`, Route061 has prime-progression moduli

\[
[b^2,d]\le \alpha B^2.
\]

Classical maximal Bombieri–Vinogradov therefore safely contains all listed subpowers, and a fixed power `alpha=N^eta` whenever `eta<1/2` with fixed slack.  The remaining elementary errors are:

- large-`b`: `O(N L^4/B)`, made smaller than either budget by choosing `K` large;
- noncoprime: `O(alpha B L^{O(1)})`, negligible for every fixed `eta<1` and for all listed subpowers;
- complementary triangular endpoint `m\ll alpha^2`: trivial contribution `alpha^2 L^{O(1)}`, negligible against `N/L^2` for fixed `eta<1/2` and for subpower `alpha`;
- proper prime powers / analogous nonprimitive pieces: `N^{1/2}L^{O(1)}`, negligible against both budgets.

Hence the clean unconditional fixed-power window for the standard side is

\[
0<\eta<1/2,
\]

whereas the lower G106 condition matters only when `eta(N)` tends to zero very rapidly.

---

## 4. Candidate cutoff table

The following table records the paired derivative size, unit-weight rough mass, and the **factor of cancellation** required from a correctly matched signed Möbius–prime theorem.

| cutoff | `a=log alpha` | paired derivative | unit rough envelope `U_0` | factor for `N/L` | factor for `N/L^2` | standard errors |
|---|---:|---:|---:|---:|---:|---|
| `N^eta`, fixed `0<eta<1/2` | `eta L` | `eta L` | `~ N L_2/(eta L)` | `~ L_2/eta` | `~ L L_2/eta` | safe; coefficient error exponentially stronger than log powers |
| `N^{eta(N)}` | `eta L` | `eta L` | `~ N log(eta L)/(eta L)` | `~ log(eta L)/eta` | `~ L log(eta L)/eta` | all-log coefficient control requires `eta L/L_2^2 -> infinity`; BV also needs upper slack below `1/2` |
| `exp(L/L_2)` | `L/L_2` | `L/L_2` | `~ N L_2(L_2-L_3)/L` | `~ L_2(L_2-L_3) ~ L_2^2` | `~ L L_2^2` | very safe; `N^{o(1)}` and far inside BV |
| `exp(L_2^3)` | `L_2^3` | `L_2^3` | `~ 3N L_3/L_2^3` | `~ 3L L_3/L_2^3` | `~ 3L^2 L_3/L_2^3` | G106 safe by a large margin; far inside BV |

For every row, if the `log p` physical weights are restored and the `p`-blocks are recombined absolutely, replace the last two “required factor” columns by approximately `L` and `L^2` respectively.

Two consequences are immediate.

1. **Within the unit-weight model, the larger admissible `alpha` is, the easier the parity-density requirement becomes.**  The very small G106 cutoff `exp(L_2^3)` is therefore analytically expensive on the parity side.
2. **Derivative shortening alone does not create a net gain after absolute `p`-summation.**  A subpower cutoff is attractive only if its short least-prime variable unlocks a theorem unavailable at fixed power, not because `log p` is smaller by itself.

Among the two specified subpowers, `exp(L/L_2)` is decisively better than `exp(L_2^3)` for rough density while still satisfying the G106 coefficient criterion with enormous room.  Thus, if a future theorem merely asks for `p=N^{o(1)}`, one should use the **largest subpower its hypotheses tolerate**, not the smallest G106-safe cutoff.

---

## 5. Plugging in the actual current theorem interfaces — no variable-side cheating

### 5.1 Runbo Li, arXiv:2602.20917v6, Theorem 1.1

The primary text states bilinear modulus weights with

\[
Q_1^2Q_2<x^{1-\varepsilon},\qquad Q_1^7Q_2^{12}<x^{4-\varepsilon},
\]

and an error `x/(log x)^A` for arbitrary fixed `A`, but **for any fixed nonzero integer residue `a`**.

At the least-prime root geometry, write

\[
p\asymp x^{\pi},\qquad u\asymp x^{\upsilon},\qquad \pi+\upsilon=1/2,
\]

and use the favorable orientation `Q_1=u`, `Q_2=p`.  Then

\[
2\upsilon+\pi<1
\]

is automatic for `pi>0`, while

\[
7\upsilon+12\pi<4
\iff \frac72+5\pi<4
\iff \boxed{\pi<1/10}.
\]

So **pure modulus geometry** allows every least-prime block up to `p<x^{1/10-o(1)}`.  This is the strongest present reason to prefer

\[
\alpha=N^{1/10-\varepsilon}
\]

over a much smaller subpower.

But the theorem cannot be applied to the Goldbach progression residue `a=N\asymp x`, because its residue is fixed as `x` varies.  In addition, the exact least-prime quotient has rough/squarefree restrictions and a coupled reflected-Möbius selector not supplied by the theorem's bare modulus weights.  Therefore Runbo Li's actual proven `log^{-A}` saving contributes

\[
\boxed{\text{no established saving for the exact G114 target}.}
\]

If a uniform-growing-residue, exact-selector extension existed, the theorem's arbitrary logarithmic saving would easily beat both the `N/L` and `N/L^2` unit-weight requirements.  That extension is not currently available.

### 5.2 Assing–Blomer–Li

The primary Type-II/PrimeAP machinery allows

\[
Q\le x^{1/2+\delta},\qquad |a_1|\le x^{1+\delta}
\]

(with the other small parameters in the stated ranges), and the PrimeAP proof obtains arbitrary logarithmic savings after its conductor parameter is chosen as a logarithmic power.  Thus the **Goldbach-sized residue is legal**, unlike Runbo Li.

However the available ABL statements control their specific prime-in-AP / multiplicative-convolution / Titchmarsh structures, not an arbitrary complement coefficient

\[
\mu(r)\,1_{P^-(r)>p}
\]

with the exact least-prime quotient, physical endpoint, and centered subtraction.  Hence ABL is the complementary near-hit but again gives

\[
\boxed{\text{no established saving for the exact G114 target}.}
\]

Changing `alpha` cannot repair this coefficient-interface mismatch.

### 5.3 Maynard, *Primes in arithmetic progressions to large moduli III*

The primary source is genuinely uniform in the residue class on its stated factorable objects and gives errors `x/(log x)^A`.  Its weak/full-prime architecture prominently uses a factor near

\[
x^{1/10}
\]

and a complementary factor near

\[
x^{2/5}.
\]

Consequently the root decomposition `p*u\asymp x^{1/2}` is geometrically closest when

\[
p\asymp x^{1/10},\qquad u\asymp x^{2/5}.
\]

This again points to `alpha` just below `N^{1/10}` rather than to `N^{0.01}` or a deep subpower.  But G100's hostile interface audit remains decisive: the exact rough/squarefree quotient selector and reflected Möbius coefficient are not one of Maynard's supplied prime weights, and generic lower-`p` blocks have the wrong convenient-factor geometry.  Therefore the arbitrary log saving in Maynard's theorem cannot legally be assigned to G114's packet.

### 5.4 Wright / Fouvry–Radziwill

Wright's primary theorem genuinely improves an unbalanced **multiplicative convolution** and his Bettin–Chandee variant has the condition `M << N^2`; the corollary gives arbitrary logarithmic AP saving in its legal convolution range and permits a growing residue in some cases.  G100 already checked that a very short `x^{0.01}` factor can look numerically attractive in the root regime.

The fatal point is semantic: G114's `p` divides the **complement** `N-n`, whereas the Wright/FR short variable belongs to the prime-side multiplicative convolution `mn`.  Moving `p` across the Goldbach reflection is exactly the forbidden variable-side cheat.  Thus its saving is not a G114 saving.

### 5.5 G90: MQW, Pascadi, Blomer–Pascadi

G90's strongest local MQW insertion gives a relative `x^{-1/20+o(1)}` saving in its own fixed-modulus Kloosterman cell, but after restoring the outer modulus family it still misses that cell's target by `x^{3/20+o(1)}`.  More importantly for G114, MQW is a **fixed-modulus** theorem and the G90 spectral objects occur after a different dispersion/Cauchy architecture; they do not estimate the complement-side rough Möbius–prime sum above.

Pascadi's level averaging improves the Archimedean exceptional spectrum, while the finite-place large Goldbach scalar is exactly the extension that G90 found to be missing.  Blomer–Pascadi is likewise not the required complement-side signed theorem.  The hypothetical G90 `FPLS-FI` improvement is not a proved theorem and is excluded from the present optimization.

Hence no `x^{-1/20}`, `x^{-7/2000}`, or similar power from G90/G100 may be inserted into the G114 saving table.

---

## 6. Which `alpha` is optimal?

There are three different senses of “optimal,” and conflating them is dangerous.

### A. Standard-error / unit-sieve optimum with no external theorem restriction

For fixed powers, larger `eta<1/2` lowers `U_0` and the required unit-weight saving.  Thus standard BV/coefficient bookkeeping alone would push `alpha` as high as possible below the square-root boundary.  This does **not** solve the signed packet and gives little derivative shortening.

### B. Best match to current theorem geometry

The unique useful current numerical boundary is Runbo Li's exact root inequality `pi<1/10`, reinforced by Maynard's `1/10` / `2/5` convenient factorization.  Therefore

\[
\boxed{\alpha=N^{1/10-\varepsilon}}
\]

is the best current-theorem-facing regime.  At this cutoff,

\[
\log\alpha=(1/10+o(1))L,
\]

so the pointwise derivative is reduced only by a constant factor about `10`, while

\[
U_0\asymp \frac{10N L_2}{L},
\]

and a correctly matched unit-weight theorem would need only about

\[
10L_2\quad\text{globally},\qquad 10L L_2\quad\text{locally}
\]

of cancellation.  Any genuinely applicable arbitrary-log-saving theorem would be more than enough.  The current theorems fail their interfaces before this saving can be used.

### C. Best listed subpower if a future theorem demands `p=N^{o(1)}`

Use

\[
\boxed{\alpha=\exp(L/L_2)}
\]

rather than `exp(L_2^3)`, unless the future theorem specifically requires the smaller cutoff.  It is still `N^{o(1)}`, still satisfies G106 and BV with huge room, but has a much smaller parity-density tax.

---

## 7. Final obstruction / theorem target

No alpha optimization removes the structural requirement for a new theorem.  A sufficient external input would have to estimate the **joint signed least-prime packet before absolute recombination**, schematically

\[
\sum_{p\le\alpha}(\log p)\sum_{\substack{r\ \mathrm{rough}\;P^-(r)>p}}
\mu(r)\,\Lambda(N-pr)
\]

(and the exact transition/even-parity/centered variants from Route064), uniformly for the Goldbach-sized shift `N`, with physical endpoints and squarefree/rough restrictions preserved.

If such a theorem works at fixed-power least primes, `alpha=N^{1/10-epsilon}` is presently the most economical interface target.  If it only works for subpower least primes, maximize `alpha` within that theorem's permitted subpower range; among the two explicit choices in G114, `exp(L/L_2)` is preferable.

**Status classification:**

- G106 subpower coefficient mechanism: survives and quantitatively supports all listed subpowers.
- Route065 unit rough-density formulas: survive, but they must not be multiplied independently by the derivative gain once `log p` is restored.
- A currently proved exact signed Möbius–prime theorem closing the packet: **none verified**.
- `alpha=N^{1/10-epsilon}`: **closest theorem-interface regime, not a closure**.
- Goldbach conjecture: **open**.

---

## 8. Primary-source / local provenance checked in G114

- `00_RESEARCH_PROTOCOL.md`.
- `synthesis/PARENT_ROUTE_061_subpower_hyperbola_zero_free_extension.md`.
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`.
- `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md`.
- `synthesis/PARENT_ROUTE_065_alpha_tradeoff_parity_density.md`.
- `outputs/G87/RESULT.md`, `outputs/G90/RESULT.md` + relevant `TRACE.md`, `outputs/G100/RESULT.md` + relevant `TRACE.md`, `outputs/G106/RESULT.md`.
- Huang–Li primary TeX: `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`.
- Runbo Li primary cached text: `outputs/G38/runbo_li_2602.20917.txt`, Theorem 1.1 and introduction fixed-residue convention.
- Assing–Blomer–Li primary TeX: `literature/assing_blomer_li_2005.13915.tex`, Type-II and PrimeAP sections.
- Maynard primary source archive: `literature/maynard_2006.08250_source.tar`, member `Uniform.tex`.
- Wright primary TeX: `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, Theorem `BCimprovement` and unbalanced-convolution corollary.

No Lean/lake command was used.  No push was performed.
