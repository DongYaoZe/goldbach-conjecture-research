# G653 RESULT — hostile primary-source and normalization audit of G646

Date: 2026-08-31  
Durable child: `goldbach-g653-260831`  
Logical session: `s_0536508d096e7b3579d932bf`

## Verdict

\[
\boxed{\textbf{PASS WITH EXPLICIT INTERFACE CLARIFICATIONS.}}
\]

G646 / Route307's central singular-series obstruction survives hostile audit. No whole-route closure is obtained.

The audit independently verifies that on every legal prime-residual nonzero-shift affine cell the primitive two-prime equation has exact singular series

\[
\boxed{
\mathfrak S(A,B,C)
=2C_2
\prod_{\substack{\ell\mid ABC\\\ell>2}}
\frac{\ell-1}{\ell-2},
}
\]

with exact parity factor 2, exact gcd hypotheses

\[
(A,B)=1,\qquad(AB,C)=1,
\]

and the uniform fixed gap

\[
\boxed{
\mathfrak S(A,B,C)>\frac{33}{32}>1.
}
\]

This gap remains after removing any finite set of already-conditioned odd-prime local factors, in particular the large prime `n` which is also the character modulus. Thus the obstruction is not a double-counted `n`-local artifact.

The exact principal-character subtraction is only the uniform `n`-unit model

\[
1_{F_1\equiv F_2\ (n)}-\frac1{n-1};
\]

it does not subtract the small-prime divisor/Ramanujan spectrum of the affine singular series. The separately retained physical `k=0` Gram/diagonal compensation is disjoint from the live `k\ne0` affine family and does not remove that bias either.

Therefore G646's two-stage successor remains correctly formulated:

1. cancel or explicitly compensate the **signed arithmetic singular-series main** using the actual material/root-number/one-count coefficient;
2. prove an additional fixed-log saving for the **singular-series-centered fluctuation**.

Neither stage is currently proved. G646 correctly does **not** claim a positive lower bound for the true signed physical packet.

**U1 equality remains OPEN. Binary Goldbach remains OPEN.**

---

## 1. Primitive affine gcd audit

The hostile-certified nonzero prime-residual packet is

\[
q_i=r_ip_i,
\qquad r_i\asymp R\text{ prime},
\qquad p_i\asymp G\text{ prime},
\]

with

\[
R=H^2,\qquad RG=Q_0,\qquad HRG=P,
\qquad(q_1,q_2)=1.
\]

Write

\[
e=(h_1,h_2),\qquad h_i=e a_i,\qquad(a_1,a_2)=1,\qquad c=k/e.
\]

Then

\[
a_2r_1p_1-a_1r_2p_2=cn.
\]

G646 sets

\[
A=a_2r_1,\qquad B=a_1r_2,\qquad C=cn.
\]

A hostile concern is that Route262/G590 usually first divides by

\[
g=(h_2r_1,h_1r_2),
\]
not merely by e.

Here the two descents coincide. Indeed, put

\[
t=(a_2r_1,a_1r_2),\qquad g=et.
\]

The residual primes are distinct because `(q_1,q_2)=1`, while

\[
|a_i|\ll H/e\cdot(\log N)^{O(1)}\ll R\asymp r_j
\]
by the fixed-power identity `R=H^2`. Since `(a_1,a_2)=1`, no prime can divide both products. Hence

\[
\boxed{t=1,\qquad g=e.}
\]

So G646's displayed A,B are already the primitive Route262 slopes and

\[
\boxed{(A,B)=1.}
\]

Next, if a prime ell divides A and C, then `ell<n`, so `ell|c`. Reducing the equation modulo ell gives `B p_2=0 mod ell`; since `(A,B)=1`, this forces `ell=p_2`, impossible because `p_2~G` is a fixed power while `c` is bounded/polylogarithmic. Symmetrically,

\[
\boxed{(AB,C)=1.}
\]

**Classification:** proved exact algebra. The only repair is that G646 should state the bridge `g=e` explicitly before citing Route262/G590.

---

## 2. Exact local root count

Given one solution of

\[
Ap_1-Bp_2=C,
\]
all solutions are

\[
p_1=u_0+Bt,\qquad p_2=v_0+At.
\]

For a prime ell define

\[
\nu(\ell)=
\#\{t\bmod\ell:(u_0+Bt)(v_0+At)\equiv0\pmod\ell\}.
\]

Using `(A,B)=1` and `(AB,C)=1` gives exactly

\[
\boxed{
\nu(\ell)=
\begin{cases}
1,&\ell\mid ABC,\\
2,&\ell\nmid ABC.
\end{cases}}
\]

For ell dividing one slope, one form has one root and the other is a nonzero constant. If ell divides neither slope, both forms have one root and those roots coincide iff `ell|C`.

This is exact algebra, not a heuristic or literature import.

---

## 3. Parity factor

On nonempty physical support the giant primes are odd.

- If A and B are both odd, then C is even.
- If A and B have opposite parity, then `2|AB`.
- A and B cannot both be even because `(A,B)=1`.

Together with `(AB,C)=1`, exactly one of

\[
2\mid AB,\qquad2\mid C
\]
occurs. Therefore

\[
\boxed{2\mid ABC,\qquad\nu(2)=1.}
\]

The local ratio at 2 is

\[
\left(1-\frac12\right)\left(1-\frac12\right)^{-2}=2.
\]

So the factor `2` in G646 is exact and is not an arbitrary twin-prime normalization convention.

**Classification:** proved structural lemma.

---

## 4. Exact singular-series formula

For odd generic ell, `nu(ell)=2`, giving

\[
\left(1-\frac2\ell\right)
\left(1-\frac1\ell\right)^{-2}
=1-\frac1{(\ell-1)^2}.
\]

For odd `ell|ABC`, `nu(ell)=1`, giving

\[
\frac\ell{\ell-1}.
\]

The exceptional/generic ratio is

\[
\frac{\ell-1}{\ell-2}.
\]

Hence

\[
\boxed{
\mathfrak S(A,B,C)
=2C_2
\prod_{\substack{\ell\mid ABC\\\ell>2}}
\frac{\ell-1}{\ell-2},
}
\]

where

\[
C_2=\prod_{\ell>2}
\left(1-\frac1{(\ell-1)^2}\right).
\]

The independent checker verifies the local law and finite Euler-product versions.

**Classification:** proved exact identity / PASS.

---

## 5. Uniform lower gap

Every exceptional correction factor is greater than one, so

\[
\mathfrak S(A,B,C)\ge2C_2.
\]

Separate the prime 3:

\[
C_2
=\frac34
\prod_{\ell\ge5\text{ prime}}
\left(1-\frac1{(\ell-1)^2}\right).
\]

Using

\[
\prod_j(1-x_j)\ge1-\sum_jx_j
\]
for `0<=x_j<1`, and

\[
\sum_{\ell\ge5\text{ prime}}
\frac1{(\ell-1)^2}
\le
\sum_{m=4}^{\infty}\frac1{m^2}
<\frac5{16},
\]

gives

\[
C_2>\frac{33}{64}.
\]

Therefore

\[
\boxed{
\mathfrak S(A,B,C)>
\frac{33}{32}=1+\frac1{32}.
}
\]

No numerical evaluation of the twin-prime constant is needed.

**Classification:** proved lemma / PASS.

---

## 6. Conditioned-normalization strengthening

Because `n|C`, the formal full singular series contains an n-local factor. Since n is also the prime character modulus, a hostile normalization audit must ensure that the positive gap is not being manufactured by counting this local condition twice.

Let E be any finite set of already-conditioned odd primes and omit their Euler factors. For every remaining odd prime,

\[
L_\ell
\ge
1-\frac1{(\ell-1)^2}=:g_\ell.
\]

Thus the conditioned product satisfies

\[
\begin{aligned}
\mathfrak S_E
&=2\prod_{\substack{\ell>2\\\ell\notin E}}L_\ell\\
&\ge
2\prod_{\substack{\ell>2\\\ell\notin E}}g_\ell\\
&=
\frac{2C_2}{\prod_{\ell\in E}g_\ell}
>2C_2
>\frac{33}{32}.
\end{aligned}
\]

Hence even if the n-local factor, or finitely many other already-fixed large-prime factors, are removed from the comparison, the singular-series gap remains uniformly positive.

This is a **new normalization strengthening** of G646.

---

## 7. Divisor/Ramanujan decomposition

Let

\[
m=\operatorname{rad}(|AB|).
\]

For ell not dividing m,

\[
L_\ell=1+\frac{c_\ell(C)}{(\ell-1)^2},
\]

while for ell dividing m,

\[
L_\ell=\frac\ell{\ell-1}.
\]

Therefore

\[
\boxed{
\mathfrak S(A,B,C)
=
\frac m{\phi(m)}
\sum_{\substack{d\ge1\\(d,m)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}
}
\]

and, since

\[
\frac m{\phi(m)}
=
\sum_{s\mid m}\frac{\mu^2(s)}{\phi(s)},
\]

\[
\boxed{
\mathfrak S(A,B,C)
=
\sum_{s\mid m}\frac{\mu^2(s)}{\phi(s)}
\sum_{\substack{d\ge1\\(d,m)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
}
\]

The unique `(s,d)=(1,1)` term is 1. The remaining terms are not claimed termwise positive; their full sum is the arithmetic covariance `mathfrak S-1`.

Parity gives an explicit same-scale nontrivial mode:

- `s=2,d=1` contributes +1 when `2|AB`;
- `s=1,d=2` contributes +1 when `2|C`.

Exactly one occurs.

**Classification:** proved exact identity / PASS.

---

## 8. Primary-source audit

### Vaughan Selberg source

Primary source independently inspected:

Robert C. Vaughan, *Math 571 Chapter 4: The Selberg Sieve*, 13 January 2025. Project-cached PDF SHA-256:

`8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

The source audit confirms:

- **Theorem 1 (Selberg):** the general upper-bound framework for arbitrary nonnegative sequences with `A_d=f(d)X+R_d`;
- **Example 5:** the binary-Goldbach unit-slope model with `rho(p)=1` at determinant primes and `rho(p)=2` generically;
- **twin-prime calculation:** the dimension-two denominator and `1/(log X)^2` upper-bound scale.

The correct arbitrary-affine source chain is not “Example 5 alone”. It is

\[
\boxed{
\text{Vaughan Theorem 1}
+\text{independent affine local-root law}
+\text{dimension-two denominator calculation}.}
\]

This agrees with G591's prior source repair. No source defect affects G646's local-density input.

### Evans normalization comparison

Natalie Evans, *Correlations of Almost Primes*, MPCPS 174 (2023), 301–344, directly writes the classical singular series and normalizes the two-point correlation as

\[
\text{joint correlation}
\sim
\mathfrak S(h)
\times
(\text{one-point density})^2.
\]

Theorem 1.3 is an almost-all-shift E2 result, so it does not apply positively to the fixed-target unequal-slope G646 packet. G646's use of Evans only as a modeling/no-go comparison is source-correct.

**Classification:** primary-source PASS, with the Vaughan citation-scope clarification retained.

---

## 9. What principal-character centering subtracts

The exact hostile-certified character identity is

\[
\frac1{n-1}\sum_{\chi\ne\chi_0}|T_n(\chi)|^2
=
\sum_{x,y}a_x\overline{a_y}
\left(
1_{F(x)\equiv F(y)\ (n)}
-\frac1{n-1}
\right).
\]

Thus the principal character subtracts precisely the **uniform n-unit model**. It does not subtract any local projector at the independent small primes appearing in the Ramanujan expansion above.

In the coefficient-blind Hardy–Littlewood comparison, this uniform term corresponds to the product of the two one-point prime marginals. The natural affine joint main is instead

\[
\mathfrak S\times(\text{product of one-point marginals}).
\]

Therefore uniform centering leaves an arithmetic main proportional to

\[
\boxed{\mathfrak S-1.}
\]

The exact finite character-kernel identity is independently checked in `checker.py`.

**Classification:** exact algebra / PASS.

---

## 10. Physical compensation audit

The maintained Route253/276/293 architecture contains two deterministic subtractions:

1. the principal/uniform character mode;
2. the complete geometric `k=0` proportional Gram / prime-residual diagonal compensation.

G646's singular-series obstruction lies on the live `k\ne0` affine family. Therefore the `k=0` compensator has disjoint support and cannot cancel its small-prime arithmetic main.

No retained project term was found that subtracts the full nontrivial divisor/Ramanujan spectrum

\[
(s,d)\ne(1,1)
\]

on the nonzero affine cells.

The actual material/root-number/one-count weight is signed/complex, so a **new signed theorem could cancel this main globally**. G646 explicitly keeps that possibility open. Accordingly:

- `mathfrak S-1` is a deterministic coefficient-blind arithmetic bias;
- it is **not** a proved positive lower bound for the true physical covariance;
- cancellation of it is exactly the missing Stage-A theorem.

**Classification:** PASS; no hidden deterministic compensator found; signed cancellation remains OPEN.

---

## 11. Correct successor theorem

G646's split remains the minimal safe formulation.

### Stage A — signed arithmetic-main cancellation / compensation

For the actual signed physical coefficient W and matching uniform one-point/archimedean volume V, prove

\[
\boxed{
\left|
\sum_{\rm legal\ cells}
W\,\bigl(\mathfrak S(A,B,C)-1\bigr)\,
\mathcal V(A,B,C)
\right|
\ll Q_0P L^{-4-\delta}.
}
\]

Equivalently, cancel or explicitly project/restore the complete nontrivial small-prime divisor/Ramanujan spectrum before positivity destroys the signs.

### Stage B — singular-series-centered fluctuation

Then prove

\[
\boxed{
\left|
\sum_{\rm legal\ cells}
W\left(
\mathcal I(A,B,C)
-
\mathfrak S(A,B,C)\mathcal V(A,B,C)
\right)
\right|
\ll Q_0P L^{-4-\delta}.
}
\]

A single theorem may handle both stages jointly, but a correct proof cannot silently replace `mathfrak S` by 1.

Both stages are **OPEN**.

---

## 12. Claim classification

| Claim | G653 hostile verdict |
|---|---|
| prime-residual e-descent gives primitive affine slopes | **PASS; missing bridge `g=e` proved explicitly** |
| `(A,B)=1` | **PROVED / PASS** |
| `(AB,C)=1` | **PROVED / PASS** |
| local root count `1` exceptional / `2` generic | **PROVED / PASS** |
| parity factor 2 | **PROVED / PASS** |
| exact singular-series formula | **PROVED / PASS** |
| uniform `mathfrak S>33/32` | **PROVED / PASS** |
| gap survives conditioning away n-local factor | **PROVED; normalization strengthening** |
| divisor/Ramanujan expansion | **PROVED / PASS** |
| nontrivial modes all positive termwise | **NO CLAIM; not needed** |
| principal character subtracts full singular series | **NO** |
| principal character subtracts uniform n-unit model | **EXACT / PASS** |
| zero-shift compensation removes nonzero affine bias | **NO; disjoint support** |
| existing physical term explicitly compensates small-prime bias | **NONE FOUND** |
| signed physical coefficient may cancel bias | **OPEN / possible** |
| Vaughan Example 5 alone sources arbitrary slopes | **NO; source-scope repair** |
| Vaughan Theorem 1 + local roots sources sieve interface | **YES / PRIMARY-SOURCE PASS** |
| Evans applies positively to fixed G646 packet | **NO** |
| Evans supports singular-series/product-marginal normalization | **YES, comparison only** |
| Stage-A signed arithmetic-main cancellation | **OPEN** |
| Stage-B singular-series-centered fixed-log saving | **OPEN** |
| U1 equality | **OPEN** |
| Goldbach | **OPEN** |

---

## 13. Exact checker

`outputs/G653/checker.py` independently verifies:

- 28,560 `g=e` bridge instances;
- 70 local-root cases;
- 7 finite singular-product identities;
- 7 finite divisor/Ramanujan identities;
- 7 parity-mode cases;
- the rational lower-gap target `2*C2>33/32>1`;
- exact nonprincipal-character centering kernels for six prime moduli.

Current output:

```text
g=e bridge checks: 28560
local-root checks: 70
finite singular-product checks: 7
finite Ramanujan/divisor checks: 7
parity-mode checks: 7
uniform lower-gap target: 2*C2 > 33/32 > 1
principal-character kernel checks: PASS
ALL ASSERTIONS PASSED
```

Finite computations are diagnostic only.

---

## Reusable statement

A parent-safe promoted statement, conditional only on the already-certified U1 equality geometry, is:

> **On every admissible prime-residual nonzero-shift affine cell, after the exact material gcd descent the giant-prime pair has primitive coprime slopes and singular series**
> \[
> \mathfrak S(A,B,C)
> =2C_2\prod_{\ell\mid ABC,\ell>2}\frac{\ell-1}{\ell-2}
> >33/32.
> \]
> **The same fixed gap survives removal of any finite set of already-conditioned odd-prime local factors. Principal-character centering removes only the uniform character-modulus model, while geometric zero-shift compensation acts only on `k=0`. Hence a coefficient-blind positive affine prime-pair asymptotic centered only by the principal mode leaves an order-one arithmetic main. A successful proof must retain the physical signed coefficient long enough to cancel/compensate that main, and must still control the singular-series-centered fluctuation.**

This is a structural obstruction/theorem target, not a U1 deletion.

## Goldbach

\[
\boxed{\textbf{OPEN}.}
\]
