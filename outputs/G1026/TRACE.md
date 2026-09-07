# G1026 TRACE ? full-source three-Buchstab audit and conservative certified correction

Date: 2026-09-02
Durable child: `goldbach-g1026-260901`
Logical session: `s_7321586d03da9067243aff67`

Hard constraints observed: one fixed adversarial sufficiently large even target; no target averaging; only `outputs/G1026` written; no Lean/lake; no push.

## 1. Initialization and task gate

Read `tasks/G1026.md` and `00_RESEARCH_PROTOCOL.md`.  Started a fresh durable logical session and bound it to `goldbach-g1026-260901` through LWS.  Goal plan: inspect dependencies, analyze full source geometry, write task-owned artifacts, verify/freeze/hash/complete.

Task SHA: `6de3fd27fa3cbf948e43bc05cdbfd7ce533275a2cf1b49b2fa28021dccd3b45d`.
Protocol SHA: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

## 2. Dependency gate

Read Route426 and relevant frozen two-/three-Buchstab ancestry.  Final positive frozen dependencies used are G959 and G960.  G961 had no result.  At successive gates G1021/G1022/G1025 had no final output; G1023/G1024 were incomplete.  G962 was read historically early in the work, but at the final gate its RESULT was mutable/not read-only and had no final sidecar, so it was removed from the positive premise set.

Frozen G959 RESULT SHA: `d8aa90ac9d0e78caa78bd653fbae34f8f42906129b7524408b46e7739124f0d4`.
Frozen G960 RESULT SHA: `988b1620eac3984d4b6335545f518d1c3655785b21f79851dc7edd86d1557d52`.
Route426 SHA: `87feb55d255e410d2ef988c36e41457c90d4dc38e01090ef8ea262f736d551e9`.

## 3. Primary source reconstruction

Read `literature/lichtman_2309.08522_source.tar`, SHA `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Directly inspected:

- Proposition `proposition:MainProp`, TeX 1176--1194;
- anatomy `vartheta(t)`, TeX 1353--1367;
- Proposition `piecewiseeta`, 1370--1394;
- proof 1544--1605.

Specialized `theta=7/32`, residue exponent one.  Enumerated the baseline `theta(s),theta(v),theta(s+v)` and the five genuinely third-dependent actions: consecutive triple, two greedy terms, and the two gated nonconsecutive pairs.

A current web status check on 2026-09-02 found arXiv:2309.08522 still displayed as the Aug 2023 submission with no later version/correction/withdrawal notice.  Current AMS material confirms Maynard's well-factorable paper as Memoirs AMS 306 (2025), no. 1543.

## 4. First numerical exploration and rejected overclaim

A broad floating scan of the complete top-three source envelope initially produced an apparent third-layer correction near `1.5e-2`, vastly larger than the earlier tiny core.  This was treated only as a diagnostic.

Hostile reinspection showed that a favorable third-prime subset cannot simply be inserted unless the complete old third-prime identity is first controlled at its baseline.  The local sufficient firewall is `T2>s+3v`.  G1026 therefore rejected the naive unrestricted integral rather than reporting a false breakthrough.

After imposing the complete-old-level firewall, the dominant source action remained the gated nonconsecutive pair `psi(theta(v+w),2s+v+w)`.

## 5. Avoiding the u>4 DDE

The exploratory full integral reaches sieve parameters beyond the explicit low branch.  Rather than load a numerical DDE solution into the theorem, G1026 restricted to the strict branch `2<u0<u1<4`, where frozen G960's source-audited linear-sieve input gives `h(u)=log(u-1)/u` exactly.

Introduced `r=v/s`, `t=w/v`.  On the branch `s+v>25/128`, `v+w<25/128`, both source levels become explicit affine functions and `u0,u1` become rational functions.  Under `T2>s+3v` both decrease in `s,r,t`, so whole-box extrema are known exactly.

## 6. Box certificate development

A first crude whole-box lower sum used a global derivative lower bound and was too lossy.  A second version used direct whole-box `h(u1_min)-h(u0_max)` and converged upward with grid refinement.

Final `E3_CERT.py` uses exact rational grid `96 x 144 x 144`.  It checks every source/sign/window inequality on all corners and counts a box only when the entire box is legal.  Outward interval arithmetic is used for all logarithms.

Accepted boxes: 5258.

Certified interval:
`[0.000181240834916194426463305789519723929161071281241878..., 0.000181240834916194426463305789519723929161071281241879...]`.

Safe truncation: `S3=9/50000=0.00018`.

Certificate hashes:
- E3_CERT.py `8d23973335131732019b03728ff050adabdcee6b857f93240049df3ef780f202`;
- E3_CERT.txt `3d301360de57a6432690a35616c40827cd338918e1572ee83308502b73f9be1b`.

## 7. Double-counting audit

Frozen G960 retained core lies in `s+v<=25/128`.  Every G1026 counted box requires `s+v>25/128`.  Hence the numerical G960 two-prime correction and G1026 third-prime correction are disjoint up to an excluded boundary.  No two-prime gain is counted twice.

G960 safe two-prime subtraction: `S2=0.0000102473425406276`.
Total safe subtraction: `S2+S3=0.0001902473425406276`.

## 8. Root certificate

`ROOT_CERT.py` imports only frozen `outputs/G959/interval_certificate.py` (SHA `31670b1f943300a6131ea18e6e7ff49f480e8611b335f51dd35e13b8525ac171`).

At `a=1.75103496`, conservative excess after `S2+S3` is rigorously positive by more than `2.3726e-8`.
At `a=1.75103497`, it is rigorously negative by more than `6.7567e-8`.
At `a=1.751035`, it is negative by more than `3.4145e-7`.

Support checks `1/a<29/50` and `2/a-1>147/1280` pass exactly.

ROOT_CERT.py SHA `72921ec9c234b8948310e838f246730aa37ced171929f3b4cb409033d722f21c`.
ROOT_CERT.txt SHA `e7cf13bf4ac7e9c55eab5c5d959bb3a4fd29006bc591782bffcdb6b1a249d3d5`.

## 9. Final mathematical classification

Proved/certified:
- exact five-action third-source enumeration from the primary proposition;
- fixed source epsilon repair;
- exact old-level firewall sufficient condition;
- exact one-count and moving-third-cutoff error control on retained geometry;
- rigorous outward interval `E3>0.00018`;
- disjointness from G960 retained core;
- conservative crossing `1.75103496<a_safe<1.75103497`;
- explicit fixed-target restricted-Goldbach point `a=1.75103497` conditional only on the stated frozen/literature inputs.

Not proved:
- global optimality over every legal residual two-prime placement;
- interval integration of all five third-dependent winner families;
- best possible three-Buchstab decimal from the current source;
- binary Goldbach.

Sharp successor: complete/freeze the full two-prime legal state ledger, then interval-integrate the disjoint five-cell third-source partition with validated sieve functions on every required u-branch.

## 10. Sealing checklist

To be filled/confirmed after RESULT freeze:
- rerun E3_CERT.py: pending final sealing check;
- rerun ROOT_CERT.py: pending final sealing check;
- git diff --check on outputs/G1026: pending;
- path-scope check: pending;
- secret scan: pending;
- trailing whitespace: pending;
- RESULT read-only + SHA sidecar: pending;
- durable child completion: pending.
