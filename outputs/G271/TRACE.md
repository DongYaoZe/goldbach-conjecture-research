# G271 TRACE — Pretentious / Matomäki--Radziwiłł attack A

Date: 2026-08-30
Durable child: `goldbach-g271-260830`
Durable LSM session: `s_8e615a934a1854d2ac0a75f4`
Active run: `r_80db11e9b52e8bd8bf85a3b2`
Mode: Goal

## 1. Session and protocol

1. Started a **new** durable logical session with objective to complete G271 independently.
2. Bound the child in the LWS repository with
   ```powershell
   $env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g271-260830 --session-id s_8e615a934a1854d2ac0a75f4
   ```
   Result: bound successfully.
3. Read:
   - `00_RESEARCH_PROTOCOL.md`
   - `tasks/G271.md` (SHA-256 `a2c3e81ba740616d139c578ad837265bee92a5a4904f27fdca56642afdd494b6`)
4. Enforced task constraints throughout:
   - fixed even target `N` preserved;
   - no Lean/lake;
   - no push;
   - no sibling G272 RESULT/TRACE read;
   - all writes confined to `outputs/G271`.

## 2. Authorized project context read

Parent synthesis read independently:

- `synthesis/PARENT_ROUTE_103_MR_first_moment_reduced_AP_candidate.md`
- `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`
- `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`
- `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`
- `synthesis/PARENT_ROUTE_120_selector_zero_moment_but_first_log_moment_revives.md`
- `synthesis/PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md`
- `synthesis/PARENT_ROUTE_122_quantitative_polynomial_uniformity_near_miss.md`

Older project results read for inherited technical context:

- `outputs/G116/RESULT.md`
- `outputs/G117/RESULT.md`
- `outputs/G118/RESULT.md`
- `outputs/G120/RESULT.md`
- `outputs/G121/RESULT.md`
- `outputs/G122/RESULT.md`

Important inherited fixed-N object isolated before the literature attack:
\[
\mathcal R(N)=
\sum_{2\le b\le N^{1/2}L^{B_0}}(\log b)
\sum_{Q<a<(N-R)/b}\mu(a)\mu(N-ba),
\quad
Q=N^{1/2}L^{-B_0}.
\]
The task target is `o(N/log N)` and the residual includes highly unbalanced sectors.

## 3. Primary-source acquisition and audit

Primary sources were fetched directly from arXiv while working under `outputs/G271/sources/`; the temporary copies are removed after the audit.  The following exact source versions were checked.

### A. Matomäki--Radziwiłł, *Multiplicative functions in short intervals*

- arXiv `1501.04585v4`, 15 Oct 2017.
- TeX source `ShorterIntervals55.tex` SHA-256:
  `BB5CEDE3B1F8843B01724B47210C9094CE70D8A0423F3952A9561F9E0FB73A9E`.
- PDF SHA-256:
  `EC546FDF256B3B3B26B161886C5BAB5EFB372978AB430C0032E55919F5329277`.
- Theorem 1 located on arXiv PDF pp. 1--2 and TeX lines 88ff.
- Theorem 2 located on p. 2 and TeX lines 115ff.

Audit notes:

- Theorem 1 averages/quantifies over the **interval starting point `x`**.  It is an almost-all-start theorem, not a fixed-start theorem.
- Exact discrepancy:
  `delta + C' log log h / log h`.
- Explicit exceptional set:
  `C X ((log h)^(1/3)/(delta^2 h^(delta/25)) + 1/(delta^2 (log X)^(1/50)))`.
- Theorem 2 is a bilinear theorem for a product interval `n1*n2`, not an additive complement `N-ab`.

### B. Matomäki--Radziwiłł--Tao, *An averaged form of Chowla's conjecture*

- arXiv `1503.05121v3`; journal reference Algebra & Number Theory 9 (2015), 2167--2196.
- TeX source `Chowla.tex` SHA-256:
  `B2149E24446E3DC653BB646B25D44E2C7C955FD8B3BA1A9B720FA9166CA95C6E`.
- PDF SHA-256:
  `8A2633B1594615FE0C340BBCA01AD059BE5BD66D3495BD028E7E9D2264F1E688`.
- Theorem 1.1: arXiv PDF p. 2; TeX lines 133--143.
- Theorem 1.2: p. 2; TeX lines 152ff.
- Theorem 1.6: pp. 5--6; TeX lines 244--260.

Exact interface points recorded:

- Theorem 1.1 averages **additive shifts** `h_j` and takes absolute values after the inner correlation.
- Quantitative error contains
  `log log H / log H + 1/log^(1/3000) X`.
- Theorem 1.6 permits only one `g_j` to be multiplicative, so for fixed `N,b` the reflected factor can be absorbed into an arbitrary bounded function.  This produces a legitimate **shift-averaged neighborhood diagnostic**, but not control of the designated target shift.
- Theorem 1.6 assumes affine coefficient bounds `a_j <= A`, `b_j <= A X` and has an explicit `A^2` prefactor.
- The discussion after Theorem 1.2 states that the method cannot produce a gain much larger than `1/log H`, and that exceeding `1/log X` would require ideas beyond the method.

### C. Tao, *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*

- arXiv `1509.05422v4`, 29 Jul 2016.
- PDF SHA-256:
  `467329AE414B669808555FDDF131BE3BC07025777AE3AF8CCDEA6E98DB6722E9`.
- Theorem 1.2: arXiv PDF pp. 2--3.
- Entropy-decrement mechanism described on pp. 3--4.
- Theorem 1.3: p. 5.

Exact interface points recorded:

- Theorem 1.2 is **logarithmically averaged in the common variable `n`**, with fixed affine forms.
- Theorem 1.3 is nonasymptotic but its threshold `A` depends on `epsilon,a1,a2,b1,b2`.
- The entropy decrement selects an auxiliary scale but retains averaging in the common translation variable; it does not supply a fixed-sum/reflection theorem.

## 4. Candidate mappings tested

### Candidate 1 — Apply MR short intervals directly in `a`

Target for fixed `b`:
\[
C_b(N)=\sum_a\mu(a)\mu(N-ba).
\]
Define `G_{N,b}(a)=mu(N-ba)`.  MR controls the unweighted short mean of the multiplicative function `mu(a)` for almost all interval starts.  It does not control `sum mu(a) G_{N,b}(a)` for an arbitrary bounded, arithmetically correlated `G`.

**Disposition:** rejected at the theorem interface.  The averaging variable `x` is not a free target-preserving parameter that removes the correlated weight.

### Candidate 2 — Use MR bilinear Theorem 2

MR Theorem 2 has summand `f(n1)f(n2)` and product geometry `n1*n2` in a short interval.  The Goldbach residual has `mu(a)mu(N-ab)`; `N-ab` is an additive complement, not the second factor.

**Disposition:** exact algebraic mismatch.

### Candidate 3 — Absorb the reflection into MRT's arbitrary bounded function

For fixed `N,b`, define `G_{N,b}(t)=mu(N-bt)` on the positive range and zero otherwise.  MRT Theorem 1.6 can control an average over additive perturbations of `G`, schematically
\[
\sum_{h\le H}\left|\sum_{a\le X}\mu(a)G_{N,b}(a+h)\right|.
\]
The desired correlation is one prescribed member (`h=0`, or `h=1` after a harmless index normalization).

The theorem does not say that prescribed member is nonexceptional.  Bounding one member by the whole positive shift average loses a factor `H` and gives only
\[
\ll H X\left(\frac{\log\log H}{\log H}+\frac1{\log^{1/3000}X}+\cdots\right),
\]
which is not `o(X)` for any legal choice of `H>=10`.

**Disposition:** genuine theorem near-miss, quantitatively unusable for a designated fixed shift.

### Candidate 4 — Treat the live slope `b` as MRT's averaging shift

Changing `b` to `b+Delta` changes `N-ba` to `N-(b+Delta)a`; the perturbation is proportional to the live variable `a`.  MRT's `h_j` changes an additive intercept and leaves the slope fixed.

**Disposition:** exact slope-vs-shift mismatch.

### Candidate 5 — Put `b` into an affine coefficient

This would require an affine coefficient of size `b`, hence the `A` parameter in MRT Theorem 1.6 satisfies `A >= b`.  Since the residual permits `b` up to `N^(1/2) L^(B0)`, the explicit `A^2` prefactor can itself be order `N` (up to logarithms).  The reflected pair also has opposite slopes `(1,-b)` whereas the published theorem is stated for positive slopes.

**Disposition:** fatal coefficient loss plus orientation mismatch.

### Candidate 6 — Tao entropy decrement / logarithmic Elliott

The natural target forms are `(a,N-ba)`.  They move in opposite directions under every affine reparameterization.  More importantly, the intercept `N` grows on exactly the same diagonal as the averaging length.  Tao's asymptotic theorem fixes the affine coefficients first; the nonasymptotic theorem's threshold depends on them.  Fixing one numerical `N` and then taking the theorem's asymptotic limit is impossible inside the positivity range `N-ba>0`, whose length is only `O(N/b)`.

**Disposition:** fixed-coefficient/logarithmic theorem near-miss; no legal diagonal uniformity for every growing `N`.

## 5. Exact fixed-target witness

For `N=2M` and the localized `b=2` slice,
\[
\mu(N-2a)=\mu(2(M-a))=-1_{M-a\text{ odd}}\mu(M-a).
\]
Therefore
\[
\sum_a\mu(a)\mu(N-2a)
=-\sum_a\mu(a)\mu(M-a)1_{M-a\text{ odd}}.
\]
This is a parity-restricted fixed-sum additive two-Möbius correlation.  It is not a fixed-shift Chowla sum.  It certifies that any theorem advertised as stable under ordinary `b` localization must solve a presently unaudited/unproved fixed-target binary Möbius correlation at the required `o(N/log N)` scale.

Guardrail: this does **not** rule out cancellation across distinct `b` in the one full signed aggregate.

## 6. Quantitative checks

- Residual:
  `Q=N^(1/2)L^(-B0)`, `b<=N^(1/2)L^(B0)`, fixed-`b` length `X_b <= N/b`, weight `log b <= O(L)`.
- Required complete scale: `o(N/L)`.
- Best displayed MR/MRT short/shift error retains `log log H/log H`; with `H<=N`, this is larger than `1/L` by a growing `log log N` factor.
- If one first obtains a termwise relative error `E` for each `b` and then takes absolute values over `b`,
  \[
  \sum_{b\le B_N}(\log b)E(N/b)\asymp E N(\log B_N)^2,
  \]
  so `o(N/L)` would require `E=o(L^-3)`.  This quantifies why early absolute values erase too much signed structure.  This calculation is diagnostic only; no such absolute-value step is used as a proof.

## 7. Result frozen conclusion before finalization

The strongest reusable output is Proposition 271.A in `RESULT.md`: the audited MR/MRT/Tao black boxes do not transfer to the fixed-reflection correlation without a new designated-shift/reflected-affine or signed-slope-aggregate theorem.  The most plausible still-open pretentious interface is a theorem that uses the existing **signed `b` average before absolute values**, since every standard localization/shift-average interface exposes the fixed `b=2` binary Möbius witness.

Goldbach remains OPEN.

## 8. Finalization ledger

To be filled after `RESULT.md` is frozen:

- RESULT SHA-256: `e6eee0d1ebb92f09f9b63a3d566f3471ad9c8dfd10099b594ac0d1e537121a63`
- RESULT read-only/frozen: `YES` (`ReadOnly, Archive`)
- output scope validation: `PASS`; final `outputs/G271` contains exactly `RESULT.md` and `TRACE.md`, and git-visible G271 state is exactly those two untracked files. All project-workspace write/delete calls in this run were confined to `outputs/G271`.
- secret scan: `PASS` (0 findings under `outputs/G271/**`)
- durable child completion: authoritative final transition is performed in LWS after this trace is finalized, using the frozen RESULT path and SHA-256 as completion reference.
