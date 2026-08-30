# G335 TRACE — proof-level audit of the `kappa` loss inside Bettin–Chandee

Date: 2026-08-30
Durable child: `goldbach-g335-260830`
Logical session: `s_41fa2e68b2369f3715123acb`
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`

## 0. Execution and independence

A new Local Shell durable Goal session was started and `goldbach-g335-260830` was bound to it.  G335 is **not** designated an independent duplicate of a sibling, so reading the certified Route125 source audits G273/G301 and the distinct fixed-factor audit G299 is permitted.  No G333/G334 sibling RESULT/TRACE was read.  No Lean/lake and no push were used.  All writes are confined to `outputs/G335`.

## 1. Sources read

Project/protocol:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G335.md`
- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`
- `synthesis/PARENT_ROUTE_132_withdrawn_DRZ_v1_guardrail.md`
- `synthesis/PARENT_ROUTE_135_complete_log_lift_BC_smooth_box_theorem.md`
- `synthesis/PARENT_ROUTE_136_wave3_live_obstruction_map.md`
- Route125 source audits `outputs/G273/RESULT.md` and `outputs/G301/TRACE.md`
- distinct fixed-factor family-count guardrail `outputs/G299/RESULT.md`

Primary source:

- Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769, later *Advances in Mathematics* 328 (2018), 1234–1262.  Local gzip-compressed primary TeX: `literature/bettin_chandee_1502.00769_source`.  I decompressed and read the proof source itself, not only the theorem statement.

The withdrawn DRZ v1 theorem was deliberately excluded under Route132/G335.

## 2. Primary-proof map

Bettin–Chandee Theorem 1 (`thm:boundTri`, source lines 200–206, Eq. (1.2)) treats
\[
\mathcal B(M,N,A)=
\sum_{a,m,n\atop(m,n)=1}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta a\bar m/n\right)
\]
with arbitrary dyadic complex coefficients measured in `L^2` and explicit uniform dependence on nonzero `vartheta`.

The Route125 `f`-Poisson orientation on one gcd layer is
\[
e\!\left((N/g)h\overline{m_0}/a_0\right),
\qquad H\asymp AM/(gN).
\]
Therefore:

- BC `m` = Route125 `m_0`, coefficient `kappa(gm_0)`;
- BC `n` = Route125 `a_0`, coefficient `mu(ga_0)`;
- BC `a` = Route125 `|h|`, coefficient the smooth Fourier weight;
- BC `vartheta=±N/g`.

This translation is essential because G335 calls the Route coefficients `alpha_a` and `beta_m`, whereas BC calls the inverse-base coefficient `alpha_m`.

## 3. Locate the first loss

Primary source Section 2, source lines 281–290:

- first `(n,vartheta)` is pulled out; this concerns the Route `a_0`/Möbius denominator coefficient;
- source lines 282–286 then explicitly say “apply the Cauchy-Schwarz inequality to the sum over `m`” and record Eq. (2.1), label `bfc`:
  `B << ||alpha|| C_1^{1/2}`.

Hence Route `kappa(gm_0)` is compressed to `||kappa(g·)||_2` at **Eq. (2.1)**.  The amplifier starts only afterwards (source lines 293ff), complementary divisor in Section 4, and the later Cauchy appears at source lines 470–485.  So the first loss is unambiguous.

The Route denominator coefficient `mu(ga_0)` is squarefree-supported, matching the squarefree `beta_n` simplification used in the detailed BC proof.  The final theorem removes its auxiliary restrictions, so no fixed-target average is hidden.

## 4. Exact opening and collapse

On mandatory `g=1`, open
\[
\kappa(m)=\sum_{rs=m}\mu(r)\mu(s).
\]
Before any operation distinguishes `r,s`, every kernel in the Route125 reciprocal family depends on them only through `rs`: phase, coprimality, and smooth product cutoff.  Therefore regrouping is the exact Dirichlet-convolution identity and returns `kappa(m)`.

`g335_ledger.py` checks this identity for arbitrary integer kernels and all finite product cutoffs below 80.  This is not evidence for Goldbach; it is only a sanity check of the algebraic no-go.

For `g>1`, no illegal multiplicativity was used.  In general `kappa(gm_0)` cannot be split as `kappa(g)kappa(m_0)` when `(g,m_0)>1`.  The mandatory `g=1` layer is sufficient to test whether the proposed mechanism can delete the whole box.

## 5. Ordinary character-dispersion test before BC Cauchy

To genuinely distinguish `r,s`, expand the reciprocal unit-group function in the complete multiplicative-character basis modulo `a`, with generalized Gauss coefficients.  Primitive components with `(a,Kh)=1` have exact square-root Gauss size `a^{1/2}` and factor the product via `chi(rs)=chi(r)chi(s)`; imprimitive/gcd components need extra conductor bookkeeping.  For the no-go I grant square-root Gauss size uniformly as a favorable benchmark, so those extra layers cannot make the tested route look artificially weak.

I then granted the ordinary global character-large-sieve scale
\[
(Q^2+L)\|c\|_2^2
\]
as an **optimistic benchmark**, rather than importing it as a new Goldbach theorem.  In the hard root geometry `Q=N^{1/2}`, `X=N^beta`, `H=N^{beta-1/2}`, `Q^2=N` dominates both `X,H`.  Cauchy across the character family therefore gives
\[
Q^{-1/2}\cdot QX^{1/2}\cdot QH^{1/2}
=Q^{3/2}(XH)^{1/2}
\]
before Poisson restoration, and
\[
H^{-1}Q^{3/2}(XH)^{1/2}=N^{1+o(1)}
\]
afterwards.

General exponent calculation with `Q=N^alpha`, `X=N^beta`, `H=N^{alpha+beta-1}` is exactly `alpha+1/2` post-Poisson, so the `beta` dependence cancels.  At `alpha=1/2` it is critical on the whole exterior.

Keeping `r,s` as separate Dirichlet polynomials does not change the ordinary two-block `L^2` geometry: every bipartition has product of coefficient lengths `XH`.  To do better one needs a nonstandard signed higher-moment/cross-factor input.

A weaker fixed-modulus orthogonality route gives exponent `(1+alpha+beta)/2`; at `alpha=1/2,beta=10/19` this is `77/76`, so it is strictly worse.

## 6. Exact exponent checks

`outputs/G335/g335_ledger.py` verifies with rational arithmetic:

- BC wall at `alpha=1/2,beta=10/19`: `E1=1`;
- BC second exponent there: `E2=293/304`;
- ordinary global-LS benchmark post-Poisson: exponent `1`;
- its pre-Poisson exponent: `39/38 = beta+1/2`, exactly equal to the no-saving target `H*N` exponent;
- fixed-modulus Parseval exponent: `77/76`;
- BC `E1` grows outside the wall with slope `19/20` in `beta`.

Thus the ordinary large sieve can at best flatten the BC deterioration to the critical line, not cross below it.

## 7. What the negative certificate does and does not say

It proves a no-go for the **existing proof architecture**:

1. follow BC: `kappa` is lost immediately at Eq. (2.1);
2. open and regroup: exact convolution collapse returns `kappa`;
3. open and use an ordinary `L^2` character large sieve first: exact root exponent is `1`, not `<1`;
4. fixed-factor/factor-by-factor variants must additionally restore their varying factor family; G299 provides a separate audited warning that this restoration can dominate fixed-factor gains.

This is **not** a theorem that no future arithmetic estimate can exploit `mu*mu`.  It identifies what such a theorem must add: signed cross-factor cancellation beyond the ordinary `Q^2` character-family scale, while retaining fixed `N`, the varying modulus Möbius sign, and both opened Möbius factors.

## 8. Source hashes before result freeze

- `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3` — `00_RESEARCH_PROTOCOL.md`
- `917CA5FFEBDF32C705ECE0200B7883710341AD4B1B803DD4D926723AC922A2C3` — `tasks/G335.md`
- `353B9BB5DB297026A632DF367FC4C7D6C4829AC9A7F8602CA799938E681BA085` — Route125
- `F3558EADA47C5C735558F7977B8A29DCF9B64ABA50411D6084D554563C8D7015` — Route132 withdrawn-source guardrail
- `024CD34B8D0C0BFFA2161C9D5B1D18CC1AE04AE22444FE38C212A4CFDD38C153` — Route135
- `0579F15EA07F8C6AF1BA8FA8795E763C97BAA0D95D02F37F04F6FFFAF19A501C` — Route136
- `6E47C34A14127C43A3F0D023108880EB133B7A29092229742CA9F9821A011E61` — G273 RESULT
- `9CF81EBFAD6AFF9101FEDEDABC0BA5B8B2F0CE94E2E9DC19C7E61E2A822DE14D` — G301 TRACE
- `5C32F27AFC23626BF4967BF447927353F77FCFFB1B0796C5F771578F2735D6F7` — G299 RESULT
- `2755E3FDBF4F5E12E5EC1763FB3FCFFF2BFC5D5874657E8A105FCE8BC49CBB22` — Bettin–Chandee primary source archive

Final research verdict before validation: no new fixed-power region beyond the Route125 BC wall is obtained.  The first special-`kappa` loss is BC Eq. (2.1); the standard pre-Cauchy character-large-sieve alternative is exactly critical at `alpha=1/2`.  Goldbach remains OPEN.

## 9. Freeze / completion audit

`RESULT.md` was frozen read-only after the final structural and generalized-Gauss audit.

Final RESULT SHA-256:

`1DEFC64F42A39BB279A1BB54E810437A0D1BF1D44CBB54AF89F453155928A83D`

Checker SHA-256:

`5099F602338694CFE683DD04BB55F72168BF17C3A4B622907614FB897621A7FE`

No edits to `RESULT.md` are permitted after the recorded hash.  Final write-scope validation and durable-child completion follow this TRACE append.

Durable completion result:

- `durable_task_status = completed`
- `completion_ref = sha256:1DEFC64F42A39BB279A1BB54E810437A0D1BF1D44CBB54AF89F453155928A83D`

The frozen RESULT hash was not changed by this TRACE-only append.
