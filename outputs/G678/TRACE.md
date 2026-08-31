# G678 TRACE — determinant-prime separation in the final M1 signed covariance

Date: 2026-08-31
Durable child: `goldbach-g678-260831`
Logical session: `s_1fce0f33c6cab5ddd5a48a11`

## Scope and protocol

Task: `tasks/G678.md`. Fixed adversarial even target `N` throughout. Only `outputs/G678` is writable. No Lean/lake. No push. The target is any fixed `K^{-delta}` gain on the full signed final M1 covariance, while retaining exterior `mu(q1)mu(q2)`, both true centered semiprime coefficients, and the exact common-u/common-k one-count selector. Pointwise fibre bounds are stronger than required.

## Inputs read directly

Project protocol and task:
- `00_RESEARCH_PROTOCOL.md` SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G678.md` SHA-256 `c8effe66e281f89d5ae0659fea5a3ce2433613e8410992a8e3a9755ee36f157d`.

Hostile-certified M1 inputs:
- Route289 `PARENT_ROUTE_289_hostile_certified_M1_large_separation_cross_unit_cleanup.md`, SHA-256 `683f001cf79be543ff2f04912c63247ab7587741451c252f67404718f71ea7e0`.
- Route304 `PARENT_ROUTE_304_hostile_certified_M1_common_k_determinant_selector.md`, SHA-256 `259ae83e07899314348ece0758307275c51669242186b0e4c7f0b03a61bf80c8`.
- Route254 hostile-certified factor-size/nonunit cleanup, SHA-256 `44161d08db262093e39bdc27fbdd59910abf0903a92fa84e224977eb3447e6c4`.
- G563 RESULT SHA-256 `584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36` for exact pre-gcd M1 coordinates, true semiprime coefficient, centering and scale.
- G641 RESULT SHA-256 `7acf10d1549dcf4644e5a775cd2c72dd40841138831fca9128907ecbeb352506` for an independently certified common-u projector and spectral-interface guardrail.

Candidate anatomy independently checked rather than blindly imported:
- Route323 SHA-256 `777772372cf1796b8bc797be6a48e41ee9c1207d11b44b046656f15c6288b175`.
- G662 RESULT SHA-256 `87c6640101bd66a72f2cf08bedb1e993a8ba0e3e1b5d351f9c05d6d050dfffc9` and TRACE SHA-256 `7c34eee2a9be1091bdc0c3962016386e996164df95351904d8beb752535aa39b`.
- After independently finding a valuation issue in one sentence of G662, read blind hostile duplicate G670 RESULT SHA-256 `41b196e257db21be32c00fab559075dfb9f136b4d581722dd38b0272c0a95be8`, which confirms the same repair.

Primary sources read directly for theorem-interface tests:
- Bettin--Chandee, *Trilinear forms with Kloosterman fractions*, cached primary TeX `outputs/G55/bettin_chandee_primary.tex`, SHA-256 `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`; Theorem 1 and determinant Corollary 1 checked directly.
- Dong--Robles--Zeindler, *Bilinear forms with Kloosterman fractions and applications*, cached arXiv source extracted to `outputs/G678/sources/drz2601/arxiv_v1.tex`, SHA-256 `834aad0a3ebcb220ed506ac4b3d34fd8227e7b24836770e547df22afb7e0e82e`; definition and main bilinear theorems checked directly.
- Blomer--Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, cached primary `literature/blomer_pascadi_2607.24311/main.tex`, SHA-256 `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`; balanced-length bilinear Kloosterman theorem checked directly.

No positive estimate below is imported from these primary sources unless its exact hypotheses are explicitly matched.

## Certified live geometry reconstructed

On a fixed hostile-certified determinant-gcd fibre,

`q_j=q0+a0*j`, `B_j=B0+c0*j`, `b_{j,k}=B_j+q_j*k`, with `a0*B0-q0*c0=N0`.

For two live rows `j1,j2`, put

`Delta=j2-j1`, `q_i=q_{j_i}`, `b_i=b_{j_i,k}`, `g=(q1,q2)`.

Then exactly

`D=q2*b1-q1*b2=N0*Delta`.

Route289 permits the final live core to impose: `|Delta|=K^{1-o(1)}`, squarefree physical `q_i` on Möbius support, low shared gcd/high lcm, own unit, cross unit, no shared physical semiprime prime, and true centered one-count semiprime structures. Route304 gives the complete determinant fibre

`b1=B1+(q1/g)u`, `b2=B2+(q2/g)u`,

with the physical common-k line exactly one residue `u=u_* (mod g)` (canonical coordinates `u=gk`). The normalized projector is `g^{-1} sum_{s mod g} e_g(s(u-u_*))`.

The maintained mean-square scale is `A R K^2 N^{o(1)}`. For the pre-gcd coordinates, G563 gives `~AR` outer `(a,c,k)` states and `K^2` row pairs, so an absolute deletion of a row-pair subfamily of relative density `K^{-delta}` is sufficient.

## Independent gcd anatomy verification and repair

From own unit,

`D = q2*b1-q1*b2` gives `(D,q1)=(q2,q1)=g` and symmetrically `(D,q2)=g`.

Since `q1,q2` are squarefree,

`(D,rad(q1*q2))=g`.

From no shared physical semiprime prime and own unit, if a prime divided both `D` and `b1`, then the determinant equation would force it into `b2`; contradiction. Hence `(D,b1*b2)=1`.

Important valuation repair: `(D,rad(q1*q2))=g` does NOT imply `(D/g,q1q2)=1`. A common prime `p|g` may satisfy `p^2|D`; after division by the squarefree `g`, `p` can remain. The safe prime-separation statement is only that determinant primes outside `g` are off both moduli, equivalently `(rad(D)/g,q1q2)=1`. This was derived independently before reading G670; G670 later confirmed exactly this hostile wording repair.

## New G678 excess-common-prime factor

Because the primitive affine state has `(a0,q1)=1` and `q2-q1=a0*Delta`,

`g=(q1,q2)=(q1,Delta)`.

Also `(N0,q1q2)=1`, so for `p|g`, `v_p(D)=v_p(Delta)`.

For squarefree `q=q1`, define the excess q-primary factor of Delta

`h_q(Delta) := product_{p|q, p|Delta} p^{max(v_p(Delta)-1,0)}`.

Equivalently, if `r_q(Delta)` is the largest divisor of `Delta` supported on primes of `q`, then

`r_q(Delta)=g*h_q(Delta)`.

The complete common-modulus-primary part of `D` is therefore `g*h_q(Delta)` (up to sign), and the separated determinant cofactor

`D_* := D/(g*h_q(Delta))`

satisfies exactly

`(D_*,q1*q2)=1` and, since `(D,b1*b2)=1`, also `(D_*,q1*q2*b1*b2)=1`.

This is the correct full separation object; `D/g` is not.

## New moment/tail lemma for the excess factor

Fix `0<theta<1`. For squarefree q define `f_q(n)=h_q(n)^theta`. It is multiplicative in the q-supported valuations with local values

`f_p(p^v)=1` for `v=0,1`, and `p^{theta(v-1)}` for `v>=2`.

For nonnegative arithmetic functions of this divisor-indicator type,

`f_q(n)=sum_{d|n} a_q(d)`

with multiplicative `a_q` and local increments

`a_q(p)=0`, `a_q(p^v)=p^{theta(v-1)}-p^{theta(v-2)}` for `v>=2`.

Hence for X>=1,

`sum_{n<=X} h_q(n)^theta <= X * sum_d a_q(d)/d`

and the Euler product is bounded uniformly in squarefree q because

`sum_{v>=2} a_q(p^v)/p^v <= C_theta p^{-2+theta}`,

while `sum_p p^{-2+theta}<infinity`. Therefore

`sum_{n<=X} h_q(n)^theta <<_theta X`

uniformly in q. Markov gives

`#{n<=X: h_q(n)>H} <<_theta X H^{-theta}`.

The same bound holds on any interval of length O(X), in particular on the physical Delta range `|Delta|<=K` after a harmless factor 2.

For each fixed live row j1, q1 is fixed and there are `<< K H^{-theta}` possible row differences with `h_{q1}(Delta)>H`. Summing j1 gives `<<K^2 H^{-theta}` bad row pairs. Since the exact physical k remains outside this row-pair count and every one-count centered semiprime coefficient is `N^{o(1)}` pointwise, the complete high-h component contributes

`<< A R K^2 H^{-theta} N^{o(1)}`

by absolute value, with no sign reuse. Taking `H=K^eta` for fixed eta>0 gives a genuine component deletion `K^{-eta theta}`.

On the complementary hard component `h<=K^eta`, the full determinant/modulus-overlap factor is

`g*h <= K^{eta+o(1)}`

because Route289 has `g=K^{o(1)}` at fixed-power resolution. After stripping this small overlap, `D_*` is strictly coprime to `q1q2b1b2`.

This is currently the principal new positive reduction of G678; it does not by itself estimate the remaining signed covariance.

## Primary-source theorem-interface tests after repaired separation

### Bettin--Chandee determinant corollary

Corollary 1 treats a determinant equation `m1*n2-m2*n1=Delta` with two arbitrary coefficient sequences (`alpha_{n1}`, `beta_{n2}`) and two smooth derivative-controlled weights (`f(m1)`, `g(m2)`). In M1, all four determinant variables carry indispensable arithmetic structure: exterior `mu(q1)mu(q2)` and the two true centered semiprime coefficients, with an additional common-u selector. Coprimality of the separated determinant cofactor removes potential gcd losses but does not create two missing arbitrary coefficient slots. Any Cauchy step that turns two arithmetic slots into norms erases exactly the signed covariance the task requires. No direct application found.

### Dong--Robles--Zeindler 2026

The checked theorem bounds the two-sequence bilinear Kloosterman-fraction form `sum alpha_m beta_n e(a mbar/(b n))`, with arbitrary alpha,beta and an improved balanced saving. It is a stronger two-array Kloosterman-fraction theorem, not a four-arithmetic-weight determinant theorem. No exact transformation of the selected M1 determinant fibre to this two-sequence form preserves both exterior Möbius signs, both centered semiprime coefficients and the common-u selector. The new strict coprimality of D_* is insufficient by itself.

### Blomer--Pascadi 2026

The checked theorem is for a fixed modulus c and two arbitrary arrays in `sum alpha_m beta_n S(a m,n;c)`, with a `c^{-1/32+o(1)}` saving at square-root length. Taking the separated determinant cofactor as c does not transform the exact determinant equality into this fixed-modulus Kloosterman-sum form. Additive-character detection of the determinant equality modulo c instead gives product phases and still leaves exact equality/Archimedean support plus the common-u selector. No source-legal direct application found.

## Singular-series centering diagnostic

For a fixed live pair and primes `p` not dividing `q1q2`, the exact Route323/G670 local factor can be written

`sigma_p = 1 + c_p(D)/(p-1)^2`,

where `c_p(D)=p-1` if `p|D` and `-1` otherwise. Primes dividing `q1q2` have normalized factor 1. Therefore the convergent local-support product has the exact Ramanujan expansion

`S(D;q1q2)=sum_{r squarefree,(r,q1q2)=1} c_r(D)/phi(r)^2`.

This remains only a local-support/sieve diagnostic, not an asserted asymptotic for the true centered semiprime covariance.

It nevertheless gives a sharp centering guardrail. For a fixed prime p not forced into the slope moduli, the determinant-collision condition `p|D=N0*Delta` is a residue condition on the row difference. If `(p,N0)=1`, it is `j2=j1 (mod p)`. Consequently, for any real/complex row coefficients a_j, the p-collision pair sum

`sum_{j1,j2: j2=j1 (p)} a_{j1} conjugate(a_{j2})`

is exactly `sum_{r mod p} |sum_{j=r (p)} a_j|^2 >=0`. Equivalently it is a positive Fourier/Ramanujan energy. Thus the exterior Möbius signs do not automatically cancel a putative singular-series arithmetic main; after grouping by a fixed determinant prime they can be squared into a positive residue-class Gram energy. If `p|N0`, the collision factor is constant across Delta and the corresponding outer main is again a square of a signed row sum.

Therefore an ideal Hardy--Littlewood/semiprime covariance asymptotic followed only by scalar `beta=lambda+beta^circ` centering would still need explicit arithmetic singular-series compensation before one can seek a power-saving fluctuation estimate. This is a theorem-design/no-go statement, not a claimed main term for the true M1 covariance.

## Current conclusion before final writeup

New proved component reduction: high excess common-prime valuation `h>K^eta` is fixed-power sparse and deletable by absolute value. On the remaining component, all determinant/modulus overlap is confined to `K^{eta+o(1)}` and the stripped determinant cofactor is genuinely coprime to both moduli and physical semiprimes.

This repaired separation improves the structural theorem target but does not make any checked Bettin--Chandee, Dong--Robles--Zeindler or Blomer--Pascadi theorem directly attach. Local singular-series modes also show why exterior Möbius signs cannot simply be assumed to center the arithmetic main. The full signed outer covariance remains open pending a theorem that simultaneously performs arithmetic (determinant-local) centering and gains a fixed K power without destroying the exterior signs or the common-u selector.

Goldbach remains OPEN.

## Finite diagnostic checkpoint

`determinant_separation_check.py` final diagnostic run:
- explicit `D/g` valuation counterexample: PASS;
- repaired cofactor `D_*`: PASS on 395,237 small affine cases;
- theta=1/2 excess-factor sample over 159 squarefree q: maximum empirical mean 1.693792 and maximum `(tail density)*H^{1/2}` 0.380659;
- truncated local-product/Ramanujan Euler expansion: 12/12 PASS.

These are diagnostics only; the infinite tail lemma is proved by the nonnegative divisor-increment Euler-product argument above.

Goldbach remains OPEN.

## Freeze checkpoint

Final `RESULT.md` SHA-256: `54976b7e58c124baf65da0c4bb326d084aebfbeec4d75a7fb3c2040ea1157022`. Sidecar `RESULT.sha256` written. Final checker, `git diff --check`, scope check, and secret scan passed before read-only freeze. `RESULT.md` will not be modified after this checkpoint.
