# G429 RESULT — M1/M2 post-G418/G419 theorem-target integrator

## Verdict

**No new M1 or M2 deletion is promoted.** G429 integrates the certified Route162/G406/G407 geometry with the frozen G419/G423 conclusions, rejects unfinished G418, and isolates two clean theorem targets.

- **M2:** the unavoidable balanced residual-free semiprime requires a genuinely varying-modulus **two-prime reciprocal estimate** giving only a small extra power beyond current Fouvry–Shparlinski: at most `N^(-1/96-epsilon)` uniformly up to `beta=7/12` for the robust semiprime core.
- **M1:** the hostile middle × tiny × tiny fiber requires a genuinely joint **three-factor short-frequency reciprocal estimate**. A sufficient theorem needs to recover essentially one factor
  \[
  H=N^{\beta-1/2}
  \]
  beyond the trivial complete `q,h` family, not full diagonal energy.

The current Route169 T0 theorem and Route175 U1 theorem do **not** reduce these M1/M2 targets. In fact `9/16<4/7`, so Route169's T0 deletion has already stopped before M1/M2 appear; and Route175's surviving U1 collars lie strictly above the M1/M2 middle-prime interval.

Goldbach remains **OPEN**.

## Frozen-input status

- G406: certified/read-only RESULT, SHA-256 `fc4b0a0966bc0104923121548bf13712eb06f45ea225c5c7a8115783620f4ccd`.
- G407: frozen/read-only RESULT with sidecar, SHA-256 `d2dab4bfe48f6ceb849ae9343f47e07074985bc3668c0f027e3ed6ec991d5506`.
- G419: frozen/read-only RESULT with sidecar, SHA-256 `848855c35743316b7d798ed89da72813144e9eb0230131e71a98c4c9d85bbff7`.
- G423: read-only frozen RESULT, SHA-256 `099f6f12308c336c95db228a759abc4cfea50f972912959d115297bece32925c`.
- **G418: no `RESULT.md`; only unfinished checker/source material exists. Nothing from G418 is promoted.**

## Common exact hostile benchmark

Take

\[
\boxed{\beta_0=\frac{23}{40}}.
\]

Then Route162 gives

\[
a=\frac9{40},\qquad
m_-=\frac{11}{40},\qquad
m_+=\frac3{10},\qquad
b=\frac7{20}.
\]

This point gives especially clean representatives for both hard shapes.

### M2 balanced semiprime

\[
\boxed{
u=p_1p_2,\qquad
\tau_1=\tau_2=\frac{23}{80},\qquad r=1.}
\]

It lies strictly inside M2, with `p1 != p2`, and

\[
\kappa(p_1p_2)=4.
\]

The current direct-FS exponent is

\[
QP^{7/4}=N^{321/320},
\]

so the exact deficit is

\[
\boxed{\Delta_{M2}=\frac1{320}}.
\]

### M1 middle × tiny × tiny

Choose the exact G407 hostile construction

\[
\boxed{
u=p\,t_1t_2,}
\]

with

\[
\boxed{
\tau=\frac{23}{80},\qquad
\sigma_1=\frac{17}{80},\qquad
\sigma_2=\frac3{40}.}
\]

Both tiny factors are strictly below the cap `a=9/40`, and

\[
\sigma_1+\sigma_2=\frac{23}{80}=\beta_0-\tau.
\]

The three two-block partitions have exponents

\[
23/80\mid23/80,\qquad
17/80\mid29/80,\qquad
3/40\mid1/2.
\]

The best current FS Corollary-2.6 / Irving-`k=2` dominant exponent is again

\[
N^{321/320}.
\]

Thus

\[
\boxed{\Delta_{M1,\rm two-block}=\frac1{320}}.
\]

Also

\[
\kappa(pt_1t_2)=-8,
\]

so neither robust cell offers hidden `kappa` sign oscillation.

## M2 tested-theorem deficit ledger

All deficits below are `E-1`, where `N^E` is the restored physical bound, evaluated at `beta=23/40`.

| Tested interface | Restored deficit above `N^1` |
|---|---:|
| Current direct FS Lemma 2.4 | `1/320` |
| Shparlinski Lemma 5.3 / explicit BG fixed-modulus reciprocal product + restore q | `3/80` |
| FS Lemma 2.7 | `9/160` |
| Bettin–Chandee semiprime compression | `23/400` |
| Baker Theorem 2 + restore second prime | `27/400` |
| FS Theorem 3.3 + restore second prime | `11/100` |
| Baker Theorem 1 | essentially `3/40`; its explicit source saving is `<5×10^-10` in N-exponent here |
| Wright fixed-factor route | no legal improvement over BC after restoring the omitted physical prime |
| recent complete-Kloosterman bilinear theorems | no legal exponent: kernel/completion family mismatch |

So the current FS `1/320` miss is genuinely the closest audited source interface on this exact cell.

For general balanced M2,

\[
\boxed{
\Delta_{\rm semi}(\beta)=\frac{7\beta-4}{8},
\qquad 4/7<\beta<7/12.}
\]

It increases from `0` at the lower collar to

\[
\boxed{1/96}
\]

at the upper endpoint.

## Weakest genuinely new M2 estimate

Let

\[
Q=N^{1/2+o(1)},\qquad P=N^{\beta/2+o(1)}.
\]

A clean per-frequency theorem sufficient for the robust balanced-semiprime atom is

\[
\boxed{
\left|
\sum_{q\sim Q}c_q
\sum_{p_1,p_2\sim P}
\alpha_{p_1}\beta_{p_2}
1_{(p_1p_2,q)=1}
 e_q(K\overline{p_1p_2})
\right|
\ll QP^{7/4}N^{-\eta},}
\]

for the actual divisor-bounded/smooth q-coefficient class, prime-supported bounded weights, fixed adversarial primitive numerator and exact numerator descent, with

\[
\boxed{
\eta>\frac{7\beta-4}{8}.}
\]

At the common benchmark this is only an extra

\[
\boxed{N^{-1/320-\delta}}
\]

over current FS. Uniformly to `beta=7/12`, an extra `N^{-1/96-epsilon}` suffices for the residual-free core.

Equivalent top-edge gains are

\[
Q^{-1/48-\varepsilon}
\quad\text{or}\quad
P^{-1/28-\varepsilon}.
\]

A theorem keeping the material-frequency family jointly, rather than uniformly localizing each frequency, may be weaker still; it only needs the normalized actual M2 packet to be `O(N^(1-delta))`.

### Whole M2 rather than only the semiprime core

G406's worst direct-FS corner has

\[
(\tau_1,\tau_2,\rho)=(m_-,m_-,7\beta-4)
\]

and deficit

\[
\boxed{
\Delta_{M2}^{\rm whole}(\beta)=\frac{7\beta-4}{4},}
\]

reaching `1/48` at the top edge. A whole-M2 theorem must therefore remain uniform through the very short signed residual; residual-only improvement cannot solve M2 because `r=1` is itself an interior obstruction.

## M1 tested-theorem deficit ledger

At the exact M1 benchmark cell, the source comparisons are:

| Tested interface | Best restored deficit above `N^1` |
|---|---:|
| FS Corollary 2.6 / Irving `k=2` on actual three splits | `1/320` |
| Irving `k=3`, even granting optimal continuous regrouping | `1/144` |
| BG general-modulus bilinear moments, optimal continuous regrouping | `7/480` |
| direct first Cayley-energy branch | `1/80` |
| FS Lemma 2.7 on actual three splits | `3/160` |
| FS Corollary 2.5 | `5/128` |
| Bettin–Chandee after product compression | `37/800` |
| Baker Theorem 2 with third family restored | `27/400` |
| Irving Theorem 1.1 | source range fails (`tau<1/3`) |
| Irving Theorem 1.3 | fixed-numerator hypothesis fails after restoring other factors |
| BG genuine multilinear prime-modulus theorem | wrong full-q scope / insufficient stated quantitative saving |
| Wright / equal-cutoff multi-prime routes | restoring omitted factor loses polynomially / shape mismatch |

The G419 optimized BG deficit in general is

\[
\boxed{
\Delta_{BG}(\beta)=\frac{9\beta-5}{12}
\in(1/84,1/48).}
\]

Higher Irving moments do not rescue the geometry: `k=2` is exactly the old FS window, and all `k>=3` saving windows are empty throughout M1.

## Weakest genuinely new M1 estimate

Use the Route125 physical scales

\[
M=N^\beta,\qquad
Q=N^{1/2},\qquad
H=M/Q=N^{\beta-1/2},
\]

and write

\[
P=N^\tau,\qquad
T_i=N^{\sigma_i},\qquad
\tau+\sigma_1+\sigma_2=\beta.
\]

The next theorem should keep all three physical factors and the actual short frequency together:

\[
\boxed{
\left|
\sum_{q\sim Q}c_q
\sum_{1\le|h|\ll H}c_h
\sum_{p\sim P,t_1\sim T_1,t_2\sim T_2}
 c_{p,t_1,t_2}
 e_q(K_{q,h}\overline{pt_1t_2})
\right|
\ll QM N^{-\delta}.}
\]

The unnormalized trivial size is `QHM`, so this asks for essentially one factor

\[
\boxed{H=N^{\beta-1/2}}
\]

of cancellation, plus fixed margin. Multiplication by the original Poisson prefactor `H^-1` then gives `N^(1-delta)`.

The theorem must handle the actual composite q-family, fixed adversarial target inside `K_{q,h}`, smooth amplitudes, prime support, and exact numerator descent. It need **not** promise ordinary localization stability in `p,t1,t2` that would recreate the failed two-block atoms.

### Equivalent short-frequency energy target

After Cauchy only in the smaller tiny factor, define

\[
\mathcal E_3=
\sum_{q\sim Q}\sum_{|h|\ll H}\sum_{t_2\sim T_2}
\left|
\sum_{p\sim P,t_1\sim T_1}
 c_{p,t_1}e_q(K_{q,h}\overline{pt_1t_2})
\right|^2.
\]

It suffices to prove

\[
\boxed{
\mathcal E_3\ll N^{1+\beta-\sigma_2-2\delta}.}
\]

At the common benchmark,

\[
H=T_2=N^{3/40},
\]

and the sufficient threshold is

\[
\boxed{\mathcal E_3\ll N^{3/2-2\delta}.}
\]

Complete-frequency Parseval gives `N^(63/40+o(1))`; the exact missing factor is therefore

\[
\boxed{N^{3/40}=H=T_2.}
\]

This target is weaker than demanding diagonal energy.

## Did G418 or G419 delete a nonempty subregion?

**No new region is available for promotion.**

- **G418:** no frozen RESULT exists, so no unfinished claim is integrated.
- **G419:** explicitly finds no new fixed-power M1 deletion and does not weaken G407's existing sufficient stronger-cap condition
  \[
  P^+(r)\le N^\gamma,
  \qquad
  \gamma<\frac72-6\beta.
  \]
  Its advance is the sharper negative audit and the short-frequency theorem target above.
- G423 likewise finds no source-legal improvement of the M2 FS barrier.

Thus G407's stronger-cap M1 subfamily remains the only positive M1 subregion in this chain; it is not a G419 improvement. G406 gives no positive M2 deletion.

## Interaction with Route169 T0

Route169 deletes T0 only for

\[
\beta<\frac9{16}.
\]

But M1/M2 exist only for

\[
\beta>\frac47,
\]

and

\[
\boxed{\frac9{16}<\frac47}. 
\]

Therefore there is **no overlap whatsoever** between the certified Route169 T0 deletion and the M1/M2 strip.

So T0 is already a separate live obstruction everywhere M1 or M2 exists. Even perfect M1+M2 theorems would not close a whole high-beta H5 strip without new post-`9/16` T0 multilinear input.

## Interaction with Route175 U1 collars

For every `4/7<beta<7/12`, Route175 is in its final regime. With

\[
\ell=2\beta-\frac34,
\qquad h=1-\beta,
\]

it deletes U1 only on

\[
\ell<\tau<h
\]

and leaves

\[
[b,\ell]\cup[h,\beta].
\]

M1/M2 middle primes satisfy

\[
\tau\in[m_-,m_+],
\]

while

\[
\boxed{m_+<b}
\]

throughout the strip, because

\[
b-m_+=\frac72-6\beta>0.
\]

Thus the U1 collars and M1/M2 are disjoint whole-u shapes.

At the exact benchmark,

\[
M=[11/40,3/10],
\]

whereas the surviving Route175 U1 collars are

\[
\boxed{[7/20,2/5]\cup[17/40,23/40].}
\]

Route175 therefore does not reduce either M1 or M2 target, and solving M1/M2 would not solve U1.

## Integrated high-beta obstruction map

For primitive squarefree H5 with `4/7<beta<7/12`, the live problems remain four distinct shapes:

1. **T0:** all tiny; current Route169 bilinear selector wall already ended at `9/16`.
2. **U1:** one upper prime; Route175 leaves two collars.
3. **M1:** one middle prime + at least two tiny factors; needs a joint three-factor short-frequency reciprocal theorem recovering roughly one `H`.
4. **M2:** two middle primes + very short residual; balanced `r=1` core needs a modest new two-prime varying-modulus gain, while whole M2 requires uniformity through the residual corner.

No current result merges these four theorem interfaces.

## Primary-source audit

G429 independently spot-checked the theorem statements in the cached primary papers rather than relying only on prior summaries:

- Fouvry–Shparlinski, Lemma 2.4 / Corollary 2.6 / Lemma 2.7 / Theorem 3.3;
- Baker, Theorems 1–2;
- Bettin–Chandee, Theorem 1;
- Irving, Theorems 1.1, 1.3 and Lemma 3.1;
- Bourgain–Garaev prime-modulus and residue-ring reciprocal-product theorems;
- Shparlinski, Lemma 5.3 for two-prime reciprocal sums;
- Wright, Theorem 2.1 / Corollary 2.2.

The source hashes and exact project-source hashes are recorded in `TRACE.md`.

## Checker

`outputs/G429/checker.py` uses exact rational arithmetic and verifies:

- the benchmark M1/M2 geometry;
- every displayed rational benchmark deficit;
- all three M1 two-block split failures;
- the G419 short-frequency/energy exponent ledger;
- `9/16<4/7`;
- `m_+<b` and the exact Route175 benchmark collars.

It checked 337 rational beta cells in `(4/7,7/12)` and ended with:

`ALL ASSERTIONS PASSED`.

## Reusable statement

> **G429 M1/M2 theorem-target certificate.** In the certified primitive-squarefree Route162 strip `4/7<beta<7/12`, the robust M2 obstruction contains the residual-free balanced semiprime `p1 p2`, for which current direct FS gives `N^(1+(7beta-4)/8)` and no frozen G418/G423 result improves it. Closing that core requires only a new varying-modulus two-prime reciprocal gain exceeding `(7beta-4)/8`, uniformly at most `1/96` at the top edge. The robust M1 obstruction contains a constant-sign squarefree triple `p t1 t2` for which every two-block theorem can fail; frozen G419 proves no new M1 region and reduces the next useful theorem to a composite-q, fixed-target, short-frequency three-factor reciprocal estimate recovering roughly one `H=N^(beta-1/2)`, equivalently the weaker-than-diagonal energy bound `E3 << N^(1+beta-sigma2-2delta)`. These M1/M2 targets are disjoint from Route175 U1 collars and receive no coverage from Route169, because the T0 wall `9/16` lies below the M1/M2 birth point `4/7`.

## Goldbach

**OPEN.** G429 is a theorem-target integration and negative/quantitative certification; it does not close M1, M2, H5, or binary Goldbach.
