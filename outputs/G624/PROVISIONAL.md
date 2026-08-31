# G624 STRICT-BLIND PROVISIONAL

Date: 2026-08-31

Status: **PROVISIONAL proved trimming lemmas in the Route252 normalized scale; central shifted-level core remains OPEN. Goldbach OPEN.**

## Blind fence

This provisional was derived before reading `outputs/G616`, Route283, Route286, or syntheses derived from them. The only project inputs used were hostile-certified Route252 and parent-checked Route269. The only positive external analytic input was the pointwise Weil--Ramanujan Kloosterman bound read directly in Alexandru Pascadi, *Large sieve inequalities for exceptional Maass forms and the greatest prime factor of n^2+1*, cached at `outputs/G304/sources/arxiv_2404.04239/main.tex`, definition (classical Kloosterman sum) and Lemma `lem:weil`, source SHA-256 `1681AAEB99D26284AC139A2A9C04B3C203BA842BC3D06E099D1A3EEDDADA1CA5`.

## 1. Primitive far kernel with balanced factorizations retained

On Route252's primitive far core write
\[
 a=l_1m_1,\qquad b=l_2m_2,\qquad d=a-b,\qquad (a,b)=1,
\]
with the inherited balanced boxes for `(l_i,m_i)` retained literally. Then `(d,ab)=1` and `a,b\asymp P`; also the Poisson dual frequency length is `ab/P\asymp P`.

Let `sigma_i(l_i,m_i)` denote the inherited physical Möbius/kappa coefficient, including its actual sign, and let the inherited smooth factors be absorbed into `W`. The correct one-count form is kept as
\[
\sum_{d,k}\sum_b
\sum_{(l_1,m_1)\in\mathcal B(b+d)}
\sum_{(l_2,m_2)\in\mathcal B(b)}
\sigma_1(l_1,m_1)\sigma_2(l_2,m_2)
W(l_1,m_1,l_2,m_2;k)
\,\mathcal K_A(b,d;k).
\]
Every original factorization tuple occurs once. No cancellation of the `sigma_i` signs is credited after the positive second-moment/norm step; for upper bounds below the factorization multiplicity is paid by `tau(a)tau(b)=P^{o(1)}` in the inherited Route252 scale.

Using the scaling identity
\[
S(m,n\bar c;q)=S(m\bar c,n;q)
\]
(which follows by the bijection `x -> \bar c x`), and `d\equiv-b (mod a)`, `d\equiv a (mod b)`, the Route252 product becomes exactly
\[
S(-A,k\bar b;a)S(A,k\bar a;b)
 = S(A\bar d,k;a)S(A\bar d,k;b).
\]
CRT, since `(a,b)=1`, then gives
\[
S(A\bar d,k;a)S(A\bar d,k;b)=S(Ad,k;ab).
\]
Thus the normalized primitive kernel is
\[
\boxed{\mathcal K_A(b,d;k):=(ab)^{-1/2}S(Ad,k;ab)
=(ab)^{-1/2}S(A\bar d,k;b)S(A\bar d,k;b+d).}
\]
This normalization is essential: in Route252's natural `P^3` second-moment scale the generic Weil size of `\mathcal K_A` is `P^{o(1)}`. Estimating the raw product `S*S` without the `(ab)^{-1/2}` normalization would insert a spurious full factor `P` and corrupt every exponent below.

## 2. Pointwise gcd envelope

Pascadi's directly-read Weil--Ramanujan lemma gives
\[
|S(m,n;q)|\ll \tau(q)(m,n,q)^{1/2}q^{1/2}.
\]
Because `(d,ab)=1`, for `g=(A,k)` we have
\[
(Ad,k,ab)=(A,k,ab)=(g,a)(g,b),
\]
the last equality using `(a,b)=1`. Hence
\[
\boxed{|\mathcal K_A(b,d;k)|\ll P^{o(1)}\sqrt{(g,a)(g,b)}.}
\]
No false assumption `(A,a)=(A,b)=1` is made.

For any interval `I` of length `O(P)` inside `|n|\ll P`, divisor expansion yields, uniformly for polynomial-size `g`,
\[
\sum_{n\in I}(g,n)^{1/2}\ll P\tau(g)+P^{1/2}\tau(g)=P^{1+o(1)},
\]
and
\[
\sum_{n\in I}(g,n)\ll P\tau(g)+P\tau(g)=P^{1+o(1)}.
\]
The first follows from `(g,n)^{1/2}\le\sum_{r|(g,n)}r^{1/2}`; the second from `(g,n)=\sum_{r|(g,n)}\varphi(r)`.

The only normalization hypothesis needed to turn divisor factors into `P^{o(1)}` is `|A|\le P^{O(1)}` (equivalently enough here, `tau(A)=P^{o(1)}`), which must be retained from the inherited transformed support. If the parent normalization allowed super-polynomial `A`, the automatic deletion claims below would need rechecking.

## 3. Arbitrary sparse frequency sets are subcritical

Let `K` be an arbitrary set of allowed dual frequencies with
\[
|K|\le P^{3/4-\eta}.
\]
For fixed `k`, `g=(A,k)`. Dropping the far-gap and coprimality restrictions only enlarges the absolute sum, so
\[
\sum_{a,b\asymp P}|\mathcal K_A|
\ll P^{o(1)}
\left(\sum_{a\asymp P}(g,a)^{1/2}\right)
\left(\sum_{b\asymp P}(g,b)^{1/2}\right)
\ll P^{2+o(1)}.
\]
The balanced factorization multiplicities cost only another `P^{o(1)}`. Therefore
\[
\boxed{\mathcal M_{k\text{-sparse}}\ll |K|P^{2+o(1)}
\ll P^{11/4-\eta+o(1)}.}
\]
So for any fixed `0<\delta<\eta` this is `O(P^{11/4-\delta})`. The set may be adversarial; no distribution of the sparse frequencies is required.

## 4. Arbitrary sparse shifted-difference sets are subcritical

Let `D` be an arbitrary set of differences with `|D|\le P^{3/4-\eta}`. For fixed `(d,k)` use Cauchy only on the elementary gcd weights:
\[
\sum_b\sqrt{(g,b)(g,b+d)}
\le
\left(\sum_b(g,b)\right)^{1/2}
\left(\sum_b(g,b+d)\right)^{1/2}
\ll P^{1+o(1)}.
\]
The allowed `k`-range has length `O(P)`. Hence each fixed `d` slice is `P^{2+o(1)}`, and
\[
\boxed{\mathcal M_{d\text{-sparse}}\ll |D|P^{2+o(1)}
\ll P^{11/4-\eta+o(1)}.}
\]
Again any fixed `\delta<\eta` is available. No shifted-level Kuznetsov input is used.

## 5. Large numerator-gcd product layers are subcritical

Put
\[
r=(A,a),\qquad s=(A,b),\qquad R=P^{1/4+\eta}.
\]
Primitive `(a,b)=1` implies `(r,s)=1`. On the exact `(r,s)` class,
\[
(Ad,k,ab)^{1/2}\le (r,k)^{1/2}(s,k)^{1/2}=(rs,k)^{1/2}.
\]
For the `O(P)` nonzero frequencies,
\[
\sum_k(rs,k)^{1/2}\ll P\tau(rs)=P^{1+o(1)},
\]
while `k=0` contributes at most `(rs)^{1/2}\le P` and is harmless. Also the numbers of possible `a,b\asymp P` in the exact gcd class are at most `(P/r+1)` and `(P/s+1)`.

Thus the contribution of one pair `(r,s)` is
\[
\ll P^{1+o(1)}(P/r+1)(P/s+1).
\]
Summing over divisor pairs of `A` with `rs\ge R` (there are `P^{o(1)}` of them under `tau(A)=P^{o(1)}`) gives
\[
\mathcal M_{(A,a)(A,b)\ge R}
\ll P^{o(1)}\left(\frac{P^3}{R}+P^2\right).
\]
Therefore
\[
\boxed{\mathcal M_{(A,a)(A,b)\ge P^{1/4+\eta}}
\ll P^{11/4-\eta+o(1)}+P^{2+o(1)}.}
\]
Hence the whole large numerator-gcd product layer is automatically subcritical for any fixed `\delta<\eta`. The crucial point is to average the Weil gcd factor over `k`; taking its worst pointwise value would lose half the rarity and would not prove the desired quarter-power deletion.

## 6. Large `(A,k)` frequency-gcd layers are subcritical

Let `R=P^{1/4+\eta}`. For nonzero `|k|\ll P`, if `(A,k)\ge R` then some divisor `t|A`, `t\ge R`, divides `k`. Hence
\[
\#\{k:(A,k)\ge R\}
\le \sum_{\substack{t|A\\t\ge R}}(P/t+1)
\ll P^{3/4-\eta+o(1)}+P^{o(1)}.
\]
The zero frequency is one additional point. Applying the arbitrary sparse-`k` lemma gives
\[
\boxed{\mathcal M_{(A,k)\ge P^{1/4+\eta}}
\ll P^{11/4-\eta+o(1)}.}
\]
Thus this entire frequency-gcd layer is also automatically subcritical.

## 7. Energy diagonal and why it does not create a hidden P-loss

For `q=ab` and `m=Ad`, define `Kl_q(m,k)=q^{-1/2}S(m,k;q)`. Direct orthogonality gives
\[
\sum_{k\bmod q}|S(m,k;q)|^2=q\varphi(q),
\qquad
\boxed{\sum_{k\bmod q}|Kl_q(m,k)|^2=\varphi(q).}
\]
Indeed, after expanding the square, the complete `k` sum forces the two unit variables in the Kloosterman sums to coincide. Thus the mean square of the normalized kernel over a complete period is `\varphi(q)/q\le1`.

For an arbitrary sparse set `K` of size `H`, expanding `\sum_{k\in K}|Kl_q|^2` shows that the literal energy diagonal `x=y` contributes exactly
\[
H\varphi(q)/q\le H.
\]
So the diagonal itself has no hidden factor `q` or `P`. The off-diagonal is not automatically small for an arbitrary sparse set, so **energy alone is not the proof of Sections 3--6**; the source-legal proof is the absolute Weil bound followed by divisor averaging. This distinction prevents a false large-sieve/Kuznetsov claim.

## 8. Blind conclusion

In the Route252 normalized far-core scale, and retaining balanced factorization multiplicity/one-count structure without using erased Möbius/kappa signs:

- arbitrary `k` sets of size `<=P^{3/4-eta}`: **PROVED SUBCRITICAL**;
- arbitrary `d` sets of size `<=P^{3/4-eta}`: **PROVED SUBCRITICAL**;
- `(A,a)(A,b)>=P^{1/4+eta}`: **PROVED SUBCRITICAL**;
- `(A,k)>=P^{1/4+eta}`: **PROVED SUBCRITICAL**;
- normalization: **checked; use `(ab)^(-1/2)S(Ad,k;ab)` in the Route252 `P^3` scale**;
- energy diagonal: **exactly harmless after normalization; off-diagonal remains the actual hard analytic object**.

What remains after these deletions is the dense central box
\[
|\mathcal K|,|\mathcal D|>P^{3/4-\eta},\qquad
(A,a)(A,b)<P^{1/4+\eta},\qquad
(A,k)<P^{1/4+\eta},
\]
still carrying the linked shifted levels `b,b+d` and balanced factorization coefficients. No current Kuznetsov theorem has been invoked to close that core. Therefore **I30 remains OPEN and Goldbach remains OPEN**.

## 9. Blind finite diagnostics (not proof)

A direct small-range script checked 15,183 coprime tuples for the common-reciprocal/CRT identity; the maximum floating discrepancy was below `2.2e-13`. It also checked the exact full-period energy identity on 301 `(q,m)` cases with maximum floating discrepancy below `7e-13`. These are diagnostics only; the proofs above are algebraic/analytic.
