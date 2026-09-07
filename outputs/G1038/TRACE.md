# G1038 TRACE

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g1038-260901`  
Logical session: `s_0fa059725d90c3904cf5e90b`

## Scope and protocol

Task: prove a fixed-log cancellation for the complete bounded-`c/e` resonance vector using G976's finite principal-resonance basis, exact Hermitian symmetries, determinant arithmetic, or target congruences; if that fails, prove the sharpest finite-dimensional obstruction and state the weakest sufficient successor theorem.

Hard constraints obeyed:

- one fixed sufficiently large adversarial even target `N`;
- no target averaging;
- exact physical one-count chronology preserved;
- no reuse of Mobius/kappa/root-number signs after the G917 positivity/reassembly stage;
- no Lean/lake;
- no push;
- writes only under `outputs/G1038`;
- no external theorem used positively.

The task is not marked STRICT BLIND. No sibling RESULT/TRACE was used. Only the explicit parent theorem input G976 and the literal interface source G917 were used positively.

## Source gate

Read directly:

1. `tasks/G1038.md`  
   SHA-256: `07bced7f4619b61bec45f6795d04d9ca916434d7e741d959a06bce12e5d48989`

2. `00_RESEARCH_PROTOCOL.md`  
   SHA-256: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`

3. `outputs/G976/RESULT.md`  
   SHA-256 as read: `ee12242f4e99da5096673b89a164338aba649719a5fe11f8f445ed9abe4341f8`

4. `outputs/G917/RESULT.md`  
   SHA-256 as read: `4e52a483670fe19f71d3daf0fd205dff35663a9dae828f9ff742f834ecd2c6d5`

For wave context only, `tasks/G1036.md` and `tasks/G1037.md` were read; no mathematical claim from their outputs was read or used.

No external paper, web source, or literature theorem is imported in G1038, so there is no primary-source correction/withdrawal audit to perform.

## Durable session binding

Started a new Local Shell logical session in Goal mode:

- session id: `s_0fa059725d90c3904cf5e90b`

Bound it to the LWS durable child id:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g1038-260901 --session-id s_0fa059725d90c3904cf5e90b
```

Binding returned successfully:

```text
goldbach-g1038-260901 session=s_0fa059725d90c3904cf5e90b
```

## Mathematical exploration chronology

### Step 1 — freeze the exact G976 theorem input

G976 gives the finite moment vector

`M_d = sum_{(e,c), d|c} X_{e,c}`

and exact A0 functional

`A0 = (alpha_E-1) M_1 + alpha_E sum_{d>1} M_d/d`.

It also gives `X_{e,-c}=conj(X_{e,c})`, hence every `M_d` is real.

Immediate observation: the complete local-density arithmetic has already been compressed to `O(1)` principal modes. Any further gain from finite algebra must therefore be an exact annihilation or an `N`-dependent degeneration of the finite coefficient matrix.

### Step 2 — inspect the literal G917 shell before attempting symmetry cancellation

G917 supplies:

- `e=(h_1,h_2)`, `h_i=e a_i`, `(a_1,a_2)=1`;
- `k=ec`;
- exact shell `a_2 q_1-a_1 q_2=cn`;
- exact phase `exp(-2 pi i N k/(q_1 q_2))`;
- exact Hermitian copy swap `c -> -c`, conjugation;
- no surviving Mobius, kappa, or root-number sign.

This immediately kills several candidate algebraic mechanisms.

### Step 3 — Hermitian attempt

Define for `c>0`

`Z_{e,c}=2 Re X_{e,c}`.

Then exactly

`A0=sum_{c>0,e} kappa_E(c) Z_{e,c}`.

The copy swap kills the imaginary anti-Hermitian direction only. It does not place a minus sign on the real direction. Therefore the A0 coefficient vector is invariant under the exact symmetry instead of orthogonal to it.

Conclusion: Hermitian symmetry alone gives a real reduction, not a saving.

### Step 4 — e-divisor / k-factorization attempt

Since `k=ec`, organize the vector into fixed bounded `k` blocks and divisors `e|k`.

Two exact observations:

1. the phase depends on `k`, not on the factorization `k=e c`;
2. after dividing the determinant incidence by `e`, the shell equation contains `c` but no `e`.

There is no surviving `mu(e)` or other alternating divisor factor. Hence the divisor identity `sum_{e|k}mu(e)=0` cannot legally be used.

Conclusion: the finite `e|k` divisor lattice is an index set, not an exact sign mechanism.

### Step 5 — determinant-congruence attempt

From

`a_2 q_1-a_1 q_2=cn`

reduce modulo `n`:

`a_2 q_1 = a_1 q_2 (mod n)`.

The bounded quotient `c` disappears. Thus the natural mod-`n` determinant congruence cannot distinguish quotient fibres and cannot generate a `c`-character.

Reducing modulo `q_1` or `q_2` keeps `c`, but the modulus is a large state-dependent physical variable and the bounded `c` set is not a complete residue system. No exact character orthogonality exists.

Also, `c=(a_2q_1-a_1q_2)/n` is uniquely determined by each physical state. Different `c` fibres are disjoint determinant levels, so no pointwise sum over multiple quotient labels exists on one state.

Conclusion: determinant arithmetic supplies exact support but no forced alternating relation among fibres.

### Step 6 — target-congruence / reciprocal-phase attempt

The target appears explicitly as

`phi_{N,k}=e(-N k/(q_1 q_2))`.

For fixed `k`, this is independent of `e*c` factorization. Under `k -> -k` it conjugates, reproducing the already-used Hermitian symmetry. The denominator varies over the shell, so this is not a character on the finite bounded quotient/divisor index set. There is no target average.

Target-conditioned low-prime projectors are already encoded in the cell `E` and in the even real coefficient `A_E(c)-1`; G976's exact local divisor formula shows no hidden odd character there.

Conclusion: no exact fixed-target congruence annihilation is present in the frozen interface.

### Step 7 — identify the minimal visible finite vector

Define the positive-orientation radical-fibre mass

`Y_r = sum_{c>0,e, rad_E(c)=r} 2 Re X_{e,c}`.

Then exactly

`M_d = sum_{r: d|r} Y_r`.

This is an upper zeta transform on the finite divisor-closed squarefree poset `D_N`.

Mobius inversion gives

`Y_r = sum_{m: r|m} mu(m/r) M_m`.

Because the cell bounds all quotient radicals, both matrices have fixed `O(1)` dimension with entries `0,1` and `0,+/-1`. Hence the change of coordinates has a condition number depending only on the fixed cell, not on `N`.

Important correction during drafting: the full `(e,c)` vector does **not** invert from `Y`; aggregation has an A0-invisible kernel. Only the A0-visible radical quotient is invertibly represented by `M_d`. RESULT.md was corrected to state this precisely.

### Step 8 — expose the nonzero coefficient direction

In the radical basis,

`A0=sum_r kappa_E(r)Y_r`,

where

`kappa_E(r)=alpha_E sum_{d|r}1/d - 1`.

In the flat parity-included normalization,

`kappa_E(r)=pi^2/4 prod_{p|r}(1+1/p)-1>0`.

Thus the coefficient vector is a nonzero vector in the real Hermitian fixed subspace. Exact symmetry reduction does not remove it.

### Step 9 — formal algebraic witness

To show the finite identities alone do not imply a logarithmic saving, choose one realized positive orbit and set a formal Hermitian vector supported only on that orbit. Then `M_d=T` exactly for divisors of its radical and `A0=kappa_E(c_0)T`.

This is explicitly labeled a logical countermodel to algebra-only deductions, not a claim that the physical G917 vector can be arbitrarily prescribed.

Conclusion: the currently known exact finite-dimensional identities leave a full A0-visible real direction.

### Step 10 — weakest successor theorem

The exact remaining theorem is one physical projection estimate

`|<kappa_E,Y(N)>| << Q_0 P L^{-4-delta}`

for the literal physical G917 vector. This is equivalent to G976.R/G917.A0 and strictly weaker than fibrewise estimates.

No proof of that analytic estimate was found.

## Diagnostic

Created `check_g1038.py` using only standard-library `fractions.Fraction`. It checks:

- finite upper zeta transform / Mobius inversion on a nontrivial divisor-closed test family;
- equality of the radical-basis A0 formula and the G976 moment formula;
- a one-orbit formal Hermitian witness leaving a nonzero A0 direction.

Preserved output in `check_g1038.txt`:

```text
PASS finite divisor zeta/Mobius inversion
PASS radical-basis A0 equals G976 moment-basis A0
PASS one-orbit Hermitian/divisor witness leaves nonzero A0 direction
G1038 FINITE RESONANCE ALGEBRA DIAGNOSTICS PASS
```

The diagnostic is finite algebra only and is not evidence for an asymptotic Goldbach theorem.

## Final status

Main new exact result:

- the G976 principal divisor moments are an explicit finite zeta transform of the minimal real radical-fibre vector, with exact finite Mobius inverse;
- all known bounded-`c/e` Hermitian/determinant/target algebra leaves the A0 coefficient direction nonzero;
- therefore no fixed negative power of `log N` follows from those exact finite-dimensional operations alone.

Remaining open theorem:

- a signed fixed-target estimate for the literal physical resonance projection, or a structurally earlier pre-Cauchy mechanism.

`A0 OPEN; U1 OPEN; Goldbach OPEN.`
