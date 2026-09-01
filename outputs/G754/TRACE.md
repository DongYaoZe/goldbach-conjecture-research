# G754 TRACE

Date: 2026-09-01 (+08:00)  
Durable child label: `goldbach-g754-260901`  
Logical session: `s_3a7df188a74305db287ef74a`  
Active run used for execution: `r_3fc645fe28beed50d9592aa3`

## Scope

Task: strict-blind replay of G742's signed epsilon-squared Kloosterman-shell normal form. Only `outputs/G754` was written. No Lean/lake, no push, no target averaging.

## Chronological trace

### 09:21–09:23 — session / protocol / blind fence

1. Started a new durable Local Shell logical session and Goal plan for G754.
2. Read `00_RESEARCH_PROTOCOL.md` and `tasks/G754.md`.
3. Recorded the hard blind rule: before a provisional freeze, do **not** read `outputs/G742/**` or Route376 derivatives.
4. Searched the workspace for the pre-G742 near-primitive M2 ancestry while explicitly excluding G742 and Route376 material.
5. Read the hostile-certified / pre-Route376 chain needed to reconstruct the literal packet:
   - Route194 repaired conductor-critical M2 decomposition;
   - Route201 primitive divisor projector;
   - Route204 Gauss/root-number reassembly no-free-lunch;
   - Route206 polylog lift compression and essential `(h,s)=1` mask;
   - Route218 obstruction map;
   - Route371/G718 mask-aware repair;
   - frozen G462, G478, G490, G679, G718, G740 evidence.

Key starting ledger recovered independently:

\[
q=rs,
\qquad
\mu(q)\tau_q(\chi;A)
=
\mu(r)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*),
\]

so the lift Möbius sign has already cancelled. The legal lift factor is `chi(s)/phi(s)` and the exact h-mask is `(h,s)=1`.

### 09:23–09:27 — independent algebra

Starting from

\[
\sum_r\frac{\mu(r)}{\phi(r)}
\sum_{\chi\bmod r}^{*}
\tau_r(\chi)\overline{\chi(N)}P_{1,\chi}P_{2,\chi}
\sum_s\frac{W_r(s)\chi(s)}{\phi(s)}H_\chi^{(s)},
\]

I dualized exactly one physical prime polynomial by

\[
\chi(p)=\tau_r(\bar\chi)^{-1}
\sum_{a\bmod r}^{*}\bar\chi(a)e_r(ap).
\]

Using

\[
\tau_r(\chi)\tau_r(\bar\chi)=\chi(-1)r,
\]

the Gauss ratio becomes

\[
\tau_r(\chi)/\tau_r(\bar\chi)
=\chi(-1)\varepsilon_\chi^2.
\]

For fixed `a,h,p2,s`, the character kernel is therefore

\[
\varepsilon_\chi^2\chi(-sp_2)\overline{\chi(aNh)}.
\]

Then I opened the two Gauss sums in `epsilon_chi^2` and inserted squarefree primitive-character orthogonality. For `r=dt`, CRT gives a complete Kloosterman sum on the `d` coordinate and two Ramanujan sums on the `t` coordinate. The resulting exact identity is

\[
\frac1{\phi(r)}\sum_{\chi}^{*}
\varepsilon_\chi^2\chi(A)\overline{\chi(B)}
=
\frac1r\sum_{dt=r}\frac{\mu(t)}{\phi(t)}
S(1,B\bar A\bar t^2;d).
\]

Multiplying the physical `mu(r)` gives

\[
\mu(r)\mu(t)=\mu(d),
\]

so the physical sign is transferred exactly to the Kloosterman modulus. No lift sign is regenerated.

The top shell is the literal complete-Kloosterman kernel

\[
\frac{\mu(r)}r S(A_{r,s,p_2}a,h;r).
\]

### 09:27–09:29 — primary-source theorem interface

Located and directly read the cached primary source archive

`literature/blomer_pascadi_2607.24311_source`

for Blomer--Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311.

Recorded archive SHA-256:

`8F4F462836983626796B5C1DAE20C4AFF30C881CADAD4B6795AB54D1F358DE91`.

Read directly from `main.tex`:

- the balanced fixed-modulus theorem;
- `thm:bilinear-forms-general`;
- its explicit `H(M,N,c)`;
- the Pólya--Vinogradov complement `polyaV`.

Initial exploratory comparison used an intentionally generous hypothetical second short coordinate. Before final RESULT, I repaired this to the literal top-shell variables: the full Fourier coordinate `a` and physical `h`. The repaired direct audit is stronger and simpler.

For an `a` block of length `c^theta` and `h` length `c^eta`, the printed general theorem contains the positive term

\[
(M^{1/15}+N^{1/15})/c^{1/15}.
\]

Thus the largest possible local saving supplied by that theorem is at most

\[
(1-\max(\theta,\eta))/15.
\]

Restoring `c^(1-theta)` exact Fourier blocks by even optimistic Cauchy costs `c^((1-theta)/2)`. The net exponent is strictly adverse for every `theta<1`; at `theta=1` the theorem term is `1` and gives no local saving. The Pólya--Vinogradov complement likewise has a `c^(1/4)` term at full width.

This proves only an architecture no-go for positive block restoration, not a lower bound for the transformed M2 sum.

### 09:29–09:31 — exact finite diagnostics

Created `outputs/G754/CHECKER.py` and ran it with Python.

The checker independently enumerates primitive characters for odd squarefree conductors `5,7,15,21,35` and verifies:

1. one-prime Gauss dualization;
2. `tau(chi)/tau(bar chi)=chi(-1)epsilon_chi^2`;
3. the complete normalized epsilon-squared divisor-shell identity.

Preserved terminal result:

```text
projector 5 16 maxerr 6.307847674053531e-16 PASS
dualization 5 12 maxerr 5.864912360286959e-16 PASS
projector 7 36 maxerr 1.0665702692431142e-15 PASS
dualization 7 30 maxerr 2.44312138127538e-15 PASS
projector 15 64 maxerr 3.8029640447864217e-16 PASS
dualization 15 24 maxerr 6.01132934772747e-15 PASS
projector 21 144 maxerr 6.694563159739838e-16 PASS
dualization 21 60 maxerr 6.772360450213455e-15 PASS
projector 35 576 maxerr 1.084417861448674e-15 PASS
dualization 35 360 maxerr 1.9415939990002267e-14 PASS
TOTAL_CASES 1322
FINITE_DIAGNOSTICS_PASS
```

Finite checks are diagnostic only; the result text contains the algebraic proof.

### 09:31 — strict-blind provisional freeze

Wrote `outputs/G754/PROVISIONAL.md` before any forbidden comparison. Made it read-only and wrote `PROVISIONAL.sha256`.

Frozen SHA-256:

`6a25f0a9d768fc0eb99edbf211ad5aac81beb3eb5fb14b55c8659a9533477635`.

Only after this point was the blind fence opened.

### 09:31–09:33 — post-freeze G742 / Route376 comparison

Located `outputs/G742/RESULT.md` and Route376.

Before reading G742, independently verified its read-only RESULT against its declared SHA-256. Both equal

`3ff988ffa98bf1aad33df3ae9681fd67f508c527c6bfdc4e32dcaac5d4b3461e`.

Then read G742 and Route376.

Comparison result: **PASS**.

G742's shell normalization

\[
\frac1{r\phi(r)}\sum_{d\mid r}\mu(d)\phi(d)S(1,\cdots;d)
\]

is exactly the same as G754's independent

\[
\frac1r\sum_{dt=r}\frac{\mu(d)}{\phi(t)}S(1,\cdots;d)
\]

because `phi(r)=phi(d)phi(t)` for squarefree `r=dt`.

The independent derivations also agree on:

- `epsilon_chi^2` after one-prime dualization;
- physical `mu(r)` becoming shell `mu(d)`;
- the top complete-Kloosterman shell;
- full conductor-width prime Fourier support;
- failure of shell/blockwise positive restoration;
- the need for a coherent full-Fourier / cross-shell theorem.

Route376 records the same maintained corrected frontier.

### 09:33–09:36 — final artifacts

Wrote:

- `SOURCE_AUDIT.md` with exact primary-source provenance and theorem-interface ledger;
- self-contained `RESULT.md` with the strict-blind proof, sign transfer, full-width obstruction, source audit, checker output, and post-freeze comparison.

Final RESULT deliberately repairs the provisional's overly generous exploratory block picture to the literal top-shell `(a,h)` theorem variables. This does not weaken the provisional conclusion; it makes the negative fixed-modulus attachment stronger and more source-literal.

## Claim-status summary

- one-prime dualization: `proved_lemma`;
- epsilon-squared primitive projector: `proved_lemma`;
- complete Kloosterman divisor shell: `proved_lemma`;
- `mu(r) -> mu(d)` sign transfer: `proved_lemma`;
- full Fourier-width Parseval fact: `proved_lemma`;
- Blomer--Pascadi block-restoration failure for this architecture: `literature-dependent` theorem interface + proved exponent ledger;
- coherent full-vector / cross-shell estimate: `open`;
- whole M2 deletion: `open`;
- binary Goldbach: `open`.

## Guardrails observed

- No read of G742/Route376 before provisional freeze.
- Fixed target `N` throughout.
- No target averaging.
- No reuse of a sign after positive norming.
- Exact `(h,s)=1` lift mask retained.
- Old lift `mu(s)` not resurrected.
- Proper divisor shells retained.
- Finite computation classified as diagnostic only.
- No Lean/lake.
- No push.
- No writes outside `outputs/G754`.
