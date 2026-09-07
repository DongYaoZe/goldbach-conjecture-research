# G913 TRACE

## Task
Audit end-to-end prime-residual physical Stage-B closure starting from G861, attaching the literal coefficient through G724/G752 and imposing G814 main-functional legality. Fixed adversarial even target `N`; no target averaging.

## Dependency order

1. Read `tasks/G913.md` and `00_RESEARCH_PROTOCOL.md`.
2. Read/hash-check frozen G861, G724, G752, G814.
3. Read G671/Route342 for the exact Stage-A/Stage-B split and physical singular-series main.
4. Read G706 for the exact live reciprocal phase collapse.
5. Read G583/G603 and later smooth-restoration evidence for the fixed-dimensional `C^{12}`/Abel coefficient class.
6. Reconstruct the literal Stage-B coefficient independently.
7. Only after the reconstruction, compare with frozen G812 as corroborating evidence; G812 is not a premise of the G913 verdict.
8. Recheck the current primary Helfgott minor/major arXiv pages for the smooth von-Mangoldt source class.

## Exact reconstruction

On the strict prime-residual equality cell:

`P=N^beta`, `H=N^(beta-1/2)`, `R=H^2`, `G=N^(3/2-2beta)`, `D=H^3=P/G`, `9/16<beta<7/12`.

After material gcd descent:

`h_i=e a_i`, `(a1,a2)=1`, `c=k/e != 0`, `A=a2 r1`, `B=a1 r2`, and

`A p1 - B p2 = c n`.

G861's theorem-facing coefficient was retained as

`Lambda(n) omega_P(n) J_A(A)J_B(B) T_A T_B 1_(A,B)=1 1_(AB,c)=1 C_A C_B Psi(A/D,p1/G;B/D,p2/G;n/P)`.

No selector in this formula was silently dropped.

## Selector audit

- `R^2>D` gives at most one residual prime representation per slope; one-count is exactly sidewise and `n`-independent.
- Because all supported non-target variables are below prime `n~P`, hard-prime unit conditions are automatic except possibly `n|N`.
- Since `P>N^(1/2)`, at most one hard prime divides fixed `N`; this is a singleton/power-small exceptional layer.
- Since `A,B<n`, `(AB,cn)=1` becomes `(AB,c)=1`.
- Cross-slope coprimality is retained globally as `sum_d mu(d)1_{d|A}1_{d|B}` before arc splitting. The incidence-only finite `d|c` identity is not used in the separate arc pieces.
- Prime diagonal `p1=p2` is impossible on the physical shell for large `N` because it would force `p|cn` with `p<n` and `p>|c|`.

## Sign chronology

No cancellation is claimed from the prime-residual Möbius pair: `mu(r1)mu(r2)=+1`. Root-number/Gauss phases are retained until physical reciprocal reassembly and are never reused after the same-character Gram makes the normalized phase unitary.

## G814 legality check

G814 refutes arbitrary integer-shell extension. G913 therefore checks all four obligations:

1. exact integer-shell count agreement;
2. G724/G752 coefficient/projective admissibility;
3. agreement of the theorem main with the Route342/G671 physical main;
4. the same chosen extension is used for both major and minor analysis.

G706's exact reciprocal collapse is `e(-Nk/(q1q2))`. G814 already certifies this **phase-only** extension because the Route342/G671 real affine volume uses the same legally reassembled reciprocal factor. Every other physical selector is retained.

The remaining smooth `Psi` is approximated uniformly on the whole normalized box, not just the integer shell. Therefore its `O(L^-E)` error simultaneously bounds the exact incidence count and the continuous real-shell/singular-integral main by `P^2 L^{-E+O(1)}`. This is the critical G814 compatibility step.

## Projective budget

The fixed-dimensional smooth factor has a separated expansion with polylogarithmically many terms and total coefficient/seminorm mass `L^{O_E(1)}`. Tensoring with the global Möbius projector gives side `L2` norms squared `<= (P/d)L^{O(1)}`. Consequently

`sum_{d,rho} |a_rho| T(t_rho) ||F_A||_2 ||F_B||_2 <= P L^{C_E}`.

Thus the old moving-`w_n` obstruction produces no polynomial rank/restoration loss.

## Primary analytic source check

Current primary pages rechecked on 2026-09-01:

- H. A. Helfgott, *Minor arcs for Goldbach's problem*, arXiv:1205.5252. The paper explicitly defines `S_eta(alpha,x)=sum Lambda(n)e(alpha n)eta(n/x)` and proves strong minor/tail bounds for its smooth class.
- H. A. Helfgott, *Major arcs for Goldbach's problem*, arXiv:1305.2897. The paper develops rigorous major-arc estimates for controlled smooth prime sums near small-denominator rationals.

G913 uses these only for `Lambda(n) omega_P(n)t_rho(n/P)` with fixed-polylog smooth seminorms. No theorem for arbitrary bounded hard-prime coefficients is asserted.

## Minor arcs

For each projective tensor:

`|C_rho,m| <= sup_m |E_t| ||F_A||_2 ||F_B||_2`.

The smooth-prime source estimate contributes arbitrary fixed `L^-M`; the projective budget costs only `L^{C_E}`. Together with the uniform approximation error:

`C_m << P^2 L^{-M+C_E} + P^2 L^{-E+O(1)}`.

Choose fixed `M,E` arbitrarily large to get `P^2 L^{-A}` for any prescribed fixed `A`.

## Major arcs

G724 scaled-major synchronization reduces simultaneous short-prime majors to ordinary global polylog major arcs. All retained tensor factors are source-legal smooth/local prime weights. Because the exact discrete selectors are unchanged and the reciprocal replacement equals the physical real-shell factor, componentwise major terms reassemble the Route342/G671 conditioned physical main. Uniform whole-box approximation also gives main error `P^2L^{-A}`.

Thus

`I_physical - S_E V_E << P^2 L^{-A}`

for arbitrary fixed `A` at the intermediate Lambda-weighted aggregate scale.

## Restoration/verdict

All remaining route restoration losses are fixed logarithmic powers. Choose `A` beyond that fixed exponent and the desired margin. The required prime-residual Stage-B fixed extra logarithm follows.

Verdict: **prime-residual physical Stage B CLOSED at this interface**.

Guardrail: Stage A signed arithmetic-main cancellation is untouched and remains OPEN. Whole U1 equality and binary Goldbach remain OPEN.

## Diagnostics

`CHECKER.py` tests exact exponent and finite algebra identities only. It returned PASS. Finite diagnostics are not proof of the asymptotic theorem.
