# G35 TRACE — adversarial audit of Huang–Li equation (18) repair, Sections 1–4

Date: 2026-08-28
Task: `goldbach-g35-260828`
Durable session: `s_5906c918488f8fa471d1409a`
Scope: only `outputs/G35/` is written. No Lean compilation. Finite computations below are sanity checks only.

## 0. Inputs read

- `00_RESEARCH_PROTOCOL.md`.
- `tasks/G35.md`.
- `synthesis/PARENT_ROUTE_005_huang_li_eq18_repair.md`, with this audit restricted to Sections 1–4 as requested.

Primary/current literature checked:

1. J.-J. Huang and H. Li, *On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture*, arXiv:2005.03811v2 (2022 revision of the 2020 preprint), especially the definition of ordinary EH, equations (14)–(18), and the `E_1(alpha)` argument. Current arXiv HTML: https://arxiv.org/html/2005.03811v2 .
2. arXiv abstract/history for 2005.03811: v1 submitted 2020-05-08; v2 submitted 2022-08-28; comment says title changed and typos corrected. Source archives for v1 and v2 were downloaded into this output directory and compared.
3. Springer Proceedings in Mathematics & Statistics 347 (2021), pp. 323–346, DOI 10.1007/978-3-030-67996-5_17, publication record for the same Huang–Li chapter.
4. Huixi Li author research page, which lists the Huang–Li chapter and later Goldbach work: https://huixil.wordpress.com/research/ .
5. M. Cantarini, *Averages of diagonal Elliott-Halberstam problem twisted by Möbius function with Sobolev and Hölder-Zygmund weights*, arXiv:2607.09110 (2026), a current paper explicitly restating the Huang–Li conditional Goldbach theorem/twisted EH context.

Searches for `erratum`, `correction`, `equation (18)`, the title, authors, arXiv id, Springer record, and author pages did not surface a formal correction/erratum of the missing cutoff. This is a negative search result, not a proof that none exists.

## 1. Exact high-divisor complementary transformation

Write

- `m=N-n`, so for the sums with `n<N` and von Mangoldt support we have positive integer `m<=N-1`;
- `alpha=N^theta` with `0<theta<1` (real, not assumed integral);
- `K=(N-1)/alpha`.

The high-divisor part is

`S2 = sum_{n<N} Lambda(n) mu^2(m) sum_{d|m, d>alpha} mu(d) log(1/d)`.

For every divisor `d|m`, put `k=m/d`. Then

`d>alpha  <=>  m/k>alpha  <=>  k<m/alpha`, exactly; no floor is involved.

Also, for every `k|m`,

`mu^2(m) mu(m/k) = mu(m) mu(k)`.

Proof by cases: if `m` is nonsquarefree then both sides are zero because `mu^2(m)=0` and `mu(m)=0`; if `m` is squarefree then `k` and `m/k` are coprime squarefree and `mu(m)=mu(k)mu(m/k)`.

Therefore the exact triangular form is

`S2 = sum_{n<N} Lambda(n) sum_{k|m, k<m/alpha} mu(m)mu(k) log(k/m)`.

This verifies the candidate's formula (T), including the strict inequality.

## 2. Rectangular-minus-triangular wedge identity

The triangle is contained in the rectangle `k<K`: indeed `m<=N-1`, hence `k<m/alpha <= (N-1)/alpha=K`.

A pair in rectangle minus triangle satisfies

- `k|m`,
- `k<K`,
- `k >= m/alpha`.

Put `d=m/k` (a positive integer). The last condition is equivalent to `d<=alpha`.

Conversely, given an integer `d<=alpha` and positive integer `k<K`, put `m=dk`, `n=N-dk`. Then

`dk < dK <= alpha K = N-1`,

so `n>1`, `n<N`, `k|m`, and `m/alpha=dk/alpha <= k`; hence the pair is in rectangle minus triangle. Thus this parametrization is bijective, with exact strict boundaries.

For such a pair the rectangular coefficient is

`mu(dk) mu(k) log(k/(dk)) = mu(dk)mu(k)log(1/d)`.

The identity

`mu(dk)mu(k) = mu(d)mu^2(dk)`

is exact: if `dk` is nonsquarefree both sides vanish; if `dk` is squarefree then `d,k` are coprime squarefree and `mu(dk)mu(k)=mu(d)mu(k)^2=mu(d)`.

Hence

`Rect_2(alpha)-S_2(alpha)
 = sum_{d<=alpha} mu(d)log(1/d) sum_{k<K} mu^2(dk)Lambda(N-dk)`.

So (W0)–(W1) are exact, not merely asymptotic.

### Finite sanity check (not proof)

Created `outputs/G35/exact_wedge_sanity.py`. It uses exact `Fraction` inequalities (no floating endpoints), arbitrary deterministic integer weights in place of `Lambda`, and compares coefficient dictionaries for 185 `(N,alpha)` cases with nonintegral and integral alpha. It checked both W1 and W2 exactly and printed PASS. This is only a combinatorial sanity check; the proof is the derivation above.

## 3. Exact squarefree expansion and interval/modulus

Use the exact identity

`mu^2(dk)=sum_{b^2|dk} mu(b)`.

Since `d<=alpha` and `k<K`,

`dk < dK <= N-1`,

so any `b^2|dk` has `b^2<N`, i.e. `b<sqrt(N)`.

Put `n=N-dk`. For fixed `d,b`,

- `k<K <=> n>N-dK`;
- `k>=1 <=> n<N`;
- `d|(N-n)` and `b^2|(N-n)` iff `[b^2,d]|(N-n)` iff `n == N (mod [b^2,d])`.

Conversely, every integer `n` in this interval and progression gives `k=(N-n)/d`, so the transformation is bijective.

Therefore (W2) is **exact as written with strict real endpoints**:

`W = sum_{d<=alpha} mu(d)log(1/d) sum_{b<sqrt(N)} mu(b)
       sum_{N-dK<n<N, n==N mod [b^2,d]} Lambda(n)`.

No floor-error is needed to justify W2 itself.

For later use, define `x_d=N-dK`, `Y_1=N-1`, `Y_0=floor(x_d)`. Then exactly

`sum_{x_d<n<N, n==N mod q} Lambda(n) = psi(Y_1;q,N)-psi(Y_0;q,N)`.

The integer main-term length is

`L_d=Y_1-Y_0=ceil(dK)-1`,

and `|L_d-dK|<=1`. Thus replacing the exact length by `dK` costs at most `1/phi(q)` per `(b,d)` (or a cruder `O(log N)` if one uses endpoint conventions that may add/remove a prime-power endpoint). With `b<=B` this total floor/endpoint cost is at most `O(alpha B log N)` by the crude bound `|log d|<=log N`, hence negligible for fixed `theta<1` and polylogarithmic `B`.

## 4. Large-b tail

The candidate says the `b>B` wedge tail is bounded by the Huang–Li `S_1` large-square-divisor tail because the wedge only shortens the `n` interval. This comparison is valid:

- for a wedge term, `q=[b^2,d]` divides `dk<N`, so automatically `q<N`;
- for each fixed `(b,d)`, the wedge's `n` set is a subset of Huang–Li equation (14)'s full `n<N`, `n==N mod q` set;
- after absolute values, `Lambda(n)>=0`, so shortening the interval cannot increase the contribution.

Independent reconstruction of Huang–Li's tail bound: for squarefree `b,d` put `delta=(b,d)`, `b=delta b_2`, `d=delta d_2`. Then

`[b^2,d]=delta^2 b_2^2 d_2`.

Since the tail has `[b^2,d]<N`, `(N/q+1)<<N/q`. Hence its absolute size is

`<< N(log N)^2 sum_{delta,b_2,d_2: delta b_2>B, delta^2 b_2^2 d_2<=N}
        1/(delta^2 b_2^2 d_2)`.

Summing `d_2` gives `O(log N)`. Splitting `b_2<=B` and `b_2>B`,

`sum_{b_2>=1} b_2^{-2} sum_{delta>B/b_2} delta^{-2} << (log B)/B`.

Thus `W_{b>B} << N (log N)^4/B` (absorbing `log B` crudely), matching Huang–Li's displayed estimate. Therefore with

`B=(log N)^(A+4)`

one gets `W_{b>B}<<N/(log N)^A`.

Important bookkeeping point: **no safety margin larger than 4 is needed** for Sections 3–4.

## 5. Noncoprime `(bd,N)>1` tail

Let `q=[b^2,d]`. Its prime support equals the prime support of `bd`, so `(bd,N)>1` iff `(q,N)>1`.

If `n==N (mod q)` and `Lambda(n) != 0`, write `n=p^j`. Every prime `r|(q,N)` divides `n`, hence every such `r` must equal the same base prime `p`. Therefore:

- if `(q,N)` has two distinct prime divisors, the inner progression contributes zero;
- otherwise the base prime `p` is uniquely determined by `(q,N)`.

For a nonzero pair `(b,d)`, the total von Mangoldt mass of all allowed powers of that single prime is

`sum_{j<=log N/log p} Lambda(p^j) <= log N`.

There are at most `alpha B` pairs and `|log(1/d)|<=log N`, hence

`W_{(bd,N)>1} << alpha B (log N)^2`.

For fixed `theta<1` and `B=(log N)^(A+4)`, this is `o(N/(log N)^A)`.

Adversarial note: Huang–Li's displayed post-(15) estimate writes a union sum over all `p|N` and then states `alpha B(log N)^2`. Taken literally, that displayed union bound appears to omit a factor comparable to the number of prime divisors of `N`. The bound itself is nevertheless valid by the unique-base-prime argument above. The candidate should not rely on that published line without this refinement.

## 6. Does ordinary EH with `max_{y<=N}` control both interval endpoints?

Yes, after the coprimality truncation, and this is the central positive finding.

For `(bd,N)=1`, put `q=[b^2,d]`; then `(q,N)=1`. Define

`Delta(y;q,a)=psi(y;q,a)-y/phi(q)`

and

`M(q)=max_{y<=N} max_{(a,q)=1} |Delta(y;q,a)|`.

Using the exact endpoint representation from §3,

`interval sum = L_d/phi(q) + Delta(Y_1;q,N)-Delta(Y_0;q,N)`.

Both `Y_1=N-1` and `Y_0=floor(N-dK)` lie in `[1,N]`. Therefore the interval error for every `(b,d)` is bounded by `2M(q)`. The fact that `Y_0` varies with `d` is harmless **precisely because Huang–Li ordinary EH takes `max_{y<=N}`**.

For squarefree `b,d`, the number of pairs giving a fixed `q=[b^2,d]` is at most `tau_3(q)` (in fact a smaller explicit multiplicity is available prime-by-prime). Therefore, after `|log d|<=log N`,

`|E_W| <= 2 log N sum_{q<=alpha B^2} tau_3(q) M(q)`.

For `q<=Q=alpha B^2<N` (eventually, since fixed `theta<1`), the trivial bound is

`M(q) << N log N/q`.

Cauchy–Schwarz in the same form as Huang–Li's `E_1(alpha)` estimate gives

`|E_W| << N^(1/2)(log N)^(3/2)
          (sum_{q<=Q} tau_3(q)^2/q)^(1/2)
          (sum_{q<=Q} M(q))^(1/2)`.

The standard divisor-moment estimate used by Huang–Li is

`sum_{q<=Q} tau_3(q)^2/q << (log N)^9`.

Their ordinary EH is stated as

`sum_{q<=N^theta(log N)^C} max_{y<=N} max_{(a,q)=1}|Delta(y;q,a)|
   << N/(log N)^D`

for every decay exponent `D>0`. Taking `D=2A+12` therefore yields

`E_W << N/(log N)^A`

provided the modulus range `Q` stays within the EH range. The second endpoint only changes the constant by at most 2.

## 7. Parameter mismatch found in the candidate (fixable)

The candidate Section 3 chooses

`B=(log N)^(A+C0)` with `C0` suggested as `6 or larger`,

then Section 4 says

`q<=alpha B^2=N^theta(log N)^(2A+2C0)`

is inside the ordinary-EH range assumed by Huang–Li after a “harmless” logarithmic enlargement.

But Huang–Li Theorem 1 assumes, for the same target `A`, ordinary EH only up to

`N^theta(log N)^(2A+8)`.

EH up to a smaller modulus range does **not** imply EH up to a larger one. Thus `C0>=6` changes/strengthens the stated theorem hypothesis and is not harmless if the goal is repair under exactly the original assumption.

This is immediately repairable: choose exactly Huang–Li's

`B=(log N)^(A+4)`.

Then

`alpha B^2=N^theta(log N)^(2A+8)`,

while §§4–5 still give the required `N/log^A` large-`b` tail and a much smaller noncoprime tail. The endpoint/floor term is also negligible. Hence the ordinary-EH interval mechanism works under the **original** modulus range with this corrected `B`.

## 8. Revision/erratum search

Downloaded primary arXiv source archives:

- `hl_v1.tar.gz` from `https://export.arxiv.org/e-print/2005.03811v1`;
- `hl_v2.tar.gz` from `https://export.arxiv.org/e-print/2005.03811v2`;
- extracted under `hl_v1_src/` and `hl_v2_src/`.

Comparison result: both revisions contain the correct triangular condition `k<(N-n)/alpha` in the line immediately before the `S_2` subsection and then, in the exchanged-sum line labelled `e4.1` / displayed as equation (18), replace it by the rectangle `k<(N-1)/alpha`, `n<N`, `n==N mod k` without `n<N-alpha k`. Thus the missing wedge is present in both v1 and v2. The v2 arXiv history says “title changed, typos corrected”; it did not correct this cutoff.

Current arXiv HTML (v2) still shows the same equation (18). Searches of arXiv, Springer, author pages, and current references found no explicit erratum/correction addressing equation (18). Cantarini 2026 continues to cite/restates the Huang–Li conditional theorem context but, in the material surfaced by the search, does not identify an erratum for equation (18).

## 9. Audit conclusion for Sections 1–4

- Exact triangle/complement algebra: **passes**.
- Wedge identity W0/W1: **passes exactly**.
- Squarefree expansion and interval/modulus W2: **passes exactly**; floor issues arise only when replacing the exact integer interval length by `dK` in the analytic decomposition.
- `b>B` tail: **passes**, with Huang–Li's original `B=(log N)^(A+4)`.
- `(bd,N)>1` tail: **bound is true**, but the clean proof is the unique-prime-support argument above; the published Huang–Li displayed union bound should not be copied literally.
- Two-endpoint ordinary-EH error: **passes**. `max_{y<=N}` is exactly what is needed, and the `tau_3`/Cauchy–Schwarz losses are the same as in Huang–Li `E_1`, up to a factor 2.
- Candidate as written: **has a fixable parameter gap** because `C0>=6` exceeds the exact Huang–Li modulus range. Set `C0=4` (equivalently `B=(log N)^(A+4)`) to repair Sections 1–4 under the original ordinary-EH hypothesis.

This audit does **not** assess candidate Sections 5–7 (main term / partial summation), per G35 scope.
