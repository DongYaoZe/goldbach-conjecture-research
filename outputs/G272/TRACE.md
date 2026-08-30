# G272 TRACE — pretentious / short-interval attack B

Date: 2026-08-30
Durable child: `goldbach-g272-260830`
Logical session: `s_f236d8407f2766b88b6313e9`
Session run: `r_13b7d71239bbaa0aaf16b858`

## Scope / guardrails

- Independent adversarial audit of pretentious and short-interval technology for the fixed even Goldbach target `N`.
- Forbidden independent duplicate `G271` was not read.
- No Lean/lake and no push.
- All writes are restricted to `outputs/G272/`.

## Project material read

- `00_RESEARCH_PROTOCOL.md`.
- `tasks/G272.md`.
- Older permitted outputs: G116, G117, G118, G120, G121, G122.
- Parent routes 103, 111, 116, 117, 118, 120, 121, 122.

## Exact inherited target geometry independently checked

1. Route111 gives the centered high-divisor identity
   \[
   \mathcal E_R(N)=\sum_{a>R}\mu(a)\sum_{ab<N-R}(\log b)\mu(N-ab).
   \]
   Maximal all-residue Möbius BV deletes `R<a<=N^{1/2}L^{-B}` after a fixed-`a` Abel step, leaving a fixed-target affine two-Möbius residual.

2. Route117's proper-divisor transform deletes one transformed Type-I region but leaves highly unbalanced sectors; there is no legal reduction to a purely balanced Type-II box.

3. Route118 gives `nu_R=c_R*mu`, with `c_R(q)=0` for every `2<=q<=R`, a subpower correction band `R<q<=Q_A`, and actual-modulus Type-I deletion. The surviving object is still a fixed-target two-sign equation `dk+qm=N`.

4. Route121 proves that on selector-retained shares `s_R(y)<=R`, every nonzero `q>R` correction vanishes termwise. Ordinary smooth/dyadic localization in `q` can isolate the `q=1` atom. Therefore a localization-stable theorem necessarily contains the hard fixed-target `q=1` slice.

## First theorem-interface findings

### A. Selector restriction destroys multiplicativity

For sufficiently large `R`, choose distinct primes `p,q` with `sqrt(R)<p,q<=R`. Then
`nu_R(p)=nu_R(q)=-1`, but `s_R(pq)=pq>R`, so `nu_R(pq)=0` whereas `nu_R(p)nu_R(q)=1`.
Thus basic pretentious/short-interval theorems for multiplicative functions cannot be applied directly to the reflected selector `n -> nu_R(N-n)`; the latter also loses multiplicativity under reflection.

### B. Reflection and dilation preserve the fixed-target obstruction

Expanding `nu_R=c_R*mu` restores a genuine Möbius function but produces
\[
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\]
and after `Lambda=mu*log`,
\[
S_q(N)=\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
\]
For fixed `q`, the second arithmetic argument is an affine reflection/dilation with translation `N`; for `q=1` it is exactly the fixed-target two-Möbius core. The correction band cannot cancel this term on selector-retained shares.

### C. Matomaki--Radziwill short intervals: wrong averaging variable for every fixed N

Primary source checked: K. Matomaki and M. Radziwill, *Multiplicative functions in short intervals*, Ann. of Math. 183 (2016), Theorem 1. The theorem controls short interval averages for all but an explicitly bounded exceptional set of interval starting points `x in [X,2X]`. Its averaging source is the interval location `x`; it does not assert the estimate at every prescribed endpoint. Hence a reflected interval whose location is determined by one fixed Goldbach target `N` may lie in the exceptional set.

The paper's bilinear short-interval theorem concerns products `f(n1)f(n2)` in a multiplicative product window, not the additive affine constraint `N-ba`.

### D. Tao logarithmically averaged two-point Chowla: fixed coefficients and wrong averaging measure

Primary source checked: T. Tao, *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*, Forum Math. Pi 4 (2016), Theorem 2. It treats fixed affine coefficients `a_i,b_i` and proves a logarithmically weighted average in the main variable. Mapping `mu(a)mu(N-ba)` forces the translation coefficient to be `N`, which grows with the asymptotic scale (and the dilation `b` may also grow). The theorem gives no stated uniformity for such growing coefficients. Even for a genuinely fixed shift, logarithmic averaging does not imply the required unweighted fixed-target `o(N/log N)` estimate.

## Absolute-value/Cauchy guardrail

A hypothetical one-factor short-interval bound cannot simply be inserted into
`sum_{a in I} mu(a)mu(N-ba)`. If the second Möbius factor is treated as an arbitrary bounded coefficient, triangle/Cauchy gives at best
\[
\left|\sum_{a\in I}\mu(a)\mu(N-ba)\right|\le |I|,
\]
with no saving. Summing such blocks gives order `N` before the outer logarithmic weight, already larger than the target `o(N/log N)`. Therefore any successful theorem must control the two signs jointly before absolute values.

## Completed primary-source audit

- Matomaki--Radziwill--Tao, arXiv:1503.05121, Theorem 1.1 / 1.2 (PDF p.2): cancellation is averaged over shifts and leaves exceptional shifts.
- Tao, Forum Math. Pi 4 (2016), Theorem 3 and Corollary 5 / Remark 6 (journal pp.5--7): the affine coefficients are fixed theorem parameters and the conclusion is logarithmically averaged; the unweighted corrected Elliott estimate is explicitly stronger.
- Matomaki--Radziwill--Tao--Teravainen--Ziegler, arXiv:2007.15644v3, Theorem 1.10 (PDF p.10): multivariate polynomial parameters are allowed, but there is an indispensable macroscopic common additive average `n<=X`; `(a,N-ab)` at fixed `N` does not map to this interface.
- Menon, arXiv:2607.15574 (17 July 2026), Theorems 1.1, 1.3, 1.5 (PDF pp.2--3): the newest MR-method improvement still averages the interval location or the shifts. Its Dirichlet-character twist reaches only `q<=(log X)^B`, while the nonzero selector correction starts at `q>R=exp((loglog N)^3)>>(log N)^B` for every fixed `B`.

## Freeze-point conclusion

Route121's support gap lets an ordinary `q` localizer isolate the exact `q=1` atom. After the already-certified Type-I collar, this contains the fixed-target two-sign object
\[
\sum_{dk+m=N}\mu(d)\mu(m)\log k.
\]
No audited theorem is an unweighted every-target theorem for this object. One-factor short-interval cancellation cannot be inserted after making the other sign an arbitrary bounded coefficient: on a block of length `H`, triangle/Cauchy returns only `H`, destroying the saving required for `o(N/log N)`.

`RESULT.md` records the full quantitative and primary-source ledger. It was frozen at SHA-256 `b06bff8f9f00c4dacc4f091075b84eed1194b24ef4596aebed6d1985998a12ff`; `RESULT.sha256` records the checksum. Scoped `git status -- outputs/G272` showed exactly `RESULT.md`, `RESULT.sha256`, and `TRACE.md`. LWS `child-complete` returned `durable_task_status=completed` for `goldbach-g272-260830` with the frozen result path+hash as completion reference.
