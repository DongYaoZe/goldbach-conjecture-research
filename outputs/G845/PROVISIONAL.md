# G845 PROVISIONAL — strict-blind classical-BV bad-semiprime audit

Date: 2026-09-01
Strict-blind phase: completed before reading G805, Route397, or any derivative thereof.

## Provisional verdict

For fixed adversarial even `N`, write Runbo Li's physical `P_2` complement as `m=N-p`. On the genuine semiprime branch write uniquely `m=rq`, with primes `r<=q`. For `1<a<2`, define

`B_a(N) = #{ p prime : N-p=rq, r<=q primes, r>q^(a-1) }`.

Put `tau=(a-1)/a`. The bad inequality is exactly

`r>q^(a-1)  <=>  r>m^tau`.

Thus the common replacement `r>N^tau` is NOT pointwise valid when `m=N-p<N`. However the points below `N^tau` lie only in a logarithmic collar after a power-log short-complement deletion, and that collar is `o(C(N)N/log^2 N)` under the same positive upper-sieve estimate. So it does not change the leading coefficient.

The strict classical prime-preserving level-`1/2` upper-sieve envelope has leading coefficient

`c_BV(a)=8 * int_tau^(1/2) du/[u(1-u)] = 8 log(1/(a-1))`.

Consequently

`B_a(N) <= (c_BV(a)+o(1)) C(N) N/log^2 N`

at the classical level-`1/2` interface.

Numerically,

- `c_BV(1.768)=2.111724366675719`;
- `c_BV(1.770)=2.090918113075260`;
- `c_BV(1.900)=0.842884125262611`.

Against Runbo Li's published fixed-`N` lower constant `1.9728`, the classical coefficient crosses only at

`a_BV = 1 + exp(-1.9728/8) = 1.781453212308...`.

Therefore classical level-`1/2` BV alone does **not** prove the `1+1.768` target; it only reaches every fixed `a>a_BV` (up to the usual `o(1)` margin).

## 1. Physical one-count and the true bad condition

Runbo Li defines

`D_{1,2}(N)=#{p<=N: p prime, N-p=P_2}`,

where `P_2` has at most two prime factors counted with multiplicity. For a genuine semiprime complement `m=rq`, order the primes `r<=q`. Except for the harmless square case this is the unique least-prime orientation, and the square case is still counted once by the ordered convention.

The allowed `1+a` geometry is `r<=q^(a-1)`, so the bad part is `r>q^(a-1)`. Since `m=rq`,

`r>q^(a-1)`
`<=> r^(1/(a-1))>q`
`<=> r^(a/(a-1))>rq=m`
`<=> r>m^((a-1)/a)=m^tau`.

This equivalence is exact. In particular, `r>N^tau` is only a macroscopic approximation, not the physical condition.

## 2. Short-complement deletion and the sub-`N^tau` collar

Let `L=log N` and choose any fixed `A>5`. Split according to

`m=N-p < Y:=N/L^A`

or `m>=Y`.

The short-complement branch contains at most `Y` possible integers `m`, hence at most

`N/L^A = o(N/L^2)`

representations. This is a deterministic fixed-target bound; no averaging over `N` occurs.

On the retained branch `m>=Y`, exact badness gives

`r>m^tau >= N^tau L^(-A tau)`.

Also `r<=sqrt(m)<=sqrt(N)`. Therefore every retained bad representation lies in

`N^tau L^(-A tau) < r <= N^(1/2)`.

The part with `r<N^tau` is only the logarithmic collar

`N^tau L^(-A tau) < r < N^tau`.

Under any upper-sieve density whose dyadic `r` integrand is locally bounded at the fixed exponent `tau>0`, its normalized contribution is proportional to an exponent width

`O(log L/log N)=o(1)`.

Hence the collar is `o(C(N)N/L^2)`. It must be recorded, but it does not alter the leading coefficient.

## 3. Distribution-level ledger for the prime-preserving upper sieve

For a dyadic short-prime scale `r~N^u`, the long prime has natural length `q~N^(1-u)` on the macroscopic part. Preserve `q` as prime and sieve the reflected quantity

`p=N-rq`

with upper linear-sieve weights. If the available modulus level for the reflected-prime sieve is

`D=N^(theta(u)-o(1))`,

then the dimension-one upper linear-sieve main multiplier is, on the Runbo `C(N)` normalization,

`4/[theta(u) log N]`

against a base long-prime density `1/[(1-u)log N]`. Summing the short prime `r` uses

`sum_{r~N^u prime} 1/r ~ du/u`.

Thus the generic coefficient ledger is

`c_theta(a)=4 int_tau^(1/2) du/[theta(u) u(1-u)]`.

This formula is useful because it makes theorem interfaces explicit instead of hiding the modulus level in a numerical constant.

### Classical BV

Classical fixed-target Bombieri--Vinogradov supplies level

`theta(u)=1/2`

at the global Goldbach scale. Therefore

`c_BV(a)=8 int_tau^(1/2) du/[u(1-u)]`.

Since

`int du/[u(1-u)] = log(u/(1-u))`

and `tau/(1-tau)=a-1`,

`c_BV(a)=8 log(1/(a-1))`.

### Important non-classical comparison

The numerically attractive coefficient

`4 int_tau^(1/2) du/[u(1-u)^2]`
`=4(2-a-log(a-1))`

corresponds to `theta(u)=1-u`, i.e. effective modulus level all the way to the full long-prime length `N^(1-u)`. Since `1-u>1/2` throughout the open bad bulk `u<1/2`, this is **not** a consequence of classical BV. Any proof using this smaller coefficient must cite and verify a beyond-square-root/anatomy-dependent distribution theorem.

Likewise, applying only separate BV to each long-prime variable of length `N^(1-u)` gives the weaker level `theta(u)=(1-u)/2`, hence

`8 int_tau^(1/2) du/[u(1-u)^2]`,

which is not the strongest classical global envelope.

## 4. Numerical comparison with Runbo Li

Runbo Li's published 2026 theorem gives

`D_{1,2}(N) >= 1.9728 C(N)N/log^2 N`

for every sufficiently large even fixed `N`.

If `B_a(N) < D_{1,2}(N)`, at least one counted `P_2` representation is not bad. Such a representation is either prime (`P_1`) or a semiprime satisfying `r<=q^(a-1)`, so it is a Proposition `(1+a)` representation.

At the classical coefficient,

`8 log(1/(a-1)) < 1.9728`

is equivalent to

`a > 1+exp(-1.9728/8)`.

The threshold is

`a_BV=1.781453212308...`.

Thus the blind classical route cannot certify `a=1.768` or `a=1.77`; it does certify every fixed `a>a_BV` after choosing the asymptotic margin.

## 5. Status before unblinding

- Physical one-count definition of `B_a`: internally derived from Runbo's `D_{1,2}` definition.
- Exact equivalence `r>q^(a-1) <=> r>(rq)^tau`: proved_lemma.
- Short-complement deletion: proved_lemma.
- Necessity of retaining a logarithmic sub-`N^tau` bad collar: proved_lemma.
- Classical coefficient `8 log(1/(a-1))`: literature-dependent on the standard level-`1/2` prime-preserving upper linear sieve/BV interface; algebra and endpoint integration independently derived here.
- Smaller `4(2-a-log(a-1))` coefficient from classical BV: rejected as an interface mismatch; it requires effective level `theta(u)=1-u>1/2`.
- Goldbach conjecture: OPEN.
