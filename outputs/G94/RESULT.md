# G94 RESULT — sharp full-strip excision coefficient versus the joint squarefree margin

Date: 2026-08-29

Status: **[hostile quantitative audit; obstruction to a uniform fixed-width excision certificate, not a proof of Goldbach and not an impossibility theorem for stronger future input]**.

## Verdict

Route056's exact composite-sector cancellation is valid, and Route057 correctly makes the polylog-balanced `Omega=3` core negligible. But extending that deletion across a **fixed positive-width** Wu residual-`P1` internal factor strip changes the price to the global `N/log N` scale.

For an internal exponent interval

\[
I=[a,b]\subset[g,1/4],
\qquad
 g=\frac12-\frac3{11.49}=0.2389033942558747\ldots,
\]

and a fixed root packet `R` in

\[
x=\frac{p_1p_2}{\sqrt N},
\qquad
y=\frac{p_3}{\sqrt N},
\]

let

\[
J(I)=\int_a^b\frac{du}{u(1/2-u)},
\qquad
V_R=\iint_R1_{xy<1}\,dx\,dy.
\]

The standard residue-uniform two-linear-form Selberg/Brun bound gives the sharp coefficient available from the checked classical interface:

\[
\boxed{
A_{I,R}(N)
\le
\bigl(8V_RJ(I)+o(1)\bigr)
\mathfrak S(N)\frac N{\log N}
+N^{1/2+o(1)}.
}
\tag{1}
\]

Here `A_{I,R}` is the positive Route056 low-side price

\[
A_{I,R}(N)
=\sum_{p_1p_2p_3\in B_{I,R}}
\log(p_1p_2)\,\Lambda(N-p_1p_2p_3).
\]

The exact ordering `p1<p2` is already incorporated in `u<=1/4`; there is **no extra factor `1/2`**.

The correct global comparison is not with Route010's dyadic constant `2e^gamma log2`. Dividing the Route008 reserve and (1) by `mathfrak S(N)N/log N` gives the like-normalized inequality

\[
\boxed{
8V_RJ(I)<(1-\mathcal A(N))\log N.
}
\tag{2}
\]

On the even primorial sequence the right side is

\[
(1-\mathcal A(N))\log N
\sim\frac1{\log\log N}\to0.
\tag{3}
\]

Therefore **no positive fixed width can be certified uniformly over all support patterns by Route056 + the checked standard two-form upper sieve + Routes008/010/014.** The optimal uniform *fixed* width is zero. This does not prove that the actual excision price exceeds the reserve on primorial targets; it proves that the present rigorous upper/lower bounds do not leave a uniform positive gap.

## 1. Exact internal factor coefficient

PNT and partial summation give, for `D=p1p2~sqrt N`, the ordered semiprime density

\[
\frac{J(I)}{\log N}\,dD,
\]

where

\[
\boxed{
J([a,b])
=2\log\frac{b(1/2-a)}{a(1/2-b)}.
}
\tag{4}
\]

For the whole Wu interval,

\[
\boxed{
J_0
=2\log\frac{1/2-g}{g}
=0.17766242741323085\ldots .
}
\tag{5}
\]

The full interval width itself is

\[
1/4-g=0.011096605744125299\ldots .
\]

## 2. Selberg constant and singular factor

For fixed primitive `D=p1p2`, the two forms are

\[
t,\qquad N-Dt.
\]

The checked Vaughan Selberg-sieve normalization gives

\[
\#\{t:\ t,N-Dt\text{ prime}\}
\le(8+o(1))C_D(N)\frac{L_D}{(\log\sqrt N)^2},
\]

with

\[
C_D(N)=C_2\prod_{\ell\mid DN,\ell>2}\frac{\ell-1}{\ell-2}.
\]

Since `D` has only the two large primes `p1,p2>=N^g`,

\[
\boxed{
C_D(N)=\left(\frac12+o(1)\right)\mathfrak S(N)
}
\tag{6}
\]

uniformly on the primitive strip. Restoring

\[
\log D=(1/2+o(1))\log N,
\qquad
\Lambda(N-Dt)\le\log N
\]

turns the fixed-`D` bound into

\[
(8+o(1))\mathfrak S(N)L_D.
\]

Summing over ordered semiprimes produces (1). Proper reflected prime powers and `(D,N)>1` degeneracies are `N^{1/2+o(1)}` and do not alter the `N/log N` coefficient.

Wu's `7.8209` and Li's `S_11` constants do **not** replace the `8` here: those results use additional Goldbach/switching structure not proved uniformly for the moving coefficient `D=p1p2` with the Route006 weighted physical endpoint.

## 3. Exact product-cutoff volume

The notation `p1p2~sqrt N, p3~sqrt N` does not by itself specify one decimal constant. The correct coefficient depends on the normalized root packet through `V_R`.

For a same-dyadic square

\[
R_h=(h,2h]^2,
\]

the exact area under `xy<1` is

\[
\boxed{
V(h)=
\begin{cases}
h^2,&0<h\le1/2,\\
1-3h^2+\log(4h^2),&1/2<h\le1/\sqrt2,\\
h^2-1-2\log h,&1/\sqrt2<h<1,\\
0,&h\ge1.
\end{cases}}
\tag{7}
\]

Thus:

- G79's model self-reciprocal square `H=sqrt N/2` has `V=1/4`, so the **full-strip** coefficient is
  \[
  \boxed{8(1/4)J_0=2J_0=0.3553248548264617\ldots .}
  \tag{8}
  \]
- For a same-dyadic block containing `sqrt N`, `h in (1/2,1]`; the allowed area is maximized at `h=1/sqrt3`, with
  \[
  V_{\max}=\log(4/3),
  \]
  giving the phase-uniform full-strip upper coefficient
  \[
  \boxed{
  8\log(4/3)J_0
  =0.40888236252041865\ldots .}
  \tag{9}
  \]

These numbers multiply `mathfrak S(N)N/log N`; they are not dyadic `N/log^2N` constants.

## 4. Like-normalized Route008/010 comparison

Route056 deletes the selected composite sector pointwise across low/high divisors, so its analytic price is subtracted from the global positive base. The base is

\[
B(N)
=\mathfrak S(N)(1-\mathcal A(N))N+o(N/\log N)
\]

at the scale relevant here.

Hence the singular factor must be compared on both sides. Equation (2) is the correct condition:

\[
8V_RJ(I)<\beta(N),
\qquad
\beta(N):=(1-\mathcal A(N))\log N.
\]

For

\[
N_y=2\prod_{3\le p\le y}p,
\]

Routes008/010 give

\[
\mathfrak S(N_y)\sim e^\gamma\log y,
\quad
1-\mathcal A(N_y)\sim\frac1{y\log y},
\quad
\log N_y\sim y,
\]

so

\[
\boxed{
\beta(N_y)\sim\frac1{\log y}
\sim\frac1{\log\log N_y}.
}
\tag{10}
\]

This is the decisive normalization. A fixed-width strip has a fixed positive `J(I)` and therefore a fixed positive left side of (2), whereas the worst-support right side tends to zero.

Equivalently, Route010 supplies only about `e^gamma N/log N` in absolute global reserve on primorial-like support while the standard full-strip sieve bound is a positive constant times

\[
\mathfrak S(N)N/\log N
\asymp e^\gamma\log\log N\,N/\log N.
\]

This is why a raw `mathfrak S(N)`-weighted physical bound cannot be compared to `2e^gamma log2` and declared safe.

## 5. Fixed-width decision

Let `I` have any fixed width `delta>0` inside `[g,1/4]`, and let the chosen root packet have fixed positive area `V_R>0`. Then `J(I)>0` is fixed. By (10), the present sufficient condition (2) fails on sufficiently dense/primorial support.

Therefore:

\[
\boxed{
\text{largest uniformly certifiable fixed width from the current machinery}=0.
}
\tag{11}
\]

This conclusion is intentionally narrower than an impossibility theorem. G89's varying-target PNT construction proves that fixed-width strips genuinely attain `N/log N` scale on infinitely many even targets, but it does not prove those large-price targets are simultaneously the support patterns minimizing Route010's reserve, still less that they are Goldbach counterexamples.

## 6. Optimal shrinking substrip

For fixed width, the cheapest placement is adjacent to the balanced endpoint. Indeed

\[
f(u)=\frac1{u(1/2-u)}
\]

is strictly decreasing on `(g,1/4]`. Thus the optimal width-`delta` interval is

\[
I_\delta=[1/4-\delta,1/4].
\]

Its exact cost integral is

\[
\boxed{
J_\delta
=2\log\frac{1+4\delta}{1-4\delta}
=16\delta+O(\delta^3).
}
\tag{12}
\]

Route010 gives uniformly

\[
\mathfrak S(N)(1-\mathcal A(N))
\ge(e^\gamma-o(1))/\log N.
\]

The same support-product exchange/Mertens argument that identifies primorial extremizers gives

\[
\mathfrak S(N)\le(e^\gamma+o(1))\log\log N.
\]

Consequently

\[
\beta(N)\ge\frac{1-o(1)}{\log\log N}.
\]

If a fixed fraction `epsilon>0` of the worst-case reserve is to remain after excision, it is sufficient that

\[
8V_RJ_\delta\le\frac{1-\epsilon}{\log\log N}.
\]

Solving exactly gives

\[
\boxed{
\delta_{\rm safe}(N;V_R,\epsilon)
=
\frac14\tanh\!\left(
\frac{1-\epsilon}{32V_R\log\log N}
\right)
\sim
\frac{1-\epsilon}{128V_R\log\log N}.
}
\tag{13}
\]

For `V_R=1/4`,

\[
\boxed{
\delta_{\rm safe}
\sim\frac{1-\epsilon}{32\log\log N}.
}
\tag{14}
\]

For a root-containing same-dyadic square uniformly over dyadic phase, use `V_R<=log(4/3)`:

\[
\boxed{
\delta_{\rm safe}
\sim
\frac{0.0271567148\ldots(1-\epsilon)}{\log\log N}.
}
\tag{15}
\]

Thus a shrinking endpoint-adjacent substrip of order `1/loglog N` is the maximal scale that the present worst-support constant bookkeeping certifies. Any fixed positive width is asymptotically outside that budget.

## 7. Route014 does not change the uniform verdict

Route014 can make the reserve much larger when the least missing prime `q` is early; on such support-restricted subsequences a fixed-width strip can become affordable after a separate constant comparison.

But the uniform problem includes dense/primorial-like support, for which the Route014 refinement returns to the Route010 worst scale. Hence it cannot produce a positive all-support fixed width.

## 8. Audit disposition

| Question | G94 disposition |
|---|---|
| Route056 exact composite-sector deletion | **valid** |
| Route057 polylog-balanced core cost `o(N/log N)` | **compatible; no contradiction** |
| Full fixed Wu `u`-strip retains little-o price | **false by scale; G89 obstruction confirmed** |
| Ordered semiprime integral | **`J_0=0.177662427413...`; no extra `1/2`** |
| Generic moving-`D` Selberg factor | **`8 C_D(N)`, with `C_D=(1/2+o(1))mathfrak S(N)`** |
| Product cutoff can be ignored in sharp constant | **no; use `V_R`** |
| One universal decimal follows from `~sqrt N` alone | **no; root packet must be specified** |
| Model `H=sqrt N/2` full-strip coefficient | **`0.355324854826... * mathfrak S(N)` in `N/log N` units** |
| Root-containing same-dyadic phase-uniform coefficient | **`<=0.408882362520... * mathfrak S(N)` in `N/log N` units** |
| Compare these numbers to `2e^gamma log2` | **invalid normalization** |
| Correct normalized reserve | **`(1-A(N))log N`** |
| Positive fixed-width substrip uniformly certified | **no** |
| Optimal fixed width | **0** |
| Optimal certifiable shrinking width | **endpoint-adjacent, `Theta(1/loglog N)`; (13)** |
| Goldbach conjecture | **open** |

## 9. Strategic consequence

The full fixed-exponent canonical `Omega=3` strip should **not** be promoted to Route057-style unconditional negligible excision. The exact Route056 algebra remains useful, but the selected excisable family must be thin enough that its ordered internal factor integral itself shrinks with `N` (or must exploit support-dependent information/cancellation stronger than the standard positive two-form upper sieve).

The quantitatively optimal easy extension of Route057 from the balanced endpoint is an endpoint-adjacent strip of width `O(1/loglog N)` in `u`, not any fixed-width interval. A genuine fixed-width extension would require new input that couples the sector price to the missing-prime/support structure or produces signed cancellation before the positive upper-sieve loss is paid.
