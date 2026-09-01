# G803 TRACE — exact arithmetic audit of the Bado numerical inequality

Date: 2026-09-01
Owned scope: `outputs/G803/` only
Task: audit every load-bearing numerical enclosure in the claimed inequality `K(221/125)<1.9728` by exact rational or rigorous interval arithmetic.

## 1. Inputs and provenance

Read `tasks/G803.md` and `00_RESEARCH_PROTOCOL.md` before substantive work. Read the project context in `synthesis/PARENT_ROUTE_385_candidate_Bado_1plus1p768_breakthrough_gate.md` and the provisional/frozen-source discussion in `outputs/G771/RESULT.md` only as navigation/context, not as proof of the numerical claim.

Primary numerical source inspected independently:

- Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, author-uploaded preprint, 19 Aug 2026, DOI `10.13140/RG.2.2.17384.64003`.
- Source status at the audit cutoff: author-uploaded preprint / early-stage work; the hosting page does not establish peer review. No mathematical claim is promoted merely from this metadata.
- Relevant source locations: Section 6 and Appendices C–D, especially the displayed correction integral, rectangles `R_1,R_2`, and the three elementary exponential-series certificates.

This G803 audit is deliberately narrower than the analytic Bado claim. It certifies the arithmetic implication from the stated correction formula/region to the numerical inequality. It does **not** certify the distribution-transfer proposition, Heath–Brown factorization, singular-series normalization, or Runbo Li lower bound; those are assigned to sibling audits.

## 2. Exact parameter identities

For

`a = 221/125`,

we have exactly

- `a-1 = 96/125`,
- `tau(a)=(a-1)/a = 96/221`,
- `1/a = 125/221`,
- `1/a - 27/50 = 283/11050 > 0`.

Thus the advertised exponent is exactly `1.768`, not a rounded optimization point.

## 3. Reconstruction of the rectangle integrand

The source writes the correction in the form

`E(a)=∫ Delta(L)/(L(1-L)) dL`

and, in the subregion used for the two rectangles, the relevant sieve-function contribution reduces to

`h((1-s)/(2s)) = (2s/(1-s)) log((1-3s)/(2s))`.

Combining this with the source's prefactor `4 ds/s^2` gives

`8 log((1-3s)/(2s)) / (s(1-s))`.

After multiplying by `dL/[L(1-L)]`, the rectangle lower-bound integrand is therefore exactly

`8 log((1-3s)/(2s)) / [s(1-s)L(1-L)]`.

This independently recovers the load-bearing factor `8`; no numerical factor was imported on trust.

## 4. Exact rectangle admissibility

The source uses

- `R1 = [7/40,9/50] x [1/2,21/40]`,
- `R2 = [9/50,37/200] x [1/2,27/50]`,

inside the region described by

`1/9 < s < 25/128`, `1/2 < L < 1/a`, `s > 2L-1`, `L <= 3s`.

Exact margins:

- lower `s` margin: `7/40 - 1/9 = 23/360 > 0`;
- upper `s` margin: `25/128 - 37/200 = 33/3200 > 0`;
- upper `L` margin: `1/a - 27/50 = 283/11050 > 0`;
- worst `s-(2L-1)` over the union occurs with `s=7/40`, `L=27/50` and equals `19/200 > 0`;
- `L<=3s` is sharp but valid: `21/40=3(7/40)` and `27/50=3(9/50)` at the relevant corners.

One literal endpoint wording defect was found: the displayed admissible region has strict `L>1/2`, whereas the paper calls the **closed** rectangles above subsets of that region. Their bottom edges `L=1/2` are not literally contained. This is measure-zero and is repaired by replacing each rectangle with `[s0,s1] x (1/2,L1]` (or by an epsilon truncation followed by monotone convergence). The area and all integral lower bounds are unchanged. This is a notation/endpoint REPAIR, not a failure of the numerical inequality.

## 5. Monotonicity bounds on R1 and R2

For `s<1/3`,

`g(s)=(1-3s)/(2s)=1/(2s)-3/2`

is strictly decreasing. Hence the minimum on each rectangle occurs at its largest `s`:

- on `R1`, `g(9/50)=23/18`;
- on `R2`, `g(37/200)=89/74`.

On `(0,1/2)`, `s(1-s)` is increasing, so `1/[s(1-s)]` is decreasing. Therefore

- on `R1`, `1/[s(1-s)] >= 1/[(9/50)(41/50)] = 2500/369`;
- on `R2`, `1/[s(1-s)] >= 1/[(37/200)(163/200)] = 40000/6031`.

For all real `L`, `L(1-L)<=1/4`; on the relevant interval this yields `1/[L(1-L)]>=4`.

Exact rectangle areas are

- `area(R1)=(9/50-7/40)(21/40-1/2)=1/8000`;
- `area(R2)=(37/200-9/50)(27/50-1/2)=1/5000`.

## 6. Exact logarithm certificates

No floating-point logarithm is needed.

For `0<x<5`, grouping the exponential tail from degree 4 gives the rigorous rational upper bound

`e^x < 1+x+x^2/2+x^3/6 + (x^4/24)/(1-x/5)`.

The strict inequality follows because `(4+k)! >= 4! 5^k`, with strictness for later tail terms.

At `x=6/25`, exact subtraction gives

`23/18 - [1+x+x^2/2+x^3/6+(x^4/24)/(1-x/5)] = 218503/33468750 > 0`.

Thus `e^(6/25)<23/18`, so

`log(23/18)>6/25`.

At `x=9/50`, exact subtraction gives

`89/74 - [1+x+x^2/2+x^3/6+(x^4/24)/(1-x/5)] = 48912681/8917000000 > 0`.

Thus

`log(89/74)>9/50`.

For `z=33/125`, positivity of the exponential series gives

`e^z > 1+z+z^2/2+z^3/6+z^4/24`,

and exact subtraction gives

`[1+z+z^2/2+z^3/6+z^4/24] - 125/96 = 789559/23437500000 > 0`.

Hence `e^(33/125)>125/96`, so

`log(125/96)<33/125`.

All three margins agree exactly with the source's Appendix D arithmetic.

## 7. Exact rectangle contributions

Using the strict logarithm lower bounds and the monotone reciprocal bounds,

`E1 > 8*(6/25)*(2500/369)*4*(1/8000) = 4/615`,

and

`E2 > 8*(9/50)*(40000/6031)*4*(1/5000) = 1152/150775`.

Their exact rational sum is

`4/615 + 1152/150775 = 262316/18545325`.

No quadrature, graph, decimal approximation, or floating-point comparison enters this lower bound.

## 8. Baseline and final comparison

The source's elementary baseline is

`4(2-a-log(a-1))`.

At `a=221/125`, this is

`4(29/125 + log(125/96))`.

Using the exact logarithm certificate above,

`4(2-a-log(a-1)) < 4(29/125+33/125)=248/125`.

Therefore, conditional on the stated correction formula,

`K(221/125)`
`< 248/125 - 4/615 - 1152/150775`
`= 182658044/92726625`.

Finally,

`1233/625 - 182658044/92726625`
`= 1365209/463633125 > 0`.

Since `1233/625=1.9728` exactly,

`K(221/125) < 1.9728`.

The **rational-envelope gap** is exactly

`delta = 1365209/463633125`.

Because all preceding estimates on `K` are strict, the actual certified slack satisfies

`1.9728 - K(221/125) > delta`.

A decimal conversion `delta≈0.00294458900019` is diagnostic only and is not used in the proof.

## 9. Reproducibility

Created `outputs/G803/verify_exact.py`. It uses Python `fractions.Fraction` for every load-bearing calculation and assertion. Running it returned PASS and reproduces the exact values

- `E1=4/615`,
- `E2=1152/150775`,
- `U=182658044/92726625`,
- `1233/625-U=1365209/463633125`.

No Lean/lake command was run. No push was performed. No shared project file was modified.

## 10. Provisional verdict before final freeze

- Numerical inequality `K(221/125)<1.9728`: **PASS**, conditional only on the analytic formula for `K` and its correction region being valid.
- Exact rational `a=221/125=1.768`: **PASS**.
- First false numerical enclosure: **none found**.
- Minor source defect: closed-rectangle wording at `L=1/2`; **REPAIR**, measure-zero and non-load-bearing.
- Broader Bado `(1+1.768)` theorem: **not certified by G803**.
- Binary Goldbach conjecture: **OPEN**.

## 11. Final validation and freeze

Final pre-freeze checks:

- reran `verify_exact.py`: PASS;
- owned file set before digest: `RESULT.md`, `TRACE.md`, `verify_exact.py` only;
- scoped Git status: only `outputs/G803/` is new in this child scope;
- local trailing-whitespace scan: clean;
- Local Shell MCP `secret_scan` on `outputs/G803/*`: no findings.

`RESULT.md` was then SHA-256 hashed and frozen read-only. Final digest:

`1888019c85b1d582687239af7a9aaf6effe1367ab404ffbdcf9739a5d76511f8`

`RESULT.sha256` records the same digest. The file read-only attribute was verified `True`. No edit to `RESULT.md` is permitted after this point.

The durable LWS child id was verified by successful bind as `goldbach-g803-260901`, bound to logical session `s_1b86b33742cf6485c3aa3705`. The first bind command included an unsupported `--json` flag and only printed CLI usage; retry without that flag succeeded. This operational typo did not mutate the research output or browser state.

## 12. Durable completion receipt

LWS durable completion succeeded for `goldbach-g803-260901` with completion ref

`sha256:1888019c85b1d582687239af7a9aaf6effe1367ab404ffbdcf9739a5d76511f8`.

Returned state: `durable_task_status=completed`, `legacy_task_state=COMPLETED`, generation `0`, protocol revision `1`.
