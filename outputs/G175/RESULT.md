# G175 RESULT — Banks–Shparlinski 2026 versus Route090

## Verdict

**NO-MATCH for Route090.** Banks–Shparlinski, *Multiple sums with the Möbius function* (arXiv:2506.08787; *Quarterly Journal of Mathematics* 77 (2026), 109–127, DOI 10.1093/qmath/haaf049), does **not** supply the Route090 fixed-`N` high-high second moment

\[
\sum_{b\asymp B}\sum_{d\asymp D}|M_{b,d}(N)|^2\ll N(\log N)^C,
\qquad
M_{b,d}(N)=\sum_{ba+dc=N}\mu(a)\mu(c)W_{b,d}(a,c),
\]

nor a substitute that extends Route088 through the first fixed logarithmic high-high collar. No nontrivial Route090 exponent box survives this audit.

The closest genuine source-covered object is a **different statistic**: after parameterizing a fixed `(b,d)` solution lattice by `t`, Theorem 2.1 can be encoded to give arbitrary-log saving for an off-diagonal correlation weighted by an *extra* Möbius factor `mu(t1-t2)`. Route090 needs the unweighted positive second moment. The third variable in Banks–Shparlinski is exactly where their cancellation comes from, and there is no free third-variable weight with which to remove this extra `mu`.

This is not merely an appeal to the authors' statement that their binary analogue is open. Fixed slopes `a -> ba` and `c -> dc` are actually admissible in their theorem. I granted that favorable interface and several other favorable reductions below; the no-match remains structural.

---

## 1. Route090 normalization re-derived

On a smooth box

\[
a\asymp A,\quad c\asymp C,\quad b\asymp B,\quad d\asymp D,
\qquad AB\asymp CD\asymp N,
\]

write

\[
AC=N^{1+\delta},\qquad BD=N^{1-\delta}.
\]

For fixed `b,d`, put `g=(b,d)`, `b=g b0`, `d=g d0`. Solutions require `g|N`; then

\[
a=a_*+d_0t,\qquad c=c_*-b_0t.
\]

The active lattice length is

\[
T_g\asymp \frac{Ng}{BD}=gN^\delta.
\]

For the generic `g=1` layer, `T=N/(BD)=N^delta`. Summing the diagonal over `(b,d)` gives order `N` up to divisor/polylogarithmic factors, whereas the trivial full second moment is

\[
\sum_{b,d}|M_{b,d}|^2
\ll \frac{N^2}{BD}N^{o(1)}
=NT\,N^{o(1)}.
\]

Thus the Route090 target removes essentially the full extra lattice-length factor `T` up to logarithms. In a logarithmic collar `T=(log N)^K`, the trivial second moment is `N(log N)^K`; to help Route085 one must lower the effective `log N` exponent enough that Cauchy gives a genuine `1/log N`-scale saving, not just a power of `log log N`.

---

## 2. What Banks–Shparlinski actually proves

Their basic sum is

\[
\mathbb S_\mu(\mathbf D;M)
=
\sum_{f(n_1)+g(n_2)+P(n_3)=M}
 u_{n_1}v_{n_2}\,\mu(n_1n_2n_3),
\]

where `u,v` are bounded, `f,g` are injective on their supports, and `P` is a bracket polynomial.

### Theorem 2.1

For outer intervals `[1,A]`, `[1,B]` and a genuine third interval `[1,H]`, if for some fixed `epsilon>0`

\[
\log H\ge (\log\max\{A,B\})^{\varepsilon},
\]

then for every fixed `J>0`

\[
\mathbb S_\mu(\mathbf D;M)
\ll_{J,\varepsilon,\delta_P}
(A+B)H(\log H)^{-J},
\]

uniformly in `M` and in the injective maps. In particular, fixed coefficients `b,d` hidden in `f(a)=ba`, `g(c)=dc` do not incur a conductor loss in the theorem statement.

### Theorem 2.4

For a third interval `(X,X+H]`, with ordinary polynomial `P`, their short-interval theorem requires

\[
H\ge X^{5/8+\varepsilon}
\]

(up to its polynomial-size upper-range assumptions) and again gives arbitrary logarithmic saving relative to the ternary trivial volume. It does not create a singleton-third-variable theorem.

### Section 7.6 — exact meaning of “one small variable”

They study

\[
S_\mu(H,N)=
\sum_{n_1+n_2+n_3=N\atop n_3\le H}
\mu(n_1n_2n_3).
\]

In this physical setup their unconditional range reaches

\[
H\ge \exp((\log N)^\varepsilon),
\]

with arbitrary logarithmic saving relative to the natural ternary size `NH`. They explicitly state that `H=1` remains out of reach and describe it as a Chowla-type binary obstruction.

The current formal QJM record (online 2026-01-16; print 2026-04-15, volume 77, issue 1, pp. 109–127) retains in its abstract the same qualification that binary versions remain out of reach while progress is obtained by restricting the third variable.

### Proof mechanism relevant here

The proof detects the equation by Fourier orthogonality, separates `mu(n1 n2 n3)` by inclusion-exclusion, and in the small-divisor range obtains its saving from one-variable Möbius exponential-sum cancellation **in `n3`**. The theorem is a ternary signed first-moment estimate. It is not an `L^2` theorem over external coefficient pairs `(b,d)`.

---

## 3. Favorable interfaces granted

To avoid manufacturing a false obstruction, I granted all of the following.

1. **Fixed slopes are legal:** `f(a)=ba` and `g(c)=dc` are injective for fixed positive `b,d`.
2. **Dyadic/smooth support is legal:** arbitrary bounded outer weights can localize to a shell. Tensor-separating a bounded smooth two-variable weight can be granted at harmless cost.
3. **External `log b log d` factors are harmless polylogarithms** after fixing `b,d`.
4. **The `mu(ac)` versus `mu(a)mu(c)` overlap can be gcd-split:** if `r=(a,c)` and both Möbius factors are nonzero, then `r|N`, `a=r a0`, `c=r c0`, and `a0,c0,r` are pairwise coprime with `mu(a)mu(c)=mu(a0)mu(c0)`. Splitting over `r|N` only costs divisor-type layers.

Even after all these favorable reductions, the fatal third-coordinate and second-moment mismatches remain.

---

## 4. Hostile test A — force the exact binary slice `n3=1`

Fix `b,d` and, after a gcd split if desired, consider

\[
ba+dc=N'.
\]

Choose an integer `Q>N'` and use the legal linear polynomial

\[
P(n_3)=Q(n_3-1).
\]

Then on positive outer variables the equation

\[
ba+dc+Q(n_3-1)=N'
\]

has only `n3=1`. So Theorem 2.1 can formally be made to **contain** the binary slice.

But its bound remains

\[
\ll (A+C)H(\log H)^{-J},
\]

where `H` is the ambient third-interval length required by the theorem. If `A,C` are power-size in the physical Goldbach parameter, the theorem forces a growing subpower `H` of the Section 7.6 type. For every fixed `J`,

\[
\frac{H}{(\log H)^J}\to\infty.
\]

Thus isolating one third-variable value does not turn the ternary theorem into a useful binary estimate; it pays for the entire ambient third interval.

Even granting artificial relabeling of the valid binary lattice into outer intervals of length `T`, the normalization is `T H/(log H)^J`, still worse than the binary trivial size `T` because `H/(log H)^J` diverges.

This gives a normalization-level explanation of the source's own “binary remains out of reach” statement.

---

## 5. Hostile test B — let the third variable genuinely vary

Take for example

\[
P(h)=h-1.
\]

For fixed `b,d`, the source then controls schematically

\[
\sum_{h\le H}
\sum_{ba+dc=N-(h-1)}
 u_a v_c\,\mu(ach).
\]

This is a Möbius-weighted **moving-target average**. It is not `M_{b,d}(N)` at the fixed target.

There is no positivity with which to extract `h=1`, and no deconvolution theorem in the paper turning the signed nearby-target average into a fixed-target estimate. Route093 also forbids silently replacing a fixed/incomplete structure by a complete-shell cancellation statement. Therefore the source's “small third variable” is an additional additive coordinate, not one of Route090's short coefficient factors.

---

## 6. Hostile test C — identify the third variable with `b` or `d`

The source equation is additively separable:

\[
f(n_1)+g(n_2)+P(n_3)=M.
\]

Route090 with varying short factors is

\[
ba+dc=N.
\]

If `n3=b`, the term `ba` couples `n3` multiplicatively to `a`; if `n3=d`, the same happens to `dc`. Such products cannot be represented as `f(a)+P(b)` or `g(c)+P(d)` with independent one-variable maps.

One may try to encode a pair `(a,b)` as a single outer label sent to `ab`, but then the product map has divisor multiplicity while the source requires injectivity on support. Collision-splitting/encoding pays the factor-pair family size and no longer gives a special two-short-factor average. Most importantly, the theorem still produces a signed first moment, not the positive average of `|M_{b,d}|^2` over both `b,d`.

Hence the only clean source-legal use is to fix `b,d`, which returns to the binary obstruction above.

---

## 7. Hostile test D — square first: the closest genuine near-match

For fixed `b,d`, write the lattice sum as

\[
M_{b,d}=\sum_{t\in I}F_{b,d}(t),\qquad |F_{b,d}(t)|\le 1,
\]

with `|I|=T_g` after harmless normalization of smooth weights. The off-diagonal part of the desired second moment is

\[
\sum_{t_1\ne t_2}F(t_1)\overline{F(t_2)}.
\]

Set `h=t1-t2`. Here Banks–Shparlinski genuinely attaches — but to the wrong statistic.

### Explicit source-legal encoding

Split `t1>t2`. Choose two disjoint sets of prime labels `p_t,q_t`, all larger than `T`, with maximum label `X << T log T`. Put

\[
u_{p_t}=F(t),\qquad v_{q_t}=\overline{F(t)},
\]

zero elsewhere, and define injective maps

\[
f(p_t)=t,\qquad g(q_s)=-s.
\]

Take

\[
P(h)=-h,\qquad M=0,\qquad 1\le h\le T.
\]

The source equation becomes exactly `t1-t2=h`. Since the prime labels are disjoint and exceed `T`,

\[
\mu(p_{t_1}q_{t_2}h)=\mu(h).
\]

Use Theorem 2.1 with, for example, source `epsilon=1/2`; for large `T`, `log T >= (log X)^{1/2}`. Increasing its arbitrary log-saving exponent to absorb the `X << T log T` label overhead gives, for every fixed `J`,

\[
\boxed{
\sum_{t_1>t_2}F(t_1)\overline{F(t_2)}\mu(t_1-t_2)
\ll_J T^2(\log T)^{-J}.
}
\]

This is a **real surviving application** of the primary theorem. It also exposes the exact mismatch: the Route endpoint Möbius factors can be hidden in the arbitrary outer weights, so Banks–Shparlinski supplies cancellation only through the new third-coordinate factor `mu(h)`.

### Why this does not imply Route090

Route090 requires

\[
\sum_{t_1>t_2}F(t_1)\overline{F(t_2)},
\]

with weight `1` in `h`, not `mu(h)`. The source has **no arbitrary weight on `n3`**. Its two arbitrary weights depend separately on the two outer variables, so neither can cancel `mu(t1-t2)`.

There is no inequality or inversion in the paper turning control of

\[
\sum_h\mu(h)C(h)
\]

into control of

\[
\sum_h C(h)
\]

for the Route090 correlation sequence. Nonsquarefree `h` are even annihilated by the source `mu(h)` while they remain present in the desired second moment. This is a structural mismatch, not a smoothness or endpoint technicality.

This is the sharpest no-match certificate found in G175.

---

## 8. Quantitative comparison with the Route090 target

Even if one **pretends** that the extra `mu(h)` were the desired weight, the source still does not prove the stated diagonal-order second moment.

For generic `g=1`, `T=N/(BD)` and the number of `(b,d)` pairs is `~BD=N/T`. Summing an idealized source-sized `T^2(log T)^-J` bound gives

\[
N T(\log T)^{-J}.
\]

### Fixed power separation

If

\[
BD=N^{1-\delta},\qquad T=N^\delta,\qquad \delta>0,
\]

this becomes

\[
N^{1+\delta}(\log N)^{-J},
\]

which is larger than `N(log N)^C` for every fixed `J,C`. Hence the cited theorem does not deliver Route090's requested second-moment target in any fixed positive-`delta` box.

Because the source allows arbitrary fixed `J`, if this were the **correct** unweighted statistic it could still give an arbitrary logarithmic gain after Cauchy in a fixed power box. It is not the correct statistic. This distinction matters: the decisive failure there is structural, not merely that the estimate misses exact diagonal order.

### Fixed logarithmic collar

If

\[
T=(\log N)^K,
\]

then the same fantasy estimate is

\[
N(\log N)^K(\log\log N)^{-J}.
\]

No fixed `J` lowers the power `K` of `log N`. Cauchy yields at best powers of `log log N`, not the `1/log N`-scale saving needed to extend Route088/Route085. Thus even after pretending away the extra `mu(h)`, Banks–Shparlinski does not close the first fixed logarithmic collar.

### Exact root

At `T=O(1)`, the second moment is already diagonal-size trivially and Cauchy gives no new saving. This is the Route088/BC boundary, not a new Banks–Shparlinski region.

The layers `g|N` only introduce divisor-type factors and do not alter these conclusions.

---

## 9. Separate-product Möbius mismatch

A source term is `mu(n1 n2 n3)`, not a product of independent Möbius signs. With the naive choice `(n1,n2)=(a,c)`, it vanishes whenever `a,c` share a prime, whereas Route090 has `mu(a)mu(c)` and such terms can survive.

As noted above, the `a,c` overlap can be repaired by splitting `r=(a,c)|N`, so I do **not** use this as the sole obstruction. But once the natural difference `h` is the third coordinate, the source additionally imposes squarefreeness/coprimality through `mu(...h)` and kills nonsquarefree shifts. No analogous factor occurs in Route090. This reinforces the third-coordinate mismatch.

---

## 10. Exact meaning of the restricted third variable

The source's strongest unconditional small-variable example is genuinely ternary:

\[
n_1+n_2+n_3=N,\qquad n_3\le H,
\]

with `H` allowed down to a subpower such as `exp((log N)^epsilon)` in Section 7.6. It is **not**:

- a theorem for `n1+n2=N`;
- a theorem with a short coefficient multiplying a long variable;
- an average over two short coefficient variables `(b,d)`;
- a positive second moment;
- a fixed-target theorem extracted from a moving-target average.

The journal abstract's statement that binary versions remain out of reach is therefore exactly aligned with the theorem normalization and proof mechanism.

---

## 11. Route-level certificate

### No genuine Route090 region survives

- **Fixed positive `delta>0`:** no theorem for the required unweighted second moment; the closest weighted-shift statistic is wrong, and its normalization is not the stated diagonal target.
- **Fixed logarithmic collar `T=(log N)^K`:** the closest source saving is only in powers of `log T=log log N`, so it cannot provide the needed `log N` gain.
- **Exact root `T=O(1)`:** no new saving; this is already the Route088/BC boundary.
- **`d=1` / fixed-`d` pieces:** the source does not turn these into complete smooth shells; Route093's warning against deleting incomplete/fixed-coordinate structures remains applicable.

### Genuine auxiliary objects that are covered

Two non-Route090 statements do survive and are worth recording:

1. For fixed `b,d`, a **ternary thickening**
   \[
   \sum_{h\le H}\sum_{ba+dc+P(h)=N}u_a v_c\mu(ach)
   \]
   is source-covered under Theorem 2.1's interval/logarithm hypotheses, with the source's product-Möbius semantics.

2. For a fixed solution lattice of length `T`, the **Möbius-weighted shift correlation**
   \[
   \sum_{t_1>t_2}F(t_1)\overline{F(t_2)}\mu(t_1-t_2)
   \]
   is `O_J(T^2(log T)^-J)` by the explicit prime-label encoding above.

Neither is the Route090 target.

---

## 12. Consequence for the parent route

Banks–Shparlinski 2026 should **not** be cited as a bridge from Route088/089 into the strict high-high Route090 sector. It is best retained as a negative/near-match reference showing that arbitrary-log Möbius cancellation is available once a genuine third Möbius coordinate is present.

To make it relevant to Route090 one would still need a new theorem or identity that does at least one of the following:

- removes or neutralizes the extra `mu(h)` in the difference coordinate while retaining strong cancellation;
- proves the unweighted four-Möbius affine second moment directly;
- transfers the ternary moving-target average to the fixed binary slice with loss smaller than the lattice length;
- or redesigns the decomposition so that a genuine third Möbius coordinate naturally occurs in the quantity whose Cauchy square is required.

None of these is supplied by the cited paper.

**Final G175 status: sharp no-match certificate for Route090; no claimed Banks–Shparlinski high-high extension survives.**
