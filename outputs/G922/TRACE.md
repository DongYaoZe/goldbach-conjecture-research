# G922 TRACE - unsplit A0+A1+Stage-B constant-gauge cancellation

Date: 2026-09-01
Durable child: `goldbach-g922-260901`
Logical session: `s_d28ca6e52f3b8860089dc02f`

## T0 - protocol and assignment

Read `tasks/G922.md` and `00_RESEARCH_PROTOCOL.md` first.

Task objective: keep G820's constant gauge, combine exact A0, centered A1 and Stage B before final positivity, and search for an algebraic/local-density cancellation stronger than bounding A0 separately.

Hard guardrails retained:

- one fixed adversarial sufficiently large even `N`;
- no target averaging used positively;
- all physical material, one-count, gcd, target and sign chronology kept before positivity;
- no Möbius/kappa/root-number sign reused after positivity;
- unfinished sibling results not silently promoted;
- no Lean/lake, no push;
- writes only under `outputs/G922`;
- Goldbach remains open absent a complete independently audited proof.

Started logical session `s_d28ca6e52f3b8860089dc02f`, created Goal plan `164f060493074870909a861ce9ec9996`, and bound durable child `goldbach-g922-260901` to the session.

## T1 - starting algebra from G820/G725

Read frozen/hash-valid G820 and G725.

For each fixed bounded nonzero quotient `c`, retained the exact notation

`A0_c = (A_E(c)-1) X_c`,

`A1_c = sum W (S_E-A_E(c)) V_E`,

`B_c = sum W (I-S_E V_E)`,

`U_c = sum W (I-V_E)`.

The exact identity is

`U_c=A0_c+A1_c+B_c`.

G725 had already shown general centering-gauge invariance. The first question was therefore whether G922 could find a *non-tautological* cancellation specific to the constant projection rather than merely undoing the inserted singular-series model.

## T2 - refresh of Stage-B audit status

Read frozen G812/G813/G814 and later frozen G861/G863.

Status chronology:

- G812 independently claimed the physical Stage-B attachment closes.
- G813 hostile audit rejected promotion because the broad exact `w_n` family had not been shown to lie in a source-legal projective class.
- G814 independently showed arbitrary integer-on-shell extensions do not preserve major/minor pieces or the singular-integral main; any successful extension must satisfy shell equality, theorem admissibility, and physical-main compatibility.
- G861 later discharged the moving-discrete-family type blocker at coefficient level: one-count and exact support/gcd/target selectors are generically `n`-independent, the only literal discontinuous hard-`n` target mask is a singleton, and the remaining hard-prime coordinate is `Lambda(n)` times controlled smooth/BV data.
- G863 proved a source-legal prime-indexed BV minor-arc theorem but, at its own dependency gate, did not verify the complete physical variation norm.

At the G922 final dependency gate, `outputs/G920/RESULT.md` and `outputs/G921/RESULT.md` did not exist. Therefore G922 does not assume physical Stage B is fully closed. In particular G814 main-functional compatibility remains binding.

## T3 - refresh of A1 status

Read frozen/hash-valid G865, which claims a fixed-power `H^-1/20` saving for centered Stage-A A1.

During continuation, `outputs/G915/RESULT.md` became available with hash

`961f9c6d6e919a7e8e73e5b6007982a353bf27da354c66909faa77934abb3bb3`.

However `outputs/G915/RESULT.sha256` did not exist at the G922 gate. G915 is therefore provisional sibling evidence, not frozen/promoted evidence.

Its hostile conclusion is important: it finds a literal false sentence in G865, namely that the integer-size cutoff `d0,d1,d2<=D` still factors exactly prime by prime. G915 gives a finite counterexample but repairs the argument by bounding the deterministic cutoff mismatch by `O(D^-1/2 L^C)`, preserving the claimed `H^-1/20` theorem.

G922 does not rely on this repair to prove its exact no-go. Whenever the A1 saving is used to sharpen the successor interface, it is explicitly conditional on the repaired theorem being accepted/promoted.

`outputs/G917/RESULT.md` also did not exist at closeout, so no sibling exact-A0 formula was imported.

## T4 - first attempted cancellation: use G820 constant gauge literally

G820 chooses the constant gauge `M=A_E(c)` and writes

`U_c=A0_c+J_c`,

where `J_c=A1_c+B_c`.

This allows A1 and Stage B to cancel each other before positivity, but leaves A0 untouched.

The first G922 attempt was to see whether A0 itself has an exact opposite copy hidden inside `J_c`.

Expanding `J_c` gives

`J_c=sum W[I-A_E(c)V_E]`.

There is indeed a literal `-A_E(c)V_E` inside this expression, but combining it with A0 gives

`+(A_E(c)-1)V_E - A_E(c)V_E = -V_E`,

not zero. This is exactly the G725 gauge identity. It only restores the original uniform principal subtraction.

So no new cancellation is obtained by expanding G820's constant gauge.

## T5 - new one-parameter constant-mode transposition

To isolate the exact freedom, introduced for any scalar `t`

`M_t = S_E - t(A_E(c)-1)`.

Then

`M_t-1=(S_E-A_E(c))+(1-t)(A_E(c)-1)`.

Hence Stage A in this gauge is exactly

`A[t]=A1_c+(1-t)A0_c`,

while the complementary remainder is

`B[t]=B_c+tA0_c`.

Thus

`A[t]+B[t]=U_c`

for every `t`.

This is the central new exact lemma.

At `t=1`,

`M*=1+(S_E-A_E(c))`

and all of A0 is absorbed into the remainder:

`C_c:=B[1]=B_c+A0_c`

with

`U_c=A1_c+C_c`.

This is the sharp mathematical interpretation of “let A0 cancel Stage B before positivity”. Algebra can put them in the same object, but has not made that object small.

## T6 - hostile local-density check of the absorbed gauge

The correct prime local-density main remains `S_E V_E`.

The absorbed gauge uses

`M*=1+S_E-A_E(c)`.

Subtracting gives exactly

`S_E-M*=A_E(c)-1`.

Therefore the major/local-density main of the absorbed remainder `C_c` is

`(A_E(c)-1) X_c = A0_c`.

This is binding. If one runs a correct ordinary Stage-B major/minor asymptotic on `C_c`, the major arcs reconstruct A0 rather than annihilate it.

Thus any theorem

`C_c=small`

that avoids separately bounding A0 must prove a genuinely new signed secondary correlation

`B_c=-A0_c+small`.

That is not a local-density identity. It asserts that the prime-distribution *error around the correct singular-series main* has a same-order aggregate anti-correlation with the physical Poisson/material coefficient.

## T7 - constant projection operator

Returned to the exact primitive-CRT projection from G688/G820. Let `P_c` denote the local constant projection. By definition

`P_c(S_E-A_E(c))=0`,

while

`P_c(S_E-1)=A_E(c)-1`.

Therefore local centering removes A1 modes but preserves A0 exactly.

Frozen G674 was checked to ensure the conditioned set `E` is a finite set of already-incorporated odd local primes, with factors omitted consistently rather than silently set to 1. Frozen G653 gives an additional hostile guardrail: removing a finite set of conditioned odd local factors in the maintained normalization does not eliminate the same-order arithmetic obstruction.

G922 therefore does not confuse flat and conditioned normalizations. The explicit flat formula from G820 is used only as calibration; all identities keep `A_E(c)`.

## T8 - algebraic/local-density countermodel

Constructed a theorem-interface countermodel to any coefficient-uniform algebraic claim that A0+A1+B must cancel.

Take one cell with

`I=S_E V_E`

so Stage B is exactly zero. Also take `S_E=A_E(c)` on that model state. Then A1 is zero as well, while

`U=A0=W(A_E(c)-1)V_E`.

For nonzero `WV` and `A_E(c)!=1`, the result is nonzero.

This is not claimed to be a physical prime tuple. Its purpose is logical: no manipulation using only the decomposition and local-density algebra can force the desired cancellation. Additional physical information is necessary.

## T9 - actual Poisson coefficient check

Read frozen G864. It restores the actual material coefficient as a sampled Fourier transform

`c_h=hat W(h/H_q)`

and proves very strong cancellation against genuine nonprincipal low-modulus material modes. It also identifies the surviving oriented constant channel as a one-sided same-scale Archimedean functional, generally nonzero.

This fits G922 exactly:

- A1/nonconstant local modes can benefit from actual residue sampling;
- A0 is the resonant one-sided channel and is not killed by the global two-sided zero-mean identity;
- no residual Möbius sign survives on the prime-residual Gram;
- root-number phases have already been spent and are not reused.

Hence no coefficient-level hidden sign was found that changes the gauge-transposition conclusion.

## T10 - sharp successor theorem

Because Stage B is not yet certified closed, there is still a logically weaker unsplit target:

`C=sum_c(A0_c+B_c)`.

Equivalently

`C=sum W[I-(1+S_E-A_E(c))V_E]`.

If the repaired A1 theorem is accepted, controlling `C` at a fixed negative logarithm controls the whole nonzero-shift principal-centered packet.

But this theorem cannot be justified as a standard Stage-B discrepancy estimate, because its comparison model intentionally omits the constant local-density mode. A correct major-arc theorem sees exactly that omitted mode as A0.

So a future proof of this target must either

1. directly prove a new fixed-target signed covariance `B=-A0+small`, or
2. indirectly prove A0 itself small.

No existing exact algebra/local-density identity distinguishes these possibilities.

## T11 - conditional equivalence once the other pieces close

If future certified theorems give

`A1=O(T L^-delta1)`

and

`B=O(T L^-deltaB)`,

where `T=Q0 P L^-4`, then

`U=A0+O(T L^-min(delta1,deltaB))`.

Therefore at every weaker fixed-log exponent, bounding U and bounding A0 are equivalent by triangle inequality.

This shows precisely when the unsplit architecture can help: only while Stage B is still open. Once A1 and Stage B are both independently controlled, no cross-stage advantage remains at the target scale.

## T12 - diagnostics

Created `outputs/G922/checker.py`.

It verifies:

- `A0+A1+B=U` over 20,000 random complex instances;
- the one-parameter transposition formulas for random complex `t`;
- `C=A0+B=sum W[I-(1+S-A)V]`;
- the perfect-local-density countermodel `A1=0`, `B=0`, `U=A0!=0`;
- a finite centered local family with mean `S-A=0` but mean `S-1=A-1`;
- the exact absorbed-gauge main mismatch `(S-M*)V=(A-1)V`.

Output:

```text
PASS gauge/transposition identities: 20000 random complex cases; max_abs_err=8.379e-15
PASS perfect-local-density countermodel: A1=0, B=0, U=A0!=0
PASS constant-projection test: mean(S-A)=0 but mean(S-1)=A-1
PASS absorbed-gauge main mismatch: (S-M*)V=(A-1)V in 5000 cases
ALL G922 EXACT/STRUCTURAL DIAGNOSTICS PASS
```

The diagnostics are finite checks only. The promoted statements are proved algebraically in `RESULT.md`.

## T13 - provenance

Frozen/hash-valid positive project inputs:

```text
920d1ccd410eb403d2948ef53eb9ce789865ba0d561ce2402e2d039297ae95ed  tasks/G922.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
09978d9eea25ba27de7dc1d2341d5ee3bd897ef0753dadae709b69cfb25a57fc  outputs/G820/RESULT.md
1bc15264b7c91a3d0edce92ec7f5eaea2ef09d6ea5c32fdf3596ad3871537e15  outputs/G725/RESULT.md
5b9cf7aaa42903e550531c00d2e99ef80ba033515e0f629f509cdc56a33287f0  outputs/G688/RESULT.md
7fdffcf545444de2b2aa31e52cf7c79c10e3550d294dcd2ee216926caaeecdcd  outputs/G674/RESULT.md
3b1134d1f9d85ee5ebf79254de3898cae2be3683d3ad5fd14b6b07435db8b71b  outputs/G653/RESULT.md
41872d4e61b528732a67d4e585391f08aa72355f0ac96e10e726205477811028  outputs/G864/RESULT.md
c7542c09299bc1923147cb3fc7346fd463b79a35dbcc6b8ad796e68a19653cc8  outputs/G865/RESULT.md
7c1e8419c993d7dc83414b101f52ce86a6390102e08ed99116bbcec33c467e11  outputs/G814/RESULT.md
7382e5f6385fd0d8adf5991937fb38c17434aae2d1404c94728c9e2251b1a8f0  outputs/G861/RESULT.md
47323b01213efb29c31489dbba3057de0c5cea9d93354946fbde371d2a642277  outputs/G863/RESULT.md
```

Provisional only:

```text
961f9c6d6e919a7e8e73e5b6007982a353bf27da354c66909faa77934abb3bb3  outputs/G915/RESULT.md
```

No `RESULT.sha256` existed for G915 at the G922 gate. No final `RESULT.md` existed for G917, G920, or G921.

No new external theorem is used positively in G922.

## T14 - mathematical conclusion before closeout

New positive structural content:

1. one-parameter constant-mode gauge transposition;
2. exact A0-absorbed remainder `C=A0+B`;
3. exact proof that the correct local-density main of `C` is A0 itself;
4. coefficient-uniform algebraic/local-density no-go countermodel;
5. sharp identification of the only possible unsplit gain as a new signed prime-error/material covariance, not Euler algebra;
6. conditional equivalence of the unsplit theorem and A0 after A1 and Stage B are both independently controlled.

Negative conclusion:

- no algebraic/local-density cancellation stronger than moving A0 between gauges was found;
- no fixed-log bound for A0 or for the transposed remainder is proved;
- no Stage-B closure is assumed;
- U1 and binary Goldbach remain open.

No Lean/lake. No push. No shared synthesis file edited.

## T15 - final validation, freeze, and durable completion

Pre-freeze validation passed:

```text
PASS gauge/transposition identities: 20000 random complex cases; max_abs_err=8.379e-15
PASS perfect-local-density countermodel: A1=0, B=0, U=A0!=0
PASS constant-projection test: mean(S-A)=0 but mean(S-1)=A-1
PASS absorbed-gauge main mismatch: (S-M*)V=(A-1)V in 5000 cases
ALL G922 EXACT/STRUCTURAL DIAGNOSTICS PASS
VALIDATION PASS
```

The validation also checked Python byte-compilation, strict UTF-8 decoding, absence of template markers, absence of trailing whitespace, and `git diff --check -- outputs/G922`.

The first Local Shell `secret_scan` attempt returned an upstream 502 and was not counted as a pass. It was retried successfully after the files stabilized; the successful scan returned zero findings.

`RESULT.md` was frozen read-only. Final SHA-256:

```text
4f165b99394778ef672086fad3f33926b465f6b987e164f52c8193d04467e43f  RESULT.md
```

Matching `RESULT.sha256` was written.

LWS durable completion succeeded:

```text
child_task_id: goldbach-g922-260901
durable_task_status: completed
legacy_task_state: COMPLETED
completion_ref: outputs/G922/RESULT.md#sha256=4f165b99394778ef672086fad3f33926b465f6b987e164f52c8193d04467e43f
```

No Lean/lake. No push. No shared synthesis file edited. A0, U1, and Goldbach remain OPEN.