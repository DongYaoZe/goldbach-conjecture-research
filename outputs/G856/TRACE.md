# G856 TRACE

Task: `G856 — Optimize the fully repaired bad-semiprime architecture`  
Durable logical session: `s_b20a7f4485fbe016b4e04634`  
Date: 2026-09-01

## 1. Assignment and protocol

Read:

- `tasks/G856.md`;
- `00_RESEARCH_PROTOCOL.md`.

Hard constraints observed:

- one adversarial fixed even `N` throughout;
- no average-`N` substitution;
- preserve one-count/sign chronology;
- no positive use of unfinished siblings;
- direct primary-source check for external positive theorems;
- no Lean/lake;
- no push;
- all writes confined to `outputs/G856`.

## 2. Initial dependency gate

At task start, `outputs/G850`--`outputs/G855` had no usable frozen results. In particular the task premise “after repaired theorem support is established” could not be silently assumed.

Relevant earlier frozen evidence was inspected:

- G798--G809 repair/audit wave;
- G807 optimization result;
- G805 independent classical bad-count bound.

At this initial gate G824 had become frozen/hash-valid but is unrelated to the Bado optimization and was not used. G830 remained unfinished and was not used.

## 3. Primary-source reread

### Bado

Directly read the current ResearchGate full text of:

Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, 19 Aug 2026, DOI `10.13140/RG.2.2.17384.64003`.

Checked specifically:

- Proposition 4.5: transfer range `21/50<rho<1/2`, `max(1/9,2L-1)+eps<s<19/96-eps`;
- Lemma 5.2: printed cap `L<=125/221`;
- Proposition 5.3: same printed cap;
- Proposition 5.4: global coefficient formula and its “more generally” sentence;
- Section 8: complete correction and reported numerical root `1.75105580114...`.

The current page still labels the item a preprint / early-stage work. No replacement correction or withdrawal notice was found in the current status check. Bado is treated as an audit target, not established literature.

### Runbo Li

Directly checked the local primary published source:

`outputs/G806/sources/li_2026_published.pdf`

SHA-256:

`bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

Theorem 1.1 gives the fixed-even-`N` lower coefficient `1.9728` in the same `C(N)N/log^2 N` normalization. Current web status still identifies the paper as published in *Mathematical Reports* 28(78), 1--2 (2026), DOI `10.59277/mrar.2026.28.78.1.2.39`; no correction/retraction affecting this theorem was found.

## 4. First important finding: G807's cap is not Proposition 4.5's wall

Frozen G807 treated `L<=125/221` as the legal correction support and therefore obtained

`1.75147434130 < a_cap < 1.75147434134`.

Direct source reread showed a sharper distinction:

- Proposition 4.5 transfer: `L<29/50`;
- Lemma 5.2 / Proposition 5.3 printed proof: `L<=125/221`;
- Section 8 numerically integrates beyond that printed cap.

This created the exact G856 question: is the Section-8 extension illegitimate extrapolation, or does the elementary Lemma-5.2 proof actually extend to the full transfer range?

## 5. Support-extension proof

Rechecked every inequality used in Lemma 5.2.

For `1/2<=L<29/50`, `sigma(L)=max(1/9,2L-1)` and `sigma(L)<s<19/96`:

1. If `s<=25/128`, `theta(s)=(1+s)/2>L` from `s>2L-1`.
2. If `s>=25/128`, `theta(s)>=theta(19/96)=19/32`, and
   `19/32-29/50=11/800>0`.
3. Every theta branch exceeds `3s` before `19/96`.
4. For `u0=L/s-1`:
   - if `L<=5/9`, `u0<=9L-1<=4`;
   - if `L>=5/9`, `u0<=(1-L)/(2L-1)<=4`.
5. For `u1=theta(s)/s-1`:
   - first branch max is exactly `4` at `s=1/9`;
   - second branch at `25/128` is `757/325<4` and decreases;
   - third branch at `25/128` is `103/50<4` and decreases.

Therefore the explicit lower-sieve formula remains valid throughout the entire transfer range.

Hostile reread of Proposition 5.3's proof found no other use of the special number `125/221`: after Proposition 4.5 is invoked, the cap enters through Lemma 5.2 to guarantee `theta>L` and `u0,u1<=4`. The baseline transfer also remains legal because `rho>21/50>103/256`. Replacing that lemma by the strengthened version therefore extends the same local coefficient to `L<29/50`. At the final dependency gate frozen G851 supplies the repaired Proposition 4.5^R needed to make this extension unconditional within the current project audit chain.

`support_checker.py` was written as a diagnostic exact-rational guard. Its output:

`G856_SUPPORT_CHECK=PASS`

with the exact endpoint margins recorded in `support_checker.txt`.

## 6. Positivity / monotonicity audit

Needed a rigorous unique-root argument, not just a numerical solver.

For `0<=u<=4`, `h(u)<=log(3)/4`. Therefore

`Delta(L) <= (75 log 3)/19`.

On `L<29/50`, `4/L>200/29`, and the latter exceeds `(75 log 3)/19`. Hence the local coefficient `4/L-Delta(L)` stays positive.

Therefore the global `K(a)` is strictly decreasing as its lower rho endpoint `tau(a)` increases. A sign-changing interval bracket proves a unique crossing.

## 7. Exact reversal of the full correction

Generalized the frozen G807 interval calculation from a fixed upper support `U=125/221` to the moving upper endpoint

`U=1/a`.

Set

- `b=2/a-1`;
- `d=2-a`;
- `C=-log(a-1)`.

In the root neighborhood the reversed double integral has the stable branch structure

- `1/9<b<25/128`;
- `2/9<d<1/3`.

The exact double correction reduces to six smooth one-dimensional integrals. These formulas are written explicitly in `RESULT.md` and implemented in `verify_full_interval.py`.

## 8. Validated interval computation

Created/retained diagnostic bundle:

- `CHECKER.py` + `checker.txt`: early exact-rational support margins and the `a=1.752` transfer margin;
- `crosscheck.py` + `crosscheck.txt`: non-rigorous high-precision quadrature cross-check of `Delta(L)` and the full coefficient;
- `verify_cap.py` + `cap_numeric.txt`: rigorous reproduction of the old frozen G807 literal support-capped threshold;
- `verify_full.py` + `full_numeric.txt`: first rigorous full-support interval bracket at 8 decimal places;
- `support_checker.py` + `support_checker.txt`: strengthened exact-rational endpoint/branch checker;
- `verify_full_interval.py` + `interval_certificate.txt`: final narrow rigorous full-support root certificate used in RESULT.

The non-rigorous `crosscheck.py` is diagnostic only. The load-bearing numerical certificate is `verify_full_interval.py` / `interval_certificate.txt`.

Method:

- mpmath interval arithmetic at 70 decimal digits;
- exact rational panel endpoints;
- one-panel Simpson rule;
- exact fourth-derivative remainder bound
  `(B-A)^5 max|f''''| / 2880`;
- rational endpoints widened outward before interval derivative evaluation.

The run used the existing Anaconda Python and completed successfully.

Certified signs:

- at `a=1.7510558011`, `K(a)-1.9728>0`;
- at `a=1.7510558012`, `K(a)-1.9728<0`.

Hence

`1.7510558011 < a_* < 1.7510558012`.

At `a=219/125=1.752`, the certified margin is

`1.9728-K(a) > 0.0086151358569807952`.

At `a=221/125=1.768`, the full correction gives `K(a)` around `1.819686694125...`, showing that the paper's hand-rational theorem point uses only a small fraction of the available correction.

## 9. Dependency refresh and final gate

During G856 the sibling state changed in stages. The chronology matters and is preserved explicitly.

First:

- G852 became frozen/hash-valid, SHA-256 `49fd19b1f440c062e8239f8f30c8db5648803964e20fdd7d9d4c50d386ca388e`: PASS standalone two-log repair;
- G854 became frozen/hash-valid, SHA-256 `2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345`: PASS AP-specific prime-power/survivor repair;
- G855 became frozen/hash-valid, SHA-256 `57156d42c5f68d70481eac6ead89021f2fedba90b2f261d4d090981b1d57be9a`: verdict REPAIR solely because its own dependency gate had closed before G850--G854 existed. Its scalar endgame, fixed-N count bridge, normalization and sign chronology were already marked VERIFIED.

At the **final G856 dependency gate**:

- G851 became frozen/hash-valid/read-only, SHA-256 `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`, with final verdict **PASS for repaired Proposition 4.5^R**. It explicitly promotes the repaired distribution-transfer module to an internal proved-lemma/theorem on the original paper-used range `21/50<rho<1/2`. Its task packet authorized this independent reconstruction because G850 was absent;
- G853 became frozen/hash-valid/read-only, SHA-256 `c1ffd8fb0f53fc5f4ac61a6d4743e43f290818d8eb5fe663373861804a1e181e`, with PASS for the small-`nu` Type-II endpoint repair;
- G852 and G854 remained frozen PASS as above;
- G850 remained absent, but is no longer a logical blocker because frozen G851 exercised the packet's explicit fallback and independently reconstructed/hostilely certified the repaired proposition.

No unfinished sibling is used positively in the final G856 conclusion.

## 10. Result status after the final gate

`RESULT.md` records the now-closed chain:

1. **Mathematical optimization / support:** proved. The literal `125/221` cap is removable to the repaired transfer wall `29/50`; the full root is interval-certified at `1.7510558011<a_*<1.7510558012`.
2. **Repaired analytic upper theorem:** frozen G851 supplies the hostilely certified repaired Proposition 4.5^R, while frozen G852/G853/G854 independently close the principal local repair/cleanup modules.
3. **Endgame integration:** frozen G855 already verified the scalar count implication, common normalization and sign chronology conditional only on the repaired upper theorem. Re-running that conjunctive gate with the later frozen modules closes the former REPAIR condition.
4. **Project-level theorem:** for every fixed `a>a_*`, the repaired chain gives Proposition `(1+a)` for all sufficiently large even `N`; in particular `(1+1.752)` is an explicit verified project point below `1.768`.

This does **not** certify the August-2026 Bado preprint verbatim and does not claim peer-reviewed external acceptance. The theorem is the repaired, reconstructed and internally audited chain.

Binary Goldbach remains OPEN.

## 11. Protocol closeout

Final support diagnostic: `G856_SUPPORT_CHECK=PASS`.

`python -m py_compile outputs/G856/support_checker.py outputs/G856/verify_full_interval.py` passed. The transient `__pycache__` directory was removed.

The persisted load-bearing interval certificate ends with:

- `CERTIFIED FULL-SUPPORT ROOT: 1.7510558011 < a_* < 1.7510558012`;
- `CERTIFIED FULL-SUPPORT TEST: a=1.752 has K(a)<1.9728`;
- `CERTIFIED ADVERTISED TEST: a=1.768 has K(a)<1.9728`.

Final dependency gate used only frozen/hash-valid positive modules: G851, G852, G853, G854, G855, plus the earlier frozen normalization/numerical/source audits identified in RESULT. G850 remained absent but is not required because G851's task fallback explicitly authorized and completed the independent repaired Proposition 4.5^R reconstruction.

Scope validation before freeze: `git status --short -- outputs/G856` reported only `?? outputs/G856/`; `git diff --check -- outputs/G856` was clean. Every G856 write was issued inside `outputs/G856`.

Secret scan over `outputs/G856/**/*`: PASS, zero findings.

`RESULT.md` was then frozen read-only. Authoritative SHA-256:

`a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`.

`RESULT.sha256` contains that hash followed by `RESULT.md`.

The final durable plan/session completion is recorded in the Local Shell logical-session registry after this trace entry.
