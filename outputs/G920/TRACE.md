# G920 TRACE — Stage-B major-arc main-functional compatibility audit

Date: 2026-09-01
Durable child: `goldbach-g920-260901`
Logical session: `s_7eb2befab1f8d7783e76e16b`
Task packet SHA-256: `96d521291da1bfc37546058561b5566e08e6841d35dad912d60c6ea8abcaf893`
Protocol SHA-256: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`

## 1. Objective and scope

G920 addresses only the Stage-B main-functional compatibility criterion left by G814 after G861 discharged the moving hard-`n` coefficient-interface blocker. The question is whether the exact separated Stage-B packet used by the G724/G752 major/minor theorem has a major-arc singular series / singular integral whose principal term reconstructs the already-fixed Route342/G671 physical main, including all density, conditioning, sign and root-number chronology.

The target integer `N` is fixed, even and adversarial throughout. No target averaging is used. No Lean/lake command is run. No push is performed. All G920 files are written only under `outputs/G920`.

## 2. Frozen/local inputs read

The following files were read and independently hashed during this run:

- `outputs/G562/RESULT.md`: `eb0855136ad881c54c71aa38f0ae4196523d912f14328a26c37e96c38496dfee`
- `outputs/G583/RESULT.md`: `6c99d57d7eeb1eb3a689a5eb508e13ea616acd435f92117d6c034875c983de1b`
- `outputs/G603/RESULT.md`: `be2f902e0fb0f679a983375b9b856cdf2f73c3e13c788ff52b1b60439ab43044`
- `outputs/G635/RESULT.md`: `ce31e12307500c74de6a9a9efec3d9e9ff699711b186b336a9abebeb2673a621`
- `outputs/G671/RESULT.md`: `d5b99e33021fb619e1bd0d9c734793fbccf8ee471cc3afb2e74d548ed3600aaa`
- `synthesis/PARENT_ROUTE_342_hostile_certified_U1_affine_arithmetic_centering.md`: `a7c16bce35d6d4105d7a165fc2a2b7a4a879748606b9ccce4d67625a2a6ea30d`
- `outputs/G720/RESULT.md`: `ef1308095a32a1b2b6a8fa9cad88e1d7b40ce2a25137410e8d84e10275494248`
- `outputs/G724/RESULT.md`: `60a4365c6053b3e00e0acfcfecb803a2e1da6f929a7214a7024fc228c189e728`
- `outputs/G752/RESULT.md`: `6fcc04bfbb6cde1f702ceb64d1f1e988125306ee74b9403135ea5e547201795b`
- `outputs/G776/RESULT.md`: `13124926d45d12829deaa27641eb6cccc7d74237bf2d97366ff72d5576d827d9`
- `outputs/G812/RESULT.md`: `212cad329ef7a529462796d0ea0f8406f3fc5563702fc0c6fa08b2fd3aba414b`
- `outputs/G814/RESULT.md`: `7c1e8419c993d7dc83414b101f52ce86a6390102e08ed99116bbcec33c467e11`
- `outputs/G861/RESULT.md`: `7382e5f6385fd0d8adf5991937fb38c17434aae2d1404c94728c9e2251b1a8f0`

The primary/current source status already checked in the G812/G861 ancestry for H. A. Helfgott's major/minor arc papers was also re-audited at the start of the G920 run; the current arXiv records remain the v4 versions used there and no corrected/withdrawn replacement was found. G920 uses them only for the standard smooth von-Mangoldt major/minor class and does not broaden their scope.

## 3. First potential mismatch found

The first audit pass compared G671's physical affine main

`V_Psi = integral Psi(t)/(log L1(t) log L2(t)) dt`

with the G724 theorem-facing circle packet, whose three prime Fourier coordinates are written with `Lambda(p_1)`, `Lambda(p_2)`, and `Lambda(n)`.

This exposed the correct normalization question: if the separated tensor factors are inserted naively without inverse short-prime logarithms, the major singular integral is a von-Mangoldt-weighted affine volume, not the G671 prime-counting volume. The issue is not a new analytic obstruction; it is a required explicit normalization that earlier prose left implicit.

## 4. Exact short-prime normalization repair

On a fixed strict cell define the theorem-facing short-prime factors by dividing the physical side amplitudes by the prime logarithm:

`u_tilde(A,p) = u_phys(A,p)/log p`,
`v_tilde(B,p) = v_phys(B,p)/log p`.

For a prime `p`, `Lambda(p)=log p`, hence

`Lambda(p) u_tilde(A,p) = u_phys(A,p)`

and similarly on the second side. This is termwise exact on the prime support. Proper prime powers may be retained in the von-Mangoldt source sums and then removed as a power-small error; the diagnostic ledger records the available fixed-power margin.

Crucially, no analogous `1/log n` factor is inserted on the hard prime. G635/G720/G861 certify that the physical equality hard-`n` family itself reassembles to the genuine `Lambda(n)` coordinate plus a fixed-power-negligible Type-I remainder. Dividing by `log n` would therefore change the physical packet and is illegal.

The `1/log p_i` factors are smooth on a compact prime cell and are absorbed by the same finite-order Abel/smooth tensor class. Their normalized derivatives cost only fixed powers of `log N` and do not create a new polynomial projective loss.

## 5. Local Euler-factor audit

For one separated ternary component the incidence is

`A p_1 - B p_2 = c n`.

At an unconditioned odd prime `ell`, with the physical gcd hypotheses, at most one of `A,B,c` is divisible by `ell`. Counting nonzero residue triples modulo `ell` satisfying the congruence and normalizing by the independent prime densities gives:

- generic `ell` not dividing `ABC`: `ell(ell-2)/(ell-1)^2`;
- `ell` dividing exactly one of `A,B,c`: `ell/(ell-1)`;
- the admissible parity factor: `2`.

These are exactly the local factors of the G671/Route316 affine binary singular series

`2 C_2 prod_{ell|ABC, ell>2} (ell-1)/(ell-2)`.

If an odd prime is already conditioned by Route342 (including the hard prime `n` itself), that local factor is removed on both sides. Thus the ternary major series after the identical conditioning set `E_omega` is exactly `S_{E,omega}`. No extra local factor survives from treating `n` as the third prime variable.

The finite exact local-factor checker `outputs/G920/check_g920.py` returned PASS.

## 6. Singular-integral audit

For fixed `A,B,n,c`, impose the real shell

`A x - B y = c n`.

Parameterize the physical affine line by

`x=L_1(t)=u+Bt`, `y=L_2(t)=v+At`.

The delta/singular-integral Jacobian from integrating in `(x,y)` is exactly the standard affine-line measure compatible with this parametrization. After the short-prime normalization above, the principal continuous integrand is

`Psi(t)/(log L_1(t) log L_2(t))`,

with all physical material, one-count, gcd, localizer and legally reassembled reciprocal/root-number factors retained in `Psi`. Hence the fixed-`n` singular integral is exactly the G671 physical `V_{Psi_omega}` (or its conditioned `V_{E,omega}` form), up to the already-certified tensor truncation error.

This is the explicit main-functional bridge required by G814. Integer-shell equality alone is not used to infer it; equality of the real-shell amplitude plus the exact prime-density normalization is proved directly.

## 7. Reassembling the hard-prime family

G671 writes its arithmetic/Stage-B main as a sum over oriented cells `omega`, and each `omega` includes the hard prime through `C_omega=(k/e)n_omega`. The G724 separated theorem instead keeps the long hard-prime sum together to obtain minor-arc cancellation.

The major-side comparison is therefore performed in this order:

1. use the standard smooth `Lambda(n)` major expansion on the long prime;
2. retain the identical `n`-dependent conditioned local factors and smooth/local weights;
3. use the same Abel/Stieltjes decomposition that produced the source-legal `Lambda(n)` coordinate;
4. reassemble the resulting `n`-integral/sum into the discrete physical `n`-indexed family of G671 cells.

Because the hard variable is already physically `Lambda(n)`, this transfer introduces no missing or extra `log n`. The Type-I and proper-prime-power parts are fixed-power smaller than the Stage-B error target. Smooth prime number theorem / q=1 major transfer gives arbitrary fixed-log precision on the positive-power hard-prime interval, uniformly for the finite/polylog tensor family.

Thus the complete separated major contribution is

`C_M = sum_omega W_omega S_{E,omega} V_{E,omega} + O_A(P^2 (log N)^(-A))`

at the intermediate Lambda-weighted aggregate scale, for every fixed requested `A`, before the already-frozen outer restoration factors are charged exactly once.

## 8. Sign / root-number chronology audit

No cancellation is taken from signs in G920. The physical residual pair has `mu(r_1)mu(r_2)=+1` only after the Gram pair is formed. The normalized root-number/Gauss phase is retained until the exact linear reassembly where it becomes the physical reciprocal phase; after the same-character quadratic Gram it may cancel with its conjugate and is never reused. The `1<->2` involution is Hermitian, not an odd cancellation. G920 changes none of this chronology.

The main-functional repair is multiplicative only by the positive smooth factors `1/log p_i`; it does not touch the physical Möbius, kappa or root-number ledger.

## 9. Diagnostic

`outputs/G920/check_g920.py` was written as a finite diagnostic, not as a proof. It verifies exact local-factor counts for several small odd primes and checks the prime-power size ledger. Running it produced:

```
local-factor exact checks: 32
generic odd factor = l(l-2)/(l-1)^2
one coefficient divisible factor = l/(l-1)
parity factor on admissible cell = 2
short-prime prime-power L2 error gains G^{-1/4}
G920 diagnostic checks: PASS
```

The output is stored in `outputs/G920/check_g920.txt`.

## 10. Mathematical conclusion

No substantive main-functional mismatch was found. The prior Stage-B closure prose needed an explicit normalization/bridge:

- divide each short-prime physical tensor factor by its prime logarithm before pairing it with the source `Lambda(p_i)` sum;
- do not divide the hard-prime coordinate by `log n`;
- use the exact conditioned ternary local-factor computation to identify the Route342/G671 singular series;
- parameterize the real affine shell to recover the G671 weighted affine volume;
- then reassemble the hard-prime `Lambda(n)` family by the same Abel/Stieltjes/PNT major transfer.

With this repair the G814 main-functional criterion is satisfied for the exact separated Stage-B packet inherited after G861. Stage B's main-functional interface therefore passes this audit. Stage A, whole U1 equality and binary Goldbach remain open.

## 11. Completion log

Final validation completed on 2026-09-01:

- `python outputs/G920/check_g920.py`: **PASS**;
- `git diff --check -- outputs/G920`: **PASS / no output**;
- `git status --short -- outputs/G920`: only the new `outputs/G920/` tree is present for this child;
- secret scan over `outputs/G920/**/*`: **0 findings**;
- final `RESULT.md` SHA-256: `427a7fcd6956684890487717f6c809999a0dc368e9356a5c7e8cf2f64b0a8682`;
- `outputs/G920/RESULT.sha256` written with that digest;
- `RESULT.md` frozen Windows read-only successfully.

Supervisor completion then succeeded:

- `goldbach-g920-260901` durable task status: **completed**;
- completion ref: `sha256:427a7fcd6956684890487717f6c809999a0dc368e9356a5c7e8cf2f64b0a8682`;
- legacy task state: `COMPLETED`.

G920 is fully finalized.
