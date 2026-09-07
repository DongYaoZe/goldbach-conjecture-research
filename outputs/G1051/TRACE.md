# G1051 TRACE — centered shifted-character sampling covariance

Date: 2026-09-03 (+08:00)  
Durable child: `goldbach-g1051-260901`  
Logical session: `s_5085991c4505f69ee861a4cd`

## T0 — task recovery and protocol

Read:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G1051.md`;
- persisted LWS child prompt for `goldbach-g1051-260901`.

G1051 is not STRICT BLIND.

The output directory already contained an unfinished `CHECKER.py`/`CHECKER.txt` scaffold but no RESULT/TRACE final.  LWS refused a new bind because the child already belonged to durable logical session `s_5085991c4505f69ee861a4cd`.  The existing session was therefore resumed/taken over rather than violating exactly-once session ownership.

Constraints enforced throughout:

- one fixed adversarial sufficiently large even target `N`;
- no target averaging;
- no reuse of physical Möbius/kappa/root-number/Buchstab signs after positivity;
- no Lean/lake;
- no push;
- writes only under `outputs/G1051`.

## T1 — frozen project inputs

Read and used positively:

- G995 RESULT, SHA-256 `9f34fe4618a5d7c56cd799dcb37a4f9f7e8357145f12a0a705e5f3eaffa0452b`;
- G989 RESULT, SHA-256 `70012bf79d47e9884c82a76a104b039a2ebe963fc5f77b1c084bb1812aff21a9`;
- G933 RESULT, SHA-256 `4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4`;
- maintained Route429 frontier, SHA-256 `69d7c4634165c8620565529f8ab1390a1876ef8c7edc9fbd3b81b932caeda9fc`.

Later frozen G1056 was read only as comparison/context after the main G1051 algebra was already identified; no G1051 theorem depends on G1056.

Route429 says branch R is the restricted inverse-prime sampling/matrix cancellation before complete Parseval.  The packet is already inside the positive sampled second moment; no erased sign is recovered.

## T2 — existing checker scaffold

Inspected `outputs/G1051/CHECKER.py`.

The existing finite toy model already encoded the key candidate identities:

- shifted-character covariance;
- Gauss-twist factorization;
- balanced nonzero difference spectrum;
- exact `Q` and `T` energies;
- covariance angle;
- the general `E^2m^alpha` threshold.

Re-ran the checker before edits.  It ended with

`G1051_SHIFTED_COVARIANCE_DIAGNOSTICS_PASS`.

All numerical identity errors were below `6e-14`.

## T3 — exact balanced difference transform

On a prime level `p`, set `r=p-1` and

`C(k)=sum_{u-v=k} c_u conj(c_v)`.

Following G989, for nonzero `k` set

`C0(k)=C(k)-q0`,

where

`q0=(|sum c_u|^2-E)/r`.

For multiplicative character `rho`, define

`T(rho)=sum_{k!=0} C0(k) conj(rho(k))`.

For `rho!=1`, the mean subtraction vanishes exactly by character orthogonality.

Direct finite Fourier expansion of G995's `K(rho)` gives

`K(rho)=r tau(rho) T(rho)`

with one consistent conjugation convention, where

`tau(rho)=sum_{x!=0} rho(x)e_p(x)`.

This was checked symbolically and in the finite diagnostic.

## T4 — exact Gauss-rotated physical vector

Define

`Q(rho)=tau(rho)/sqrt(p) * P2(rho)`

for nonprincipal `rho`.  Since `|tau(rho)|=sqrt(p)` for nonprincipal characters modulo a prime, this rotates but does not change the physical second-prime spectral energy.

G995 covariance becomes exactly

`Kcov = sqrt(p)/r sum_{rho!=1} Q(rho) T(rho)`.

Orthogonality gives

`sum |Q|^2 = r n - n^2`,

and multiplicative Parseval gives

`sum |T|^2 = r * E_bal`,

where

`E_bal=sum_{k!=0}|C0(k)|^2`.

Therefore

`|Kcov|^2 <= p (n-n^2/r) E_bal`.

The exact angle identity was also recorded:

`|Kcov| = corr(Q,T) sqrt(p(n-n^2/r)E_bal)`.

## T5 — balanced-energy exponent threshold

The full second-log target is

`|Kcov| << p E / log^2 P`.

Hence it is sufficient that

`E_bal << p E^2 / ((n-n^2/r) log^4 P)`.

At power scale

`m~HP`, `n~P`, `P=d^beta`, `H=d^(2beta-1)`, so `m=d^(3beta-1+o(1))`.

If

`E_bal << E^2 m^alpha d^o(1)`,

then sufficiency is equivalent at power scale to

`alpha(3beta-1)+beta-1<0`,

that is

`alpha < (1-beta)/(3beta-1)`.

Endpoint thresholds:

- beta=4/7 -> 3/5;
- beta=7/12 -> 5/9.

For alpha=1/2, the covariance square-root margin is

`d^{-(3-5beta)/4}`,

giving `d^-1/28` to `d^-1/48` before logs.

The checker already contained this ledger and was retained.

## T6 — determinant expansion

For the injective prime-modulus unit layer,

`u=C h inv(p1)` and `v=C h' inv(p1')`.

Then

`u-v = C(h p1' - h' p1)/(p1 p1') mod p`.

All unit factors depending only on `p1,p1'` can be absorbed into pair weights.  The diagonal determinant zero may be included because the multiplicative character is extended by zero at zero.

Thus one fixed nonprincipal shift is exactly an arbitrary-pair-weight determinant character sum

`sum_{h,h',p,p'} alpha_{h,h'} beta_{p',p} chi(h p' - h' p)`.

This identified the relevant current literature search target.

## T7 — primary-source search

Searched current literature for quadrilinear character sums with determinant/product-difference kernel.

Located:

Étienne Fouvry, Igor E. Shparlinski, Ping Xi,
*Estimates for trilinear and quadrilinear character sums*,
Rev. Mat. Iberoam. 41 (2025), no. 5, 1925--1956,
DOI `10.4171/RMI/1530`.

Primary/current sources inspected directly:

- EMS Press article page;
- final EMS Press open PDF;
- arXiv record `2404.09295` for provenance;
- current author publication pages for publication status.

The EMS final PDF was visually inspected at the pages containing Theorem 2.7.  The theorem is stated for a nontrivial multiplicative character modulo a large prime and arbitrary complex pair weights `alpha_{l,m}`, `beta_{k,n}`.

A targeted web search for correction/corrigendum/erratum/withdrawal associated with DOI `10.4171/RMI/1530` and the title found no correction or withdrawal.  No exhaustive assertion about all future or unpublished corrections is made.

## T8 — theorem 2.7 parameter audit

Source theorem:

`|Q(alpha,beta)| <= ||alpha||_inf ||beta||_2 L M (K N)^(1/2) p^o(1) Delta3`,

for integer `r>=2`, provided `K,N>4p^(1/r)`.

Tested the possible determinant assignments.  The optimal physical assignment is

`K=N=P`, `L=M=H`, `a=1`, `b=-1`.

Reason: the source `beta_{k,n}` then carries both prime variables, so its `l2` norm is the physical prime squared norm `B~P/log P`, while the two `h` variables sit in the `alpha` sup norm.

Choose `r=2`.  This is legal because `P>d^(1/2+eps)` throughout the strict M2 strip.

Let `X=HP=d^(3beta-1+o(1))`.  Then

`L2=KL+MN~X`,

and

`X^2 <= d^(3/2+o(1))`

because beta<=7/12.

Substitution into the source's explicit `Delta3` gives:

- main source term: `d^(1/4) X^-1/2 = H^-3/4`;
- `(KN)^-1/2 d^1/4 = d^1/4/P`, smaller;
- `(MN)^-1/2 d^1/4 = H^-3/4`;
- `(LM)^-1/2 = H^-1`, smaller;
- `d^-1/2`, smaller.

Therefore

`Delta3 << H^-3/4 d^o(1)`.

At unit-bounded favorable physical normalization,

`|T(rho)| << B H^2 P H^-3/4 d^o = H^(5/4)P^2/log P * d^o`.

Compared with the naive physical four-variable count `H^2P^2/log^2P`, this is a genuine fixed-shift saving by the factor `H^-3/4 log P`.

## T9 — all-shift restoration audit

The source theorem is pointwise in one fixed character.  G1051 needs

`sqrt(p)/r sum Q(rho)T(rho)`

over all nonprincipal shifts.

Using the exact `Q` energy and the fixed-shift maximum gives

`|Kcov| <= sqrt(p n) max|T(rho)|`.

Under the favorable scale `n~P/logP`, `E~HP/logP`, comparison with target `pE/log^2P` leaves ratio

`d^(2beta-3/4+o(1)) log^(3/2)P`.

Endpoint conductor excesses:

- beta=4/7 -> 11/28;
- beta=7/12 -> 5/12.

Thus the gap is a fixed power.  The published theorem cannot close Route429-R by pointwise application followed by Cauchy/maximum restoration.

This was added to `CHECKER.py` as the exact FSX exponent ledger:

- fixed-shift saving `3(2beta-1)/4`;
- restored covariance excess `2beta-3/4`;
- positivity of that excess at both endpoints.

## T10 — composite squarefree interface

Audited whether the prime-modulus theorem can be attached to a prime factor of the actual rough squarefree level.

If `rho=prod rho_q`, isolating one local factor leaves

`prod_{q!=q0} rho_q(hp'-h'p)`,

which still depends jointly on all four determinant variables.  It cannot generally be absorbed into the theorem's two arbitrary pair weights.

Therefore the prime theorem is not a black-box composite-squarefree theorem.  No impossibility statement is claimed; a new local-to-global/vector determinant theorem could in principle exist.

This issue is secondary because the prime slice already fails the full covariance target after shift restoration.

## T11 — successor theorem classification

Three theorem-facing survivors were retained:

1. mean-shift determinant energy
   `sum_{rho!=1}|T(rho)|^2 << r p E^2 / ((n-n^2/r)log^4P)`;
2. clean balanced energy
   `E_bal << E^2 m^(1/2) d^o(1)`;
3. direct covariance angle
   `corr(Q,T) << 1/(H log P)`
   if only generic balanced energy is used.

None is proved by the audited source or frozen project inputs.

## T12 — final checker

Updated `CHECKER.py` only under `outputs/G1051` to include the FSX exponent ledger.

Final recorded `CHECKER.txt` begins with endpoint values

- fixed-shift saving `0.107142857143`, restored excess `0.392857142857` at beta=4/7;
- fixed-shift saving `0.125000000000`, restored excess `0.416666666667` at beta=7/12;

and ends with

`G1051_SHIFTED_COVARIANCE_DIAGNOSTICS_PASS`.

All exact finite identity relative errors remain below `6e-14`.

## T13 — pre-freeze claim classification

Promote:

- exact prime-modulus Gauss-twisted determinant reduction;
- exact `Q`/`T` energy and angle formulas;
- exact `alpha<(1-beta)/(3beta-1)` balanced-energy threshold;
- alpha=1/2 fixed-power sufficiency margin;
- legal prime-slice application of Fouvry--Shparlinski--Xi Theorem 2.7 with optimal assignment;
- fixed-shift `H^-3/4` saving;
- fixed-power all-shift restoration obstruction for black-box use of that theorem.

Do not promote:

- mean-shift determinant theorem;
- `E^2m^1/2` balanced-energy theorem for the actual physical set;
- angular covariance theorem;
- a composite-squarefree extension of FSX;
- Route429-R closure;
- M2 closure;
- binary Goldbach.

Mathematical verdict before freeze: G1051 discovers a genuinely matching published fixed-character theorem, but the branch requires a character-family covariance theorem, and the current black-box insertion remains supercritical by a large fixed power.

## T14 — freeze, validation and completion fence

Final validation before freeze:

- `python outputs/G1051/CHECKER.py` reran successfully;
- `git diff --check -- outputs/G1051` returned clean;
- RESULT/TRACE control-character scans found no malformed control bytes;
- scope status showed only `outputs/G1051/` as this child's untracked path;
- Local Shell secret scan over `outputs/G1051/**` returned zero findings.

Frozen RESULT SHA-256:

`2b3d8e83488a6989c46cc22fc9b99cc2966b4e2579528a5965f3380f5d3f0df8`.

`RESULT.sha256` was written from those bytes and `RESULT.md` was then set read-only.  The hash was recomputed after the read-only transition and remained identical.  No RESULT edit occurred afterward.

No Lean/lake command was run.  No push was performed.

The LWS durable completion command is issued only after this TRACE update; its returned completion state is checked separately by the finishing worker/session fence.
