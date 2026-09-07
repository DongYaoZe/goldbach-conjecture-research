# G1015 TRACE

Date: 2026-09-01
Durable child: `goldbach-g1015-260901`
Logical session: `s_8aa087b9371b5f2648b4d688`

## Scope and protocol

Task: strict-blind M1 high-shell duplicate retry. Fixed adversarial sufficiently large even `N`; no target averaging. No Lean/lake. No push. Writes restricted to `outputs/G1015`.

The strict-blind fence required that before a provisional freeze I not read G842, G891, G892, G955, Route415/424/425 or derivatives and not use broad repository search. That fence was obeyed.

## Chronology

1. Started a new durable Local Shell logical session in Goal mode and bound `goldbach-g1015-260901` to session `s_8aa087b9371b5f2648b4d688`.
2. Direct-opened only `tasks/G1015.md` and `00_RESEARCH_PROTOCOL.md`.
3. Direct-opened only the allowed pre-G842 project results `outputs/G736/RESULT.md`, `outputs/G787/RESULT.md`, `outputs/G710/RESULT.md`, plus their matching task packets. No broad grep/search was run.
4. Blind analysis first explored a multiplicative Fourier/primitive-character interpretation of each favorable reciprocal phase. On the prime-conductor face it proved exact formulas showing that the nonprincipal primitive character shell is pointwise full-size and is near-isometric on mean-zero coefficient vectors. This refuted a *separable character-shell L2 shortcut*, but did not yet discover the intended nonseparable primitive-frequency trace.
5. Created and ran `CHECKER.py`. Output:

```text
ALL G1015 EXACT DIAGNOSTIC CHECKS PASSED
multiplicative_expansion_checks 876
primitive_relative_trace_checks 876
mean_zero_energy_checks 6
tensor_factorization_checks 81
```

6. Wrote the independent blind conclusion to `BLIND_FREEZE.md`, hashed it as

`ea431894901c740dc08879a8fba992efdbe60715baeb991b78ef9c377a66252b`,

and set that file read-only before any descendant comparison.
7. Only after that freeze, direct-opened `outputs/G842/RESULT.md`, `outputs/G891/RESULT.md`, `outputs/G892/RESULT.md`, and `outputs/G955/RESULT.md` for comparison. No broad search was used.
8. The post-freeze comparison exposed the missing nonseparable move: on the favorable-coprime G736 sector, the *dual Poisson integer itself* is primitive modulo `C=c1*c2`; the two reciprocal phases collapse by CRT to one additive character `e_C(nu rho)`. Möbius inversion of `(nu,C)=1` plus one-dimensional Poisson gives a divisor-shell trace with a pointwise `1/d` high-shell factor. This is a different mechanism from the prime multiplicative-character shell analyzed in the blind freeze.
9. Post-freeze audit re-derived the exact algebra and created `CHECKER_RELATIVE_TRACE.py`. Output:

```text
ALL G1015 RELATIVE-TRACE CHECKS PASSED
primitive_frequency_checks 2000
crt_phase_checks 2000
primitive_bijection_checks 2000
gaussian_poisson_shell_checks 126
max_gaussian_error 1.425e-14
```

10. Post-freeze correction: G787's `nu=0` warning is not applicable on the favorable-coprime sector. There `(nu,C)=1`, so `nu=0` is impossible for `C>1`. The true identity obstruction appears on the geometric side as the low divisor shell, especially `d=1` / its coherently reassembled small-rational descendants.

## Blind mathematical derivation

For an odd prime `p`, units `A,x mod p`, and

`f_{A,p}(x)=e_p(A x^{-1})`,

multiplicative Fourier inversion gives

`f_{A,p}(x)=(p-1)^(-1) sum_chi tau_p(chi) conjugate(chi(A)) chi(x)`.

The principal Gauss coefficient is `-1`; every nonprincipal character modulo a prime is primitive and has Gauss magnitude `sqrt(p)`. Therefore the full primitive/nonprincipal shell is

`H_{A,p}(x)=f_{A,p}(x)+1/(p-1)`,

so it is not pointwise power-small.

For units `u,v`, the normalized primitive character relative trace is

`R_p(u,v)=1` if `u=v mod p`, and `-1/(p-2)` otherwise.

Thus its off-diagonal entry is small, but the actual Gauss-weighted Gram kernel satisfies, for coefficients `a_u`,

`Q_p(a)=p/(p-1)^2 * ((p-1) sum |a_u|^2 - |sum a_u|^2)`.

On the mean-zero subspace,

`Q_p(a)=p/(p-1) sum |a_u|^2`.

So this particular primitive character shell is a near-isometry on centered directions. For coprime prime moduli the construction tensor-factorizes. This is an exact guardrail against a separable character-shell/L2 proof of the missing M1 power.

## Post-freeze audit of the intended primitive-frequency high shell

Starting again from G736's allowed exact favorable kernel, let

`C=c1*c2`,

`nu=h1*q1*c2-h2*q2*c1+m*C`,

and assume `(q1*c2,c1)=(q2*c1,c2)=1` with primitive circle numerators `h_i`.

Then `(c1,c2)=1`. Modulo `c1`,

`nu == h1*q1*c2`,

which is a unit; similarly modulo `c2`. Hence

`(nu,C)=1`.

Define `rho mod C` by

`rho == X1*q1^{-1} (mod c1)`,

`rho == X2*q2^{-1} (mod c2)`,

where `X_i=a0*b_i-N0`. CRT gives the exact phase collapse

`e_{c1}(nu X1 (q1 c2)^(-1)) e_{c2}(nu X2 (q2 c1)^(-1)) = e_C(nu rho)`.

The congruences also give an exact bijection between primitive `(h1 mod c1,h2 mod c2)` plus `m in Z` and integers `nu` with `(nu,C)=1`.

Therefore the complete favorable common-quotient Poisson packet has the exact one-frequency form

`T_C(rho)=R sum_{(nu,C)=1} W_hat(R nu/C) e_C(nu rho)`.

Open the coprimality condition:

`1_{(nu,C)=1}=sum_{d|(nu,C)} mu(d)`.

A one-dimensional Poisson transform gives

`T_C(rho)=sum_{d|C} mu(d) (C/d) sum_{r == rho (mod C/d)} W(r/R)`.

Equivalently,

`T_C(rho)=C sum_{d|C} mu(d)/d sum_k W((rho-kC/d)/R)`

up to the harmless sign convention for `k`.

For a compact fixed-complexity `R`-scale cell, the shell `d` has at most `O(1+Rd/C)` material translates, so its absolute size is

`O(C/d+R)`.

Hence, for `D>=1`,

`|T_{d>D}(rho)| << N^{o(1)}(C/D+R)`.

On strict M1 favorable scales

`c1,c2~Q`, `C~Q^2`, `R~Q K^{o(1)}`,

choosing `D=K^eta` with fixed sufficiently small `eta>0` gives

`|T_{d>K^eta}(rho)| << C K^{-eta+o(1)}`.

Crucially this pointwise trace gain is obtained before any positive norm or absolute-value estimate is applied to

`mu(q1) mu(q2) beta_K^circ(b1) conjugate(beta_K^circ(b2))`.

Thus the high divisor shell has a legal fixed-power component bound of the form

`<< A R K^(2-eta+o(1))`

under the inherited G736 normalization.

This post-freeze audit agrees with G842 and G955. It also agrees with G891/G892 that the low shell remains the hard object; the identity/small-rational orbit need not be pointwise power-small.

## Status of independence

The *procedural* strict-blind fence passed: no forbidden material was seen before `BLIND_FREEZE.md` was hashed and made read-only.

The *mathematical* blind duplicate did **not** independently discover the intended nonseparable primitive-frequency transform. It analyzed a different, separable multiplicative-character high shell. Therefore G1015 cannot honestly be counted as an independent positive duplicate certification of G842/G955, even though the theorem was verified algebraically after the freeze.

## External sources

No new external theorem is used positively. The new algebra uses only finite character orthogonality, CRT, elementary Möbius inversion, and one-dimensional Poisson summation, all derived explicitly. No current/primary literature claim is needed.

## Final status

- strict-blind procedural fence: PASS;
- independent discovery of intended high-divisor-shell theorem: FAIL / not certified;
- post-freeze algebraic audit of intended theorem: PASS;
- high divisor shells on favorable-coprime sector: fixed-power component deletion confirmed;
- low divisor/small-rational four-structure core: OPEN;
- non-favorable circle sectors: OPEN;
- M1: OPEN;
- Goldbach: OPEN.
