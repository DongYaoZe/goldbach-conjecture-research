# G694 TRACE — direct low-excess signed determinant covariance after full prime separation

Date: 2026-08-31
Durable child: `goldbach-g694-260831`
Logical session: `s_36b610a9aeb75cadb8fc2850`

## Protocol and independence

Read `tasks/G694.md` and `00_RESEARCH_PROTOCOL.md` first. Only `outputs/G694` is written. No Lean/lake and no push.

The maintained starting object is hostile-certified Route333, with Routes289/304 and their certified M1 scale/selector ancestry used as needed. Current Wave30 sibling RESULT/TRACE files were not read; in particular `outputs/G683/*` was not opened.

## Read chronology

1. Read Route333 and its hostile duplicate G670 to fix the valuation wording: determinant primes outside the common squarefree gcd `g` are off-modulus, but a common prime can occur to higher valuation in `D`.
2. Read Routes289/304, G631/G641/G623/G563 to recover the exact affine grid, `ARK^2` target, common-u selector, four arithmetic structures, prime-factor size lower bounds, and previously audited theorem-interface failures.
3. Before relying on the Wave29 excess candidate, independently derived a uniform moment for the excess function `h_q` by a positive Dirichlet-convolution Euler product. Only after that derivation was Route334 read as comparison; it agrees with the independent calculation.
4. Read Bettin--Chandee Corollary 1 directly from cached primary TeX and Blomer--Pascadi Theorem 1.1 directly from cached primary text. These are used only for interface comparison, not as positive G694 estimates.
5. Tested character/determinant representations on the fully separated low-excess fibre. This produced the new exact determinant-character flatness lemma: `b1/q1=b2/q2 mod D_*` termwise.

## Independent excess-moment derivation

For squarefree `q` define

`h_q(n)=prod_{p|q,p|n} p^max(v_p(n)-1,0)`.

Fix `0<theta<1`, `w=h_q^theta`, and write `w=1*a`. For `p|q`:

- `a(p)=0`;
- `a(p^2)=p^theta-1`;
- `a(p^k)=(p^theta-1)p^(theta(k-2))`, `k>=3`.

All coefficients are nonnegative, and the local Euler factor of `sum a(d)/d` is `1+O_theta(p^(theta-2))`. The prime sum converges for `theta<1`, uniformly over the subset of primes dividing `q`. Hence

`sum_{n<=X} h_q(n)^theta <<_theta X`

uniformly in squarefree q. Markov gives tail `X H^-theta`. On the critical M1 row/difference count, `H=K^eta` replaces one K-family by `K^(1-eta theta)`, proving `ARK^(2-eta theta)N^o(1)` for high excess.

## Low-excess cofactor

Using hostile-certified

- `(D,rad(q1 q2))=g`;
- `(D,b1 b2)=1`;
- `(N0,q1 q2)=1`;
- `g=(q1,Delta)=(q2,Delta)`;

strip one common modulus copy with g and all additional common p-adic copies with h. The remainder

`D_*=D/(g h)=N0 Delta_*`

is exactly coprime to `q1 q2 b1 b2`. On `h<=K^eta` and low-gcd ancestry, the stripped overlap is `<=K^(eta+o(1))`.

## New determinant-character flatness

Since `D_*|q2 b1-q1 b2` and all four variables are units mod `D_*`,

`b1 inv(q1) = b2 inv(q2) (mod D_*)`.

Thus every Dirichlet character detector of the determinant ratio is termwise one. Additive orthogonality mod D_* is likewise exactly one on the physical support.

Two projections were recorded:

- `Delta_*|Delta`, hence `q2=q1 mod Delta_*` and `b2=b1 mod Delta_*`;
- `N0|D`, and q_i are units mod N0, hence for fixed k the ratio `b_jk/q_j mod N0` is independent of j.

Interpretation: full prime separation is a good gcd hypothesis, but character orthogonality attached after exact determinant selection has no oscillation left to exploit. Any useful character/spectral theorem must act before the determinant is collapsed, retain all four arithmetic structures, and then restore exact equality/common-u without losing the physical signs.

## Determinant-local centering

Route333's local factors depend on determinant primes and are order-one/subpower. Scalar centering `beta^circ=beta-lambda` therefore does not certify zero fibrewise arithmetic main. A future determinant-local major-arc architecture must control both its signed outer main and its remainder; discarding the main after local centering would be circular.

## Primary interfaces

### Bettin--Chandee Corollary 1

Primary file SHA-256: `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`.

Exact determinant theorem has arbitrary coefficients on two variables and smooth derivative-controlled weights on the other two. M1 has four indispensable arithmetic structures plus common-u. D_* coprimality removes gcd complications but does not create two more coefficient slots. No positive attachment.

### Blomer--Pascadi Theorem 1.1

Cached primary text SHA-256: `e0c290269a606476528f78a48886102a6353b35cb7c4dda1ec1bea28efe253df`.

The theorem is a fixed-modulus two-array bilinear Kloosterman-sum bound, with c^-1/32 saving at square-root length. Taking c=D_* does not turn the determinant equality into its kernel; additive detection after selection is identically one. No positive attachment.

The withdrawn/corrected arXiv:2601.00292 route is not used.

## Mathematical endpoint before validation

New proved content:

- uniform high-excess fixed-power component deletion;
- exact fully separated low-excess D_*;
- determinant-character flatness mod D_*;
- dynamic Delta_* same-residue flatness;
- fixed-target N0 ratio flatness.

No fixed `K^-delta` estimate for the complete low-excess signed covariance was obtained. The correct successor is the global four-structure covariance with D_* coprimality and the common-u selector retained. M1 and Goldbach remain open.

## Determinant-local positive divisor expansion

For odd `p|D_*`, full separation gives the exact relative multiplier

`[p/(p-1)]/[1-1/(p-1)^2]=(p-1)/(p-2)=1+1/(p-2)`.

Thus the determinant-dependent odd-prime multiplier expands as a positive divisor sum over `d|rad(D_*)`, with coefficient `prod_{p|d}1/(p-2)`. Because `D_*=N0 Delta_*`, the moving arithmetic only creates positive divisor incidences in `Delta_*`; absolute restoration remains subpower. This strengthens the arithmetic-centering no-go: the local factor can be subtracted/reorganized, but it carries no intrinsic negative fixed K-power. Any useful cancellation still has to occur in the signed outer Möbius/four-structure family.

## Pre-freeze validation checkpoint
- Final checker PASS after determinant-local divisor-expansion addition.
- git diff --check PASS on RESULT/TRACE/checker (line-ending warnings only).
- secret scan clean.
- RESULT placeholder scan clean; mathematical verdict stable: high-excess deleted, low-excess signed covariance open.

## Freeze/scope checkpoint
- RESULT.md frozen read-only.
- RESULT SHA-256: `7ed2d2b303ad3ae6b9f38795e457ec5f4198e1a9fa49f6dcb96b19c8c39f7457`.
- Final owned file set: RESULT.md, RESULT.sha256, TRACE.md, checker.py; no subdirectories.
- Checker PASS; scoped git status only `?? outputs/G694/`; diff-check PASS; secret scan clean.
