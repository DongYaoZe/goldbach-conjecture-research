# G1073 TRACE — quarter-ridge two-spectrum quadratic theorem

Date: 2026-09-02
Logical session: `s_b07e84fedb66d5f8b2fa9cec`

## T00 — task correction and scope gate

The first pass on the bare task label `G1073` was mistakenly aligned to an unrelated restricted-Goldbach promotion audit. Before any `outputs/G1073` artifact was written or frozen, the actual packet `tasks/G1073.md` was opened directly and the mistake was detected. The actual objective is the quarter-ridge two-spectrum quadratic/relative-trace problem descending from G1011. The unrelated preliminary calculation is excluded from the G1073 evidence chain.

Task SHA-256:

`b4ac1a3306110c1868632b81576e30c092221a72f269ec89ff55892e7e8a81b3`

Protocol SHA-256:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`

No Lean/lake command was run. No push was attempted. All task artifacts are under `outputs/G1073`.

## T01 — load-bearing frozen input

The direct parent theorem is frozen G1011:

`outputs/G1011/RESULT.md`

SHA-256:

`7d7935313b63b4f320203200680f535e29caa48f6f313d6905e05f580657402f`

Its sidecar contains the same hash. G1011 proves the exact two-spectrum one-window identity and the `P^3` oblique-ridge geometry for coprime `C_i=P^(2+o(1))`, common physical length `H=P^(1+o(1))`, and `L=C_1C_2=P^(4+o(1))`.

G1011's TRACE and CHECKER were also read to reconstruct the chronology rather than importing only its executive verdict.

Other I30 results G1007--G1014 and G950--G954 were read for status/interface comparison. They are not required as positive premises for the new exact G1073 lemmas: the new ridge-SVD theorem follows from G1011's exact identity plus finite Fourier orthogonality.

## T02 — exact ridge-SVD theorem derived

For the physical finite h-support `I`, with `|I|<min(C_1,C_2)`, define

`Theta(theta)=sum_{h in I} B_h e(-h theta)`

and the two-spectrum ridge matrix

`W(m1,m2)=Theta(m1/C1+m2/C2)`.

Define normalized local Fourier columns

`u_h^(i)(m)=C_i^(-1/2)e(-hm/C_i)`.

Because distinct h in I are distinct modulo each `C_i`, the columns are orthonormal. Expanding Theta gives the exact decomposition

`W = sqrt(L) sum_h B_h u_h^(1) (u_h^(2))^T`, `L=C_1C_2`.

Hence the nonzero singular values are exactly `sqrt(L)|B_h|` (up to zero coefficients), so

- `rank W = #{h:B_h != 0} <= H`;
- `||W||op = sqrt(L) max_h |B_h|`;
- `||W||HS^2 = L sum_h |B_h|^2`;
- `||W||S1 = sqrt(L) sum_h |B_h|`.

This is stronger structural information than the entry-support count `L/H=P^3`: the ridge is low rank, but its singular directions are precisely the physical h-Fourier directions.

## T03 — arithmetic saturation of every active singular direction

Let

`f_i(h)=chi_{C_i}(h^2-D_i)`

and

`K_i(m)=sum_{x mod C_i} f_i(x)e_{C_i}(mx)`

as in G1011. Finite Fourier inversion gives exactly, with the sign convention used in the checker,

`sum_m K_i(m) conjugate(u_h^(i)(m)) = sqrt(C_i) f_i(h)`.

Thus the arithmetic local spectra have full-size projections on the ridge singular directions. Inserting the SVD into the two-spectrum bilinear form reduces exactly back to

`sum_h B_h f_1(h)f_2(h)`.

Therefore low rank, Parseval, local Fourier unitarity, or a generic Schatten norm estimate cannot by themselves create a fixed negative power. A power must come from cancellation among the h-dependent arithmetic phases/values themselves, or from a larger physical family before positivity.

## T04 — rectangular transfer tax

For a smooth profile having H comparable active coefficients, the generic ratio between nuclear and Hilbert/Schatten-2 scales is `H^(1/2)=P^(1/2)`.

Consequently a black-box transfer to a rectangular bilinear theorem through rank-one decomposition has the following necessary exponent scale merely to pay the diagonal/ridge tax:

- local modulus `c~P^2`, saving `c^{-gamma}=P^{-2gamma}`: need `gamma>1/4`;
- product modulus `L~P^4`, saving `L^{-gamma}=P^{-4gamma}`: need `gamma>1/8`.

The currently nearby published/primary bilinear exponents discussed below are smaller than these generic thresholds, apart from the more basic fact that their theorem interfaces are rectangular rather than ridge-preserving.

This is a method-class obstruction only. It does not rule out a theorem designed directly for the ridge.

## T05 — finite diagnostic

Created `outputs/G1073/CHECKER.py` using only the Python standard library. It checks:

1. orthonormality of the physical h Fourier columns;
2. entrywise reconstruction of the ridge matrix from the exact low-rank decomposition;
3. exact action on each singular direction;
4. Hilbert-Schmidt identity;
5. local quadratic-spectrum projection back to the physical character values;
6. equality between the direct physical trace and two-spectrum formula;
7. the generic Schatten transfer-tax exponent ledger.

The checker is diagnostic only; the exact proof is elementary finite Fourier algebra recorded in RESULT.

## T06 — current literature/interface audit

No external theorem is used positively to prove the new G1073 lemmas. Current external sources are used only to test whether an already-published theorem supplies the missing ridge-preserving power.

- Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1 (submitted 2026-07-27). Theorem 1.1 is a two-independent-variable rectangular bilinear Kloosterman theorem; at square-root length it has a `c^{-1/32}` scale saving. No correction/withdrawal affecting the cited interface was found in the current record.
- Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, arXiv:2511.08445 / Geom. Funct. Anal. (published online 2026-08-21). Its strong composite-modulus Type-II estimates remain rectangular bilinear inputs; the balanced semiprime comparison can reach a `c^{-1/12}` scale. The current publication record was live and no withdrawal/correction affecting the comparison was found.
- Rena Chu, *Estimates for short character sums evaluated at homogeneous polynomials*, J. Lond. Math. Soc. 112 (2025), e70351 / arXiv:2501.12325v2. The input is prime modulus and a multidimensional box and is nontrivial at side lengths `p^(1/4+kappa)`, not the exact one-dimensional composite quarter endpoint.
- Mei-Chu Chang, *Short character sums for composite moduli*, arXiv:1201.0299. The squarefree composite theorem still assumes a strict `N>q^(1/4+kappa)`-type range; the Graham--Ringrose small-prime-factor alternative requires prime factors far smaller than the hostile balanced factors. Neither matches `H=L^(1/4)` with local primes of size `H`.

These sources delimit the interface; none is imported as a proof of the G1073 successor theorem.

## T07 — verdict

The requested fixed-power ridge theorem was not proved. G1073 instead proves an exact ridge-SVD saturation theorem: the one-window ridge has rank H, but the local quadratic spectra saturate every physical singular direction exactly. This rules out obtaining the missing power from Fourier completion, low-rankness, Parseval, or generic Schatten/rectangular transfer alone.

The weakest direct successor is a genuinely arithmetic ridge theorem

`|sum_h B_h chi_{C1}(h^2-D1) chi_{C2}(h^2-D2)| <= H P^{-sigma+o(1)}`

for some fixed `sigma>0`, uniformly on the clean physical coprime quarter-ridge packet, equivalently the G1011 two-spectrum form with the same bound before positive separation.

For full I30 closure under the repaired Route423 normalization, a one-shot physical theorem should simultaneously retain q/defect calibration and produce enough transverse power; G1073 does not claim that the ridge theorem alone closes I30.

I30 remains OPEN. Binary Goldbach remains OPEN.
