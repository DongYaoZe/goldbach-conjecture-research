# G987 TRACE

Date: 2026-09-02 (+08:00)
Durable child: `goldbach-g987-260901`
Logical session: `s_405dc451561b81535d7b755e`

## Chronology

1. Recovered the pre-existing G987 durable logical session by takeover; no conflicting new child session was created.
2. Read `tasks/G987.md` and only the earlier frozen interfaces G986/G868/G872 needed for the top-v=1 packet.
3. Did not read later G992/G993 mathematical outputs; only neighboring task titles were inspected as metadata.
4. Established the M2 modulus/length relation `log R_s/log(s p1 p2)=1/(2 theta)+o(1)` in `[6/7,7/8]+o(1)`.
5. Audited Bourgain--Garaev 2014 from the primary arXiv full text and publisher record. PDF pages containing Theorem 5, Lemma 1, the good-set parameter choice, and the Case 1 entropy amplification were visually inspected as well as text-extracted.
6. Adapted the BG largest-prime-factor decomposition to the squarefree high-omega conductor family with exact one-count and Mobius chronology.
7. Derived the low-entropy conductor count `R L^{-1/2+o(1)}` and restored it using the frozen G868 per-conductor theorem to `Q^2 L^{-1/2+o(1)}` at the clean physical level.
8. Identified the exact no-go: a conductor-first logarithmic estimate followed by trivial h/prime restoration gives `Q^2 H L^{-3/2+o(1)}`, so it loses the G867 H repair.
9. Wrote only under `outputs/G987`.

## Primary source

J. Bourgain, M. Z. Garaev, `Kloosterman sums in residue rings`, Acta Arith. 164 (2014), 43-64, DOI 10.4064/aa164-1-4, arXiv:1309.1124.

Audited items:
- Theorem 5: short Kloosterman sums for arbitrary modulus.
- Lemma 1: arbitrary-modulus multilinear exponential sums under positive-power cardinality and divisor nonconcentration.
- Section 6.2: good-set extraction, `alpha=1/loglog m`, `beta=loglog m/sqrt(log m)`, complement estimate, short prime boxes, Case 1 amplification to sets of size `m_1^(1/3+o(1))`, Case 2 bilinear fallback.
- Publisher final record checked; targeted correction/withdrawal searches found no erratum/corrigendum/retraction for this article.

## Claim types

- Exact project input: G868/G872/G986 scales and top shell.
- Exact new algebra: unique ordered extraction and `mu(r)=(-1)^rho mu(y)`.
- Literature-dependent: BG good-set count and entropy-branch architecture.
- New proved consequence: low-entropy clean physical contribution `Q^2 L^-1/2+o(1)`.
- Open: physical BG attachment preserving H repair; full localizer-budget deletion; M2.

## Nonclaims

- No target averaging.
- No reuse of Mobius, kappa, root-number, prime, or h signs after positivity.
- No claim that the BG factor decomposition alone gives an M2 estimate on the main good cells.
- No claim that the unquantified `L^{C_TM}` full localization budget is paid.
- No Lean/lake.
- No push.
- Goldbach remains OPEN.
