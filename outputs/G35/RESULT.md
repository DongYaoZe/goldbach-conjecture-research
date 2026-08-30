# G35 RESULT — Huang–Li equation (18) repair audit, Sections 1–4

Date: 2026-08-28
Task: `goldbach-g35-260828`

## Verdict

`repair_has_fixable_gap`

This verdict is **only for Sections 1–4** of `synthesis/PARENT_ROUTE_005_huang_li_eq18_repair.md`. I did not audit the Section 5 main-term extension or the Section 6 partial-summation argument.

## What survives adversarial audit

1. **Exact complementary-divisor algebra is correct.** For `m=N-n` and `k=m/d`, the condition `d>alpha` is exactly `k<m/alpha`; the squarefree Möbius identity used to obtain the triangular form is exact.

2. **The wedge identity is exact.** The rectangle-minus-triangle region is bijectively parametrized by integers `d<=alpha`, `k<K`, with `m=dk`, and

   `mu(dk)mu(k)=mu(d)mu^2(dk)`.

   Hence

   `Rect_2-S_2 = sum_{d<=alpha} mu(d)log(1/d) sum_{k<K} mu^2(dk)Lambda(N-dk)`

   with no asymptotic boundary error.

3. **The squarefree expansion and interval modulus are exact.** Expanding

   `mu^2(dk)=sum_{b^2|dk}mu(b)`

   yields exactly the interval

   `N-dK<n<N`

   in the progression

   `n == N (mod [b^2,d])`.

   Floors enter only when the exact integer interval length is replaced by `dK`; the resulting total endpoint correction for `b<=B` is negligible.

4. **The `b>B` tail is admissible.** The wedge interval is a subset of the corresponding Huang–Li `S_1` progression, so after absolute values the same large-square-divisor estimate applies. Independently reconstructing that estimate gives

   `W_{b>B} << N(log N)^4/B`.

5. **The `(bd,N)>1` tail is admissible**, with a cleaner proof than the published shorthand. If `q=[b^2,d]` shares a prime with `N` and `n==N mod q` has `Lambda(n)>0`, then `n` is a prime power whose unique base prime must equal every prime in `(q,N)`; if `(q,N)` has two distinct prime factors there is no contribution. Thus each fixed `(b,d)` contributes at most `O(log N)` von Mangoldt mass and

   `W_{(bd,N)>1} << alpha B(log N)^2`.

6. **Huang–Li full ordinary EH really does control the two-endpoint interval error.** Their hypothesis contains

   `max_{y<=N} max_{(a,q)=1}`.

   Therefore both `y=N-1` and the varying lower endpoint `y=floor(N-dK)` are controlled by the same modulus error majorant. Grouping `q=[b^2,d]` has multiplicity at most `tau_3(q)`, and the same Cauchy–Schwarz/divisor-moment argument as Huang–Li's `E_1(alpha)` gives the desired `O_A(N/log^A N)` bound, with only an extra constant factor from taking two endpoints.

## Fixable gap found

The candidate chooses

`B=(log N)^(A+C0)`

and suggests `C0=6` or larger. Then the moduli can be as large as

`alpha B^2 = N^theta (log N)^(2A+2C0)`,

which for `C0>4` exceeds the exact Huang–Li theorem hypothesis

`EH(N^theta (log N)^(2A+8))`.

Calling this enlargement “harmless” silently strengthens the assumed modulus range.

**Fix:** take

`B=(log N)^(A+4)`.

Then `alpha B^2=N^theta(log N)^(2A+8)` exactly matches Huang–Li's stated ordinary-EH range, while the large-`b`, noncoprime, and endpoint/floor tails above remain negligible. With this parameter correction, the Sections 1–4 wedge/error mechanism survives this audit under the original ordinary-EH hypothesis.

## Erratum/correction search

I checked the current Huang–Li arXiv record and source revisions v1 (2020) and v2 (2022), the Springer publication record, author material, and current papers citing/reusing the Huang–Li conditional framework. Both arXiv source revisions contain the correct triangular cutoff immediately before the exchanged-sum step, but both then display the rectangular equation (18) without the cutoff. The v2 revision says “typos corrected” but does not repair this step. I found no formal erratum/correction specifically addressing equation (18); this is a negative search result, not proof that none exists.

## Reproducibility

Full derivations, source lookups, failure notes, and parameter bookkeeping are in `outputs/G35/TRACE.md`. An independent finite sanity script using exact rational inequalities and arbitrary integer weights is in `outputs/G35/exact_wedge_sanity.py`; it passed 185 test cases. These numerics are only sanity checks and are not used as proof.
