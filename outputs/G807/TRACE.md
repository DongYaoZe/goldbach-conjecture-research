# G807 TRACE

Task: optimize the bad-semiprime threshold conditional on certified inputs.
Target: one adversarial sufficiently large fixed even integer `N`.
Write scope: `outputs/G807` only.
Durable child: `goldbach-g807-260901`.
Logical session: `s_6f853751039044f0ff1266be`.

## 1. Intake and protocol

- Read `tasks/G807.md` and `00_RESEARCH_PROTOCOL.md`.
- Enforced fixed-target rather than target-average reasoning.
- Enforced physical one-count/sign chronology: no Mobius/Heath–Brown/root-number sign may be reused after an absolute norm destroys it.
- Enforced frozen/provisional separation for Wave34 siblings.
- No Lean/lake; no push; no writes outside `outputs/G807`.

## 2. Evidence status audit

During the first pass, many G798–G806 siblings were still unfinished. Their status was repeatedly refreshed instead of assuming completion.

At the final pre-freeze status check:

- G797 `RESULT.md` + matching `RESULT.sha256`: frozen.
- G798 result existed but hash was not valid/present for its current bytes: not positive frozen evidence.
- G799 frozen/hash-valid.
- G800 frozen/hash-valid.
- G801 frozen/hash-valid.
- G802 frozen/hash-valid.
- G803 frozen/hash-valid.
- G804 no result.
- G805 frozen/hash-valid.
- G806 result existed but was not hash-valid at the cutoff.

This status audit forced the main distinction in RESULT.md: the Bado refined route is not a currently closed Wave34 architecture because frozen G799–G802 themselves record blocking repairs, while G805 supplies an independent frozen bad-count coefficient.

## 3. Primary/source interface trail

The task session read the Bado primary preprint and the relevant source-facing project audits. The source/status conclusions used are:

- Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, author upload dated 2026-08-19, DOI `10.13140/RG.2.2.17384.64003`; G797 confirms that it remains an unpublished preprint at the project cutoff.
- Jared Duker Lichtman's uniform propositions are compatible with a growing fixed Goldbach residue at the statement level, but frozen G799/G800 find unresolved transfer/factorization interface obligations in Bado as written.
- Runbo Li's `1.9728` lower bound is a published primary-source theorem, while the dedicated G806 hostile project audit was not frozen when G807 was finalized.
- Frozen G805 independently derives its bad-semiprime upper coefficient from standard Bombieri–Vinogradov plus the classical linear upper sieve.

No metadata/status statement was treated as validation of Bado's mathematics.

## 4. Strict frozen optimization

Frozen G805 gives

`K_BV(a)=8(2-a-log(a-1))`.

Its derivative is negative for `1<a<2`, so the crossing with `1233/625` is unique.

A persisted interval calculation was added to `verify_interval.py`. It proves:

- at `a=1.88057742355`, `K_BV(a)-1.9728 > 0`;
- at `a=1.88057742356`, `K_BV(a)-1.9728 < 0`.

Therefore

`1.88057742355 < a_BV < 1.88057742356`.

This is the strict currently frozen coefficient threshold.

## 5. Support audit for the refined Bado coefficient

The key support issue is that the refined local correction is stated only for

`L <= 125/221`, equivalently `rho >= 96/221`.

At the advertised `a=221/125`, the bad-range lower endpoint is exactly

`tau(a)=96/221`.

For any smaller `a`, `tau(a)<96/221`; hence applying the full refined correction all the way down to `tau(a)` would use `Delta(L)` at `L>125/221`, outside the support supplied by the audited local proposition.

G807 therefore defined the support-capped optimization: use the refined correction only on its legal support and revert to the baseline outside it. For `a<=221/125` this yields

`K_cap(a)=4(2-a-log(a-1))-E_legal`,

with

`E_legal = integral_{1/2}^{125/221} Delta(L)/(L(1-L)) dL`.

This preserves the outer Buchstab saving sign and never revives an internal coefficient sign after norming.

## 6. Algebraic reduction of the correction integral

The double correction integral was reversed analytically before numerical work. It becomes `E_plus-E_minus`, six smooth one-variable integrals.

`E_plus` split points:

- `s=1/9`;
- `s=29/221`, where the available upper `L` boundary changes;
- `s=25/128`, where the anatomy function branch changes;
- `s=19/96`.

`E_minus`, after `x=s/L`, split points:

- `x=1/5`;
- `x=2/9`;
- `x=29/125`;
- `x=1/3`.

The explicit integrands are preserved in `verify_interval.py`.

## 7. Validated numerical method

The load-bearing computation uses the existing Anaconda Python with SymPy 1.14.0 and mpmath 1.3.0 interval arithmetic.

For each of the six one-dimensional pieces:

- 128 equal panels are used;
- Simpson values are interval-evaluated;
- the fourth derivative is generated symbolically by SymPy;
- each exact rational derivative panel is widened outward before interval evaluation;
- each panel receives the rigorous remainder enclosure
  `(B-A)^5 max|f''''| / 2880`.

No floating-point plot or unvalidated quadrature is load-bearing.

Reproduced enclosure:

`E_plus = [0.8247061344005840058698292395688607986,
           0.8247061344053912019226871371377008949]`

`E_minus = [0.6605306451879969382768585079913866306,
            0.6605306451905520389681374696821181663]`

`E_legal = [0.1641754892100319669016917698867426324,
            0.1641754892173942636458286291463142642]`.

## 8. Conditional support-capped root

Because `K_cap` is strictly decreasing, two rational endpoint signs suffice.

The persisted certificate proves:

- `K_cap(1.75147434130)-1.9728 > 0`;
- `K_cap(1.75147434134)-1.9728 < 0`.

Therefore

`1.75147434130 < a_cap < 1.75147434134`.

At the rational point `a=219/125=1.752`, the certificate gives

`K_cap(a) in [1.9679003309117946466105522046465363022,
             1.9679003309191569433546890639061079341]`,

so the gap below `1.9728` is greater than `0.0048996690808430566`.

This calculation is classified `conditional`, because frozen G799–G802 show that the analytic Bado interfaces are not all certified as written.

## 9. Exploratory root distinction

Bado reports a lower numerical optimum near `1.7510558`. G807 does not promote it. At that value the bad-range lower endpoint extends into the strip corresponding to `L>125/221`; using the full correction there extrapolates beyond the audited support.

Thus:

- `a_BV ~ 1.88057742356`: strict frozen coefficient threshold;
- `a_cap ~ 1.7514743413`: rigorous numerical optimum conditional on repairing/certifying the refined analytic interface, with support clipped correctly;
- `~1.7510558`: exploratory extrapolated optimum only.

## 10. Reproducibility file

`outputs/G807/verify_interval.py` is the persisted verifier. A final execution after adding both root certificates completed successfully and all sign assertions passed.

## 11. Conclusion before completion operations

G807 found no basis to claim binary Goldbach or to promote the refined Bado exponent as a current verified theorem. The strict frozen coefficient architecture crosses at `a_BV`, while the repaired-support Bado-shaped architecture has the stronger conditional crossing `a_cap`. Goldbach remains OPEN.

Final validation before hashing:

- reran `verify_interval.py`: all interval/root sign assertions passed;
- owned file set before digest: `RESULT.md`, `TRACE.md`, `verify_interval.py`;
- scoped Git status: `?? outputs/G807/` only within this child scope;
- trailing-whitespace scan: initially found only deliberate Markdown double-space line endings, which were removed; repeated scan clean;
- `git diff --check -- outputs/G807`: clean;
- Local Shell MCP `secret_scan` on `outputs/G807/*`: no findings.

`RESULT.md` was then SHA-256 hashed and frozen read-only. Final digest:

`961494ec8a3c6c659faea692997337030ea95862ea06f08e11f0b8a5b8085dfd`

`RESULT.sha256` records the same digest; a post-freeze hash comparison returned `True`, and the read-only attribute was verified `True`.

## 12. Durable completion receipt

LWS durable completion succeeded for `goldbach-g807-260901` with completion ref

`sha256:961494ec8a3c6c659faea692997337030ea95862ea06f08e11f0b8a5b8085dfd`.

Returned state: `durable_task_status=completed`, `legacy_task_state=COMPLETED`, generation `0`, protocol revision `1`.

No edit to `RESULT.md` was made after hashing/freezing. Logical-session completion follows after the final trace/secret/hash-preservation check.
