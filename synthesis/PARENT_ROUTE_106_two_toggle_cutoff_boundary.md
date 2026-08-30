# Parent Route 106 — two-toggle cubical telescoping to exact cutoff-crossing boundary

Date: 2026-08-30
Status: **proved parent lemma; independently child-audited by G221 and parent finite-checked; analytic boundary closure open.**

This route refines Route102 at the level of a fixed total additive summand. Let
\[
Q_R(y):=\sum_{\substack{c\mid y\\c>R}}\mu(c)\log\frac yc,
\qquad D:=\operatorname{rad}(y).
\tag{106.1}
\]
Only squarefree divisors of `D` contribute.

Route101/G220 shows that the positive and negative high-divisor parity masses can each be `N`-scale, so no absolute value may be taken before the divisor representations of a fixed total product are recombined. Route102 gives the global identity
\[
Q_R=\Lambda-M_R*\Lambda.
\tag{106.2}
\]
Route106 gives the complementary **local Boolean-cube description** of the same truncation.

---

## 1. One toggle leaves a constant residual

Fix a prime `p|D`. Pair every `p`-free squarefree divisor `m|D/p` with `pm`.

If `m>R`, both members lie in the high-divisor range and their combined contribution is
\[
\mu(m)\log\frac ym+\mu(pm)\log\frac{y}{pm}
=\mu(m)\log p.
\tag{106.3}
\]
If `m\le R<pm`, only `pm` survives, contributing
\[
-\mu(m)\log\frac{y}{pm}.
\tag{106.4}
\]
Hence
\[
\boxed{
Q_R(y)=
-\sum_{\substack{m\mid D/p\\m\le R<pm}}
 \mu(m)\log\frac{y}{pm}
+(\log p)\sum_{\substack{m\mid D/p\\m>R}}\mu(m).
}
\tag{106.5}
\]
A single factor-moving involution therefore does **not** telescope completely: the discrete derivative of the logarithm is the nonzero constant `log p`.

---

## 2. Second toggle kills the residual exactly

Assume `omega(y)>=2` and fix a second prime `q|D/p`. In the residual Möbius sum in (106.5), pair `n` with `qn` on the `p`-free face. Internal pairs with `n>R` cancel exactly because
\[
\mu(n)+\mu(qn)=0.
\]
Only threshold crossings remain:
\[
\boxed{
\sum_{\substack{m\mid D/p\\m>R}}\mu(m)
=-\sum_{\substack{n\mid D/(pq)\\n\le R<qn}}\mu(n).
}
\tag{106.6}
\]
Substitution gives the exact two-toggle identity
\[
\boxed{
\begin{aligned}
Q_R(y)
={}&-\sum_{\substack{m\mid D/p\\m\le R<pm}}
       \mu(m)\log\frac{y}{pm}\\
&-(\log p)
  \sum_{\substack{n\mid D/(pq)\\n\le R<qn}}
       \mu(n).
\end{aligned}}
\tag{106.7}
\]
Every term on the right is a genuine cutoff crossing.

Conceptually, `log(y/c)` has degree one on the prime-subset cube. One toggle differentiates it to a constant; a second independent toggle annihilates that constant. This explains why the correct exact mechanism has cubical depth two.

For `omega(y)=1`, say `y=p^e`, direct calculation gives
\[
Q_R(p^e)=
\begin{cases}
0,&p\le R,\\
-(e-1)\log p,&p>R.
\end{cases}
\tag{106.8}
\]
Prime powers are therefore an explicit separate collar.

---

## 3. Canonical choice and no double counting

Equation (106.7) is valid for every fixed ordered pair of distinct prime divisors `(p,q)` of `y`. Thus one may choose, without partition weights,

- largest prime and second-largest prime; or
- least prime and second-smallest prime.

At each stage the pairing is an honest involution on a Boolean face, so no divisor is assigned twice.

A symmetric all-crossings version is also available. For squarefree high `c|D`, define
\[
\kappa_R(c):=\#\{r\mid c:r\text{ prime},\ c/r\le R\}.
\tag{106.9}
\]
If `k=omega(y)>=2`, averaging (106.7) over ordered prime pairs gives
\[
\boxed{
Q_R(y)=\frac1k
\sum_{\substack{c\mid D\\c>R\\\kappa_R(c)>0}}
\mu(c)\kappa_R(c)
\left(
\log\frac yc+\frac1{k-1}\log\frac Dc
\right).
}
\tag{106.10}
\]
For squarefree `y=D`, this simplifies to
\[
\boxed{
Q_R(y)=\frac1{k-1}
\sum_{\substack{c\mid y\\c>R\\\kappa_R(c)>0}}
\mu(c)\kappa_R(c)\log\frac yc.
}
\tag{106.11}
\]
Thus the cutoff boundary can be represented canonically either by fixed two-stage toggles or by exact multiplicity weights.

---

## 4. Boundary anatomy

A boundary incidence is precisely
\[
c=rm,\qquad m\le R<rm,
\qquad r\text{ prime},
\tag{106.12}
\]
with `c` squarefree.

If two distinct primes `r_1,r_2|c` are both removable across the cutoff, then
\[
c/r_i\le R,
\]
so `r_i>=c/R`; since `r_1r_2|c`,
\[
c\ge r_1r_2\ge c^2/R^2.
\]
Hence
\[
\boxed{\kappa_R(c)\ge2\Longrightarrow c\le R^2.}
\tag{106.13}
\]
Therefore every **macroscopic** crossing `c>R^2` has a unique crossing prime, necessarily `P^+(c)`, and
\[
\boxed{c=P^+(c)m,\qquad m\le R.}
\tag{106.14}
\]
At fixed-power scale `c=N^{t+o(1)}` this means a unique giant prime of size `N^{t-o(1)}` times a subpower cofactor.

This is the correct terminal anatomy after full divisor recombination. The positive-density nonfactorable **internal** modulus families from Route097/G197 do not survive as independent coefficients; their signed mass is redistributed to the cutoff boundary. This does **not** mean the boundary is sparse or small.

---

## 5. Least-prime trichotomy

Let `p_1<p_2` be the two least distinct prime factors when they exist.

### Fully R-rough composite
If `p_1>R` and `omega(y)>=2`, the only squarefree divisor `<=R` is `1`. Using Route102,
\[
\boxed{Q_R(y)=-\log y.}
\tag{106.15}
\]
Thus the boundaryized coefficient can be deterministic and as large as `asymp log N`.

### Exactly one distinct small prime
If `p_1\le R<p_2`, the only squarefree divisors `<=R` are `1,p_1`, hence
\[
\boxed{Q_R(y)=-\log p_1.}
\tag{106.16}
\]
Again the Möbius sign has disappeared rather than produced a small coefficient.

### At least two distinct small primes
If `p_2\le R`, applying (106.7) with `(p,q)=(p_1,p_2)` represents `Q_R(y)` entirely by crossing divisors `<=R^2`:
\[
\boxed{p_2\le R\Longrightarrow\text{all displayed boundary moduli in (106.7) are }\le R^2.}
\tag{106.17}
\]
This branch therefore lies in the subpower modulus regime, though its full additive convolution is not automatically negligible.

A useful collar is: if
\[
y=p^e s,\qquad p>R,\quad(p,s)=1,\quad \operatorname{rad}(s)\le R,
\]
then
\[
\boxed{
Q_R(p^e s)=
\begin{cases}
-(e-1)\log p,&s=1,\\
-\Lambda(s),&s>1.
\end{cases}}
\tag{106.18}
\]
Thus a giant prime times a low-radical cofactor with at least two distinct primes is annihilated exactly; only the small prime-power collar survives.

---

## 6. Consequence for the ordinary strict high-high packet

Route102 proved exactly
\[
\mathcal H_R^{(0)}(N)=\sum_{x+y=N}Q_R(x)Q_R(y).
\tag{106.19}
\]
Applying (106.7) independently to `x` and `y` converts the ordinary Route100 strict-high-high log-log packet into an exact **double cutoff-crossing boundary convolution**.

This is a substantive improvement in problem anatomy:

> the previously positive-density nonfactorable internal high-modulus complement is algebraically compressed away before absolute values; the theorem-facing obstruction becomes a terminal giant-prime/subpower boundary plus a subpower multiple-crossing collar.

But (106.15) is the no-free-lunch statement: boundaryization is not sparsification.

---

## 7. Centered Route086 atom

Route086 uses
\[
G_N(d)=\log d+\mathfrak S(N)1_{d=1}.
\]
Thus
\[
\boxed{Q_R^G(y)=Q_R(y)+\mathfrak S(N)\mu(y)1_{y>R}.}
\tag{106.20}
\]
The logarithmic part is completely boundaryized by (106.7). The `d=1` atom is a top-corner squarefree term and does not have the degree-one logarithmic cancellation.

For squarefree `y>R`, order its primes increasingly and take the unique minimal `j` with
\[
c_*:=p_1\cdots p_j>R,
\qquad c_*/p_j\le R.
\tag{106.21}
\]
Writing `h=y/c_*` gives the disjoint Buchstab stopping identity
\[
\boxed{\mu(y)=\mu(c_*)\mu(h)=(-1)^j\mu(h),\qquad P^-(h)>p_j.}
\tag{106.22}
\]
So the centered atom is also assigned to a unique cutoff crossing, but **residual Möbius parity remains in `mu(h)`**. The full centered coefficient is boundary-supported but not parity-free.

**Centered stopping guardrail (G232):** do not infer from `p_j>R` that `j=1` or that the whole integer was already `R`-rough. This is false: for `R=10`, `y=22=2\cdot11` has the unique first crossing `c_*=22`, `p_j=11>R`, but `j=2`. The valid statements are only the unique first-crossing conditions (106.21)--(106.22) and `P^-(h)>p_j`.

---

## 8. Existing theorem interfaces

The terminal boundary does not fall automatically into current high-modulus theorems.

1. **Maynard Route097:** in the first post-Bettin–Chandee corridor, a macroscopic boundary modulus `c=pm`, `m=N^{o(1)}`, has divisors either `N^{o(1)}` or `N^{t-o(1)}`. It misses the required intermediate factor window `N^{2t-1+eps}<r<N^{(4-7t)/5-2eps}`. Thus the giant-prime boundary is still nonfactorable.
2. **Yang 2026:** assigning the giant prime to the unrestricted modulus slot violates the relevant length inequality in the symmetric high-high range; assigning it to the well-factorable slot does not create well-factorability. The fixed/growing residue issue also remains.
3. **Möbius Bombieri–Vinogradov:** the multiple-crossing/subpower branch `c<=R^2` lies safely within the modulus range at discrepancy level. This is a genuine partial interface, but principal-term recombination and the simultaneous opposite-side structure remain.
4. **Route082 rough-Möbius Davenport:** useful for the residual `mu(h)` in centered stopping branches, but one-variable Fourier cancellation does not alone estimate the simultaneous fixed-`N` reflected correlation.

---

## 9. Relation to Routes102 and 105

The three descriptions are complementary:

- Route102: global convolution coordinate `Q_R=Lambda-M_R*Lambda`;
- Route105: `M_R(m)` depends only on the small-prime radical and splits into rough / zero / threshold-crossing support;
- Route106: `Q_R(y)` itself is the second discrete derivative of the truncated divisor cube and is represented by exact cutoff-crossing incidences.

Route105 is convenient for reciprocal radical tails and signed `M_R` averages. Route106 is convenient for support/multiplicity and for proving that internal modulus anatomy cancels after complete divisor recombination. Neither currently supplies the missing fixed-`N` prime correlation estimate.

---

## 10. Current frontier

The certified remaining objects are now narrower than the original Route097 complement:

1. the ordinary double cutoff-crossing boundary convolution, with macroscopic crossings uniquely giant-prime times subpower;
2. the centered boundary convolution carrying a residual rough Möbius factor;
3. the subpower `<=R^2` multiple-crossing collar, where Möbius-BV is available only at one-variable discrepancy level.

A successful next theorem must preserve the signed boundary structure before Cauchy/absolute values and control the fixed-`N` simultaneous prime / prime–Möbius correlation.

Goldbach remains **OPEN**.
