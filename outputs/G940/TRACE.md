# G940 TRACE

Date: 2026-09-01
Durable logical session: `s_7ee035c09895f37e2f44003c`

## Assignment

Read `tasks/G940.md` and `00_RESEARCH_PROTOCOL.md`.  Task: attack the matched short-`k` complement left by G880 at one fixed adversarial even target, preserve signs/one-count, use primary/current sources for any positive external theorem, and return either arbitrary-log deletion or the sharpest exact obstruction.

Task SHA-256: `76beb76340ce4e254f914cd48a3d0f938c62d8041f7fb2b254934b01ff607089`.
Protocol SHA-256: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

## Durable work chronology

1. Started durable session `s_7ee035c09895f37e2f44003c` and Goal plan `8837272012804a52a9bfe76a75de6d53`.
2. Dependency-gated G880/G716/G732/G784/G835.  Later, after the user resumed G940, used frozen G939 as the actual repaired starting theorem.
3. Verified frozen/read-only/hash-valid status of G879, G882, G939, G755, G783, G832, G595, G609.  G830 remained unfrozen (no sidecar, RESULT not read-only) and was not used positively.
4. Recovered from G939 the repaired full-line derivative-to-physical-`k` residue and the surviving Pólya--Vinogradov short endpoint.
5. Recovered G595 primitive-collapse algebra and G716 matched-conductor support.  Inspected G755/G783/G832 to avoid illegally transporting short-`v` fixed-`z` support formulas into the matched-long third-residue corridor; those finer formulas are comparison/scope evidence only in G940.
6. Noticed the key frozen G882 consequence: the synchronized exceptional conductor obeys `q_* >>_C (log N)^C` for every fixed `C`.  This makes any fixed conductor-power character-sum saving sufficient for arbitrary-log deletion after fixed-log restoration.
7. Searched for a source-legal short character theorem.  Preserved and read Heath-Brown, arXiv:1203.5219v2.  The current arXiv record was checked live on 2026-09-01: v2 (2012-05-08) is current; no withdrawal/later correction is listed.
8. Directly re-read KMT's primary `kmt_mainthms.tex`, especially the proof of `cor_mobius`, which states the Landau--Page/Siegel exceptional-modulus divisor `q0 >> (log X)^A`.  Current Wiley publication page was checked live on 2026-09-01; the 2023 Proc. LMS article remains current.
9. Proved an elementary conductor reduction: primitive real `q_*=q_2 q_o`, `q_2 in {1,4,8}`, `q_o` odd squarefree.  This avoids needing a composite non-cube-free Burgess theorem: split the bounded 2-adic classes and apply the cube-free theorem to `q_o`.
10. Derived the exponent ledger.  For fixed `eta`, choose `r>=max(3,ceil(1/eta))`, source epsilon `eta/4`.  Heath-Brown's displayed theorem is a `3r`-moment estimate whose RHS carries `q^epsilon`; after `J=1` and taking the `3r`-th root, this contributes `q^(epsilon/(3r))`.  Thus at `K>=q_*^(1/4+eta)`, the relative Burgess exponent is at most `-2eta/(3r)`.  Define `delta_eta=2eta/(3r)>0`.
11. Combined maximal Burgess with the frozen G609/G939 physical weight variation bound by Abel summation.  This yields relative `q_*^{-delta_eta}` before positive restoration.
12. Used G882/KMT super-polylog lower bound to pay arbitrary fixed powers of `log N`, including the complete G879/G939 h/tau/localizer/one-count/residue-band restoration.
13. Concluded the new theorem: every legal G939 matched-corridor cell with `K>=q_*^(1/4+eta)` is arbitrary-log negligible, for every fixed `eta>0`.  Survivor: `K<q_*^(1/4+eta)`; exact eta=0 not claimed.

## Diagnostic chronology

Created `CHECKER.py` to check:
- 2-adic residue splitting;
- Burgess exponent inequalities;
- the 2-adic square subgroup used in the conductor lemma.

The first run failed because the diagnostic compared zero-valued nonunit 2-adic residue classes with a split representation that intentionally omitted them.  This was a checker bookkeeping defect, not a mathematical counterexample.  The checker was patched to compare the nonzero character support and rerun successfully.  During pre-freeze validation `checker.txt` was also normalized from PowerShell UTF-16 output to UTF-8; its recorded SHA-256 was refreshed.  A temporary concern that `epsilon=eta/4` was too large was resolved by rereading the source normalization: the epsilon sits in the `3r`-moment exponent and becomes `epsilon/(3r)` after taking the root.

```text
G940 DIAGNOSTIC CHECK PASS
two_adic_residue_split_checks 825
burgess_exponent_ledger_checks 5
two_adic_square_subgroup_checks 9
finite checks are diagnostic only
```

## Positive project dependencies

```text
b530a15626751b5fa60eaf65ef86f88480d143271d31ff9a3e5e9ae742ebb5bc  G879
832adb8c2e81178ca6baec776d9213c8b5a6f4b1efe41f743723b89e528b6364  G939
d853d388c7b24617ea2ae92995e5858fa9037b1ec8ebc72c584e5a8ea9107311  G882
bdbcca9064dca723e191b39efb13fd87ea03e93ec53d4ed8dbcc9146a3525e06  G595
40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364  G609
c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371  G716
```

## Primary sources

Heath-Brown, *Burgess's Bounds for Character Sums*, arXiv:1203.5219v2:
- PDF SHA-256 `6c97675278fa084b75741481c0e959b5926661a09d977a466afa0d84bd46e22f`.
- text SHA-256 `fb80051d07ff02159861285107e8367f81db6de7f46b3a2f261ce99bfc42813d`.

Klurman--Mangerel--Teräväinen primary TeX:
- `kmt_mainthms.tex` SHA-256 `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`.

## Sign / quantifier audit

- Fixed adversarial even `N` throughout.
- No target average used.
- `mu(hv)mu(g_h)=mu(v)mu(t_h)` retained; no `mu(h)` resurrected.
- Factor-side Möbius sign consumed by the exceptional projector pole is never reused.
- `chi_*(k)` is used once, before positivity, in Burgess/Abel summation; never reused afterward.
- One-count data remain deterministic physical selectors and are restored only after the row estimate.
- `eta>0` is fixed; no moving `eta(N)->0` claim.
- Finite computations are diagnostic only.
- No Lean/lake. No push.

## Final mathematical status

G940 proves a new component theorem reducing the matched-corridor short-`k` threshold from square-root to `q_*^(1/4+eta)` for every fixed `eta>0`, with arbitrary-log saving after full physical restoration.

The sub-quarter endpoint, separate matched short-`v` survivor, high-actual-conductor branch, H4, and binary Goldbach remain OPEN.

## Pre-freeze verification

- `CHECKER.py`: PASS after final rerun.
- UTF-8 validation: PASS for RESULT/TRACE/SOURCE_HASHES/checker files; no U+FFFD replacement characters.
- All recorded `SOURCE_HASHES.txt` entries recomputed exactly.
- Positive project dependencies recomputed against their sidecars and confirmed read-only/hash-valid.
- `git status --porcelain=v1 -- outputs/G940`: only the owned `outputs/G940/` tree is new.
- `git diff --check -- outputs/G940`: clean.
- Local secret scan over `outputs/G940/**`: zero findings.
- No Lean/lake, push, reset, rebase, or clean command was used.

Final completion:

- `RESULT.md` frozen read-only.
- Final SHA-256: `819a707d74b3e72ec1702235de1f5aa4a811be0d2da2929e07ce1144da3219d6`.
- `RESULT.sha256` written and immediate recomputation matched exactly.
- LWS child `goldbach-g940-260901` bound to durable session `s_7ee035c09895f37e2f44003c`.
- `python -m lws child-complete ... --json` returned `durable_task_status: completed` with the same SHA-256 completion reference and legacy state `COMPLETED`.
