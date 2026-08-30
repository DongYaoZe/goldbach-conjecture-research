# G172 RESULT — Route092 survives, but the complete-endpoint statement needs a centered-atom repair

Date: 2026-08-29  
Durable child: `goldbach-g172-260829`  
Logical session: `s_8dddc0c97fa13d0568ddd9b0`

## Verdict

**PROVED LEMMA AFTER REPAIR / NO GOLDBACH CLOSURE.**

I tried to falsify Route092 at the exact convolution, endpoint, `d=1`, prime-power, floor, smoothing, Poisson-length, conductor, short-frequency, exponent-margin, and target-uniformity levels. The main conclusion survives:

> For every fixed `A>0`, one may remove the complete product collars
> \[
> ab\le \frac{N}{\log^K N}
> \quad\text{or}\quad
> cd\le \frac{N}{\log^K N}
> \]
> from the exact Route086 physical sum with error `O_A(N/log^A N)` after choosing a sufficiently large fixed `K`; and on the remaining region, the certified Route088 off-zero Bettin–Chandee estimate extends from fixed additive shares to shares as small as `log^{-K}N` with only polylogarithmic loss, hence without changing any fixed power-saving exponent on compact subregions of the BC range.

However, Route092's written proof is not literally complete. The full Route086 product side is not pure `Lambda*Lambda`: the `d=1` atom contributes an extra centered term. That term is not an obstruction to endpoint removal, because its endpoint portion is itself trivially small, but it must be included explicitly.

The correct classification is therefore **repair, not refutation**.

---

## 1. Exact full product-coordinate identity

Route086 is

\[
T_N=
\sum_{ab+cd=N}
\mu(a)\mu(c)\log b\,G_N(d),
\qquad
G_N(1)=\mathfrak S(N),
\quad G_N(d)=\log d\ (d>1).
\]

The first product side recombines exactly:

\[
\sum_{ab=x}\mu(a)\log b=\Lambda(x).
\tag{1.1}
\]

On the second side,

\[
\sum_{cd=y\atop d>1}\mu(c)\log d=\Lambda(y),
\tag{1.2}
\]

but the full `G_N` convolution is

\[
\sum_{cd=y}\mu(c)G_N(d)
=\Lambda(y)+\mathfrak S(N)\mu(y).
\tag{1.3}
\]

Thus the exact full Route086 identity is

\[
\boxed{
T_N
=
\sum_{1\le x<N}
\Lambda(x)
\bigl(\Lambda(N-x)+\mathfrak S(N)\mu(N-x)\bigr).
}
\tag{1.4}
\]

This is the hostile correction to Route092 Section 1. The displayed endpoint packet

\[
\sum_{x\le X}\Lambda(x)\Lambda(N-x)
\]

is exactly the `d>1` ordinary part, not the complete Route086 packet.

`b=1` causes no problem because `log 1=0`. Proper prime powers are already included in `Lambda`; no local prime-power deletion is required.

---

## 2. The ordinary `d>1` collars are indeed arbitrary-log small

Put

\[
L=\log N,
\qquad X=\frac{N}{L^K}.
\]

For the `x<=X` collar,

\[
E_x(N;X)
:=\sum_{x\le X}\Lambda(x)\Lambda(N-x).
\]

Using `Lambda(n)<=L` and `psi(X)=sum_{n<=X}Lambda(n)<<X`,

\[
|E_x(N;X)|
\le L\psi(X)
\ll XL.
\tag{2.1}
\]

The symmetric `y=N-x<=X` collar satisfies the same bound. Therefore

\[
\boxed{
E_{\rm ordinary,collar}(N;X)
\ll XL
=\frac{N}{L^{K-1}}.
}
\tag{2.2}
\]

So for the ordinary `Lambda*Lambda` portion, `K>=A+1` gives `O(N/L^A)`.

No cancellation, distribution theorem, or parity input is used.

---

## 3. The missing centered atom does not spoil endpoint removal

The extra term in (1.4) is

\[
\mathfrak S(N)\Lambda(x)\mu(N-x).
\]

A crude uniform polylogarithmic bound for `mathfrak S(N)` is enough. From

\[
\mathfrak S(N)
=2C_2
\prod_{\substack{p\mid N\\p>2}}
\frac{p-1}{p-2},
\]

one may bound, for `p>=5`,

\[
\frac{p-1}{p-2}
\le \exp(2/p).
\]

Split the prime divisors of `N` at `p<=L` and `p>L`. The small-prime reciprocal sum is at most the ordinary harmonic sum `log L+O(1)`. If `r` prime divisors exceed `L`, then `L^r<=N`, so `r<=L/log L`; hence their reciprocal sum is `<=1/log L`. Consequently

\[
\boxed{\mathfrak S(N)\ll L^2}
\tag{3.1}
\]

uniformly, after absorbing finitely many small `N` into the constant.

For `x<=X`, the centered collar is

\[
\ll
\mathfrak S(N)\sum_{x\le X}\Lambda(x)
\ll XL^2.
\tag{3.2}
\]

For `y=N-x<=X`, write `x=N-y`; then

\[
\ll
\mathfrak S(N)
\sum_{y\le X}\Lambda(N-y)
\ll XL^3.
\tag{3.3}
\]

Hence the **complete** Route086 endpoint union satisfies

\[
\boxed{
E_{\rm full,collar}(N;X)
\ll XL^3
=\frac{N}{L^{K-3}}.
}
\tag{3.4}
\]

Therefore a safe repaired choice is

\[
\boxed{K\ge A+3}
\tag{3.5}
\]

for a requested `O(N/L^A)` endpoint error.

This is stronger than merely saying “keep `d=1` separately”: even the `d=1` portion lying inside a small product collar can itself be deleted. What remains unresolved is the macroscopic/interior part of the centered atom.

---

## 4. Floors, prime powers, overlap, and smooth partitions

### Floors

Use `x<=floor X` and `y<=floor X`. Nothing changes.

### Prime powers

They are part of `Lambda` and are covered by `psi(X)<<X` and `Lambda<=L`. No separate endpoint correction is needed.

### Overlap of `x<=X` and `y<=X`

The exact removed set should be written as the union

\[
\{x\le X\}\cup\{N-x\le X\}.
\]

If it overlaps, inclusion-exclusion gives exact accounting. For the estimate, the union indicator is bounded by the sum of the two indicators, so double counting only enlarges the upper bound harmlessly. For every fixed `K>0`, the collars are disjoint once `N` is large enough because `X<N/2`.

### Smooth partitions

The endpoint deletion should be performed before factorwise localization, exactly as Route083/G162 require. A later smooth product-share partition can insert a transition on `x\asymp X` or `y\asymp X`; such a transition has support of size `O(X)` and satisfies the same bounds as above. Its derivatives may cost powers of `L^K`, still polylogarithmic.

Thus no floor, cutoff, or smoothing issue refutes endpoint removal.

---

## 5. Recomputing the Route088 geometry for thin additive shares

Now consider a smooth `d>1` Route088 box with

\[
AB\asymp \lambda N,
\qquad
CD\asymp \rho N,
\qquad
\lambda,\rho>0,
\qquad
\lambda+\rho\asymp1.
\]

Put

\[
P:=\lambda\rho.
\]

After the exact gcd reduction

\[
g=(a,c),\qquad a=ga_0,\qquad c=gc_0,
\]

the simultaneous `b,d` weight has inverse variation scale

\[
L_{\rm eff}^{-1}
\asymp
D^{-1}
+
\frac{c_0}{a_0B}.
\tag{5.1}
\]

Since

\[
D\asymp \frac{\rho N}{C},
\qquad
\frac{c_0}{a_0B}\asymp\frac{C}{AB}\asymp\frac{C}{\lambda N},
\]

we get

\[
\boxed{
L_{\rm eff}
\asymp \frac{PN}{C}.
}
\tag{5.2}
\]

Therefore the natural Poisson frequency length is

\[
\boxed{
H_0
\asymp
\frac{a_0}{L_{\rm eff}}
\asymp
\frac{AC}{gPN}.
}
\tag{5.3}
\]

With the same BC assignment as Route088/G165/G166,

\[
M\asymp C/g,
\qquad
N_1\asymp A/g,
\qquad
\vartheta=N/g,
\]

the primary conductor is

\[
\boxed{
1+\frac{|\vartheta|H_0}{MN_1}
\asymp
1+\frac1P.
}
\tag{5.4}
\]

Thus if

\[
\lambda,\rho\ge L^{-K},
\tag{5.5}
\]

then every conductor deterioration is at most `L^{O(K)}`. There is no new power of `N`.

This confirms the qualitative Route092 geometry, but (5.2)--(5.4) are the normalization that should replace the fixed-share shorthand `L_eff~D`, `H~AC/(gN)`.

---

## 6. Exact polylog-share factors in Bettin–Chandee

In the long-frequency regime `H_0>=1`, the true Poisson prefactor is

\[
\frac{L_{\rm eff}}{a_0}
\asymp
\frac{gPN}{AC}.
\]

Substituting this, the three `L^2` norms, (5.3), and (5.4) into Bettin–Chandee Theorem `thm:boundTri` gives

\[
\boxed{
\mathcal E_{g,1}
\ll
L^{O_K(1)}N^\varepsilon
P^{-7/20}
N^{3/20}
(AC)^{7/10}(A+C)^{1/4}
 g^{-9/5},
}
\tag{6.1}
\]

and

\[
\boxed{
\mathcal E_{g,2}
\ll
L^{O_K(1)}N^\varepsilon
P^{-1/2}
(AC)^{7/8}(A+C)^{1/8}
 g^{-15/8}.
}
\tag{6.2}
\]

The important point is that the fixed-share Route088 `N` exponents are unchanged. The only new explicit share losses are

\[
\boxed{P^{-7/20},\qquad P^{-1/2}.}
\tag{6.3}
\]

Under (5.5), these are polylogarithmic.

At the central root `A=C=N^{1/2}`, the errors remain

\[
N^{39/40+\varepsilon}L^{O_K(1)},
\qquad
N^{15/16+\varepsilon}L^{O_K(1)}.
\tag{6.4}
\]

Likewise, on the root line the power-saving region remains the same open interval

\[
\frac25<\alpha,\gamma<\frac35,
\qquad \alpha+\gamma=1,
\]

provided one stays in a compact subinterval; and on the symmetric line the direct trilinear range remains any compact range below `t=17/33`.

---

## 7. Short-frequency and smoothness repairs remain polylogarithmic

When `H_0<1`, Route088's fictitious subunit frequency block must again be replaced by the G165 short-`H` repair. Using the actual first block `H_*=1` and the natural transform size `L_eff`, one obtains bounds of the same `N`-power quality as the fixed-share formulas, with only polylogarithmic changes when `P>=L^{-O(K)}`. Repeated integration by parts is stronger once the first nonzero Fourier mode lies well outside the natural range.

The coupled Fourier amplitude also becomes less uniform as a share shrinks. This is not a hidden power loss. Derivatives grow only by fixed powers of `lambda^{-1}` and `rho^{-1}`; under (5.5), the partial-summation/Fourier/Mellin separation cost is `L^{O_K(1)}`. Bettin–Chandee Remark `ptrmk` has exactly the same structure: derivative perturbations modify the conductor by an additive quantity whose normalized size is again polynomial in the reciprocal shares.

Thus Route092's phrase “only polylogarithmic smoothness/conductor loss” is correct after the true `L_eff` is used.

---

## 8. Exact dependence of K on the BC power margin

Let a compact exponent region satisfy

\[
\max(E_1,E_2)\le1-\delta
\tag{8.1}
\]

for some fixed `delta>0`, where `E_1,E_2` are the certified Route088 exponents.

For fixed `K`, all endpoint-share, partition, derivative, and divisor losses are of the form

\[
L^{C(K,\delta)}
\]

and the source theorem contributes `N^{c\varepsilon}` for an absolute geometry constant `c`.

Choose the Bettin–Chandee epsilon small enough that

\[
c\varepsilon<\delta/4.
\]

For sufficiently large `N`,

\[
L^{C(K,\delta)}<N^{\delta/4}.
\]

Hence the final error still has a fixed power margin, for example

\[
\ll N^{1-\delta/2}.
\tag{8.2}
\]

Therefore:

- **there is no upper bound on a fixed `K` coming from the BC exponent margin;**
- `K` may be chosen as large as needed for any requested fixed logarithmic endpoint saving;
- the theorem epsilon is then chosen sufficiently small relative to the fixed power margin `delta`;
- what is not covered is `K=K(N)` growing with `N`, or exponent transition strips where `delta=delta(N)->0`.

This is the precise `K` versus BC-margin statement missing from Route092.

---

## 9. Zero modes: no deletion is licensed locally

The endpoint argument is legal because it acts on the **exact physical/convolution sum before Poisson**. It removes the total endpoint packet, including whatever zero and nonzero Poisson contributions would later arise from a factor partition.

It does **not** prove that an endpoint zero mode is individually small. Such a zero mode may be large and cancel against other pieces inside the same physical packet.

After the endpoint collars are removed, the remaining Route088 local zero modes still have to be recombined globally as in Route091/Route085. G172 does not certify that separate analytic step.

Thus there is no hidden local-main deletion in the repaired Route092 lemma.

---

## 10. Uniformity in every even target

The exact product identities, the collar support estimates, and the crude `mathfrak S(N)<<log^2N` bound are uniform in every even `N>=4` after enlarging absolute constants for finitely many small targets.

For the BC extension, fix `K`, the smooth partition architecture, and a compact exponent region with fixed margin `delta`. Bettin–Chandee's theorem has no almost-all-target restriction and requires no coprimality between `N/g` and the modulus variables beyond the already extracted `(a_0,c_0)=1`. The sum over `g|N` is the same divisor aggregation audited in G165/G166 and is absorbable inside the fixed power margin.

Hence the resulting asymptotic estimate is uniform in the even target `N` for all sufficiently large `N`. Finitely many smaller `N` may be absorbed into the implied constant. There is no exceptional set of even targets.

---

## 11. What is proved and what remains open

### Proved / repaired

1. **Ordinary `d>1` endpoint lemma:**
   \[
   x\le N/L^K\ \text{or}\ y\le N/L^K
   \quad\Longrightarrow\quad
   O(N/L^{K-1})
   \]
   after full product-side recombination.

2. **Complete Route086 endpoint lemma including the centered atom:**
   \[
   O(N/L^{K-3})
   \]
   with the crude self-contained singular-series bound used above. Thus arbitrary fixed logarithmic saving follows by taking fixed `K` large enough.

3. **Polylog-share Route088 off-zero extension:** if both additive shares are at least `L^{-K}` and the factor exponents lie in a compact fixed-power-saving Route088 region, all new losses are `L^{O_K(1)}` and the original `N`-power saving survives.

### Still open / not claimed

- exponent transition collars where the BC margin tends to zero;
- the strict high-high/off-diagonal region outside Route088's certified exponent set;
- the macroscopic/interior `d=1` centered atom and its global coupling to the ordinary Goldbach minor;
- independent certification of the complete Route091 zero-mode Perron/recombination argument;
- any Goldbach closure.

---

## Final classification

**Route092 should be promoted only in repaired form.** Its central conclusion is correct, but the exact theorem statement should say:

> Full product collars are removed before factor localization. On the ordinary `d>1` part this is the exact `Lambda*Lambda` collar. The `d=1` centered atom contributes an additional endpoint term, which is also arbitrary-logarithmically small by support size and a crude uniform polylog bound for `mathfrak S(N)`. After this physical endpoint deletion, Route088's off-zero lemma extends uniformly to additive shares `>=log^{-K}N` on every fixed-margin compact BC exponent region, with explicit share losses no worse than `P^{-7/20}` and `P^{-1/2}`, `P=(AB/N)(CD/N)`. Local zero modes are still retained and require separate global recombination.

So the hostile verdict is:

\[
\boxed{\text{ROUTE092 SURVIVES WITH A CENTERED-ATOM REPAIR.}}
\]

Goldbach remains open.
