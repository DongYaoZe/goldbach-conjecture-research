# G741 TRACE — M2 prime-boundary plus composite-core recombination

Date: 2026-09-01
Durable child: `goldbach-g741-260831`
Logical session: `s_5e04628125262c2e986b9106`

## T00 — protocol, task, durable session

Read first:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G741.md`, SHA-256 `23eca2418be3e544c35d5a6e2a7786b64d4c0f17fb87ec9382b357f50a3b4710`.

The task is not STRICT BLIND. It asks for an exact recombination of the two surviving branches in frozen G712: the gcd-one squarefree-composite core and the prime reduced-modulus boundary.

A new Local Shell MCP Goal session was started. The first guessed current-date durable id `goldbach-g741-260901` was not registered. The adjacent batch id

`goldbach-g741-260831`

bound successfully to session `s_5e04628125262c2e986b9106`.

No Lean/lake. No push. Writes are confined to `outputs/G741`.

## T01 — frozen starting evidence

Read frozen G712:

- `outputs/G712/RESULT.md`, SHA-256 `8298700637e4c7f304dfab5b03a73ecb580f293074c209b90b190b281dd58dca`;
- `outputs/G712/TRACE.md`, SHA-256 `86fd631bffd0b96cb81b322374b57f53d5a059ff5eb48b7cf136163cb3149233`.

Also read the parent candidate synthesis `PARENT_ROUTE_365_candidate_M2_centered_composite_state_collapse.md`, SHA-256 `a13699640281876b5007f1b7dc4e3709bb004f24d61100e559fd782012f3c75c`, only as a compact restatement of frozen G712.

The current `outputs/G696/RESULT.md` was checked operationally and is not read-only and has no `RESULT.sha256`; it therefore remains provisional evidence and is not used as a certified proof input in G741.

Adjacent G739/G740 task packets were inspected for planning context, but their output directories did not yet exist at the time of G741's audit. No sibling result was used.

## T02 — exact G712 kernel

Let

- `q` be squarefree composite in the near-primitive M2 common-frequency packet;
- `0<j<q` be the material physical frequency;
- `g=(q,j)`;
- `d=q/g`;
- `M=N-jp_1p_2`;
- `E_m(M)=1_{m|M}-1/phi(m)`.

Frozen G712 proves, modulo its already-certified arbitrary-log conductor-lift tail, that the reassembled composite-primitive-conductor packet is exactly

`F(q,j;M) = mu(q) 1_{g=1} E_q(M)
             + 1_{g>1, d prime} phi(g)^(-1) E_d(M).`

The first summand is the gcd-one squarefree-composite physical core. The second is the prime reduced-modulus boundary. Every `g>1`, composite-`d` interior already cancels in the G712 state sum.

The task asks whether these two remaining terms themselves hide another exact cancellation.

## T03 — Möbius inclusion-exclusion of the gcd-one core

Because `q` is squarefree,

`1_{(q,j)=1} = sum_{a|(q,j)} mu(a)`

and

`mu(q) mu(a) = mu(q/a)`

for every `a|q`. Therefore pointwise in `(q,j)`

`mu(q) 1_{g=1} E_q(M)
 = E_q(M) sum_{a|g} mu(q/a).`

Now split the divisor `a` according to whether `q/a` is prime or composite.

### Prime-quotient uniqueness

If `a|g=(q,j)` and `q/a` is prime, then necessarily

`a=g` and `d=q/g` is prime.

Proof: since `a|g|q`, `g/a` divides the prime `q/a`. Thus `g/a` is either `1` or `q/a`. The second case gives `g=q`, hence `q|j`, impossible because `0<j<q`. Therefore `a=g`.

Consequently the gcd-one core has the exact decomposition

`mu(q)1_{g=1}E_q
 = sum_{a|g, q/a composite} mu(q/a) E_q
   - 1_{g>1,d prime} E_q.`

The second term is the unique prime-quotient term that can interact algebraically with the G712 prime boundary.

## T04 — exact core/boundary recombination theorem

Add the G712 boundary. The combined kernel becomes

`F(q,j;M)
 = S_comp(q,j;M)
   + 1_{g>1,d prime} [ phi(g)^(-1) E_d(M) - E_q(M) ],`

where the remaining signed composite-quotient shell is

`S_comp(q,j;M)
 = E_q(M) sum_{a|g, q/a composite} mu(q/a).`

Since `q=gd` is squarefree, `phi(q)=phi(g)phi(d)`. Hence the bracket simplifies exactly:

`phi(g)^(-1)E_d - E_q
 = phi(g)^(-1) 1_{d|M} - 1_{q|M}.`

All explicit centering constants `1/phi(d)` and `1/phi(q)` cancel.

Now use the fixed-target geometry. Because `g|j`,

`M=N-jp_1p_2 == N (mod g)`.

Also `(g,d)=1`. Therefore

`1_{q|M}=1_{g|N} 1_{d|M}`.

This gives the sharp target-sensitive form

`F(q,j;M)
 = S_comp(q,j;M)
   + 1_{g>1,d prime}
     ( phi(g)^(-1) - 1_{g|N} ) 1_{d|M}.`

This is the main G741 exact theorem.

Interpretation: there is a genuine second exact cancellation, but it cancels only the *centering constants*. The irreducible mismatch is that the boundary asks only for `d|M`, whereas the prime-quotient term extracted from the composite core asks for the stronger `gd=q|M`. The missing `g`-divisibility is exactly the residual shell.

## T05 — no full Möbius/Ramanujan cancellation

For prime `d`, the classical elementary Ramanujan identity is

`1_{d|M} = (1+c_d(M))/d`,

where `c_d(M)=d-1` if `d|M` and `-1` otherwise. Hence the residual prime shell is exactly

`1_{g>1,d prime}
 (phi(g)^(-1)-1_{g|N}) (1+c_d(M))/d.`

Thus it is not a pure nontrivial Ramanujan mode: even after the centered constants have canceled, an actual incidence/constant-plus-Ramanujan shell remains.

There is no pointwise full cancellation unless either the incidence is absent or the coefficient vanishes.

For `g>1`,

`phi(g)^(-1)-1_{g|N}=0`

can occur only when `g|N` and `phi(g)=1`, hence `g=2`. Since the Goldbach target `N` is even, the `g=2` prime correction vanishes identically and is absorbed into `S_comp`. For generic `g>2` it does not vanish.

On the clean target-coprime root `(q,N)=1`, every `g>1` satisfies `g not| N`, so the residual prime shell is simply the positive incidence

`phi(g)^(-1) 1_{d|M}`.

Therefore no surviving Möbius sign remains on that boundary shell after exact recombination. Any further cancellation must be analytic and cross-shell, not an algebraic state identity.

## T06 — exact non-cancellation witness

The checker preserves an explicit finite unit-style witness:

`N=104, q=15, j=3, g=3, d=5, p1=11, p2=13`.

Then

- `(N,q)=1`;
- `(p1 p2,q)=1`;
- `M=N-jp1p2=-325`;
- `5|M` but `15 not| M`.

The residual prime correction is

`(1/phi(3)-0) * 1 = 1/2`.

So an exact identity asserting complete prime/composite cancellation is false even on a target-coprime/unit configuration. This finite witness is diagnostic; the general no-cancellation statement follows from the exact formula in T04.

## T07 — structure of the signed composite shell

The first term

`S_comp = E_q(M) sum_{a|g, q/a composite} mu(q/a)`

is the precise signed shell that survives from Möbius inclusion-exclusion.

At fixed exact `g=(q,j)` it specializes to:

1. `g=1`, `q` composite: coefficient `mu(q)` — the original gcd-one core;
2. `g>1`, `d=q/g` composite: coefficient `0` — the already-known G712 composite-reduced-modulus cancellation;
3. `g>1`, `d` prime: coefficient `+1` — the compensating composite quotient shell needed after the unique prime quotient is paired with the boundary.

Thus G741 does not manufacture a new signed family on the already-canceled composite interiors. It gives an exact alternative decomposition of the two G712 survivors into

- one Möbius composite-quotient shell carrying `E_q(M)`;
- one target-sensitive *uncentered* prime incidence shell.

This is sharper than estimating the original core and boundary independently.

## T08 — analytic implication and scope

The recombination does not prove an extra logarithm by itself.

It does show exactly where any future gain can and cannot come from:

- not from cancellation of the local `1/phi(d)` centerings — those already cancel algebraically;
- not from a hidden Ramanujan identity on the prime boundary — the residual contains `1+c_d(M)`;
- not from a Möbius sign on the clean prime boundary — on `(q,N)=1` the residual is positive `1/phi(g)`;
- potentially from joint cancellation between the signed composite-quotient shell and the target-sensitive prime-incidence shell before any positive norm, or from a direct theorem for either shell with enough logarithmic saving.

All Route249/G571 descendant masks, physical one-count frequency, root-number/Möbius signs that genuinely remain, and conductor-tail restoration from G712 must be retained by such a theorem. G741 does not claim that an arbitrary bounded coefficient replacement preserves the identity.

No external analytic theorem is used positively in G741. The new result is elementary exact algebra built on frozen G712, so no additional primary-source theorem import is needed.

M2 remains OPEN. Goldbach remains OPEN.

## T09 — finite diagnostics

`outputs/G741/checker.py` tests the exact identities with rational arithmetic. The first implementation was unnecessarily expensive and twice triggered a Local Shell gateway 502 before returning output. It was replaced by an equivalent pre-sieved deterministic checker. One checker-only typo `(g,d)==1` in the explicit witness assertion was repaired to `gcd(g,d)==1` before the passing run.

Final checker output:

```text
recombination_checks=108225
prime_quotient_uniqueness_checks=639
ramanujan_residual_checks=15975
explicit_nonzero_residual=(N=104,q=15,j=3,g=3,d=5,p1=11,p2=13,residual=1/2)
full prime/composite cancellation: REFUTED pointwise
all checks: OK
```

The finite checks are diagnostic only; T03--T05 are exact proofs.

## T10 — classification

- frozen G712 two-branch state collapse: **imported frozen proved structural input**;
- G696 ordinary-principal discussion: **provisional only; not used as proof**;
- prime-quotient uniqueness: **proved_lemma**;
- Möbius inclusion-exclusion recombination: **proved_lemma**;
- exact cancellation of all explicit prime-boundary/core centering constants: **proved_lemma**;
- residual target-sensitive shell `(1/phi(g)-1_{g|N})1_{d|M}`: **proved_lemma**;
- Ramanujan rewrite `(1/phi(g)-1_{g|N})(1+c_d(M))/d`: **proved_lemma**;
- complete prime/composite cancellation: **refuted**;
- `g=2` prime correction vanishes for even N: **proved special case**;
- target-coprime boundary becomes positive `phi(g)^(-1)1_{d|M}`: **proved special case**;
- extra logarithm / whole M2 deletion: **open**;
- binary Goldbach: **OPEN**.

No Lean/lake. No push.

## T11 — final freeze and durable completion

Final pre-freeze checker rerun passed with the ledger recorded in T09. Strict UTF-8 validation found zero replacement characters, trailing-whitespace lines, or tabs in RESULT.md, TRACE.md, and checker.py. Scoped git status remained only `?? outputs/G741/`, `git diff --check -- outputs/G741` was clean, and Local Shell secret_scan over `outputs/G741/**` returned zero findings.

`RESULT.md` was frozen read-only and `RESULT.sha256` was written. Frozen RESULT SHA-256:

`98F67DAAC7F52F9D290A3662E9D1987028AECE3DC1894B1B67F75D1C303186FF`

Durable completion succeeded for `goldbach-g741-260831` with status `completed`, legacy state `COMPLETED`, generation 0, protocol revision 1, and completion ref `sha256:98F67DAAC7F52F9D290A3662E9D1987028AECE3DC1894B1B67F75D1C303186FF`.

No Lean/lake. No push.
