# G778 TRACE

Date: 2026-09-01  
Durable child: `goldbach-g778-260901`  
Logical session: `s_ca7dda5aca3b72c579bc8066`

## T0 — scope / protocol

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G778.md` before substantive work.

Hard constraints applied:

- fixed adversarial even Goldbach target ancestry throughout;
- no target averaging used as a proof step;
- no Lean/lake;
- no push;
- project writes restricted to `outputs/G778`;
- physical Möbius/kappa/root-number/one-count data not replaced by absolute values before the first legal positive norm;
- finite computations classified as diagnostics only;
- Goldbach remains OPEN absent a complete proof and independent hostile audit.

The shared `audit/ACTIVITY.jsonl` was not edited because the child packet's stricter write-scope rule allows project writes only under `outputs/G778`; this `TRACE.md` is the child-local substantive trace.

## T1 — durable session and plan

Started Local Shell durable logical session:

- session `s_ca7dda5aca3b72c579bc8066`
- label `goldbach-g778-260901`

Started Goal-mode plan with steps inspect/research/artifacts/verify/complete.

Bound the LWS durable child record from `D:\Documents\tools\localshell-web-supervisor` via

`python -m lws child-bind-session goldbach-g778-260901 --session-id s_ca7dda5aca3b72c579bc8066`

No browser-child spawning was needed.

## T2 — frozen predecessor validation

Read G723 task/result/hash.

- `outputs/G723/RESULT.md` actual SHA-256: `a23dbaefd5950b696369fda18eb0b5249877d0a4eed8a3d7369c4027fb44e111`
- frozen hash file contained the same value.

Therefore G723 is treated as frozen/hash-validated evidence, not provisional sibling evidence.

Read G707 task/result/hash.

- `outputs/G707/RESULT.md` actual SHA-256: `5b4610dd40d2212c42acdeef7484939498996f1ad74e983f6867c5ca8769b045`
- frozen hash file contained the same value (uppercase spelling only).

Therefore G707 is likewise frozen/hash-validated evidence.

Read hostile-certified Route342:

- `synthesis/PARENT_ROUTE_342_hostile_certified_U1_affine_arithmetic_centering.md`
- SHA-256 `a7c16bce35d6d4105d7a165fc2a2b7a4a879748606b9ccce4d67625a2a6ea30d`.

Also inspected the relevant physical-weight / theorem-interface section of frozen G704 as comparison. No G704 claim is needed as a new proof input beyond the already explicit protocol rule that erased signs cannot later be reused.

## T3 — inherited binding geometry

From frozen G723:

- both slope families are retained jointly in `u=Ap1-Bp2`;
- after the second physical copy, the energy opens to
  `Ap1-Bp2=A'p1'-B'p2'`;
- two DFI deltas have top/root conductor `Q=P^(1/2+o(1))`, hence `Q^2=P`;
- nonzero determinant gives a true reciprocal/Kloosterman phase whose transverse frequency is `u'-u`;
- zero determinant forces the same rational arc and removes that transverse mode;
- the binding sector is therefore the centered same-arc endpoint variance, not the nonzero Kloosterman sector.

From frozen G707:

- one-sided positive `(A,p)` dispersion is exactly diagonal;
- after fixing slopes, circle Cauchy opens the sparse shift relation
  `p1-p1'=Bt`, `p2-p2'=At`, with `|t|<<G^2/P`;
- the Cauchy exponent ledger is exactly power-critical.

These facts make an early positive large-sieve reorganization unsuitable for G778.

## T4 — exact centering placement

Route342 gives, before positivity,

`R_SS^E = sum_omega W_omega (I_omega - S_{E,omega} V_{E,omega})`.

Define the centered cell value

`X_omega = I_omega - S_{E,omega} V_{E,omega}`.

After splitting finitely many bounded `c`/conditioning states so that the hard-prime coordinate is unambiguous, group by the actual physical hard prime:

`E_n = sum_{omega:n(omega)=n} W_omega X_omega`.

Then exactly

`R_SS^E = sum_n E_n`.

This regrouping is the key sign-preserving step: every physical sign/phase remains inside `E_n`.

## T5 — centered fibre covariance normal form

Write

`R_n = sum_{omega:n(omega)=n} W_omega I_omega`,

`M_n = sum_{omega:n(omega)=n} W_omega S_{E,omega}V_{E,omega}`.

Then

`E_n=R_n-M_n`.

Only now take the first positive hard-prime norm. The exact quadratic object is

`sum_n |R_n-M_n|^2`

and it expands as

`sum |R|^2 - 2 Re sum R conjugate(M) + sum |M|^2`.

This is strictly more informative than G723's schematic raw same-arc `sum|R|^2`: the mixed term is the covariance produced by exact arithmetic centering. If it is discarded through

`|R-M|^2 <= 2|R|^2+2|M|^2`,

the argument has voluntarily thrown away the only cancellation that the centering can provide and returns to the endpoint positive wall.

This algebra is exact and does not invoke a distribution hypothesis.

## T6 — opening the raw term

On a fixed bounded `c` state, write each physical two-slope tuple as `xi` with

`u_xi = A p1-B p2`,

and absorb all physical coefficients in `z_xi`.

Then

`R_n = sum_{xi:u_xi=cn} z_xi`.

Opening `sum_n |R_n|^2` gives the ordered collision sum over

`u_xi=u_xi'`,

i.e.

`Ap1-Bp2=A'p1'-B'p2'`.

Thus G778 does not replace G723 geometry; it identifies the exact centered completion of it.

## T7 — physical sign audit

G707's explicit prime-residual coefficient contains

`mu(r1)mu(r2)`.

On literal prime residuals this product is `+1`, so no Möbius cancellation is credited there.

The G778 packet also asks to preserve kappa/root-number layers whenever present in the refined physical coefficient. G778 therefore leaves every such factor inside `W_omega` through the formation of `R_n-M_n`. No kappa cancellation is assumed. Root-number phases are not reused after conjugate pairing / positivity. One-count is not enlarged away before the covariance is formed.

Conclusion: the last legal place where physical signs can pay after choosing a common hard-prime fibre is the mixed covariance inside `|R_n-M_n|^2`.

## T8 — relative-trace structural check

G723's zero-determinant same-arc branch has transverse reciprocal frequency `u'-u=0`.

Therefore the specific cross-arc Kloosterman oscillation found by G723 cannot be reclaimed by merely applying Kuznetsov/PBK after the same-arc collapse. This is an algebraic statement about that mode, not an impossibility theorem for every new trace formula.

A successful relative-trace route would have to expose a different signed orbit/correlation before the common same-arc object is made positive, or directly evaluate the centered identity-orbit covariance.

## T9 — primary source audit: Conrey--Iwaniec--Soundararajan

Primary source read directly on arXiv:

B. Conrey, H. Iwaniec, K. Soundararajan, *Asymptotic Large Sieve*, arXiv:1105.1176.

Relevant source facts inspected:

- the paper contrasts ordinary LSI/duality with a direct bilinear treatment because duality discards special coefficient structure;
- the asymptotic-large-sieve method intentionally avoids letting positivity govern from the beginning;
- its structured coefficient application uses L-function coefficients convolved with a mollifier and succeeds for degree `g<=3`;
- the main asymptotic interfaces require sequence length strictly below `Q^2` by a fixed power margin (`N<=Q^(2-epsilon)` / `Q^(2-delta)` forms);
- the conductor-switching stage has the diagnostic restriction of shape `N << Q^2 C^-2`.

G778 substitution:

`N=P=Q^2`.

Then `N << Q^2 C^-2` leaves no asymptotically growing `C`. In particular a polylogarithmic `C` worsens the condition by a polylog factor rather than yielding a fixed-log saving.

Also no proof was found that the exact U1 moving two-slope physical coefficient belongs to the CIS degree<=3+mollifier coefficient class.

Classification: strong design analogy and primary-source **no-attachment** certificate; no CIS theorem is used positively to estimate G778.

## T10 — current 2026 relative-trace scope audit

Inspected current official publication information for:

Y. Hu, I. Petrow, M. P. Young, *A generalized PGL(2) Petersson/Bruggeman--Kuznetsov formula for analytic applications*, Forum Math. Sigma 14 (2026), e27, DOI 10.1017/fms.2026.10176.

The paper develops an adelic relative-trace/PBK framework with specified local components and, as a first application, proves an optimal large-sieve inequality for automorphic representation families satisfying its hypotheses.

No statement inspected gives the arithmetic U1 theorem

`sum_n |R_n-M_n|^2 <= natural_scale * L^-delta`

for moving polynomial slopes and the exact physical prime packet. Also, an optimal positive inequality at the transition does not itself give a relative logarithmic improvement over the centered natural scale.

Classification: current framework comparison, not a positive attachment.

## T11 — current signed-moment comparison

Inspected primary arXiv/current publication information for:

T. Parry, *Primes in arithmetic progressions on average I*, arXiv:2406.06450; Bull. London Math. Soc. 58 (2026), e70387.

Its signed third moment of prime-progressions errors exhibits power-saving cancellation when the modulus parameter is close to the prime-counting scale.

This demonstrates that preserving signs before a positive moment can genuinely matter, but it is not G778:

- third moment, not centered second moment;
- large-Q-near-x regime, not `Q^2=x`;
- substantial modulus/residue averaging, unlike fixed adversarial Goldbach ancestry and the exact two-slope physical fibre.

Classification: conceptual comparison only.

## T12 — heuristic centered-size diagnostic

Explicitly heuristic:

G723 family count gives one-side mass about `P/L^2`; two-slope mass is about `P^2/L^4` spread over `P` values. Random uniform occupancy would have mean fibre size about `P/L^4`.

Then the raw squared mean scale would be about `P^3/L^8`, while a Poisson-like centered variance would be about `P^2/L^4`.

This shows why centering could in principle create far more room than the single required logarithm. It is not an arithmetic theorem and is not used as a proof step.

## T13 — finite diagnostics

Created `checker.py` and ran it with Python.

It checks only finite algebraic identities:

1. grouped same-arc energy equals the ordered collision sum;
2. exact centered covariance expansion;
3. fixed coprime slopes imply the G707 `t` parametrization on sampled prime tuples;
4. at `N=Q^2`, the model endpoint inequality `N<=Q^2/C^2` fails for every sampled `C>1`.

Output preserved in `checker.txt`:

`G778 exact finite diagnostics: PASS`

These are diagnostics only.

## T14 — final theorem target

The sharpened successor is:

For the exact Route342-centered physical U1 packet, prove a fixed `L^-delta` gain for

`sum_n | sum_{omega:n(omega)=n} W_omega (I_omega-S_{E,omega}V_{E,omega}) |^2`

at the exact root transition `Q^2=P`.

Equivalent stronger possibilities:

- pre-positivity signed relative trace evaluating the mixed covariance;
- a literal endpoint asymptotic large sieve for the physical two-slope sequence including secondary near-diagonal terms;
- fixed-slope sub-square-root centered prime-pair energy over the actual sparse/dilated shift set.

No audited source in G778 supplies this theorem.

## T15 — verdict

**SHARPENED NEGATIVE / NEW CENTERED-COVARIANCE NORMAL FORM + ALS ENDPOINT CERTIFICATE.**

New proved structural content:

- same-arc centering can be legally kept inside each hard-prime fibre before the first positive norm;
- the exact positive object is `sum|R-M|^2`, whose mixed covariance is lost by the usual raw large-sieve majorant;
- opening the raw term recovers G723 exactly;
- the vanished G723 cross-arc reciprocal mode cannot be re-used after the same-arc collapse.

Source-scope conclusions:

- CIS is the closest direct/no-early-positivity large-sieve model but its conductor-switch mechanism has no growing-parameter room at literal `N=Q^2`, and its coefficient class is not the U1 packet;
- current generalized PBK gives powerful optimal spectral large-sieve machinery but no centered arithmetic covariance theorem of the required type;
- current signed prime-error moments show sign cancellation can be real, but only in a nonmatching moment/range/averaging geometry.

Open:

- fixed `L^-delta` centered same-arc covariance;
- U1 equality Stage B;
- Goldbach.

**Goldbach remains OPEN.**
