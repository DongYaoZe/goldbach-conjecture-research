# G1067 TRACE

Date: 2026-09-02
Task: `G1067` — Physical determinant-slice energy theorem for H4
Durable child: `goldbach-g1067-260901`
Logical session: `s_1c9d34bf125c01abf4f8449c`

## Discipline

- One fixed adversarial sufficiently large even target `N`; no target averaging.
- No Lean/lake. No push.
- All writes confined to `outputs/G1067`.
- Physical one-count and Möbius/kappa/root-number/Buchstab chronology are retained. Once the physical slice square is formed, no sign inside that square is reused later.
- External literature is comparison-only; no external theorem is used positively to prove the requested H4 logarithmic deficit.

## Project inputs read

1. `tasks/G1067.md` and `00_RESEARCH_PROTOCOL.md`.
2. `synthesis/PARENT_ROUTE_430_H4_wave37_polylog_prime_collar.md`.
3. `outputs/G1006/RESULT.md` and TRACE: shared-displacement factorization and participation-number Gate D / covariance Gate O.
4. `outputs/G946/RESULT.md`: exact physical determinant-slice restriction, `u=t+h`, and physical energy normalization.
5. `outputs/G836/RESULT.md`: C4 swapped-target/light-cone parameterization and endpoint affine two-Möbius sequences.
6. `outputs/G647/RESULT.md`: exact punctured Fourier-overlap kernel and growing-coefficient fixed-target affine-correlation interface.
7. `outputs/G685/RESULT.md`, `outputs/G729/RESULT.md`, `outputs/G884/RESULT.md`, `outputs/G885/RESULT.md`: physical kernel provenance, reflection/autocorrelation compression, ambient-measure barrier and chronology warnings.

The task is not STRICT BLIND.

## Current primary-source audit

Rechecked Jizhou Guo, `arXiv:2608.23500v4`, *Logarithmic Chowla Correlations Across All Shift Scales*, current arXiv version dated 2026-09-01. The current abstract/Theorem 1.1 gives one all-prefix arbitrarily power-log sparse exceptional set for logarithmically weighted two-point Liouville correlations through the full shift range. Theorem 1.8 removes shift exceptions in every fixed polylogarithmic range. Theorem 1.6 gives long shift-window moments beyond the one-third scale. The paper also proves a progression-of-starts Fourier estimate whose local object averages the start variable `y`:

`sum_{Z<y<=2Z} | sum_{t<=M} lambda(y+h t) e(alpha t) |`.

This is substantially stronger than the v3 description inherited by G647, so the old statement that current theory only reaches restricted growing-shift ranges is obsolete. However it still does not provide the G1067 physical theorem: the H4 sequence is sampled on a prescribed target-line / sparse physical progression at one adversarial Goldbach target and is multiplied by the actual nonseparable `W_phys` / `K_h(t)` kernel. The progression-of-starts theorem averages the physical start; the H4 packet does not provide that free start average. Therefore Guo v4 is comparison-only here.

No withdrawal/correction marker was found on the current arXiv record.

## Exact G1006 starting point

On one fixed cleaned C4 outer state, G1006 gives

`C_h = sum_t F(t) G(t+h) K_h(t)`,

where

`F(t)=mu(A_t)mu(C_t)`, `G(u)=mu(B_u)mu(D_u)`

on the literal legal squarefree support, with zero extension outside the physical packet, and

`M_h = sum_t |K_h(t)|`, `M=sum_h M_h`.

The correct physical energy is

`Q_phys = sum_h |C_h|^2/M_h`.

It also has the exact shared-displacement expansion

`Q_phys = sum_r sum_{t,nu} A_r(t) B_r(nu) W_r(t,nu)`

with

`A_r(t)=F(t)F(t+r)`, `B_r(nu)=G(nu)G(nu+r)`

and

`W_r(t,nu)=K_{nu-t}(t) conjugate(K_{nu-t}(t+r))/M_{nu-t}`.

The `r=0` expansion term is

`D_phys = sum_h sum_t |K_h(t)|^2/M_h = sum_h M_h/nu_eff(h)`.

## New exact normalization: slice bias

For every populated slice and every `t` with `K_h(t) != 0`, define

`p_h(t)=|K_h(t)|/M_h`

and the unit complex physical phase

`zeta_h(t)=F(t)G(t+h) K_h(t)/|K_h(t)|`.

Then `sum_t p_h(t)=1`, and term by term

`C_h = M_h sum_t p_h(t) zeta_h(t)`.

Hence exactly

`Q_phys = sum_h M_h | E_{p_h} zeta_h |^2`.

This is the cleanest actual-measure formulation found in G1067. The desired fixed-log theorem is precisely a mass-weighted phase-bias theorem on the physical determinant slices.

Classification: `proved_lemma / new exact G1067 reformulation`.

## Participation and diffuseness: exact limits

The participation number is

`nu_eff(h)=1/sum_t p_h(t)^2`.

Therefore

`D_phys = sum_h M_h sum_t p_h(t)^2 = sum_h M_h/nu_eff(h)`.

For any threshold `R>=1`, let

`B_R={h: nu_eff(h)<R}` and `M_bad(R)=sum_{h in B_R} M_h`.

Splitting good and bad slices gives the exact useful inequalities

`D_phys <= M/R + M_bad(R)`

and

`M_bad(R) <= R D_phys`.

Thus a sufficient aggregate Gate D is not a pointwise lower bound on every `nu_eff`; it is a **mass-weighted participation theorem**. For example, if `R=L^(2 delta_D)` and `M_bad(R)<<M L^(-2 delta_D)`, then `D_phys<<M L^(-2 delta_D)` up to constants after an inessential exponent adjustment.

But diffuseness alone cannot prove the requested energy deficit. If `p_h` is exactly uniform on `J` points and all phases `zeta_h(t)=1`, then `nu_eff(h)=J` can be arbitrarily large while the slice contribution is exactly `M_h`, so `Q_phys=M`. Conversely, two equal weights with phases `+1,-1` have only `nu_eff=2` but exact slice energy zero.

Therefore coefficient diffuseness is useful only for proof architectures which later bound the off-diagonal absolutely or use a positive operator norm. It is neither sufficient nor necessary for the signed physical energy theorem itself.

Classification: exact algebra/model obstruction, not a claim about actual arithmetic phase behavior.

## Exact phase-variance identity

Because `|zeta_h(t)|=1` on the nonzero physical coefficient support,

`1-|E_{p_h} zeta_h|^2 = (1/2) E_{t,t'~p_h} |zeta_h(t)-zeta_h(t')|^2`.

Consequently

`M-Q_phys = (1/2) sum_h M_h E_{p_h x p_h}|zeta_h(t)-zeta_h(t')|^2`.

This does not prove a gain; it identifies exactly what a direct theorem must force. A logarithmically tiny `Q_phys/M` means the physical phase distribution on almost all mass is nearly maximally balanced, not merely nonconstant.

For any `eta>0`, if

`Bad_eta={h: |E_{p_h} zeta_h|>eta}`,

then

`Q_phys <= eta^2 M + sum_{h in Bad_eta} M_h`.

Conversely

`sum_{h in Bad_eta} M_h <= eta^(-2) Q_phys`.

So the weakest clean successor can be stated as a mass-sparse high-bias theorem on the actual determinant slices.

## Shared-displacement dichotomy sharpened

Write

`Q_phys = D_phys + O_phys`

where `O_phys` is the exact signed `r!=0` shared-displacement sum.

If one proves Gate D and an absolute off-diagonal estimate, then the G1006 route works. But there is an exact alternative which G1006 only stated qualitatively:

If the true target is `Q_phys <= eps M` while `D_phys > 2 eps M`, then necessarily

`O_phys = Q_phys-D_phys < -eps M`.

Thus whenever the diagonal is not already logarithmically small, any successful proof must establish a **negative signed diagonal-compensation theorem**. An absolute-value estimate `|O_phys|<<eps M` is then logically incompatible with the desired small total energy.

This makes the proof architecture dichotomy exact:

1. **Diffuse branch:** first prove mass-weighted Gate D, then control `|O_phys|` absolutely.
2. **Compensation branch:** keep the common displacement and physical phases signed, and prove `O_phys=-D_phys+small` (or directly prove `Q_phys` small) before positivity erases the phase relation.

Classification: `proved_lemma / exact algebraic dichotomy`.

## Physical kernel audit

G647 gives the underlying punctured Fourier-overlap shape

`W_t conjugate(W_{t+r}) integral_I Fhat_{m_t}(tau) conjugate(Fhat_{m_{t+r}}(tau)) exp(i tau(z_t-z_{t+r})) dtau`,

and on the full line this is a literal physical overlap of the two ratio localizers. G685 and G729 explicitly retain the state-dependent smooth/log, target, root-number/kappa and one-count factors. No frozen theorem gives a pointwise lower bound on the number of comparable nonzero coefficients in every determinant slice, nor a uniform upper bound of the form

`max_t |K_h(t)| <= M_h L^{-A}`

on all but logarithmically small physical mass.

Moreover the raw `u=t+h` geometry itself has one-point edge fibres in an equal-length `J x J` box (`J-|h|=1` at the two extreme differences). This does not show those edge fibres carry significant actual mass, but it rules out deriving uniform pointwise diffuseness from determinant geometry alone. What must be bounded is their **physical mass**, exactly as in `M_bad(R)` above.

## Current literature interface after Guo v4

The strongest current Liouville input found is now much closer in shift range than earlier H4 notes suggested. Guo v4 removes the full-range shift-size objection outside an arbitrarily sparse all-prefix exceptional set and supplies strong shift-window moments. The remaining mismatch for G1067 is more specific:

- the H4 endpoint sequence is `mu(A0+beta q t) mu(C0-alpha p t)`, not one multiplicative function of `t`;
- after Liouville compression it is sampled on a prescribed target-dependent sparse progression/lattice;
- the fixed Goldbach target and its physical start are not averaged;
- `K_h(t)` is a state-dependent nonseparable physical coefficient, not an arbitrary fixed bounded sequence that can be detached without spending signs;
- the shared-displacement energy couples two endpoint autocorrelation fields at the same `r`.

Guo's progression-of-starts Fourier uniformity is particularly instructive but still averages the start `y`; restricting that positive average to the one physical H4 start has no density rebate. Therefore no literal theorem specialization yields the fixed-log C4 physical energy deficit.

## Diagnostics

`outputs/G1067/checker.py` is standard-library only and checks:

1. exact slice-bias and participation identities on random weighted complex data;
2. the two aggregate bad-mass participation inequalities;
3. diffuse-but-coherent saturation (`nu_eff=J`, `Q=M`);
4. exact cancellation with low participation;
5. one-point edge fibres in raw `u=t+h` C4 geometry;
6. the unit-phase pair-variance identity;
7. the signed diagonal-compensation dichotomy.

Run output is stored in `checker.out` and ends with

`ALL_G1067_DIAGNOSTIC_CHECKS_PASSED`.

Finite diagnostics verify algebraic identities only; they are not asymptotic evidence for Goldbach.

## Sharp successor theorem

The requested theorem is not proved. The weakest useful successor is now best stated directly in phase-bias form.

Let `L=log N`. For some fixed `delta>0`, prove on each exact cleaned hard C4 physical family, or after summing its allowed outer states before the final positive norm, that

`sum_h M_h | E_{p_h} zeta_h |^2 << M L^(-2 delta)`.

A genuinely weaker-looking sufficient distributional version is: choose some fixed `delta>0` and prove

`sum_{h: |E_{p_h} zeta_h|>L^(-delta)} M_h << M L^(-2 delta)`

(up to harmless adjustment of exponents). Then the good slices contribute at most `M L^(-2 delta)` and the bad slices have the required small physical mass.

If the proof insists on an absolute shared-displacement bound, first prove the mass-weighted participation theorem

`M_bad(L^(2 delta_D)) << M L^(-2 delta_D)`

and then Gate O. If this diffuseness statement is false or unavailable, the successor theorem must instead be signed and cancellation-sensitive:

`O_phys = -D_phys + O(M L^(-2 delta))`.

No current audited theorem proves either branch on the actual fixed-target H4 physical measure.

## Verdict

`G1067`: structural progress, analytic closure not obtained.

- exact physical slice-bias reformulation: PROVED / NEW;
- mass-weighted participation inequalities: PROVED / NEW;
- diffuseness alone sufficient for Q deficit: NO;
- diffuseness necessary for signed Q deficit: NO;
- exact diffuse-vs-diagonal-compensation proof dichotomy: PROVED / NEW;
- Guo v4 removes much of the old shift-range literature obstruction: UPDATED;
- Guo v4 attaches to the prescribed physical H4 determinant-slice measure: NO;
- fixed-log C4 physical energy deficit: OPEN;
- H4: OPEN;
- binary Goldbach: OPEN.
