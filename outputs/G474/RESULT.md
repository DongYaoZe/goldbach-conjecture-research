# G474 RESULT — prime-factor descent gives an exact conditional component theorem, but no explicit post-9/16 deletion from the printed Bourgain–Garaev exponent

Date: 2026-08-30
Durable child: `goldbach-g474-260830`
Logical session: `s_4e796ccbd7eaff4373099106`

## Verdict

**CORRECTED POSITIVE STRUCTURAL LEMMA + EXPLICIT CONDITIONAL COMPONENT THEOREM + NEGATIVE CURRENT-EXPONENT CERTIFICATE. Goldbach remains OPEN.**

On the certified Route200 balanced residual-free U1 Type-III cell

\[
Q=N^{1/2},\qquad P=N^\beta,\qquad T=P^{1/3},
\qquad \frac9{16}<\beta<\frac7{12},
\]
with squarefree primitive modulus `q~Q` and phase

\[
e_q\!\left(K\overline{d\ell k}\right),\qquad d,\ell,k\asymp T,
\]
there is a legal prime-factor descent that is better than residue-class splitting.
Choose the prime **deterministically** as

\[
r=P^+(q),\qquad q=rs.
\]
CRT followed by multiplicative Fourier expansion of the complementary `s`-phase converts every
character component into a genuine prime-modulus three-inverse Bourgain–Garaev sum modulo `r`, with
only unary character twists. The entire complementary character family can be restored
coefficient-uniformly at cost

\[
\boxed{\phi(s)^{1/2}\le s^{1/2}.}
\tag{G474.1}
\]

If the prime-field theorem supplies an **explicit** relative saving `r^{-eta}`, and

\[
r=N^\rho,\qquad s=N^{1/2-\rho+o(1)},
\]
then the net relative factor is

\[
\boxed{
 s^{1/2}r^{-\eta}
 =N^{1/4-\rho/2-\rho\eta+o(1)}.
}
\tag{G474.2}
\]

Route200 needs an extra

\[
N^{-\Delta_N(\beta)},\qquad
\Delta_N(\beta)=\frac{16\beta-9}{24}.
\]
Hence the exact fixed-power G474 threshold is

\[
\boxed{
\rho\Bigl(\eta+\frac12\Bigr)
>\frac14+\frac{16\beta-9}{24},
}
\tag{G474.3}
\]
or equivalently

\[
\boxed{
\eta>rac{16\beta-3}{24\rho}-\frac12.
}
\tag{G474.4}
\]

Writing `r=Q^vartheta`, this is

\[
\boxed{
\vartheta>artheta_{\rm req}(\beta,\eta)
:=\frac{16\beta-3}{12(\eta+1/2)}.
}
\tag{G474.5}
\]

This is the requested explicit size condition on the selected prime factor.

The source-facing obstruction is equally explicit. Bourgain–Garaev 2012 Theorem 13 gives only
`eta=eta(epsilon,3)>0`; it does **not** print a numerical lower bound for eta. Since G474 is forbidden
to replace an explicit required saving by an existential delta, Theorem 13 as printed does not certify
an explicit post-`9/16` beta interval. The explicit Bourgain–Garaev 2009 trilinear bound and the
Petridis–Shparlinski Theorem 1.1 improvement were also checked; after the necessary `s` restoration,
both fail already at the `beta=9/16` wall.

Thus prime-factor descent identifies a real positive-proportion conditional component, but does not
currently give a scope-honest post-`9/16` theorem.

---

## 1. Exact CRT and one-count selector

Because the Route200 modulus is squarefree, set

\[
\boxed{r=P^+(q),\qquad s=q/r.}
\tag{G474.6}
\]

This is a deterministic one-count selector; no divisor multiplicity is introduced. Also

\[
\boxed{\mu(q)=-\mu(s).}
\tag{G474.7}
\]

On the inherited primitive phase piece `(Kd\ell k,q)=1`, CRT gives exactly

\[
\boxed{
 e_{rs}(K\overline z)
 =e_r(K\bar s\,\overline z)\,
  e_s(K\bar r\,\overline z),
 \qquad z=d\ell k.
}
\tag{G474.8}
\]

The physical `mu(q)` sign is kept through this identity. G474 takes no credit from q-sign
cancellation.

The nonprimitive numerator pieces remain under the inherited Route125/188 exact descent. The
prime-field theorem cannot simply be applied when its numerator vanishes modulo `r`, so G474 does
not silently absorb those pieces.

---

## 2. Complementary modulus is separable by multiplicative characters

The second factor in (G474.8) is not a legal Bourgain–Garaev coefficient: it couples all three
variables through `d\ell k`. The legal repair is multiplicative Fourier inversion on

\[
G_s=(\mathbb Z/s\mathbb Z)^*.
\]

Put

\[
F_s(z)=e_s(c\bar z),\qquad c=K\bar r\pmod s.
\]
Then

\[
F_s(z)=\frac1{\phi(s)}
\sum_{\chi\bmod s}\widehat F_s(\chi)\chi(z),
\tag{G474.9}
\]

with the usual conjugation convention in `\widehat F_s`. Since

\[
\chi(d\ell k)=\chi(d)\chi(\ell)\chi(k),
\]

each term of (G474.9) produces separate bounded unary twists on the three Type-III variables.
The remaining additive phase is exactly prime-modulus:

\[
e_r(K\bar s\,\overline{d\ell k}).
\]

Thus Bourgain–Garaev's prime-field multilinear theorem is source-compatible on each character term.

Parseval gives the exact identity

\[
\sum_{\chi\bmod s}|\widehat F_s(\chi)|^2=\phi(s)^2.
\tag{G474.10}
\]

Therefore

\[
\boxed{
\frac1{\phi(s)}
\sum_{\chi\bmod s}|\widehat F_s(\chi)|
\le \phi(s)^{1/2}\le s^{1/2}.
}
\tag{G474.11}
\]

This is substantially better than physically splitting all three variables into residue classes
modulo `s`, but it is still a fixed-power cost when `s` is a fixed power of `N`.

A bare Cauchy/Parseval treatment of the character family does not remove (G474.11): it exposes a
six-variable multiplicative-product energy. A subdiagonal estimate for that energy would itself be a
new theorem.

---

## 3. Bourgain–Garaev entropy condition is not the bottleneck

For a character component the three intervals retain physical length

\[
T=N^{\beta/3}.
\]

Bourgain–Garaev 2012 Theorem 13 applies under

\[
T^3=P>r^{1/2+\varepsilon}.
\tag{G474.12}
\]

For useful selected primes `r<=q~N^{1/2}` and `beta>9/16`, (G474.12) has a large fixed margin.
If a physical interval wraps modulo `r`, it can be split into `O(1+T/r)` legal intervals; in the
useful large-r sector actually `r\gg T`.

The bottleneck is therefore not source length but the **numerical value of the prime-field saving**.
Write the source-facing desired estimate as

\[
\boxed{
|\mathcal A_r(\chi)|
\ll r^{-\eta}T^3N^{o(1)}
}
\tag{G474.13}
\]

uniformly for the inherited bounded unary weights and character twists.

---

## 4. Explicit post-9/16 ledger

Restoring (G474.11) in (G474.13) yields (G474.2). Comparing with Route200 gives precisely
(G474.3)--(G474.5).

The best possible one-prime geometry has `r=Q^{1-o(1)}`, i.e. `rho=1/2-o(1)` and a subpower
complement. Even there one needs

\[
\boxed{
\eta>\frac{16\beta-9}{12}.
}
\tag{G474.14}
\]

Equivalently, a certified numerical eta can reach at most

\[
\boxed{
\beta<\frac9{16}+\frac{3\eta}{4}.
}
\tag{G474.15}
\]

Consequences:

- at the wall `beta=9/16`, any explicit `eta>0` would open some large-prime-factor component, but
  the required factor satisfies
  \[
  \vartheta>\frac1{1+2\eta};
  \]
- at `beta=23/40`, `eta=1/36` requires `r>Q^(93/95)`;
- at the hostile top `beta=7/12`, even `r=Q^{1-o(1)}` needs
  \[
  \boxed{\eta>1/36;}
  \]
- `eta=1/24` would conditionally cover the hostile top on the component
  `r>Q^(38/39+o(1))`.

These inequalities are strict fixed-margin conditions; equality is not promoted to a theorem point.

---

## 5. Primary-source quantitative audit

### 5.1 Bourgain–Garaev 2012 Theorem 13

Primary source:

J. Bourgain and M. Z. Garaev,
*Sumsets of reciprocals in prime fields and multilinear Kloosterman sums*,
arXiv:1211.4184v1.

The paper explicitly works with prime modulus in this theorem family. Theorem 13 allows arbitrary
bounded unary coefficients and, under the product-entropy condition, gives

\[
p^{-\delta}\prod_i|I_i|
\]

for some `delta=delta(epsilon,n)>0`. For `n=3` this is exactly the qualitative shape needed by
(G474.13). But no numerical lower bound for delta is printed. The supporting multilinear Lemma 1
states a dependence of shape

\[
\delta'>(\delta/n)^{Cn}
\]

with an unspecified absolute `C`, so it still does not permit the comparison with (G474.14).

**Classification:** theorem-shape match, but **no explicit G474 endpoint certified**.

### 5.2 Bourgain–Garaev 2009 explicit bound fails

The explicit weighted trilinear estimate is

\[
|S|\ll (XYZ)^{13/16}r^{5/18+o(1)}.
\]

For `X=Y=Z=T`, after the mandatory `s^{1/2}` restoration its relative `N` exponent is

\[
\frac14-\frac{3\beta}{16}-\frac{2\rho}{9}.
\]

To beat Route200 would require

\[
\boxed{
\rho>\frac{3(23\beta-6)}{32}.
}
\tag{G474.16}
\]

At `beta=9/16`, (G474.16) says `rho>333/512>1/2`, impossible. Hence this explicit source does not
open even the first post-wall cell.

### 5.3 Petridis–Shparlinski Theorem 1.1 also fails

Their explicit weighted trilinear improvement is

\[
|S|\ll r^{1/4}X^{3/4}Y^{3/4}Z^{7/8},
\qquad X\ge Y\ge Z.
\]

For three equal Type-III sides and after (G474.11), beating Route200 would require

\[
\boxed{
\rho>\frac{11\beta-3}{6}.
}
\tag{G474.17}
\]

But at `beta=9/16` the right side is `17/32>1/2`, and at `beta=7/12` it is `41/72>1/2`.
So this explicit improvement also gives no post-`9/16` G474 component.

These two checks are a targeted quantitative certificate, not an exhaustive claim about all future
finite-field multilinear estimates.

---

## 6. How much of the squarefree q-family has a usable large prime?

Fix a numerical eta and beta for which

\[
\vartheta_{\rm req}(\beta,\eta)<1.
\]

Choose any fixed

\[
\vartheta_{\rm req}(\beta,\eta)<\vartheta<1.
\]

Then among squarefree `q~Q`, the deterministic sector

\[
\boxed{P^+(q)>Q^\vartheta}
\tag{G474.18}
\]

has

\[
\boxed{
\#\{q\asymp Q:\mu(q)^2=1,\ P^+(q)>Q^\vartheta\}
\gg_\vartheta Q.
}
\tag{G474.19}
\]

Indeed, write uniquely `q=rs` with `r=P^+(q)`. Restrict squarefree
`s\ll Q^{1-\vartheta}` and take primes `r` in a fixed multiplicative subinterval around `Q/s`.
Then `r>s`; PNT supplies `\gg Q/(s\log Q)` primes, while
`\sum_{s\le S}\mu(s)^2/s\gg\log S`. Summation gives (G474.19).

Thus, **if** an explicit eta makes (G474.5) nonempty, the corresponding prime-factor descent deletes
a positive-proportion modulus component.

It is not a whole family. For every fixed `\vartheta>1/2`, the complement contains

\[
q=p_1p_2,\qquad p_1,p_2\asymp Q^{1/2},
\]

with both primes below `Q^\vartheta`, and there are

\[
\gg Q/(\log Q)^2=Q^{1-o(1)}
\]

such squarefree semiprimes. Therefore the all-small complement is not power-negligible.

---

## 7. Can the all-small complement be handled recursively?

**Not by direct repeated use of the same one-prime Bourgain–Garaev interface.**

For fixed eta, the net gain function from selecting a prime `r=N^rho` is

\[
G(\rho)=\rho(\eta+1/2)-1/4,
\]

which is strictly increasing in `rho`. Hence `r=P^+(q)` is already the optimal single factor. If the
largest factor misses (G474.3), every smaller factor misses it more strongly.

There is a second, structural obstruction. To apply the prime-field theorem to `r`, the complete
complementary additive phase modulo `s=q/r` must first be made into **unary** coefficients. The legal
character expansion (G474.9) consumes that entire phase. After it, there is no second additive
reciprocal phase modulo another prime factor to which Theorem 13 can simply be re-applied. If one
leaves such a phase unexpanded, it is a coupled coefficient in `(d,\ell,k)` and violates the source
hypothesis.

So an all-small recursive theorem would need genuinely new input, for example:

- a simultaneous/tensor-product prime-factor multilinear estimate over several CRT factors; or
- a character-averaged prime-field estimate whose saving survives the complementary character
  energy before Cauchy/absolute values.

This is a no-go for the **direct one-prime recursive architecture**, not an impossibility theorem for
all multi-prime methods.

---

## 8. Reusable statement

### Proposition G474.A — CRT/character prime-factor descent

Let `q=rs` be squarefree with `r` prime and `(r,s)=1`, and let `d,\ell,k` lie on the primitive
phase support. If uniformly for all bounded unary coefficient twists

\[
\sum_{d,\ell,k\asymp T}
 a_d b_\ell c_k\,e_r(A\overline{d\ell k})
\ll r^{-\eta}T^3N^{o(1)},
\]

then the corresponding fixed-q composite-modulus Type-III sum satisfies

\[
\boxed{
\mathcal A_q\ll s^{1/2}r^{-\eta}T^3N^{o(1)}.
}
\]

The factor `s^{1/2}` is obtained by exact multiplicative Fourier inversion and Parseval; no q-sign
cancellation is used.

### Proposition G474.B — explicit Route200 deletion criterion

On `q~N^{1/2}`, `P=N^beta`, a dyadic selected-prime component `r=N^rho` is deleted with fixed power
margin whenever

\[
\boxed{
\eta>\frac{16\beta-3}{24\rho}-\frac12.
}
\]

In particular, even a near-whole prime factor requires

\[
\eta>\frac{16\beta-9}{12}.
\]

### Proposition G474.C — current source status

Bourgain–Garaev 2012 Theorem 13 has the correct qualitative theorem shape but an unspecified saving
exponent; under the G474 explicit-saving rule it yields no certified numerical post-`9/16` endpoint.
The explicit Bourgain–Garaev 2009 and Petridis–Shparlinski bounds checked above fail already at the
wall after complementary-modulus restoration.

---

## 9. Component/whole and principal-term guardrails

1. G474 estimates only the inherited **nonzero balanced Type-III reciprocal component**. It does not
   recompute or discard Route125/188 zero/principal terms.
2. The deterministic largest-prime selector preserves one-count anatomy and `mu(q)=-mu(s)`; the
   result does not manufacture cancellation from `mu(q)`.
3. A conditional large-prime-factor deletion leaves a `Q^{1-o(1)}` all-small complement.
4. The direct one-prime recursion no-go does not rule out a new joint multi-prime theorem.
5. No explicit theorem beyond `beta=9/16` is claimed from an existential Bourgain–Garaev delta.

## Goldbach

**OPEN.** G474 sharpens the post-`9/16` Type-III theorem interface and proves an exact CRT/character
reduction, but it does not close the U1 modulus family, Route200, H5, or binary Goldbach.
