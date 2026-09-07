# G965 TRACE

Date: 2026-09-01
Task: `G965 - Concrete theorem target at a=1.7509`
Target: one fixed adversarial sufficiently large even integer `N` throughout.

## T01 — task/protocol gate

Read `tasks/G965.md` and `00_RESEARCH_PROTOCOL.md` before substantive work.

Task requirements recorded:

- repeat repaired fixed-`N` coefficient analysis at `a=1.7509`;
- quantify exact additional main-order saving beyond current two-Buchstab anatomy;
- isolate narrowest physical branch;
- no target averaging;
- preserve physical one-count and sign chronology;
- distinguish algebra/project input/literature/candidate/finite diagnostics;
- write only under `outputs/G965`;
- no Lean/lake, no push.

Task SHA-256 at gate:

`6872b6877e4f5bf3b4c17e305d829ac779af16cda5ee279bd6157c3488660ddf  tasks/G965.md`

Protocol SHA-256:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md`

## T02 — dependency search

Inspected nearby tasks/results and searched for the repaired fixed-N coefficient, two-Buchstab, `1.7509`, coefficient deficit, and branch language.

Relevant results located:

- G856 — frozen repaired full-support one-Buchstab coefficient and root near `1.7510558011...`;
- G898 — frozen second-Buchstab rational rectangle, root near `1.7510557131...`;
- G900 — prior reverse-sequence/double-sieve target at `1.7509`, using only a conservative root-bracket bound;
- G901 — current unfinished two-Buchstab safe-triangle candidate with explicit `8 x 8` interval core and point `1.7510548`.

At this gate `outputs/G958` through `outputs/G964` relevant to the new audit/optimization batch were absent. They were not treated as completed evidence.

## T03 — dependency status and hashes

Recorded hashes:

- `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5  outputs/G856/RESULT.md`
- `c34438930eb305c350d21791a92aa46aaf48511d206e7b4ab81d11007a9a866f  outputs/G856/verify_full.py`
- `546fbf0a2df6a923f5fe2b15730cb07b28fab182964ea2b38229c25f2d1d87d0  outputs/G898/RESULT.md`
- `a68458c556694ac64e642505cfbf2c63494e584ac82a9f75f3302d33fd1b19cf  outputs/G898/CHECKER.py`
- `3226480e5412589ee2bb5623fed8d0f000991e19207ad97185e66d3dc5403264  outputs/G901/RESULT.md`
- `ee4c53563b4fe79b54ca3ed7402c8678c6fbe07e8f9b1883a17500d97f699951  outputs/G901/cert_u5_rect.py`
- `52778aeaaebb60b57bc217a1f70121bf84c1c8a037642c7d113634c34cf45ee2  outputs/G901/polytope_check.py`
- `bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e  outputs/G806/sources/li_2026_published.pdf`
- `8567ad5b272d8e2fbad07db6bccacd6629905f3934d3a5ac03c39fb61abf270e  outputs/G806/sources/lichtman_2309.08522/src/primesAPGold2.tex`

Status firewall:

- G856 is frozen/project-verified in its own ledger.
- G898 is frozen but its RESULT explicitly requests an independent duplicate before parent theorem promotion.
- G901 is not frozen and explicitly labels its final restricted theorem candidate/pending hostile duplicate.

Therefore G965 maintains both a G898-only deficit and a sharper G898+rerun-G901-core ledger.

## T04 — primary-source read

Read the local primary Lichtman TeX directly.

Load-bearing statements checked:

- Well-factorable Type II proposition at lines 485--496;
- well-factorable convolution proposition at lines 1176--1194, with the literal `Q1,Q2,Q3` inequalities and fixed-target residue supremum;
- piecewise anatomy level and factorization proposition at lines 1353--1394.

Read/retained Runbo Li published primary PDF through the already-audited local copy; exact normalization is the fixed-target lower coefficient `1.9728`.

A fresh current-status web check on 2026-09-01 found:

- arXiv `2309.08522` still active under Jared Duker Lichtman's title *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*;
- Runbo Li's article still listed in *Mathematical Reports* 28(78) (2026), 1--2, 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`;
- no correction/withdrawal affecting the used interfaces surfaced in the targeted search.

This is a current negative-status search, not proof that no private correction exists.

## T05 — first numerical replay attempt and environment issue

Tried to import G856/G901 interval code through the hardened default Python. It failed because that environment lacks `sympy`/`mpmath`.

Did not install packages and did not weaken the certificate.

Located existing local Anaconda Python:

`D:\Program Files\anaconda\python.exe`

Verified it contains `sympy 1.14.0` and `mpmath 1.3.0`.

All interval replays below use that existing environment.

## T06 — repaired G856 coefficient at target

Set

`A = 17509/10000 = 1.7509`.

Reran `outputs/G856/verify_full.py::full_eval(A, panels=256)`.

Certified:

`K_856(A)-1.9728`

in

`[0.00142251603278613551760469623430043164073975850140211857204691460973546750626,
  0.00142251603293663977901733209695019974724086805428104396819902177016053566881]`.

This is the repaired one-Buchstab deficit before the new two-Buchstab modules.

## T07 — G898 replay

Loaded G898 `CHECKER.py` without modifying it and reran its certificate in Anaconda.

Rectangle/anatomy checks passed, including:

- `theta(t)-theta(s) >= 11/8000`;
- improved coverage `theta(t)-2s-t >= 3/400`;
- baseline coverage `theta(s)-s-2t >= 11/1600`;
- `F` parameter box inside `[1,3]`.

Certified:

`C2 in [2.8067109725980127096633699966079650109e-6,
        2.8067109725980129836279633797398603972e-6]`.

At `A=1.7509`, with `C(A)=-log(A-1)`, the G898 saving is

`[8.0407439541972074431810403143841495988e-7,
  8.0407439541972082280424561909302538894e-7]`.

G898-only residual:

`[0.0014217119583907157967818919886813386153508146439,
  0.0014217119585412200582730139929187613322809924503]`.

## T08 — G901 explicit core replay

Ran `outputs/G901/polytope_check.py` and `outputs/G901/cert_u5_rect.py` directly with Anaconda.

Exact support checker PASS.

The retained `8 x 8` core gives

`E901_core in [9.7912592109700121108654128327174615032e-6,
              9.7920084829643770787916485556994181793e-6]`.

The script also certified `Phi'(u)<0` on `[4,5]`, worst upper derivative approximately `-0.0011450255724607613`.

G965 does not promote G901's source theorem from this arithmetic rerun alone.

## T09 — disjointness and combined ledger

G901 retained first-prime support:

`1/9 <= s <= 147/1280 = 0.11484375`.

G898 first-prime support:

`393/2000 = 0.1965 <= s <= 79/400`.

Exact inequality:

`147/1280 < 393/2000`.

Therefore the two retained corrections are disjoint in the physical first exposed Buchstab prime and may be added without double subtraction.

Combined residual interval:

`[0.0014119199499077514197031003401256391971715078200,
  0.0014119206993302500461621485800860438707778351485]`.

Clean sufficient global successor target chosen:

`E_new > 0.001411920699330251`.

Conservative G898-only target:

`E_new > 0.001421711958541221`.

## T10 — exact newly exposed ratio collar

Reference point:

`Aref = 4377637/2500000 = 1.7510548`.

Lowering to `A=1.7509` newly makes bad exactly

`q^0.7509 < r <= q^0.7510548`.

In `L` coordinate:

`Uref = 1/Aref = 2500000/4377637`,

`UA = 1/A = 10000/17509`.

Thus collar:

`(2500000/4377637, 10000/17509]`

=`(0.5710843544131229, 0.5711348449368896]`.

Outer-weight measure:

`J_collar = 0.0002061313703290176632037217497881475563...`.

## T11 — narrowest Buchstab band in the collar

For this `L` range, `sigma(L)=2L-1`.

At target endpoint:

`2/A - 1 = 2491/17509 = 0.1422696898737792...`.

Hence collar-specific first-Buchstab band is

`2L-1 < s < 19/96`.

G901 retained core cannot reach the collar because its maximum outer `L` is

`(1+147/1280)/2 = 1427/2560 = 0.557421875`

which is less than the collar start `0.5710843544...`.

G898's `s` box lies near the top of the collar-legal first-prime band.

## T12 — collar-only obstruction

G898 saving restricted to the collar:

`[5.7855117889911830461276594688269531103e-10,
  5.7855117889911836108546300257979811318e-10]`.

Current combined-ledger collar coefficient increment:

`[0.0014133755361576153403552025027869306728946805940,
  0.0014133755364602072916908399433704072529029500185]`.

Fraction of collar coefficient required if all new saving is collar-supported:

`[0.9989701346068990397295411457586226754,
  0.9989706650567050318496336395994381913]`.

Thus collar-only repair needs more than 99.8970% deletion of the current collar coefficient.

Equivalent constant local reduction targets from checker:

- spread over all bad `L`: `delta > 0.004928465999941`;
- collar-only: `delta_collar > 6.849615840018`.

Interpretation: the narrow new collar is the exact population created by lowering `a`, but a broader sign-legal correction elsewhere on the already once-counted bad-semiprime branch is quantitatively much more plausible.

## T13 — persisted G965 checker

Wrote `outputs/G965/checker.py`.

The final persisted checker rerun printed:

- repaired G856 deficit interval;
- G898 saving and residual;
- G901 core saving;
- disjoint-union residual;
- exact collar endpoints and weight;
- collar-only saving fraction;
- exact G901/G898 disjointness and collar geometry;
- `ALL_G965_CHECKS_PASSED`.

No predecessor file was modified.

## T14 — RESULT written

Wrote self-contained `outputs/G965/RESULT.md`.

RESULT explicitly separates:

- frozen/project-verified G856;
- frozen-but-duplicate-pending G898;
- unfinished/promotion-pending G901 core, rerun arithmetically in G965;
- literature status of Runbo Li/Lichtman;
- finite diagnostics;
- open successor theorem.

No claim of binary Goldbach or of an unconditional `a=1.7509` theorem is made.

Next: validation, freeze/hash, task-local secret scan, durable child completion.

## T15 — pre-freeze validation

Final pre-freeze validation passed:

- `outputs/G965/checker.py`: `ALL_G965_CHECKS_PASSED`;
- strict UTF-8 decode: PASS;
- NUL scan: PASS;
- trailing-whitespace scan: PASS;
- `git diff --check -- outputs/G965`: PASS;
- scoped `git status --short -- outputs/G965`: only `?? outputs/G965/`;
- task-local secret scan: zero findings.

RESULT content is now final. Next operation freezes `RESULT.md`, writes `RESULT.sha256`, verifies frozen bytes, then durably completes the child.

## T16 — freeze/hash

`RESULT.md` frozen read-only.

Frozen SHA-256:

`65b4c4a6079ce344d69e2453d8dae65107a01629c538bb3cb37bb7c0841c4c7d`

`RESULT.sha256` matches the exact frozen bytes.

## T17 — durable completion

Bound durable child `goldbach-g965-260901` to logical session `s_9cd4175e88169204289c059c`.

Ran `child-complete` with completion reference

`sha256:65b4c4a6079ce344d69e2453d8dae65107a01629c538bb3cb37bb7c0841c4c7d`.

LWS returned:

- durable task status: `completed`;
- legacy task state: `COMPLETED`;
- protocol revision: `1`.

Final post-completion validation is run after this TRACE append.

## T18 — post-completion validation

After durable completion, reran the persisted mathematical checker and all frozen-byte/text checks.

- `ALL_G965_CHECKS_PASSED`;
- frozen RESULT hash unchanged at `65b4c4a6079ce344d69e2453d8dae65107a01629c538bb3cb37bb7c0841c4c7d`;
- sidecar match: PASS;
- RESULT read-only: PASS;
- UTF-8 / NUL / trailing whitespace: PASS;
- `git diff --check`: PASS;
- scoped status remains only untracked `outputs/G965/`.

A final task-local secret scan and lightweight byte check follow this append.
