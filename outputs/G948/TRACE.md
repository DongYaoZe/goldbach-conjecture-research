# G948 TRACE

Date: 2026-09-01
Task: `G948`
Durable session: `s_20fd0e768c14aa6c9dacfcff`

## Scope and protocol

- Fixed adversarial sufficiently large even Goldbach target `N` throughout.
- Read `tasks/G948.md` and `00_RESEARCH_PROTOCOL.md` before substantive work.
- No STRICT BLIND fence applies to G948.
- No Lean/lake. No push.
- Writes confined to `outputs/G948`.
- No external theorem is used positively in the new G948 estimate.
- Goldbach is not claimed solved.

## Dependency chronology

Initial pass read the Wave35 ordinary H4 frontier and the frozen G885 result.  At that point G943/G944/G945/G946/G947 were not all returned, so no unfinished sibling was promoted.

On continuation, G943, G945 and G947 were rechecked.  G943/G945 had become read-only/hash-valid but are exceptional-branch results and are not premises of the G948 theorem.  G947 had become read-only/hash-valid and was used only after that dependency gate to sharpen the post-G948 Walsh frontier.

Hash/read-only validated positive inputs:

```text
G609  40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364
G612  6049aa6a830d87530ac4720eca6be03f324771c9c8b4d54915c196f9fca0aafe
G619  3d4ac2fff7a1a21e1fdbac6501ee77a0703079526ca140e4e468207510d5ac67
G672  60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966
G729  61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370
G834  48ab1c7801a7caa15163e9402d5e3c1a96621b7551fb22ac5c8e11459eff251b
G885  6dc6e32c27c72abc02fa7e762165662afc12f8b802ef39ddef6a3dfcc161b449
G947  d8fd2d669c142441a0fe7781342d75150599a6f487b8a641598976d902235f27
```

Protocol hash:
`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Task hash:
`10a6d8a9a904de0e9762dd72df58bf01eee69cb6ddf774a54891bd439f992dca`.

## Mathematical search chronology

### 1. Tested the obvious large-target-gcd idea

The first candidate was to use the natural decay in `q=de`.  A search of G672 showed that the old frontier already had a fixed-power deletion `de>=Y^eta`, so merely repeating that observation would not be new.

### 2. Checked whether the surviving `1/(de)` scale is physical

Read G612 around its target-gcd state bound.  It proves, absolutely and without Möbius cancellation,

`|T_{tau;d,e}| << Y/(de) L^{O(1)}`.

Read G672's restoration section.  It explicitly preserves `1/(de)` until the target-state sum and bounds the complete state mass by `prod_{p|c}(1+2/p)`, avoiding `tau(c)` or generic `N^{o(1)}` at logarithmic precision.

This made a logarithmic tail theorem legal.

### 3. Derived the reciprocal two-assignment Rankin tail

For `de>=H`, inserted `(de)^theta H^-theta`.  Enlarging to all disjoint squarefree assignments of each target prime produces exactly the local three-state Euler factor

`1 + p^(-1+theta) + p^(-1+theta)`.

Thus

`sum_{legal,de>=H} 1/(de) <= H^-theta prod_{p|c}(1+2p^(-1+theta))`.

No sign is used.

### 4. Converted the Euler product to fixed logs

Set `L=log N`, `ell=log L`, `theta=1/ell`.

Split target primes at `L^2`.

- For `p<=L^2`, `p^theta<=e^2` and the crude harmonic sum gives total logarithm `<=2e^2(1+2ell)`.
- For `p>L^2`, `p^(-1+theta)<=p^-1/2<L^-1`.  Since `|c|<=N^C_c`, there are at most `C_c L/(2ell)` such prime divisors, contributing at most `C_c/ell` to the logarithm.

Hence the Euler product is `<<_{C_c} L^(4e^2)`, recorded coarsely as `<< L^30`.

### 5. Chose the subpower cutoff

For final `A`, after the G609 material-frequency/tensor/localizer budget is fixed, let `C_phys` be the complete fixed restoration exponent.  Choose

`D_A>A+C_phys+35`

and

`H_A=exp(D_A (loglog N)^2)`.

Then

`H_A^(-1/loglog N)=L^-D_A`,

and the complete material target-gcd tail is `<<XY L^(C_phys+30-D_A)`.  Add the already-certified central/far Fourier errors to obtain `O_A(XY L^-A)`.

This is a new theorem because `H_A=N^o(1)` is eventually much smaller than every fixed positive power `Y^eta` on the strict macroscopic H4 bulk.

### 6. Integrated with G672

The target-gcd survivor can now impose

`de < H_A`

in addition to G672's ratio condition

`d/e < (E0^2/Y) (log(Y/de))^(2B)`.

The q-tail deletion is positive and therefore compatible with the earlier target-sieved ratio deletion without spending the surviving `mu(e)` or the two residual Möbius signs.

### 7. Rechecked the Walsh frontier after G947 froze

G947 proves the prime-transfer involution and the exact Walsh-Fourier factorization.  After the new q-tail deletion, G947's Gate B need only be solved for `1<q<H_A`.

Derived the center identity

`sum_{e|q} mu(e) log(e k2) = 1_{q=1} log k2 - Lambda(q)`

for squarefree q.  This confirms the sharp residual obstruction: q=1 and prime q=p remain.  In particular p=2 prevents claiming a full parity break from the tail theorem.

## Failed / rejected routes

- **Large `de>=Y^eta` as a new result:** rejected because frozen G612/G672 already prove it.
- **Treat `tau` as pointwise extra oscillation:** rejected by frozen G612/G619 gauge no-go; G948 uses only the actual integrated/absolute Fourier ledger.
- **Top-Walsh averaging alone:** rejected after G947 froze; the prime cube q=p is first order and leaves `-log p` at the Fourier center.
- **Ratio-cell prime-transfer telescoping:** inspected conceptually, but full cell restoration returns the exact logarithmic first difference rather than annihilating it.  No claim from this route is used.
- **Target averaging / dense descendant targets:** forbidden for the fixed-N theorem and unnecessary.

## Sign chronology

G948-B obtains its gain by a positive reciprocal tail before using any physical sign.  It does not spend:

- surviving target-gcd `mu(e)`;
- residual `mu(E1)mu(n2)`;
- outer `mu(u)` or primitive-collapse `mu(g)`;
- kappa/orientation/root-number signs;
- top-Walsh signs.

After restricting to `de>=H_A`, the proof takes absolute values and never later claims cancellation from those signs on the deleted family.

## External-source status

No new external theorem is used positively.  The G948 proof consists of exact/frozen project envelopes plus elementary Rankin and Euler-product inequalities.  Therefore no new primary-source correction/withdrawal audit is required for the positive G948 theorem.

## Diagnostics and completion plan

`CHECKER.py` verifies the finite three-way Euler product, Rankin tail inequality, threshold identity, and squarefree center Walsh identity.

Before freeze:

- run CHECKER;
- write CHECKER.txt;
- scan owned files for trailing whitespace/control characters;
- run scoped `git status` / `git diff --check` where applicable;
- run a task-local credential-pattern secret scan;
- freeze RESULT read-only;
- write `RESULT.sha256`;
- verify the sidecar against the frozen file;
- mark the durable session complete.

## Final mathematical status

New: arbitrary-log deletion of all legal ordinary-H4 target-gcd states

`de >= exp(D_A (loglog N)^2)`.

New integrated survivor:

`de < H_A` plus G672's ratio condition and exact selectors.

Still open:

- q=1 fixed-master reflection;
- q=p<H_A prime-transfer commutator;
- composite small-q higher-Walsh material remainder;
- whole H4;
- binary Goldbach.

## Pre-freeze validation record

- `CHECKER.py`: PASS; 16,899 finite Rankin-tail checks plus exact Euler-product, threshold, and Walsh-center diagnostics.
- task-local UTF-8/control-character scan: PASS.
- trailing-whitespace scan: PASS.
- credential-pattern secret scan: PASS; recorded in `SECRET_SCAN.txt`.
- scoped `git status --porcelain=v1 -- outputs/G948`: only the owned untracked task directory.
- scoped `git diff --check -- outputs/G948`: PASS.
- no Lean/lake; no push.

RESULT is ready for read-only freeze and SHA-256 sidecar generation.

## RESULT freeze receipt

- frozen RESULT SHA-256: `e6b7ae90a1d4cfaac19f3b7b34b9adb65fb3486e6ad69fb8fd8aaababc1db450`;
- `RESULT.md` verified read-only immediately after hashing;
- `RESULT.sha256` written and independently rehashed with the same digest.
