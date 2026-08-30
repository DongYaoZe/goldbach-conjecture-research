# G33 RESULT — hostile audit of PARENT_ROUTE_005 Sections 1–4

## Verdict

**`repair_has_fixable_gap`**

The parent repair is **not valid exactly as Sections 1–4 are currently written**, because its suggested choice `B=(log N)^(A+C0)` with `C0>=6` makes the grouped moduli as large as `N^theta(log N)^(2A+2C0)`, which exceeds the `N^theta(log N)^(2A+8)` modulus range explicitly assumed in Huang–Li Theorem 1.1. Calling that enlargement “harmless” silently strengthens the ordinary-EH hypothesis.

However, this is fixable without strengthening Huang–Li: set exactly

`B=(log N)^(A+4)`.

With that choice, the wedge algebra, exact squarefree/progression expansion, large-`b` tail, noncoprime tail, endpoint discretization, and the two-endpoint ordinary-EH error all close at `O_A(N/(log N)^A)` (or better) for fixed `0<theta<1`. I found no counterexample to the repaired Sections 1–4 mechanism.

This result audits **only Sections 1–4 plus the tails explicitly requested in G33**. It does not certify the later wedge main-term/Euler-product/Abel-summation argument assigned to G34.

---

## Primary source checked

**[literature]** Jing-Jing Huang and Huixi Li, *On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture*, arXiv:2005.03811v2 [math.NT], revised 2022-08-28; published in *Combinatorial and Additive Number Theory IV*, Springer Proceedings in Mathematics & Statistics 347 (2021), pp. 323–346, DOI `10.1007/978-3-030-67996-5_17`.

Material source locations:

- Huang–Li eq. (12): definition of `S_2(alpha)`.
- Huang–Li eq. (18), Section 3.2: complementary-divisor rearrangement where the triangular cutoff is lost.
- Huang–Li definition of `EH(N^theta(log N)^C)`, Section 1: sum over moduli with `max_{y<=N}` and `max_(a,q)=1`.
- Huang–Li eqs. (14)–(16): squarefree expansion and the `E_1` grouping/Cauchy–Schwarz template.
- Huang–Li Theorem 1.1: ordinary-EH modulus range `N^theta(log N)^(2A+8)`.

The current arXiv record says v2 changed the title and corrected typos. Targeted searches on 2026-08-28 for the arXiv identifier, exact Springer DOI, title plus `erratum/correction`, and `equation (18)` found no dedicated erratum addressing the missing triangular cutoff. The current v2 and the author-hosted PDF both still display the same equation-(18) step.

---

## Claim 1 — Huang–Li equation (18) drops a necessary triangular condition

**Status: `[proved_lemma]`**

Let `m=N-n`. Huang–Li's exact high-divisor term is

`S_2(alpha)=sum_{n<N} Lambda(n) mu^2(m) sum_{d|m,d>alpha} mu(d)log(1/d)`.

Set `k=m/d`. Then

`d>alpha  <=>  k<m/alpha=(N-n)/alpha`.

Also, for every divisor `k|m`,

`mu^2(m)mu(m/k)=mu(m)mu(k)`.

Hence the exact complementary-divisor form is

`S_2(alpha)`
`=sum_{n<N} Lambda(n) sum_{k|N-n, k<(N-n)/alpha}`
`  mu(N-n)mu(k)log(k/(N-n))`.

Interchanging finite sums gives the **triangular** form

`S_2(alpha)`
`=sum_{k<(N-1)/alpha} mu(k)`
`  sum_{n<N-alpha*k, n==N (mod k)}`
`  Lambda(n)mu(N-n)log(k/(N-n))`.

Huang–Li eq. (18) keeps the outer `k<(N-1)/alpha` but replaces the inner condition by only `n<N`. Therefore eq. (18) is not an exact rearrangement of the preceding line.

No inference about the truth or falsity of Huang–Li's theorem is made from this proof defect alone.

---

## Claim 2 — exact wedge identity

**Status: `[proved_lemma]`**

Let

`K=(N-1)/alpha`

and let `Rect_2(alpha)` denote the rectangular expression printed as Huang–Li eq. (18). The discrepancy has

`N-alpha*k <= n < N`, `n==N (mod k)`.

Write `N-n=d*k`. Then `d` is a positive integer and the wedge condition is exactly `d<=alpha`. Conversely, if `k<K` and `d<=alpha`, then `dk<=alpha*k<N-1`, so `n=N-dk>1`; no hidden positivity endpoint remains.

Thus

`Rect_2(alpha)-S_2(alpha)`
`=sum_{k<K} sum_{d<=alpha}`
`  mu(k)mu(dk)log(1/d)Lambda(N-dk)`.

The exact identity

`mu(k)mu(dk)=mu(d)mu^2(dk)`

holds because both sides vanish when `dk` is nonsquarefree, while in the squarefree case `(d,k)=1` and multiplicativity applies. Therefore

`Rect_2(alpha)-S_2(alpha)`
`=sum_{d<=alpha} mu(d)log(1/d)`
`  sum_{k<K} mu^2(dk)Lambda(N-dk)`.

An independent exact-arithmetic Python sanity check in `outputs/G33/independent_wedge_check.py` tested 149 rational-`alpha` cases with arbitrary deterministic weights and confirmed this finite identity. That computation is evidence only; the derivation above is the proof.

---

## Claim 3 — exact squarefree/progression expansion and strict endpoints

**Status: `[proved_lemma]`**

Expand

`mu^2(dk)=sum_{b^2|dk}mu(b)`.

Since `dk=N-n`, the simultaneous divisibilities `d|N-n` and `b^2|N-n` are exactly

`n==N (mod q)`, where `q=[b^2,d]`.

The outer condition `k<K` is exactly `dk<dK`, hence `n>N-dK`. Thus

`W_alpha(N)`
`=sum_{d<=alpha} mu(d)log(1/d)`
`  sum_{b<sqrt(N)} mu(b)`
`  sum_{N-dK<n<N, n==N (mod [b^2,d])} Lambda(n)`.

The condition `b<sqrt(N)` is automatic from `b^2|dk=N-n<N`.

For exact integer endpoints put

`y1=N-1`, `y0=floor(N-dK)`.

Then the progression interval equals exactly

`psi(y1;q,N)-psi(y0;q,N)`.

Writing `E(y;q,N)=psi(y;q,N)-y/phi(q)`, this is

`L_d/phi(q)+E(y1;q,N)-E(y0;q,N)`,

where

`L_d=y1-y0`, and `dK-1 <= L_d <= dK`.

Therefore replacing `L_d` by the real length `dK` costs at most

`<< log N * sum_{d<=alpha}sum_{b<=B}1/phi([b^2,d])`
`<= alpha*B*log N`.

For `alpha=N^theta` and `B=(log N)^(A+4)`, this is

`o(N/(log N)^A)`

for every fixed `A` and `theta<1`. Thus strict/floor endpoints do not obstruct the repair, but they should be written explicitly rather than hidden in `N^-`/`(N-dK)^+` notation.

---

## Claim 4 — the `b>B` wedge tail is admissible with Huang–Li's original B

**Status: `[proved_lemma]`**

Take absolute values in the exact wedge interval. If the progression is nonempty then

`q=[b^2,d] | N-n`

for some `0<N-n<N`, hence `q<N`. Therefore

`sum_{n<N,n==N (mod q)}Lambda(n)`
`<= (N/q+1)log N`
`<< N log N/q`.

Since nonzero Möbius weights force squarefree `b,d`, put

`delta=(b,d)`, `b=delta*b1`, `d=delta*d1`.

Then

`q=delta^2*b1^2*d1`.

Dropping coprimality restrictions only enlarges the upper bound, so

`|W_{b>B}|`
`<< N(log N)^2`
`   sum_{delta*b1>B, delta^2*b1^2*d1<N}`
`   1/(delta^2*b1^2*d1)`
`<< N(log N)^3 sum_{t>B}tau(t)/t^2`
`<< N(log N)^3 log B/B`.

With

`B=(log N)^(A+4)`,

this is `o(N/(log N)^A)`.

Thus the wedge's shorter interval does not make the large-square-divisor tail worse than the corresponding Huang–Li `S_1` tail.

---

## Claim 5 — the `(bd,N)>1` wedge tail is admissible

**Status: `[proved_lemma]`**

Fix `(b,d)` and put `q=[b^2,d]`, `g=(q,N)>1`. If a progression term has `Lambda(n)!=0`, then `n=p^ell`. Every prime dividing `g` divides both `N` and `n`; hence every prime divisor of `g` must equal the same `p`.

Consequently:

- if `g` has two distinct prime divisors, this pair contributes nothing;
- otherwise all contributing prime-power terms are powers of the unique shared prime `p`.

For one such pair,

`sum_{p^ell<N}Lambda(p^ell)`
`<= floor(log N/log p)*log p`
`<= log N`.

There are at most `alpha B` pairs and `|log d|<=log N`, so

`W_{(bd,N)>1} << alpha B (log N)^2`.

For `alpha=N^theta`, `B=(log N)^(A+4)`, fixed `theta<1`,

`alpha B(log N)^2=o(N/(log N)^A)`.

A caution about Huang–Li's displayed proof: their page-11 line visibly overcounts over all `p|N` and then jumps directly to the same logarithmic bound. That particular displayed overcount does not by itself justify the claimed exponent. The bound is nevertheless recovered by the stronger support fact above: **for each fixed `(b,d)` there is at most one possible shared prime if a von-Mangoldt term contributes**.

---

## Claim 6 — Huang–Li's stated ordinary EH really controls both interval endpoints

**Status: `[proved_lemma]` conditional on Huang–Li's ordinary-EH hypothesis**

After removing `(bd,N)>1`, the modulus

`q=[b^2,d]`

is coprime to `N`, so the residue class `N mod q` is eligible in the EH maximum. Define

`M(q)=max_{y<=N}max_{(a,q)=1}`
`     |psi(y;q,a)-y/phi(q)|`.

The exact interval error contains two endpoints, each bounded by `M(q)`. The number of squarefree pairs `(b,d)` with `[b^2,d]=q` is at most `tau_3(q)`. Hence

`|E_W| <= 2 log N * sum_{q<=alpha B^2}tau_3(q)M(q)`.

For the relevant range `q<N` the trivial bound is

`M(q)<<N log N/q`.

Therefore Cauchy–Schwarz gives

`sum tau_3(q)M(q)`
`<< (N log N)^(1/2)`
`   (sum tau_3(q)^2/q)^(1/2)`
`   (sum M(q))^(1/2)`.

Using the same standard divisor-sum estimate as Huang–Li,

`sum_{q<=Q}tau_3(q)^2/q << (log Q)^9`.

Including the outside `log N`, the pre-EH logarithmic loss is exactly

`(log N)^(3/2+9/2)=(log N)^6`.

Huang–Li define `EH(N^theta(log N)^C)` with the discrepancy estimate holding for **any requested power saving** and, crucially, with `max_{y<=N}`. Thus, within the allowed modulus range, instantiate their EH saving with exponent `2A+12`:

`sum_{q<=Q}M(q)<<N/(log N)^(2A+12)`.

It follows that

`E_W<<N/(log N)^A`.

So the second, varying lower endpoint `y0=floor(N-dK)` is genuinely covered by Huang–Li's **full ordinary EH**; it costs only a constant factor. No short-interval EH or Möbius-twisted input is needed for this wedge error.

---

## Claim 7 — Parent Sections 3–4 contain a modulus-range mismatch

**Status: `[refuted]` as written; fix described below**

The parent text proposes

`B=(log N)^(A+C0)`

with `C0` “e.g. 6 or larger”. Then

`q<=alpha B^2=N^theta(log N)^(2A+2C0)`.

For `C0>=6`, this reaches at least

`N^theta(log N)^(2A+12)`.

But Huang–Li Theorem 1.1 assumes the ordinary-EH statement only through the modulus range

`N^theta(log N)^(2A+8)`.

The fact that the EH statement permits *arbitrary error power saving* does **not** permit enlarging the modulus cutoff. These are different parameters.

Therefore the parent phrase “after harmlessly enlarging their logarithmic parameter” is invalid if the goal is a repair under Huang–Li's **same stated hypothesis**.

### Fix

Take

`B=(log N)^(A+4)`.

Then

`alpha B^2=N^theta(log N)^(2A+8)`,

exactly the Huang–Li range. Claims 3–6 above remain valid with this `B`, including all required tail savings. Hence this is a genuine fix, not a new assumption.

---

## Erratum / update search

**Status: `[literature]` search result, not a proof claim**

As of 2026-08-28:

- arXiv:2005.03811 is at v2, dated 2022-08-28;
- the arXiv comments say “title changed, typos corrected”;
- current v2 still moves from `k<(N-n)/alpha` to rectangular eq. (18) without `n<N-alpha k`;
- the author-hosted PDF also shows the same printed eq. (18) step;
- targeted web searches found no dedicated erratum/correction discussing this issue.

Absence of a found erratum is not evidence that no private or unindexed correction exists.

---

## Final claim-status table

| Item | Status | Hostile conclusion |
|---|---|---|
| Huang–Li eq. (18) exactness | `[refuted]` | The triangular cutoff is genuinely dropped. |
| Parent wedge identity W0/W1 | `[proved_lemma]` | Exact, including strict outer bound. |
| Squarefree/lcm interval form | `[proved_lemma]` | Exact after explicit floor conventions. |
| Endpoint/floor correction | `[proved_lemma]` | `o_A(N/log^A N)` with `B=log^(A+4) N`. |
| `b>B` wedge tail | `[proved_lemma]` | `<<N(log N)^3 log B/B`, admissible. |
| `(bd,N)>1` tail | `[proved_lemma]` | `<<alpha B(log N)^2`, using one-shared-prime support. |
| Two-endpoint EH error | `[conditional]` | Controlled by Huang–Li's stated full ordinary EH because it has `max_y`. |
| Parent `C0>=6` under same EH range | `[refuted]` | Silently exceeds the stated modulus range. |
| Fix `C0=4` / `B=log^(A+4)N` | `[proved_lemma]` | Restores exact stated range and preserves all Section 1–4 error bounds. |
| Sections 5–8 main-term repair | `[open]` in G33 | Not audited here; assigned separately. |

## Final verdict

**`repair_has_fixable_gap`**.

The core wedge repair survives the adversarial audit of Sections 1–4. The parent text must, however, (i) replace its `C0>=6` suggestion by the original Huang–Li `C0=4`, and (ii) make the strict endpoint/floor bookkeeping explicit. With those corrections, the ordinary-EH `max_y` hypothesis does control the two-endpoint interval error, and the requested `b>B` and noncoprime tails are admissible without strengthening Huang–Li's assumptions.
