# G895 TRACE

Date: 2026-09-01
Durable session: s_f6d9b9fe793fc8ed6f7949b3
Task: independent end-to-end gate for Proposition (1+a), a>a_*.

## 1. Resume / scope

Resumed the pre-existing durable Goal session after the prior turn ended before final certification. Re-read tasks/G895.md. Confirmed outputs/G895 did not yet exist. Scope rule retained: write only under outputs/G895; no Lean/lake; no push.

## 2. Dependency gate

Recomputed hashes/read-only state for G851--G855 and cached primary sources. Positive repaired theorem inputs restricted to hostile-certified G851--G854. G855 used only as historical/corroborating context; its old REPAIR verdict is chronology-obsolete because its gate predated the repair outputs. G856 was not used positively.

Hash ledger saved to DEPENDENCY_AUDIT.txt.

## 3. Primary/current sources

Re-opened the current ResearchGate full-text rendering of Bado's 19-Aug-2026 preprint. Confirmed source definitions:

- Proposition (1+a), 1<=a<=2;
- sigma(L)=max{1/9,2L-1};
- h(u)=0 for u<=2 and log(u-1)/u for 2<u<=4;
- Delta(L) formula (37);
- K(a) formula (40);
- Section 8 prints numerical root ~1.75105580114 but explicitly says it is not theorem-facing and calls for certified interval arithmetic for a=1.752.

Rechecked Runbo Li's official published PDF and the current formal publication status. Rechecked current Lichtman arXiv and Maynard AMS records. No correction/withdrawal affecting the used interfaces was located.

## 4. Main new mathematical step: support extension

Observed the genuine gap between the paper's Lemma 5.2 hypothesis L<=125/221 and the optimized root, where 1/a is about 0.571084 >125/221.

Proved independently that the exact same local-sieve inequalities hold throughout the full repaired Proposition-4.5 support L<29/50:

- if s<=25/128, theta=(1+s)/2>L because s>2L-1;
- if s>=25/128, theta(s)>=theta(19/96)=19/32>29/50>L;
- all three theta branches exceed 3s for s<19/96;
- L/s-1<=4 using the sigma split at L=5/9;
- theta(s)/s-1<=4 because theta(s)<=(1+s)/2 and s>=1/9;
- sigma(L)<19/96 because 2*(29/50)-1=4/25<19/96.

This makes the complete Delta(L) correction theorem-facing on the entire root interval once the repaired G851--G853 transfer is substituted for the printed Proposition 4.5.

## 5. Monotonicity

Established 0<=h<=1/3 on the used range, hence

Delta(L)<=4/3 int_{1/9}^{19/96}s^-2 ds=100/19.

Differentiating K(a)=K0(a)-E(a) gives

K'(a)=(Delta(1/a)-4a)/(a-1).

For a>50/29, 100/19<200/29<4a, so K'(a)<0. Thus the coefficient crossing is unique and the strict theorem region is the open interval above it.

## 6. Independent interval derivation

Derived the interval checker formulas from the original double integral rather than copying a sibling checker.

Positive term: reverse L,s. The L upper endpoint is (1+s)/2 until s=b=2/a-1 and U=1/a afterward. The theta branch changes at 25/128.

Negative term: set x=s/L. h(L/s-1) is supported on 1/5<x<1/3. The L lower bound changes at x=2/9 and the upper bound changes at x=d=2-a. Integrating 1/[L^2(1-L)] gives log(L/(1-L))-1/L, producing exactly three smooth x-integrals.

Wrote CHECKER.py with six one-dimensional expressions, SymPy fourth derivatives, mpmath.iv interval evaluation, 256 rational panels per piece, and exact Simpson fourth-derivative remainder.

First checker run exposed a trivial implementation bug: a Fraction was passed where range() required an integer panel count. Fixed that type bug and reran. Final checker PASS.

Certified:

- K(1.7510558011)-1.9728 > 3.95722e-10;
- K(1.7510558012)-1.9728 < -5.17073e-10;
- K(1.752) in [1.9641848641428571, 1.9641848641430193].

Therefore 1.7510558011<a_*<1.7510558012.

## 7. Numerical diagnostics

A first nested mpmath cross-check attempt was too slow and timed out; it was replaced by a lightweight direct Delta(L) diagnostic. Direct source-formula values differ from Bado's four Section-8 sample decimals at roughly 1e-7 to 3e-6. This is logged as a non-load-bearing ordinary-quadrature/table discrepancy.

A separate SciPy nested-quadrature diagnostic completed quickly and independently reproduced the interval-certified root signs and K(1.752) to the expected digits. It is not used as proof.

## 8. One-count / error audit

Rebuilt the physical subtraction:

- clean D_{1,2} by deleting N-p=1, cost <=1;
- prime complement gives r=1;
- semiprime complement has unique canonical r<=q factorization;
- square r=q is counted once and is bad for 1<a<2;
- if B_a<D^*_{1,2}, a good representation exists.

Restored all error families: arbitrary-log distribution/box errors, positive moving-cutoff error, small products, lower-endpoint shift, diagonal band with N->infinity before delta->0, proper analytic prime powers, uv=N exception, r|N/q|N terminal survivors, N-rq=1, and O(1) complement endpoint. All are o(C(N)N/log^2N) after using the positive lower bound for C(N).

## 9. Endgame

For fixed a in (a_*,1.752], strict monotonicity gives a positive coefficient gap to 1233/625. Absorb all o(main) errors, invoke Runbo Li's published fixed-N lower theorem, and obtain B_a<D^*_{1,2}. For a>1.752, use monotonicity of the proposition itself: the certified 1.752 representation also satisfies the weaker inequality at every larger exponent.

Endpoint a=a_* deliberately not promoted because coefficient equality plus o(1) does not yield strict subtraction.

Final mathematical verdict before freeze: PASS, literature-dependent project theorem. Binary Goldbach remains OPEN.

## 10. Final freeze / hash

RESULT.md frozen read-only after all mathematical/content checks.

Final RESULT SHA-256: `ce31d9e1342ff51cda13863dd5eb48b210f1a021d9863f61c28f89b2461ad515`.

RESULT.sha256 written and independently re-read; post-freeze rehash matches. Final secret/scope checks and durable completion follow without modifying RESULT.md.

