# G986 TRACE

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g986-260901`
Logical session: `s_303c790aa6db4cd41230721f`

## Strict-blind chronology

1. Started new durable logical session in Goal mode.
2. Bound `goldbach-g986-260901` to logical session `s_303c790aa6db4cd41230721f` using LWS `child-bind-session`.
3. Read `tasks/G986.md` and `00_RESEARCH_PROTOCOL.md`.
4. Direct-opened only the mathematical whitelist:
   - `outputs/G867/RESULT.md`
   - `outputs/G868/RESULT.md`
   - `outputs/G872/RESULT.md`
5. Did **not** read G926 or Route421.
6. Did **not** broad-search `outputs/` or `synthesis/`.
7. Formed the provisional theorem from the whitelist: on fixed `omega(r)=k`, `mu(r)=(-1)^k` is constant; G868's per-r top bound plus fixed-k conductor density yields one new `1/log Q` after conductor restoration.
8. No forbidden repository material was read after provisional formation either.

## Whitelisted project inputs used

### G867
Used only the certified architecture/scales:
- `P=Q^beta`, `H=Q^(2beta-1)`, `P^2=QH`;
- one-sided Cauchy + complete inverse-sampling Parseval repairs the missing `H`;
- conductor/lift families are restored only after the local joint packet estimate;
- no reuse of physical signs after positivity.

### G868
Used the hostile-certified clean prime-density and restoration ledger:
- per top large-divisor/conductor shell `|E_{r,s}| << P sqrt(Hr)/log P` before fixed localization-budget restoration;
- `r~Q/s` implies `|E_{r,s}| << P^2/(sqrt(s) log P)`;
- `H^-1` prefactor and `1/phi(s)` lift restoration;
- `sum_s 1/(s^(3/2)phi(s))` converges;
- Route125 macroscopic physical weight is `~L` and exactly consumes the clean `1/log P` in the unrestricted family;
- remaining tensor/Mellin/endpoint/cell restoration is only certified as a fixed `L^{C_TM}` budget with unquantified exponent.

### G872
Used the exact top-shell algebra:
- `r=vd`, squarefree and `(v,d)=1`;
- shell coefficient `mu(r)/phi(v)=mu(v)mu(d)/phi(v)`;
- on `v=1`, `d=r` and coefficient is exactly `mu(r)`;
- a positive direct-sum treatment is sign-blind, so any cross-level Mobius cancellation would need a new non-diagonal theorem.

## New exact reasoning

For squarefree `r`, `mu(r)=(-1)^omega(r)`. Insert the exact linear partition

`1 = sum_{k>=1} 1_{omega(r)=k}`

before conductor positivity. On fixed `k`, the Mobius sign is constant, so there is no within-slice Mobius cancellation.

For fixed `k`, with `s<=L^B`, the dyadic conductor count is

`# {r~Q/s: squarefree, omega(r)=k} <<_k (Q/s)(log log Q)^(k-1)/log Q`.

Combining with `P^2/(sqrt(s)log P)` and the physical `H^-1` gives

`Q^2 (log log Q)^(k-1)/(log P log Q) * sum_s 1/(s^(3/2)phi(s))`.

After Route125 `+L`, since `log P=(beta/2)L`, `log Q=L/2`, the surviving factor is

`L/(log P log Q)=4/(beta L)`.

Hence fixed `k` gives `Q^2 (log log Q)^(k-1)/L`, and fixed `omega<=K` gives `Q^2 L^(-1+o(1))` at the clean physical level.

When the inherited `L^{C_TM}` localization/endpoint budget is restored, the exact frozen-interface theorem becomes `Q^2 L^(C_TM-1+o(1))`. Since G868 does not prove `C_TM<1`, no full deletion is claimed.

## External literature used positively

Only one external theorem is used positively.

### Bayless--Kinlaw--Klyve 2019, Theorem 3.5
Jonathan Bayless, Paul Kinlaw, Dominic Klyve, "Sums over primitive sets with a fixed number of prime factors", *Mathematics of Computation* 88 (2019), no. 320, 3063--3077, DOI `10.1090/mcom/3416`.

Theorem 3.5 in the author-uploaded full text states, for all `k>=2` and `x>=3`,

`pi_k(x) <= 1.028 x (log log x + 0.26153)^(k-1) / ((k-1)! log x)`,

where `pi_k` counts squarefree integers with exactly `k` distinct prime factors. This is exactly the upper-bound shape required.

Source/status audit performed 2026-09-01:
- author-uploaded full text located via ResearchGate, upload attributed to Paul Kinlaw;
- final journal/DOI metadata independently confirmed at Central Washington University institutional scholarship record;
- searched title and DOI with terms `erratum`, `corrigendum`, `correction`, `retraction`; no correction/withdrawal record for this article was found;
- no secondary theorem was substituted for its exact Theorem 3.5 statement.

Web records consulted:
- https://www.researchgate.net/publication/329788487_Sums_over_primitive_sets_with_a_fixed_number_of_prime_factors
- https://digitalcommons.cwu.edu/math/49/
- DOI: https://doi.org/10.1090/mcom/3416

No external prime-counting theorem is used for `k=1`: `pi(x)<<x/log x` is proved internally by the Chebyshev central-binomial-coefficient argument in RESULT.md.

## Correction-status side audit not used positively

While checking prime-counting-source provenance, Pierre Dusart's author publication page was inspected and was found to link a 2018 correction note to his Ramanujan Journal paper. The correction note states that two typing errors occurred in a published theorem concerning a `psi(x)` error estimate. Because G986 does not need Dusart positively, no bound from that paper is imported. This side audit avoids silently relying on a corrected source.

## Claim classification

- Exact algebra: top `v=1`, `d=r`, `mu(r)=(-1)^omega(r)`, linear `omega` partition.
- Frozen/project-proved input: G867/G868 local Parseval and physical ledger; G872 top-shell coefficient and sign-blindness guardrail.
- Literature: Bayless--Kinlaw--Klyve Theorem 3.5 for fixed squarefree `k>=2` conductor counts.
- New proved lemma: elementary `pi(x)<<x/log x` for `k=1`.
- New proved consequence: every fixed `k` and fixed `omega<=K` top family gains one new conductor-density logarithm after clean physical restoration.
- Open: whether inherited localization budget costs `<1` logarithm; unbounded-omega remainder; cross-k Mobius cancellation; full M2.

## No-go / nonclaims

- No target averaging.
- No use of a physical sign after a positive norm erased it.
- No second restoration of the `h` or prime families.
- No claim that fixed `omega` uses Mobius cancellation; it does not.
- No claim that one density log automatically pays the unquantified full `L^{O(1)}` restoration budget.
- No claim that fixed `K` covers the whole squarefree conductor family.
- No Lean/lake.
- No push.
- Goldbach remains OPEN.

## Final validation / freeze

- CHECKER.py: PASS (diagnostic only).
- scoped Git status: only outputs/G986/ appears for this task output.
- scoped git diff --check -- outputs/G986: no reported whitespace error on tracked diff state.
- secret-pattern scan over all G986 files: PASS, no credential/private-key pattern hit.
- explicit workspace write commands in this child targeted only outputs/G986.
- RESULT SHA-256: $rh.
- RESULT was not modified after this hash was computed.
