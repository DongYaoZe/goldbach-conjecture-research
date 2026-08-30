# G473 RESULT — one-factor complete-Kloosterman bridge for weighted Type III

Date: 2026-08-30
Durable child: `goldbach-g473-260830`
Logical session: `s_f06f6dc46e380caf0b97d1e6`

## Verdict

**Negative interface/normalization certificate for the tested one-factor completion architecture. No post-9/16 interval is certified. Goldbach remains OPEN.**

There is a clean, legal completion which preserves two physical Type-III factors and converts only the third factor to complete Kloosterman sums. The completion zero frequency is harmless. The nonzero-frequency packet, however, has a stronger built-in full Kloosterman-transform L2 baseline than the Weil-style baselines used by the current 2025–26 bilinear complete-Kloosterman theorems. After paying the exact completion/family normalization, the theorem saving needed at the hostile top increases from the Route200 target `T^(-1/14-eps)` to

```text
q^(-1/12-eps) = T^(-3/14-eps).
```

The currently audited Milićević–Qin–Wu, Pascadi, and Blomer–Pascadi theorems do not supply that bridge on the actual coefficient geometry. This does **not** rule out a new theorem that keeps the signed q-average and h-average jointly with the reciprocal-image coefficient array.

---

## 1. Exact packet and scale

Use the hostile-certified Route200 / G451 balanced weighted Type-III cell

```text
Q = N^(1/2),
P = N^beta,
9/16 < beta < 7/12,
T = P^(1/3),
q ~ Q,
d ~ T, ell ~ T, k ~ T.
```

On one fixed material-frequency / numerator-descent layer the packet is

```text
T_q(K)
 = sum_{d~T} sum_{ell~T} sum_{k~T}
     mu(d) Lambda(ell) c(k)
     e_q(K * inv(d ell k)),
```

where q is primitive squarefree, K is primitive modulo q on the layer, and `c(k)` is bounded with the inherited smooth localization. Every binary grouping is `T x T^2`, so collapsing a factor before exploiting genuine three-factor structure returns the Route188 bilinear wall.

Write

```text
T = q^theta,
theta = 2 beta / 3.
```

Then throughout the target strip

```text
3/8 < theta < 7/18 < 1/2.
```

At the hostile top `beta=7/12`,

```text
theta = 7/18,
q = T^(18/7).
```

---

## 2. One legal completion that preserves two physical factors

Complete only the smooth `k`-variable. For

```text
A = K * inv(d ell) (mod q),
```

Poisson/completion gives, up to the harmless Fourier sign convention,

```text
sum_k W(k/T) e_q(A * inv(k))
 = (T/q) sum_h W_hat(h T/q) S(h,A;q).
```

Hence

```text
T_q(K)
 = (T/q) sum_h eta_h
     sum_{d~T,ell~T} mu(d)Lambda(ell)
       S(h, K*inv(d ell); q),
```

with material dual length

```text
H ~ q/T = q^(1-theta).
```

This is the requested architecture: `d` and `ell` remain physical; only `k` has been converted into complete Kloosterman sums.

At the hostile top,

```text
H = q^(11/18) = T^(11/7).
```

Thus the new dual family is longer than `sqrt(q)`.

---

## 3. The completion zero frequency is harmless

For squarefree q and primitive A,

```text
S(0,A;q) = c_q(A) = mu(q).
```

Therefore the h=0 contribution has absolute size per q

```text
(T/q) * T^2 = T^3/q.
```

Restoring `q~Q` gives

```text
Q * T^3/Q = T^3 = P = N^beta.
```

Since `beta<1`, this is fixed-power negligible compared with N. No signed q cancellation is needed for the completion principal term.

**Classification:** proved elementary component estimate.

---

## 4. Exact q-dependent reciprocal-image array

Collapse the two untouched physical variables only after retaining their arithmetic coefficient:

```text
r = d ell,
alpha_r = sum_{d ell=r} mu(d) Lambda(ell) [smooth weights].
```

Divisor bounds give

```text
||alpha||_2 <= T^(1+o(1)).
```

The support has length

```text
R = T^2 = q^(2 theta) < q,
```

so `r -> inv(r) mod q` is injective on the relevant reduced support.

Define the q-dependent sparse coefficient array on the full residue interval `[1,q]` by

```text
gamma_n^(q) = alpha_r  if n == inv(r) (mod q),
              0        otherwise.
```

Then exactly

```text
||gamma^(q)||_2 = ||alpha||_2 <= T^(1+o(1)).
```

This point matters. The array is q-dependent and additively spread over the full residue interval, but a fixed-q theorem that permits an arbitrary coefficient sequence on an interval of length q may legally receive this sparse array while retaining its actual L2 norm. Thus the obstruction is **not merely “the coefficient array is illegal.”** The correct hostile comparison is with the sharper complete-transform baseline below.

---

## 5. Full Kloosterman-transform L2 baseline

For fixed q, the unnormalized matrix

```text
K_q(h,n) = S(h,n;q)
```

factors through Fourier transform, inversion on units, and Fourier transform. Consequently

```text
||K_q||_(2->2) <= q.
```

Also

```text
||eta||_2 <= H^(1/2) N^o(1).
```

Using the sparse reciprocal-image array therefore gives, for each q,

```text
|T_q(K)|
 <= (T/q) * q * T * H^(1/2) * N^o(1)
 = T^2 H^(1/2) N^o(1).
```

Restoring the full q-family absolutely yields

```text
sum_{q~Q} |T_q(K)|
 <= Q T^2 H^(1/2) N^o(1)
 = N^(3/4 + beta/2 + o(1)).
```

This is supercritical for every `beta>1/2`.

Therefore a fixed-q complete-Kloosterman black box after this completion must gain at least

```text
q^(-sigma),
sigma > beta - 1/2.
```

In T-units this is

```text
delta_complete > 3/2 - 3/(4 beta).
```

The endpoint limits are

```text
beta -> 9/16:  need q^(-1/16) = T^(-1/6),
beta -> 7/12:  need q^(-1/12) = T^(-3/14).
```

At the hostile top the bare operator/q-family scale is exactly

```text
N^(25/24),
```

so an `N^(-1/24)` improvement is required.

This is a substantially stronger demand than the pre-completion Route200 target `T^(-1/14-eps)`.

**Classification:** proved normalization/no-free-lunch lemma for this completion architecture.

---

## 6. Milićević–Qin–Wu 2025: literal length failure

Primary source audited: D. Milićević, X. Qin, X. Wu, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550v1 (2025), Theorem 1.1.

Its arbitrary-modulus bilinear theorem has coefficient intervals of lengths M,N satisfying, among other conditions,

```text
M^(7/5) N < q^(3/2),
M N <= q^(5/4).
```

For the actual full reciprocal-image array and the h-family one must take, after orientation,

```text
M = q,
N = H = q^(1-theta).
```

Then

```text
M N = q^(2-theta) > q^(5/4)
```

throughout `theta<7/18`. Thus the theorem is literally unavailable before its quantitative saving is even tested.

Even if one unrealistically replaced the inverse-image support by the physical length `R=T^2`, at the hostile top

```text
R = q^(7/9),
H = q^(11/18),
R H = q^(25/18) > q^(5/4),
```

so the product-length hypothesis still fails.

**Verdict:** no G473 bridge from MQW Theorem 1.1.

---

## 7. Blomer–Pascadi 2026: legal full array, but no saving

Primary source audited: V. Blomer, A. Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1 (2026), local primary TeX SHA-256

```text
77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400
```

Their balanced theorem gives the striking square-root saving

```text
q^(-1/32+o(1)).
```

At the hostile top this equals

```text
T^(-9/112+o(1)).
```

Since `9/112 > 1/14`, this headline saving is numerically larger than the **old Route200** hostile deficit. This is why the paper is genuinely relevant.

However the post-completion problem is not a square-root balanced pair. For the actual full sparse inverse array, their general theorem may legally take

```text
M = q,
N = H.
```

But its displayed saving factor contains

```text
(M^(1/15)+N^(1/15))/q^(1/15),
```

whose M=q contribution is exactly 1. Hence the literal general theorem supplies no power saving over the full Kloosterman-transform scale.

Could one chop the full inverse array and h-array into square-root blocks and use the headline `q^(-1/32)` estimate? Restoring the blocks by Cauchy costs at least the h-block factor

```text
q^((1-theta)/2).
```

Thus the net exponent contains

```text
(1-theta)/2 - 1/32 > 0
```

throughout the strip. The headline gain is lost in family restoration.

Finally, even if one granted a hypothetical uniform `q^(-1/32)` gain directly against the stronger operator baseline, at the hostile top

```text
q^(-1/32) = T^(-9/112)
```

is still smaller than the post-completion requirement

```text
T^(-3/14).
```

**Verdict:** relevant strength, wrong post-completion geometry/normalization; no certified interval.

---

## 8. Pascadi 2026: the key normalization correction

Primary source audited: A. Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, arXiv:2511.08445v2 (2026), especially Theorems 1.1, 1.2, 7.1, 7.8 and the modulus-average corollary.

A first-pass objection based only on “q-dependent sparse array” would be too strong. Theorem 7.8 accepts arbitrary coefficient arrays on intervals as long as their L2 norms are used. Thus one may legally place the reciprocal-image array on the entire `[1,q]` interval and retain

```text
||gamma^(q)||_2 <= T^(1+o(1)).
```

The obstruction is instead the theorem's baseline.

For its general arbitrary-coefficient form, the natural prefactor is of Weil type

```text
||alpha|| ||beta|| sqrt(M N q).
```

With `M=q`, `N=H`, this is

```text
||alpha|| ||beta|| q sqrt(H),
```

whereas the exact full Kloosterman-transform L2 baseline is already

```text
||alpha|| ||beta|| q.
```

Optimizing the displayed Theorem 7.8 terms over its permitted parameter range does not recover the extra `sqrt(H)` normalization. The exact rational checker verifies this throughout all 3999 sampled interior beta cells.

The bounded-coefficient variant is also insufficient after the same normalization comparison.

The attractive factorable-modulus Theorem 7.1/1.2 can save as much as `q^(-1/12)` at square-root balanced lengths for favorable comparable semiprime moduli. But the actual G473 geometry is not square-root balanced. Even under the overly favorable fiction that the T and H inverse supports were direct intervals, the hostile `T x H` specialization gives only

```text
q^(-5/108+o(1)),
```

which is smaller than the required `q^(-1/12)` after completion.

Chopping to square-root blocks and using the favorable `q^(-1/12)` also loses on restoration because

```text
(1-theta)/2 - 1/12 > 0.
```

**Verdict:** Theorem 7.8 is coefficient-interface legal, but its normalization does not beat the stronger full-transform baseline; the favorable factorable-modulus headline is the wrong length geometry.

---

## 9. Current modulus-average results do not close the signed q-family

The one-factor completion preserves the original signed q coefficient algebraically. A genuinely useful next theorem could exploit this sign before taking modulus-by-modulus absolute values.

The current modulus-average interfaces audited here do not do exactly that job:

1. Pascadi's modulus-average corollary allows modulus-dependent arrays only under pointwise domination by fixed arrays on fixed additive intervals and averages over a modulus family with a fixed divisor. For unrestricted squarefree q, taking fixed divisor 1 loses the favorable factorization parameter; a nontrivial fixed divisor treats only a restricted subfamily. The reciprocal image `inv(r) mod q` also moves with q.
2. Blomer–Risager–Shparlinski's 2025 modulus-average triple Kloosterman framework keeps fixed integer Kloosterman arguments while the modulus varies. Here the second argument is `K*inv(r) mod q`, so it varies with q in exactly the difficult way.

Thus there is no currently matched black-box theorem for the full object

```text
sum_q mu(q) [ (T/q) sum_h eta_h sum_r alpha_r S(h,K*inv(r);q) ].
```

This remaining possibility is **open**, not refuted.

---

## 10. Nonprimitive h layers

For `g=(h,q)>1`, standard CRT/gcd decomposition descends the Kloosterman modulus to a divisor of q. Since q is squarefree there are only `q^o(1)` exact divisor layers.

No claim that these layers are individually hard is needed for G473. The primitive h-sector `(h,q)=1` already exhibits the full-array / operator-normalization obstruction to the tested black-box completion scheme. Therefore the present negative certificate does not rely on estimating every gcd layer sharply.

---

## 11. Exact checker

`outputs/G473/checker.py` uses exact rational arithmetic. It verifies 3999 interior beta cells and the exact endpoint limits for:

- `T=q^(2 beta/3)`, `H=q/T`, `R=T^2`;
- the full-transform q-family baseline `N^(3/4+beta/2)`;
- the required post-completion q- and T-savings;
- MQW's product-length failure;
- the no-saving term in the Blomer–Pascadi full-array theorem;
- the Pascadi 7.8 normalization comparison;
- failure of square-root block restoration to preserve the `q^(-1/32)` or favorable `q^(-1/12)` headline gains;
- hostile-top conversions.

Its final output is

```text
beta-grid cells: 3999
hostile geometry: q=T^(18/7), H=q^(11/18)=T^(11/7)
operator q-sum baseline: N^(25/24)
required post-completion saving: q^(-1/12) = T^(-3/14)
BP square-root headline: q^(-1/32) = T^(-9/112)
Pascadi favorable-semiprime T x H theorem factor: q^(-5/108)
ALL ASSERTIONS PASSED
```

These computations verify algebra/exponent bookkeeping only; they are not evidence for Goldbach itself.

---

## 12. Final classification

| Statement | G473 verdict |
|---|---|
| complete only k while keeping d,ell physical | **proved exact legal transformation** |
| new h=0 Kloosterman frequency | **power-saving absolutely** |
| reciprocal-image array is necessarily theorem-illegal | **NO; too strong** |
| full-array sparse L2 norm remains T^(1+o(1)) | **YES** |
| exact full Kloosterman-transform operator baseline | **q in L2; proved** |
| q-restored completion baseline | **N^(3/4+beta/2+o(1))** |
| hostile post-completion saving required | **q^(-1/12-eps)=T^(-3/14-eps)** |
| MQW 2025 Theorem 1.1 closes it | **NO; literal length hypotheses fail** |
| Blomer–Pascadi q^(-1/32) closes it | **NO after actual completion/restoration** |
| Pascadi 7.8 accepts the sparse full array | **YES, coefficient-interface legal** |
| Pascadi 7.8 beats the full-transform L2 baseline | **NO** |
| favorable Pascadi comparable-semiprime theorem closes hostile T x H geometry | **NO; only q^(-5/108) in that optimistic specialization** |
| known modulus-average theorem handles signed q and moving inv(r) argument together | **NO literal match found** |
| a new signed q x h reciprocal-image theorem could still work | **OPEN** |
| any post-9/16 beta interval certified by G473 | **NO** |
| Goldbach conjecture | **OPEN** |

The reusable output of G473 is the sharpened theorem target: after this specific legal one-factor completion, a successful black box must beat the **full Kloosterman-transform operator baseline**, not merely Weil, and at the hostile top it must recover at least `q^(-1/12-eps)=T^(-3/14-eps)` or exploit the signed q x h structure before positive modulus-by-modulus norms.

**Goldbach remains OPEN.**
