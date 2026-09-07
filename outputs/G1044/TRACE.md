# G1044 TRACE

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g1044-260901`  
Logical session: `s_e57360924c5d04ab1c4dba12`

## 1. Task/protocol gate

Read `tasks/G1044.md` and `00_RESEARCH_PROTOCOL.md` directly.  Task is not STRICT BLIND.  Hard constraints applied: fixed adversarial target `N`; exact one-count/sign chronology; no Lean/lake; no push; writes only under `outputs/G1044`.

A transient Local Shell tunnel failure occurred on the first combined read and the identical read was retried successfully in the same durable session.  No task state or scope changed.

## 2. Immediate Wave37 map

Read task packets G1030--G1044 to identify intended dependencies and distinguish task objectives from results.  This established that G1044 is an integration/frontier audit, not a request to infer success from G1040--G1043 prompts.

## 3. Dependency gate

Checked `outputs/G1040`--`outputs/G1043`: no `RESULT.md` existed at the gate.  None used.

Searched completed outputs by the exact frontier vocabulary (`Stage B`, `A1`, `Omega=7`, `4/7`, `post-4/7`) using PowerShell after discovering `rg` is not installed.  This located the Wave36 template G984 and the newer G973/G978/G980 component results.

Read completed G971--G984 opening verdicts, then exact relevant sections/tails of G973--G984.  G984 was treated only as an unfrozen comparison/template because its result was not read-only/hash-sidecar-valid at this gate.

## 4. Hash/freeze audit

Positive dependencies were checked with `Get-FileHash -Algorithm SHA256` against `RESULT.sha256` and file attributes.

Frozen/hash-valid newer inputs used positively:

- G973 `999c3936bc6956c171949ca7425bfe028acf64e59ae0155d385e3de393246ee7`
- G974 `3e025ea0dfd9508dc4530f0e25ff1b74fca7151eb1ffcecb767673954135430d`
- G978 `20621297a75b4bdc66eafe16daa823ebd5aadce6d13af4e14cb6637b36c08e32`
- G980 `e601acafdb44158e260c5610a0f593462c029705011e8893e0625f14c8d6e616`
- G983 `b6be3ceb68b55534c8dcdb04304331747acf30de120358cb4bfcdca995858e45`

Frozen/hash-valid ancestry checked and used as needed:

- G909 `f2318ba20d05e362371472c5653dc464484e08a2ee13c031f1d7042c1a115537`
- G910 `1b6d8f174290fe0ecb4f0acbaaa81c055913798cbac751a8af698f348217c03c`
- G911 `e18ff922a54b989a5945c0d7b7a23128230bdb34071ba94603449026ad12f507`
- G912 `e9d589cd84454a9891bffae1348ddd5c8d7639d7e570fd9deaf48836293d3d31`
- G913 `57930428ff618cbce420d9ce1bc57fd5b9e584c3844f87810372aa90c5a5c287`
- G915 `961f9c6d6e919a7e8e73e5b6007982a353bf27da354c66909faa77934abb3bb3`
- G916 `d597b9a3e2638f5a46bf08ef5c869e7d6b9977cfe46a353c6dc309fcc0e6f68f`
- G917 `4e52a483670fe19f71d3daf0fd205dff35663a9dae828f9ff742f834ecd2c6d5`
- G918 `073759980203f95656d3b1057ae08c170b79d8ef4a98c52ab7dd9a62ad7f2ad2`
- G919 `2fa0624219a34d52103900431b7a78c30800d42eb1822131bf06410bf377b7da`
- G920 `427a7fcd6956684890487717f6c809999a0dc368e9356a5c7e8cf2f64b0a8682`
- G921 `a201233233b3b3e74683355d7f6aef90cf26a6842f4881db225f3a885f13ba68`
- G922 `4f165b99394778ef672086fad3f33926b465f6b987e164f52c8193d04467e43f`
- G923 `d5b5ff1449fe52bb05923e7fad16c39d256efef2b47e15a462b9afdb758b6d69`
- G924 `acb3adfe2179229c8f45fcd5327e8ae8a42aff401cd8d57a6c6a49208561f3e8`

Read but not promoted because sidecar/read-only freeze was absent at the gate: G975, G976, G977, G979, G981, G982, G984.  Their statements were labelled provisional comparison evidence only.

## 5. Independent decomposition audit

Reconstructed the prime-residual identity from frozen G820/G922 ancestry rather than adopting G984 as a premise:

`A0=(A-1)V`, `A1=(S-A)V`, `B=I-SV`, hence `A0+A1+B=I-V` pointwise.

Checked the two support labels separately:

- prime residual: `Omega(r)=1`;
- squarefree Irving residual: `Omega(r)=7`.

These are exactly disjoint.  Then partitioned the seven-prime family by the pairwise disjoint beta regimes `<4/7`, `=4/7`, `>4/7`.

Kept fixed prescribed endpoint pieces as subsets of the unrestricted endpoint, not separate top-level summands.

## 6. Status integration

Promoted conclusions:

- Stage B closed/hostile-certified from frozen G973.
- A1 closed from frozen repaired G915 (with G916 only in compatible frozen scope).
- Prime-residual strict packet reduces to A0 + fixed-log-small error.
- A0 remains open; frozen G974/G983 sharpen false-route exclusions.
- Seven-prime strict interior below 4/7 closed from frozen G912.
- Fixed prescribed endpoint pieces closed from frozen G909/G910.
- Full unrestricted endpoint remains open from frozen G978.
- Post-4/7 exact completion passes but certified interval remains empty from frozen G980.
- Outer boundaries are not promoted by continuity.

No new external literature theorem was invoked directly; all literature-dependent facts are inherited through frozen source-audited project theorems.

## 7. Files written

Only under `outputs/G1044`:

- `RESULT.md`
- `TRACE.md`
- `CHECKER.py`

Validation/hash/freeze steps are recorded after execution below.

## 8. Validation and freeze

- Scope validation: PASS; every G1044-created file resolves under outputs/G1044.
- Conservative secret scan: PASS.
- CHECKER.py: G1044_CHECK_PASS.
- git diff --check -- outputs/G1044: PASS.

- RESULT.md SHA-256: f837a2d7e9256c3db8a4ff8117cebfd1936ce1e966035c5cda0f5023e29ab573
- RESULT.md frozen read-only after hashing.

