# G872 TRACE — signed cross-level relative trace for the G828 spectral packet

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g872-260901`  
Logical session: `s_05874ee45e976d2466f5965b`  
Write boundary: `outputs/G872/` only.

No Lean/lake. No push. Fixed adversarial even target `N` throughout. No target averaging used as a positive substitute.

## T00 — protocol / task / durable session

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G872.md` before substantive work.

Started logical session `s_05874ee45e976d2466f5965b`, Goal plan `ffd727429cb247f4b04b398e0f67cc82`, and bound LWS child

`goldbach-g872-260901 session=s_05874ee45e976d2466f5965b`.

The task asks specifically for a signed cross-level PBK/Kuznetsov/relative-trace alternative to G828's per-level positive variance.

## T01 — dependency gate chronology

The task packet warned that G824/G830 were unfinished at dispatch.

Live gate check:

- G828 RESULT read-only + sidecar match, SHA `b0d6fe8a3d7028510e50b5d7b4147b1ea2d889d74777ba45e14bcc0328d6dba9`.
- G824 had since become read-only/hash-valid, SHA `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`; allowed as later-frozen comparison evidence.
- G830 RESULT remained writable and had no RESULT.sha256; read-time hash `87d373a9e6f0b0fd41c665ac8bf44d2e88bc888521c60a3f88e4368ff5b195aa`; not used positively.
- G870/G871 output directories absent.

This chronology is preserved explicitly because the dispatch required it.

## T02 — controlling frozen packet

Read frozen/hash-valid G828 plus the exact predecessor formulas in G794/G795.  Also consulted frozen older spectral interface audits G649/G680/G697/G702/G713 for theorem-shape guardrails.

G795 gives

`r=v d`,

`mu(r)/phi(v)`,

and phase

`e_d(N h overline(s v p1 p2))`.

Squarefreeness gives exact cross-level factorization

`mu(r)/phi(v)=mu(v)mu(d)/phi(v)`.

This exhibits the only genuinely level-changing physical sign available before positivity.

## T03 — G828 centered spectral packet

G828 removes the uniform reduced-unit Ramanujan baseline linearly, then proves

`|T_d^circ| <= L^O sqrt(d H V_d)`

by exact level-d Kloosterman completion + Kuznetsov + regular/exceptional spectral large sieves.

The per-level sufficient input `V_d <= P^2 L^O` is open.

G872 therefore retains the outer level sum before Cauchy.

## T04 — exact signed geometric pretrace

Substituting G828's finite completion into the G795 shell gives

`R^circ = sum_{v,d,s,lambda} mu(v)mu(d)/phi(v) alpha_{...}`

`          * 1/d sum_{b mod d} B_d^circ(C^-1 b) sum_{h~H,(h,s)=1} a_h S(h,b;d)`.

All target/lift/one-count data stay linear.  This is the exact theorem-facing cross-level pretrace.

## T05 — completion/uncompletion loop

Expanded `B_d` and performed the complete `b` sum.  Finite additive orthogonality returns exactly

`e_d(C h overline(p1 p2))`.

Thus a purely algebraic second manipulation of the additive vector is Fourier inversion, not a new saving.  This matches the earlier project no-double-count discipline.

Created a finite checker; 200 representative Kloosterman inversion cases pass with max floating error below `8e-16`.

## T06 — direct-sum Hilbert obstruction

Let H_d denote the complete G828 spectrum at level d and H=direct_sum H_d.  On squarefree d define U_mu by

`(x_d) -> (mu(d)x_d)`.

Then

`||U_mu x||^2=sum_d |mu(d)|^2 ||x_d||^2=||x||^2`.

Therefore positive direct-sum Cauchy gives the same majorant whether the physical level coefficient is `mu(d)` or `+1`.

This proves that **improving the diagonal/per-level spectral large sieve cannot by itself activate the cross-level sign**.  Any successful theorem has to couple distinct d before the positive norm.

The same statement applies to mu(v) if v is separately normed.

## T07 — necessary cross-level kernel

After a common trace construction, a quadratic analysis that genuinely uses the sign must contain

`sum_{d1,d2} mu(d1)mu(d2) C(d1,d2)`

with nonzero off-diagonal `C(d1,d2)` for distinct levels.  A diagonal-in-d trace falls back to T06.

This yields the precise G872-RT theorem target: gain a fixed negative log on the raw `Q^2 H` signed aggregate before direct-sum positivity, so Route125 `H^-1` leaves `Q^2 L^-delta` after the fixed restoration budget.

No estimate of this strength was proved.

## T08 — ordinary varying-modulus Kuznetsov attempt

A single standard modulus-sum Kuznetsov formula would be attractive because its geometric modulus could be d.  But the physical coefficient of `S(h,b;d)/d` is not a scalar smooth c-weight.  It contains

- mu(d),
- the complete d-dependent centered Fourier vector B_d^circ,
- b modulo d,
- target/lift permutation C_d,
- `(h,s)=1`,
- v shell correlation and one-count labels.

Thus the exact packet is not a standard fixed-coefficient Kuznetsov modulus sum.  Expanding/eliminating B_d returns to the original reciprocal phase (T05).

Conclusion: no black-box standard varying-modulus Kuznetsov attachment.

## T09 — current PBK / reciprocity source audit

Current web/source check on 2026-09-01:

1. Hu--Petrow--Young, generalized PGL2 PBK, Forum Math. Sigma 14 (2026), e27, published 24 Feb 2026. Publisher statement confirms specified nonarchimedean local components, local newform projectors, pure-tensor spectral assumption, and an optimal large-sieve application for the families generated by the framework.
2. Humphries--Yang, `Rankin--Selberg Subconvexity via Spectral Reciprocity`, arXiv:2606.11451v1, June 2026. Current abstract/author record gives explicit GL2 x GL2 spectral reciprocity with conductor/local-vector control.

Neither is used positively for a G872 numerical estimate.  The audit found no theorem statement that accepts the rough dyadic squarefree level family with physical mu(d), modulus-dependent B_d^circ, v/lift correlation, short masked h packet, and both physical primes.

HPY's newform projector is therefore architecture evidence, not an identification with the physical mu(d) coefficient.

## T10 — top-shell mandatory test

Frozen G824 is now legal comparison evidence and still leaves the hard top shell, in particular v=1.  There the shell coefficient is literally mu(d).  Hence a cross-level route cannot hope that the v-sum/projector complement supplies the missing cancellation; it must already control

`sum_{d~Q}^{sf} mu(d) T_d^circ(C_d)`.

This is the cleanest hostile test for any proposed PBK/newform theorem.

## T11 — scalar Mertens no-attachment

Ordinary cancellation of sum mu(d) cannot be attached by partial summation because the coefficient T_d changes residue group, phase denominator, additive vector and spectrum with d.  No slowly varying scalar coefficient/variation bound exists.  Taking absolute values to create one would spend the sign first.

No Mertens saving is credited.

## T12 — diagnostics

Task-local `CHECKER.py` verifies:

- Kloosterman completion/uncompletion;
- direct-sum Mobius unitary invariance;
- shell sign factorization;
- exact centered zero mass.

Successful run:

```text
PASS completion-uncompletion cases=200 maxerr=7.448e-16
PASS direct-sum Mobius-unitary invariance trials=200
PASS shell sign factorization cases=599
PASS reduced-residue centering cases=5 maxerr=1.776e-15
G872 EXACT DIAGNOSTICS PASS (finite checks are diagnostic only)
```

## T13 — mathematical verdict before freeze

New proved content:

1. exact signed cross-level pretrace for the G828 packet;
2. exact direct-sum unitary no-go showing why positive per-level PBK cannot exploit mu(d);
3. exact completion/uncompletion loop;
4. necessary non-diagonal d1-d2 kernel criterion;
5. precise G872-RT logarithmic theorem target;
6. top v=1 mandatory test.

No current audited theorem proves the signed rough-level estimate.  This is a sharpened theorem interface / no-go, not an M2 closure.

M2 and binary Goldbach remain open.


## T14 — final validation / freeze / durable completion

Final task-owned validation completed:

- `python -m py_compile outputs/G872/CHECKER.py`: PASS; generated `__pycache__` removed.
- `python outputs/G872/CHECKER.py`: PASS; output preserved in `checker.txt`.
- control-byte scan over RESULT/TRACE/SOURCE_AUDIT: zero invalid control bytes.
- `git diff --check -- outputs/G872`: PASS.
- scoped `git status --short -- outputs/G872`: only the new task-owned directory.
- Local Shell secret scan over `outputs/G872/**`: zero findings.
- `RESULT.md` frozen read-only.
- frozen RESULT SHA-256:
  `b72d161ab844a16c0d30c5838055d181b6ffc6b73acbba1b974926d2b5a24876`.
- `RESULT.sha256` matches the frozen bytes.
- LWS durable child completion returned `durable_task_status=completed`, `legacy_task_state=COMPLETED`, completion ref
  `sha256:b72d161ab844a16c0d30c5838055d181b6ffc6b73acbba1b974926d2b5a24876`.

No file outside `outputs/G872` was written by this child.  No Lean/lake.  No push.  M2 and binary Goldbach remain open.
