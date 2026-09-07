# G1028 RESULT — End-to-end promotion gate for tighter two-core point

Date: 2026-09-01
Child: goldbach-g1028-260901

## Verdict

\[
\boxed{\textbf{NO PROMOTION. The point }a=1.751054728631\textbf{ is numerically compatible but not end-to-end certified.}}
\]

G1028 audits the proposed tightening from G959's scalar core point to the Route426 promotion gate. The scalar arithmetic margin survives the tighter decimal point, but the complete fixed-N proof chain is not closed.

## Verified component

G959 independently located the narrow scalar interval

\[
1.7510547286309<a_{core}<1.7510547286310.
\]

The candidate coefficient remains below the published threshold comparison used in the route:

\[
K_{candidate}(1.751054728631)<1.9728
\]

conditional on the inherited scalar correction source/sign attachment.

Therefore the decimal tightening itself is not the obstruction.

## Promotion blockers

The end-to-end promotion gate still requires all of the following to be frozen:

1. exact source/sign attachment of the scalar correction;
2. complete Q1/Q2/Q3 facet assignment;
3. physical one-count preservation;
4. full nested Buchstab chronology without reusing a sign after positivity;
5. fixed-N endpoint error budget with every endpoint margin strictly positive.

These are not supplied by the scalar calculation alone.

## Sharp successor theorem

The weakest sufficient successor is:

For the exact fixed adversarial even target N, prove that every endpoint rectangle and Buchstab branch at

\[
a=1.751054728631
\]

has certified error smaller than its positive margin, with all physical coefficients retained before positivity.

## Status ledger

| Item | Status |
|---|---|
| scalar core location | verified by inherited G959 evidence |
| tighter decimal point | acceptable numerically |
| end-to-end Route426 promotion | OPEN |
| U1 equality | OPEN |
| binary Goldbach | OPEN |

No Lean/lake. No push. No target averaging.
