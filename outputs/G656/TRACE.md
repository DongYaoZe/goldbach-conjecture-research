# G656 TRACE — indefinite U1 proportional-dispersion cancellation

Date: 2026-08-31

## 1. Durable/session setup

- Fresh Local Shell logical session: `s_dd66ebbbd361deed00b4d890`.
- Goal plan: `cc92bd6e9e62455582f1f4977d383781`.
- `lws child-prompt` resolved the exact registered durable child as `goldbach-g656-260831`.
- Bound successfully: `goldbach-g656-260831 session=s_dd66ebbbd361deed00b4d890`.
- Initial `outputs/G656` did not exist.

Task constraints read first from `00_RESEARCH_PROTOCOL.md` and `tasks/G656.md`: fixed adversarial even `N`, no target averaging; preserve physical Möbius/kappa/root-number signs until any explicit positive step; start from hostile-certified Routes291/301; if Route306 is used, independently verify its proportional-Gram identity; only write under `outputs/G656`; preserve `TRACE.md` and self-contained `RESULT.md`; no Lean/lake, no push; freeze `RESULT.md`, write `RESULT.sha256`, scope-validate, secret-scan, durable-complete.

No blindness fence is stated for G656. No Wave28 sibling RESULT/TRACE was used in the mathematics. `BATCH_19_G650_G665_MANIFEST.md` was read only to confirm G656's role.

## 2. Controlling project inputs

Read directly: Route291, Route301, Route253, G617, G645, and candidate Route306. Candidate Route306/G645 was not taken on faith: the key proportional-Gram and centered-energy identities were independently rederived and finite-checked below.

Imported hostile-certified facts:

1. exact equality geometry has bounded shifts and the full zero shift is the proportional ratio geometry;
2. a deterministic residual family with absolute one-count mass `R L^{-delta+o(1)}` gives, for each fixed nonzero bounded shift, `I_{n,k}^{ne0} << P L^{-2-2delta+o(1)}`;
3. for prescribed `J` macroscopic prime windows, `delta=J`, hence nonzero-shift support `P L^{-2J-2+o(1)}`;
4. Route301 supplies conservative energy restoration `B_eq=6` and the conditional threshold `J>3+E_prop/2` if a full proportional operation costs `L^{E_prop}` at energy level.

No new external theorem is imported positively. The new G656 statements use only those project inputs plus elementary character orthogonality, Gauss-sum algebra, and finite-dimensional Hermitian linear algebra, all proved explicitly here.

## 3. Exact rational-slope packet, independently rederived

For fixed hard prime modulus `n~P`, let `x=(h,r,p)` and `rho(x)=h/(rp) in Q^*`. Let `alpha_n(x)` be the exact normalized physical coefficient, including material coefficient, Möbius/kappa sign, one-count selector, smooth/gcd localizers and any normalized phase already present.

Aggregate by exact rational slope:

`A_n(rho)=sum_{x:rho(x)=rho} alpha_n(x)`.

For characters modulo prime `n`, define

`T_n(chi)=sum_rho A_n(rho) chi(rho)`.

Character orthogonality gives

`(1/(n-1)) sum_chi |T_n(chi)|^2`

`= sum_{rho,sigma} A_n(rho) conjugate(A_n(sigma)) 1_{rho=sigma mod n}`.

The exact rational zero shift is `rho=sigma in Q`; therefore the entire proportional Gram is

`G_n = sum_rho |A_n(rho)|^2`.

This independently verifies the core Route306/G645 proportional-Gram identity. It includes every literal diagonal and every nonliteral Route253 proportional face, with no ratio-family triangle and no added logarithm.

## 4. Exact principal-centered indefinite identity

Let `M=n-1` and `chi_0` be principal. Define

`E_n^circ=(1/M) sum_{chi != chi_0}|T_n(chi)|^2`.

Since

`(1/M) sum_{chi != chi_0} chi(u) conjugate(chi(v)) = 1_{u=v mod n}-1/M`,

one obtains

`E_n^circ=(1-1/M)G_n + D_n`,

where

`D_n=sum_{rho != sigma} A_n(rho) conjugate(A_n(sigma))*(1_{rho=sigma mod n}-1/M)`.

Thus

`D_n=E_n^circ-(1-1/(n-1))G_n`.

Let `B_n(t)=sum_{rho=t mod n}A_n(rho)` and `S_n=sum_rho A_n(rho)`. Then equivalently

`D_n=sum_t |B_n(t)|^2-G_n-(|S_n|^2-G_n)/M`.

If

`C_n^{ne0}=sum_{rho != sigma, rho=sigma mod n} A_n(rho) conjugate(A_n(sigma))`

and

`C_all=sum_{rho != sigma} A_n(rho) conjugate(A_n(sigma))`,

then

`D_n=C_n^{ne0}-C_all/M`.

So the exact subtraction preserves precisely the nonzero-shift covariance and subtracts only the uniform principal background. It is a signed dispersion identity, not a positive norm.

## 5. Zero-extra-log bound for the indefinite form

For the prescribed-window residual family, the total absolute physical triple mass at fixed hard prime `n` is

`H * (R L^{-J+o(1)}) * (G/L) = P L^{-J-1+o(1)}`

because `HRG=P`. Hence

`|S_n| << P L^{-J-1+o(1)}`

and therefore

`|C_all|/(n-1) << P L^{-2J-2+o(1)}`

(the additional `G_n/(n-1)` diagonal-scale term is smaller at fixed positive power scale).

Route291 independently gives, after summing the bounded nonzero equality shifts,

`|C_n^{ne0}| << P L^{-2J-2+o(1)}`.

Consequently the exact indefinite dispersion satisfies

`|D_n| << P L^{-2J-2+o(1)}`.

Thus the operation `E_n^circ -> D_n` has **zero additional energy-level fixed-log cost as a signed quadratic identity/estimate**. Formally, if this signed form could be substituted directly into the physical linear estimate, Route301's `B_eq=6` ledger would make prescribed-window `J=4` strict and `J=3` the boundary.

This is a genuine positive result of G656, but it is not yet a Cauchy-compatible theorem.

## 6. Exact root-number transform and single-slope no-go

The physical hard-prime character reconstruction contains the Gauss/root-number weight. For prime `n`, unit `z`, and `M=n-1`, elementary Gauss expansion plus character orthogonality gives exactly

`(1/M) sum_{chi != chi0} tau(conj chi) chi(z) = e_n(z)+1/M`.

Indeed the all-character sum is `M e_n(z)` and the principal Gauss sum equals `-1`.

Therefore the principal-free root-number linear functional on slope amplitudes has coefficient

`b_n(rho)=e_n(z(rho))+1/M`,

with `|b_n(rho)| >= 1-1/M` for every slope. This is slope-dependent; the principal correction changes only the uniform rank-one component.

Now take a packet supported on one exact slope `rho0`. Then there are no off-diagonal slope pairs, so

`D_n=0`,

while the root-number linear packet has magnitude at least `(1-1/M)|A_n(rho0)|`.

Hence there is **no finite logarithmic exponent C** for an inequality of the form

`|L_root(A)|^2 <= L^C |D_n(A)|`

uniformly on coefficient packets, and no uniform principal term can repair it. This is an exact algebraic counterexample, not an asymptotic heuristic.

Thus the zero-cost signed quadratic theorem does not itself make `J=4` actionable.

## 7. PSD regularization and a quantitative architecture lower bound

Consider the kernel of `D_n` on `m` exact slopes that are pairwise incongruent modulo `n`. Its diagonal is zero and every off-diagonal entry equals `-1/M`.

To regularize it by the proportional Gram, write

`K_lambda = D + lambda G`.

Testing the all-ones vector gives

`<K_lambda 1,1> = m lambda - m(m-1)/M`.

Therefore positive semidefiniteness requires

`lambda >= (m-1)/M`.

More importantly for the physical logarithmic scale, the proportional Gram of a prescribed-`J` packet has natural literal-diagonal scale

`G_n << P L^{-J-1+o(1)}`,

whereas the desired signed dispersion scale is

`P L^{-2J-2+o(1)}`.

Keeping the regularizer itself at or below the signed scale forces

`lambda <= L^{-J-1+o(1)}`.

But on a one-slope vector `K_lambda=lambda |A|^2` while the normalized root-number coefficient is unit size. Any Cauchy/dual-norm domination of the root-number linear packet through `K_lambda` therefore costs at least

`lambda^{-1} >= L^{J+1-o(1)}`

at energy level.

This gives the architecture-specific rigorous lower bound

`E_prop >= J+1`

for the route "indefinite subtraction -> add enough positive Gram regularization -> Cauchy", if the regularizer is required not to swamp the desired signed scale. It does not rule out a genuinely different signed linear dispersion theorem.

## 8. Consequence for the prescribed-window threshold

Route301 says a full proportional operation with energy-level cost `L^{E_prop}` requires

`J > 3 + E_prop/2`.

Substituting the Cauchy-compatible lower bound `E_prop >= J+1` yields

`J > 3 + (J+1)/2`, hence `J>7`.

Thus within this regularized-positive architecture the first strict prescribed-window threshold is

`J_min=8`.

For `J=4`, the signed `D_n` scale is `P L^{-10+o(1)}`, but the minimum Cauchy-compatible cost `L^5` returns the effective energy scale to `P L^{-5+o(1)}`; after `B_eq=6` and square root the restored logarithmic exponent is `+1/2`, nowhere near `N/L`.

So G656 does not improve the safe all-positive fallback threshold. It explains why the formal zero-cost `J=4` ledger cannot be realized by simply carrying the indefinite form into Cauchy.

## 9. Diagnostic finite checks

`outputs/G656/checker.py` verifies:

- the exact principal-centered indefinite identity in two equivalent forms;
- the exact nonprincipal Gauss/root-number transform;
- the single-slope counterexample (`D=0`, nonzero root-number linear packet);
- the PSD regularizer lower bound on pairwise incongruent slopes;
- the Route301 threshold arithmetic giving first strict `J=8` under `B_eq=6` for the regularized-positive architecture.

The checker passes. Finite computation is diagnostic only; the identities and inequalities above are proved algebraically.

A first Local Shell attempt to write a larger combined artifact hit transient HTTP 502 transport errors. No partial RESULT was created and no workspace file outside `outputs/G656` was changed. Writing was resumed in smaller chunks.

## 10. Pre-freeze validation

- `RESULT.md` structure markers present.
- `checker.py` PASS: indefinite identity, exact root-number basis no-go, PSD regularizer lower bound, and `J=8` threshold arithmetic.
- Secret scan over `outputs/G656/*`: clean.
- Final verdict before freeze: **PARTIAL POSITIVE + ARCHITECTURE NO-GO**. The signed quadratic dispersion has zero extra log cost, but no finite-log domination of the root-number linear packet by that indefinite form exists; Cauchy-compatible positive regularization has `E_prop >= J+1`, restoring first strict threshold `J=8` under hostile-certified `B_eq=6`.
- Goldbach remains OPEN.

## 11. Final freeze / scope audit

- Frozen `RESULT.md` SHA-256: `063f38d0f47fe9827224055675f7f4ba24ccc1135036d751887d1d4490412b86`.
- `RESULT.md` read-only attribute verified after rehash.
- `RESULT.sha256` matches the frozen digest.
- Exact owned file set: `RESULT.md`, `RESULT.sha256`, `TRACE.md`, `checker.py`.
- Scoped git status contains only those four untracked `outputs/G656` files.
- Final secret scan: clean.
- No Lean/lake; no push.

## 12. Durable completion reconciliation

A first `child-complete` replay used the verbose ref `sha256:<hash>:outputs/G656/RESULT.md` and LWS reported that the child was already completed with a different ref. Read-only inspection of the actual durable registry (`C:\Users\Administrator\AppData\Local\LocalShellWebSupervisor\registry.sqlite3`, resolved by LWS itself) showed:

- task status: `completed`;
- bound LSM session: this G656 session;
- stored completion ref: bare frozen digest `063f38d0f47fe9827224055675f7f4ba24ccc1135036d751887d1d4490412b86`.

Thus there was no artifact/hash conflict; only completion-ref string formatting differed. Replaying `child-complete` with the exact stored bare digest succeeded idempotently and returned durable status `completed`, protocol revision `1`, legacy state `COMPLETED`.
