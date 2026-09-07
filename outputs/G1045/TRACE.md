# G1045 TRACE

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g1045-260901`
Logical session: `s_fcbf4c058ac704acd2949425`

## T0 — strict-blind fence
Read only `00_RESEARCH_PROTOCOL.md`, `tasks/G1045.md`, `tasks/G1045_PROMPT.txt`, and the explicitly whitelisted G826/G867/G868 task/results/traces before PROVISIONAL.  Did not read G997, Route429/433, or broad synthesis/search output.

## T1 — imported frozen structure
From G867/G868: M2 has `P^2=QH`; `d<=8HP` is fixed-power negligible; for large `d`, one-sided Cauchy plus complete Parseval yields the clean shell bound proportional to `P sqrt(Hd)/log P`; full conductor/lift restoration is `H^-1 sum_s phi(s)^-1 sum_{r~Q/s}`; the Route125 macroscopic `+L` exactly spends the clean `1/log P`; remaining restoration is only certified as a fixed `L^{O(1)}` budget.

From G826: the coherent divisor `d` is exactly the true incidence modulus `D=xy`; the post-Poisson corrected hard collar is `Gamma x>J L^-B`, `tcwy=q/(Gamma x)<<HL^B`.

## T2 — external source audit
Used only one external positive estimate: Rosser--Schoenfeld 1962, Theorem 5 / Corollary (3.20), explicit upper bound for `sum_{p<=x}1/p`.  Checked the primary Project Euclid journal metadata and the published theorem text; no correction/withdrawal notice was found.

## T3 — independent high-omega moment
For fixed `z>1`, expanded `z^omega(n)` over squarefree divisors of `rad(n)`, summed over `n<=X`, and bounded the Euler product using the reciprocal-prime theorem.  Markov with `K=a loglog N` yields exponent `z-1-a log z`; optimization at `z=a` yields `-I(a)` with `I(a)=a log a-a+1`.

## T4 — full restoration
Reorganized the positive large-shell restoration by `r=de`; after dropping coprimality for an upper bound, the high-omega shell sum is `<< R^(3/2)L^-I(a) * sum_e 1/(e^(3/2)phi(e))`.  The lift series converges absolutely.  Restoring the G868 prefactors gives clean `Q^2/logP * L^-I(a)`, Route125 turns `L/logP` into a constant, and the remaining frozen budget gives `Q^2 L^{-I(a)+C0}`.

## T5 — quantifier audit
A fixed finite `a` provides only one fixed log exponent.  For arbitrary prescribed `A`, choose `a=a(A,C0)` so `I(a)>A+C0+2`.  This is the sharp safe interpretation of arbitrary-log negligibility.

## T6 — central survivor
After small-`d` and ultra-high-omega deletion, only `d>8HP`, `omega(d)<a loglog N` remains at critical scale.  Under G826 this is `D=xy` in the corrected hard collar.  Since D is squarefree, the number of active faces is at most `2^omega(D)<L^(a log2)`: fixed-polylogarithmic, but not a saving.

## T7 — provisional freeze gate
`PROVISIONAL.md` is the independent strict-blind conclusion.  Only after hashing it may G997/Route429/433 be opened for comparison.


## T8 — post-PROVISIONAL comparison gate
After `PROVISIONAL.md` was written and SHA-256 hashed, opened G997 and Route429/433.  Verified G997 RESULT is read-only and hash-valid (`7b3629fe37d7ad0a76563761ada3c984edf2a558e96ce7ddea845a529f34e6e7`).

G997's high-omega proof uses the fixed moment `z=2`, equivalently `tau(d)=2^omega(d)` and `sum_{n<=X}tau(n)<<XlogX`, giving exponent `1-a log2`.  The strict-blind G1045 proof had independently obtained the general fixed-z exponent `z-1-a log z`; optimization at `z=a` gives the sharper `-I(a)`, `I(a)=a loga-a+1`.  At `a=2` they agree exactly.

G997 additionally localizes the complement `v=r/d` to polylogarithmic size and derives the same super-polylogarithmic largest-prime consequence.  Route429/433 record the resulting central factor-entropy band and preserve two live analytic branches (signed cross-level covariance and restricted inverse-prime sampling).  No G1045 conclusion is upgraded to a full M2 theorem.

## T9 — final result
Wrote self-contained `RESULT.md` and `CHECKER.py`.  RESULT distinguishes blind proof, post-provisional comparison, exact quantifiers, sign chronology, and what remains open.
