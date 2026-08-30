# G82 RESULT — G80's PNT averaging obstruction is valid; G81 conflates uniform failure with the harder fixed-target problem

Date: 2026-08-29
Durable child: `goldbach-g82-260829`
Logical session: `s_fcb3b5f6e8d4b92193bf025f`

**Status: G80 obstruction verified, with one minor infinitude detail made explicit. The isolated Route053 canonical `Omega=3` low-complement physical remainder is not uniformly `o(N/log^2 N)` over even `N`. This does not prove a fixed-target lower bound for every `N`, does not address the hypothetical Goldbach-counterexample subsequence, and is not a proof of Goldbach.**

No Lean/lake command was run. No push was performed. This child wrote only under `outputs/G82/`.

## Executive verdict

I independently reconstructed the Route053 low-complement object, checked the canonical Wu/Route006 support, exact moving endpoint, order, squarefreeness, coprimality, sign, local singular factor, every summation reindexing in G80's average, the PNT constants, and the deduction of infinitely many distinct even targets.

The result is:

\[
\boxed{\text{G80's all-even-}N\text{ PNT obstruction is mathematically correct.}}
\]

For the exact isolated canonical low physical remainder

\[
L_{\rm low}(N)
=-\sum_{\mathcal C(N)}
\Lambda(N-p_1p_2p_3)\log p_3,
\]

there is an absolute constant `c>0` and infinitely many distinct even integers `N` such that

\[
\boxed{
L_{\rm low}(N)\le -c\frac{N}{(\log N)^2}.
}
\]

A conservative explicit choice such as `c=10^{-6}` is available after taking the targets sufficiently large; the box calculation itself gives an asymptotic pigeonhole coefficient about `1.58e-5` in `X/log^2 X` units.

Thus

\[
\boxed{
L_{\rm low}(N)\ne o\!\left(\frac{N}{(\log N)^2}\right)
\quad\text{uniformly/asymptotically over even }N.
}
\]

The only repair needed in G80 is expository rather than substantive: to make “infinitely many distinct `N`” syntactically airtight, take a disjoint geometric sequence of averaging scales, e.g. `X_j=2^j`.

This also resolves the apparent conflict with G81. G81 correctly observes that present fixed-target sieve/AP technology does not prove a main-scale lower bound for an arbitrary prescribed `N`. But its conclusion that the uniform little-`o` statement is “not mathematically refuted” is incorrect. A uniform all-even little-`o` is refuted by one infinite sequence of even targets with normalized magnitude bounded away from zero; G80's PNT average supplies exactly such a sequence.

---

## 1. Exact low-complement object

On squarefree Route006 support write

\[
m=N-n=kd.
\]

The physical ordered factorization `(k,d)` has coefficient

\[
-\mu(d)\log d,
\]

and the exact triangular moving endpoint is equivalent to

\[
d>\alpha,
\qquad
\alpha=\frac{\sqrt N}{(\log N)^L}.
\]

Take the canonical ordered three-prime complement

\[
m=p_1p_2p_3,
\qquad p_1<p_2<p_3.
\]

In the Route053 critical sector both

\[
p_1p_2>\alpha,
\qquad p_3>\alpha.
\]

### Mutual-high pair

The two reciprocal root factorizations are

\[
(k,d)=(p_3,p_1p_2),
\qquad
(k,d)=(p_1p_2,p_3),
\]

with coefficients

\[
-\log(p_1p_2),
\qquad
+\log p_3.
\]

Hence the exact Route053 mutual-high coefficient is

\[
\log\frac{p_3}{p_1p_2}.
\]

### Low complementary moduli

The other high-divisor factorizations have

\[
k=1,p_1,p_2.
\]

Their coefficients are respectively

\[
+\log(p_1p_2p_3),
\quad
-\log(p_2p_3),
\quad
-\log(p_1p_3).
\]

Thus

\[
\boxed{
\log(p_1p_2p_3)-\log(p_2p_3)-\log(p_1p_3)
=-\log p_3.
}
\]

Therefore, after the **whole** root-block centered mean is handled before factor restriction, the isolated canonical low physical remainder is exactly

\[
\boxed{
L_{\rm low}(N)
=-\sum_{\mathcal C(N)}
\Lambda(N-p_1p_2p_3)\log p_3.
}
\tag{1}
\]

No Wu one-sided certificate is multiplied by a signed Route006 weight, and no factor-restricted centered mean is invented. Equation (1) is a physical-term identity.

The complete fixed-`m` high-divisor coefficient remains

\[
\log\frac{p_3}{p_1p_2}-\log p_3
=-\log(p_1p_2),
\]

so Route053 transports the derivative rather than annihilating it.

---

## 2. Exact canonical support of the PNT family

Let `X` be large and choose primes independently in

\[
\begin{aligned}
I_1&=[0.60X^{1/4},0.61X^{1/4}],\\
I_2&=[0.70X^{1/4},0.71X^{1/4}],\\
I_3&=[0.45X^{1/2},0.46X^{1/2}],\\
I_q&=[1.00X,1.01X].
\end{aligned}
\]

Set

\[
m=p_1p_2p_3,
\qquad N=m+q.
\]

Then

\[
0.189X\le m\le0.199226X
\]

and

\[
\boxed{
1.189X\le N\le1.209226X.
}
\tag{2}
\]

All support checks survive hostile inspection.

### Parity, order and squarefreeness

For large `X`, all selected primes are odd, hence `N` is even. The boxes are disjoint and satisfy

\[
p_1<p_2<p_3,
\]

so `m` is squarefree and its labeling is the canonical ordered labeling.

### Wu/U7 lower-factor condition

The relevant lower exponent from the canonical Wu geometry is

\[
g=\frac12-\frac3{11.49}
=0.238903394256\ldots .
\]

Since

\[
\frac14-g=0.011096605744\ldots>0,
\]

the selected `p1` exceeds `N^g` by a fixed power for all sufficiently large `X`. The ordered U7 upper inequality

\[
p_2<(N/p_1)^{1/2}
\]

also holds with power room: its right side is on the `X^{3/8}` scale while `p2` is only `X^{1/4}`.

Thus these boxes really lie in the stable canonical support; they are not merely exponent-level lookalikes.

### Exact root band

We have

\[
p_1p_2\in[0.42,0.4331]\sqrt X,
\qquad
p_3\in[0.45,0.46]\sqrt X.
\]

Because `N\asymp X`, both are eventually larger than

\[
\alpha(N)=\frac{\sqrt N}{(\log N)^L}
\]

and smaller than

\[
K=\frac{N}{\alpha}=\sqrt N(\log N)^L.
\]

Hence both reciprocal root orientations are actual Route006 terms.

### Exact low moving endpoints

For the low complementary moduli `k=1,p1,p2`, the corresponding high divisors are

\[
p_1p_2p_3\asymp X,
\quad
p_2p_3\asymp X^{3/4},
\quad
p_1p_3\asymp X^{3/4}.
\]

Each exceeds `alpha(N)` by a power. So the exact triangular moving endpoint does not thin or remove the low remainder.

### Primitive sector and proper reflected prime

Since

\[
q>X>m,
\]

we have

\[
(m,N)=(m,m+q)=(m,q)=1.
\]

Thus the constructed family lies in the primitive sector and

\[
N-m=q
\]

is an ordinary proper prime.

Finally,

\[
1.039021\ldots
\le\frac{p_3}{p_1p_2}
\le1.095238\ldots .
\]

So the mutual-high coefficient is uniformly `O(1)` on this family while the low coefficient is

\[
-\log p_3=-(1/2+o(1))\log X.
\]

---

## 3. Singular factor: correct, but irrelevant to the averaging lower bound

For fixed

\[
A=p_1p_2,
\]

consider the two prime forms

\[
L_1(t)=t,
\qquad
L_2(t)=N-At.
\]

On `(A,N)=1`, the local root count is

- `rho(2)=1`;
- for odd `ell` not dividing `AN`, `rho(ell)=2`;
- for odd `ell|AN`, `rho(ell)=1`.

Hence the ordinary two-form singular series is

\[
\boxed{
\mathfrak S(A,N)
=2C_2
\prod_{\substack{\ell\mid AN\\\ell>2}}
\frac{\ell-1}{\ell-2},
}
\tag{3}
\]

where

\[
C_2=\prod_{\ell>2}
\left(1-\frac1{(\ell-1)^2}\right).
\]

This confirms G80's local calculation. It also explains why the direct fixed-target two-dimensional upper sieve naturally lands at the `N/log^2N` scale, rather than producing a spare logarithm.

But equation (3) plays **no role** in the PNT obstruction. G80 does not assume a Hardy–Littlewood prime-pair asymptotic. It varies `N` and defines `N` from four independent primes, so the lower bound below is obtained by direct counting and the ordinary PNT.

---

## 4. The average over N: the reindexing is legal

From (1),

\[
-L_{\rm low}(N)
=\sum_{\mathcal C(N)}
\Lambda(N-p_1p_2p_3)\log p_3
\ge0.
\]

Now sum over the even targets in (2) and restrict to the selected prime boxes. Every selected quadruple gives a legal canonical term with

\[
N=p_1p_2p_3+q
\]

and weight

\[
(\log p_3)(\log q)>0.
\]

Therefore

\[
\sum_{\substack{1.189X\le N\le1.209226X\\N\ {m even}}}
(-L_{\rm low}(N))
\]

is at least

\[
\#I_1\,\#I_2
\left(\sum_{p_3\in I_3}\log p_3\right)
\left(\sum_{q\in I_q}\log q\right).
\tag{4}
\]

There is no illegal multiplicity issue.

- Different triples producing the same `N` are different summands of `L_low(N)` and must add.
- For fixed `(N,p1,p2,p3)`, the prime `q=N-p1p2p3` is uniquely determined, so the same summand is not counted twice.
- All sums are finite; the reindexing needs no convergence theorem.
- Nonnegativity means restricting to the selected boxes gives the inequality in the correct direction.

This is the critical point missed by the fixed-target objection: varying `N` removes the need to prove prime-pair positivity for any preassigned target.

---

## 5. PNT constants independently recomputed

The fixed-ratio prime number theorem gives

\[
\#I_1
=(0.04+o(1))\frac{X^{1/4}}{\log X},
\]

because the width is `0.01X^{1/4}` and

\[
\log(X^{1/4})=\tfrac14\log X.
\]

Likewise

\[
\#I_2
=(0.04+o(1))\frac{X^{1/4}}{\log X}.
\]

Using the Chebyshev theta form of PNT,

\[
\sum_{p_3\in I_3}\log p_3
=(0.01+o(1))X^{1/2},
\]

and

\[
\sum_{q\in I_q}\log q
=(0.01+o(1))X.
\]

Insert these in (4):

\[
\boxed{
\sum_N(-L_{\rm low}(N))
\ge(1.6\times10^{-7}+o(1))
\frac{X^2}{(\log X)^2}.
}
\tag{5}
\]

The interval (2) has length

\[
0.020226X,
\]

hence contains at most

\[
(0.010113+o(1))X
\]

even integers. Pigeonhole therefore gives an even `N` with

\[
\boxed{
-L_{\rm low}(N)
\ge(1.582122\ldots\times10^{-5}+o(1))
\frac{X}{(\log X)^2}.
}
\tag{6}
\]

Because `N\le1.209226X` and `log N/log X->1`, equation (6) yields some fixed absolute `c>0` such that

\[
L_{\rm low}(N)
\le-c\frac{N}{(\log N)^2}.
\]

The leading conversion would still leave about `1.31e-5` before shrinking for the `o(1)` terms, so `c=10^{-6}` is a safe concrete choice for all sufficiently large selected scales.

No numerical error was found in G80's averaging constant.

---

## 6. Infinitely many distinct even N: explicit repair

G80 wrote that, since `X` tends to infinity, the argument gives infinitely many distinct `N`. The intended inference is correct, but a hostile proof should explicitly prevent the possibility of reusing targets across overlapping averaging intervals.

Take

\[
X_j=2^j.
\]

The target interval at scale `X_j` is

\[
[1.189X_j,1.209226X_j].
\]

These intervals are pairwise disjoint. In fact the minimal geometric separation needed is only

\[
\frac{1.209226}{1.189}
=1.0170109\ldots .
\]

For every sufficiently large `j`, the PNT argument supplies an even `N_j` in the `j`-th interval satisfying the main-scale negative bound. Hence the `N_j` are distinct and tend to infinity.

Therefore

\[
\boxed{
\limsup_{\substack{N\to\infty\\N\ {m even}}}
\frac{-L_{\rm low}(N)(\log N)^2}{N}>0.
}
\tag{7}
\]

Equation (7) is exactly the negation needed to kill a uniform all-even little-`o` claim.

---

## 7. Resolution of G80 versus G81

G81 contains two different assertions, and they must be separated.

### G81 assertion that is correct

For an **arbitrary fixed prescribed target `N`**, after fixing `p1,p2` one faces simultaneous primality of

\[
p_3,
\qquad
N-p_1p_2p_3.
\]

The checked Titchmarsh, BFI/Fouvry–Radziwill, Maynard II/III, Li, Wu/Chen and large-sieve interfaces do not supply a uniform main-scale *lower bound* for this exact fixed-target prime-pair cell. G81's theorem-interface audit is useful and essentially correct on that point.

### G81 assertion that is incorrect

G81 then says that the statement

\[
L_{\rm low}(N)=o(N/\log^2N)
\]

is “not mathematically refuted.” If this means the all-even asymptotic/uniform statement attacked by G80, that is false.

A claim

\[
L_{\rm low}(N)=o(N/\log^2N)
\quad(N\to\infty,\ N\ {m even})
\]

requires the normalized ratio to tend to zero along **every** sequence of even targets. Equation (7) supplies an infinite sequence along which its magnitude stays bounded below by a positive constant.

So:

\[
\boxed{
\text{G81 conflates failure to prove a lower bound for each fixed target with failure to refute a uniform little-o.}
}
\]

The first is hard and remains open. The second is already refuted by averaging.

---

## 8. What the obstruction does and does not say

### Proved

1. The Route053 low complementary terms `k=1,p1,p2` combine exactly to `-log p3`.
2. G80's selected prime boxes lie in the genuine canonical ordered/root/moving-endpoint support for all sufficiently large scales.
3. Their primitive/coprime/proper-prime conditions hold automatically.
4. The finite average over `N` is legally reindexed; tuple collisions do not invalidate it.
5. Ordinary PNT yields a positive main-scale total mass.
6. Pigeonhole plus disjoint scales yields infinitely many distinct even `N` with
   \[
   L_{\rm low}(N)\le-cN/\log^2N.
   \]
7. Therefore the isolated low physical remainder is **not uniformly negligible**.

### Not proved

1. No lower bound of this scale is proved for **every** large even `N`.
2. No lower bound is proved for an arbitrary prescribed target.
3. No statement is proved specifically on a hypothetical sequence of Goldbach counterexamples.
4. The small averaging constant is not a parent-facing sharp universal constant and does not exceed the Route010/014 witness threshold
   \[
   2e^\gamma\log2=2.4690906498\ldots .
   \]
5. No impossibility theorem is proved for cancellation between this low remainder and other signed physical sectors.
6. Goldbach remains open.

This distinction is essential. The PNT construction is an **average obstruction to an unconditional uniform deletion strategy**, not a fixed-target prime-pair theorem and not evidence that any of the constructed targets are Goldbach counterexamples.

---

## 9. Primary-source implications

The checked primary theorem interfaces are all consistent with this conclusion.

- **Wu:** the Chen/Wu certificate is one-sided; it cannot be signed-multiplied into Route006. Route053 must use its own exact physical involution.
- **Li's Chen refinement:** the numerical `1.30656` concerns a different unweighted switched sieve functional and cannot be substituted for the low Route006 derivative.
- **Huang–Li:** the whole unpartitioned root mean can be made tiny before physical reorganization, but this does not imply a factor-restricted centered cancellation.
- **Assing–Blomer–Li:** very strong shifted prime/divisor error terms coexist with a nonzero main term; strong distribution does not erase natural physical density.
- **Fouvry–Radziwill:** strong centered `Omega=k`, `k>=2`, distribution does not solve the prime-quotient main density.
- **Maynard II / Runbo Li 2026:** flexible/factorable modulus results have the wrong fixed-residue interface for a growing Goldbach target.
- **Maynard III:** obtains residue uniformity but requires modulus divisor geometry absent from a balanced rough `p1p2` semiprime.
- **Iwaniec prime-modulus large sieve:** its true-order logarithmic gains require rough support or a crop and control quadratic fluctuation, not the sign-definite physical main mass in (1).
- **Lichtman:** published Goldbach constants such as `3.3907` belong to a larger sieve functional and are not constants for this isolated remainder.

No checked source invalidates the elementary PNT averaging obstruction.

---

## 10. Parent-facing consequence

Route053 remains a genuine structural improvement: it turns the dangerous mutual-high residual-`P1` derivative into

\[
\log(p_3/(p_1p_2)),
\]

which is `O(1)` on self-reciprocal boxes such as the explicit G80 family.

But the full derivative reappears in the low complementary moduli as

\[
-\log p_3.
\]

G82 now certifies that this low piece cannot be disposed of by an unconditional theorem of the form

\[
L_{\rm low}(N)=o(N/\log^2N)
\]

for all large even `N`.

Therefore the parent route should **retire the isolated-low-remainder little-o target**. Any viable continuation must instead do at least one of the following:

- preserve signed cancellation with a larger collection of physical sectors;
- exploit a genuinely counterexample-specific restriction not present for arbitrary even `N`;
- or prove a sharp one-sided bound for a larger reorganized functional whose constant fits the Route010/014 budget.

The PNT obstruction does not rule out those broader strategies.

## Bottom line

**G80 survives hostile audit.** Its four-independent-prime averaging argument is a legal and unconditional refutation of the all-even uniform little-`o` claim for the exact isolated Route053 canonical low-complement physical remainder. Order, squarefree support, Wu/U7 geometry, primitive support, moving endpoints, sign, singular factor, PNT constants and summation interchange all check out. The only missing detail was to make distinctness explicit by taking disjoint averaging scales, which is immediate.

**G81 is right about the harder fixed-target theorem interface, but wrong to use that difficulty to retract G80's uniform counterexample sequence.** The two statements are different.

This closes G82 as an obstruction certificate, not as a Goldbach proof.
