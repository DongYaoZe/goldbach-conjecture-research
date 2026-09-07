# G1033 TRACE — strict-blind reconstruction of the U1 A0 principal resonance

Date: 2026-09-01
Durable logical session: `s_0351f33faf13506102da217b`
Task SHA-256: `da9e73a4b37862a03b865e6ca1e9753127a3cb5449b35027cb86bb2dff80ae5a`
Protocol SHA-256: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`

## 1. Assignment and fence

Task G1033 required a STRICT BLIND reconstruction before PROVISIONAL.  Before the blind freeze I did not read G975–G977, G983, Route428/433 derivatives, and did not run a broad repository content search.

Direct-open blind-stage evidence:
- G917/G918/G919/G924;
- named earlier exact ancestry G706/G819/G820/G864/G628/G671/G605;
- closed-piece certificates G913/G915/G916, used only to type the pieces that the task explicitly asks to remove after reconstructing the geometry.

All positive blind-stage RESULT inputs had matching hash sidecars.  Important hashes are recorded in RESULT.md.

## 2. Blind reconstruction

Starting geometry:

`h2 q1 - h1 q2 = k n`, with `q_i=r_i p_i`, `r_i~R` prime, `p_i~G` prime, `|h_i|<<H polylog`, `R=H^2`, and strict `9/16<beta<7/12`.

### k=0

Write `h_i=e a_i`, `(a1,a2)=1`.  Then `a2 q1=a1 q2`, so `a1|q1`, `a2|q2`.  Since `|a_i|<R` while every nontrivial divisor of the semiprime `q_i=r_i p_i` is at least `r_i~R`, one gets `|a_i|=1`.  Equality forces the same sign and `q1=q2`; disjoint residual/giant prime boxes and unique factorization then give `r1=r2`, `p1=p2`, and finally `h1=h2`.

Conclusion: zero shift is literal diagonal.  Principal character subtraction is separate and does not itself erase this diagonal.

### k != 0

Let `e=(h1,h2)`.  Since the left side is divisible by e and the hard prime n is coprime to e, `e|k`.  Put `c=k/e !=0`.  Exact shell:

`a2 q1-a1 q2=cn`, hence `a2 r1 p1-a1 r2 p2=cn`.

Frozen G628 supplies `(q1,q2)=1` and fixed-outer-state h-fibre rigidity.  Frozen G706 supplies exact reciprocal phase collapse to `e(-Nk/(q1q2))`.

Sign chronology checked against frozen G671:
- original kappa coordinate contributes `kappa(1)=1`;
- prime residual pair contributes `mu(r1)mu(r2)=+1`;
- root-number phase is spent in the linear reassembly and then unitary-cancels with its conjugate in the Gram;
- `c <-> -c` is Hermitian, not antisymmetric.

### Principal resonance

For one material side, if the active divisor condition is `m|a`, a unit additive frequency modulo `s` becomes identically principal exactly when `s|m`.

In full primitive/local divisor coordinates use active moduli
`m1=[d0,d1]`, `m2=[d0,d2]`.
The exact simultaneous principal condition is

`s|m1` and `s|m2`.

Common `s|d0` is sufficient but not exhaustive; local divisor states can principalize both sides.  Abel sampling then returns each resonant state's uniform divisor density.  Complete resonant recombination reconstructs `A_E(c)`.  Nonconstant local modes are A1; prime-distribution centered modes are Stage B.  Therefore the minimal remaining material major eigenchannel is `A_E(c)-1`.

## 3. Provisional freeze

Blind conclusion written to `outputs/G1033/PROVISIONAL.md` before unblinding.

Frozen provisional SHA-256:
`590e73db69e66e0211d52d06e9ad3ced28e3ca5648bff9f6febdd13abc63a9ad`

Sidecar: `outputs/G1033/PROVISIONAL.sha256`.
Read-only status was verified before post-blind comparison.

## 4. Post-unblind comparison

After the provisional was immutable, I directly read G975/G976/G977/G983 and then Route428/Route433.

Gate status at comparison:
- G971: frozen/read-only, sidecar match, SHA `3507e8704bd11dbfc054c3731fb33f92e47f39e1beef38bfe73f13e6a34f6997`.
- G973: frozen/read-only, sidecar match, SHA `999c3936bc6956c171949ca7425bfe028acf64e59ae0155d385e3de393246ee7`.
- G983: frozen/read-only, sidecar match, SHA `b6be3ceb68b55534c8dcdb04304331747acf30de120358cb4bfcdca995858e45`.
- G975: writable/no sidecar, comparison only.
- G976: writable/no sidecar, comparison only.
- G977: writable/no sidecar, comparison only.
- G982: writable/no sidecar, comparison only.

Comparison findings:
- G975 independently found the same prime-residual zero-shift literal diagonal and nonzero determinant survivor.
- G976 independently compressed A0 into finite quotient-divisibility principal moments; consistent with the blind finite-principal-resonance normal form.
- G977 independently found the unavoidable central principal packet after coherent joint Poisson; consistent with the blind simultaneous-principal family.
- frozen G983 proves an explicit nonzero one-sided Mellin residue for the actual G583 Poisson profile and a positive primitive rank-one leading constant; this strengthens the no-arbitrary-coefficient guardrail but does not prove A0 large.
- Route428/433 agree that prime-residual Stage B is hostile-certified, A1 closed, and A0 is the sole prime-residual strict-cell survivor.  Other U1 endpoint/post-4/7 families remain separate.

Thus the strict-blind provisional was not repaired in substance after unblinding; the final RESULT adds status upgrades and the frozen G983 coefficient-specific strengthening.

## 5. Diagnostics

Created `outputs/G1033/CHECKER.py`, standard-library only.
It checks finite examples of:
- zero-shift semiprime diagonal rigidity under strict toy scale separation;
- nonzero gcd descent and quotient shell;
- one-side principalization iff modulus divides active divisor modulus;
- two-side simultaneous principalization;
- Hermitian orientation pairing;
- exact `U=A0+A1+B` bookkeeping.

Observed output:

```text
G1033 STRICT-BLIND PRINCIPAL-RESONANCE DIAGNOSTICS PASS
zero_shift_diagonal_checks 225
nonzero_gcd_descent_checks 35
one_side_principalization_checks 2755
simultaneous_principal_checks 15138
hermitian_orientation_checks 5000
closed_piece_algebra_checks 5000
finite checks are diagnostic only
```

`python -m py_compile outputs/G1033/CHECKER.py` passed.  `__pycache__` was removed.

## 6. Literature status

G1033 imports no new external analytic theorem positively.  Its new results are exact integer/divisor/Fourier-resonance algebra on frozen project inputs.  Post-unblind G983 is a frozen project theorem whose new positive content is elementary Fourier/Mellin algebra, not an external theorem attachment.

Therefore no new primary-source correction/withdrawal audit was required by G1033 itself.

## 7. Final classification

- zero shift: literal diagonal only;
- nonzero shift: bounded quotient determinant shell;
- Stage B: hostile-certified after frozen G971/G973;
- centered A1: closed by frozen G915/G916;
- minimal principal survivor: simultaneous-principal resonant-divisor family, equivalently collapsed `sum(A_E(c)-1) X_{e,c}`;
- A0 fixed-log bound: OPEN;
- U1: OPEN;
- binary Goldbach: OPEN.

All G1033 writes are under `outputs/G1033`.  No Lean/lake and no push.
