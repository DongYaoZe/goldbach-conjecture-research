# G288 TRACE

Date: 2026-08-30
Durable child: `goldbach-g288-260830`
Logical session: `s_fe307e93b8925b07948585b0`
Role: independent research / primary-source mining

## Scope and protocol

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G288.md` first.
- Read `tasks/INDEX.md` for project-level task context.
- Read only the parent synthesis documents explicitly relevant to the G288 context:
  - `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`
  - `synthesis/PARENT_ROUTE_116_centered_nonboundary_prime_selector_candidate.md`
  - `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`
  - `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`
  - `synthesis/PARENT_ROUTE_120_selector_zero_moment_but_first_log_moment_revives.md`
  - `synthesis/PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md`
  - `synthesis/PARENT_ROUTE_122_quantitative_polynomial_uniformity_near_miss.md`
- Did **not** read sibling `RESULT.md` or `TRACE.md` files from the current independent batch.
- No Lean, `lake`, or local formalization build command was run.
- No Git push was run.
- Project writes are restricted to `outputs/G288`.

## Durable-session setup

Started a new Local Shell MCP logical session in Goal mode and bound it with

`$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g288-260830 --session-id s_fe307e93b8925b07948585b0`

Binding succeeded.

## Parent obstruction reconstructed before literature search

The relevant exact target is
\[
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\]
inside
\[
\mathcal P_R(N)=\sum_q c_R(q)S_q(N).
\]
Parent parameters:

- `L=log N`;
- `R=exp((loglog(3N))^3)`;
- `c_R(q)=0` for `2<=q<=R`;
- the high-`q` tail may be truncated at
  `Q_A=exp(O_A((loglog N)^4))=N^{o(1)}`;
- `sum |c_R(q)|/q << (log R)^2`;
- the required total error is `o(N/L)`;
- an ordinary `q` localizer can isolate the `q=1` atom;
- after the square-root Möbius-BV collar, the same atom is the Route111/117 fixed-target two-sign core in another coordinate system.

Hence each external theorem was tested against the literal substitution `a=N`, `b=q`, inner length `X_q=N/q`, and especially `q=1`.

## Primary-source research log

### Lichtman — shifted Möbius on primes

Inspected the primary QJM paper *Averages of the Möbius Function on Shifted Primes*, Theorem 1.1 p. 729 (DOI `10.1093/qmath/haab054`, arXiv:2009.08969).

Recorded:
- average is over `h<=H`;
- fixed `h` remains conjectural in the introduction;
- quantitative power-range saving is `(log X)^(-1/3+delta)`;
- no dilation/modulus family in the theorem;
- therefore neither fixed `N` nor target `o(N/L)` follows.

### Lichtman--Teräväinen — Hardy--Littlewood--Chowla on average

Inspected the primary Forum Math Sigma paper, Theorem 1.2 p. 2 and Corollary 1.4 p. 3.

Recorded:
- one Möbius shift is averaged;
- the other shifts are fixed common translates;
- bound `HX loglog H/log H` in the relevant regime;
- polylog shift range yields only an exceptional-set conclusion;
- no every-fixed-`N` specialization.

### Murty--Vatwani — parity diagnostic

Inspected the primary JNT paper *Twin primes and the parity problem*, p. 646 / Theorem 1.1.

Recorded:
- fixed-shift `sum Lambda(n)mu(n+h)=o(x)` is treated as conjectural parity-breaking information;
- shifted Möbius EH is an explicit hypothesis, not an unconditional theorem;
- modulus statement uses reduced residues;
- geometry is same-slope shift, not reflected complement.

### Huang--Li — exact reflected Goldbach variant

Inspected primary arXiv:2005.03811 and an author-hosted PDF, especially the definition of `EH_mu` and Theorem 1 on pp. 2--3.

Recorded:
- this is the closest exact fixed-`N` architecture: `Lambda(n)mu(N-n)`;
- `EH_mu(N^theta)` is explicitly conjectural;
- it averages moduli and subtracts the global mean;
- for `q=1` the discrepancy is zero identically, so it does not estimate the isolated global mean;
- Theorem 1/Corollary 2 obtain Goldbach only conditionally when ordinary EH and twisted EH levels add beyond 1.

### Fouvry--Iwaniec — Gaussian primes

Inspected primary *Acta Arithmetica* 79 (1997), Theorem 1 p. 250.

Recorded:
- arbitrary bounded coefficient on one coordinate;
- arbitrary logarithmic error saving;
- cancellation is supplied by the independent second coordinate in the norm-form region;
- fixing the norm to one target destroys this averaging source;
- no growing selector slope `q` uniformity.

### Fouvry--Radziwiłł — unbalanced multiplicative convolutions

Inspected primary arXiv:1811.08672 / Ann. ENS 55 (2022), Corollary 1.1.

Recorded exact product-congruence architecture and principal ranges:
- dyadic multiplicative convolution `mn`;
- one factor Siegel--Walfisz;
- average over AP modulus;
- case (i) `exp((log x)^eps)<=N_0<=Q^(-11/12)x^(17/36-eps)`;
- cases (ii),(iii) `Q<=x^(53/105-eps)` with their stated short-factor restrictions;
- reduced residue `(q,a)=1`;
- cannot be transformed to `Lambda(N-qm)` while retaining theorem hypotheses.

### Wright 2026 — strengthened unbalanced convolution dispersion

Inspected primary arXiv:2604.25177v2, Corollary 2.2 p. 4.

Recorded:
- same multiplicative-convolution/modulus-average architecture;
- case (i) short-factor range through `Q^(-33/28)X^(17/28-eps)`;
- cases (ii),(iii) include `Q<=X^(45/89-eps)` with short factors `X^(7/90-eps)` / `X^(101/630-eps)`;
- still no legal additive fixed-target substitution.

### Tao — logarithmically averaged two-point Chowla

Inspected the primary Forum Math Pi / arXiv:1509.05422 theorem.

Recorded:
- logarithmic average in common variable;
- affine coefficients/translations fixed independently of scale;
- Liouville/bounded multiplicative factors, no von Mangoldt factor;
- `b_2=N` growing with `x~N` is outside the theorem's uniformity.

### Carella arXiv note — conditional-source trap

Inspected primary arXiv:2206.12956v3, especially Hypothesis 2.1 p. 6 and the subsequent fixed-shift theorem/proof p. 7, plus later shifted `Lambda*mu` consequences.

Recorded:
- apparent fixed-shift power-log bounds depend on a newly assumed shifted-prime BV-type Hypothesis 2.1;
- proof explicitly invokes that hypothesis;
- therefore this cannot be cited as an unconditional theorem;
- geometry is also same-slope, not reflected.

## Independent quantitative checks

### Sufficient pointwise scale

If for some fixed `eta>0`
\[
|S_q(N)|\ll (N/q)L^{-1-\eta}
\]
uniformly on the selector support, then
\[
\sum_q|c_R(q)S_q(N)|
\ll NL^{-1-\eta}(\log R)^2=o(N/L).
\]
Thus the coefficient packet itself costs only a poly-log-log factor; the real missing saving is in `S_q`, especially `q=1`.

### Nonprimitive direct prime classes

For `g=(N,q)>1`, `p equiv N (mod q)` implies `g|p`. If `p` is prime, `p|g`; hence only prime divisors of `g` occur. Using
\[
\sum_{q\le Q_A}|c_R(q)|
\le Q_A\sum_q|c_R(q)|/q
\ll Q_A(\log R)^2,
\]
the aggregate direct-prime nonprimitive contribution is at most `N^{o(1)}`, hence `o(N/L)`. This removes one possible red herring but not the primitive/fixed-target correlation.

## Final obstruction

Every unconditional candidate theorem found earns cancellation by averaging a variable that the fixed Goldbach target does not leave available. A localization-stable theorem for the Route118 selector would expose `q=1`, namely
\[
\sum_m\mu(m)\Lambda(N-m),
\]
and no audited unconditional primary result controls that for **every** sufficiently large even `N` at `o(N/log N)` scale.

Goldbach remains OPEN.

## Finalization

- RESULT SHA-256: `a281d41f63b1c92e9020689f094553a7611334343fb576e3ddd5c5e40c9899c4`
- RESULT frozen read-only after hashing.
- Restricted project scope check: only `outputs/G288` files are child-owned writes.
- Durable completion reference: `sha256:a281d41f63b1c92e9020689f094553a7611334343fb576e3ddd5c5e40c9899c4`

