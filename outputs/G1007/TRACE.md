# G1007 TRACE

Date: 2026-09-01  
Durable child: `goldbach-g1007-260901`  
Logical session: `s_9a5ecd3dfbd38d104e34a836`

## Constraints followed

- Fixed one adversarial sufficiently large even target `N`; no target averaging.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G1007.md` first.
- G1007 is not STRICT BLIND; task explicitly requires re-auditing G887/G949/G837.
- Wrote only under `outputs/G1007`.
- No Lean/lake.
- No git push.
- No physical Mobius/kappa/root-number sign was reused after the inherited positive physical energy.
- The still-live DFI residue/product-character phase was used only before the new q-Hilbert positivity.

## Chronology

1. Started a new durable Local Shell logical session `s_9a5ecd3dfbd38d104e34a836` and put it in Goal mode.
2. Bound durable child `goldbach-g1007-260901` to that session through LWS.
3. Read protocol and G1007 task packet.
4. Read finalized/read-only `outputs/G887/RESULT.md`, `outputs/G949/RESULT.md`, and `outputs/G837/RESULT.md` as the explicitly requested audit targets.
5. Re-opened the raw physical normalization and chronology in finalized/read-only G649, G743, G748, G749, and G792.
6. Recorded exact SHA-256 hashes and read-only status for all positive project inputs.
7. Reconstructed the q-channel ledger from the physical `P^6` output norm rather than accepting G887's exponent interpretation.
8. Introduced exact q-dependent channel mass `m_q=sum_a |lambda_{q,a}|^2`, downstream direct-sum mass `D_q`, and calibrated Hilbert mass `H_Q=sum_q m_q D_q`.
9. Proved the weighted q-dependent sharpening of G837:
   `E_Q << P^o H_Q`, using weighted Cauchy plus G837's pointwise `|R_q|^2 <= (q,d)/q` and dyadic gcd sum.
10. Compared with blind q-Cauchy, which gives `E_Q << Q^(1+o) H_Q`; hence q coherence removes an artificial factor Q relative to that same diagonal mass.
11. Hostile calibration check: the physical `P^6` bound controls coherent output energy, not the direct-sum mass `H_Q`. A one-active principal-q channel gives `E_Q ~ H_Q`; a two-channel cancellation model shows output energy can be tiny while direct-sum mass is positive. Thus no physical `Q^-1` follows from G837 alone.
12. Reconciled with G743/G748/G749: the q-cell density and common-r/d density already participate in re-certifying the repaired normalization at `P^6`; G837 meets the common-q coherence qualification and must not be double-counted as a second physical q saving.
13. Derived the minimal successor calibration `H_Q << P^6/Q`; under worst top-coprime envelope `m_q <= Q^(2+o)`, a sufficient direct-sum statement is `D_Q << P^6/Q^3`.
14. Noted that even after a genuine top `Q^-1` calibration, the separate `P^(-2 delta)=C^(-delta)` common-k/orbital gain remains open.
15. No new external theorem was used positively; all new claims are exact Hilbert algebra or deductions from finalized project inputs. Therefore no new external correction/withdrawal audit was required.

## Input hashes

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
b1edc0fa28947049450f2916e72c753cc0ef38208339ab7c0d60bfb793d4f573  tasks/G1007.md
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a  outputs/G743/RESULT.md
86d98e99cc8f8620eb24fc1501af0fcd9c21a8b9b408f8788747c6621ea2d35c  outputs/G748/RESULT.md
1a150aabd4804fffdc9ffd9afce9293651c549837efb04d79c263c23da75ba1c  outputs/G749/RESULT.md
de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1  outputs/G792/RESULT.md
ed5bbd9017c45e8f923481d44a94f1885e3f33bc3bc5cabf0d817ae6077607d1  outputs/G837/RESULT.md
09d93ed8515933cb9826eae8d1a12c4f946a781b5318b032c121e8d9f888f181  outputs/G887/RESULT.md
52260c100685ea22b766cb418e9358292fe2281f64f958f83fd7b45e96d92040  outputs/G949/RESULT.md
```

## Classification of new work

- `proved_lemma`: q-dependent weighted Hilbert estimate `E_Q << P^o H_Q`.
- `proved exact`: blind q-Cauchy comparison `E_Q << Q^(1+o) H_Q`.
- `proved no-go`: coherent output bound does not reverse-control direct-sum mass; one-active principal q rules out a uniform extra `Q^-1` from G837.
- `proved bookkeeping consequence`: G837 is loss-prevention relative to the physical `P^6` ledger unless an independent direct-sum calibration is added.
- `open`: calibrated baseline `H_Q << P^6/Q`.
- `open`: full-conductor/common-k `C^-eta` gain with fixed `eta>delta`.
- `open`: I30 and Goldbach.

## Finalization checkpoint

- `CHECKER.py` passed and final output was captured in UTF-8 `CHECKER.txt`.
- Scope check listed only G1007-owned files under `outputs/G1007`; `git status --short -- outputs/G1007` showed only the untracked G1007 directory; `git diff --check -- outputs/G1007` was clean.
- Pre-freeze `secret_scan` over `outputs/G1007/**/*` returned no findings.
- Final RESULT SHA-256: `0828c3b9b9dad5574d57668527c16849e94507e9b2aedc7266e203f2953524d9`.
- `RESULT.sha256` written in standard `hash  path` form.
- Final post-freeze `secret_scan` returned no findings.
- LWS `child-complete` succeeded: durable task status `completed`, completion ref `outputs/G1007/RESULT.md@sha256:0828c3b9b9dad5574d57668527c16849e94507e9b2aedc7266e203f2953524d9`.
- Goldbach remains OPEN.
