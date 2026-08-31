# G534 RESULT — the h-Poisson incidence can be compressed and its low-product boxes deleted, but every unsigned one-variable switch saturates before the missing H gain

Date: 2026-08-31
Durable child: `goldbach-g534-260831`

## Verdict

**Partial structural progress / sharper negative certificate. No H-scale cancellation theorem, no primitive M2 deletion, and Goldbach remains OPEN.**

Starting from the hostile-certified G493/G515 primitive balanced M2 face

\[
\frac47<\beta<\frac7{12},\qquad
Q=N^{1/2},\qquad
P=N^{\beta/2},\qquad
H=N^{\beta-1/2},\qquad
L=\frac QP=\frac PH,
\]
with
\[
P^2=QH,\qquad P=HL,\qquad Q=PL,
\]
G493/G515 reduce the live nonresonant energy to

\[
\mathfrak E_{F\ne0}
\sim
\sum_{p,q\asymp P}^{\rm prime}
\sum_{0<|r|,|k|\ll L}
\sum_{d\asymp Q}
\mu(d)\mu(d+qr)
H\widehat W(Hk/p)
1_{p\mid F},
\]
where
\[
\boxed{F=Nr-kd(d+qr)\ne0.}
\tag{534.1}
\]
The absolute divisor-switching estimate is
\[
\boxed{\mathfrak E_{F\ne0}\ll P Q H L^2N^{o(1)},}
\tag{534.2}
\]
and the exact outer-Cauchy ledger misses the physical target by `sqrt(H)`. A sufficient successor theorem is
\[
\boxed{\mathfrak E_{F\ne0}\ll P Q L^2N^{-\eta}}
\tag{534.3}
\]
for some fixed `eta>0` on a compact M2 strip, i.e. an additional `H N^eta` energy gain over (534.2).

G534 does not prove (534.3). It does, however, isolate the genuinely live subgeometry and prove that several seemingly different attacks cannot provide the missing factor by unsigned counting alone.

---

## 1. New easy-region deletion: only the high-high `(r,k)` corner survives

Split the short variables dyadically,
\[
|r|\asymp R,\qquad |k|\asymp K,\qquad R,K\le L N^{o(1)}.
\]
The same nonresonant `p|F` divisor switch gives the local absolute bound
\[
\boxed{
\mathfrak E(R,K)\ll P Q H R K N^{o(1)}.
}
\tag{534.4}
\]
Therefore, for any fixed `eta>0`, every box satisfying
\[
\boxed{RK\le \frac{L^2}{H N^{\eta}}}
\tag{534.5}
\]
already obeys the required global scale
\[
\mathfrak E(R,K)\ll P Q L^2N^{-\eta+o(1)}.
\]
Thus the new theorem is needed only for boxes with
\[
\boxed{RK\gtrsim L^2/H}
\tag{534.6}
\]
at fixed-power scale. In particular, because the other variable is at most `L`, any genuinely live box must have individually
\[
R,K\gtrsim L/H
\]
up to the chosen strict margin.

This is a real reduction: the full square `R,K<=L` is not the obstruction. The live part is its high-high corner above the hyperbola `RK=L^2/H`.

**Status:** proved lemma.

---

## 2. Exact `u=qk, v=qr` compression: a shifted-Möbius / double-prime-projector coordinate

Set
\[
\boxed{u=qk,\qquad v=qr.}
\tag{534.7}
\]
Then multiplying (534.1) by the unit `q mod p` gives the exact equivalent incidence
\[
\boxed{
p\mid Nv-u d(d+v),
}
\tag{534.8}
\]
and the signed coefficient becomes the genuine shift
\[
\boxed{\mu(d)\mu(d+v).}
\tag{534.9}
\]

This removes `q` from both the polynomial in `d` and the Möbius shift. What remains of `q` is an arithmetic projector on `(u,v)`:
\[
q\mid u,\qquad q\mid v,\qquad q\asymp P,
\tag{534.10}
\]
with `k=u/q`, `r=v/q` in their prescribed short ranges.

On every strict compact M2 strip this `q` is unique for large `N`. Indeed
\[
|u|,|v|\ll qL N^{o(1)}\ll QN^{o(1)},
\]
whereas
\[
\frac{P^2}{Q}=H=N^{\beta-1/2}.
\]
After fixing the harmless Fourier-tail exponent smaller than the strict M2 margin, `|u|,|v|<P^2`. If two distinct primes `q_1,q_2\asymp P` both divided a nonzero `u` and `v`, then `q_1q_2\mid\gcd(u,v)` would force `|u|,|v|\ge P^2`, impossible. Hence the physical `q` can be reconstructed as the unique large common prime divisor of `(u,v)`.

So the nonresonant problem admits the exact parent-safe reformulation:

> a shifted two-Möbius correlation in `d,d+v`, weighted simultaneously by (i) a unique `P`-sized common-prime projector on `(u,v)`, and (ii) a second `P`-sized prime-divisor condition `p | Nv-u d(d+v)`, together with the inherited Fourier-shaped weight `H What(Hu/(q p))`.

This is cleaner than the raw `(q,r,k)` coordinate, but it gives no free power saving. The ambient `(u,v)` box has size `Q^2`, while imposing one common prime `q~P` has natural power density `1/P`, giving `Q^2/P=P L^2`, exactly the original `(q,r,k)` family size. The common-prime projector is therefore a compression, not the missing `H` cancellation.

**Status:** exact proved coordinate / no closure.

---

## 3. Exhaustive one-variable divisor-switch ledger

The task explicitly requested switching in a different variable. On the primitive nonzero unit support, every such unsigned switch can be compared exactly.

### 3.1 Switch in `p` — G493

Fix `(q,d,r,k)`. Since `F\ne0` is polynomially bounded, it has only `N^{o(1)}` prime divisors `p~P`. This gives
\[
H\cdot P_q\cdot Q_d\cdot L_r\cdot L_k
=\boxed{P Q H L^2}.
\tag{534.11}
\]

### 3.2 Switch in `q` — exactly the same power scale

Rewrite the incidence modulo `p` as
\[
r(N-kdq)\equiv kd^2\pmod p.
\tag{534.12}
\]
For fixed `(p,d,r,k)`, the coefficient `kdr` is a unit on the nonzero primitive packet, so `q` occupies one residue class modulo `p`. Since `q~P` and `p~P`, there are only `O(1)` integer candidates in the dyadic prime interval. The family count is
\[
H\cdot P_p\cdot Q_d\cdot L_r\cdot L_k
=\boxed{P Q H L^2}.
\tag{534.13}
\]
Thus switching `q` cannot be stacked on top of switching `p`; it is the same congruence organized in another direction.

### 3.3 Switch in `d` — quadratic roots plus `Q/P=L` lifts, again the same scale

For fixed `(p,q,r,k)`,
\[
k d^2+kqr\,d-Nr\equiv0\pmod p.
\tag{534.14}
\]
There are at most two residue roots modulo `p`. Each root has `O(Q/P)=O(L)` lifts in `d\asymp Q`. Hence
\[
H\cdot P_pP_q\cdot L_rL_k\cdot L_{d\text{-lifts}}
=H P^2L^3
=\boxed{P Q H L^2}.
\tag{534.15}
\]
The quadratic discriminant can at most remove a constant-density set of primes without using further signs; it cannot yield a fixed factor `H`.

### 3.4 Switch in `r` or `k` — worse by exactly `H`

For fixed `(p,q,d,k)`, (534.12) has at most one `r mod p`. The coefficient `N-kdq` cannot vanish on an actual solution, because then the congruence would force `kd^2=0 mod p`, impossible on the unit support. Since `|r|<p`, there is at most one physical `r`. Thus
\[
H\cdot P_pP_q\cdot Q_d\cdot L_k
=H P^2QL.
\]
Relative to (534.11), this is larger by
\[
\frac{P}{L}=\boxed H.
\tag{534.16}
\]
The same calculation holds when solving uniquely for `k mod p`.

### Consequence

At the pure absolute-counting level,
\[
\boxed{
\text{switch }p,\ q,\text{ or quadratic }d\text{ all saturate }P Q H L^2;
\quad r\text{ or }k\text{ are }H\text{ worse.}
}
\tag{534.17}
\]
So the missing `H` cannot come from a second one-variable divisor switch. It must come from a genuinely joint signed estimate.

**Status:** proved no-free-lunch ledger.

---

## 4. Quotient switching produces a striking factorization, but loses a whole `Q`

Write the nonzero quotient
\[
F=pt.
\tag{534.18}
\]
With `e=d+qr`, multiplying by `q` and eliminating `r=(e-d)/q` gives the exact factorization
\[
\boxed{
(N-kqd)(N+kqe)=N^2+k p q^2 t.
}
\tag{534.19}
\]
This looks attractive because, for fixed `(p,q,k,t)`, the left side is a factor pair and therefore has only `N^{o(1)}` possibilities.

But the quotient has length
\[
|t|\ll \frac{NL}{P}N^{o(1)}
=\boxed{\frac NH N^{o(1)}}
=Q L^2N^{o(1)}.
\tag{534.20}
\]
Counting `(p,q,k,t)` and the h-Poisson amplitude gives
\[
H\cdot P^2\cdot L\cdot (N/H)
=P^2LN,
\]
which is larger than (534.2) by
\[
\boxed Q.
\tag{534.21}
\]
Hence quotient/factor-pair switching is an exact structural identity but is quantitatively much worse than G493's prime-divisor switch.

**Status:** proved identity / negative quantitative attachment.

---

## 5. Additive and bilinear incidence attacks: zero mode harmless, generic nonzero bound too weak

Detect (534.1) additively:
\[
1_{kD\equiv Nr(p)}
=\frac1p\sum_{a\bmod p}e_p\!\big(a(kD-Nr)\big),
\qquad D=d(d+qr).
\tag{534.22}
\]

### 5.1 The additive zero mode is not a hidden main term

On a separated nonzero material packet the `k` weight is
\[
H\widehat W(Hk/p).
\]
For `a=0`, Poisson gives
\[
\frac Hp\sum_k\widehat W(Hk/p)
=\sum_{n\in\mathbb Z}W(np/H)
=\sum_n W(nL).
\tag{534.23}
\]
For a compact dyadic packet supported away from zero, this is exactly zero for all sufficiently large `L`; for an equivalent Schwartz packet it is arbitrary-power small. Thus the additive principal/zero frequency is harmless and must not be confused with the obstruction.

### 5.2 Nonzero additive modes return the old coordinate

For `a\ne0`, Poisson in `k` is exactly the Fourier reversal already isolated in G516: it reconstructs the original G475 reciprocal `h` packet. Therefore one cannot count an additive-incidence transform and a G493 h-Poisson gain as independent savings.

### 5.3 Even the optimistic generic `(r,k)` bilinear saving is smaller than `H`

For fixed `(p,q,d,a)` the nonzero-frequency phase is bilinear in `(r,k)`:
\[
e_p\!\big(aqdrk+ad^2k-aNr\big).
\tag{534.24}
\]
The standard arbitrary-coefficient bilinear orthogonality benchmark is
\[
\ll L\sqrt P
\]
against the trivial `L^2`, a saving of only
\[
\frac{L}{\sqrt P}.
\tag{534.25}
\]
Write
\[
H=P^\theta,\qquad L=P^\ell,
\qquad \theta=2-1/\beta,\quad \ell=1/\beta-1=1-\theta.
\]
On the strict M2 strip
\[
\frac14<\theta<\frac27.
\]
Then
\[
\frac{L}{\sqrt P}=P^{1/2-\theta}
\quad\text{while}\quad
H=P^\theta,
\]
and
\[
\boxed{\theta-(1/2-\theta)=2\theta-1/2>0.}
\tag{534.26}
\]
So even before paying the nonzero-frequency restoration, the generic bilinear gain is strictly smaller than the required `H` throughout every strict M2 cell. Equality is approached only at the excluded endpoint `beta=4/7`.

**Status:** zero-mode lemma + exact reversal + proved exponent no-go for generic bilinear orthogonality.

---

## 6. Current theorem audit

### Shifted / binary multiplicative correlations

Tao--Teravainen, *Quantitative correlations and some problems on prime factors of consecutive integers* (arXiv:2512.01739, v2 2026), explicitly advertises a general two-point multiplicative-correlation estimate with only a **small power of logarithm** saving. That is substantial progress for binary correlations but still far below the fixed power
\[
H=N^{\beta-1/2}
\]
required here, and G534 additionally retains the varying prime-divisor weight (534.8) and the unique common-prime projector (534.10).

Helfgott--Radziwill's divisibility-expansion theorem gives strong spectral control for a graph defined by divisibility by primes, but its prime range satisfies a subpower condition of the form
\[
\log H_{\rm prime}\le (\log X)^{1/2-\epsilon}.
\]
Here the divisor primes are `p,q~P=N^{beta/2}`, a fixed power of the ambient scale, so that hypothesis is decisively violated. The later Pilatte-type improvements discussed in the same line of work yield logarithmic-power correlation savings, not the required fixed `H` factor at this fixed-power prime scale.

Banks--Shparlinski, *Multiple sums with the Möbius function* (QJM 77 (2026)), remains relevant but explicitly leaves the corresponding binary analogues out of reach; the `u,v` compression has made clear that G534 still contains a genuine binary shifted Möbius core.

### Kloosterman / spectral incidence

Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums* (GAFA, published 21 Aug 2026), proves genuine power savings for bilinear Kloosterman sums, including `c^{-1/12}` in favorable balanced composite-modulus cases. But G516 proves that manufacturing the relevant complete Kloosterman object by additive detection reverses the useful h-Poisson coordinate, and G473 already audited Pascadi's theorem against the inherited post-completion normalization: the theorem does not recover the missing `sqrt(H)` in this geometry.

Blomer--Pascadi's 2026 prime/fixed-modulus bilinear Kloosterman theorem is similarly a theorem after completion, not a theorem for the sparse divisor incidence with both Möbius signs retained.

The January 2026 preprint of Dong--Robles--Zeindler on bilinear Kloosterman fractions cannot be used as a new stronger input: its current arXiv metadata records a missed `L^2` factor and states that the claimed improved bound does not follow.

### Literature verdict

No current theorem found in the requested classes gives a fixed-power `H N^eta` gain for the exact signed incidence. The new 2025--2026 binary-correlation technology narrows the conceptual gap to logarithmic powers; the Kloosterman advances are quantitatively strong but attach only after a transform that loses the sparse-divisor/signed coordinate.

---

## 7. Exact surviving theorem target after G534

G534 shrinks G493's target to the high-high dyadic region (534.6). A clean successor statement is:

For every compact
\[
4/7<\beta<7/12
\]
and every live dyadic pair `R,K` satisfying
\[
R,K\le L N^{o(1)},\qquad RK\gtrsim L^2/H,
\]
prove, for the exact inherited smooth weights,
\[
\boxed{
\sum_{p,q\sim P}^{\rm prime}
\sum_{|r|\sim R,|k|\sim K}
\sum_{d\asymp Q}
\mu(d)\mu(d+qr)
H\widehat W(Hk/p)
1_{\substack{p\mid Nr-kd(d+qr)\\F\ne0}}
\ll P Q L^2N^{-\eta}.
}
\tag{534.27}
\]
Equivalently, in the new compressed coordinate, prove the same fixed-power cancellation for
\[
\mu(d)\mu(d+v)
1_{p\mid Nv-u d(d+v)}
\]
restricted to `(u,v)` carrying a unique common prime `q~P` and with the Fourier-shaped weight retaining `q=q(u,v)`.

Any proof of (534.27) must use at least one genuinely joint interaction absent from unsigned switching:

- cancellation of the two Möbius signs across the prime-divisor graph;
- covariance between the `p`-divisor and common-`q` projectors;
- a joint `q/r/k` or `u/v` spectral estimate that preserves the sign;
- or a new fixed-power binary multiplicative-correlation theorem with this growing divisor weight.

Pure one-variable divisor switching, generic graph incidence, ordinary bilinear orthogonality, or present logarithmic binary-correlation estimates do not suffice.

---

## 8. Claim-status ledger

| Statement | Status |
|---|---|
| Local box bound `E(R,K) << P Q H R K N^o(1)` | **proved lemma** |
| Boxes `RK <= L^2/(H N^eta)` are already removable | **proved lemma** |
| Exact compression `u=qk, v=qr` and `p | Nv-u d(d+v)` | **proved lemma** |
| `mu(d)mu(d+qr)` becomes genuine shift `mu(d)mu(d+v)` | **proved lemma** |
| `q~P` is uniquely recoverable as common prime divisor of `(u,v)` on strict support | **proved lemma** |
| `p`, `q`, and quadratic-`d` switches all have scale `P Q H L^2` | **proved no-go ledger** |
| `r` or `k` switch improves the bound | **NO; each is H worse** |
| quotient identity `(N-kqd)(N+kqe)=N^2+kpq^2t` | **proved lemma** |
| quotient switch closes the gap | **NO; Q worse** |
| additive zero mode is a hidden main term | **NO; zero / rapidly negligible on nonzero h packet** |
| generic `(r,k)` bilinear orthogonality supplies `H` | **NO; saving `P^(1/2-theta) < P^theta=H`** |
| present shifted-Möbius/divisibility/spectral theorem gives (534.27) | **NO theorem attachment found** |
| G534 proves primitive M2/H5 deletion | **NO** |
| Goldbach | **OPEN** |

## Parent-facing reusable statement

> **G534 h-Poisson incidence attack.** The G493/G515 nonresonant target can first be pruned dyadically: every `(R,K)` box with `RK << L^2/H` is already below the required scale, so only a high-high corner survives. The exact substitution `u=qk, v=qr` converts the live core to the genuine shifted-Möbius incidence `mu(d)mu(d+v) 1_{p | Nv-u d(d+v)}`, while `q` becomes the unique `P`-sized common-prime projector on `(u,v)`. An exhaustive unsigned switch ledger shows that switching `p`, `q`, or the quadratic `d` variable all saturate the same `P Q H L^2` bound, whereas switching `r` or `k` is exactly `H` worse; quotient switching has an exact factor-pair identity but is `Q` worse. The additive zero mode is harmless, nonzero additive detection reverses h-Poisson, and generic `(r,k)` bilinear orthogonality saves only `L/sqrt(P)=P^(1/2-theta)<H`. Current binary multiplicative-correlation results save powers of `log`, while current Kloosterman advances live after the wrong completion interface. Thus no additional `H N^eta` gain is proved. The live successor theorem is a fixed-power signed correlation on the high-high incidence corner.

**Goldbach remains OPEN.**
