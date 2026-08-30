# G61 RESULT — hostile audit of the high-order Heath--Brown binary/triple reduction

Date: 2026-08-29

Status: **[Route039 partially verified, materially corrected]**. The high-order Heath--Brown idea really does remove every separate `j=1`, `j=2`, and `j=3` cell at a balanced root-adjacent semiprime modulus once a fixed order `K>24` is chosen. The exact thresholds are `K>8` for the unrestricted binary-divisor reduction and `K>24` for Maynard's `Triple`; `K=26` has comfortable fixed power margins. However, the advertised conclusion that the first stable survivor is specifically “four quarter-scale long factors” is **too narrow and is refuted as stated**. The first stable **effective-factor count** is four, but the surviving pure four-unweighted-factor layer contains a relative-open non-quarter region, for example the exponent box around `(0.18,0.18,0.32,0.32)`. Increasing `K` does not shrink its cross-`j` coefficient: after exact pure-sector compression the four-factor coefficient is always `-1`.

A second scope warning remains: G58 only proves the `r>=5` medium-gap/all-gap mechanism cellwise; its `r=5` logarithmic reserve does not justify a crude global summation over every high-order HB dyadic cell. Thus G61 verifies a strong low-`j` / low-effective-factor reduction, **not** a complete proof that every sector except one four-factor box has been eliminated.

Goldbach's conjecture remains open.

---

## 1. Primary statements checked

The audit read the local primary sources, not only parent summaries:

- Lichtman archive `literature/lichtman_2309.08522_source.tar`, member `primesAPGold2.tex`:
  - `lemma:HeathBrown`;
  - `proposition:DoubleDivisor`;
  - the proof of `theorem:Factorable` using them.
- Maynard archive `literature/maynard_2006.08250_source.tar`, member `Uniform.tex`:
  - `lmm:DoubleDivisor`;
  - `lmm:Partition` and `lmm:Separation`;
  - `prpstn:Triple` and its proof;
  - `prpstn:Zhang`;
  - Maynard's explicit discussion of the four-`x^(1/4+O(delta))` obstruction.

The Lichtman/Maynard TeX displays of the Heath--Brown identity contain the known sign/index typographical issues. The standard normalization used here is

\[
\Lambda(n)=\sum_{j=1}^{K}(-1)^{j-1}\binom Kj
\sum_{\substack{n=m_1\cdots m_j n_1\cdots n_j\\m_i\le 2x^{1/K}}}
\mu(m_1)\cdots\mu(m_j)\log n_1,
\qquad n\le 2x.
\tag{HB}
\]

The cutoff and arbitrary fixed order are exactly the properties needed below. The task-local `hb_identity_probe.py` independently sanity-checks the corrected-sign formula coefficientwise in the formal basis `{log p}` with exact integer arithmetic, including `K=26`.

For fixed `K`, all combinatorial constants and dyadic losses are harmless: `sum_j binom(K,j)=2^K-1`, and at `K=26` even a naive scale decomposition contributes only a fixed power of `log x` (at worst `log^52 x` before more economical grouping). Every sourced distribution theorem below has arbitrary log-power saving, so one starts with a correspondingly larger source exponent `A`.

---

## 2. `j=1`: verified, with a simpler endpoint argument

Fix `m=m_1`. For primitive residue `(a,q)=1`:

- if `(m,q)>1`, both the hard congruence indicator and the coprime mean are zero;
- if `(m,q)=1`, the remaining variable lies in the single reduced residue class `a\bar m (mod q)`.

For any interval `J`, a reduced residue class contains `|J|/q+O(1)` integers, and the average over all reduced classes has the same main term with `O(1)` endpoint error. Partial summation handles `log n_1` with an extra `log x`.

Thus, after summing all `m<=2x^(1/K)` and all root-adjacent moduli in a dyadic block,

\[
E_{j=1}\ll x^{1/K}x^{1/2+o(1)}(\log x)^{O(1)}.
\]

For `K=26` this is `x^(7/13+o(1))`, a power saving. Route039's observation that the long variable exceeds `qx^epsilon` is sufficient but not needed; direct endpoint counting works uniformly even for short intersections created by localization.

**Verdict:** `j=1` coverage verified.

---

## 3. `j=2`: verified for every dyadic cell; exact threshold `K>8`

Collapse

\[
m=m_1m_2,\qquad m\le 4x^{2/K}.
\]

On a fixed pair of Möbius scale cells the convolution coefficient satisfies

\[
|\alpha_m|\le \tau_2(m).
\]

For each fixed `m` with `(m,q)=1`, put `X\asymp x/m`. Maynard's **individual** double-divisor lemma `lmm:DoubleDivisor` gives, uniformly in every `q<=X^(2/3-epsilon)` and primitive residue, an error

\[
O_A\!\left(\frac{X}{q(\log X)^A}\right)
\]

for two arbitrary interval-restricted divisor variables. It has no lower bound on either individual interval length. This is the correct universal unrestricted input; Lichtman's `proposition:DoubleDivisor` is a different averaged theorem with two rough variables `N_i>=x^(3epsilon)` and should only be used when those hypotheses are actually present.

Summing Maynard's error over a root dyadic modulus block and then over the residual coefficient costs only logarithms:

\[
\sum_{q\sim Q}\frac1q=O(1),\qquad
\sum_{m\sim M}\frac{\tau_2(m)}m\ll (\log x)^{O(1)}.
\]

Hence the complete `j=2` error is `x/log^(A-O(1))x`. A prime-semiprime restriction, a bounded coefficient, and a `log q` modulus weight are dominated at another fixed logarithmic cost. If `(m,q)>1`, the centered summand vanishes identically for primitive `a`.

The root-size inequality is

\[
\frac12+o(1)<\left(\frac23-\epsilon\right)\left(1-\frac2K\right).
\tag{B2}
\]

At zero theorem epsilon this is strict exactly when

\[
\boxed{K>8}.
\]

For `K=9`, the ceiling is `14/27=1/2+1/54`; before the root `o(1)` term, one may still take theorem epsilon `<1/42`. For `K=26`, the zero-epsilon ceiling is

\[
\frac23\left(1-\frac2{26}\right)=\frac8{13},
\]

leaving the fixed margin

\[
\boxed{\frac8{13}-\frac12=\frac3{26}}.
\]

Maynard's `lmm:Separation` removes the global product/end-point inequalities by subdivision with a fixed polylogarithmic loss; signed residual coefficients are split into positive/negative pieces as in Maynard's own uses of that lemma. The HB `log n_1` is handled by partial summation or after smoothing by `log n_1=log N_1+log(n_1/N_1)`. Tiny `N_i` cause no gap because the binary theorem is uniform for arbitrary intervals.

**Verdict:** Route039's universal `j=2` claim is verified, with the repair that the unrestricted proof should cite Maynard's individual `lmm:DoubleDivisor`, not Lichtman's rough averaged proposition. The exact threshold is `K>8`.

---

## 4. `j=3`: Maynard `Triple` transfer verified; exact threshold `K>24`

Collapse

\[
m=m_1m_2m_3,\qquad m\le 8x^{3/K},
\]

with

\[
|\alpha_m|\le \tau_3(m)
\]

on fixed HB scale cells. Maynard's `prpstn:Triple` allows precisely an arbitrary divisor-bounded residual coefficient `alpha_m`, three independently smoothed variables, and

\[
QR=x^{1/2+\delta},\qquad MN_1N_2N_3\asymp x,
\]

under

\[
M<\min\!\left(
\frac{R}{x^{4\delta}(\log x)^C},
\frac{Q^{1/2}}{x^{2\delta}(\log x)^C}
\right).
\tag{T}
\]

It concludes

\[
\sum_{q\sim Q}\sum_{r\sim R}\sup_{(a,qr)=1}|\Delta(a;qr)|
\ll_A \frac{x}{(\log x)^A}.
\]

There is **no roughness hypothesis** on the three explicit variables in this proposition. Moreover its proof explicitly disposes of `min(N_1,N_2,N_3)<=x^epsilon` by Maynard's individual double-divisor lemma and partial summation. Thus the feared “one `n_i` is too short” endpoint does not exist.

Write

\[
Q=x^{1/4+\eta_Q},\qquad R=x^{1/4+\eta_R},\qquad
\delta=\eta_Q+\eta_R=o(1).
\]

The two ceilings in (T) have exponents

\[
\frac14+\eta_R-4\delta,
\qquad
\frac18+\frac{\eta_Q}{2}-2\delta.
\]

Both converge to fixed values and the second is limiting at the balanced root point. Therefore the exact fixed-power requirement is

\[
\frac3K<\frac18,
\qquad\text{i.e.}\qquad
\boxed{K>24}.
\]

`K=24` is not enough because the source inequality has a negative `log^C x` margin. `K=25` already has fixed exponent margin `1/200`; `K=26` has

\[
\boxed{\frac18-\frac3{26}=\frac1{104}}.
\]

That margin absorbs the fixed constant 8, every `x^o(1)` root displacement, and all smoothing/log losses for sufficiently large `x`.

The modulus-weight bookkeeping is also legitimate. The required balanced prime-pair family is a subset of Maynard's full integer `(q,r)` sum, while the outer quantity is nonnegative after absolute values. Thus any prime restrictions, bounded factors, and a weight of size `log^O(1)x` are dominated by the full Triple sum after increasing `A`. The supremum in `a` is stronger than the fixed Goldbach residue after the nonprimitive sector is split off.

**Verdict:** `j=3` coverage is verified for every dyadic cell in the balanced root-adjacent semiprime box. Route039's threshold `K>24` is correct.

---

## 5. Coprimality, prime powers, and localization do not break `j<=3`

The cited AP propositions require primitive residue. The safe order of operations is to split `(a,q)>1` at the original von-Mangoldt level before HB expansion. If a prime-weighted `n` satisfies `n\equiv a (mod q)` with a shared prime divisor of `a` and `q`, then a nonzero `Lambda(n)` forces `n` to be a power of that shared prime, apart from the isolated equality `n=a`. Proper prime powers and that isolated equality contribute only `x^(1/2+o(1))` at the Goldbach scale after crude divisor counting / root-family bounds, hence are power-negligible. The HB analysis may therefore be restricted to primitive residues.

Inside an HB cell, if the collapsed residual `m` shares a factor with `q` while `(a,q)=1`, then both terms of the centered kernel are exactly zero; no inverse or exceptional estimate is needed.

Sharp interval/product constraints are covered by Maynard's `lmm:Partition` and `lmm:Separation`. `Triple` permits the resulting smooth weights with polylogarithmic derivative bounds. The single HB logarithm costs only one further power of `log x`, regardless of whether it remains on a displayed `n_i` or is absorbed into a residual convolution coefficient.

**Verdict:** no hidden cutoff, smoothness, gcd, HB-log, or modulus-weight loss invalidates the `j=1,2,3` transfer.

---

## 6. Exact low-effective-factor enumeration at `K=26`

For a fixed exponent cell, call an original HB variable **effective** if it has positive fixed `x`-power length; subpower/unit variables are absorbed into a residual at `x^o(1)` cost. Let

- `t` = number of effective Möbius `m` variables;
- `u` = number of effective unweighted `n` variables;
- `r=t+u`.

For `r<=4`, the `m`-mass is at most `t/26`. The complete case split is:

| `u` | possible `t` when `r<=4` | mechanism | worst residual exponent | fixed margin |
|---:|---:|---|---:|---:|
| 1 | `0..3` | direct Type I | `3/26` | `1-(1/2+3/26)=5/13` |
| 2 | `0..2` | Maynard binary divisor | `2/26=1/13` | q ceiling `8/13>1/2` in worst mixed case |
| 3 | `0..1` | Maynard Triple | `1/26` | `1/8-1/26=9/104` |
| 4 | `0` only | no universal binary/Triple reduction | `x^o(1)` m-residual | open |
| 0 | `<=4` | impossible to carry size `x` | m-mass `<=4/26<1` | — |

Consequently:

\[
\boxed{\text{every effective cell with }r\le3\text{ is covered,}}
\]

and every four-effective-factor cell with at least one positive-power Möbius slot is also covered. The **first low-effective-factor survivor is the pure four-unweighted-variable sector**.

This part of Route039 is correct at the level of factor count.

---

## 7. The quarter-scale uniqueness claim is refuted

The surviving pure four-`n` layer is not forced to be

\[
(1/4,1/4,1/4,1/4).
\]

A robust counterexample is the relative-open exponent box

\[
0.17<a,b<0.19,\qquad
0.31<c,d<0.33,\qquad
a+b+c+d=1.
\tag{U4}
\]

For example `(a,b,c,d)=(0.18,0.18,0.32,0.32)`.

Even if one **over-generously** grants every original-variable subproduct as a legal input to Lichtman's balanced-semiprime MainProp, (U4) misses all current black boxes by a fixed amount:

1. **Type I:** `max(a,b,c,d)<0.33<1/2`.
2. **Triple after absorbing one factor:** every factor is `>0.17>1/8`, so the residual is too long.
3. **Binary divisor after absorbing two factors:** the two smallest already have exponent `>0.34>1/4`; at root modulus the binary residual threshold is strictly below `1/4` after theorem epsilon.
4. **Balanced Lichtman MainProp:** oriented singleton/subproduct exponents lie in
   `(.17,.19)`, `(.31,.33)`, `(.34,.38)`, or `(.48,.50]`; all are disjoint from even the zero-slack windows `(0,1/32)` and `(1/4,9/32)`.
5. **Maynard Zhang near-half proposition:** fails on the balanced semiprime modulus itself; see §8.
6. **Route033/037:** a medium-prime part can be removed, but the all-gap four-factor sector remains short of the local `o(x/log^2x)` target.

The task-local `four_factor_survivor_audit.py` enumerates the sorted `1/100` exponent grid and, under this deliberately generous coverage test, still finds 609 four-factor survivors. Besides the quarter point, it finds `(0.20,0.20,0.30,0.30)` and the entire G58-shaped neighborhood above.

Therefore the correct replacement for Route039's title claim is

\[
\boxed{\text{four unweighted long effective factors are the first stable factor-count layer,}}
\]

not

\[
\boxed{\text{four quarter-scale factors are the unique first survivor.}}
\]

---

## 8. Maynard Zhang cannot rescue the literal balanced semiprime case

Maynard's `prpstn:Zhang` assumes

\[
Q_1Q_2=x^{1/2+\delta},\qquad
Q_1^7Q_2^{12}<x^{4-10\epsilon},
\]

and

\[
x^{2\delta+\epsilon}Q_1<N<\frac{x^{1-\epsilon}}{Q_1}.
\]

For a literal balanced semiprime modulus with the two prime factors both `x^(1/4+o(1))`, all natural two-slot orientations fail:

- separated factors: exponent `7/4+12/4=19/4>4`;
- whole semiprime in `Q_2`: exponent `12(1/2)=6>4`;
- whole semiprime in `Q_1`: the modulus-size inequality gives `7/2<4`, but at root scale the N-window becomes `N>x^(1/2+epsilon-o(1))` and `N<x^(1/2-epsilon+o(1))`, hence is empty.

Swapping the two separated prime factors changes nothing because they are balanced. The fixed Goldbach residue would satisfy Zhang's residue-dependence requirement, but the quantitative modulus/N hypotheses already fail.

Maynard's own paper independently states that the completely uniform setup still cannot handle convolutions of four terms each of length `x^(1/4+O(delta))`; its later Zhang workaround uses additional modulus/residue architecture. There is no hidden theorem insertion that closes the balanced semiprime F4 layer here.

**Verdict:** Zhang escape refuted for every literal balanced-semiprime slot orientation relevant to G61.

---

## 9. Cross-`j` compression makes the broader F4 layer order-stable

The non-quarter example is not dismissed by saying that pure `m_i=1` pieces cancel across different `j`. After deleting unit `n` coordinates, the coefficient of a fixed ordered compressed `s`-tuple in the pure sector is

\[
A_{K,s}
=\sum_{j=s}^{K}(-1)^{j-1}\binom Kj\binom{j-1}{s-1}
=(-1)^{s-1}.
\tag{EFC}
\]

The task-local exact-rational audit reproduces (EFC) at `K=26`. In particular

\[
\boxed{A_{K,4}=-1\quad\text{for every }K\ge4.}
\]

Thus high order does not make the four-effective-factor parity term small. More importantly, the compressed `F_4` sum runs over **all** ordered factorizations

\[
b_1b_2b_3b_4=n,\qquad b_i>1,
\]

not only quarter-scale ones. The non-quarter box (U4) is therefore an order-stable part of the exact four-factor layer.

Route023's pointwise finite-difference cancellation for a completed squarefree-composite sector uses cancellation with the other effective-factor layers; carried all the way through it reconstructs `Lambda` and cannot be used to delete `F_4` alone without reintroducing the original prime problem. This is precisely the distinction formalized by Route040's effective-factor compression.

---

## 10. Route035 deletes only a canonical four-prime sub-sector

Route035/G57 is compatible with the present correction but much narrower. It proves an absolute `o(x/log^2x)` bound for the canonical ordered physical `Omega=4` sector where the four effective factors are themselves prime factors and the high divisor is the ordered pair `d=p_1p_2`. That physical ordering/high-divisor geometry forces those **prime factors** into a quarter shell, after which a two-dimensional upper sieve supplies the missing logarithm.

A generic HB `F_4` variable is an arbitrary integer factor and may itself be composite or carry a convolution coefficient. Hence Route035 does **not** delete:

- the full quarter-scale HB/F4 sector;
- the non-quarter open box (U4);
- general composite/coefficient four-factor sectors.

So Route035 removes an important canonical sub-sector but does not justify replacing the full F4 obstruction by “the remaining quarter-scale composite part” only.

---

## 11. Higher-effective-factor scope: not globally closed

G58 verified that, for one fixed dyadic cell with `r` effective factors, the medium-prime extraction plus independent all-gap sieving gives

\[
E_r\ll x(\log x)^{2-9r/10}+x^{1-c+o(1)},
\]

so `r>=5` beats the local `x/log^2x` target while `r=4` gives only `x/log^(8/5)x`. But G58 also proved a scope limitation: at `r=5` the spare margin is only `log^(-1/2)x`, insufficient to multiply by an unrestricted crude `O((log x)^{r-1})` count of all dyadic HB scale cells.

Taking `K=26` increases, rather than removes, the need for a careful aggregation argument. Route038's positive-Möbius-slot cancellation eliminates many structured residuals but is not a blanket theorem for every higher-effective-factor cell.

Therefore G61 does **not** certify the stronger statement

> “after high-order HB, every sector with at least five effective factors is globally negligible, so only one four-quarter cell remains.”

That statement remains unproved in the current architecture.

---

## 12. Final classification

| Claim | G61 verdict |
|---|---|
| arbitrary fixed HB order with `m_i<=2x^(1/K)` | **verified primary-source input**, with standard sign correction |
| fixed `K=26` constants / dyadic losses are fatal | **refuted**; only fixed polylog/constants |
| `j=1` root-adjacent coverage | **verified** |
| every unrestricted `j=2` dyadic cell is covered when `K>8` | **verified** via Maynard individual DoubleDivisor |
| Lichtman DoubleDivisor alone is the universal unrestricted `j=2` theorem | **refuted as phrased**; it has roughness/lower-length hypotheses |
| `j=3` Triple transfer permits arbitrary residual HB coefficient | **verified** |
| tiny `N_i` break Triple | **refuted by Maynard's own proof** |
| balanced root `j=3` threshold is `K>24` | **verified**; K=26 margin `1/104` |
| prime-pair restriction / `log q` modulus weight break Triple | **refuted**; dominated by outer absolute sum at polylog cost |
| HB log / cutoff / localization / `(m,q)>1` create a hidden loss | **refuted / repaired explicitly** |
| Maynard Zhang handles literal balanced semiprime factors in some orientation | **refuted** |
| first stable low-effective-factor count after K=26 is four | **verified** |
| that first stable layer is uniquely four quarter-scale factors | **refuted** |
| non-quarter open four-factor region exists | **verified**, e.g. around `(0.18,0.18,0.32,0.32)` |
| increasing K weakens the compressed F4 coefficient | **refuted**; coefficient is exactly `-1` |
| Route035 deletes the entire F4 layer | **refuted**; only canonical physical four-prime sub-sector |
| all `r>=5` high-order cells are globally aggregated by Route037/G58 | **not proved** |
| Goldbach conjecture | **open** |

---

## 13. Sharp next target

The high-order move is still valuable: it removes the decomposition-label artifacts at `j=2` and `j=3` cleanly. The next theorem-interface target should be stated broadly as a **four-effective-factor F4 estimate**, not a quarter-only estimate. One robust stress-test region is

\[
(0.17,0.19)^2\times(0.31,0.33)^2
\quad\text{on }a+b+c+d=1,
\]

with the medium-prime sub-sector removed by Route033 and the residual all-gap part requiring an additional structural saving beyond independent one-dimensional sieving. In parallel, a separate aggregation argument is still needed before the `r>=5` fixed-cell estimates can be promoted to a complete high-order-HB global bound.

### Task-local reproducibility files

- `outputs/G61/TRACE.md`
- `outputs/G61/hb_identity_probe.py`
- `outputs/G61/hb_identity_probe.txt`
- `outputs/G61/hb_threshold_audit.py`
- `outputs/G61/hb_threshold_audit.txt`
- `outputs/G61/four_factor_survivor_audit.py`
- `outputs/G61/four_factor_survivor_audit.txt`

No Lean/lake command was run. No push was performed.
