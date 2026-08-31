# G667 BLIND PROVISIONAL — principal-centered proportional dispersion and regularization no-go

Date: 2026-08-31
Durable child: `goldbach-g667-260831`
Logical session: `s_b18d9c3d1b46707a4a37d82d`
Status at freeze: **blind provisional / internally proved algebraic no-go; comparison sources not yet read**

## Blindness fence honored before this freeze

Before writing this file I did **not** read `outputs/G656`, Route320, Route328, or syntheses derived from them. The reconstruction starts from hostile-certified Routes291, 301, 314. For normalization/background only, I also read pre-forbidden Routes253, 275, 125, 204 and the earlier candidate Route306. No post-freeze comparison source was used in deriving the statements below.

Goldbach remains OPEN.

## 1. Exact principal-centered character identity

Fix the adversarial even target `N` and one hard prime modulus `n~P`. Keep every physical Möbius/kappa, prescribed-window, smooth, target and root-number sign inside the physical coefficient `alpha_i`, with index

`i=(h,r,p)`

and exact rational slope

`rho_i=h/(rp)`.

For each rational slope define the fibre amplitude

`A_n(rho)=sum_{i: rho_i=rho} alpha_i`.

Route314 gives the exact proportional zero-shift Gram

`G_n = sum_rho |A_n(rho)|^2`.

Let `x_i = h * inverse(rp) mod n` and let

`S_n = sum_i alpha_i = sum_rho A_n(rho)`.

For prime `n`, multiplicative-character orthogonality gives, after removing the principal character and normalizing by `n-1`,

`E_n^cent = (1/(n-1)) sum_{chi != chi0} |sum_i alpha_i chi(x_i)|^2`

`= sum_{i,j: x_i=x_j mod n} alpha_i conjugate(alpha_j) - |S_n|^2/(n-1)`.

By Route253 the congruence condition is exactly

`h1 r2 p2 - h2 r1 p1 = k n`

with bounded `k`. Splitting `k=0` from `k!=0` therefore yields the exact identity

`E_n^cent = G_n + B_n - |S_n|^2/(n-1)`,

where `B_n` is the complete signed nonzero-shift (`k!=0`) incidence form.

Hence the unique literal operation “remove the whole proportional Gram from the centered character energy” is

`D_n := E_n^cent - G_n = B_n - |S_n|^2/(n-1)`.

This is exact and has **zero fixed-log algebraic cost**. It indeed removes every literal diagonal and every nonliteral proportional/swap face at once. But it is not a positive energy.

## 2. Indefiniteness is unavoidable

Already on a single rational-slope fibre with amplitude `A`, there is no nonzero-shift pair, so

`B_n=0`, `S_n=A`,

and therefore

`D_n = -|A|^2/(n-1) < 0`.

Thus `D_n` cannot itself be used as a Cauchy/positive-norm majorant for the physical hard-prime/root-number linear packet. This conclusion does not take absolute values and does not recycle a sign after squaring; it is an exact negative direction of the quadratic form.

More sharply, suppose two distinct rational slopes lie in the same nonzero residue class modulo `n` (equivalently, a genuine `k!=0` incidence). Put amplitudes `A` and `-A` on those two fibres. Their total residue-class amplitude is zero, hence the centered character energy vanishes:

`E_n^cent=0`.

But their proportional Gram is

`G_n=2|A|^2`,

so

`D_n=-2|A|^2`.

This is the exact obstruction behind any coefficient-independent positive regularization smaller than one full Gram.

## 3. Minimal coefficient-independent PSD regularization

Consider

`Q_{lambda,n} := D_n + lambda G_n`.

Because `D_n=E_n^cent-G_n`,

`Q_{lambda,n}=E_n^cent-(1-lambda)G_n`.

For the two-fibre opposite-amplitude vector above,

`Q_{lambda,n}=2(lambda-1)|A|^2`.

Therefore every `lambda<1` fails positivity whenever a nonzero-shift congruence class contains two distinct rational-slope fibres. On the maintained U1 equality problem these nonzero-shift incidences are precisely the live off-zero packet; no starting theorem permits us to delete them coefficientwise.

At `lambda=1`,

`Q_{1,n}=E_n^cent >= 0`

by its character-square definition. Hence, for the current coefficient-independent positive architecture,

`lambda_min = 1`.

So positivity restoration costs **one full copy of the proportional Gram**. The exact whole-Gram subtraction is algebraically free, but the moment it is required to dominate the actual physical linear packet through a positive norm, the entire Gram has to be restored. A smaller regularizer would require a new coefficient-specific theorem proving that the physical hard-prime/root-number functional annihilates every negative direction; no such theorem is present in the blind starting inputs.

## 4. Energy-level cost for prescribed-window residuals

For exactly `J` primes in fixed prescribed positive-power windows, Route291 gives:

- nonzero-shift energy scale
  `B_n-total << P L^{-2J-2+o(1)}`;
- proportional zero-shift support with changed-window set `D` has raw scale
  `P L^{-1-J-|D|+o(1)}`.

The full Gram is therefore dominated by the literal `D=empty` face at the safe scale

`G-total << P L^{-J-1+o(1)}`.

The ideal full-proportional-deleted energy would be

`P L^{-2J-2+o(1)}`.

Restoring the minimal positive regularizer `+G` raises the energy back to

`P L^{-J-1+o(1)}`,

a relative loss of

`L^{J+1+o(1)}`

at energy level. This is not a fixed `L^E` surcharge independent of `J`; it exactly destroys one copy of the prescribed-window/sieve density that the indefinite subtraction appeared to gain.

## 5. Resulting J threshold under the hostile-certified B_eq=6 ledger

Route301 permits the safe energy-level restoration budget

`B_eq=6`.

Thus the physical linear estimate takes a square root and pays `L^{B_eq/2}=L^3`. With the restored Gram scale `P L^{-J-1+o(1)}`, the net logarithmic saving after square root is

`L^{-(J+1)/2+3+o(1)}`.

To beat the target `N/L` with a strict fixed logarithmic margin requires

`(J+1)/2 - 3 > 1`,

i.e.

`J>7`.

Therefore the safe prescribed-window threshold forced by positivity restoration is

`J_min = 8`,

with `J=7` exactly on the `N/L` boundary.

This agrees with the fallback arithmetic visible already in pre-forbidden Route306, but the derivation above was reconstructed directly from Routes291/301/314 before any G656/Route320/Route328 comparison.

## 6. Provisional verdict

1. Exact principal-centered whole-proportional subtraction exists: **PROVED**.
2. Algebraic fixed-log cost of the subtraction itself is zero: **PROVED**.
3. The resulting quadratic dispersion is indefinite: **PROVED**.
4. It cannot serve as a generic positive majorant for the physical hard-prime/root-number packet: **PROVED at the coefficient-independent quadratic-form level**.
5. Minimal coefficient-independent PSD regularizer on a live nonzero-shift congruence class is `+1 * G_n`: **PROVED**.
6. Relative energy-level cost versus the ideal fully deleted packet is `L^{J+1+o(1)}`: **PROVED from the Route291 scales**.
7. With `B_eq=6`, the prescribed-window fallback is `J_min=8`, `J=7` boundary: **PROVED ledger consequence**.
8. A smaller coefficient-specific regularization is not logically impossible, but would require a new exact annihilation/compensation theorem for the physical coefficients. No such input is available in the blind starting routes: **OPEN / no-go for current architecture**.
9. Goldbach conjecture: **OPEN**.
