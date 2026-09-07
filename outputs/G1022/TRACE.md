# G1022 TRACE — hostile source/interface audit of G962

Date: 2026-09-02
Task: `tasks/G1022.md`
Durable child: `goldbach-g1022-260901`
Logical session: `s_79790f92fe6ad18a902e7768`
Write scope: `outputs/G1022` only
Fixed target: one adversarial sufficiently large even integer `N`

## T01. Intake

Read directly:

- `tasks/G1022.md`, SHA-256 `0697a2dde06b919aa690a21e0321d78742b1838b7f3bf4c7257357afd576409b`;
- `tasks/G1022_PROMPT.txt`, SHA-256 `aa0dc394163486eb82a4576cb3b1964fbc9c0e45d81896fa00420b964eac3e85`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

The packet is not STRICT BLIND. Unfinished siblings may be read only with explicit provenance; none may be used positively.

Started durable logical session `s_79790f92fe6ad18a902e7768`, created a five-step Goal plan, and bound it:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g1022-260901 --session-id s_79790f92fe6ad18a902e7768
```

## T02. G962 evidence gate

Read G962 RESULT, TRACE and computation scripts line by line.

Current state at audit gate:

- G962 RESULT SHA-256 `ae20e32b02fedc32a3cc5b70d3d82da39a2daf6e44208eb6feb9f69d46d45413`;
- no matching sidecar;
- RESULT writable.

Conclusion: G962 is an audit target, not a frozen positive premise.

Frozen dependencies checked by actual RESULT hash + sidecar + read-only status:

- G851 `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`;
- G856 `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`;
- G959 `d8aa90ac9d0e78caa78bd653fbae34f8f42906129b7524408b46e7739124f0d4`;
- G960 `988b1620eac3984d4b6335545f518d1c3655785b21f79851dc7edd86d1557d52`.

Later final sibling gate:

- G1021: no RESULT;
- G1023: writable result, no valid sidecar;
- G1024: no RESULT.

None used positively.

## T03. Primary Lichtman read

Primary archive:

`literature/lichtman_2309.08522_source.tar`
SHA-256 `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Directly extracted/read `primesAPGold2.tex`:

- 1176--1194: Proposition 5.2, four literal source inequalities;
- 1353--1367: anatomy function and balance point;
- 1370--1394: Proposition `piecewiseeta` and complete eight-term top-three formula;
- 1407--1459: criterion / critical interval / greedy lemma;
- 1515--1605: Dwell factorization cases and proof of `piecewiseeta`;
- 1610--1645: modified Iwaniec weights and distribution proposition;
- 1708--1738: sieve coefficient formulas.

Important direct-source conclusions:

1. The nonconsecutive term `psi(theta(t2+t3),2t1+t2+t3)` is genuine source case (iii).
2. For ordered `ell>p>q`, this is exactly the `Q2=pq` action.
3. The top-three enhancement requires `t1<=mu`.
4. The underlying factorization requires total level `<5/8`.
5. These source conditions were not fatal but needed to be written explicitly in G1022.

Current arXiv status was rechecked on 2026-09-02. The record still displays the 30 Aug 2023 submission; no correction/withdrawal affecting the used statements surfaced.

## T04. Primary Maynard read

Primary local text:

`outputs/G38/maynard_2006.07088.txt`
SHA-256 `2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.

Read the triply well-factorable definition and the three-block convolution estimate, including the preserved Proposition 8.2 text.

Current AMS status rechecked on 2026-09-02: *Memoirs AMS* 306 (2025), no.1543 remains listed; no correction/withdrawal affecting the used interface surfaced.

## T05. First hostile finding — G962 corner logic is not sufficient verbatim

G962's checker evaluated the complete source formula only at eight corners of the box. The formula contains `min`, `max`, and `psi`; therefore an eight-corner check is not automatically a whole-box proof.

This was classified as a genuine repair requirement, not an immediate counterexample.

Repair strategy:

1. prove every theta branch is fixed on the whole box;
2. prove every greedy `w` inner minimum is fixed and its `psi` gate active on the whole box;
3. prove both nonconsecutive `psi` gates active on the whole box;
4. only then use vertex extrema, since every term is affine.

## T06. Whole-box anatomy branch proof

Box:

```text
s in [223/2000, 9/80]
v in [997/10000, 1001/10000]
w in [947/10000, 951/10000]
mu = 25/128
```

Exact branch margins:

```text
mu-(v1+w1) = 9/80000
(s0+v0)-mu = 1271/80000
(s0+w0)-mu = 871/80000
```

The two descending branches cross at `25/224<mu`. Hence throughout the full box:

```text
theta(s)       = (1+s)/2
theta(v)       = (1+v)/2
theta(v+w)     = (1+v+w)/2
theta(s+v)     = 57/64 - 3(s+v)/2
theta(s+w)     = 57/64 - 3(s+w)/2
theta(s+v+w)   = 57/64 - 3(s+v+w)/2
```

## T07. Whole-box greedy and psi branches

For `w(s,v,w)` the middle candidate `153/256-3w/8` is the minimum everywhere, with exact lower margins:

```text
a-b >= 420931/17120000
c-b >= 1521/6400
psi active >= 919/160000
```

For `w(s,w,v)`:

```text
a-b >= 425831/17120000
c-b >= 1597/6400
psi active >= 619/160000
```

Nonconsecutive gates:

```text
theta(s+w)-(s+2v+w) >= 6857/40000
theta(v+w)-(2s+v+w) >= 887/5000
```

Thus all eight source terms are affine on the box.

Exact whole-box winning gaps for `theta(v+w)`:

```text
theta(s)                           819/20000
theta(v)                           947/20000
theta(s+v)                         187/8000
theta(s+v+w)                       6617/40000
w(s,v,w)                           5609/160000
w(s,w,v)                           5909/160000
psi(theta(s+w),s+2v+w)             127/8000
```

Minimum gap `127/8000`.

Therefore the intended winner is rigorously valid on the entire box.

## T08. Interpretation repair for `3^3=27`

The raw combinatorial count `3^3=27` is true: each exposed prime may belong to one of three source factors in a raw factorization.

However, G1022 records that this count is not a completeness theorem for legal source assignments. The actual completeness/source-legality input is Lichtman's `piecewiseeta` proposition and its cases (i)--(iv).

This narrows G962 wording without changing the mathematical action.

## T09. Literal epsilon/source-factor audit

Set

```text
eps = 1e-10
Theta_*(t) = theta(t)-20 eps
A = nu-2 eps
C = Theta_*(t)-t-nu+2 eps
Q1=x^A, Q2=x^t, Q3=x^C
```

Direct substitution into Lichtman Proposition 5.2 re-gives safe reserves:

```text
condition 1: eps
condition 2: 28 eps
condition 3: >=22 eps
condition 4: (23+36*7/32)eps = 247 eps / 8
```

At `nu<=1/3-4eps`, exact minimum Q3 exponents:

```text
old t=s+v: 386874979/15000000000
new t=v+w: 1035999979/15000000000
```

Both positive.

Additional source ceilings:

```text
s1 < mu
5/8 - max_B(theta_*(v+w)) = 13700001/500000000 > 0
```

## T10. Complete old-level coverage before improvement

Before using the favorable third box, the old `Q2=ell p` level must cover every physical `q<p`.

Exact shrunk margin using worst `w=v`:

```text
Theta2_*(s,v) - (s+3v) >= 79462499/500000000 > 0
```

New `Q2=pq` shrunk gate:

```text
Theta3_* - (2s+v+w) >= 88699999/500000000 > 0
```

Level gain:

```text
Theta3_*-Theta2_* >= 187/8000 > 0
```

No favorable q-cell is inserted before the old coefficient has been reconstructed.

## T11. Moving third cutoff

Physical identity:

```text
S(A_lpq,q) = S(A_lpq,Y) - sum_{Y<=r<q} S(A_lpqr,r)
```

For a lower bound on the left:

- lower-sieve the frozen `Y` term;
- upper-bound the positive error sum.

Elementary counting after dropping only residual sifting conditions gives

```text
E_freeze,3 << eta_B x + eta_B x^(s+v+2w+o(1))
```

Exact exponent bound:

```text
s+v+2w <= 1007/2500 < 1
```

Inherited second-cutoff `+1` exponent:

```text
s+2v <= 3127/10000 < 1
```

Thus both packet errors are arbitrary-log small for sufficiently large fixed `B`.

The sign chronology stays `-,+,-`. No erased analytic sign is resurrected.

## T12. One-count and disjointness

After q-freezing:

```text
P+(d)<Y<q<p<ell
```

Hence the largest three prime factors recover `ell,p,q` exactly. The physical map `(ell,p,q,d)->ell p q d` is injective.

G960 retained core wall:

```text
v <= 25/128 - s
```

G1022 box starts above it by

```text
v0+s0-25/128 = 1271/80000 > 0
```

No double counting between the safe G960 core and G1022 third box.

## T13. Independent G1022 coefficient checker

Created task-owned:

`outputs/G1022/CHECKER.py`

Initial SHA at write:
`71e56ec091754c7844a2c0bc39279d1ca12a4264b50c80cda1adc9e009a1012b`.

The checker does not import G962 code. It independently verifies exact source branches and margins and computes the third-core lower envelope with `mpmath.iv`.

First full run passed.

Independent third-core interval:

```text
[0.00000003097359195477753272174652599870426593987537874197917639126881093721026505995576969095,
 0.00000003097359195477753272174652599870426593987537874197917639126881093721026505995587010351]
```

Safe truncation:

```text
S3 = 3097359195477 / 10^20
```

## T14. Combined scalar root

Checker verifies frozen hashes before importing G959's interval engine.

Frozen G960 safe subtraction:

```text
S2 = 0.0000102473425406276
```

Combined safe subtraction:

```text
S2+S3 = 0.00001027831613258237
```

At `a=1.75105467530`:

```text
K417-1.9728-S2-S3 in
[4.8778893140042547e-11, 4.880879481866791e-11] > 0
```

At `a=1.75105467531`:

```text
K417-1.9728-S2-S3 in
[-4.251597338829033e-11, -4.248607170964473e-11] < 0
```

Support checks positive at both endpoints:

- `1/a<29/50`;
- `2/a-1>147/1280`;
- `a<160/89`.

Together with frozen G959 monotonicity:

```text
1.75105467530 < a23_core < 1.75105467531
```

## T15. Fixed-N endgame audit

Re-read frozen G960 end-to-end gate. It already includes:

- literal Lichtman source shrink;
- moving cutoff repairs;
- prime-power deweighting;
- exceptional equality / terminal endpoint cleanup;
- false terminal survivor control;
- canonical one-count orientation;
- singular-series normalization;
- Runbo Li fixed-target comparison.

At the slightly smaller `a`, all support inequalities remain strict and the new normalized coefficient gap is fixed positive (`>4.2486e-11`). Every analytic/freeze/cleanup loss remains `o(1)`; for sufficiently large fixed `N` it is smaller than this constant.

Therefore the same count bridge yields the internal proposition

```text
N=P+rq,  r<=q^0.75105467531
```

with `P,q` prime and `r=1` or prime.

## T16. Final mathematical verdict before freeze

- G962 verbatim artifact: **REPAIR**.
- Repaired Proposition `(1+1.75105467531)`: **PASS WITH EXPLICIT REPAIR**.
- No fatal source/interface defect found.
- Binary Goldbach: **OPEN**.

## T17. Files written

Only under `outputs/G1022`:

- `RESULT.md`
- `TRACE.md`
- `CHECKER.py`

Pending completion operations at this point in the trace draft:

1. persist checker output;
2. compile/rerun checker;
3. scope inspection;
4. secret scan;
5. freeze RESULT;
6. write/verify SHA-256 sidecar;
7. LWS child-complete;
8. finish Goal plan/session where possible.

Final receipts are appended below after execution.

## Final validation receipt — 2026-09-02

- Re-ran `D:\Program Files\anaconda\python.exe -m py_compile outputs/G1022/CHECKER.py`: PASS.
- Re-ran `outputs/G1022/CHECKER.py` and persisted `CHECKER.txt`: PASS; terminal marker `G1022_HOSTILE_CHECKER_PASS`.
- Child-owned directory contains only `RESULT.md`, `TRACE.md`, `CHECKER.py`, `CHECKER.txt` before sidecar creation.
- `git status --short -- outputs/G1022` identifies only the child-owned untracked directory; no shared/project file was written by this child.
- Local Shell `secret_scan` on `outputs/G1022/**/*`: no findings.
- No Lean/lake command was run. No push was performed.

The mathematical verdict is final before RESULT freeze: G962 verbatim requires the explicit whole-box repair; after that repair, Proposition `(1+1.75105467531)` passes this hostile source/interface audit. Binary Goldbach remains OPEN.

## Freeze receipt

- RESULT.md SHA-256: $h
- RESULT.sha256 matches: yes.
- RESULT.md read-only: $((Get-Item outputs/G1022/RESULT.md).IsReadOnly).
- RESULT is frozen; no further RESULT edits are permitted.

## Durable child completion receipt

LWS `child-complete` returned:

- child task: `goldbach-g1022-260901`
- durable task status: `completed`
- legacy task state: `COMPLETED`
- completion ref: `sha256:b6e0af973f328d95ae0d55b244ca9802077bccb9bedcc3866b816a5212036c1d`
- generation: `0`
- protocol revision: `1`
