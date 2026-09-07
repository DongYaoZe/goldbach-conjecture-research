# G1023 TRACE

Task: independent interval certificate for the third-Buchstab crossing.
Logical session: `s_401c3e9cded424188a5ddf3f`.
Target: one fixed adversarial sufficiently large even `N`; no target averaging.
Writes restricted to `outputs/G1023`.

## 1. Task/protocol gate
Read `tasks/G1023.md` and `00_RESEARCH_PROTOCOL.md`. No STRICT BLIND fence was present. Objective: independently recompute the Route426 base coefficient, G960 source-shrunk two-prime core, and the G962 proposed third-prime core; certify/refute the crossing near `1.75105467530--1.75105467531` and locate the strongest safe point using the same explicit disjoint cores.

## 2. Dependency integrity
Direct integrity checks before use:
- G959 RESULT frozen/read-only and sidecar-valid, SHA-256 `d8aa90ac9d0e78caa78bd653fbae34f8f42906129b7524408b46e7739124f0d4`.
- G960 RESULT frozen/read-only and sidecar-valid, SHA-256 `988b1620eac3984d4b6335545f518d1c3655785b21f79851dc7edd86d1557d52`.
- G962 RESULT was not read-only and had no sidecar; hash at inspection `ae20e32b02fedc32a3cc5b70d3d82da39a2daf6e44208eb6feb9f69d46d45413`. G962 was therefore provisional candidate specification only, not a frozen premise.

The task-owned numerical code does not import G959/G960/G962 numerical modules.

## 3. Primary-source gate
### Lichtman
Opened `literature/lichtman_2309.08522_source.tar`, SHA-256 `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`. Read primary TeX around Proposition 5.2 (`proposition:MainProp`), the anatomy function, `prop:piecewiseeta`, and its proof cases. Rechecked the complete top-three-prime formula, including the gated term `psi(vartheta(t2+t3),2*t1+t2+t3)`. Current arXiv status was checked again on 2026-09-02; no later correction/withdrawal affecting the used statement surfaced.

### Linear sieve
Located preserved primary published Matomäki--Zuniga-Alterman text, SHA-256 `17a05ccb05624c8e81461c5a172cf12f3616c35c2c692ef7f54dd6c8a13cc407`. Direct text check confirmed `(sF(s))'=f(s-1)`, `(sf(s))'=F(s-1)`, and `f(s)/(2e^gamma)=log(s-1)/s` for `2<=s<=4`. Cambridge publication page was live on 2026-09-02; no relevant correction/withdrawal surfaced.

### Runbo Li
Romanian Academy 2026 contents page was live on 2026-09-02 and still listed Runbo Li's paper. The fixed-target `1.9728` lower theorem is imported only through the frozen Route426/G960 endgame; G1023 does not re-prove Li's numerical work.

## 4. Base coefficient reconstruction
Wrote `certificate.py` to reconstruct the repaired Route417 scalar as the same six one-dimensional integrals with exact rational branch points and moving endpoints `2/a-1`, `2-a`. Every panel uses exact rational endpoints; composite Simpson is widened by an explicit fourth-derivative remainder in interval arithmetic. This is a real-inequality certificate, not a finite search over Goldbach targets.

## 5. Two-prime core reconstruction
Reconstructed the same G960 source-shrunk `10 x 10` core with `eps=1e-10`, shrink `20 eps`, `1/9<=s<=147/1280`, and `(1-s)/11<=v<=25/128-s`. Exact retained area recovered: `90601/16220160000`.

Recomputed the normalized upper-sieve function from the published DDE. Fresh monotonicity enclosure gave a strictly negative upper bound for the numerator of `Phi'` on the used range.

Independent outward result:
`E2 in [0.000010247382716271102238220335268594..., 0.000010247385354662127143180050165109...]`.
This lies inside frozen G960's wider interval, so there is no conflict. Strict downward rational chosen:
`S2 = 51236913581355511 / 5000000000000000000000`.

## 6. Third-prime geometry from primary source
Candidate box:
- `s in [223/2000,9/80]`;
- `v in [997/10000,1001/10000]`;
- `w in [947/10000,951/10000]`.

Exact ordering: `s>v>w`, `v+w<25/128`, `s+v>25/128`.
At every box corner, the complete primary-source formula has unique winner
`psi(vartheta(v+w),2s+v+w)=vartheta(v+w)`, with minimum gap `127/8000` to all competitors.

Old source-shrunk level covers every physical `0<w<v` before any favorable box is credited:
`vartheta(s+v)-20 eps-(s+3v) >= 79462499/500000000 > 0`.
Improved `Q2=pq` gate:
`vartheta(v+w)-20 eps-(2s+v+w) >= 88699999/500000000 > 0`.
Level gain: `187/8000 > 0`.

Third lower-sieve arguments:
`u0 in [132012499/47550000,133962499/47350000]`,
`u1 in [144949999/47550000,145649999/47350000]`, hence `2<u0<u1<4`. Since `h(u)=log(u-1)/u` is increasing on `[2,4]`, the third-layer correction has favorable sign.

## 7. Disjointness/sign/one-count
Physical separation from the G960 retained core is exact:
`v0+s0-25/128 = 1271/80000 > 0`.
Thus the numerical two-prime and third-prime cores are disjoint.

Nested Buchstab signs remain `-,+,-`. The old third-prime family is reconstructed first; only then is the favorable box upgraded, preventing double count/sign resurrection.

Packet-freeze crude `+1` exponents remain power-saving:
`s+2v <= 3127/10000 < 1`,
`s+v+2w <= 1007/2500 < 1`.
After freezing, residual sieve factors are below `q<p<ell`, so the exposed triple is uniquely recoverable from the modulus; no factor `2`, `3`, or `3!` occurs.

## 8. Third-core interval
Task-owned interval evaluation gives
`E3 lower = 0.000000030973591954777532721746525998704265939875...`.
Strict downward rational chosen:
`S3 = 12389436781911 / 400000000000000000000`.
Total safe subtraction:
`S = S2+S3 = 102783563082258797 / 10000000000000000000000`.

## 9. Requested bracket
Define `F(a)=K417(a)-1.9728-S`.
`certificate.py` certified:
- at `a=1.75105467530`, the entire interval is positive, lower endpoint `>8.617694e-12`;
- at `a=1.75105467531`, the entire interval is negative, upper endpoint `<-8.26677e-11`.
All support conditions remain strict. Therefore the requested bracket passes.

## 10. Tight bracket
`refine_root.py` reruns only the base six-integral coefficient with 1024 exact-rational Simpson panels, importing only task-owned `certificate.py`.

At `aL=8755273376504723/5000000000000000 = 1.7510546753009446`:
`F(aL) in [2.3461473145e-16,8.2247270812e-16] > 0`.

At `aU=17510546753009447/10000000000000000 = 1.7510546753009447`:
`F(aU) in [-6.7833393384e-16,-9.0475957168e-17] < 0`.

Hence
`1.7510546753009446 < a_core < 1.7510546753009447`.
The strongest decimal point on the favorable side proved by these same cores is `1.7510546753009447`. No global optimality is claimed.

## 11. Artifact/status classification
Final task-owned reproducibility set:
- `certificate.py`;
- `certificate.txt`;
- `refine_root.py`;
- `refine_root.txt`;
- `RESULT.md`;
- `TRACE.md`.

Transient `refine_tmp.py` is removed before freeze.

Classification:
- base/two-prime/third-prime scalar bounds and root signs: `finite_verified` interval arithmetic;
- third-prime source winner, exact margins, disjointness, sign chronology: `proved_lemma / primary-source dependent`;
- fixed-target consequence: frozen Route426/G960 endgame plus the rechecked disjoint third-layer lemmas;
- global multi-Buchstab optimum: open;
- binary Goldbach: OPEN.

No Lean/lake command run. No push performed.

## 13. Completion evidence

- LWS child id: `goldbach-g1023-260901`.
- Bound durable logical session: `s_401c3e9cded424188a5ddf3f`.
- Frozen `RESULT.md` SHA-256: `93a8bd7db6b5c2d4ada579186be7a3c346dd5c4e8295b688ce58ff01930d2e99`.
- `RESULT.sha256` sidecar matched the frozen file.
- `RESULT.md` read-only attribute verified.
- LWS completion recorded with `completion_ref=sha256:93a8bd7db6b5c2d4ada579186be7a3c346dd5c4e8295b688ce58ff01930d2e99`.
- Pre-freeze secret scan: zero findings.
- Control-character and trailing-whitespace checks: PASS.
- Python syntax compilation for both task-owned scripts: PASS.
- Final post-completion secret scan: zero findings.
- Final scope/hygiene gate: only `outputs/G1023/` is task-owned; seven final files, no cache/temp files, frozen RESULT hash reverified.
