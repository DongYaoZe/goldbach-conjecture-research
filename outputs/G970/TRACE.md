# G970 TRACE

Date: 2026-09-01 (+08:00)
Durable child: goldbach-g970-260901
Logical session: s_3119b6aae7cc74af9a87ccd9

## Chronology

1. Read `tasks/G970.md` and `00_RESEARCH_PROTOCOL.md`. Task is a high-risk independent fixed-N attack below the repaired/two-Buchstab restricted-Goldbach wall, with strict one-count/sign discipline and a sharp obstruction required if no theorem is proved.
2. Started durable Local Shell logical session `s_3119b6aae7cc74af9a87ccd9`, Goal mode, and bound LWS child `goldbach-g970-260901`.
3. Agent-skill discovery found only the generic human-writing skill, not relevant to the mathematical task; it was not loaded.
4. Established dependency gate. Frozen/hash-valid positive inputs: G856, G900, G902, G903, Route417 and Route425. G901 had a RESULT.md but no RESULT.sha256 and was not read-only, so it was treated as provisional only. G960--G969 had no usable RESULT artifacts at the gate.
5. Reconstructed the exact physical bad sets `B_a` from the canonical semiprime orientation `r<=q`: shape `eta=log r/log q`, bad iff `eta>a-1`. Therefore `B_a` is a nested decreasing family in `a`.
6. Re-read frozen G856 monotonicity: `B_a<=(K(a)+o)X_N` and `K(a)` is strictly decreasing, with root `1.7510558011<a_*<1.7510558012`.
7. Tried the broad weighted-threshold wildcard abstractly rather than choosing arbitrary numerical weights. Derived the exact coefficient of a semiprime shape under `D^* - sum t_j B_{a_j}`. To force an `a_0`-good representation, every `eta>a_0-1` state must have nonpositive coefficient. Taking `eta downarrow a_0-1` forces cumulative weight at thresholds `a_j<=a_0` to be at least one.
8. Because `K` decreases, proved the minimax inequality `sum t_j K(a_j)>=K(a_0)`. Direct `t=1` at `a_0` attains equality. Thus every nonnegative threshold mixture has exactly the same best crossing as the direct row. Extended the same proof to positive measures/continuous threshold weights.
9. Recorded the inequality-direction firewall: `S_{a0,b}=B_{a0}-B_b` is exact algebra, but two upper bounds for `B_{a0}` and `B_b` cannot be subtracted to upper-bound `S`; that requires a new row or a lower bound for `B_b`.
10. Searched for the weakest genuinely new row. Used the certified safe anchor `b=1.752`, where G856's preserved interval certificate gives `K(1.752)<1.96418486414301920474...`, leaving shell budget `>0.00861513585698079526...`.
11. Proved exact conditional shell theorem: if a new fixed-target theorem bounds `S_{a0,1.752}` by `(0.0086+o)X_N`, then `B_{a0}` is below `1.9728 X_N` and Proposition `(1+a0)` follows.
12. Quantified the shell geometry. For `a0=1.751`, eta width is exactly 0.001 and rho runs from `751/1751` to `94/219`, width about `0.00032597159`. For `a0=1.7509`, rho width is about `0.00035858923`.
13. Built standard-library-only `CHECKER.py`; it verifies the preserved G856 safe-point margin, exact rational rho endpoints, classical shell benchmarks, quoted reduction percentages, and finite monotone-cost examples of the minimax inequality. Preserved output in `CHECKER.out` reports `G970_DIAGNOSTICS_PASS`.
14. Wrote self-contained `RESULT.md` and this `TRACE.md` only under `outputs/G970`.

## Mathematical disposition

- New unconditional `(1+a)` point below the frontier: NO.
- Nested-row minimax theorem: PROVED exact.
- Continuous threshold-weight extension: PROVED exact.
- Thin-shell decomposition and critical constant: PROVED exact from frozen G856.
- Clean shell theorem with coefficient 0.0086: CONDITIONAL successor theorem; analytic shell estimate remains OPEN.
- Binary Goldbach: OPEN.

## Sign / one-count ledger

- Canonical `r<=q` orientation throughout; each semiprime counted once.
- Upper rows may enter a lower functional only with nonnegative subtraction coefficients `t>=0`; negative `t` would require a lower bound and is not source-legal.
- Shell decomposition is formed exactly before positivity.
- No internal Mobius, Heath--Brown, kappa or root-number sign from frozen analytic theorems is reused.
- Fixed adversarial N throughout; no target averaging.

Final diagnostics, freeze/hash, scope/secret scan and durable completion follow.

## Final verification and freeze

- Re-ran CHECKER.py under UTF-8: PASS.
- Dependency SHA-256 checks for frozen G856/G900/G902/G903: PASS.
- Scope validation: only outputs/G970/** written by this child; expected inventory only.
- Secret scan: PASS.
- Placeholder/TODO scan: PASS.
- Final RESULT SHA-256: 84d46f6b10bf861b2d241ddd9bb7216c744e7a16ecd06ee502d8cbf5ff08bfa1.
- RESULT.md frozen read-only; RESULT.sha256 written.

## Durable completion

LWS completion returned:

```text
child_task_id: goldbach-g970-260901
durable_task_status: completed
legacy_task_state: COMPLETED
completion_ref: sha256:84d46f6b10bf861b2d241ddd9bb7216c744e7a16ecd06ee502d8cbf5ff08bfa1
```
