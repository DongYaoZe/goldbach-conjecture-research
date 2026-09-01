# G854 TRACE

Date: 2026-09-01
Logical session: `s_30f5c17c315495eef333cb7a`

## 1. Assignment and protocol

Read `tasks/G854.md` and `00_RESEARCH_PROTOCOL.md`. Fixed adversarial even `N` maintained throughout. No average-target substitute, no Lean/lake, no push. Output ownership restricted to `outputs/G854`.

Goal: replace Bado's false generic bounded-kernel prime-power deweighting by a proof using the actual congruence discrepancy/modulus weights, and repair the `N-p=1` plus terminal composite-survivor exceptions at `o(C(N)N/log^2N)` cost.

## 2. Dependency gate chronology

At the explicit G824/G830 gate:

- G824: `RESULT.md` attributes `ReadOnly, Archive`; computed SHA-256 `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`; `RESULT.sha256` matched. It became admissible positive evidence before G854's gate, but is irrelevant to this task and was not used mathematically.
- G830: `RESULT.md` attributes `Archive` only; computed hash `87d373a9e6f0b0fd41c665ac8bf44d2e88bc888521c60a3f88e4368ff5b195aa`; no `RESULT.sha256`. It was not frozen/hash-valid and was not used positively.

G850/G851/G853 RESULT files were absent at the source scan and were not used.

## 3. Prior repair ledger read

Read frozen project outputs G796 and G798--G809, focusing on:

- G801: `Omega(1)` endpoint and terminal false survivors `r|N or q|N`;
- G802: exact normalization and the diagnosis that Appendix A drops the modulus sum;
- G804/G808: application-specific repair sketch with divisor support plus reciprocal-phi sum;
- G799/G809: physical coprimality and actual Lichtman coefficient interfaces.

These were used to locate the defect. G854 re-proved the required cleanup lemma self-containedly rather than importing the prior repair sketch as complete.

## 4. Primary-source checks

### Bado

Current ResearchGate author-uploaded preprint record checked on 2026-09-01. Relevant primary text checked for:

- literal `D_{1,2}`/`Omega(N-p)<=2` definition;
- actual discrepancy `1_{uv=N mod m}-1_{(uv,m)=1}/phi(m)`;
- terminal product `P_N(z)` omitting primes dividing `N`;
- Appendix A generic bounded-kernel prime-power claim.

No corrected/withdrawn replacement was found in the status check; source remains recent preprint-level evidence.

### Lichtman

Read directly from `literature/lichtman_2309.08522_source.tar`, SHA-256 `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`, member `primesAPGold2.tex`.

Direct source facts used:

- lines 210--215: a well-factorable sequence factors into two 1-bounded sequences;
- lines 1627--1630: modified Iwaniec linear-sieve weights have the same sieve upper/lower bounds and are well-factorable;
- primary discrepancy formulas retain both the congruence indicator and the expected `1/phi` term.

The current arXiv record for 2309.08522 was also checked. No new external analytic theorem was required for the actual G854 cleanup estimates.

## 5. Main derivation

1. Model the exact two physical modulus families: ordinary `d`, and exposed prime `ell*d` with `P^+(d)<ell`.
2. From well-factorability, conservatively use `|lambda_d|<=tau(d)^B` for fixed B.
3. For fixed `uv!=N`, set `h=uv-N`. Congruence part is supported on `m|h`.
4. Ordinary family: divisor-supported weight `sum_{d|h}tau(d)^B<=tau(h)^(B+1)=N^o(1)`.
5. Exposed family: `P^+(d)<ell` makes `ell` the unique largest prime factor, so `(ell,d)->ell d` is injective; same divisor bound, no ell-family multiplicity.
6. Expected term: squarefree `tau(d)^B/phi(d)<=K^omega(d)/d<=d_K(d)/d`, hence fixed polylog by K-fold tuple expansion. Exposed ell contributes only another harmonic log.
7. Fixed-pair modulus norm is therefore `N^eta+polylog` for `uv!=N`.
8. Proper prime powers in a dyadic R x Q box are `O(sqrt(R)Q+R sqrt(Q))`; because every physical box has R,Q >= fixed powers of N, this is a fixed power smaller than RQ. Multiplying the fixed-pair modulus norm preserves a power saving.
9. Hostile exception `uv=N`: divisor support degenerates. Bound raw modulus mass instead. All actual Bado modulus levels are `N^gamma`, gamma<1 (common envelope gamma=3/5); there are only tau(N)=N^o(1) equality factor pairs. This is power-negligible.
10. `N-p=1`: at most one p=N-1. Also terminal `N-rq=1`: at most one canonical prime pair.
11. Composite terminal survivor: least prime t <=sqrt(N); if t does not divide N it is in P_N and cannot survive. Thus t|N and t|N-rq, so t|rq and t=r or q. Count r|N and q|N exceptional pairs by forgetting primality, obtaining `L N^(29/50+o(1)) + L N^(1/2)` on Bado's range.
12. `C(N)` is bounded below by the positive twin-prime Euler-product constant, so every o(N/log^2N) cleanup is automatically o(C(N)N/log^2N).

## 6. Sign/one-count audit

All prime-power and survivor deletions are positive error estimates after the relevant discrepancy norm/count has been fixed. No Möbius/lower-sieve sign is reused. Physical semiprime squares r=q remain genuine once-counted prime-prime objects and are not confused with analytic proper prime powers p^k in von-Mangoldt deweighting.

## 7. Planned validation

Run a diagnostic checker for exponent/divisor inequalities and small finite survivor characterization; then UTF-8, scope, `git diff --check`, secret scan. Freeze RESULT read-only, hash to RESULT.sha256, durable-complete child, and close Goal/session.

## 8. Pre-freeze validation

Final finite diagnostic output:

- `PASS exact exponent envelopes`
- `PASS finite proper-power sparsity diagnostic`
- `PASS finite terminal-survivor characterization diagnostic`
- `PASS exposed-prime injectivity diagnostic`
- `PASS reciprocal-phi squarefree majorant diagnostic`
- `G854 DIAGNOSTIC PASS`

Repository/output validation before freezing RESULT:

- `git diff --check -- outputs/G854`: exit 0;
- `git status --short -- outputs/G854`: only `?? outputs/G854/`;
- strict UTF-8 decode of RESULT/TRACE/checker: `UTF8_PASS`, no U+FFFD;
- scoped secret-pattern scan: `SECRET_SCAN_PASS`;
- task-owned files confined to `outputs/G854/`;
- no Lean/lake command was run;
- no push was performed.

## 9. Freeze and durable completion

`RESULT.md` was set read-only before hashing. Final SHA-256:

```text
2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345
```

`outputs/G854/RESULT.sha256` records the same digest. The durable child `goldbach-g854-260901` was bound to logical session `s_30f5c17c315495eef333cb7a` and completed with completion reference

`sha256:2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345:outputs/G854/RESULT.md`.

LWS returned `durable_task_status=completed`, `legacy_task_state=COMPLETED`, generation 0, protocol revision 1.
