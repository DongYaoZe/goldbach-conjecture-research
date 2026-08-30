# G37 RESULT — adversarial audit of exact triangular Route 006

Date finalized: 2026-08-30

## Verdict

**PASS WITH REQUIRED REPAIRS; NOT promotion-ready verbatim in the originally audited snapshot.**

The central idea of Route 006 survives the hostile audit: keeping the complementary-divisor region **triangular**, with the exact moving endpoint `n < N-alpha*k`, removes the rectangular-wedge defect in the Huang--Li-style high-divisor rewrite. I found no floor, strict-inequality, Möbius-sign, or direct-high-divisor algebra error in that corrected geometry.

However, the originally audited parent snapshot (SHA-256 `f83902716ff2c99ed9731e8b032ac40816a8bf7baff990968c1121c96fe87f00`) was not rigorous enough to promote as written. The main defect was quantitative: its weakened squarefree-mass error `o(N/log^2 N)` is **not** sufficient after multiplication by the singular series upper bound `S(N) << log N`. The criterion is repairable because Huang--Li's argument actually supplies arbitrary logarithmic saving. There are also smaller presentation/justification repairs in the noncoprime term and in reusing the Huang--Li low-divisor lemma with the new cutoff.

The live parent synthesis has since changed (current SHA-256 on 2026-08-30: `6bcffb24af24b915d092c036db7788ac6fba077b092f6ed3f1b73ec0a5ccb63e`) and already incorporates several of these repairs plus later Route008 material. This G37 verdict concerns the Route-006 argument independently audited here; G37 did not edit shared synthesis.

## 1. Exact triangular change of variables

Let `m=N-n`. On the squarefree-supported high-divisor piece, write `d|m`, `d>alpha`, and `k=m/d`. Then exactly

`d>alpha  <=>  k<m/alpha  <=>  n<N-alpha*k`.

The inequalities are strict throughout. Since `1<=m<=N-1`, all occurring `k` satisfy

`k < (N-1)/alpha =: K`.

Conversely, `k<K`, `n<N-alpha*k`, and `n == N (mod k)` recover `k|m` and therefore the original high-divisor condition. There is no omitted wedge in the triangular formula.

On squarefree `m`, for `k|m`,

`mu^2(m) mu(m/k) = mu(m) mu(k)`.

For fixed `m`, the largest integer satisfying `k<m/alpha` is exactly

`x_m = ceil(m/alpha)-1`,

including the boundary case where `m/alpha` is itself an integer.

**Status: proved_lemma.**

## 2. Noncoprime `(k,N)>1` contribution

If `(k,N)>1`, `n == N (mod k)`, and `Lambda(n)!=0`, then `n=p^a` for a prime `p|N`. On the `mu(k)!=0` support, `(k,N)` is squarefree, hence only that prime can occur in the gcd.

The parent's displayed `K(log N)^2` estimate is too casual unless a sharper counting argument is supplied. A safe immediate estimate is

`E_nc << K (log N)^2 sum_{p|N} 1/p << K (log N)^2 log log N`,

and even `K(log N)^3` is harmless. With

`K ~ N^(1/2)(log N)^L`,

this is `o(N/log^A0 N)` for every fixed `A0,L`.

**Status: parent presentation needs repair; route survives.**

## 3. Low-divisor Bombieri--Vinogradov range

With

`B=(log N)^(A0+4)`, `alpha=N^(1/2)/(log N)^L`,

the moduli `[b^2,d]` satisfy

`[b^2,d] <= alpha B^2 = N^(1/2)/(log N)^(L-2A0-8)`.

For a desired fixed error saving, standard arbitrary-log-saving Bombieri--Vinogradov supplies a fixed logarithmic modulus slack. Therefore one sufficiently large **fixed** `L=L(A0)` places the whole low-divisor range inside BV. No `L` depending on `N` is required.

The Huang--Li Section 3.1 proof must nevertheless be **rerun with cutoff `R=alpha`** rather than cited literally from a lemma stated only with `N^theta`. Its proof continues to work because `log alpha ~ (1/2)log N`, so the relevant zero-free-region errors remain smaller than every fixed power of `log N`.

**Status: literature-dependent but valid after explicit adaptation.**

## 4. Variable `x_m` use of Huang--Li Lemma 1

Huang--Li Lemma 1 (ultimately Goldston--Yildirim) gives, uniformly when `log N << log R`,

`sum_{d<=R,(d,N)=1} mu(d)/phi(d) log(R/d) = S(N)+O(exp(-c sqrt(log R)))`,

and

`sum_{d<=R,(d,N)=1} mu(d)/phi(d) = O(exp(-c sqrt(log R)))`.

On the large complementary range `x_m>=N^(1/4)`,

`log N <= 4 log x_m`,

so the hypothesis is uniform in `m`. The exact sign decomposition

`log(k/m) = -log(x_m/k)-log(m/x_m)`

therefore gives

`J_N(m) = -S(N) + O(log N exp(-c' sqrt(log N)))`.

For `x_m<N^(1/4)`, one has

`m < alpha(N^(1/4)+1) << N^(3/4)(log N)^(-L)`.

Using `sum_{k<=x}1/phi(k)<<log(2x)` and the trivial `Lambda<=log N`, the entire small range contributes only

`O(N^(3/4)(log N)^(3-L))`,

which is power-saving relative to `N`. The same trivial estimate also covers the omitted `m<=alpha` piece when replacing the truncated correlation by the full `C_mu(N)`.

Hence the mean evaluation

`M_triangle = -S(N) C_mu(N) + O_A(N/log^A N)`

survives.

**Status: proved from the cited Lemma 1 plus elementary estimates.**

## 5. The real quantitative defect: positivity

The originally audited parent used only

`sum_{n<N} Lambda(n) mu^2(N-n) = A(N)N + o(N/log^2 N)`

and hence

`|C_mu(N)| <= A(N)N + o(N/log^2 N)`.

But `S(N)<<log N`. Multiplying the error by `S(N)` yields only

`S(N)o(N/log^2 N) = o(N/log N)`,

which may dominate a guaranteed positive margin of size only `N/log^2 N`. Thus the positivity conclusion does **not** follow from the weakened squarefree statement as written.

This is repairable. Huang--Li's proof gives arbitrary fixed logarithmic saving, of the form

`sum_{n<N} Lambda(n) mu^2(N-n) = A(N)N + O_B(N/log^B N)`

for arbitrarily large fixed `B`. Taking `B>3` leaves an `o(N/log^2 N)` error even after multiplication by `S(N)<<log N`. Then the positive squarefree margin survives.

**Status: original parent wording refuted at this quantitative step; repaired criterion remains valid.**

## 6. Strength of `(TSC-G)` and `(TSC-1S)`

After the above repairs, Route 006 gives schematically

`r_tilde(N) = S(N)(N-C_mu(N)) + E_triangle(N;alpha) + o(N/log^2 N)`.

### `(TSC-G)`

`E_triangle=o(N/log^2 N)` is **not merely Goldbach in disguise**. It forces a sharp quantitative asymptotic relation for the full weighted Goldbach mass. Goldbach existence supplies only positivity/nonvanishing and does not control this discrepancy on the `N/log^2 N` scale.

Thus `(TSC-G)` is quantitatively much stronger than the bare binary Goldbach assertion.

### `(TSC-1S)`

The proposed one-sided lower bound is genuinely weaker than `(TSC-G)` because it permits errors that a two-sided `o(...)` estimate forbids. But it is still substantially stronger than mere existence: with only the Route-006 squarefree baseline it forces a uniform weighted abundance at least on the conservative `N/log^2 N` scale. More precisely, after substituting the exact identity its required lower bound depends on the actual `C_mu(N)`, so for some targets it can demand more than a generic abundance lower bound.

I therefore reject any wording that treats `(TSC-1S)` as an analytically cheap reformulation of Goldbach. Its value is that it localizes the missing information into one exact signed triangular discrepancy; it does not remove the parity difficulty.

Later Route008 claims may improve the uniform positive baseline to order `N/log N`; that is outside the independent Route-006 input audited here and should be cited separately if used.

## 7. Direct high-divisor form `(HD)` and Möbius phase

Directly from the high-divisor piece,

`S2 = - sum_{d>alpha} mu(d) log d sum_{k<N/d} mu^2(dk) Lambda(N-dk)`.

For squarefree `d`,

`mu^2(dk)=mu^2(k) 1_{(d,k)=1}`.

Equivalently, in complementary variables `m=kr`, squarefree support gives

`mu(k)mu(kr)=mu^2(k)mu(r)` when `(k,r)=1`, and zero otherwise.

Therefore the apparent outer `mu(k)` in the complementary-modulus formulation is not a free random phase. Expanding the reflected Möbius sign moves the oscillation back to the high divisor. No automatic square-root cancellation follows.

**Status: proved_lemma. The parity warning is correct.**

## 8. Independent finite checks

Two reproducible scripts were created under `outputs/G37/`.

`exact_identity_check.py` tests 24 small cases across several integral and nonintegral cutoffs. It independently compares the original high-divisor definition, the exact triangular complementary-divisor expression, `(HD)`, the `M_triangle+E_triangle` split, the swapped mean with `x_m=ceil(m/alpha)-1`, and exact strict-boundary equivalences.

All tests passed; observed differences were floating-point roundoff (`<10^-13`). This is finite evidence only.

`rectangular_wedge_check.py` compares the exact triangle with the rectangular replacement `n<N`. The omitted wedge is nonzero, e.g.

- `N=18, alpha=2.5`: difference about `0.960906`;
- `N=24, alpha=3`: difference about `2.413898`;
- `N=60, alpha=3`: difference about `3.620847`.

This directly falsifies the algebraic claim that one may replace the moving endpoint by `N` without an additional wedge term.

## 9. Primary/current literature check

Primary sources checked through 2026-08-30 include:

1. Jing-Jing Huang and Huixi Li, *On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture*, arXiv:2005.03811. This supplies the Möbius-twisted EH framework and the singular-series lemma used by Route 006. Its high-divisor published rewrite uses the rectangular endpoint that motivates the present correction.
2. Marco Cantarini, *Averages of diagonal Elliott-Halberstam problem twisted by Möbius function with Sobolev and Hölder-Zygmund weights*, arXiv:2607.09110v1, 10 Jul 2026. This is the closest current endpoint-diagonal development found. Its Goldbach reduction uses the same rectangular-style endpoint in the relevant high-divisor decomposition; the finite wedge checks above show why that step cannot simply replace the exact triangle.
3. Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522. Its beyond-square-root distribution uses special well-factorable weights and does not give the fixed-target reflected-Möbius moving-endpoint scalar required here.
4. Jiamin Li and Jianya Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224, 1 Jun 2026. This is a major weighted-sieve advance but does not state or imply the Route-006 signed triangular criterion from its advertised theorem.

I found **no primary theorem that proves, contradicts, or gives a standard name to the exact fixed-target moving-endpoint signed scalar criterion `E_triangle`**. This is only a literature-search conclusion, not a proof of novelty.

## Final classification

- Exact triangular geometry: **proved_lemma**.
- Floor/strict-boundary handling and `x_m`: **proved_lemma**.
- Direct `(HD)` identity and phase interpretation: **proved_lemma**.
- Low-divisor BV step: **literature-dependent, valid after explicit cutoff adaptation**.
- Variable-`x_m` Huang--Li lemma use: **literature-dependent, survives**.
- Original noncoprime displayed bound: **repairable rigor defect**.
- Original positivity argument using only `o(N/log^2 N)` squarefree mass: **refuted as stated**, repaired by arbitrary-log-saving squarefree mass.
- `(TSC-G)`: **open sufficient hypothesis, quantitatively stronger than Goldbach existence**.
- `(TSC-1S)`: **open one-sided sufficient hypothesis, weaker than `(TSC-G)` but still a strong abundance condition, not merely equivalent to existence**.
- Exact TSC theorem in current literature: **not found**.

Accordingly, Route 006 is best described as a **sound corrected reduction/interface after the stated repairs, not a proof of Goldbach and not a bypass of the parity barrier**.
