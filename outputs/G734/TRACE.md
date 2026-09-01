# G734 TRACE — H4 unmatched auxiliary exceptional directions after global synchronization

Date: 2026-09-01  
Durable child: `goldbach-g734-260831`  
Logical session: `s_34636b711f84d49620827dd0`  
Write boundary: only `outputs/G734/`.

No Lean/lake command was used. No push was performed. The Goldbach target is fixed/adversarial throughout; no target averaging was introduced.

## T00 — bootstrap / durable binding

Started a new Local Shell durable logical session in Goal mode and bound the durable child `goldbach-g734-260831` to logical session `s_34636b711f84d49620827dd0`.

Read before substantive work:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G734.md`, SHA-256 `d34d1e2a08165fb64d1328aa46c5739137b9ccc43d1ffe8d2b432462b2365672`.

G734 is not STRICT BLIND. The task permits unfinished sibling outputs only as provisional planning evidence and forbids promoting them before freeze/hash validation.

## T01 — project inputs and provenance

Read the task-cited / necessary H4 ancestry independently.

Frozen/certified inputs:

- `synthesis/PARENT_ROUTE_357_hostile_certified_H4_exceptional_scale_sync.md`, SHA-256 `830cfb331f0b9a01c9cdc85348e4b4928364e5b431c805bc9cbcbaf15efa27e0`;
- `outputs/G716/RESULT.md`, SHA-256 `c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371`;
- `outputs/G567/RESULT.md`, SHA-256 `bc59b4a21412000c7696251a7da7852369ef588a53c647623d5ac639f806bf66`;
- `outputs/G698/RESULT.md`, SHA-256 `1f849f643f06a749b3c7e8348f337d3c4db9a2aa2be568397e33d793b4ac7565`.

Task-cited comparison/anatomy source:

- `outputs/G709/RESULT.md`, current SHA-256 `7086b9e2bc5c38fb68b00c8d40ae2f58b770992286651f97e664b2c2989465f6`.

G716 had already hostile-audited G709 and found a reproducibility defect: G709 TRACE claims a repaired frozen hash `4ed52b...` that is not the current disk artifact, while current RESULT/sidecar remain `7086...`. G734 therefore uses G709 only for candidate anatomy and relies on frozen G716 for the primitive-label / imprimitive-lift repair.

## T02 — primary-source audit

Primary sources were opened directly for every positive theorem use.

- Ford–Maynard–Tao, *Chains of large gaps between primes*, preserved text `outputs/G699/sources/ford_maynard_tao_1511.04468.txt`, SHA-256 `91cb1390b7c85026c973d27bf1ca890029e0c9d3b94ea05565f6295069398803`.
  - Used only for the standard Landau–Page uniqueness statement: under a common conductor cutoff there is at most one primitive real quadratic near-one exceptional label.
- KMT primary source `outputs/G699/sources/kmt_mainthms.tex`, SHA-256 `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`.
  - Directly checked the Möbius corollary proof and its use of the possible single exceptional real character.
- KMT primary source `outputs/G699/sources/kmt_linnik.tex`, SHA-256 `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`.
  - Checked the real/simple exceptional-zero alternative and zero-free-region usage.
- KMT primary source `outputs/G690/sources/kmt_src/multiplicative.tex`, SHA-256 `e40aabffe29a72de54ee4c898b803c13fd4cde0f2bee7cc973d0022fe3bd19f0`.
  - Checked the twisted-prime bound and the statement that the exceptional term is removable for all but possibly one nonprincipal real character.

No withdrawn/corrected result was used positively.

## T03 — exact primitive conductor algebra

Let `xi` be the primitive real quadratic projector label and let `d>1` be the squarefree product of selected dangerous odd mask primes. G716's hostile-certified mask ledger gives

`(d,q_xi)=1` and `eta_d = prim(xi psi_d)`.

Since primitive quadratic characters on coprime conductors multiply primitively,

`cond(eta_d)=q_xi d`.

This immediately gives the two unmatched cases.

### Projector-only

`xi=chi_*`, `eta_d!=chi_*`.

Then

`q_eta=q_* d>q_*`.

The projector transform is

`-L'(s-i tau,chi_*)/L(s+i tau,chi_*)`.

A simple real exceptional zero of `L(s,chi_*)` gives at most one near-one projector pole, and at `tau=0` its residue is exactly `-1`. Neither moving label is exceptional. Therefore the completed exceptional pole order is `1` on both short-v and long-v packets.

### Outer-only

`xi!=chi_*`, `eta_d=chi_*`.

Primitive conductor equality forces

`q_*=q_xi d`, hence `d=q_*/q_xi`.

Thus `d` is not a free mask label; it is the unique odd squarefree complementary conductor factor. Because dangerous-mask `d` is odd, the full 2-primary conductor lies in `q_xi`.

Consequences proved exactly:

- outer-only survives only if this complementary `d` divides the row's dangerous mask product `D_+(h)`;
- if `(D_+(h),q_*^odd)=1`, the row is absent;
- if `q_*` is `4` or `8`, no outer-only quadratic dangerous-mask descendant exists.

Pole count:

- short-v: only the moving `n` copy of `mu chi_*` is completed, so order `1`;
- completed long-v: both `n` and `v` carry `mu chi_*`, so order `2`;
- projector contributes no exceptional pole because `xi!=chi_*`.

These are pole ledgers only, not localized physical asymptotics.

## T04 — exact mask coefficient / orthogonality audit

For one dangerous odd prime `p`, the quadratic nonprincipal component of the excluded-residue mask has coefficient

`-(p-1)^(-1) psi_p(c_h a_h)`.

On dangerous support `p` does not divide `c_h a_h`, hence this coefficient is always nonzero. Character orthogonality therefore does not blanket-delete the one-sided branch.

For squarefree `d`, the exact coefficient is

`mu(d)/phi(d) * psi_d(c_h a_h)`

up to finite label-preserving local factors.

The total absolute mask mass has the exact Euler identity

`sum_{d|D_+} 1/phi(d) = D_+/phi(D_+)`.

This prevents a fake `2^{omega(D_+)}` loss but does not yield arbitrary-log smallness because small `d` can contribute constant-sized factors.

## T05 — quantitative zero-free / Deuring–Heilbronn audit

Route357 places the complete one-mask primitive conductor family in one Landau–Page uniqueness window. Thus every primitive label distinct from `chi_*` is nonexceptional in that window.

KMT's Möbius argument was inspected directly. For a fixed nonexceptional primitive label `theta` on a macroscopic variable `X_0`, choosing the source parameter at the edge `epsilon=(log X_0)^(-1/200)` gives the naked fixed-character estimate

`sum_{m<=3X_0} mu(m) theta(m) << X_0 (log X_0)^(-1/400)`

(up to the source's harmless `phi(q)/q` factor and its stated hypotheses).

This is a genuine fixed-log one-dimensional gain, but it is not promoted to a complete H4 branch deletion. The physical residue/remainder contains the fixed affine reflection `(c_h-a_hvn)` and material `tau`-localizers. Frozen G567 already establishes the relevant theorem-interface obstruction: separate one-dimensional cancellation of the factors does not bound their coupled fixed-target product.

The existence of `chi_*` can only strengthen zero repulsion for other labels. However, no directly audited Deuring–Heilbronn statement in this task was found whose hypotheses/conductor/height dependence can be inserted into the complete localized H4 functional to produce the required arbitrary-log deletion. Therefore G734 does not claim such a theorem.

## T06 — diagnostic checker

Created from scratch:

`outputs/G734/check_g734.py`

SHA-256 `505e094a332703afa4488fa574184d1c560781f415e1f2b83f77d922d62aefd3`.

It checks only finite conductor/pole bookkeeping; it is not an infinite proof.

Preserved rerun:

```text
G734 diagnostic: PASS
projector-only conductor checks: 60
outer-only legal coprime conductor splits: 28
pure-2 exceptional conductor absence checks: 2
quadratic excluded-residue nonvanishing checks: 148
pole ledger: {('match', 'short'): 2, ('match', 'long'): 3, ('projector_only', 'short'): 1, ('projector_only', 'long'): 1, ('outer_only', 'short'): 1, ('outer_only', 'long'): 2, ('none', 'short'): 0, ('none', 'long'): 0}
```

## T07 — RESULT production and pre-freeze validation

Wrote self-contained `outputs/G734/RESULT.md`.

Independent pre-freeze `certutil -hashfile` returned

`e07837449a555f658af52bf5c13e7da4e476cff5a7404c1828f899d0b94eb8cf`.

`git diff --check -- outputs/G734` was clean. `git status --short -- outputs/G734` showed only the new untracked `outputs/G734/` directory.

## T08 — continuation / administrative closeout

The first web turn ended after RESULT creation but before protocol closeout. The user sent `continue`; the same durable logical session was resumed/taken over without changing the mathematical artifact.

Closeout sequence after this TRACE is written:

1. re-run checker and independent RESULT hash;
2. freeze RESULT read-only;
3. write `RESULT.sha256` from the frozen bytes;
4. verify sidecar against a fresh hash and confirm read-only state;
5. scope-validate with `git diff --check` / `git status --short` limited to `outputs/G734`;
6. run Local Shell secret scan on `outputs/G734`;
7. mark the durable Goal plan complete;
8. call official LWS `child-complete goldbach-g734-260831 --completion-ref sha256:<RESULT hash>`;
9. finish the durable logical session.

Final completion evidence is appended below after those steps succeed.

## T09 — final freeze / scope / secret / durable completion evidence

Final frozen `RESULT.md` SHA-256:

`E07837449A555F658AF52BF5C13E7DA4E476CFF5A7404C1828F899D0B94EB8CF`.

Validation after freezing:

- Windows read-only attribute: `True`;
- `RESULT.sha256` contains `e07837449a555f658af52bf5c13e7da4e476cff5a7404c1828f899d0b94eb8cf  RESULT.md`;
- independent `certutil -hashfile` returned the same hash;
- `git diff --check -- outputs/G734`: clean;
- `git status --short -- outputs/G734`: `?? outputs/G734/` only;
- child-owned directory contains exactly `check_g734.py`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`;
- Local Shell secret scan on `outputs/G734/**/*`: no findings.

Official LWS completion command:

`python -m lws child-complete goldbach-g734-260831 --completion-ref sha256:E07837449A555F658AF52BF5C13E7DA4E476CFF5A7404C1828F899D0B94EB8CF --json`

returned:

```json
{
  "child_task_id": "goldbach-g734-260831",
  "durable_task_status": "completed",
  "completion_ref": "sha256:E07837449A555F658AF52BF5C13E7DA4E476CFF5A7404C1828F899D0B94EB8CF",
  "generation": 0,
  "protocol_revision": 1,
  "legacy_task_state": "COMPLETED"
}
```

No prompt replay or spawn reconciliation was required.

Final mathematical classification remains: partial positive structural deletion / exact one-sided pole-and-conductor classification; unmatched localized H4 functionals are not all deleted. H4 remains OPEN. Binary Goldbach remains OPEN.
