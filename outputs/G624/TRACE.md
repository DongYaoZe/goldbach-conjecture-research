# G624 TRACE

Date: 2026-08-31

## Durable session

- Child: `goldbach-g624-260831`
- Logical session: `s_c11a645522fe8adac665c145`
- Goal plan: `59ca213be63f46e98789b3156b0035ce`
- Constraints honored: no Lean/lake; no push; writes only under `outputs/G624`.

## Blind fence chronology

1. Read `00_RESEARCH_PROTOCOL.md` and `tasks/G624.md`.
2. Identified durable id `goldbach-g624-260831`; bound the new logical session.
3. Before provisional freeze, read only the task-allowed project inputs:
   - Route252 hostile-certified primitive far / double-Kloosterman reduction;
   - Route269 parent-checked common-reciprocal shifted-level reparameterization.
4. Did **not** read `outputs/G616`, Route283, Route286, or derived syntheses during the blind phase.
5. Read the positive primary source directly: Pascadi cached TeX `outputs/G304/sources/arxiv_2404.04239/main.tex`, especially the Kloosterman definition and Lemma `lem:weil`. SHA-256 `1681AAEB99D26284AC139A2A9C04B3C203BA842BC3D06E099D1A3EEDDADA1CA5`.
6. Independently derived the common-reciprocal kernel and four trimming lemmas using Weil--Ramanujan plus divisor averaging.
7. Wrote strict-blind `PROVISIONAL.md`, hashed it to `80135E0B3AF4EAE25CECBEF7FB21055FD96D9075CBFD196F98409AE7C1145B29`, wrote `PROVISIONAL.sha256`, and set `PROVISIONAL.md` read-only.
8. Only then read `outputs/G616/RESULT.md`, Route283, and Route286 for comparison.
9. Comparison agreed on the four trim lemmas and energy picture. Hostile audit found one precision issue in the blind provisional: exact physical Poisson factor is `P/(ab)`, whereas the provisional had called `(ab)^(-1/2)` the normalized physical kernel. Since their ratio is `P/sqrt(ab)\asymp1`, the exponent bounds survive unchanged. Final RESULT corrects this distinction.
10. Independently checked the actual raw two-level `b_1=b_2` energy diagonal at `P^(5+o(1))`, below the sufficient `P^(11/2-2delta+o(1))` target for `delta<1/4`.

## Core mathematical derivations

- `a=l_1m_1`, `b=l_2m_2`, `d=a-b`, `(a,b)=1`, `a,b\asymp P`.
- Scaling + residue identities:
  `S(-A,k bbar;a)S(A,k abar;b)=S(A dbar,k;a)S(A dbar,k;b)`.
- CRT:
  `S(A dbar,k;a)S(A dbar,k;b)=S(Ad,k;ab)`.
- Exact physical completion scale: `P/(ab)`; dual length `ab/P\asymp P`.
- Weil gcd envelope after physical normalization:
  `|P/(ab) S1S2| <= P^{o(1)} sqrt((g,a)(g,b))`, `g=(A,k)`.
- Divisor averages:
  `sum_{n~P}(g,n)^(1/2) <= P^{1+o(1)}` and `sum_{n~P}(g,n) <= P^{1+o(1)}`.
- Consequences:
  sparse-k cost `P^(2+o(1))|K|`; sparse-d cost `P^(2+o(1))|D|`; numerator gcd exact leading layer `P^(3+o(1))/H_A`; large `(A,k)` set cardinality `P^(3/4-eta+o(1))`.

## Finite diagnostics

- Common reciprocal + CRT: 15,183 small coprime tuples, max floating error `<2.2e-13`.
- Complete-k energy: 301 `(q,m)` cases, max floating error `<7e-13`.
- Divisor-majorant diagnostics: 15,660 `(P,g)`-scale checks, zero failures.

These are diagnostics only.

## Comparison classification

Post-freeze G616/Route283 agreement is strong enough to classify G624 as a successful hostile duplicate of the elementary trimmed I30 reductions. The exact-normalization correction is incorporated in final RESULT and does not alter any power threshold.

No current Kuznetsov theorem is invoked to close the dense shifted-level core. I30 and Goldbach remain open.

## Final RESULT hash

RESULT.md SHA-256: $h.
