# G367 RESULT — spectral completion of the lower-prime Route139 residual is an almost-full-support no-go

Date: 2026-08-30
Durable child: `goldbach-g367-260830`
Status: **sharp theorem-interface no-go for the audited reciprocity/completion + Kuznetsov/DFI/spectral-large-sieve route. Goldbach remains OPEN.**

## Executive verdict

The Route139 lower-prime residual does **not** acquire useful sparse spectral structure merely by retaining the signed coefficient `kappa(r)` through completion.

For a fixed reduced modulus `a` and residual block of width `R<a`, exact completion gives

\[
\sum_{r\sim R}\kappa(r)W(r/R)e_a(L\bar r)
=
\frac1a\sum_{h\bmod a}B_a(h)S(h,L;a),
\]

with

\[
B_a(h)=\sum_{r\sim R}\kappa(r)W(r/R)e_a(-hr).
\]

Two exact facts then force the obstruction:

1. **Parseval energy**
   \[
   \sum_{h\bmod a}|B_a(h)|^2
   =a\sum_{r\sim R}|\kappa(r)W(r/R)|^2
   =aR^{1+o(1)}.
   \]
2. **Almost-full support**: if the original residual block has width `D=O(R)<a` and is not identically zero, then
   \[
   |\{h\bmod a:B_a(h)\ne0\}|\ge a-D=a-O(R).
   \]

The second statement follows because `B_a(h)` is, up to a monomial factor, a nonzero polynomial of degree at most `D` evaluated on all `a` distinct `a`-th roots of unity.

Thus the completed coefficient is not a sparse dual object: in the lower-prime H5 geometry it is provably nonzero at almost every dual frequency.

The strongest current audited spectral/Kloosterman inputs do not overcome this:

- Pascadi's frequency-concentration large sieve sees the natural representing measure with total variation `R^{1+o(1)}`, while `||B_a||_2~(aR)^{1/2}`. At the critical scale this forces a `R^{1/2}` loss over the Parseval norm.
- Blomer–Pascadi's 2026 general fixed-modulus complete-Kloosterman theorem has an explicit term `M^{1/15}/c^{1/15}`. With the completed dual length `M=c=a`, its saving factor is at least `1`; therefore it gives no positive-power gain in this geometry.
- Pascadi's 2026 modulus-dependent Kloosterman average allows coefficients depending on the modulus only through a common-divisor/envelope framework. The hostile Route139 family contains a surviving common-divisor `q=1` stratum; there the theorem has no structural saving and the fixed envelope for `B_a` costs the missing `sqrt(R)` factor.
- Additive reciprocity moves the reciprocal modulus from `a` to `pr`, but then the rough prime × `kappa(r)` arithmetic weight sits on the Kloosterman modulus family. Completing the `a`-variable produces another almost-full dual array. The same obstruction is relocated, not removed.

At the first live H5 root point

\[
\alpha=\frac12,
\qquad
\beta=\frac{10}{19},
\]

even the optimistic fixed-modulus complete-Kloosterman normalization gives exponent

\[
\boxed{
E_{\rm fixed\,mod}
=\frac32\alpha+\frac12\beta
=\frac{77}{76}>1.
}
\]

So the audited spectral completion route misses the required `o(N/log N)` scale by a fixed power already at the Bettin–Chandee boundary.

This is a theorem-interface no-go, not a lower bound for the original Goldbach sum and not a proof that no future spectral method can work.

---

## 1. Route139 lower-prime object

After the hostile-certified Route125/139 gcd and square-part decomposition, a primitive lower-prime dyadic component contains reciprocal phases of the form

\[
e_{a}\!\left(K\overline{pr}\right),
\]

where

- `a~Q` is the reduced modulus;
- `p~P` is prime;
- `r~R` carries the signed coefficient `kappa(r)`;
- the fixed even Goldbach target `N` enters the numerator `K` but is never averaged;
- in the primitive squarefree layer `PR~M` at power level.

Baker's prime theorem is already known to save only sufficiently upper prime blocks. At the lower edge `P~Q^(1/2)`, restoring `r` absolutely gives the hostile exponent `alpha+beta`, so the live `alpha+beta>=1` region remains.

G367 asks whether keeping `kappa(r)` signed until a spectral transform can improve this.

## 2. Exact completion lemma

Fix all variables except `r`. Put

\[
c_r=\kappa(r)W(r/R),
\qquad
T_a(L)=\sum_r c_r e_a(L\bar r).
\]

Define

\[
B_a(h)=\sum_r c_r e_a(-hr).
\]

Fourier inversion on `Z/aZ` gives

\[
\boxed{
T_a(L)
=\frac1a\sum_{h\bmod a}B_a(h)S(h,L;a),
}
\tag{2.1}
\]

where

\[
S(h,L;a)=\sum_{x\bmod a\atop(x,a)=1}e_a(hx+L\bar x).
\]

This is exact. Finite numerical checks for several prime moduli agreed to approximately `1e-13`.

**Classification:** `proved_lemma`.

## 3. Parseval and the loss of signed residual cancellation

When the original residual interval has width `<a`, no two supported integers collide modulo `a`. Parseval therefore gives

\[
\boxed{
\sum_{h\bmod a}|B_a(h)|^2
=a\sum_r|c_r|^2.
}
\tag{3.1}
\]

For a nonzero standard dyadic block,

\[
\sum_r|c_r|^2=R^{1+o(1)},
\]

so

\[
\boxed{
\|B_a\|_2=(aR)^{1/2+o(1)}.
}
\tag{3.2}
\]

Thus ordinary spectral `L2` treatment sees the full energy of the residual family. The `kappa` signs have not disappeared algebraically, but once the theorem sees only `||B_a||_2`, they no longer provide a gain over generic signed data of the same energy.

**Classification:** `proved_lemma`.

## 4. Stronger support theorem

Suppose the original block lies in an interval `[r_0,r_0+D]` with `D<a`. Define

\[
P(z)=\sum_r c_r z^{r-r_0}.
\]

Then

\[
B_a(h)=e_a(-hr_0)P(e_a(-h)).
\]

If the block is not identically zero, `P` is a nonzero polynomial of degree at most `D`. The values `e_a(-h)`, `h mod a`, are `a` distinct complex numbers. A nonzero degree-`D` polynomial has at most `D` roots. Hence

\[
\boxed{
|\operatorname{supp}B_a|
\ge a-D.
}
\tag{4.1}
\]

For a dyadic residual width `D=O(R)<a`,

\[
\boxed{|\operatorname{supp}B_a|=a-O(R).}
\tag{4.2}
\]

This turns the usual informal statement “completion creates a full dual variable” into an exact theorem: the completed `kappa` coefficient is **almost full support**.

**Classification:** `proved_lemma`.

## 5. Pascadi frequency-concentration test

Primary source: Alexandru Pascadi, *Large sieve inequalities for exceptional Maass forms and the greatest prime factor of n^2+1*, arXiv:2404.04239, theorem source label `thm:large-sieve-freq-concentration`.

Write

\[
B_a(h)=\int e(h\xi)\,d\mu_a(\xi),
\qquad
\mu_a=\sum_r c_r\delta_{-r/a}.
\]

Then

\[
|\mu_a|(\mathbb R/\mathbb Z)
=\sum_r|c_r|
=R^{1+o(1)}.
\]

At the critical spectral scale `q~N_h~a`, the theorem's size condition includes a term of order

\[
a^{1/2}|\mu_a|
=a^{1/2}R^{1+o(1)},
\]

whereas

\[
\|B_a\|_2=a^{1/2}R^{1/2+o(1)}.
\]

Therefore the natural measure representation is too expensive by

\[
\boxed{R^{1/2+o(1)}}.
\tag{5.1}
\]

This matches the source's explicit warning that Fourier-expanding a general sequence replaces its `L2` norm by roughly `sqrt(N)|mu|` unless the Fourier measure is highly concentrated.

The formal fact that `mu_a` has only `R` atoms is not enough: its total mass is `R`, and the actual dual sequence is almost full support by (4.2).

In addition, the sequence `B_a` varies with the geometric modulus `a`, so the fixed-level theorem is not directly a horizontal modulus-average theorem for this family.

**Verdict:** no useful Route139 lower-prime gain from this theorem interface.

## 6. Fixed-modulus complete-Kloosterman test

Primary source: Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311, theorem source label `thm:bilinear-forms-general`, §5.

Their general arbitrary-coefficient fixed-modulus theorem bounds

\[
\sum_{m\in I}\sum_{n\in J}\alpha_m\beta_nS(am,n;c)
\]

by

\[
\|\alpha\|\|\beta\|c^{1+o(1)}H(M,N,c),
\]

and the displayed `H` contains

\[
\frac{M^{1/15}+N^{1/15}}{c^{1/15}}.
\]

After exact residual completion, the first variable has full dual length

\[
M=a=c.
\]

Therefore

\[
\boxed{H(a,P,a)\ge1.}
\tag{6.1}
\]

So the theorem gives no positive-power improvement in this exact geometry.

Using the exact Parseval norm `||B_a||_2=(aR)^{1/2+o(1)}`, prime `L2` norm `P^{1/2+o(1)}`, and the `1/a` completion prefactor, an optimistic no-loss fixed-modulus use leaves per modulus

\[
(aRP)^{1/2+o(1)}.
\]

Restoring all `a~Q` moduli absolutely gives

\[
Q^{3/2}(RP)^{1/2}N^{o(1)}.
\]

In the primitive layer `RP~M`, writing `Q=N^alpha`, `M=N^beta`,

\[
\boxed{
E_{\rm fixed\,mod}
=\frac32\alpha+\frac12\beta.
}
\tag{6.2}
\]

At

\[
\alpha=\frac12,\qquad \beta=\frac{10}{19},
\]

\[
\boxed{
E_{\rm fixed\,mod}
=\frac34+\frac5{19}
=\frac{77}{76}>1.
}
\tag{6.3}
\]

Thus the current fixed-modulus theorem misses the first live H5 boundary by `N^(1/76)` at the power level.

This is not a lower bound for the original sum; it proves only that this theorem attachment does not establish the required saving.

## 7. Why ordinary horizontal Kuznetsov/DFI cannot simply sum over a

The Deshouillers–Iwaniec level-average large sieve, as restated in the primary Pascadi source under label `thm:large-sieve-level-avg`, gains from averaging levels while using a coefficient sequence independent of the varying level.

Here

\[
B_a(h)=\sum_r c_r e_a(-hr)
\]

depends explicitly and arithmetically on `a`. Therefore one cannot replace the outer absolute modulus sum in §6 by the standard D–I level average without changing the theorem's hypotheses.

That is the precise place where the hoped-for “Kuznetsov averages the moduli for free” shortcut fails.

## 8. Stronger 2026 modulus-dependent average still has a hostile q=1 layer

Primary source: Alexandru Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman sums*, arXiv:2511.08445 / GAFA 2026, source label `cor:MN-bilinear-forms-avg-c` (project pagination records this as Corollary 7.9).

This result does permit coefficient sequences depending on the Kloosterman modulus `c`, but requires domination by fixed envelopes and averages over moduli divisible by one fixed `q` with factorization data.

The Route139 reduced modulus family contains a hostile stratum with no nontrivial common divisor, i.e. `q=1`.

At `q=1`, the source's minimum has a constant term and therefore does not produce a structural power gain. Worse, a modulus-independent pointwise envelope for the completed coefficient has scale

\[
|B_c(h)|\le\sum_r|c_r|=R^{1+o(1)},
\]

so its envelope `L2` norm over a full `h` interval has size

\[
C^{1/2}R^{1+o(1)},
\]

instead of the exact per-modulus Parseval norm

\[
(CR)^{1/2+o(1)}.
\]

Again a factor `R^{1/2}` is lost.

Thus the stronger modulus-dependent theorem does not rescue the hostile `q=1` component.

## 9. Reciprocity test

For `(a,pr)=1`, additive reciprocity gives

\[
\boxed{
 e_a(K\overline{pr})
 =e_{pr}(-K\bar a)
 e\!\left(\frac{K}{apr}\right).
}
\tag{9.1}
\]

The final factor is archimedean and can be absorbed into smooth dyadic weights. The inverse phase is now modulo `pr`.

This does not remove the obstruction:

- completing the short `a` interval modulo `pr` creates another almost-full-support Fourier array by the polynomial-root argument;
- the Kloosterman geometric modulus now equals `pr`, so the modulus family carries both the prime restriction and the signed coefficient `kappa(r)`;
- ordinary Kuznetsov accepts a smooth geometric-modulus weight, not an arbitrary rough selector `c=pr` with signed factor `kappa(r)` for free;
- fixing `r` to obtain prime cofactors `p` exposes the prime modulus to available theorems only after the `r` sign has been externalized; restoring all `r` blocks absolutely recreates the Route139 loss.

So reciprocity transfers the arithmetic difficulty to the modulus side rather than cancelling it.

## 10. Recombining p and r does not create an existing theorem interface

One may define a joint coefficient

\[
d_u=\sum_{pr=u}\kappa(r)b_{p,r}
\]

before completion. Its finite Fourier transform is

\[
\widehat d_a(h)
=\sum_{p,r}\kappa(r)b_{p,r}e_a(-hpr).
\]

This does retain the `kappa` sign, but it is exactly a modulus-dependent two-factor exponential coefficient. None of the audited D–I/Pascadi/Blomer–Pascadi theorems gives the needed full-modulus horizontal average for this family while preserving the `r` sign.

Hence this is a useful **theorem target**, not a completed argument.

## 11. Precise missing theorem

A successful spectral extension would need a result controlling, for fixed adversarial Goldbach target,

\[
\boxed{
\sum_{a\sim Q}
\left|
\frac1a
\sum_{h\bmod a}B_a(h)
\sum_{p\sim P}^{\rm prime}b_p S(h,K_p;a)
\right|
\ll N^{1-\delta}
}
\tag{11.1}
\]

for some fixed `delta>0`, uniformly in the lower-prime Route139 geometry, with

\[
B_a(h)=\sum_{r\sim R}\kappa(r)c_r e_a(-hr),
\]

and crucially **without** replacing `B_a` by either

1. an arbitrary full-length sequence followed by an absolute modulus sum; or
2. the pointwise envelope `sum_r|c_r|`.

The theorem must exploit the correlated dependence of `B_a` on `(a,h)` and the multiplicative signed structure of `kappa(r)` before Cauchy/absolute values.

No audited current source supplies this.

## 12. Final classification

- exact residual completion to Kloosterman sums: **proved_lemma**;
- exact Parseval energy: **proved_lemma**;
- almost-full-support theorem: **proved_lemma**;
- Pascadi frequency-concentration attachment: **literature-dependent negative audit**;
- Blomer–Pascadi fixed-modulus attachment: **literature-dependent negative audit**;
- exponent `3alpha/2+beta/2`, giving `77/76` at the BC root boundary: **proved_lemma from the audited normalization**;
- standard D–I horizontal level average with `B_a`: **hypothesis mismatch** because the sequence depends on the varying modulus;
- Pascadi 2026 modulus-dependent average: **does not close hostile q=1 stratum**;
- reciprocity orientation: **exact algebra, but no positive current theorem map**;
- complete lower-prime Route139 deletion by current spectral machinery: **not proved**;
- Goldbach conjecture: **OPEN**.

## Reusable G367 lemma

### Almost-full-support completion lemma

Let `a>=2`, and let `(c_r)` be a nonzero finite sequence supported in an integer interval of width `D<a`. Define

\[
B_a(h)=\sum_r c_r e_a(-hr),\qquad h\in\mathbb Z/a\mathbb Z.
\]

Then

\[
\sum_{h\bmod a}|B_a(h)|^2=a\sum_r|c_r|^2
\]

and

\[
|\operatorname{supp}B_a|\ge a-D.
\]

Therefore completion of a short signed reciprocal-variable sequence modulo a larger modulus creates an almost-full-support dual coefficient. Any spectral/Kuznetsov gain must exploit more than dual support or ordinary `L2` energy.

Applied to Route139 with `c_r=kappa(r)W(r/R)`, this proves the precise structural obstruction underlying the failed lower-prime spectral completion route.

**Goldbach remains OPEN.**
