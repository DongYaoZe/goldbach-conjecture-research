# G517 TRACE — linear cross-lift theorem attack

Date: 2026-08-31  
Durable child: `goldbach-g517-260830`  
Logical session: `s_0bbf09c1b26bc466de8e3a66`  
Owned write scope: `outputs/G517` only.

## 0. Task / protocol

G517 asks to remain before Cauchy and attack the residual Route206 lift family
\[
1<s\le (\log N)^B
\]
linearly, retaining the exact conductor sign, Gauss sum, lift twist `chi(s)/phi(s)`, h-coprimality, semiprime polynomials and fixed adversarial `N`.

Requested directions included conductor reciprocity, finite small-lift inclusion-exclusion, joint Gauss reassembly across the physical/conductor moduli, and literal fixed-`s` cancellation.

No Lean/lake. No push. No target average. No write outside `outputs/G517`.

The task packet had a UTF-8 BOM/control-character issue under the MCP text reader; it was decoded read-only from raw bytes. The mathematical content was unambiguous.

## 1. Sources read

Read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `synthesis/PARENT_ROUTE_206_M2_polylog_lift_compression.md`;
- `outputs/G492/RESULT.md` and `TRACE.md`;
- Parent Routes190, 194, 204;
- G478, G448, G462 and G463 results.

Primary source check:

- Robert C. Vaughan, *Math 571 Chapter 5: The Large Sieve* (2025), cached PDF under `outputs/G450/sources/vaughan_large_sieve.pdf`, SHA-256 `4661a4e7660609e2967b05e315a131634663eb1c168d6f562cc9b8ed3ea91a1c`.
- Extracted primary PDF pages 108--109 and independently verified Theorem 4: primitive characters, `q/phi(q)` weight, and conductor term `N+Q^2`.

No new positive theorem beyond the already certified large-sieve architecture is imported from this source; G517's main result is exact algebra.

## 2. Accepted M2 scales

Use the hostile-certified balanced M2 geometry
\[
Q=N^{1/2},\qquad
H=N^{\beta-1/2+o(1)},\qquad
U=P_1P_2=QH=N^{\beta+o(1)},
\qquad 4/7<\beta<7/12.
\]

On the critical primitive-numerator layer `(Nh,q)=1`, physical `q` is squarefree and every divisor of `q` is automatically coprime to `Nh`. At polylog lift scale the primes `p_i` are much larger than `s`, so prime-side coprimality with `s` is automatic.

Route194 gives exact conductor decomposition `q=rs` with
\[
\mu(q)\tau_q(\chi;Nh)
=\mu(r)\chi^*(s)\overline{\chi^*(Nh)}\tau_r(\chi^*).
\]
The lift `mu(s)` is gone. Route206 compresses the relevant lift support to `s<=log^B N`. G492 proves the standard lift-frequency Gram matrix is exactly diagonal and hence cannot itself yield a cross-lift saving.

## 3. Key idea: reassemble the conductor lifts before Cauchy

The conductor decomposition arose from one physical modulus `q`. Therefore, before introducing artificial conductor/lift localizations, all `s|q` lifts carry the same physical `q,h,u` localizer. This permits exact linear recombination at fixed `q`.

For squarefree `r`, use the certified primitive Gauss kernel
\[
K_r(A,B)
=\sum_{\chi\bmod r}^{*}\tau_r(\chi)\chi(A)\overline{\chi(B)}
\]
and the exact identity
\[
\frac{K_r(A,B)}{\phi(r)}
=\sum_{t\mid r}\frac1{\phi(t)}e_{r/t}(B\overline{tA}).
\]

For a lift weight `omega(s)`, define
\[
\mathcal L_\omega(q;a,b)
=\sum_{s\mid q}\omega(s)
\frac{\mu(q/s)}{\phi(q/s)\phi(s)}K_{q/s}(sa,b).
\]

Write `q=sdt` and then `m=st`. Pairwise coprimality follows from squarefreeness. The coefficient at fixed `m` is
\[
\frac{\mu(d)}{\phi(m)}
\sum_{s\mid m}\omega(s)\mu(m/s).
\]
For squarefree `m`, `mu(m/s)=mu(m)mu(s)` and `mu(d)mu(m)=mu(q)`. Hence
\[
\mathcal L_\omega(q;a,b)
=\mu(q)\sum_{m\mid q}
\frac{\sum_{s\mid m}\omega(s)\mu(s)}{\phi(m)}
 e_{q/m}(b\overline{ma}).
\]

This was the central new derivation.

## 4. Exact consequences

### All lifts

For `omega=1`, the inner divisor sum is `1_{m=1}`. Thus
\[
\mathcal L_{all}=\mu(q)e_q(b\bar a).
\]
This proves directly that conductor decomposition plus full lift reassembly is the identity physical kernel.

### Primitive lift only

For `omega=1_{s=1}`, every `m` gets coefficient one:
\[
\mathcal L_{s=1}
=\mu(q)\sum_{m\mid q}\phi(m)^{-1}e_{q/m}(b\overline{ma}).
\]
This is the primitive projector of G463.

### Nonprimitive lifts only

For `omega=1_{s>1}`, the `m=1` coefficient vanishes and every `m>1` coefficient is `-1`:
\[
\mathcal L_{s>1}
=-\mu(q)\sum_{m\mid q,m>1}\phi(m)^{-1}e_{q/m}(b\overline{ma}).
\]
Thus the entire nonprimitive family is exactly minus the proper projector. This is stronger/more explicit than saying merely that Gauss reassembly returns the original phase: the troublesome physical `m=1` face cancels completely from the nonprimitive aggregate.

## 5. Finite lift cutoff

Take `Y=log^B N` and `omega=1_{1<s<=Y}`. Define
\[
M_Y(m)=\sum_{d\mid m,d\le Y}\mu(d),
\qquad
\Lambda_Y(m)=1-M_Y(m).
\]
Then the exact truncated kernel is
\[
\mathcal L_{1<s\le Y}
=-\mu(q)\sum_{m\mid q,m>1}
\frac{\Lambda_Y(m)}{\phi(m)}e_{q/m}(b\overline{ma}).
\]

Important guardrails:

- If `1<m<=Y`, then `Lambda_Y(m)=1`. The finite inclusion-exclusion gives a constant coefficient, not a recovered useful Möbius sign.
- If `m` has no nontrivial divisor `<=Y`, then `Lambda_Y(m)=0` exactly. This is only a support statement.
- Intermediate `Lambda_Y(m)` may have magnitude bigger than one; no pointwise smallness follows.
- A smooth lift partition has the same exact weighted divisor transform; one must recombine artificial conductor partitions before asserting the hard-cutoff formula.

## 6. Reciprocity selector

For `q=dm`, CRT gives
\[
e_d(b\overline{ma})
=e_q(b\bar a)e_m(-b\bar a\bar d).
\]
Therefore
\[
\mathcal L_{1<s\le Y}
=-\mu(q)e_q(b\bar a)\Xi_Y(q;a,b),
\]
where
\[
\Xi_Y(q;a,b)
=\sum_{m\mid q,m>1}
\frac{\Lambda_Y(m)}{\phi(m)}
 e_m(-b\bar a\overline{q/m}).
\]

The physical q-phase factors out. Conductor reciprocity thus gives an exact divisor-periodic multiplier, not an independent long random phase.

## 7. Route206 consequence

Let `C_proper` be the full proper-projector correction
\[
\sum_{dm\asymp Q,m>1}^{sf}
\frac{\mu(d)\mu(m)}{\phi(m)}
\sum_{h,u}W_{dm,h}(u)e_d(Nh\overline{mu}).
\]

The exact all-nonprimitive identity gives
\[
G_{s>1}^{all}=-C_{proper}.
\]
Route206 makes the tail `s>Y` arbitrary-log small for suitable `Y=L^{B(A)}`. Therefore
\[
G_{1<s\le Y}
=-C_{proper}+O_A(Q^2HL^{-A}).
\]

This is the strongest positive G517 reduction: the polylog nonprimitive problem is equivalent, up to arbitrary-log error, to estimating only the proper primitive-projector correction. The primitive physical `m=1` face is absent.

No analytic estimate closing `C_proper` was found.

## 8. Fixed-lift obstruction

To test whether the new projector is automatically small, use `q=3p`, `p>3` prime, `Y=3`, and units `a,b`.

Only `s=3` is selected. The exact formula reduces to
\[
\mathcal L_{s=3}(3p;a,b)
=-\frac12e_p(b\overline{3a})-\frac1{2(p-1)}.
\]
Hence
\[
|\mathcal L_{s=3}|\ge\frac12-\frac1{2(p-1)}.
\]
The coefficient is asymptotically one half.

For the target family `N=2^k`, `s=3` is admissible for every k. This is enough to refute any uniform argument claiming that a fixed `1/phi(s)` factor tends to zero.

Character-space rank gives the same conclusion. The conductor-p primitive characters number `p-2`, while `phi(3p)=2(p-1)`, so the `s=3` selected subspace has rank ratio `(p-2)/(2(p-1))->1/2`.

This is a kernel/rank obstruction only. It is not a lower bound for the full M2 sum because the reciprocal phases over `p,h,u` can still cancel.

## 9. Literal fixed s theorem interface

For fixed admissible `s0`, the top projector term is
\[
\phi(s0)^{-1}
\sum_{r:rs0\asymp Q}^{sf}\mu(r)
\sum_{h,u}W e_r(Nh\overline{s0u}).
\]
Its `N`-power geometry is unchanged from primitive M2. Additive reciprocity produces modulus `s0*u` with the same balanced semiprime core plus a fixed cofactor. Route204/G462 already audit the current composite-modulus reciprocal/Kloosterman literature as insufficient for a fixed positive power here.

Thus no literal fixed `s0>1` deletion is obtained.

## 10. Exact remaining theorem

For nonprimitive lifts alone, the sharper theorem target is now the proper-projector estimate
\[
C_{proper}\ll_A Q^2H L^{-A}
\]
for each required A, uniformly in fixed N and the physical localizers.

Equivalently, estimate the exact selector form
\[
\sum_{q\asymp Q}^{sf}\mu(q)
\sum_{h,u}W e_q(Nh\bar u)\Xi_Y(q;u,Nh)
\ll_A Q^2H L^{-A}.
\]

This target is narrower than the whole primitive M2 theorem because the `m=1` face is gone. It still contains fixed proper quotients with constant-size coefficients.

The primitive `s=1` face remains a separate open M2 problem.

## 11. Finite checker

Created `outputs/G517/checker.py` and `checker.txt`.

Final run:

```text
ALL G517 EXACT CHECKS PASSED
reassembly/selector complex checks: 8320
selector combinatorial checks: 1092
max complex error: 6.329e-16
q=3p fixed-lift atom lower bounds:
(5, 0.375, 0.40558337700543345)
(7, 0.4166666666666667, 0.48826328274960246)
(11, 0.45, 0.4687824264013485)
(13, 0.4583333333333333, 0.48678630576911136)
(17, 0.46875, 0.4818134806262152)
(19, 0.4722222222222222, 0.48950321622836285)
```

The checks cover all-lift collapse, nonprimitive/proper-projector identity, truncated selector, reciprocity factorization, combinatorial divisor identities and the `q=3p` fixed-lift formula.

## 12. Classification

- Cross-lift divisor transform: **proved lemma**.
- All lifts recover physical kernel: **proved lemma**.
- `s>1` equals negative proper projector: **proved lemma**.
- `m=1` face in nonprimitive family: **exactly absent**.
- Finite inclusion-exclusion supplies useful asymptotic coefficient saving: **NO**.
- Reciprocity supplies independent long phase: **NO**.
- Fixed lift coefficient tends to zero: **NO**.
- Small-lift projector low-rank: **NO**.
- Polylog nonprimitive problem reduced to proper projector up to arbitrary-log tail: **YES**.
- Proper projector deleted: **NO / OPEN**.
- Primitive `s=1`, whole M2, Goldbach: **OPEN**.

## 13. Write-scope/prohibited-action note before freeze

At this stage G517 has written only:

- `outputs/G517/checker.py`;
- `outputs/G517/checker.txt`;
- `outputs/G517/RESULT.md`;
- `outputs/G517/TRACE.md`.

No Lean/lake command was run. No push/reset/rebase/clean or shared synthesis edit was performed.

## 14. Freeze / completion audit

- `RESULT.md` frozen read-only.
- SHA-256: `7bd1deff406d08178a7c05e2ca2e05e0e2c15a023b3a2aa07bc14636200dc331`.
- Digest recorded in `RESULT.sha256` and immediately recomputed successfully.
- Exact checker rerun after freeze: PASS.
- Secret scan over `outputs/G517/**`: no findings.
- Scoped git status shows only `outputs/G517/*` as this child's untracked files.
- Global tracked diffs in `00_RESEARCH_PROTOCOL.md` and `audit/ACTIVITY.jsonl` were pre-existing/concurrent and were not written by G517.
- Frozen RESULT was not modified after hashing.
