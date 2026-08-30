# G251 RESULT — hostile audit of Route120 selector zero/first-log moments

Date: 2026-08-30  
Durable child: `goldbach-g251-260830`  
Logical session: `s_9794f40f3f3ba1b1dd09765e`  
Active run: `r_3878f49f35a4295c024cc4e2`

## Verdict

**PASS WITH A PRECISION/UNIFORMITY REPAIR. Route120 survives hostile audit.**

Let
\[
L:=\log(3N),\qquad \ell:=\log\log(3N),\qquad
R:=\exp(\ell^3),\qquad r:=\log R=\ell^3,
\]
and
\[
c_R=b_R*h_R,\qquad
b_R(s)=\mu(s)1_{s\le R},\qquad
h_R(h)=1_{P^+(h)\le R}.
\]
Define
\[
C_R(z):=\sum_{q\ge1}\frac{c_R(q)}{q^z},\qquad
M_R(z):=\sum_{s\le R}\frac{\mu(s)}{s^z},\qquad
H_R(z):=\prod_{p\le R}(1-p^{-z})^{-1}.
\]

All six statements explicitly requested in G251 are valid. The main sharpenings are:

1. the factorization `C_R=M_RH_R` is exact already for `Re z>0`, not merely for `Re z>1` followed by continuation;
2. the truncated derivative can be justified directly by the same source-level Perron/zero-free contour used by Huang--Li, and partial summation gives the concrete fixed-order error
   \[
   M_R^{(j)}(1)
   =\left(\frac1\zeta\right)^{(j)}(1)
   +O_j\!\left(r^{j+1/2}e^{-c\sqrt r}\right)
   \qquad(j\ge0\text{ fixed});
   \]
   in particular
   \[
   \boxed{M_R'(1)=1+O\!\left(r^{3/2}e^{-c\sqrt r}\right)};
   \]
3. the second and third signed logarithmic selector moments have definite leading constants:
   \[
   \boxed{
   \sum_q\frac{c_R(q)(\log q)^2}{q}
   =-(2e^\gamma+o(1))r^2,
   }
   \]
   \[
   \boxed{
   \sum_q\frac{c_R(q)(\log q)^3}{q}
   =-\left(\frac92e^\gamma+o(1)\right)r^3;
   }
   \]
4. more generally, for every **fixed** `j>=1`,
   \[
   \sum_q\frac{c_R(q)(\log q)^j}{q}=O_j(r^j).
   \]
   Therefore every fixed bounded Taylor term of order `j>=2` divided by `L^j` contributes `o(N/L)`. This statement is **not** uniform in an `N`-dependent Taylor order, in coefficients growing with `N`, or in uncontrolled derivatives of a remainder. Route120 should say this explicitly.

The first-order guardrail is therefore genuine. A local kernel
\[
\frac Nq\left(A_0+A_1\frac{\log q}{L}+\cdots\right)
\]
with fixed nonzero `A_1` has a selector contribution of size
\[
-(e^\gamma+o(1))A_1\frac{Nr}{L},
\]
which is larger than the desired `N/L` scale by the growing factor `r=\log R`.

This is only a smooth-kernel diagnostic. The actual Route118 kernel has divisor localization and a jumping gcd-dependent Type-II cutoff, so none of these Taylor cancellations proves the remaining affine two-Möbius estimate. **Goldbach remains OPEN.**

---

## 1. Exact Dirichlet-series factorization

Because
\[
c_R(q)=\sum_{sh=q}\mu(s)1_{s\le R}1_{P^+(h)\le R},
\]
we may form the Dirichlet series coefficientwise. For `Re z>0`, `M_R(z)` is finite and
\[
\sum_{P^+(h)\le R}\frac1{h^z}
=\prod_{p\le R}\sum_{a\ge0}p^{-az}
=\prod_{p\le R}(1-p^{-z})^{-1}
\]
converges absolutely because there are only finitely many primes and every geometric series converges in that half-plane. Hence
\[
\boxed{C_R(z)=M_R(z)H_R(z)\qquad(\Re z>0).}
\tag{G251.1}
\]

Thus Route120.1 is exact; its stated initial domain `Re z>1` is conservative rather than wrong.

---

## 2. Source-faithful zero-free/Perron input

The primary Huang--Li TeX factors a coefficient Dirichlet series through `1/zeta(1+s)`, applies finite Perron on
\[
\sigma_0=1/\log R,
\]
shifts to
\[
\sigma_1=-c_0/\log T
\]
inside the classical de la Vallée Poussin zero-free region, and takes
\[
T=\exp(c\sqrt{\log R}).
\]
Its displayed Perron error is polynomial in `log R` times `T^{-1}`, while the shifted line contributes a polynomial logarithmic factor times
\[
R^{-c_0/\log T}=e^{-c\sqrt{\log R}}.
\]
The low-height point is handled safely by the analytic function
\[
Z(s):=\frac1{\zeta(1+s)},
\]
for which
\[
Z(s)=s-\gamma s^2+O(s^3)
\]
near zero, exactly as in the independent G106 audit.

Applying this standard contour directly to
\[
D(s):=Z'(s)
=\sum_{n\ge1}\frac{-\mu(n)\log n}{n^{1+s}}
\qquad(\Re s>0)
\]
gives a Perron integral for
\[
M_R'(1)=-\sum_{n\le R}\frac{\mu(n)\log n}{n}.
\]
When the contour crosses `s=0`, the integrand `D(s)R^s/s` has residue
\[
D(0)=Z'(0)=1.
\]
On the zero-free contour one has `D(s)=Z'(s)` bounded by a fixed power of `log T`; finite Perron truncation has the same polynomial-logarithmic shape because the coefficients are `O(log n/n)`. Consequently
\[
\boxed{
M_R'(1)=1+O\!\left(r^C e^{-c\sqrt r}\right)
}
\tag{G251.2}
\]
for some absolute fixed `C`.

This is a direct truncated-sum argument. It does **not** infer the finite derivative by differentiating the infinite series at its boundary.

---

## 3. Partial-summation sharpening for all fixed derivatives

The same classical zero-free region yields the standard Mertens bound
\[
\mathcal M(x):=\sum_{n\le x}\mu(n)
\ll x e^{-c\sqrt{\log x}}.
\tag{G251.3}
\]
This is obtained by Perron for `1/zeta(s)` with the same zero-free shift and the same balanced height `exp(c sqrt(log x))`.

For fixed `j>=0`, the tail of the differentiated Dirichlet series is
\[
\sum_{n>R}\frac{\mu(n)(-\log n)^j}{n}.
\]
Stieltjes partial summation against `\mathcal M(x)` gives
\[
\boxed{
M_R^{(j)}(1)
=\left(\frac1\zeta\right)^{(j)}(1)
+O_j\!\left(r^{j+1/2}e^{-c\sqrt r}\right).
}
\tag{G251.4}
\]
The exponent `j+1/2` is more than sufficient here; any fixed polynomial factor would give the same final logarithmic saving at the promoted cutoff.

Using
\[
\frac1{\zeta(1+w)}
=w-\gamma w^2+(\gamma^2+\gamma_1)w^3+O(w^4),
\]
we obtain
\[
M_R(1)=O\!\left(r^{1/2}e^{-c\sqrt r}\right),
\tag{G251.5}
\]
\[
\boxed{
M_R'(1)=1+O\!\left(r^{3/2}e^{-c\sqrt r}\right),
}
\tag{G251.6}
\]
\[
M_R''(1)=-2\gamma+O\!\left(r^{5/2}e^{-c\sqrt r}\right),
\tag{G251.7}
\]
and `M_R'''(1)=O(1)` with an exponentially small truncation error (indeed the limiting constant is `6(\gamma^2+\gamma_1)`).

At `r=ell^3`, every expression `r^B e^{-c sqrt r}` is
\[
\exp(-c\ell^{3/2}+O_B(\log\ell))=O_A(L^{-A})
\]
for every fixed `A`.

---

## 4. Mertens product and derivatives of `H_R`

The classical PNT with the same zero-free-region error gives, by partial summation,
\[
\sum_{p\le R}\frac1p=\log\log R+B_1+o(1)
\]
and comparison with `log zeta(s)` at `s=1+` identifies the full constant in the Euler product. Hence Mertens' product theorem gives
\[
\boxed{
H_R(1)=\prod_{p\le R}(1-1/p)^{-1}
=e^\gamma r(1+o(1)).
}
\tag{G251.8}
\]

Differentiating the finite Euler product exactly,
\[
\lambda_1:=\frac{H_R'(1)}{H_R(1)}
=-\sum_{p\le R}\frac{\log p}{p-1}.
\]
The `1/(p-1)-1/p` correction is absolutely summable after multiplication by `log p`, while PNT partial summation gives `sum_{p<=R} log p/p=r+O(1)`. Thus
\[
\boxed{
\frac{H_R'(1)}{H_R(1)}=-r+O(1).
}
\tag{G251.9}
\]
In particular
\[
H_R'(1)=-(e^\gamma+o(1))r^2.
\tag{G251.10}
\]

For the higher moments, write `lambda_j=(log H_R)^{(j)}(1)`. The exact local expansion
\[
\log H_R(z)=\sum_{p\le R}\sum_{k\ge1}\frac{p^{-kz}}k
\]
gives
\[
\lambda_j=(-1)^j
\sum_{p\le R}\sum_{k\ge1}k^{j-1}(\log p)^j p^{-k}.
\tag{G251.11}
\]
For fixed `j`, the `k>=2` part is bounded, while PNT partial summation gives the leading `k=1` term. In particular
\[
\lambda_2=\frac12r^2+O(1),
\qquad
\lambda_3=-\frac13r^3+O(1).
\tag{G251.12}
\]
Therefore
\[
H_R''(1)
=H_R(1)(\lambda_1^2+\lambda_2)
=\left(\frac32e^\gamma+o(1)\right)r^3,
\tag{G251.13}
\]
and, for every fixed `m`,
\[
\boxed{H_R^{(m)}(1)=O_m(r^{m+1}).}
\tag{G251.14}
\]

---

## 5. Reciprocal zero moment and first signed logarithmic moment

From (G251.1), (G251.5), and (G251.8),
\[
C_R(1)=M_R(1)H_R(1)
=O\!\left(r^{3/2}e^{-c\sqrt r}\right).
\]
At `r=ell^3`, this is arbitrary-logarithmically small:
\[
\boxed{C_R(1)=O_A(L^{-A})\quad\text{for every fixed }A.}
\tag{G251.15}
\]
This verifies Route120.5.

Next,
\[
C_R'(1)=M_R'(1)H_R(1)+M_R(1)H_R'(1).
\]
The second term is exponentially small compared with `r`, and (G251.6), (G251.8) give
\[
\boxed{C_R'(1)=(e^\gamma+o(1))r.}
\tag{G251.16}
\]
Because
\[
C_R'(1)=-\sum_q\frac{c_R(q)\log q}{q},
\]
we obtain
\[
\boxed{
\sum_q\frac{c_R(q)\log q}{q}
=-(e^\gamma+o(1))\log R.
}
\tag{G251.17}
\]
Thus Route120's decisive first logarithmic moment is correct in sign, scale, and constant.

---

## 6. Second signed logarithmic moment

Differentiate the product twice:
\[
C_R''
=M_R''H_R+2M_R'H_R'+M_RH_R''.
\]
The first term is `O(r)`, the last is exponentially small, while the middle term has the main contribution
\[
2(1+o(1))\,[-(e^\gamma+o(1))r^2].
\]
Hence
\[
\boxed{
C_R''(1)=-(2e^\gamma+o(1))r^2.
}
\tag{G251.18}
\]
Since the second derivative of `q^{-z}` is `+(log q)^2q^{-z}`,
\[
\boxed{
\sum_q\frac{c_R(q)(\log q)^2}{q}
=-(2e^\gamma+o(1))(\log R)^2.
}
\tag{G251.19}
\]

Thus a quadratic Taylor term
\[
A_2\frac{N}{q}\frac{(\log q)^2}{L^2}
\]
with bounded fixed `A_2` contributes
\[
-(2e^\gamma+o(1))A_2\frac{Nr^2}{L^2}.
\]
Relative to the target `N/L`, its ratio is
\[
\frac{r^2}{L}=\frac{\ell^6}{\log(3N)}\to0.
\]
So the quadratic term is harmless at the target scale.

---

## 7. Third signed logarithmic moment

Differentiate three times:
\[
C_R'''
=M_R'''H_R+3M_R''H_R'
+3M_R'H_R''+M_RH_R'''.
\]
The first term is `O(r)`, the second is `O(r^2)`, and the last is exponentially small because `H_R'''(1)=O(r^4)`. The main term is therefore
\[
3M_R'(1)H_R''(1)
=\left(\frac92e^\gamma+o(1)\right)r^3.
\]
Hence
\[
\boxed{
C_R'''(1)=\left(\frac92e^\gamma+o(1)\right)r^3.
}
\tag{G251.20}
\]
The third derivative of `q^{-z}` has sign minus, so
\[
\boxed{
\sum_q\frac{c_R(q)(\log q)^3}{q}
=-\left(\frac92e^\gamma+o(1)\right)(\log R)^3.
}
\tag{G251.21}
\]

A cubic kernel term divided by `L^3` therefore has size `O(Nr^3/L^3)`, whose ratio to `N/L` is
\[
r^3/L^2\to0.
\]
It is again harmless.

---

## 8. Every fixed higher Taylor term `j>=2` is harmless

For fixed `a>=1`, (G251.4) gives
\[
M_R^{(a)}(1)=O_a(1),
\]
whereas the `a=0` value is exponentially small. For fixed `m`, (G251.14) gives
\[
H_R^{(m)}(1)=O_m(r^{m+1}).
\]
Leibniz therefore yields, for every fixed `j>=1`,
\[
C_R^{(j)}(1)=O_j(r^j).
\tag{G251.22}
\]
Indeed the potentially larger `M_R(1)H_R^{(j)}(1)` term is exponentially small, and every non-negligible term has at least one derivative falling on `M_R`, leaving at most `H_R^{(j-1)}=O_j(r^j)`.

Equivalently,
\[
\boxed{
\sum_q\frac{c_R(q)(\log q)^j}{q}
=O_j(r^j)
\qquad(j\ge1\text{ fixed}).
}
\tag{G251.23}
\]

Suppose a genuine local kernel admits a fixed finite expansion
\[
F_N(q)=\frac Nq
\left(
A_0+A_1\frac{\log q}{L}
+\cdots+A_J\frac{(\log q)^J}{L^J}
+\text{controlled remainder}
\right),
\tag{G251.24}
\]
where `J` is fixed and the coefficients are bounded uniformly in `N`. Then the `j`-th fixed term contributes
\[
O_j\!\left(\frac{Nr^j}{L^j}\right).
\]
For every fixed `j>=2`,
\[
\frac{Nr^j/L^j}{N/L}
=\frac{r^j}{L^{j-1}}\to0.
\tag{G251.25}
\]
Thus **all fixed higher terms divided by `L^2` or more are harmless**.

The quantifiers matter. Equation (G251.23) does **not** by itself justify:

- a Taylor order `J=J(N)` tending to infinity;
- coefficients `A_j` growing with `N`;
- derivative constants hidden in `O_j` that must be summed over growing `j`;
- a remainder without a uniform derivative/absolute-moment bound.

Those situations require a separate smooth-test theorem such as the fixed-`J` tail mechanism in G246. This is the one precision repair G251 recommends for Route120's wording.

---

## 9. The local-kernel guardrail is real

For the first-order piece of (G251.24), (G251.17) gives exactly
\[
\frac{NA_1}{L}
\sum_q\frac{c_R(q)\log q}{q}
=-(e^\gamma+o(1))A_1\frac{Nr}{L}.
\tag{G251.26}
\]
If `A_1` is a fixed nonzero constant, this is not `o(N/L)`; it is larger than `N/L` by the growing factor `r=log R`.

Thus the Route120 guardrail is correct:

- the constant harmonic mode is annihilated to arbitrary logarithmic order;
- generic first variation survives at size `N log R/L`;
- every fixed bounded order `>=2` is below the `N/L` scale;
- therefore a smooth approximation to Route118 would need the first logarithmic Taylor coefficient to vanish, or acquire an additional suppression, before selector cancellation could plausibly close the target.

---

## 10. Why this still does not estimate the actual Route118 remainder

Route118's residual kernel is not a smooth function of `log q/L`. At fixed `(d,k)` it contains
\[
1_{q\mid N-dk}\,\mu((N-dk)/q),
\]
and after Type-I deletion also the discontinuous factor
\[
1_{\,d/(d,q)>\sqrt{N/q}/(\log(N/q))^B}.
\]
The exact divisor convolution reassembles to the original selector, as G246 records. Therefore the moment calculation is a **guardrail and smooth-test lemma**, not a proof that the selector-weighted affine two-Möbius Type-II aggregate is small.

No current step here controls that remaining fixed-target correlation. Goldbach remains OPEN.

---

## 11. Hostile classification

| G251 item | Verdict |
|---|---|
| exact `C_R(z)=M_R(z)H_R(z)` | **VALID; stronger domain `Re z>0`** |
| `C_R(1)=O_A(L^{-A})` | **VALID** |
| truncated `M_R'(1)=1+exp-small` | **VALID by direct Perron; sharpened by partial summation to `O(r^{3/2}e^{-c sqrt r})`** |
| `H_R(1)~e^gamma log R` | **VALID (Mertens product)** |
| `H_R'(1)/H_R(1)=-log R+O(1)` | **VALID** |
| first signed log moment `~ -e^gamma log R` | **VALID** |
| first-order kernel response `~N log R/L` if `A1!=0` | **VALID** |
| second signed log moment | **`-(2e^gamma+o(1))(log R)^2`** |
| third signed log moment | **`-(9e^gamma/2+o(1))(log R)^3`** |
| every fixed higher moment | **`O_j((log R)^j)`** |
| all fixed bounded terms `j>=2`, divided by `L^j`, harmless at `N/L` scale | **YES** |
| same statement uniformly for growing Taylor order / growing coefficients | **NOT established; Route120 should not imply this** |
| smooth-moment argument controls actual Route118 Type-II kernel | **NO** |
| Goldbach conjecture | **OPEN** |

## Parent-safe statement

> For `R=exp((loglog(3N))^3)`, the Route118 selector coefficient has exact Dirichlet series `C_R=M_RH_R` for `Re z>0`. A source-faithful Perron shift in the classical zeta zero-free region, or the resulting Mertens estimate followed by partial summation, gives for every fixed `j` the truncation formula `M_R^{(j)}(1)=(1/zeta)^{(j)}(1)+O_j((log R)^{j+1/2}e^{-c sqrt(log R)})`; in particular `M_R'(1)=1+exp-small`. Mertens' product theorem and PNT give `H_R(1)~e^gamma log R` and `H_R'/H_R=-log R+O(1)`. Consequently `C_R(1)=O_A(log^{-A}N)`, while `sum c_R(q)log q/q=-(e^gamma+o(1))log R`. Moreover the second and third signed logarithmic moments are respectively `-(2e^gamma+o(1))(log R)^2` and `-(9e^gamma/2+o(1))(log R)^3`, and for each fixed `j>=1` the `j`-th signed moment is `O_j((log R)^j)`. Hence a genuine fixed finite smooth kernel expansion has a dangerous linear term of size `N log R/log N` whenever its first coefficient is nonzero, whereas every fixed bounded term of order `j>=2` is `o(N/log N)`. This fixed-order statement is not uniform in growing Taylor order or uncontrolled coefficients/remainders. The actual Route118 divisor-localized Type-II kernel is outside this smooth class, so the remaining Goldbach obstruction is untouched.
