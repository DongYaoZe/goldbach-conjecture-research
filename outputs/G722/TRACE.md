# G722 TRACE

## Task / durable session

- Task packet: `tasks/G722.md`.
- Durable child: `goldbach-g722-260831`.
- New Local Shell logical session: `s_a40a2fb36e657aea82ab4ae7`.
- Goal plan: `dca720decec84bbcab9fe51006d717f3`.
- Bound via `python -m lws child-bind-session goldbach-g722-260831 --session-id s_a40a2fb36e657aea82ab4ae7`.
- Writes restricted to `outputs/G722`.
- No Lean/lake. No push.

## T01 — protocol and starting obstruction

Read `00_RESEARCH_PROTOCOL.md`, `tasks/G722.md`, hostile-certified Route359 and frozen G706.

Starting obligation:

`X_c = sum_{omega:c_omega=c} W_omega V_omega`, bounded nonzero `c`, target `|X_c| << Q0 P L^(-4-delta)`.

G706 warning accepted and independently rechecked: on `h2 q1-h1 q2=k n`, modular reciprocal phases cancel and the Archimedean pair is `e(-Nk/(q1q2))`, only bounded variation.

## T02 — frozen project inputs

Hash-validated frozen inputs used as evidence:

- G706 `B0BFA0D3D3ACD0F5D95F2DB67884E7FFFC25268BCCFC69C1589A6D49AF879611`.
- G628 `CE135378D3E58026E3FBC154896FCE87AE906166B6C1CF237B00BFDFB19B2773`.
- G583 `6C99D57D7EEB1EB3A689A5EB508E13EA616ACD435F92117D6C034875C983DE1B`.
- G688 `5B9CF7AAA42903E550531C00D2E99EF80BA033515E0F629F509CDC56A33287F0`.
- G703 `4A875F7AD34A827C2451436E2ABB7C22D1A8D25C1EA1E0C0DC94B078BC5E92F8`.
- G720 `EF1308095A32A1B2B6A8FA9CAD88E1D7B40CE2A25137410E8D84E10275494248`.
- G723 `A23DBAEFD5950B696369FDA18EB0B5249877D0A4EED8A3D7369C4027FB44E111`.
- G725 `1BC15264B7C91A3D0EDCE92EC7F5EAEA2EF09D6EA5C32FDF3596AD3871537E15`.

G687 had no frozen RESULT and was not promoted.

## T03 — primary sources

Directly read:

- Bettin--Chandee primary TeX SHA `6DF1439B3E777A73D62134B432490B55BB6210CDFECC280FD6C07D09803C039E`: Theorem `thm:boundTri`, proof equation `unconditional`, Corollary `c1`.
- Duke--Friedlander--Iwaniec 1997 extracted primary text SHA `48B907B639471169D6142A3CA84E90B82A9EB18A5C961AB4F73C768F6B228BCC`: Theorems 1--3.
- Fouvry--Shparlinski 2011 extracted primary text SHA `EE518550A217E35647E0A74E8B1DCC57ACA96C1B70573013E2D4626E420F9BF6`; source calibration cross-checked against frozen G720.

No external theorem is used positively to claim a new Stage-A estimate.

## T04 — projective determinant identity

From `D=h2 q1-h1 q2=k n` and `(n,q1q2)=1`:

`n|D iff h1 inv(q1) == h2 inv(q2) (mod n)`.

This yields exact slope buckets and Parseval:

`sum_t |Y_n(t)|^2 = n^-1 sum_x |sum_{h,q} b_n(h,q)e_n(x h inv(q))|^2`.

The fixed quotient `D/n=k` is a finer signed slice; positive control of the union cannot replace per-`c` cancellation after zero-shift/principal chronology.

## T05 — conductor self-duality

Equality scales give `H Q0=P~n`. Hence formal smooth completion swaps `Q0 <-> H`: `n/Q0=H`, `n/H=Q0`. With sparse semiprime coefficients this is only a conductor-scale statement; the exact safe statement is Parseval, which is critical.

## T06 — phase check

Reproved additive reciprocity:

`e_n(-Nh inv(q)) e(Nh/(qn)) = e_q(Nh inv(n))`.

On the covariance incidence, modular pair =1 and Archimedean pair=`e(-Nk/(q1q2))`.

Finite diagnostic: 1,196 cases, max discrepancy `<1.5e-13`.

## T07 — Bettin--Chandee determinant corollary

Exact source geometry matches determinant if one optimistically puts material variables in smooth slots and semiprime variables in arbitrary coefficient slots:

`M1=M2=H`, `N1=N2=Q0`, `Delta=kn~P`, ratio parameter `R=2`.

Source error power, after semiprime coefficient norms: `Q0^(39/20)`.

Natural determinant main: per q-pair integral `P/Q0^2`, summed over `Q0^2` pairs = `P` (same prime-density logs omitted on both sides).

Ratio: `Q0^(39/20)/P=N^(39/40-beta)`, exponent `47/120..33/80`. Fixed-power supercritical.

Older DFI determinant ratio: `N^(95/96-beta)`, exponent `13/32..41/96`.

This no-go is robust because full physical weights are more joint than the optimistic source placement.

## T08 — joint hard-prime repair attempt

Reopened BC Corollary proof. Divisor `d|kn` also satisfies `d n_i~Q0`; since hard `n~P>Q0`, d cannot contain n, hence `d|k=O(1)`.

Proof dual numerator length `U~Q0/H=N^(1-beta)`. Group with hard prime: `A*=UP=N`. Denominators `Q0,Q0`.

Optimistic BC trilinear benchmark:

- semiprime coefficient norm product `N^(1/2+o(1))`;
- grouped numerator norm `N^(1/2+o(1))`;
- BC theorem factor dominated by `N^(15/16)`;
- common determinant prefactor `P/N=N^(beta-1)`.

Joint error `N^(beta+15/16)`, aggregate main `P^2=N^(2beta)`, ratio `N^(15/16-beta)`, deficit `17/48..3/8`. Still fixed-power supercritical.

## T09 — one-copy bypasses

Favorable tensor BC map `(M,N,A)=(P,Q0,H)`, `vartheta=N`.

Primary proof equation `unconditional` gives four total exponents including coefficient norms:

- `E1=beta+7/16`;
- `E2=beta/2+11/16`;
- `E3=23/40+4beta/5` (dominant);
- `E4=13(1+beta)/20`.

Absolute excess `E3-1` is `1/40..1/24`; no linear closure.

DFI Theorem 2 with fixed h gives exponent `53beta/48+7/16`, `271/256..623/576`, also supercritical.

Frozen G720 gives FS2011 average-modulus excess `1/96..1/36` over N.

## T10 — diagnostic checker

Created `outputs/G722/checker.py`, ran it and saved `CHECK.txt`.

Reported:

- phase cases 1,196;
- projective-equivalence cases 6,075;
- Parseval cases 3;
- exact rational BC/DFI endpoint ledgers;
- final header `G722 diagnostics PASS`.

Finite checks are diagnostic only.

## T11 — final theorem interface

No current BC/DFI/FS theorem produces the fixed log in `X_c`.

Sharpened successor: for each bounded nonzero `(e,c)`, prove the physical fixed-quotient determinant covariance `h2q1-h1q2=ec n` is `<<Q0 P L^(-4-delta)`, retaining `c_h`, semiprime one-count, hard n, gcd/localizers and slow target phase before positivity.

Strategic note: frozen G725's unsplit Stage-A/Stage-B theorem is logically weaker than separate control of X_c and may be preferable if a direct signed covariance method can exploit cross-stage cancellation.

Goldbach remains OPEN.

## T12 — continuation correction and pre-freeze validation

After the first user-visible summary, one wording issue in RESULT §5 was corrected before freeze. The earlier sentence saying that the physical two-semiprime density contributes “the same logarithmic factors” to the Bettin–Chandee determinant error/main comparison was too loose. The corrected statement records that in the simplest prime-by-prime benchmark each semiprime support has mass `Q0 L^{-2+o(1)}`, so the BC `ell^2` coefficient norms contribute only `L^{-2+o(1)}` while the two-support determinant main contributes `L^{-4+o(1)}`; hence the error/main ratio is worsened by `L^{2+o(1)}` rather than improved. This does not change the fixed-power no-go `N^{39/40-beta+o(1)}` and only strengthens it.

Post-correction diagnostics were rerun and still report `G722 diagnostics PASS`, with the same exact/rational exponent ledger. Pre-freeze scoped `git status --short --untracked-files=all -- outputs/G722` shows only G722-owned artifacts, and `git diff --check -- outputs/G722` is clean.

Terminal secret scan, hash/freeze, sidecar verification and durable completion follow below. RESULT will not be edited after its final freeze.

## Terminal validation

Final validation completed after RESULT freeze:

- `checker.py`: `G722 diagnostics PASS`;
- final frozen `RESULT.md` SHA-256: `DD974FD7DD98B652CE62769D7A4B104FEBECECCB9EE7AC1EA096161FA2BE0AC7`;
- `RESULT.sha256` matches the frozen bytes exactly;
- `RESULT.md` is read-only and was not edited after freeze;
- final owned file set before durable completion: `CHECK.txt`, `checker.py`, `RESULT.md`, `RESULT.sha256`, `SOURCE_MANIFEST.txt`, `TRACE.md`;
- scoped `git status --short --untracked-files=all -- outputs/G722` shows only that G722-owned subtree;
- no G722-labelled project change exists outside `outputs/G722`;
- `git diff --check -- outputs/G722`: clean;
- targeted Local Shell secret scan over `outputs/G722/**`: no findings;
- no Lean/lake command was run; no push was performed.

Durable completion is executed next from the designated LWS repository using the frozen RESULT hash.

## Durable completion

Executed from `D:/Documents/tools/localshell-web-supervisor`:

`$env:PYTHONPATH='src'; python -m lws child-complete goldbach-g722-260831 --completion-ref 'sha256:DD974FD7DD98B652CE62769D7A4B104FEBECECCB9EE7AC1EA096161FA2BE0AC7:outputs/G722/RESULT.md' --json`

Returned:

- child_task_id: `goldbach-g722-260831`;
- durable_task_status: `completed`;
- completion_ref: `sha256:DD974FD7DD98B652CE62769D7A4B104FEBECECCB9EE7AC1EA096161FA2BE0AC7:outputs/G722/RESULT.md`;
- generation: `0`;
- protocol_revision: `1`;
- legacy_task_state: `COMPLETED`.

A post-completion rehash is performed below; RESULT remains frozen and unchanged.
