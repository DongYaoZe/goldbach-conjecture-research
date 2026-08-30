# G98 TRACE — variable-alpha Route006 hostile audit

Date: 2026-08-29

## 0. Durable session and constraints

- LWS child: goldbach-g98-260829
- New Local Shell logical session: s_75cfcf3f474086be1978f83a
- Active run: r_c57132b242b8f4ac82480136
- Goal plan: 437318f758b44b69a0ca955a36479556
- Bound from the LWS repository with the required child-bind-session command; exit code 0.
- Write scope restricted to outputs/G98.
- No Lean/lake command run.
- No push performed.

The first Goal-plan creation call used unsupported initial status in_progress; the interface rejected it. A Goal plan with supported statuses was immediately created. This did not affect the binding or mathematics.

## 1. Inputs read

Read in full:

- 00_RESEARCH_PROTOCOL.md
- tasks/G98.md
- synthesis/PARENT_ROUTE_005_huang_li_eq18_repair.md
- synthesis/PARENT_ROUTE_006_BV_signed_scalar_criterion.md
- synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md
- synthesis/PARENT_ROUTE_008_joint_margin.md
- synthesis/PARENT_ROUTE_011_high_k_BV_wedge.md
- synthesis/PARENT_ROUTE_059_variable_alpha_rough_composite_reduction.md
- outputs/G33/RESULT.md and TRACE.md
- outputs/G34/RESULT.md and TRACE.md
- outputs/G44/RESULT.md and TRACE.md

Primary source checked at the relevant passages:

- outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex
- Huang–Li Lemma 1, Lemma 2 and its contour/uniformity proof, Lemma 3, Section 3.1 \(S_1\), and the equation-(18) transformation.

Input SHA-256 values:

- protocol: 67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3
- G98 task: 43db0c7733015dddb079e048378a783c5560c40535c5bf89795149f772d204eb
- Route005: ed07dcdb9acf5482583f44d4cf41e8e8588567d7d18deddac271af6f4e8855ee
- Route006 BV scalar: a4373fb07f8b7b0ac1c55a90735acbff86681e69f16bdc300034b910f8831650
- Route006 exact triangle: 6bcffb24af24b915d092c036db7788ac6fba077b092f6ed3f1b73ec0a5ccb63e
- Route008: b7d7396afcbe575bde841d01afce1cce47b26cd7d47e54e80cf9864f64ee2e74
- Route011: 56c910cee7b10da3cf75c4914817d32ed3beb73878b788d5b01aa1aef37e260c
- Route059: bb1a393faf9c021abeabc1d28bfe7afd3d6d8eb20801c0880e31dc7693f10b5d
- G33 RESULT: 00d7642f87fc94253f15a97eddf39d35c36e4e5b3478126cfa577f5656d8ee53
- G34 RESULT: f5f58b986e6bbf68e1f5c75c465b5fd5a16d9621a6ba48a80a6c147a072eb415
- G44 RESULT: 8606edbafc69f3c77f0a08d79c367fdc06fee3a208b315279c064bf8f668ae4f
- Huang–Li TeX: 9b9a204484ea053eac27eca53ff515075fb6c48bf29f7550711cfb2983f8ee4f

Local Shell file_grep failed on the Unicode Windows path. I used read-only PowerShell Select-String to locate the primary-source ranges, then Local Shell file_read to read those ranges.

## 2. Independent \(S_1\) audit

Set \(\alpha=N^\eta\), \(B=(\log N)^{A+4}\).

Reconstructed all requested components from Huang–Li Section 3.1:

1. Squarefree expansion gives \(q=[b^2,d]\le\alpha B^2\).
2. The \(b>B\) tail is \(O(N\log^4N/B)\).
3. The noncoprime contribution is safely \(O(\alpha B\log^2N)\), using the one-shared-prime support argument from G33.
4. Strict endpoint/main-length replacement is at most \(O(\alpha B\log N)\).
5. The \(\tau_3\)-multiplicity/Cauchy calculation loses six powers of \(\log N\) before the square root of the maximal-BV input.
6. Fixed \(\eta<1/2\) gives a power gap to level \(1/2\), so \(N^\eta\log^{2A+8}N\) is in maximal BV with any requested fixed logarithmic saving.
7. Huang–Li Lemma 3's finite-\(b\) extension is admissible with \(B=\log^{A+4}N\).
8. Lemma 2 applies at \(R=N^\eta\) because \(\log N=\eta^{-1}\log R\).

For \(\eta=1/100\), every residual power comparison reduces to \(N^{-c}\log^C N\to0\). No reversed exponent was found.

## 3. Independent triangular-mean audit

Used exact cutoff

\[
x_m=\lceil m/\alpha\rceil-1.
\]

Chose \(\delta=(1-\eta)/2\). On \(x_m\ge N^\delta\), Lemma 1 is uniform and

\[
J_N(m)=-\mathfrak S(N)+O_\eta(\log N e^{-c_\eta\sqrt{\log N}}).
\]

On \(x_m<N^\delta\),

\[
m<\alpha(N^\delta+1)\ll N^{(1+\eta)/2}.
\]

For \(\eta=1/100\), this exponent is \(0.505\). The crude \(J_N(m)\ll\log^2N\), the omitted singular-series range, and the raw noncoprime term \(K\operatorname{polylog}N=N^{0.99}\operatorname{polylog}N\) are all \(o_A(N/\log^A N)\).

No floor or top-cutoff failure was found.

## 4. Independent high-\(k\) audit

For \(k\asymp H\), set \(D=N/H\). Re-derived:

- \(d\in(\alpha,D)\);
- \(b=gc\), \(g=(b,d)\);
- \(k=gc^2\ell\);
- \(q=dgc^2=[d,b^2]\);
- prime interval \((\max(0,N-2dH),N-dH]\).

Kept G44's coprimality repair:

\[
(d,N)=1,\qquad(c,N)=1.
\]

Thus the AP main coefficient is \(\mathcal A(N)h(d)\), not the target-independent product from the first Route011 draft.

Checked both \(D\ge2\alpha\) and \(\alpha<D<2\alpha\). The \(V_N\) partial sum tends to \(-\mathfrak S(N)\), not zero, but only differences of \(V_N\) occur, so constants cancel. All \(U_N,V_N\) cutoffs are at least \(\alpha=N^\eta\), including when \(D\downarrow\alpha\), and retain fixed-power zero-free-region savings.

Recomputed per-block tails:

\[
T_{g>G}\ll N\log^3N/G,\qquad
T_{c>C}\ll N\log^3N/C.
\]

With \(G=C=\log^{A+8}N\), maximal-BV saving request \(2A+20\), and

\[
R\ge\beta(2A+20)+(A+8)+2(A+8)
\]

plus slack, all truncated moduli lie in maximal BV and the weighted AP error is \(O(N/\log^{A+4}N)\).

The \(O(\log N)\) dyadic blocks are absorbed by extra log saving. Hence the counterexample witness remains below root times polylog.

## 5. Endpoint stress

Explicitly checked:

- \(k<m/\alpha\) iff \(k\le\lceil m/\alpha\rceil-1\).
- The top \(k<K\) cutoff is redundant after swapping on von-Mangoldt support.
- Both block initial-sum cutoffs are \(\asymp H\), including partial top blocks, so their Lemma-1 constants cancel.
- Strict \(d>\alpha\) is represented by partial-sum differences with lower cutoff \(\alpha\).
- If \(d=D\), physical weight \(N-dH\) is zero.
- The two physical weights agree at \(d=D/2\).
- If \(D-\alpha<1\), the integer \(d\)-range may be empty; no asymptotic term is manufactured.

## 6. Finite checker

Created outputs/G98/audit_checks.py.

First run failed in the high-\(k\) factorization check. The generator had allowed nonsquarefree \(d\), while the tested factorization is invoked only after \(\mu(d)\ne0\). The generator was corrected to squarefree support. This test-domain artifact is preserved in audit_checks.txt.

Corrected run:

- triangular/wedge exact cases: 168
- high-\(k\) factorization/endpoint cases: 20,374
- \(U/V\) endpoint-decomposition cases: 971
- all checks passed.

## 7. Polylogarithmic stress

For \(\alpha=\log^C N\), the exact algebra, BV geometry, physical tails, noncoprime estimates, and global mean largely survive.

Current inputs fail at two coefficient completions:

1. \(S_1\): Huang–Li Lemma 2 requires \(\log N\ll\log R\). Its proof contains an \(N\)-dependent Euler factor bounded by \(\exp(O((\log N)^{1/4}))\), not absorbed when \(\log R=C\log\log N\).
2. Even the formal \(e^{-c\sqrt{\log R}}\) scale is much larger than \(1/\log N\).
3. Top high-\(k\) blocks have \(D=N/H\asymp\alpha\), so corrected \(U_N,V_N\) completion is needed at the same polylog scale.

Conclusion: no fixed \(C\) closes the present route at \(N/\log N\). This does not rule out a new theorem or different cancellation.

## 8. Serialization repair

The first RESULT/TRACE write used an ordinary JavaScript string, which consumed LaTeX backslashes. Visual read-back caught the defect before hashing/completion. Both files were rewritten with raw-string serialization, and the final read-back verifies that the mathematical notation is preserved. The verdict was unchanged.

## 9. Final artifacts

Created only under outputs/G98:

- audit_checks.py
- audit_checks.txt
- RESULT.md
- RESULT.sha256
- TRACE.md

Final RESULT.md SHA-256:

ff2b34d6aa17157cec5d2b98153820c1047a6860fe554fc87fac2fb3afabae8a

Final verdict: fixed-power Route059 survives for every fixed \(0<\eta<1/2\), including \(\eta=1/100\); the polylogarithmic variant is not justified even at \(N/\log N\) by the current Huang–Li/Route011 coefficient machinery; Goldbach remains open.
