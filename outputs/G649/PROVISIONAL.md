# G649 PROVISIONAL — independent pre-Route297 split-selector reconstruction

Date: 2026-08-31
Status: independent structural derivation from hostile-certified Route290 only; Route297 and outputs/G633/G642 not read before this freeze.

## 1. Starting trimmed shifted-level packet

On the Route290 primitive far core write

\[
a=l_1m_1,\qquad b=l_2m_2,\qquad d=a-b,
\]

with `a,b~P`, `(a,b)=1`, balanced `l_i,m_i~P^(1/2)`, far `|d|,|k|>P^(3/4-eta)`, and the certified small numerator/frequency gcd conditions. The raw theorem-facing inner packet is

\[
\mathcal C_{d,k}
=\sum_b \Gamma_{b+d,b}W_{b+d,b}(k)
 S(A\bar d,k;b+d)S(A\bar d,k;b),
\]

where `Gamma` is the original two-balanced-product coefficient, not an arbitrary compressed sequence. The physical factor `P/(b(b+d))` is restored only after this raw correlation. No Mobius/kappa sign is available after the inherited positive second moment.

Route290 certifies natural raw energy `P^(6+o(1))`, sufficient target

\[
\sum_{d,k}|\mathcal C_{d,k}|^2
\ll P^{11/2-2\delta+o(1)},
\]

and same-`b` diagonal `P^(5+o(1))`, harmless for `delta<1/4`.

## 2. Exact split selector

Put

\[
c=b(b+d)=ab,
\qquad
r:=2b+d=a+b.
\]

Then exactly

\[
\boxed{r^2-d^2=4c.}
\]

Conversely, for fixed nonzero `d`, if `c>0` and

\[
r:=\sqrt{d^2+4c}\in\mathbb Z,
\qquad r>|d|,
\qquad r\equiv d\pmod 2,
\]

then

\[
\boxed{b=(r-d)/2,\qquad a=(r+d)/2}
\]

and `c=ab`, `a-b=d`. Thus the split selector is the one-count quadratic orbit

\[
\boxed{
\mathscr S_d(c)
=1_{d^2+4c=\square}
 1_{\sqrt{d^2+4c}\equiv d\ (2)}
}
\]

with the physical dyadic restrictions on the recovered factors.

On selector support,

\[
(a,b)=1\iff (b,d)=1\iff(d,c)=1.
\]

There is no hidden representation multiplicity: `(d,c)` plus the positive root recovers the two original shifted levels uniquely.

## 3. CRT collapse preserves, rather than erases, the split orbit

Because `(b,b+d)=1` and `(d,c)=1`, the common-reciprocal CRT identity gives

\[
\boxed{
S(A\bar d,k;b)S(A\bar d,k;b+d)
=S(Ad,k;c),\qquad c=b(b+d).
}
\]

Therefore

\[
\mathcal C_{d,k}
=\sum_{r}
\Gamma_{(r+d)/2,(r-d)/2}
W_{r,d}(k)
S\!\left(Ad,k;\frac{r^2-d^2}{4}\right),
\]

where the sum is restricted to the parity, positivity, primitive, balanced-factorization and far/gcd conditions above.

This is not a generic sparse-modulus Kloosterman sum. The modulus lies on the split hyperbola

\[
(r-d)(r+d)=4c,
\]

and the coefficient keeps both recovered factors `(r+d)/2` and `(r-d)/2` with their independent balanced product arrays.

## 4. Exact off-diagonal energy geometry

Expanding the raw energy gives

\[
\mathcal E
=\sum_{d,k}\sum_{r_1,r_2}
B_d(r_1)\overline{B_d(r_2)}
S(Ad,k;c_1)\overline{S(Ad,k;c_2)},
\]

where

\[
c_i=(r_i^2-d^2)/4,
\qquad
B_d(r_i)=\Gamma_{(r_i+d)/2,(r_i-d)/2}W_{r_i,d}(k).
\]

The literal `r_1=r_2` (equivalently same-`b`) diagonal is the hostile-certified `P^(5+o(1))` contribution. Hence for every fixed `delta<1/4`, the target `P^(11/2-2delta)` is genuinely an off-diagonal problem in two split-orbit points with common `(d,k)`.

The raw count/Weil ledger is:

- `d`: `P`;
- `k`: `P`;
- `r_1,r_2`: `P^2`;
- two Kloosterman products after squaring: `P^2`;

for `P^6`; the target asks for gain

\[
\boxed{P^{1/2+2\delta}}.
\]

## 5. Formal delta-plus-two-spectrum transform

A literal way to expose a product-GL2/split-torus spectrum is to reintroduce independent modulus variables `c_i~P^2` and the two exact constraints

\[
F_i:=r_i^2-d^2-4c_i=0.
\]

Use a DFI/Heath-Brown-type delta expansion schematically as

\[
\delta(F_i)
=Q_\Delta^{-2}\sum_{q_i}\sum_{h_i(q_i)}^*
 e_{q_i}(h_iF_i)\,\mathcal H_i(q_i,F_i),
\qquad Q_\Delta\asymp P,
\]

since `F_i` lives on scale `P^2`. This produces the separated phases

\[
e_{q_i}(h_i r_i^2)
 e_{q_i}(-h_i d^2)
 e_{q_i}(-4h_i c_i).
\]

For fixed `(q_i,h_i,r_i,d)`, the `c_i`-sum is a Kloosterman-modulus sum

\[
\sum_{c_i\asymp P^2}
S(\pm Ad,\pm k;c_i)
 e_{q_i}(-4h_i c_i)V_i(c_i).
\]

Resolving the additive modulus twist into residue classes modulo `q_i` converts this, in principle, into a Kuznetsov formula between cusps at auxiliary level `q_i`. After doing this for both copies, the common physical variables `d,k` remain coupled between the two spectra, while the `r_i`-sums carry the split-torus quadratic phases `e_{q_i}(h_i r_i^2)` and the original balanced coefficients

\[
\Gamma_{(r_i+d)/2,(r_i-d)/2}.
\]

Thus the formal geometric-to-spectral image has the shape

\[
\sum_{q_1,h_1,q_2,h_2}
\sum_{f_1\in\mathcal B(q_1)}
\sum_{f_2\in\mathcal B(q_2)}
\mathcal T_{f_1,q_1,h_1}(d)
\overline{\mathcal T_{f_2,q_2,h_2}(d)}
\rho_{f_1}(Ad)\overline{\rho_{f_2}(Ad)}
\rho_{f_1}(k)\overline{\rho_{f_2}(k)},
\]

summed jointly over the same far `d,k`, with Bessel/delta transforms suppressed here. The crucial point is that **one may not large-sieve the two spectra separately before the common `(d,k)` bilinear is exploited**, because that returns the coefficient-blind critical scale.

This is a construction target, not a proved trace formula: the exact cusp normalizations and Bessel transforms require a dedicated theorem/source derivation.

## 6. Shortest missing estimate suggested by the independent derivation

The desired relative-trace theorem can be stated without committing to a particular delta normalization.

Let `\mathfrak S` be the spectral transform of the two split-orbit modulus sums that preserves:

1. the same far `d` in both copies;
2. the same material frequency `k` in both copies;
3. both balanced arrays through `(r_i+d)/2=l_{1,i}m_{1,i}` and `(r_i-d)/2=l_{2,i}m_{2,i}`;
4. the auxiliary delta/cusp levels and quadratic split phases;
5. the small `(A,\cdot)` layers already retained by Route290.

A sufficient new spectral large sieve / reciprocity estimate is simply a gain

\[
\boxed{P^{-1/2-2\delta}}
\]

over the product of the two coefficient-blind spectral energies, uniformly in the auxiliary split-torus twists. Equivalently, on the geometric side it is exactly

\[
\boxed{
\mathcal E_{off}
\ll P^{11/2-2\delta+o(1)}.
}
\]

The same-`b` diagonal does not obstruct this for `delta<1/4`.

## 7. Independent finite guardrail

`check_selector.py` verifies before Route297 is opened:

- 2,802 forward selector tuples;
- 1,232 converse selector tuples;
- 10,584 CRT Kloosterman identities with maximum floating error `<5.1e-14`;
- the primitive gcd equivalence;
- raw/target/diagonal exponent arithmetic.

Final line: `G649 SELECTOR CHECKS PASS`.

These finite checks are diagnostic only.

## Provisional verdict

**PROVED STRUCTURAL SELECTOR / FORMAL SPECTRAL CONSTRUCTION TARGET; NO ANALYTIC CLOSURE.**

The I30 shifted-level modulus family is genuinely split: `c=b(b+d)` is equivalently the one-count orbit `r^2-d^2=4c`. This keeps both balanced product arrays recoverable and puts the off-diagonal energy into a natural split-torus/product-GL2 relative-trace geometry. A literal delta expansion exposes two Kuznetsov spectra, but the missing step is a joint common-`d,k` spectral large sieve/reciprocity gain of `P^(1/2+2delta)` over raw energy. No theorem is claimed here before the post-freeze source audit.

I30 and Goldbach remain OPEN.
