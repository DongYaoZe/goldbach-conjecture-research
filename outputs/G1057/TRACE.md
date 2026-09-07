# G1057 TRACE

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g1057-260901`  
Logical session: `s_49158e57fd0e0e549e750155`

## 0. Scope and chronology

Task: `tasks/G1057.md`, SHA-256 `7263bb79ac8de2af4cebcfe36997e6d5871ad8b3bcf350557c849aa418466942`.

Protocol: `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

The target was one fixed adversarial sufficiently large even `N`.  No target average, no Lean/lake, no push.  All new files were written only under `outputs/G1057`.

The outer `mu(D)` was retained linearly until the common physical `p_2` Cauchy / square-function stage.  No sign was reintroduced after positivity.

## 1. Frozen inputs actually used positively

Verified read-only/hash-valid:

```text
65d2bc0322b2183c2f1270d1f8ef530160fb28a55b24a57277213c174505df87  outputs/G991/RESULT.md
71ee1613382e21f6ed8d342ea3d8e34402b3bea0b084286adc79a6fbed18c537  outputs/G988/RESULT.md
```

Supporting frozen context inspected: G868, G872, G876, G926.  Their role was normalization/chronology comparison; the new common-space proof itself needs G991's exact cross-level collision theorem and the inherited same-level injectivity.

At a later checkpoint, `outputs/G1048/RESULT.md` appeared.  It had no `RESULT.sha256` sidecar at read time; read-time SHA-256 was

```text
dee48741f879efdacdafc2437e3b3235a74171b8666a081daf42d4b6f81f70cd
```

and it was treated as provisional comparison only.  No positive G1057 claim depends on it.  The common-space identity and scalar/vector scale obstruction had already been independently derived before this read.

## 2. External theorem audit

Primary source checked directly from the vendored source:

```text
7fec569881822e0efc731e2875301e2553e3bf1d7e426c04beb841d78f17a9e5  outputs/G988/sources/korolev_1610.09171.tex
```

M. A. Korolev, *Kloosterman sums with multiplicative coefficients*, Izvestiya: Mathematics 82 (2018), no. 4, 647–661; DOI 10.1070/IM8633; arXiv:1610.09171.

Literal theorem check: Theorem 1 is for any fixed `0<epsilon<1/2`, sufficiently large integer modulus `q`, multiplicative `|f|<=1`, and `q^(1/2+epsilon) << x <= q`, with bound `562 x loglog(q)/(epsilon log(q))`.  The theorem does not impose prime modulus.

Current-status audit on 2026-09-01 used the live arXiv record and MathNet/Izvestiya publication record.  A targeted search for correction/corrigendum/retraction/withdrawal found no such record for this article.  MathNet lists the revised manuscript date 20 March 2017 before publication.

## 3. Independent derivation checkpoints

### 3.1 Global common-space lift

Starting from G991's

`A_D(x) = sum_{h,p1} a_D(h)b_{1,D}(p1)e_D(c_D h inv(p1) x)`,

choose a finite active level family and `M=lcm(D)`.  Lift every `A_D` to `Z/MZ` by pullback.

A lifted frequency is `(M/D)c h inv(p1) mod M`.  Equality of a `D1` and `D2` frequency reduces, after dividing by `M/lcm(D1,D2)`, to the exact G991 common-lcm collision.  Unit masks force `D1=D2`; inherited large-shell injectivity then forces the physical pair `(h,p1)` to coincide.

Conclusion: all lifted populated frequencies are distinct globally.  Complete Parseval therefore gives

`sum_x |sum_D z_D A_D^up(x)|^2 = M sum_D |z_D|^2 E_D`

for arbitrary complex `z_D`.  This is the main new exact theorem.

### 3.2 Sign blindness after one global Parseval

Set `z_D=mu(D)rho_D`.  Since active levels are squarefree, `|mu(D)|=1`; the common-space norm is unchanged.  Any subsequent unitary common-space transform also preserves the same norm.  Thus a common ambient space does not evade the sign-gauge obstruction.

### 3.3 Physical restriction is the only cross-level source

For each physical `p_2`, restrict to active levels coprime to `p_2`, take their lcm, and evaluate the common lift at the single inverse point `x=inv(p_2)`.  Expanding the resulting `ell^2(p_2)` norm reproduces G991's pair kernel.  The complete density term is zero for distinct levels; only the centered sampling discrepancy survives.

This identifies the physical sampling operator, not the complete transform, as the sole location of non-diagonal signed arithmetic.

### 3.4 Exact reciprocal row

For `u=sv p1 p2`, direct additive reciprocity gives

`e_D(Nh inv(u)) = e(Nh/(Du)) e_u(-Nh inv(D))`.

Thus each fully frozen physical row is a scalar Möbius reciprocal sum in `D`; coherent summation over `h,p1` reconstructs the branch-S vector entry.

### 3.5 Scalar/vector scale comparison

Grant the strongest clean G988 scalar bound `X loglog(N)/L` to every frozen `(h,p1,p2)` row.  Positive physical restoration gives

`X H (P/log P)^2 loglog(N)/L`.

Divide by the G991 branch-S critical scale `(P sqrt(H)/log P) X^(3/2)`.  Using `P^2=QH`, `X~Q/(sv)`, `log P~L`, the ratio is

`H sqrt(sv) loglog(N)/L^2`.

Since `H=Q^eta`, `eta in (1/7,1/6)`, this diverges polynomially.  Therefore the scalar theorem is not a useful interpolation endpoint for the branch-S norm.

## 4. Diagnostics

Created `outputs/G1057/CHECKER.py`, standard-library only.

The finite diagnostic used squarefree levels `77,83,91`, common modulus `83083`, physical `h=(1,2)`, first primes `(3,5)`, second primes `(17,19,23)`, and `N=2`.

Observed before writing the final files:

```text
M 83083 mus [1, -1, 1]
gram off-diagonal errors ~5e-12
diagonal common norms = 332332 = M*4
unsigned global norm = 996996
Mobius-signed global norm = 996996
exact reciprocity packet error = 2.22e-15
```

The promoted theorem is algebraic; these finite checks are only diagnostics.

## 5. Final mathematical status

New proved exact result: global common-space frequency disjointness and Parseval identity (RESULT (1057.1)), implying exact sign blindness for every positive common-space Hilbert norm.

New proved obstruction: the known scalar reciprocal fixed-log theorem controls the wrong norm and is polynomially supercritical after physical synthesis.

Open successor: the actual signed physical square-function / super-lcm centered covariance theorem (RESULT (1057.41)).

M2 remains OPEN.  Binary Goldbach remains OPEN.
