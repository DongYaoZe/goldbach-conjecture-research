# G963 TRACE — hostile duplicate of G898 second-correction root

Date: 2026-09-01
Logical session: `s_8835c8cfb3aa247ca09d2926`
LWS child: `goldbach-g963-260901`
Write scope: `outputs/G963/**` only.

## T00 — protocol and task

Read `tasks/G963.md` and `00_RESEARCH_PROTOCOL.md` before substantive work. Fixed one adversarial sufficiently large even `N`; no target averaging. No Lean/lake, no push. Physical one-count and sign chronology retained. G963 is not STRICT BLIND.

Started durable session and Goal plan. Bound LWS child to the session before finalization.

## T01 — evidence integrity

Validated current RESULT hashes and read-only status:

- G850 `ba9606f246a6fddb3dcbb7c2294fcf26db0c0c611f80196c2697caac76fae97c`;
- G851 `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`;
- G856 `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`;
- G894 `17015757237ebbbe30e90f1a5a2690aead25858371710b98f7805f33aac7ee0f`;
- G898 `546fbf0a2df6a923f5fe2b15730cb07b28fab182964ea2b38229c25f2d1d87d0`.

All sidecars matched and all five RESULT files were read-only.

G901 checkpoint: RESULT hash `3226480e5412589ee2bb5623fed8d0f000991e19207ad97185e66d3dc5403264`, but no RESULT.sha256 and not read-only. Classified provisional comparator; no positive dependence.

## T02 — primary source

Directly inspected local primary source archive

`literature/lichtman_2309.08522_source.tar`

SHA-256 `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

In `primesAPGold2.tex` read:

- Proposition `proposition:MainProp` (displayed Proposition 5.2 interface): literal Q1/Q2/Q3 conditions, 1-bounded coefficients, rough/Siegel-Walfisz short factor and supremum over `0<|a|<x^(1+epsilon)`;
- Proposition `proposition:DoubleDivisor`: `Q <= (x/M)^(2/3-3epsilon)` and supremum over nonzero residue.

Fresh arXiv status check: arXiv:2309.08522 still displays only v1, submitted 2023-08-30. Fresh Romanian Academy journal check still lists Runbo Li's 2026 published article and the PDF states the 1.9728 fixed-even-target theorem.

## T03 — reconstruct G898 rectangle

Recomputed exact branch locations and margins on

`s in [393/2000,79/400]`, `t in [389/2000,39/200]`.

Exact:

- theta(t)-theta(s) >= 11/8000;
- theta(t)-2s-t >= 3/400;
- theta(s)-s-2t >= 11/1600.

Verified G898's improved source assignment `Q2=m` and baseline assignment `Q2=ell` on R against the literal source exponents.

## T04 — hostile global-consistency test

Found the main write-up defect: G898 proves old-level two-exposed transfer only on R but then uses a differential-difference identity whose interpretation as a local replacement requires the complete second-Buchstab family to be available at the old level.

Derived exact repair. For all `0<t<s` and all G898 s,

`theta(s)-s-2t > theta(s)-3s >= 3/1600`.

Therefore the baseline Q2=ell two-placement argument covers every second-prime Type-II cell. No-medium branch inherits G851 fixed reserve. Moving-cutoff error remains power-saving since `s+2t<3s<=237/400<1`.

Classified G898 as REPAIR, not FAIL.

## T05 — sign and normalization

Reconstructed physical chronology before any absolute norm:

first Buchstab layers are positive and globally subtracted; opening a first layer produces negative auxiliary second layers inside its lower bound, hence positive refill terms after the outer minus. A stronger upper bound on a refill decreases the final upper coefficient. Thus `-C2` has the correct sign.

Checked normalized sieve equation `(u fbar(u))'=Fbar(u-1)` and differentiated `fbar(D_s/t)/t`. On R, 1<v0<v1<3, hence Fbar=1/u and the difference yields exactly G898's C2 integrand. The factor 4 is inherited from G856's outer density.

No sign resurrection, factor-2 defect or physical double count found.

## T06 — independent numerical diagnostic

Created dependency-free `diagnostics.py` using exact Fraction checks and Decimal composite Simpson. This is diagnostic only, not an interval proof.

Output recorded in `diagnostics.txt`:

- all-family repair margin 3/1600;
- moving-cutoff exponent ceiling 237/400;
- C2 ~ 2.8067109725980127213384069775e-6;
- K2(1.7510557131)-1.9728 ~ +2.97175666e-10;
- K2(1.7510557132)-1.9728 ~ -6.15771484e-10;
- at 1.7510548, G898 still has excess ~8.336422188e-6.

These independently agree with G898's frozen interval bracket; the frozen G898 checker remains the rigorous numerical certificate.

## T07 — comparison with G901

Read G901 RESULT/certificates as provisional only. Its general finite source-assignment polytope includes G898's q2=m assignment structurally. Its actual certified gain uses a different triangle with product q2=ell*p and is much larger numerically. Persisted provisional certificate claims a=1.7510548 with positive margin after correction.

Conclusion: if G901 later freezes and survives hostile audit it numerically supersedes G898, but G898 remains a separate legal nonzero second-correction witness after the T04 repair.

## T08 — mathematical verdict before freeze

Final classification fixed before file integrity operations:

- G898 as written: REPAIR;
- missing theorem: complete old-level second-prime family;
- exact repair margin: 3/1600;
- after repair: PASS as internal second-correction lemma;
- frozen root bracket survives;
- no sign/range defect survives the repair;
- G901 provisional stronger structural/numerical comparator;
- Goldbach OPEN.

Final scope/freeze/hash/secret/durable-completion evidence is appended below after those operations. RESULT.md will not be modified after freeze.
