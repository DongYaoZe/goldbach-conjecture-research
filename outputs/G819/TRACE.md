# G819 TRACE - U1 Stage-A fixed-quotient covariance using Stage-B shell-replacement ideas

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g819-260901`  
Logical session: `s_1401bcfc40a4c48ab7e544e1`

## T0 - task and protocol

Read `tasks/G819.md` and `00_RESEARCH_PROTOCOL.md` first.

Task objective: transport the on-shell/projective ideas behind G776 to the still-open Stage-A fixed-quotient covariance of G722, retaining the actual fixed quotient and physical semiprime/hard-prime coefficients before positivity, and seek any fixed negative logarithm.

Protocol guardrails kept throughout:

- one fixed adversarial even `N`;
- no target averaging;
- no reuse of Möbius/kappa/root-number signs after positivity;
- unfinished siblings may only be provisional and must not be conflated with frozen evidence;
- no Lean/lake, no push;
- write only under `outputs/G819`;
- Goldbach remains OPEN absent a full independently audited proof.

A notation conflict was identified immediately. The task wording calls `(h2 q1-h1 q2)/n` an `e`, while the maintained U1 ancestry uses

\[
k=\frac{h_2q_1-h_1q_2}{n},\qquad e=(h_1,h_2),\qquad c=k/e.
\]

G819 retains the inherited notation to avoid overwriting the gcd variable.

## T1 - durable session

Started logical session `s_1401bcfc40a4c48ab7e544e1` and bound

`goldbach-g819-260901`

to it through LWS.

Goal plan:

1. read task/protocol/frozen ancestry;
2. derive and hostile-check Stage-A shell/projective mechanism;
3. write RESULT/TRACE;
4. validate, hash, freeze and durable-complete.

## T2 - frozen source audit

Read and hash-validated the main project inputs:

- G776: Stage-B integer-shell replacement and low-projective theorem;
- G722: Stage-A fixed-quotient conductor-critical obstruction;
- G706: exact reciprocal phase collapse and slow phase;
- G671: exact Stage-A affine weighted volume definition;
- G688: constant material projection and absence of certified `c_h` zero mean;
- G418: elementary compact smooth tensor expansion mechanism;
- G528/G583/G635: fixed-polylog smooth/material restoration and the actual certified `c_h` envelope.

All were read-only and their current SHA-256 values matched their sidecars.

G812/G813/G814 were checked because they directly audit G776. None had a `RESULT.md` at the time of G819's derivation, so no provisional claim from those tasks was used.

## T3 - first attempted transport: literal G776 shell replacement

G776's exact lemma acts on an integer sum containing

\[
1_{Ap_1-Bp_2-cn=0}.
\]

If two weights agree on the integer shell, replacing one by the other leaves the exact Stage-B count unchanged. This is what permits the modular reciprocal phase to collapse before the G724 major/minor split.

At first glance one might try to copy this directly into Stage A. That is not legitimate because Stage A has already replaced the giant-prime incidence by an archimedean weighted volume. There is no integer indicator left on which finite Fourier orthogonality can act.

This is the first chronology distinction:

- Stage B: exact integer shell remains;
- Stage A: affine prime-pair main has already become a line integral.

A literal reuse of G776.A would therefore be a category error.

## T4 - exact Stage-A volume ancestry

G671 defines, on one legal cell,

\[
A=a_2r_1,\qquad B=a_1r_2,\qquad C=cn,
\]

and an affine parameterization

\[
L_1(t)=u+Bt,\qquad L_2(t)=v+At,
\qquad Au-Bv=C.
\]

The exact matching weighted archimedean volume is

\[
\mathcal V_\Psi
=
\int_I
\frac{\Psi(t)}{\log L_1(t)\log L_2(t)}dt,
\]

with all physical smooth/material/one-count/gcd/reciprocity data retained jointly if tensorization is not exact.

This suggested replacing the discrete shell projector by its continuous analogue rather than trying to recover an integer projector after the fact.

## T5 - new continuous-shell identity

Let `Phi(p1,p2)` be a compact smooth extension of the line weight. Directly integrate a Dirac delta:

\[
\iint \Phi(p_1,p_2)\delta(Ap_1-Bp_2-C)dp_1dp_2
=
\frac1B\int \Phi\left(p_1,\frac{Ap_1-C}{B}\right)dp_1.
\]

Substitute `p1=u+Bt`, `dp1=B dt`; because `Au-Bv=C`, the second coordinate becomes `v+At`. Hence exactly

\[
\boxed{
\iint \Phi\delta(Ap_1-Bp_2-C)
=
\int \Phi(u+Bt,v+At)dt.
}
\]

This is the Stage-A continuous-shell replacement lemma:

> any two extensions agreeing on the real affine shell have identical Stage-A volume.

No prime theorem, Fourier orthogonality or asymptotic is used.

Hostile guardrail: this replaces only the weight **within an already-legal outer cell**. It does not authorize enlarging the discrete state set or extending modular inverses to noninteger `p`.

## T6 - avoiding the Bezout discontinuity

The standard affine formula uses one integer solution `(u,v)`. As `(A,B,C)` vary, a chosen Bezout solution can jump discontinuously, which looks hostile to a smooth projective decomposition.

The delta-shell formula removes this artificial issue. It depends on `(A,B,C)` directly and is invariant under the choice of line basepoint.

This became the main technical reason the Stage-A shell formulation is useful even though it does not itself save a logarithm.

## T7 - scale-free shell

Use the frozen U1 scales

\[
H=P/Q_0,\qquad R=H^2,\qquad G=Q_0/R,
\]

so

\[
HRG=P.
\]

Write

\[
a_i=Hx_i,\quad r_i=Rs_i,\quad p_i=Gy_i,\quad n=Pz.
\]

Then

\[
a_2r_1p_1-a_1r_2p_2=cn
\]

is exactly

\[
\boxed{x_2s_1y_1-x_1s_2y_2=cz.}
\]

This is a fixed compact shell independent of powers of `N` on every strict normalized cell.

The shell integral becomes, apart from the deterministic factor `G^2/P`,

\[
K_c(\mathbf x,z)
=
\iint F(\mathbf x,y_1,y_2)
\delta(x_2s_1y_1-x_1s_2y_2-cz)dy_1dy_2.
\]

Solving for `y2`,

\[
K_c
=
|x_1s_2|^{-1}
\int
F\left(\mathbf x,y_1,
\frac{x_2s_1y_1-cz}{x_1s_2}\right)dy_1.
\]

On a fixed strict cell the denominator stays away from zero. Every normalized derivative is therefore bounded by a fixed power of `log N` whenever the original smooth amplitude has the frozen G418/G528/G776 derivative bounds.

## T8 - low-projective decomposition of the Stage-A kernel

Apply the elementary compact-box Fourier tensor lemma from G418/G776 to the smooth function `K_c` itself. For any fixed `M`,

\[
K_c
=
\sum_{\rho\le L^{C_M}}
U_\rho(x_2,s_1)V_\rho(x_1,s_2)T_\rho(z)
+O(L^{-M})
\]

with fixed-polylog seminorm/projective mass.

This gives a positive answer to one part of G819:

**the Stage-A archimedean shell is not intrinsically a polynomial-rank five-variable object.**

The relevant side grouping is naturally

- A-side: `(a2,r1)`;
- B-side: `(a1,r2)`;
- hard side: `n`.

This grouping also matches the material coefficients: `conj(c_{ea2})` belongs to the A-side and `c_{ea1}` to the B-side.

## T9 - reciprocal phase chronology

G706/G776 prove on the exact physical integer shell that the modular reciprocal pair cancels and the surviving Archimedean phase is

\[
e(-Nk/(q_1q_2)).
\]

A dangerous false route would be to insert `e_n(-Nh \bar q)` into the continuous Stage-A volume and interpret `\bar q` for noninteger variables. G819 does not do that.

Legal chronology:

1. retain the exact physical integer packet;
2. perform the already-certified root-number/modular phase reassembly/collapse there;
3. define the matching Stage-A main using the reassembled line weight;
4. only then apply the continuous-shell replacement.

The surviving phase is smooth on the normalized shell. G776's Taylor expansion gives `O_M(log L)` literal rank and bounded coefficient mass. Its `m=0` term is exactly `1` and will later expose the coherent low-frequency channel.

## T10 - first support-rank hostile check: `(a1,a2)=1`

The smooth tensorization does not by itself factor the physical discrete state set. Exact gcd descent requires

\[
(a_1,a_2)=1.
\]

A naive literal rank decomposition of the gcd matrix could have polynomial rank. Instead use exact Möbius inversion

\[
1_{(a_1,a_2)=1}
=
\sum_{d|a_1,d|a_2}\mu(d).
\]

The actual physical material coefficient has the pointwise core bound `|c_h|\ll1`, not merely a total `L1` bound. Therefore on a length-H core, the `d`-divisible side has positive mass `O(H/d+1)`. The two-side normalized positive restoration is controlled by

\[
\sum_d d^{-2}<\infty.
\]

Thus the primitive projector is **high literal rank but bounded projective mass**. No cancellation in this auxiliary Möbius projector is credited.

This was an important repair to the first draft idea: weighted `L1` control alone would not give `1/d` decay if the coefficient could concentrate on multiples of `d`; the frozen pointwise bound is what makes the summable restoration rigorous.

## T11 - residual cross-gcd and remaining local masks

With `r_i~R=H^2` and `|a_i|\ll H L^B`, a residual prime cannot divide the opposite material slope. After `(a1,a2)=1`, the only prime-residual common factor is `r1=r2`.

That diagonal has one residual family instead of two and is fixed-power smaller under the inherited absolute envelope. It may be retained as explicit exceptional cleanup and cannot bind a fixed-log frontier.

Other exact restrictions:

- primes dividing bounded `c`: finite one-side local projectors;
- parity: finite local state;
- `n|A` or `n|B`: impossible since `A,B<P` by a fixed power;
- fixed numerator-gcd descendants: already fixed on the cell;
- deterministic one-count membership: one-side physical mask, not factorized artificially.

Therefore none of these creates a polynomial projective-mass obstruction.

## T12 - schematic Stage-A projective formula

After the exact primitive projector and smooth tensorization, the theorem-facing structure is

\[
X_c
=
\sum_d\mu(d)
\sum_{\rho\le L^{C_M}}
\mathcal A_{\rho,d}\mathcal B_{\rho,d}\mathcal N_\rho
+O(Q_0P L^{-M}),
\]

where, schematically,

\[
\mathcal A_{\rho,d}
=
\sum_{d|a_2,r_1}
\overline{c_{ea_2}}\mu(r_1)U_{\rho,d}(a_2,r_1),
\]

\[
\mathcal B_{\rho,d}
=
\sum_{d|a_1,r_2}
c_{ea_1}\mu(r_2)V_{\rho,d}(a_1,r_2),
\]

and `N_rho` is the exact smooth physical hard-prime sum.

The formula is intentionally schematic about fixed localizer indices: all such finite/polylog tensor indices are absorbed into `rho`; arithmetic projectors are not silently replaced by smooth ones.

## T13 - search for the missing logarithm

At this point G819 tested whether the reduction itself exposes a negative logarithm.

### Route 1: hard-prime oscillation

FAIL.

G706 phase collapse removes hard-`n` modular oscillation. In Stage A the remaining `z=n/P` dependence is smooth. There is no independent long-prime additive character.

### Route 2: recycle G724 minor arcs

FAIL by chronology.

G724's engine is

\[
E_t(\alpha)=\sum_n t_n\Lambda(n)e(cn\alpha)
\]

on minor arcs while the exact integer incidence remains. Stage A has already integrated the incidence into the affine main. The circle variable is gone. Low rank by itself is not a cancellation theorem.

### Route 3: residual Möbius

FAIL.

On the prime-residual pair

\[
\mu(r_1)\mu(r_2)=+1.
\]

No pairwise Mertens sign survives.

### Route 4: material zero mean

No certified identity found.

G583 supplies rapid decay and weighted moments, but G688/G706 explicitly record that no zero-mean or multiplicative orthogonality identity for the actual `c_h` is certified. Targeted re-search of the physical packet ancestry found only the same envelope facts. Reverse Poisson reconstructs the original fixed-target equation.

### Route 5: coherent low tensor modes cancel automatically

FAIL.

The `m=0` reciprocal-phase term is `1`; ordinary smooth tensorization has zero/low Fourier modes not forced to vanish. Hence the projective representation contains a no-phase channel.

## T14 - envelope no-go witness

To separate a statement about the physical coefficient from a statement about what its **currently certified envelope** can prove, construct a model family

\[
c_h^{model}=1
\]

on one fixed nonzero material core, with a bounded smooth cutoff at the edges and zero outside a slightly larger core.

This satisfies the same kind of pointwise core bound, rapid compact tail and normalized `L1` mass used in the projective restoration. Its constant-mode material sum is of natural size.

Therefore no argument that uses only

- `|c_h|\ll1` on the core;
- rapid tail;
- normalized weighted `L1` control;
- positive restoration of the projective decomposition

can force `L^{-delta}`.

This is explicitly **not** a lower bound on the actual physical `X_c`. It is only a no-go for coefficient-envelope-only methods.

## T15 - conceptual comparison with G776

The final difference is now exact:

### Stage B

1. exact integer shell survives;
2. on-shell replace the coefficient;
3. low-projective factorization;
4. hard-prime minor-arc exponential sum survives;
5. arbitrary fixed-log saving from the prime minor-arc theorem.

### Stage A

1. giant-prime incidence already replaced by affine volume;
2. continuous-shell replacement is still exact;
3. low-projective factorization is still available;
4. but the integer circle variable and hard-prime minor-arc frequency have been consumed by main-term formation;
5. the remaining low-frequency material covariance has no certified centering.

Thus G819 transports the **geometry** of G776 but not its **analytic saving mechanism**.

## T16 - sharpened successor theorem

The missing theorem can now be narrower than G722's generic fixed-quotient covariance statement.

One needs a signed covariance theorem for the actual low-frequency material-residual side forms produced after shell tensorization. It may be joint in the two sides; it need not estimate each side separately. It must retain:

- actual `c_h`;
- residual-prime support and exact signs before any destructive norm;
- fixed `e,c,k` state;
- deterministic one-count/local masks;
- smooth hard-prime factor;
- fixed adversarial `N`.

It cannot be uniform for arbitrary bounded material coefficients, because the envelope witness saturates the coherent mode.

A successful theorem must therefore exploit a **specific arithmetic property of the actual Poisson material coefficient** or a new cross-state identity. The affine volume kernel itself is no longer the high-rank obstruction.

## T17 - diagnostics

Created `outputs/G819/checker.py` and ran it successfully.

Output:

```text
PASS affine-line shell identity: 88209 exact cases
PASS normalized shell scaling: 384 exact cases
PASS primitive gcd Mobius projector: 3600 exact cases
PASS gcd-projector normalized positive mass < 1.7 on tested ranges
PASS residual-diagonal toy dimension ratio = 1/R
ALL G819 EXACT/STRUCTURAL DIAGNOSTICS PASS
```

These checks are diagnostic only. The shell identity and projector statements are proved algebraically in RESULT.md.

## T18 - provenance

Pre-result hashes:

```text
8565336F7A16C3EE297CB1F9CA8B66B4EA33D5E6740E71581F58F063CEA5C91D  tasks/G819.md
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
13124926D45D12829DEAA27641EB6CCCC7D74237BF2D97366FF72D5576D827D9  outputs/G776/RESULT.md
DD974FD7DD98B652CE62769D7A4B104FEBECECCB9EE7AC1EA096161FA2BE0AC7  outputs/G722/RESULT.md
B0BFA0D3D3ACD0F5D95F2DB67884E7FFFC25268BCCFC69C1589A6D49AF879611  outputs/G706/RESULT.md
D5B99E33021FB619E1BD0D9C734793FBCCF8EE471CC3AFB2E74D548ED3600AAA  outputs/G671/RESULT.md
5B9CF7AAA42903E550531C00D2E99EF80BA033515E0F629F509CDC56A33287F0  outputs/G688/RESULT.md
7005A9EF592FDC99CE9FDF66388498F87F67A97E8681432FA82E60AB6B1F6B07  outputs/G418/RESULT.md
A078C748D909975763D8F56591C95529BC509B263B61ACB506E20E97B6D315AF  outputs/G528/RESULT.md
6C99D57D7EEB1EB3A689A5EB508E13EA616ACD435F92117D6C034875C983DE1B  outputs/G583/RESULT.md
CE31E12307500C74DE6A9A9EFEC3D9E9FF699711B186B336A9ABEBEB2673A621  outputs/G635/RESULT.md
132B9AAAEFBF54D56394CE8C4535BD6912C7F000425E67A32D99E51560DB8222  outputs/G819/checker.py
```

No new external theorem is used positively. The new G819 claims are exact algebra/coarea plus elementary smooth tensorization on frozen project inputs.

## T19 - mathematical conclusion before closeout

New positive structural content:

1. exact Stage-A continuous-shell/delta representation;
2. exact on-shell replacement for Stage-A line weights;
3. exact scale-free fixed-quotient shell;
4. removal of Bezout-basepoint discontinuity;
5. fixed-polylog projective decomposition of the normalized Stage-A archimedean kernel;
6. bounded-projective restoration of the primitive material gcd mask using the certified pointwise `c_h` bound;
7. lower-dimensional residual equality cleanup;
8. exact identification of why G776's minor-arc saving does not survive main-term formation.

Negative result:

- no fixed `L^{-delta}` estimate for `X_c` is proved;
- the remaining obstruction is the coherent low-frequency covariance of the actual physical material coefficients;
- existing decay/weighted-mass certification is insufficient by itself.

Stage A remains OPEN. U1 equality remains OPEN. Binary Goldbach remains OPEN.

No Lean/lake. No push. No shared synthesis file edited.

## T20 - final freeze and durable completion

Continuation closeout completed after the mathematical result was already written.

Final validation reran successfully:

```text
PASS affine-line shell identity: 88209 exact cases
PASS normalized shell scaling: 384 exact cases
PASS primitive gcd Mobius projector: 3600 exact cases
PASS gcd-projector normalized positive mass < 1.7 on tested ranges
PASS residual-diagonal toy dimension ratio = 1/R
ALL G819 EXACT/STRUCTURAL DIAGNOSTICS PASS
```

Additional closeout checks: Python byte-compilation PASS; `git diff --check -- outputs/G819` PASS; UTF-8/template scan had already passed; `secret_scan(outputs/G819/*)` returned zero findings.

`RESULT.md` was frozen read-only. Final SHA-256:

```text
4d5c8df2df3c075d5d605baad0d9c049ef6354c077aebaa74fba211da971e3f9  RESULT.md
```

Matching `RESULT.sha256` was written. LWS durable child completion succeeded with:

```text
child_task_id: goldbach-g819-260901
durable_task_status: completed
legacy_task_state: COMPLETED
completion_ref: outputs/G819/RESULT.md#sha256=4d5c8df2df3c075d5d605baad0d9c049ef6354c077aebaa74fba211da971e3f9
```

No Lean/lake. No push. No shared synthesis file edited. Goldbach remains OPEN.
