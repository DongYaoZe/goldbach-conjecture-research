# G290 TRACE — primary-source mining: 2023--2026 multiplicative/polynomial uniformity

Date: 2026-08-30
Durable child: `goldbach-g290-260830`
Logical session: `s_df7baffc37a138fb11eb6f99`
Session run: `r_30ec21684df87aa5ed2d6081`

## Scope fence

- Task packet: `tasks/G290.md`.
- Read project protocol `00_RESEARCH_PROTOCOL.md` and parent/cited results G116, G117, G118, G120, G121, G122.
- No sibling RESULT/TRACE identified by the packet as an independent duplicate was read.
- All G290 writes/downloads are confined to `outputs/G290/`.
- No Lean/lake; no push.
- Goldbach is treated as OPEN.

## Research trace

1. Started a fresh Local Shell durable logical session in Goal mode and bound it to `goldbach-g290-260830`.
2. Parsed the acceptance test from G290: a theorem is relevant only if its exact averaging variable, coefficient/weight hypotheses, length/modulus ranges and fixed-target uniformity can be mapped to a surviving Route117/121 fixed-even-`N` slice, at strength sufficient for `o(N/log N)`.
3. Read the parent reductions. The hard object to audit is schematically
   `sum_{a,b} mu(a) mu(N-ab) log b`, with fixed even `N`; highly unbalanced sectors are allowed, and localization can isolate the q=1 selector-retained slice.
4. Downloaded primary arXiv source archives into `outputs/G290/sources/` for:
   - Matomäki--Radziwiłł--Tao--Teräväinen--Ziegler, arXiv:2007.15644;
   - Matomäki--Radziwiłł--Shao--Tao--Teräväinen, arXiv:2411.05770;
   - Matthiesen--Teräväinen--Wang, arXiv:2405.12190;
   - Kravitz--Kuca--Leng, arXiv:2407.08636;
   - James Leng, arXiv:2312.10772;
   - Tao--Teräväinen, arXiv:2107.02158;
   - Lichtman, arXiv:2009.08969 (archive format still to inspect).
5. Added the 2023 all-start primary source Matomäki--Shao--Tao--Teräväinen, arXiv:2204.03754, because it removes the exceptional-interval issue and is therefore a necessary fixed-target near miss.
6. Exact all-interval audit: its starred maximal sum is the supremum over every arithmetic progression inside an interval, and Theorem 1.1(i) gives `H log^{-C} X` for Möbius when `H >= X^{5/8+eps}`. For fixed `a`, the values `N-ab` (`b` in a block of length `B`) form an AP of `B` points but ambient span `H ~ aB`. Partial summation for the `log b` weight gives `O_C(aB log^{1-C}N)`. Summing termwise over `a~A` gives `O_C(A^2 B log^{1-C}N)`. On a hard box `AB~N` this is `O_C(A N log^{1-C}N)`, hence useful only for fixed polylogarithmic `A`; this lies inside the already-deleted small-actual-modulus/Type-I sector.
7. MTW audit: Theorems 1.2/1.3 have arbitrary-log savings but average the common base/fiber. Proposition 3.1 is fully averaged; delta-localizing the common base to the prescribed target loses the base-range normalization. Proposition 4.1 gives arbitrary-log `U^k` decay for pure Möbius, but no fixed-coefficient bridge.
8. MRTTZ audit: Theorem 1.10 permits multivariate polynomial parameters but still Cesàro-averages the common base and is qualitative. Corollary 1.11 averages the short shift; the paper explicitly notes bounded shift would amount to Chowla.
9. MRSTT 2026 audit: Theorem 1.1 gives much sharper exceptional-set control and arbitrary-log discorrelation, but a prescribed even target may still lie in the exceptional set. Theorem 1.3 Möbius Gowers norm is qualitative and also almost-all-start.
10. KKL audit: Theorems 1.1/1.6 are additive-shift box-norm implications. Direct encoding of `N-ab` needs an x-dependent shift, which is illegal. A two-dimensional embedding forces a codimension-one selector; at hard scale its density is about `L^{-1} log^{-2}N`, below the theorem's `delta`/ambient-scale regime, and the selector itself is structured.
11. Quantitative Gowers audit: Leng's current primary PDF numbers the effective Siegel-corrected pseudopolynomial estimate as Theorem 7 (MTW cites an earlier-version Theorem 6); Tao--Teräväinen gives only doubly-log pure higher-uniformity at the older quantitative interface. Rate is not the main obstruction once MTW is available; the missing object is a legal fixed-target nonlinear/bilinear generalized-von-Neumann bridge.
12. Drafted and finalized `RESULT.md` with the required verdict, averaging source, fixed-N audit, quantitative ledger, primary-source ledger, and reusable no-go statement. Goldbach remains OPEN.

## Freeze / integrity

- `RESULT.md` was frozen read-only after final content review.
- Frozen `RESULT.md` SHA-256: `7e1c61d891d234bfb9468f4bd989982388ed2e3b9a2e64111be38efac4695620`.
- The digest is persisted in `RESULT.sha256`; `RESULT.md` is not modified after this digest.
- Scoped Git inspection lists only paths beneath `outputs/G290/`; `git diff --check -- outputs/G290` reports no whitespace errors.
- Primary-source cache files are deliberately retained beneath `outputs/G290/sources/` and therefore remain within the child write fence.
