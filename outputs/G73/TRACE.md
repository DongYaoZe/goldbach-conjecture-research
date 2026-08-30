# G73 TRACE — independent fine-partition audit of the F4 root endpoint

Date: 2026-08-29
Durable child: `goldbach-g73-260829`
Logical session: `s_9e7b0b650bd73c174ae1125b`
Run: `r_d655b4362f524d5457d0b5d9`

## Constraints and stance

- Independent/contrarian replication of G72; no assumption that fine cells either work or fail.
- Only files under `outputs/G73` were created/modified.
- No Lean/lake command. No push.
- Exact Route006 scale, the F4 distinguished logarithm, the high-divisor `log d`, prime-semiprime family density, and partition losses are tracked separately.

## 1. Durable session and protocol

Started a new Local Shell durable logical session in Goal mode and bound
`goldbach-g73-260829` to `s_9e7b0b650bd73c174ae1125b`.
Read `00_RESEARCH_PROTOCOL.md` and `tasks/G73.md`.
Core source hashes are in `SOURCE_HASHES.txt`.

## 2. Parent inputs read before deciding the answer

Read the exact Route006 formulations

- `synthesis/PARENT_ROUTE_006_BV_signed_scalar_criterion.md`,
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`;

and the endpoint/barrier chain

- Route026 semiprime true-order large-sieve log budget,
- Route027 family-size diagonal barrier,
- Route041 F4 complement / higher-Titchmarsh reduction,
- both Route042 F4 notes (root-minus-log BV and one-sided bridge obstruction),
- both Route043 F4 notes (nonreduced low-divisor reduction and Iwaniec endpoint no-go),
- `outputs/G62/RESULT.md`, `outputs/G63/RESULT.md`,
- Routes025/039/040 for the stable four-effective-factor normalization,
- relevant parts of `outputs/G54/RESULT.md` for the surviving Route006 `log d` weight.

The exact safe parent target remains a root-adjacent balanced-semiprime localized-F4 discrepancy at `o(x/log^2 x)` (or a separately proved one-sided transported margin). Route042 already handles root-minus-polylog moduli; the present task is only the remaining root endpoint mechanism.

## 3. Primary Iwaniec check

Independently inspected the local primary PDF
`literature/iwaniec_2022_large_sieve_prime_moduli.pdf`.

- Theorem 2 has `D=Q/sqrt(N)` and a `Q^2/log D` gain below endpoint, under its coefficient/support hypotheses. Hence the logarithm degenerates as `N` approaches `Q^2`.
- Theorem 4 reaches `N=Q^2` with `Q^2/log Q`, but the summed coefficient is multiplied by the crop
  `1-log n/log N`.

Thus Route043's black-box endpoint-crop diagnosis is source-correct. Fine location partitions do not by themselves manufacture this total-product crop.

## 4. Exact short-interval multiplicative-energy reduction

For the integer interval `I=[P,P+H)` define

`E(I)=#{a,b,c,d in I: ab=cd}`.

Write `a=gr`, `c=gs`, `(r,s)=1`. Then `rb=sd`, so `b=st`, `d=rt`. Therefore, with

`L_I(r,s)=#{t: tr,ts in I}`,

there is the exact identity

`E(I)=sum_{(r,s)=1} L_I(r,s)^2`.

Also `sum L_I(r,s)=H^2`. The only coprime diagonal `r=s` is `(1,1)`, where `L=H`, so

`E(I)=2H^2-H + 2 sum_{r<s,(r,s)=1} L_I(r,s)(L_I(r,s)-1)`.

Put `s=r+k`. The interval for `t` has real length

`ell(r,k)=(Hr-Pk)/(r(r+k))`,

and it is nonempty only if `k<(H/P)r`. If two integer multipliers occur, then necessarily `r<=H+O(1)`; since `k>=1`, also `r>P/H`. Hence the genuine collision sum lives on the logarithmic window

`P/H < r < H`.

Upper bounding `L(L-1)` by `O(ell^2)` on this window gives

`E(I)-(2H^2-H) << (H^3/P) (1+log(H^2/P))`.

For the polylog regime `H=P/(log P)^A` (fixed `A>=0`), the reverse order follows by taking dyadic `r`-blocks with
`C(P/H)log P <= r <= H/C`, restricting `1<=k< (H/P)r/4`, and using the elementary coprime lattice count obtained from Möbius inversion. Each such dyadic block contributes `>> (H/P)H^2`; there are `asymp log P` usable blocks. Consequently

`E([P,P+H)) = 2H^2-H + Theta_A((H^3/P) log P)`

in the polylog-short regime (equivalently `Theta(H^2(1+(H/P)log P))` at the level of total order).

Thus the transition is precisely

`(H/P) log P ~ 1`, i.e. `H~P/log P`.

This is the useful optimizer: making `H` shorter than `P/log P` removes no further asymptotic local diagonal beyond the unavoidable permutation contribution but increases the number of cells and derivative losses.

## 5. Finite energy probe

Created `energy_probe.py/.txt`.
It exactly enumerates product multiplicities for several `P,H`.
Representative rows:

- `P=10000`, `H=1085`, `(H/P)log P=0.9993`: `E/H^2=2.1149`;
- `P=3000`, `H=1498`, `(H/P)log P=3.9978`: `E/H^2=2.7296`;
- very fine cells with `(H/P)log P~0.25` are already essentially at the permutation baseline.

The probe is evidence only; the order estimate above is the mathematical argument.

## 6. What happens when cells are recombined

For the full dyadic interval `[P,2P)`, let

`R(u)=#{(a,b) in [P,2P)^2: ab=u}`.

The same coprime-ratio parametrization gives

`sum_u R(u)^2 = Theta(P^2 log P)`.

If one slot carries the F4 distinguished logarithm,

`R_log(u)=sum_{ab=u} log(a)`

on a positive dyadic plateau, then `log a=Theta(log P)` and

`sum_u R_log(u)^2 = Theta(P^2 log^3 P)`.

Partition each factor interval into `J=P/H` positive smooth cells.  The needed estimate is safest proved **after summing the cell-square diagonals**, rather than by assuming a uniform shifted-cell version of the same-interval lemma.  Indeed

`sum_{i,j} ||R_{ij}||_2^2`

counts only equal-product quadruples `ab=cd` for which `a,c` lie in the same first-factor cell and `b,d` in the same second-factor cell.  Hence `|a-c|,|b-d|<H`.  In the coprime-ratio parametrization `a=gr,c=g(r+k),b=(r+k)t,d=rt`, these inequalities force `gk,t k<H`; since `g,t asy P/r`, this forces `k << (H/P)r`.  Therefore

`sum_{i,j} ||R_{ij}||_2^2 << P^2 + (H/P) P^2 sum_{r<=CP} 1/r`

`<< P^2(1+(H/P)log P)`.

At the optimal `H~P/logP` this is `O(P^2)`; with the distinguished logarithm it is `O(P^2 log^2P)`.  This direct summed bound avoids any hidden assumption about cells at different locations.

But the recombined coefficient is the sum of all pair-cells and has norms

- `Theta(P^2 log P)`,
- `Theta(P^2 log^3 P)`.

All standard partition functions here may be taken nonnegative. Hence the missing factor `log P` is exactly in positive cross-cell inner products. The equal-product representations do not become orthogonal merely because their factors came from different cells.

Created `cell_recombination_probe.py/.txt`. At `P=1440,J=16`, the sum of within-cell-pair energies is only `1.1037 P^2` while the recombined energy is `3.3632 P^2`; about 67% is cross-cell correlation. The trend strengthens as cells get finer.

## 7. The obstruction survives primitive-character restriction

A possible loophole was that the cross-cell energy might be only a principal/imprimitive-character artifact. It is not.

For distinct primes `p,r~P`, `q=pr`, and a nonnegative pair coefficient `a_u` supported on units mod `q`, primitive character orthogonality gives exactly

`sum_{chi mod q}^* |sum_u a_u chi(u)|^2`

`= L1^2 -(p-1)E_p -(r-1)E_r +(p-1)(r-1)E_q`,

where `E_m=sum_{c mod m} |sum_{u=c (m)} a_u|^2`.
This is just the product of the two prime-modulus kernels
`((p-1)1_{u=v(p)}-1)((r-1)1_{u=v(r)}-1)`.

For the full dyadic pair coefficient, `E_q>=||a||_2^2`. Moreover, because an interval of length `asymp P` contains only `O(1)` representatives of each residue mod `p` or `r`, a fixed product residue has at most `O(P)` representing pairs. Hence

`E_p+E_r << P^3`

unweighted, and `<<P^3 log^2 P` with one logarithmic slot. Therefore

`(1/phi(q)) sum_chi^* |A(chi)|^2 >> P^2 log P`

for the full unweighted pair, and

`>> P^2 log^3 P`

for the F4 log-weighted pair. The negative `p`- and `r`-conductor corrections are smaller by a full logarithm.

For an optimal local pair-cell, the product-support width is `O(PH)<q`; hence its mod-`q` congruence energy is its equality energy. Summing these equality energies over all pair-cells is bounded directly by the preceding same-cell-difference count, namely `O(P^2)` unweighted and `O(P^2log^2P)` with the logarithm. The recombined primitive moment is larger by `asymp log P`.

Thus an `O(1)` large-sieve square-function inequality that would make the cells orthogonal is false for this coefficient: its necessary constant is at least order `log P`.

Created two independent checks:

- `character_variance_probe.py/.txt` for all nonprincipal characters by exact residue orthogonality;
- `primitive_variance_probe.py/.txt` using the exact primitive kernel above.
- `rect_cell_probe.py/.txt` as an additional finite stress test of differently located pair-cells (not used in the proof).

At `P=800,J=8,q=809*811`, the normalized primitive recombined moment is 2.1496 times the sum of the local primitive moments (2.1455 with the F4 log weight), already at this small size. The global nonprincipal moment is about 80% of the raw coprime equality energy, so principal subtraction does not erase the phenomenon.

## 8. Semiprime-family and logarithm ledger

Let `x=P^4`, so `q=pr~P^2=sqrt(x)` and the balanced semiprime family has

`# {q} ~ P^2/log^2 P`.

For raw 2+2 character Cauchy with one F4 logarithmic pair:

- per modulus normalized primitive moment, unweighted pair: `P^2 log P`;
- per modulus normalized primitive moment, log pair: `P^2 log^3 P`;
- after summing the semiprime family: respectively `P^4/log P` and `P^4 log P`;
- Cauchy therefore has raw scale `P^4=x` before the separate Route006 high-divisor `log d` weight.

If one optimistically divides out the distinguished HB logarithm, the same ledger is `x/log P`. A **fictional perfect cell square function** would lower both pair energies by one `log P` and would improve Cauchy by exactly one logarithm. The exact recombination identity above proves that this fictional gain is not available from localization itself.

The physical Route006 high-divisor coefficient contributes another `log d~log(P^2)=Theta(log P)` in the dangerous semiprime layer. Depending on how the parent modulus weight `omega_{p,r}` is normalized, that logarithm is either already included in `omega` or must be restored afterwards; it may not be counted as a saving. Likewise the F4 `log b_1` is a cost, not an endpoint crop.

The safe conclusion is normalization-independent: **fine partitioning changes the local pair norm but gives no net logarithmic improvement after exact recombination**, so it cannot improve the pre-existing Route026/043 root-endpoint budget toward the exact Route006 target.

## 9. Partition count and smooth derivatives

With `J=P/H` cells per quarter variable there are `J^4` four-variable cells and `J^2` cells per paired coefficient.

- Triangle inequality over four-variable cells costs `J^4`.
- Even a perfect `ell^2` sum over four-cell labels costs `J^2`; multiplied by the natural `H^2` pair-count scale this is `J^2H^2=P^2`, so making `H` smaller creates no positive power/log gain.
- A normalized smooth bump of width `H/P=1/J` has fixed-order derivatives of size `J^r`. At the optimal `J~log P` these are additional fixed polylogarithmic losses, never gains.

Hence `H~P/log P` is the best possible localization scale for this idea. Smaller cells only enlarge partition/derivative costs while cross-cell recombination still restores the global product energy.

## 10. Mellin/Fourier cell-location attempt

A unitary discrete Fourier transform in the cell index, or a Mellin partition over multiplicative locations, preserves the total square mass. The actual F4 coefficient is the distinguished zero-frequency recombination of the cell coefficients. Equal products have the same Dirichlet-character phase `chi(ab)` regardless of their cell labels, and the zero mode is precisely where the positive cross-cell multiplicative energy accumulates.

Thus frequency-space average orthogonality does not imply a bound for the required zero mode. Any theorem that did bound that mode by the average would be a genuinely new dispersion statement, not a consequence of the partition.

This also explains why Iwaniec's crop cannot be generated for free: `1-log u/log N` is a vanishing factor in the **total product** near the endpoint. Differentiating or Fourier-analyzing the cell location produces cell-frequency weights, not this global product crop; recombining to the uncropped F4 coefficient reintroduces the same inverse-crop loss.

## 11. Pre-Cauchy summation attempt

Before 2+2 grouping, the reduced-residue character form is schematically

`Delta_q = (1/phi(q)) sum_{chi!=chi0} chi_bar(a) X1(chi)X2(chi)X3(chi)X4(chi)`.

Summing the fine cells before Cauchy simply reconstructs each full `Xi`, and subsequent 2+2 Cauchy sees the global pair energies above. Taking absolute values before recombination pays the partition count. Hölder before 2+2 merely moves the same equation `n1 n2=n3 n4` into fourth moments; it does not remove the equality diagonal.

Therefore a real escape would have to estimate the joint quadrilinear/bilinear form **before separate positive quadratic norms**, retaining signs across characters/moduli and proving cancellation beyond the exact equality-energy diagonal. That is a new theorem interface; it is not furnished by fine localization.

## 12. Post-derivation cross-check against G72

Only after deriving the preceding formulas independently, checked G72's then-in-progress files. Its independent trace obtained the same parametrization, the same `H^3/P * log(H^2/P)` scale and the same transition `(H/P)log P~1`. Its finite cell-correlation probe also found a majority cross-cell contribution and about 80% survival after nonprincipal-character subtraction. This agrees with G73 but is not used as an input to the proof above.

## 13. Decision

No logarithmic gain is obtained from polylog-short factor localization plus any ordinary triangle/Cauchy/square-function/Mellin recombination. The precise obstruction is the cross-cell **same-product** diagonal. It is invisible to the artificial cell labels, survives primitive characters, and reconstructs the full `tau_2` multiplicative energy with an unavoidable factor `log P`.

This is a no-go certificate for the specified architecture only. It does **not** rule out a genuinely new sign-sensitive pre-Cauchy dispersion theorem specialized to the F4 coefficient, nor cross-layer/Chen-Wu transport. It does not prove or disprove Goldbach.

## Final artifact hash

RESULT.md SHA-256: `ce1ee3ce03ab6a3707155389a8de1cd3cb8a559dfabd22854a9fbe201d094831`.

