# G655 TRACE 鈥?target-sieved M枚bius BV by finite-prime removal / target-prime splitting

Date: 2026-08-31
Durable child: `goldbach-g655-260831`
Logical session: `s_f590fe1bd71324b254e4cbd3`

## 0. Protocol and scope

Read directly:

- `tasks/G655.md`, SHA-256 `935fd6e3f524eccc26da7891982c8d118a4a77560be13f59a4e04c740527b6d1`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- hostile-certified Route287, SHA-256 `dccb9b6be0a7a388bc705dc5f7a994d015877acdf9842264e341b52304e6aab5`;
- hostile source audit G619, SHA-256 `3d4ac2fff7a1a21e1fdbac6501ee77a0703079526ca140e4e468207510d5ac67`.

G655 is not blind. G644 was read only as a comparison after the G655 small/large target-prime split and the direct bare-M枚bius transfer obstruction were reconstructed. G644 RESULT SHA-256 is `cb41b14c42060e5d262c3ac4b9760bbd047541cde021c97c7e67a06babf3cdfa`.

No Lean/lake. No push. All task writes are under `outputs/G655`.

## 1. Primary sources inspected

### Murty--Vatwani

Primary PDF locally inspected:

- M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111--123;
- local PDF SHA-256 `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`.

The locally extracted primary text was checked at Proposition 3. It states the maximal-endpoint bare-M枚bius BV theorem

`sum_{q <= x^(1/2)/log^B x} max_a max_{y<=x} |sum_{n<=y,n=a(q)} mu(n)| <<_A x/log^A x`.

This theorem is used positively only for the finite-polylog convolution truncation.

### Siebert--Wolke

Original scan pages 329--331 inspected visually.

- p.329 SHA `98170d251ca3643030c88246e0b4dd236540a67fdf3c0130dee3dd1d21179473`;
- p.330 SHA `95094d9b03240301f9b617821639775b5e0724995d9879a9a982add24b68a7a4`;
- p.331 SHA `d12aba158129484df5e0e6054a8c2d07b197cb6eb440f05fd99312b073eeb888`.

Printed p.329 gives Satz 1a for `f_m(n)=f(n)1_(n,m)=1` under the explicit sparsity condition `nu(m)<=A_1 log log x`. Printed p.330 shows the target Euler factor `G_m^(2)` and bounds it crudely by `d(m) << log^{C_7} x`; this is exactly where arbitrary polynomial-size target support is not automatically uniform.

### Prime-density comparison for the adversarial tail

Directly inspected Pierre Dusart, *Estimates of Some Functions Over Primes without R.H.*, arXiv:1002.0442. Only its standard explicit `pi(x)`/Chebyshev-function bounds are used to justify that a fixed proportional interval `[u/2,u]` contains `gg u/log u` primes and that the product of all such primes has logarithm `O(u)` for large `u`. This is used only for the architecture-level tail obstruction.

## 2. Exact large-target-prime deletion

Put

`L=log x`, `T=L^Bt`, `|c|<=x^K`.

Split the radical target into

`c = c_small * c_large`

with primes of `c_small` at most `T` and primes of `c_large` above `T`.

On the physical reduced-modulus family `(q,c)=1`, compare

`f_c(n)=mu(n)1_(n,c)=1`

with

`f_small(n)=mu(n)1_(n,c_small)=1`.

Pointwise,

`|f_c(n)-f_small(n)| <= sum_{p|c_large} 1_{p|n}`.

Because `p` is coprime to every physical `q`, for one progression and one endpoint

`#{n<=z: n=a mod q, p|n} <= z/(pq)+1`.

Therefore

`sum_{q<=Q,(q,c)=1} max_a max_z |S_c-S_small|`

is at most

`x(log(2Q)+O(1)) sum_{p|c_large} 1/p + Q omega(c_large)`.

Polynomial target size gives

`omega(c_large) log T <= log|c| <= K L`

and hence

`sum_{p|c_large}1/p <= omega(c_large)/T <= K L/(T log T)`.

Thus

`large-prime error <<_K x L^2/(T log T) + Q L/log T`.

For `T=L^(A+4)` and `Q<=x^(1/2)` this is `O_{A,K}(x L^(-A-1))` for sufficiently large x. No M枚bius cancellation is used.

Conclusion: primes of the adversarial target above a sufficiently high fixed log power are not the hard part of target-sieved BV.

## 3. Exact finite Euler operator for the remaining target

For any integer `C`, define

`h_C(d)=1` iff every prime divisor of d divides C.

Dirichlet Euler factors give exactly

`f_C = mu * h_C`.

For `(q,C)=1`, every `h_C`-supported d is invertible mod q, so the raw progression identity is

`S_C(z;q,a) = sum_{d<=z} h_C(d) S_mu(z/d; q, a d^{-1})`.

This exact identity was finite-checked in 513 progression cases after a 1992-case coefficientwise convolution check.

The complete reciprocal Euler mass has an elementary fixed-log bound. If the distinct target primes are `p_1<...<p_r`, then `p_j>=j+1`, hence

`prod_{p|C}(1-1/p)^(-1) <= prod_{j<=r}(1-1/(j+1))^(-1)=r+1`.

Since `r<=log|C|/log2=O_K(L)`, one has

`sum_d h_C(d)/d <= O_K(L)`.

No divisor-count `tau(C)` is used.

## 4. What bare M枚bius BV transfers unconditionally

Fix a truncation

`D=L^J`

with J fixed. Define the truncated Euler operator by restricting the exact d-sum to `d<=D`.

Let Murty--Vatwani Proposition 3 at desired internal accuracy R use modulus exponent `B_mu(R)`. Choose the physical modulus exponent `B_0` with

`B_0 >= B_mu(R) + J/2 + 2`.

Then for every `d<=D`, the same physical range

`q<=x^(1/2)L^(-B_0)`

lies inside the bare-M枚bius BV range at the shorter scale `x/d`, since `log(x/d)~L` and the root loses only `d^(1/2)<=L^(J/2)`.

After swapping the positive d-sum with the q-sum and using endpoint maxima,

`truncated target-sieved BV <= x L^(-R) sum_{d<=D}h_C(d)/d <<_K x L^(-R+1)`.

Thus taking `R=A+3` gives arbitrary requested `xL^-A` control of every fixed-polylog d-truncation. Smooth weights of fixed polylog total variation follow from the endpoint maximum by Abel summation after requesting the corresponding extra fixed logs.

Classification: literature-dependent only through the directly inspected bare-M枚bius Proposition 3; all target-family bookkeeping is proved here.

## 5. Why the positive Euler tail cannot be paid absolutely

The remaining tail is

`sum_{d>D} h_C(d)/d`.

A fixed-polylog cutoff cannot make this `L^-A` uniformly in polynomial targets.

Fix J and a small constant `kappa>0` depending only on the allowed polynomial exponent K. Let C be the product of all primes in

`[kappa L/2, kappa L]`.

Standard explicit prime-counting/Chebyshev bounds give

`M := #{p in [kappa L/2,kappa L]} >>_kappa L/log L`

and

`log C = O(kappa L)`, so kappa can be chosen such that `C<=x^K`.

Every product d of J+1 distinct primes from this interval satisfies, for large L,

`d > (kappa L/2)^(J+1) > L^J=D`.

Each such d has `h_C(d)=1`. Therefore just these terms contribute

`sum_{d>D} h_C(d)/d >= binom(M,J+1)(kappa L)^(-(J+1))`

and hence

`>>_{J,K} (log L)^(-(J+1))`.

Since `L=log x`, this is an iterated-log tail `(log log x)^(-(J+1))`, which is larger than `L^-A` for every fixed A once x is sufficiently large.

Therefore:

> Any proof architecture which (i) expands `f_C=mu*h_C`, (ii) applies bare-M枚bius root-minus-log BV only termwise to `d<=L^J` for fixed J, and (iii) treats the positive d-tail absolutely, cannot prove arbitrary-log target-uniform BV.

This is an architecture no-go, not a no-go for target-sieved BV itself.

## 6. Direct Siebert--Wolke small-prime adaptation audit

One might hope that after deleting `p>T`, the remaining finite Euler product can simply be inserted into the original Siebert--Wolke proof with only its reciprocal mass at sigma=1.

The primary scan shows why that argument is incomplete. On p.330 the exact target factor is

`G_m^(2)(s,chi)=prod_{p|m,p>p0}(1+f(p)chi(p)p^-s+f(p^2)chi(p^2)p^-2s+...)^-1`.

For the Möbius specialization, principal character, `(q,C)=1`, and real sigma, this is exactly (apart from finitely many fixed tiny primes)

`prod_{p|C}(1-p^-sigma)^-1`.

The relevant Lemma 1 region reaches sigma close to 1/2. For the same adversarial target with `asymp L/log L` primes of size `asymp L`, its logarithm at sigma=1/2+o(1) is at least

`gg (L/log L) L^(-1/2) = sqrt(L)/log L`.

So the naive replacement of `d(m)` by the sigma=1 reciprocal mass is invalid: at the half-plane edge the actual finite Euler factor can be at least

`exp(c sqrt(L)/log L)`,

which exceeds every fixed power of L. The printed theorem avoids this via its explicit `nu(m)=O(loglog x)` hypothesis.

This does not prove that a more delicate M枚bius-specific adaptation is impossible; it isolates the exact analytic place where new cancellation or a different uniform multiplicative-function theorem is required.

## 7. Relation to G644

Only after the independent split/no-go above was established, G644 was read as a comparison.

G644's positive candidate theorem uses Granville--Shao Theorem 2.1, a theorem designed to be uniform for a multiplicative function depending on the current scale. That method avoids termwise expansion of the full positive Euler tail and therefore is not contradicted by the G655 no-go.

G655 does not re-promote G644. Its contribution is different:

1. it proves that all target primes above `L^(A+4)` are elementary arbitrary-log negligible in the full BV family;
2. it proves bare-M枚bius BV transfers to every fixed-polylog finite Euler truncation with only fixed log cost;
3. it proves the remaining obstruction already exists for target primes concentrated near `log x` and is exactly the non-absolutely-treated positive Euler tail / half-plane Euler perturbation.

Thus the requested `finite-prime removal + bare Mobius BV` architecture does not independently close the theorem, but the failure is sharply localized.

## 8. Checker

`outputs/G655/checker.py` reports:

- exact `f_c=mu*h_c`: PASS, 1992 cases;
- exact AP convolution for `(q,c)=1`: PASS, 513 cases;
- finite large-target-prime union inequality: PASS;
- reciprocal Euler mass `<=omega(c)+1`: PASS;
- fixed-log threshold/root-range exponent ledger: PASS;
- finite medium-prime positive-tail diagnostic: PASS.

Finite checks are diagnostic only.

## 9. Final classification

- large target primes `p>L^(A+4)`: **PROVED arbitrary-log negligible component**;
- exact finite Euler/convolution transfer: **PROVED**;
- fixed-polylog truncated target-sieved BV: **PROVED / literature-dependent on bare M枚bius BV**;
- absolute restoration of the remaining Euler tail: **REFUTED as an arbitrary-log strategy**;
- literal removal of the SW `nu(m)` restriction by bounding only reciprocal mass: **NOT JUSTIFIED / explicit half-plane obstruction**;
- full target-sieved M枚bius BV by the G655 architecture: **OPEN**;
- G644 Granville--Shao route: **comparison only; separate candidate positive theorem**;
- Route287 whole H4: **OPEN**;
- Goldbach: **OPEN**.


## 10. Freeze / final validation

`RESULT.md` was frozen read-only after the final hostile wording repair.

- frozen RESULT SHA-256: `ae9987b772f1bac704c15bc5f3aea9a764c0dc4e8af29b1b6564d0facc806635`;
- `RESULT.sha256` written with the same hash;
- post-freeze checker: all G655 checks PASS;
- UTF-8 replacement characters: 0 before freeze;
- secret scan on `outputs/G655/**`: no findings;
- owned file count at validation: 4;
- path/reparse violations: 0;
- scoped `git diff --check -- outputs/G655`: no diagnostics;
- scoped Git status contains only the four task-owned untracked files;
- no Lean/lake and no push.

The final mathematical classification is unchanged by validation: large target primes are arbitrary-log negligible; fixed-polylog Euler truncations transfer to bare Möbius BV; the positive logarithmic-prime Euler tail cannot be restored absolutely at fixed depth; the direct Siebert--Wolke sparsity removal encounters a genuine principal-character half-plane Euler-factor growth witness; the full G655 architecture remains open. Goldbach remains OPEN.
