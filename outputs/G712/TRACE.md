# G712 TRACE

Date: 2026-08-31
Durable child: `goldbach-g712-260831`
Logical session: `s_2d6db62bca37f0303653b9e0`

## T01 — task/protocol read and durable binding

Read `tasks/G712.md` and `00_RESEARCH_PROTOCOL.md` first.

Task requirements recorded:

- strict blind versus active G696 until a provisional freeze;
- fixed adversarial even N, no target averaging;
- preserve physical Möbius/kappa/root-number signs until legal cancellation;
- derive a composite-conductor h-Poisson/common-frequency packet with CRT and descendants;
- seek one fixed logarithm or produce a sharp no-go/target;
- no Lean/lake, no push;
- only write under `outputs/G712`;
- freeze RESULT read-only, write SHA sidecar, scope-validate, secret-scan, durable-complete.

Started new Goal-mode logical session `s_2d6db62bca37f0303653b9e0` and bound

`goldbach-g712-260831 -> s_2d6db62bca37f0303653b9e0`.

The first `child-bind-session` invocation incorrectly supplied unsupported `--json`; it failed without side effects. Re-running the exact command without `--json` succeeded.

## T02 — strict blind fence

Before provisional freeze, explicitly did not read:

- `outputs/G696/**`;
- G696-derived synthesis.

Blind source/project ancestry read included hostile-certified or independently audited M2 routes/results:

- Route194 conductor-critical repair;
- Route201 primitive divisor projector;
- Route204 Gauss/root-number reassembly no-free-lunch;
- Route206 polylog conductor-lift compression;
- Route237 proper-projector tail;
- Route243 fixed-small-m Poisson packet;
- Route249 repaired common-frequency descendant geometry;
- Route255 fixed-m=3 diagnostic;
- Route324 repaired grouped-semiprime Bettin–Chandee attachment;
- Route327 Möbius-modulus reciprocal target;
- G448, G450, G517, G535, G547, G566, G571, G580.

Primary-source/interface text inspected directly before positive use/comparison:

- cached Assing–Blomer–Li `Uniform Titchmarsh divisor problems` TeX under `outputs/G580/sources/abl/`;
- cached Murty–Vatwani / Granville–Shao primary text was inspected when checking the provenance of the target-uniform Möbius/Mertens comparison, although the new G712 selector lemma does not depend on those external theorems.

No sibling G696 content was used during this stage.

## T03 — blind common-frequency derivation

Balanced M2 scales fixed:

`Q=N^(1/2)`, `H=N^(beta-1/2)`, `P=N^(beta/2)`, `J=Q/H`, with `P^2=QH` and `JP^2=Q^2=N`.

Starting from exact conductor decomposition `q=rs` and the primitive projector divisor `v|r`, wrote `r=vd`. Legal h-Poisson gives

`d | N - s v k p1 p2`.

Defined the physical frequency

`j=s v k`.

Then exactly

`q=s v d`, `Hk/d=Hj/q`, hence `j~J`, and the incidence is

`d | N-j p1 p2`.

On unit support `(d,k)=1`, giving the exact gcd recovery

`(q,j)=s v`.

This independently identified the conductor lift and projector divisor only through their product in the physical common-frequency coordinate.

## T04 — blind truncated conductor-state selector

For fixed physical `(q,j)`, put `g=(q,j)` and `d=q/g`. Each clean conductor/projector state is indexed by `s|g`, with

`v=g/s`, `r=q/s=(g/s)d`.

The state coefficient is `mu(r)/phi(g)`. Therefore the composite-primitive-conductor subfamily has the exact truncated coefficient

`mu(q)/phi(g) * sum_{s|g, s<=Y, q/s composite} mu(s)`

with `Y=L^B` from the hostile-certified lift compression.

Key guardrail recorded: this divisor selector is physical structure and may not be replaced by an arbitrary bounded coefficient before the conductor states have been reassembled.

## T05 — blind absolute-switching no-go

At the common-frequency level, positive divisor switching for fixed `(j,p1,p2)` gives at most a divisor-count factor for `q|N-jp1p2`. But the outer lengths satisfy the exact conservation law

`J*P^2=Q^2=N`.

Thus literal prime supports give only the natural `Q^2 L^-2 N^o(1)` before the Route125 macroscopic positive logarithm; physical restoration reaches `N/L * N^o(1)`, not `o(N/L)`.

Largest-prime-factor decomposition `q=v ell`, `ell=P^+(q)`, was also audited. At one fixed-power dyad `ell~R`, prime density gives `Q/log R ~ Q/L`, but there are `~L` ordinary dyadic largest-prime scales in an unrestricted fixed-power range. Triangle/positive restoration spends the same logarithm. This is a no-go for that positive architecture, not a lower bound for the signed sum.

Direct inspection of ABL primary TeX confirmed the familiar interface mismatch: their moving modulus variables carry smooth gamma weights; an arithmetic Möbius coefficient on those moving Kloosterman modulus variables is not a literal arbitrary-coefficient slot in the published Type-II theorem.

## T06 — blind finite diagnostics

A first temporary exact checker (without SymPy, after one failed attempt because SymPy is not installed in the LocalShell Python environment) verified thousands of finite squarefree states for:

- state coefficient identities;
- common-frequency/gcd identities;
- descendant schematic identities.

The failed SymPy import had no project-file side effects.

## T07 — blind provisional freeze

Created `outputs/G712/PROVISIONAL.md` containing the independent blind derivation/no-go.

Froze it read-only and wrote `PROVISIONAL.sha256`.

Frozen provisional SHA-256:

`DDB70DD32E281D9DED8CEB95EDBCF47D9A134FC92D9DB104AA7EFF7A01DC57A6`

Only after this point was the blind fence lifted.

## T08 — post-unblinding G696 comparison

Read `outputs/G696/RESULT.md`, SHA-256

`A5D822B476709932CDCC3124F8B50B38BED3B67ED347F8C34589A9C82D3FC814`.

Agreement with blind G712:

- no surviving lift `mu(s)` after exact induced-Gauss factorization;
- h-Poisson before positivity;
- common frequency is lift times projector divisor times Poisson frequency;
- common scale `Q/H`;
- reduced incidence `q/(q,j)|N-jp1p2` on the clean layer;
- exact statewise principal centering;
- one extra centered logarithm remains open.

G696 also supplies the separately proved/literature-dependent deletion of its ordinary principal baseline. G712 does not use that external theorem as proof of its new algebraic selector lemma.

## T09 — new post-blind exact full-state collapse

The blind truncated selector suggested extending the state sum to all `s|g` using Route206's arbitrary-log lift-tail theorem. For the full divisor lattice, derived

`sum_{s|g, q/s composite} mu(q/s)`.

Because q is squarefree, `mu(q/s)=mu(q)mu(s)`.

Exact cases:

1. `g=1`, q composite: only `s=1`, result `mu(q)`.
2. `g>1`, `d=q/g` composite: every `q/s` is composite, so the full Möbius divisor sum is zero.
3. `g>1`, d prime: only `s=g` is excluded (it gives primitive conductor d prime); the remaining sum is `-mu(q)mu(g)=+1`.

Thus the complete composite-conductor state selector is exactly

`mu(q) 1_{g=1,q composite} + 1_{g>1,d prime}`.

After applying the exact statewise principal centering, this becomes the physical decomposition

- gcd-one squarefree-composite core:
  `mu(q)(1_{q|M}-1/phi(q))`;
- prime reduced-modulus boundary:
  `phi(g)^(-1)(1_{d|M}-1/phi(d))`, `d=q/g` prime;
- no `g>1` composite reduced-modulus interior.

This is the principal new G712 lemma.

## T10 — preserved exact checker

Wrote `outputs/G712/checker.py` and ran it, preserving `checker.out`.

Final exact diagnostic output:

```text
G712 EXACT DIAGNOSTICS PASS
composite-selector states checked = 76229
state/common-frequency identities checked = 36582
selector: g=1 composite q -> mu(q); g>1,d prime -> +1; g>1,d composite -> 0
finite checks are diagnostic only
```

These finite checks only test signs/state identities. They do not prove any infinite analytic estimate.

## T11 — descendant guardrail

Retained hostile-certified Route249/G571 exact descendant coordinate separately:

`q=a m t c r0`, `j=amk~J`, `a r0|N-jp1p2`, with corrected

`(q/(tc),j)=am`.

Did not identify the descendant label `m` blindly with either conductor lift `s` or primitive projector divisor `v`. The conductor-state collapse is applied locally inside the reduced squarefree primitive-character modulus after the certified descent. A successor theorem must be uniform over the full `(a,m,t,c)` family and preserve all exact signs and localizers.

## T12 — final theorem target

The new state collapse does not remove the gcd-one composite core. Absolute divisor switching remains critical. Therefore the sharp remaining interface is a centered signed theorem on the gcd-one squarefree-composite core plus the prime reduced-modulus boundary.

In the G696/G679 counting normalization, after fixed restoration logs are explicitly charged, any fixed extra negative logarithm beyond the two natural prime-density logs suffices, schematically

`C0(N)+Cpb(N) << Q^2 L^(-2-delta)`

for some fixed `delta>0`; a clean one-log target is `Q^2 L^-3`.

No audited current theorem proves this.

## T13 — RESULT write and pre-freeze audit

Wrote self-contained `outputs/G712/RESULT.md`.

Before freeze, caught and repaired two transcription/draft artifacts:

- one protocol SHA typo;
- one malformed draft equality in the factorization paragraph.

A second audit found and corrected the remaining malformed `q=srv/r` transcription to the exact `q=sr=s(vd)=svd`.

Searched RESULT for draft markers `incorrect`, `TODO`, `FIXME`, the bad SHA substring, and `srv/r`; none remained.

No mathematical verdict changed during these text repairs.

## Pending finalization at this TRACE write

Still to perform after this write:

- mark plan write step complete;
- freeze RESULT read-only;
- compute/write final RESULT SHA-256;
- secret scan;
- git/scope validation;
- LWS `child-complete` with immutable hash;
- post-completion hash recheck;
- finish Goal/session.

No Lean/lake command has been run. No push has been performed. No file outside `outputs/G712` has been written by this child.

## T14 — freeze/hash/scope/secret validation

Final `RESULT.md` was set read-only. Final pre-completion SHA-256:

`8298700637E4C7F304DFAB5B03A73ECB580F293074C209B90B190B281DD58DCA`

`RESULT.sha256` agrees exactly. `PROVISIONAL.md` remains read-only with its original blind hash.

Final child directory before durable completion contains:

- `PROVISIONAL.md` (read-only);
- `PROVISIONAL.sha256`;
- `RESULT.md` (read-only);
- `RESULT.sha256`;
- `TRACE.md`;
- `checker.py`;
- `checker.out`.

Secret scan over the child directory returned **0 findings**.

Scoped git status shows only the new untracked `outputs/G712/` child directory. Other untracked `outputs/Gxxx/` directories are concurrent sibling work and were not modified by G712.

No Lean/lake was run. No push was performed.

## T15 — durable completion

LWS `child-complete` returned:

`goldbach-g712-260831 status=completed completion_ref=outputs/G712/RESULT.md#sha256=8298700637E4C7F304DFAB5B03A73ECB580F293074C209B90B190B281DD58DCA`

The immutable RESULT was not modified after the completion reference was generated.
