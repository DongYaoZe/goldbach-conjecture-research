# G906 TRACE

Date: 2026-09-01

## Task

Execute `tasks/G906.md`: fix `a=1.70`; begin from the strongest repaired `(1+a)` sieve architecture; determine the minimal extra distribution/switching/anatomy theorem that would push the bad-semiprime coefficient below Runbo Li's published lower constant; try current sources; otherwise isolate the exact missing inequality. Fixed adversarial `N`, one-count, and physical sign chronology are mandatory.

## Durable execution

Logical session: `s_043a7b8264016831bef81daf`
Durable child label: `goldbach-g906-260901`

A Goal plan was used with four stages: inspect, research, write, verify.

## Files read positively

1. `tasks/G906.md`
   - task SHA-256 at read: `c7edb10c7de31422d9c8bfe3d14855cf1d7152cc055beaa5d5269d347424461d`.

2. `00_RESEARCH_PROTOCOL.md`
   - SHA-256 at read: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

3. `outputs/G856/RESULT.md`
   - frozen/read-only project theorem;
   - SHA-256 re-read: `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`;
   - used for exact `Delta(L)`, `theta(s)`, `h(u)`, `K(a)`, `K0(a)`, repaired `rho>21/50` support, and ordinary baseline `rho>103/256` support.

4. `outputs/G851/RESULT.md`
   - frozen hostile-certified repaired transfer;
   - SHA-256 re-read earlier in this child: `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`;
   - used for source-legal repaired range and sign/coprimality chronology.

5. `outputs/G806/sources/li_2026_published.txt`
   - primary published Runbo Li text directly re-read;
   - SHA-256: `0fade8073277a75622d8cbd0de86fe027e3c2c20d0b464b194c2eace2738776c`;
   - Theorem 1.1 visibly states the `1.9728` lower coefficient for `D_{1,2}(N)`.

## Sibling gate

At the first G906 pass, outputs above G892 were largely absent. On continuation, several sibling directories had appeared. Relevant checks:

- `outputs/G902/RESULT.md` existed but was not frozen/hash-promoted for G906 dependency use; it was treated as provisional evidence only and was not needed for the proof.
- `outputs/G903` contained no usable frozen final at the check point.
- `outputs/G904` contained only `endpoint_check.py` at the check point.
- no frozen G900/G901/G905 final was used positively.

Therefore G906 rests on already frozen G851/G856 plus the directly read Li primary source, not on a returned sibling promotion race.

## Exact algebra performed

### 1. Target geometry

For `a=17/10`,

`tau=(a-1)/a=7/17`, `Lmax=10/17`.

Checked exactly:

`7/17 > 103/256`,

so the ordinary baseline covers the whole target interval.

The repaired correction wall `rho>21/50` leaves collar

`7/17 <= rho <= 21/50`,

width

`21/50-7/17 = 7/850`,

or equivalently

`29/50 <= L <= 10/17`.

### 2. Baseline coefficient

From frozen G856,

`K0(a)=4(2-a-log(a-1))`.

Hence exactly

`K0(17/10)=4(3/10-log(7/10))`.

### 3. Legal hybrid

Defined

`E_R = int_{1/2}^{29/50} Delta(L)/(L(1-L)) dL`.

This uses the repaired correction only where its transfer is source-legal and leaves the baseline on the collar.

Then

`K_hyb = K0(17/10)-E_R`.

Exact missing saving against Li is

`delta70 = 4(3/10-log(7/10)) - 1233/625 - E_R`.

No decimal approximation is required for the successor statement.

### 4. Formal old-correction collar comparison

For diagnostic comparison only, evaluated

`E_collar_formal = int_{29/50}^{10/17} Delta(L)/(L(1-L)) dL`.

This is explicitly not promoted as legal because the repaired transfer is not proved there.

### 5. Exact collar ceiling

The baseline collar contribution is

`C_collar = 4 int_{29/50}^{10/17} 1/(L^2(1-L)) dL`.

Used exact partial fraction

`1/(L^2(1-L)) = 1/L + 1/L^2 + 1/(1-L)`

to obtain

`C_collar = 4(log(210/203)+50/29-17/10)`.

Logical use: any refinement that changes only this nonnegative physical collar subcount cannot improve its upper contribution by more than deleting the entire collar. Therefore collar-only saving is at most `C_collar`.

### 6. Second Buchstab sign

Retained exact one-count chronology:

`S_rho(N^(1/2)) = S_rho(N^sigma) - sum_ell S_{rho,ell}(ell)`.

For `Y<ell`, Buchstab gives

`S_{rho,ell}(Y)-S_{rho,ell}(ell) = sum_{Y<=p<ell} S_{rho,ell p}(p) >= 0`.

Therefore

`-S_{rho,ell}(ell) = -S_{rho,ell}(Y) + sum_{Y<=p<ell} S_{rho,ell p}(p)`.

This is the key sign audit: the second exposed layer is positive. It cannot be turned into a second negative main term by another lower bound. Any useful second subtraction must arise from a new switching/recombination/double-sieve identity or equivalent theorem before positivity/norms erase the relevant signs.

## Numerical diagnostic

Created only under G906:

- `coefficient_diagnostic.py`
- `coefficient_diagnostic.txt`

The script uses standard-library Python and composite Simpson quadrature at two resolutions. It labels the computation diagnostic rather than rigorous interval arithmetic.

Resolution 800:

- `K0 = 2.626699775754930`
- `E_R = 0.172022958618641`
- `K_hyb = 2.454676817136288`
- `delta70 = 0.481876817136288`
- formal same-Delta collar saving `=0.001573754657553`
- formal same-Delta residual deficit `=0.480303062478735`
- exact-formula collar baseline mass numerically `=0.23215793084065606`
- residual after ideal perfect collar deletion `=0.24971888629563233`
- outer weight mass `log(29/21)=0.322773392263051`
- required outer average after perfect collar deletion `=0.7736662695297963`

Resolution 400/800 differences for the main quadrature quantities were of order `1e-8` or smaller. This is consistency evidence only.

The script also computed an intentionally optimistic `h(4)` saturation comparison for the first-layer correction. That comparison remains diagnostic and is not needed for the final proved obstruction, so RESULT does not rely on it as a theorem.

## Current-source attempt

The source-legal G851 machinery was checked as the natural route to enlarge the current lower-sieve correction. It can validate a branch whose physical sign has already been fixed, but the exact second Buchstab opening has positive sign. Thus direct iteration of the current distribution theorem cannot create the needed new negative main term.

Previously audited current Kloosterman/large-modulus sources were considered only as near-match comparisons. No already-audited theorem supplies all of:

1. fixed adversarial `N`;
2. exact one-count physical branch decomposition;
3. a new globally negative branch before positivity;
4. enough aggregate coefficient saving to exceed `delta70`;
5. preservation of Mobius/kappa/root-number/Heath--Brown signs until their legitimate analytic use.

No such theorem was promoted.

## Successor theorem isolated

A sufficient local theorem is to prove, on the target block family,

`B_rho <= (4/L - 1_{L<29/50} Delta(L) - Gamma(L) + o(1)) M_rho`

with `Gamma(L)>=0` arising sign-legally, and

`int_{1/2}^{10/17} Gamma(L)/(L(1-L)) dL > delta70`.

This is exactly the coefficient budget needed to cross Li's `1.9728` lower constant.

A necessary outer-band budget follows from the exact collar ceiling:

`int_{1/2}^{29/50} Gamma_out(L)/(L(1-L)) dL > delta70-C_collar`

unless the future architecture changes some other already-counted main term.

## Classification discipline

- exact rational/log identities: `proved_lemma`;
- G851/G856 interfaces: frozen project inputs;
- Runbo Li `1.9728`: `literature`, primary published source directly read;
- Simpson decimals: `finite diagnostic` only;
- formal extension of current `Delta` to collar: comparison only, not a theorem;
- successor G906-S: `open`;
- Goldbach: `open`.

## Files written

Only under `outputs/G906/`:

- `RESULT.md`
- `TRACE.md`
- `coefficient_diagnostic.py`
- `coefficient_diagnostic.txt`

No Lean/lake. No push. No shared synthesis files edited.
