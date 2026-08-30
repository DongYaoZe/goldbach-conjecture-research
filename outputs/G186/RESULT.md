# G186 RESULT — Chapman–Mudgal's unsigned determinant count does not give the Route090 diagonal-order high-high second moment

Date: 2026-08-30  
Durable child: `goldbach-g186-260830`  
Logical session: `s_dabc85c82a8af6f0f947362e`

## Classification and verdict

**Classification: `negative_certificate` for the audited Chapman–Mudgal 2026 interface.** This is not an impossibility theorem, not a refutation of Chapman–Mudgal, and not a Goldbach proof.

I independently re-derived the squared Route090 lattice and audited Jonathan Chapman–Akshat Mudgal, *Counting solutions to the quadratic determinant equation*, arXiv:2605.15434, from the current primary TeX rather than relying on G180. The result is a clean no-match certificate:

> **No theorem stated in Chapman–Mudgal, and no proof ingredient used there without an additional new weighted theorem, yields**
> \[
> \sum_{b\asymp B}\sum_{d\asymp D}|M_{b,d}(N)|^2\ll N(\log N)^C
> \]
> **on any nonempty strict-high-high power box.**

The obstruction is not merely that their variables use a different notation. The Route090 second moment is a four-Möbius-signed, Cramer-constrained subfamily of determinant solutions. Chapman–Mudgal count determinant solutions **unsigned**. If one discards the four Möbius signs, the Route090 second moment is naturally of size
\[
\frac{N^2}{BD}=N^{1+\delta}
\]
when `BD=N^{1-\delta}`. The desired diagonal-order estimate is `N polylog N`, so one needs essentially one complete lattice-length factor `N^\delta` of cancellation. An unsigned asymptotic formula cannot supply that cancellation.

Their special square-root-error theorem for determinant target near the square of the ambient box side is also geometrically disjoint from a genuine positive dyadic Route090 shell: after embedding `a_1,a_2\asymp A`, `c_1,c_2\asymp C` in a common cube of side `X=2\max(A,C)`, one has
\[
|a_1c_2-a_2c_1|\le 3AC\le \frac34X^2,
\]
so the determinant is a fixed proportion away from the special boundary `X^2`, not `X^2+O(X)`.

There is, however, an informative **ghost region**. If one had a new four-Möbius-weighted analogue of Chapman–Mudgal's *general error term* `O(X^{3/2+\varepsilon})`, with its unsigned main removed in a legitimate signed way, then a genuine post-BC strict-high-high region would follow. On the symmetric line `A=C=N^t`, that hypothetical theorem would cover
\[
\frac{17}{33}<t<\frac47.
\]
For example `t=13/25` lies beyond Route088's BC boundary but the hypothetical weighted Chapman–Mudgal error would aggregate to `N^{41/50+o(1)}`. The actual Chapman–Mudgal theorem does **not** provide this weighted discrepancy statement; its unsigned main is larger than the Route090 target and cannot be discarded by invoking the four Möbius signs after the fact.

Goldbach remains open.

---

## 1. Exact Route090 lattice, independently re-derived

Fix positive integers `b,d` and consider
\[
ba+dc=N.
\tag{1.1}
\]
Put
\[
g=(b,d),\qquad b=gb_0,\qquad d=gd_0,
\qquad (b_0,d_0)=1.
\tag{1.2}
\]
A necessary condition is
\[
\boxed{g\mid N}.
\tag{1.3}
\]
Writing
\[
q=N/g,
\]
we obtain the primitive linear equation
\[
b_0a+d_0c=q.
\tag{1.4}
\]
If `(a_*,c_*)` is one integral solution, every integral solution is
\[
\boxed{
a(t)=a_*+d_0t,\qquad c(t)=c_*-b_0t,\qquad t\in\mathbb Z.
}
\tag{1.5}
\]
Thus for two solutions corresponding to `t,s`,
\[
a(t)-a(s)=d_0(t-s),
\qquad
c(s)-c(t)=b_0(t-s).
\tag{1.6}
\]

On a smooth Route090 box
\[
a\asymp A,\quad c\asymp C,\quad b\asymp B,\quad d\asymp D,
\qquad AB\asymp CD\asymp N,
\tag{1.7}
\]
the active lattice length is therefore
\[
T_{b,d}\asymp
\min\left(\frac{A}{d_0},\frac{C}{b_0}\right)
\asymp
\boxed{\frac{Ng}{BD}}.
\tag{1.8}
\]
Equivalently, since `AC\asymp N^2/(BD)`,
\[
T_{b,d}\asymp \frac{AC}{N}g.
\tag{1.9}
\]
For the primitive `g=1` layer and exponent notation
\[
A=N^\alpha,\qquad C=N^\gamma,\qquad s=\alpha+\gamma,
\]
we have
\[
T\asymp N^{s-1}.
\tag{1.10}
\]
In a strict-high-high power box `\alpha,\gamma>1/2`, this is a genuine growing power of `N`.

---

## 2. Exact determinant relation

Take `t>s` and set
\[
(a_1,c_1)=(a(t),c(t)),\qquad
(a_2,c_2)=(a(s),c(s)).
\]
Then
\[
a_1-a_2=d_0(t-s)>0,
\qquad
c_2-c_1=b_0(t-s)>0.
\tag{2.1}
\]
Define the oriented determinant
\[
\Delta:=a_1c_2-a_2c_1.
\tag{2.2}
\]
Substituting (1.5),
\[
\begin{aligned}
\Delta
&=(a_*+d_0t)(c_*-b_0s)
 -(a_*+d_0s)(c_*-b_0t)\\
&=(t-s)(d_0c_*+b_0a_*)\\
&=q(t-s).
\end{aligned}
\]
By (1.4), `d_0c_*+b_0a_*=q`. Hence the exact Route090 determinant identity is
\[
\boxed{
\Delta=\frac Ng(t-s).
}
\tag{2.3}
\]
Changing the ordering of the two rows changes only the sign.

This immediately gives the determinant range
\[
|\Delta|\ll \frac Ng T_{b,d}\asymp\frac{N^2}{BD}\asymp AC.
\tag{2.4}
\]
For `g=1`, the possible nonzero determinant values are spaced by `N` and there are `\asymp AC/N` possible lattice displacements.

---

## 3. Cramer reconstruction and all integrality/divisibility conditions

The two original equations are
\[
\begin{pmatrix}
a_1&c_1\\
a_2&c_2
\end{pmatrix}
\binom b d
=
\binom N N.
\tag{3.1}
\]
For `\Delta\ne0`, Cramer's rule gives
\[
\boxed{
b=\frac{N(c_2-c_1)}{\Delta},
\qquad
d=\frac{N(a_1-a_2)}{\Delta}.
}
\tag{3.2}
\]
With the orientation (2.1), `\Delta>0` and both reconstructed short factors are positive.

This can be converted into an intrinsic necessary-and-sufficient arithmetic filter on a determinant quadruple. Put
\[
u=a_1-a_2>0,\qquad v=c_2-c_1>0,\qquad k=(u,v).
\tag{3.3}
\]
Since
\[
\Delta=a_1v+c_1u,
\tag{3.4}
\]
we automatically have
\[
\boxed{k\mid\Delta}.
\tag{3.5}
\]
Define
\[
q:=\Delta/k.
\tag{3.6}
\]
For an actual Route090 pair, (2.3) and (2.1) give
\[
k=t-s,\qquad q=N/g.
\]
Therefore
\[
\boxed{q\mid N}.
\tag{3.7}
\]
Conversely, for any oriented integer quadruple with `\Delta>0`, if `q=\Delta/k` divides `N`, define
\[
g=N/q,\qquad
b=g\frac vk,\qquad d=g\frac uk.
\tag{3.8}
\]
Then `b,d` are positive integers, `(b,d)=g`, and by Cramer they satisfy both equations
\[
ba_1+dc_1=N,\qquad ba_2+dc_2=N.
\tag{3.9}
\]
Thus the exact off-diagonal Route090 membership conditions, apart from the smooth support functions themselves, are:

1. `a_i,c_i` lie in their prescribed `A,C` shells;
2. after orienting the pair, `u=a_1-a_2>0` and `v=c_2-c_1>0`;
3. `k=(u,v)`;
4. `\Delta=a_1c_2-a_2c_1>0` and `k|\Delta`;
5. `q=\Delta/k` divides `N`;
6. `g=N/q`, `b=g(v/k)`, `d=g(u/k)` lie in the prescribed dyadic/smooth `B,D` supports.

A bare equation `a_1c_2-a_2c_1=\Delta` is therefore only a **superset** of the squared Route090 family.

There is no hidden `\Delta=0` off-diagonal family on the actual positive Route090 support. If two row vectors are proportional and both have dot product `N` with the same positive vector `(b,d)`, the proportionality constant must be `1`; hence the rows coincide. Thus `\Delta=0` is exactly the `t=s` diagonal.

### Multiplicity

For an actual off-diagonal Route090 quadruple, Cramer makes `(b,d)` unique; then `g=(b,d)`, `k=(u,v)`, and `q=N/g` are unique. If one instead relaxes to an unrestricted determinant count and later sums possible divisors `q`, an unrestricted quadruple can be admitted for every `q|\gcd(N,\Delta)` compatible with the remaining conditions. This artificial overcount is at most `\tau(N)=N^{o(1)}`. It is harmless as a logarithmic/divisor loss but supplies no cancellation and does not fix the power-scale mismatch below.

---

## 4. Exact second-moment normalization before using any signs

Route090 asks for
\[
\mathcal M_{B,D}:=
\sum_{b\asymp B}\sum_{d\asymp D}|M_{b,d}(N)|^2,
\tag{4.1}
\]
where
\[
M_{b,d}(N)=
\sum_{ba+dc=N}\mu(a)\mu(c)W_{b,d}(a,c).
\tag{4.2}
\]
Expanding the square introduces the four signs
\[
\boxed{
\mu(a_1)\mu(c_1)\mu(a_2)\mu(c_2).
}
\tag{4.3}
\]

For fixed `g=(b,d)|N`, the number of short-factor pairs in the dyadic box is at most of order
\[
\frac{BD}{g^2},
\tag{4.4}
\]
and each line contains `T_g\asymp Ng/(BD)` points.

The diagonal contribution is therefore
\[
\frac{BD}{g^2}T_g
\asymp \frac Ng.
\tag{4.5}
\]
Summing `g|N` gives
\[
\operatorname{Diag}\ll N\sigma_{-1}(N)
\ll N\log^{O(1)}N,
\tag{4.6}
\]
confirming Route090.

But if one takes absolute values before exploiting (4.3), the full pair count in one gcd layer is
\[
\frac{BD}{g^2}T_g^2
\asymp
\boxed{\frac{N^2}{BD}}.
\tag{4.7}
\]
Thus for
\[
BD=N^{1-\delta},\qquad \delta>0,
\tag{4.8}
\]
the unsigned scale is
\[
\boxed{N^{1+\delta+o(1)}}.
\tag{4.9}
\]
The target is only `N log^C N`. One therefore needs essentially one complete lattice-length factor
\[
T_{g=1}=\frac{N}{BD}=N^\delta
\tag{4.10}
\]
of cancellation.

This is the decisive test for Chapman–Mudgal: **an unsigned determinant theorem is not enough unless its stated error can be attached to the signed Route090 sum before the unsigned main is paid.**

---

## 5. What Chapman–Mudgal actually proves

I downloaded and read the current primary arXiv source for arXiv:2605.15434. Their basic quantity is the unsigned count
\[
T(H,X)=
\#\{\mathbf x\in[-X,X]^4\cap\mathbb Z^4:
 x_1x_2-x_3x_4=H\}.
\tag{5.1}
\]
Here I use `H,X` to avoid collision with the Goldbach target `N` and the Route090 lattice displacement.

Their Theorem 1.1 states, uniformly for positive `H,X`,
\[
T(H,X)=
\sigma_\infty(H/X^2)\mathfrak S_H X^2
+O_\varepsilon(X^{3/2+\varepsilon}).
\tag{5.2}
\]
Their Proposition 1.5 gives
\[
\mathfrak S_H=rac1{\zeta(2)}\sum_{r|H}\frac1r,
\qquad
0<\sigma_\infty(\lambda)\le48
\quad(0\le\lambda<2),
\tag{5.3}
\]
so the unsigned main is `X^{2+o(1)}` in the relevant range.

Their Theorem 1.3 gives the stronger special-boundary formula
\[
T(H,X)=
\left(\frac8{\zeta(2)}-4\right)
\left(\sum_{r|H}\frac1r\right)X^2
+O_\varepsilon(X^{1+\varepsilon}+X^\varepsilon|H-X^2|).
\tag{5.4}
\]
It is genuinely square-root sized only when
\[
H=X^2+O(X).
\tag{5.5}
\]

Crucially, both theorems count with coefficient `1`. The Möbius function appearing inside Chapman–Mudgal's proof is an auxiliary Möbius inversion used to remove a gcd condition on two variables. It is **not** a theorem with arbitrary coefficients, and it is not the four-coefficient weight (4.3).

---

## 6. Direct use of the unsigned theorem gives no strict-high-high box

Set
\[
A=N^\alpha,\qquad C=N^\gamma,\qquad
m=\max(\alpha,\gamma),\quad n=\min(\alpha,\gamma),\quad s=m+n.
\tag{6.1}
\]
For a primitive `g=1` layer, the determinant values are
\[
\Delta=N(t-s)
\]
with `O(T)=N^{s-1+o(1)}` possible nonzero displacements.

To cover the `a_i,c_i` variables by Chapman–Mudgal's common box one must take
\[
X\asymp \max(A,C)=N^m.
\tag{6.2}
\]
Theorem 1.1, used only as an unsigned bound for one determinant value, gives
\[
T(\Delta,X)\ll X^{2+\varepsilon}.
\tag{6.3}
\]
Summing over the possible determinant values therefore yields no better than
\[
N^{s-1}X^{2+\varepsilon}
=
N^{3m+n-1+\varepsilon}.
\tag{6.4}
\]
For this to be at most `N^{1+o(1)}` would require
\[
3m+n\le2.
\tag{6.5}
\]
But strict high-high means `m,n>1/2`, hence
\[
3m+n>2.
\tag{6.6}
\]
So the **stated unsigned Chapman–Mudgal theorem has an empty strict-high-high region at the Route090 target**.

Indeed, the direct Route090 unsigned line count (4.7) is often sharper: in the primitive layer it has exponent `s`, while (6.4) has exponent `3m+n-1`. On the symmetric line `m=n=t>1/2`, these are respectively
\[
N^{2t}
\quad\text{and}\quad
N^{4t-1}.
\tag{6.7}
\]
Neither is diagonal order.

Adding the exact Cramer divisibility conditions cannot turn (5.2) into a signed estimate. At best those restrictions shrink the unsigned superset; the existing theorem gives no estimate for the resulting thin Cramer-constrained weighted subset that gains the missing factor `T`.

---

## 7. The special `H\approx X^2` Chapman–Mudgal regime is geometrically unavailable

A tempting hope is to use Theorem 1.3 because its error is `X^{1+\varepsilon}` near `H=X^2`. This fails before signs are even discussed.

Take a standard positive dyadic shell
\[
A\le a_1,a_2\le2A,
\qquad
C\le c_1,c_2\le2C.
\tag{7.1}
\]
Then each product lies in `[AC,4AC]`, so
\[
|a_1c_2-a_2c_1|\le3AC.
\tag{7.2}
\]
The smallest common symmetric Chapman–Mudgal cube containing these variables has radius
\[
X=2\max(A,C).
\tag{7.3}
\]
Hence
\[
\frac{|\Delta|}{X^2}
\le
\frac{3AC}{4\max(A,C)^2}
=\frac34\frac{\min(A,C)}{\max(A,C)}
\le\frac34.
\tag{7.4}
\]
Consequently
\[
\boxed{|\Delta-X^2|\ge X^2/4.}
\tag{7.5}
\]
For large `X`, this is macroscopically larger than the required `O(X)` boundary window.

The same conclusion holds for any fixed positive dyadic/smooth annulus bounded away from zero: the determinant cannot approach the extremal square of the enclosing common box side. The `H=X^2+O(X)` phenomenon in Chapman–Mudgal is a **box-boundary symmetry** in which, after their additive-type reduction, the progression interval becomes essentially complete modulo the modulus. A high-high annulus deletes precisely the lower-boundary material that creates that completion.

One also cannot translate the annulus to the origin: a translation changes the determinant by linear and constant cross terms, so Theorem 1.3 does not remain the same fixed-determinant problem.

Thus the special theorem supplies no actual Route090 box. Substituting (7.5) into its stated error merely gives an `O(X^{2+\varepsilon})` bound again.

---

## 8. Why the proof mechanism does not secretly give the weighted estimate

Chapman–Mudgal's general proof proceeds by parameterizing positive solutions of an additive or difference equation, counting points in an arithmetic progression as a length/main term plus sawtooth errors, and then using incomplete Kloosterman bounds for the general sawtooth contribution. The special theorem exploits `H=X^2+\Delta` to show that the relevant interval has length
\[
|I_u|=u+O(|\Delta|/(dX)),
\tag{8.1}
\]
so it can be completed modulo `u`; Ramanujan sums then replace the incomplete-Kloosterman loss.

None of these steps establishes an estimate of the form
\[
\sum_{x_1x_2-x_3x_4=H}
\alpha_{x_1}\beta_{x_2}\gamma_{x_3}\delta_{x_4}
=O(X^{3/2+\varepsilon})
\tag{8.2}
\]
for arbitrary bounded coefficient sequences, still less for four Möbius coefficients on dyadic annuli plus the Route090 Cramer constraints.

Inserting
\[
\mu(a_1)\mu(c_1)\mu(a_2)\mu(c_2)
\tag{8.3}
\]
changes the problem fundamentally. The unsigned real-density/singular-series main in (5.2) is not a main term for this signed correlation. One cannot argue

`unsigned count = main + small error`

and then assign the signed sum to the small error. The signed sum may be as large as the unsigned main unless a separate weighted cancellation theorem is proved.

Likewise, the Ramanujan completion in the special proof is a consequence of nearly complete **unweighted** residue intervals. A Möbius-weighted complete interval is no longer a Ramanujan sum; it is a new Möbius exponential/correlation object. Thus the proof ingredient does not survive insertion of the four Route090 signs for free.

---

## 9. The precise hypothetical region shows what is missing

Although the actual theorem is a no-match, its exponent is diagnostically useful.

Suppose one had a **new** theorem, not present in Chapman–Mudgal, which controlled the Cramer-constrained four-Möbius-weighted determinant discrepancy for each `\Delta` by
\[
O(X^{3/2+\varepsilon})
\tag{9.1}
\]
with no unsigned `X^2` main. Summing the `N^{s-1}` determinant values in the primitive layer would give
\[
N^{s-1}X^{3/2+\varepsilon}
=N^{\frac52m+n-1+\varepsilon}.
\tag{9.2}
\]
Diagonal order would follow throughout the nonempty region
\[
\boxed{\frac52m+n<2.}
\tag{9.3}
\]
On the symmetric line `m=n=t`, this becomes
\[
\boxed{t<4/7.}
\tag{9.4}
\]
The certified Route088 direct BC boundary on that line is `t<17/33`. Since
\[
\frac{17}{33}<\frac47,
\]
there would be a genuine surviving post-BC strip
\[
\boxed{17/33<t<4/7}
\tag{9.5}
\]
**if** such a weighted determinant-error theorem existed.

A concrete calibration is
\[
t=13/25.
\]
Then
\[
A=C=N^{13/25},\qquad B=D=N^{12/25},
\qquad BD=N^{24/25},
\]
so `\delta=1/25` and the raw unsigned second moment is
\[
N^{26/25+o(1)}.
\]
Route088 is already outside its direct BC saving region because its first exponent is
\[
\frac3{20}+\frac{33}{20}\frac{13}{25}
=\frac{126}{125}>1.
\]
The actual Chapman–Mudgal unsigned theorem aggregated over determinant values gives only
\[
N^{4t-1+o(1)}=N^{27/25+o(1)},
\]
whereas the **hypothetical weighted** `X^{3/2}` error would give
\[
N^{\frac72t-1+o(1)}
=N^{41/50+o(1)}.
\]
This makes the gap completely explicit: the exponent strength is potentially excellent, but it belongs to an **error around an unsigned main**, not to the four-Möbius weighted Route090 sum.

For comparison, if the special `X^{1+\varepsilon}` boundary error were available in an appropriate weighted annular theorem, its formal symmetric condition would be `t<2/3`. But Section 7 proves that the actual Chapman–Mudgal special geometry does not intersect a fixed positive Route090 dyadic shell, so this is only a counterfactual exponent calculation.

---

## 10. No-match certificate

For every strict-high-high power box with
\[
\alpha>1/2,\qquad \gamma>1/2,
\]
the following facts jointly block the Chapman–Mudgal route:

- The squared Route090 family is not the full determinant surface. It obeys the exact Cramer conditions `k=(a_1-a_2,c_2-c_1)`, `q=\Delta/k|N`, and `b=(N/q)(c_2-c_1)/k`, `d=(N/q)(a_1-a_2)/k` with positivity and prescribed dyadic ranges.
- The Route090 summand carries four Möbius signs. Removing those signs gives unsigned scale `N^2/(BD)=N^{1+\delta}`, whereas the target is `N polylog N`.
- Chapman–Mudgal Theorem 1.1 is an unsigned count with an `X^2` main. Summing its stated unsigned bound over the relevant determinant values yields exponent `3m+n-1>1` throughout strict high-high.
- Its `X^{3/2}` term is an error around that unsigned main; the theorem does not identify the Route090 signed sum with that error.
- Chapman–Mudgal Theorem 1.3 obtains an `X^{1+\varepsilon}` error only near the full-box extremal regime `H=X^2+O(X)`. A positive dyadic Route090 shell embedded in a common cube satisfies `|H|\le3X^2/4`, so that regime is empty here.
- The special proof's Ramanujan-sum completion is destroyed by four Möbius weights and by annular lower cutoffs; it does not constitute an arbitrary-coefficient determinant theorem.
- Any divisor/multiplicity bookkeeping from `q|N` costs at most `N^{o(1)}` and cannot supply the missing power-sized lattice-length cancellation.

Therefore
\[
\boxed{
\text{Chapman--Mudgal 2026 gives no nonempty strict-high-high Route090 box at }O(N\log^C N).
}
\]

The genuinely useful theorem suggested by this audit is much more specific than an improved unsigned determinant count: one needs a **four-coefficient, sign-preserving determinant/dispersion estimate on positive dyadic annuli, compatible with the Cramer divisor condition `\Delta/k|N`, whose aggregate off-diagonal is diagonal-order**. A per-determinant `X^{3/2+\varepsilon}` bound for the actual four-Möbius weighted family would already move the certified frontier from `t=17/33` to `t=4/7` on the symmetric line.

Goldbach remains open.

---

## Primary-source provenance

Primary source independently retrieved and audited:

- Jonathan Chapman and Akshat Mudgal, *Counting solutions to the quadratic determinant equation*, arXiv:2605.15434, current e-print source retrieved 2026-08-30.
- Audited source file: `QuadraticDeterminantPaper_arXiv.tex`.
- SHA-256 of audited TeX: `df78cfb34af096bc1a12df36918e0be4db4d901fd76668bf151b790c1af38691`.
- Relevant primary statements: Theorem 1.1 (general `X^{3/2+\varepsilon}` error), Theorem 1.3 (`X^{1+\varepsilon}+|H-X^2|` special boundary error), Proposition 1.5 (singular series and real density), Lemmas 6.2–6.3 (general sawtooth/incomplete-Kloosterman error mechanism), and Lemma 8.1 plus Section 8 (near-complete intervals and Ramanujan-sum mechanism).

Project context independently read before reaching the Chapman–Mudgal verdict: Routes086/088/089/090/093/094 and G167–G169. G180 was not used as an input to this derivation.
