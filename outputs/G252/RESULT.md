# G252 RESULT — actual Route118 first log-q moment boundaryizes exactly; no pointwise Taylor regime

Date: 2026-08-30  
Durable child: `goldbach-g252-260830`  
Logical session: `s_175277b6c8fef71f435fe192`

## Verdict

**[proved_lemma + partial constructive gain + remaining open obstruction]**

Route120's global selector moments are correct and source-faithful:
\[
C_R(1)=O_A(L^{-A}),\qquad
C_R'(1)=(e^\gamma+o(1))\log R,
\]
so
\[
\sum_q\frac{c_R(q)\log q}{q}=-(e^\gamma+o(1))\log R.
\]
However this global harmonic derivative is **not** the first-order coefficient of the actual Route118 arithmetic kernel after the additive equation is respected.

There is no legal pointwise Taylor expansion of the post-BV kernel as a smooth function of `log q/L`: after writing `g=(d,q)`, `d=ga`, `q=gb`, the equation is
\[
ak+bm=N/g,
\]
and after fixing `(d,k)` the q-dependence contains the divisor spike
\[
1_{q\mid N-dk}\mu((N-dk)/q)
\]
together with the discontinuous Type-II cutoff through `(d,q)`.

Nevertheless, one can ask a rigorous substitute: insert a Mellin weight `q^{-\eta/L}` into the **finite Route118 q-sum** and differentiate at `\eta=0`. The first logarithmic moment can then be completed across the already-negligible Type-I and high-q pieces and recombined exactly.

The resulting first-order arithmetic coefficient is
\[
\boxed{
D_R(y):=\sum_{q\mid y}c_R(q)\mu(y/q)\log q=((c_R\log)*\mu)(y).
}
\tag{G252.1}
\]
It has an exact boundary factorization and is much smaller structurally than the generic Route120 model suggests.

Let
\[
u_R(y):=\prod_{p\le R}p^{v_p(y)},\qquad
v_R(y):=y/u_R(y),
\]
so `u_R(y)` is the full R-smooth prime-power part and `v_R(y)` is R-rough. Then
\[
\boxed{
D_R(y)=\mu(v_R(y))\left[
\mu(u_R(y))1_{u_R(y)\le R}\log u_R(y)
+\sum_{\substack{s\mid u_R(y)\\s\le R}}\mu(s)\Lambda(u_R(y)/s)
\right].
}
\tag{G252.2}
\]
In particular,
\[
\boxed{s_R(y)\le R\Longrightarrow D_R(y)=0,}
\tag{G252.3}
\]
and more sharply
\[
\boxed{D_R(y)\ne0\Longrightarrow R<s_R(y)\le R^2.}
\tag{G252.4}
\]
Thus the exact first `log q` moment of the actual divisor-localized kernel **vanishes identically on the selector-admitted fibers** and is forced onto the one-toggle small-radical boundary.

For squarefree `y`, writing `S=s_R(y)`, (G252.2) simplifies to the completely explicit coefficient
\[
\boxed{
D_R(y)=\mu(y)\left(
1_{S\le R}\log S
-\sum_{\substack{p\mid S\\S/p\le R}}\log p
\right).
}
\tag{G252.5}
\]
Hence on the excluded side `S>R`,
\[
\boxed{
D_R(y)=-\mu(y)
\sum_{\substack{p\mid S\\S/p\le R}}\log p.
}
\tag{G252.6}
\]
The first-order term therefore survives exactly as a weighted threshold-crossing coefficient; it is not merely “of size `log R`.”

This is a **genuine first-moment deletion** relative to the generic Route120 guardrail: the bulk selector-admitted component has zero first coefficient exactly. It does **not** prove the Route118 zeroth-order Type-II aggregate is small. The surviving first-moment boundary correlation is still a fixed-target two-sign object, so Goldbach remains OPEN.

---

## 1. Source-faithful zero and first harmonic moments

Set
\[
M_R(z)=\sum_{s\le R}\frac{\mu(s)}{s^z},\qquad
H_R(z)=\prod_{p\le R}(1-p^{-z})^{-1},\qquad
C_R(z)=M_R(z)H_R(z).
\]
The cached Huang--Li primary TeX, Lemma 2 proof, explicitly uses the factor `1/\zeta(1+s)`, differentiates the Dirichlet series, applies truncated Perron, shifts to a classical zeta zero-free contour, and obtains an `e^{-c\sqrt{\log R}}` error. The same standard contour/partial-summation input applied to the unweighted truncated Möbius factor gives, for fixed `j`,
\[
M_R^{(j)}(1)=\left(\frac1\zeta\right)^{(j)}(1)
+O_j((\log R)^{O_j(1)}e^{-c\sqrt{\log R}}).
\]
Since
\[
\frac1{\zeta(z)}=(z-1)-\gamma(z-1)^2+O((z-1)^3),
\]
we obtain
\[
M_R(1)=O((\log R)^C e^{-c\sqrt{\log R}}),
\qquad
M_R'(1)=1+O((\log R)^C e^{-c\sqrt{\log R}}).
\]
At `log R=(loglog(3N))^3`, the error is `O_A(L^{-A})` for every fixed `A`.

Mertens' product theorem gives
\[
H_R(1)=e^\gamma\log R(1+o(1)),
\]
and
\[
\frac{H_R'(1)}{H_R(1)}
=-\sum_{p\le R}\frac{\log p}{p-1}
=-\log R+O(1).
\]
Therefore
\[
C_R(1)=O_A(L^{-A}),
\]
while
\[
C_R'(1)=M_R'(1)H_R(1)+M_R(1)H_R'(1)
=(e^\gamma+o(1))\log R.
\]
Because
\[
C_R'(1)=-\sum_q\frac{c_R(q)\log q}{q},
\]
Route120's zero and first logarithmic moments are confirmed.

The important G252 correction is interpretive: these are moments against the **smooth harmonic test `1/q`**. They are not automatically the moments of the divisor-localized Route118 kernel.

---

## 2. A legal first-moment diagnostic for the post-BV kernel

Let
\[
K_q^{\rm II}(N)
:=\sum_{\substack{dk+qm=N\\
d/(d,q)>X_q^{1/2}/(\log X_q)^B}}
\mu(d)\mu(m)\log k,
\qquad X_q=N/q.
\]
For a fixed integer `j>=0`, define
\[
T_j^{\rm II}(N;Q)
:=\sum_{q\le Q}c_R(q)(\log q)^jK_q^{\rm II}(N).
\]
The Route118 Type-I argument survives an extra fixed power of `log q`, because
\[
\sum_{q\le Q}\frac{|c_R(q)|\tau(q)(\log q)^j}{q}
\le (\log Q)^j\sum_q\frac{|c_R(q)|\tau(q)}q
\ll (\log Q)^j(\log R)^4,
\]
and `log Q=O_A((loglog N)^4)`. Asking Murty--Vatwani/Siebert--Wolke for fixed spare logarithmic saving absorbs this factor.

Likewise the smooth reciprocal Rankin tail used in Route118 remains arbitrary-log small after multiplying by any fixed `(log q)^j`; enlarge the constant in the subpower cutoff if necessary. Therefore, for `j=1`,
\[
\boxed{
T_1^{\rm II}(N;Q)
=
\sum_{q\ge1}c_R(q)\log q
\sum_{dk+qm=N}\mu(d)\mu(m)\log k
+O_A(NL^{-A}).
}
\tag{G252.7}
\]
Now fix `(d,k)` and put `y=N-dk`. The inner q-sum is over divisors `q|y`, with `m=y/q`, so (G252.7) becomes
\[
\boxed{
T_1^{\rm II}(N;Q)
=\sum_{dk<N}\mu(d)\log k\,D_R(N-dk)
+O_A(NL^{-A}).
}
\tag{G252.8}
\]
This is the exact first logarithmic moment of the post-BV q-aggregate, up to an arbitrary-log error already paid for by Route118.

Equivalently, for the finite Mellin deformation
\[
\mathcal T(\eta)
:=\sum_{q\le Q}c_R(q)q^{-\eta/L}K_q^{\rm II}(N),
\]
we have the rigorous derivative identity
\[
\boxed{
\mathcal T'(0)
=-\frac1L\sum_{dk<N}\mu(d)\log k\,D_R(N-dk)
+O_A(NL^{-A}).
}
\tag{G252.9}
\]
This deformation is legal because it changes only the finite q-weight. It should not be confused with a nonexistent pointwise Taylor expansion of `K_q^{II}` in q.

---

## 3. Exact derivation of the fiber coefficient

Write the logarithmic derivation of an arithmetic function as
\[
(\delta f)(n):=f(n)\log n.
\]
Then
\[
\delta(f*g)=(\delta f)*g+f*(\delta g).
\]
Route118 has
\[
c_R=b_R*h_R,
\qquad b_R(s)=\mu(s)1_{s\le R},
\qquad h_R(h)=1_{P^+(h)\le R}.
\]
Let
\[
a_R:=h_R*\mu=\mu(n)1_{P^-(n)>R}
\]
and let
\[
\lambda_R(n):=\Lambda(n)1_{P^+(n)\le R}.
\]
Because `h_R` is the indicator of R-smooth integers,
\[
\delta h_R=h_R*\lambda_R
\]
coefficientwise. Hence
\[
\begin{aligned}
D_R
&=(\delta c_R)*\mu\\
&=((\delta b_R)*h_R+b_R*(\delta h_R))*\mu\\
&=(\delta b_R)*a_R+b_R*a_R*\lambda_R\\
&=\boxed{(\delta b_R+b_R*\lambda_R)*a_R.}
\end{aligned}
\tag{G252.10}
\]
The first factor is R-smooth. For `y=u_R(y)v_R(y)`, a nonzero `a_R` quotient forces the unique R-smooth factor to be the complete small prime-power part `u_R(y)`, giving (G252.2).

If `s_R(y)<=R`, G246's support-gap theorem already shows every divisor term with `q>1` has `c_R(q)=0`; the `q=1` term is killed by `log1=0`. This proves (G252.3) directly.

If the second term in (G252.2) is nonzero, then for some `s<=R` with `mu(s)ne0`,
\[
u_R(y)/s=p^j
\]
for a prime `p<=R`, because `Lambda` is supported on prime powers. Therefore
\[
s_R(y)=\operatorname{rad}(u_R(y))\le sp\le R^2.
\]
Combining with (G252.3) proves (G252.4).

For squarefree `y`, `u_R(y)=S=s_R(y)`. Since `Lambda(S/s)` is nonzero only when `S/s=p` is prime,
\[
(b_R*\Lambda)(S)
=\sum_{\substack{p\mid S\\S/p\le R}}\mu(S/p)\log p,
\]
which gives (G252.5)--(G252.6).

---

## 4. Exact component where the first moment cancels

There are two useful exact cancellations.

### 4.1 Selector-admitted fibers

If `s_R(y)<=R`, every `q>1` divisor contribution is individually zero and the `q=1` logarithm is zero. Thus
\[
D_R(y)=0
\]
term-by-term. This is stronger than cancellation after summation.

### 4.2 Complementary-divisor identity

Define the complementary m-log moment
\[
\widetilde D_R(y)
:=\sum_{q\mid y}c_R(q)\mu(y/q)\log(y/q).
\]
Since `log q+log(y/q)=log y`,
\[
\boxed{
D_R(y)+\widetilde D_R(y)
=\nu_R(y)\log y.
}
\tag{G252.11}
\]
On selector-excluded fibers `s_R(y)>R`, the right side is zero, so the q-log and complementary m-log moments cancel exactly. Therefore a future transformation whose first variation is genuinely symmetric in `log q` and `log m` can gain an exact cancellation on the excluded side.

The actual Route118 post-BV kernel is not symmetric in this way: the cutoff is imposed through `d/(d,q)` and `X_q=N/q`, so (G252.11) cannot by itself remove the surviving boundary term.

---

## 5. Why there is no legal Taylor regime in q

For fixed `q,d`, put
\[
g=(d,q),\qquad d=ga,\qquad q=gb,\qquad(a,b)=1.
\]
Solutions require `g|N` and satisfy
\[
ak+bm=N/g.
\]
Thus q changes, discontinuously,

- the divisor `g=(d,q)` and the condition `g|N`;
- the reduced slope `b=q/g`;
- the residue class `m\equiv b^{-1}(N/g)\pmod a`;
- the endpoint `X_q=N/q`;
- the Type-II threshold `a>\sqrt{N/q}/(\log(N/q))^B`;
- and, after fixing `(d,k)`, the exact divisor localization `q|N-dk` and sign `mu((N-dk)/q)`.

Therefore q does **not** enter only through a slowly varying real parameter such as `N/q`. The map is supported on an arithmetic divisor lattice and has gcd jumps. Replacing it by
\[
\frac Nq G(\log q/L)
\]
without a new averaging theorem is not a legal approximation.

This also explains why the global coefficient `-e^gamma log R` from Route120 is not the right arithmetic first coefficient after recombination: the divisor constraint projects it to the boundary function `D_R(y)`.

---

## 6. What the new boundaryization does and does not buy

Equation (G252.4) is a real structural gain. The first q-log moment is not spread over all selector-excluded fibers; it is forced into the narrow one-toggle collar
\[
R<s_R(y)\le R^2.
\]
For squarefree y it is exactly the pivotal-prime weight (G252.6). This is the same qualitative cutoff-crossing anatomy seen in Routes105/106, now derived as the **first Mellin derivative of the Route118 selector projection**.

But the fixed-target correlation
\[
\boxed{
\mathcal B_1(N)
:=\sum_{dk<N}\mu(d)\log k\,D_R(N-dk)
}
\tag{G252.12}
\]
remains a two-sign affine correlation. The fact that the small radical of `D_R` lies in `(R,R^2]` gives excellent one-variable Fourier/BV structure, but does not by itself estimate the reflected convolution after the Route118 square-root Type-I range has already been exhausted. This is exactly the fixed-N gap emphasized by G232/Route117.

So G252 does **not** claim `\mathcal B_1(N)=o(N)`, and does not claim Route118.13.

---

## 7. Correct weaker theorem interface

If a future argument really produces a first-order Mellin/smoothing comparison with perturbation size `1/L`, the correct theorem to request is not a pointwise Taylor coefficient for `K_q^{II}`. It is the exact boundary correlation
\[
\boxed{
\mathcal B_1(N)=o(N).
}
\tag{G252.13}
\]
By (G252.9), this would make the first-order deformation term `o(N/L)`. An arbitrary-log bound for `\mathcal B_1` would of course be stronger.

More generally define the divisor-localized logarithmic moments
\[
D_{R,j}(y):=\sum_{q\mid y}c_R(q)\mu(y/q)(\log q)^j,
\]
and theorem-facing correlations
\[
\mathcal B_j(N):=\sum_{dk<N}\mu(d)\log k\,D_{R,j}(N-dk).
\]
These are legal arithmetic objects. A future smoothing argument should prove estimates for the needed `mathcal B_j` directly, together with an independently justified remainder formula, rather than assume that `q<=N^{o(1)}` makes the raw Type-II kernel differentiable.

For `j=1`, G252 gives the exact coefficient and support theorem (G252.2)--(G252.6). The estimate (G252.13) remains OPEN.

---

## 8. Finite exact sanity checks

A dependency-free checker evaluated the direct divisor definition (G252.1) and the formula (G252.2) for every `y<=2000` at `R=5,10,30`.

- maximum numerical discrepancy was below `4.5e-15`;
- no `y` with `s_R(y)<=R` had nonzero `D_R(y)`;
- no nonzero example had `s_R(y)>R^2`.

Examples include repeated-prime small parts (`y=12,18,20,28,45`), so the general prime-power formula, not only the squarefree simplification, was tested. This is finite evidence only; the proof is the convolution derivation above.

---

## 9. Classification

| statement | G252 classification |
|---|---|
| `C_R(1)=O_A(L^-A)` | **PROVED from classical zero-free/Perron or Mertens partial summation** |
| `C_R'(1)~e^gamma log R` | **PROVED** |
| global first harmonic moment `sum c_R(q)log q/q` is nonzero | **PROVED** |
| actual Route118 kernel is smooth in `log q/L` | **FALSE / no legal Taylor regime** |
| extra fixed powers of `log q` preserve Type-I/high-q negligibility | **PROVED for each fixed power** |
| post-BV first q-log moment recombines to (G252.8) | **PROVED** |
| exact coefficient formula (G252.2) | **PROVED** |
| first coefficient vanishes on `s_R(y)<=R` | **PROVED termwise** |
| nonzero first coefficient implies `R<s_R(y)<=R^2` | **PROVED** |
| squarefree pivotal-prime formula (G252.6) | **PROVED** |
| complementary q-log/m-log identity (G252.11) | **PROVED** |
| boundary first-moment correlation `\mathcal B_1(N)=o(N)` | **OPEN** |
| Route118 final Type-II aggregate `o(N/L)` | **OPEN** |
| Goldbach conjecture | **OPEN** |

## Bottom line

Route120's simple Mellin zero is real, but its generic first derivative `~e^gamma log R` is not the final word for the actual Route118 arithmetic kernel. Once the additive divisor constraint is respected and the already-negligible Type-I/tail pieces are legally restored, the first `log q` moment has the exact fiber coefficient `D_R(y)`. That coefficient is zero on every selector-admitted fiber and is supported only on the one-toggle small-radical boundary `R<s_R(y)<=R^2`, with explicit pivotal-prime weight in the squarefree case.

This is a genuine extra structural deletion at first order, but not a Goldbach proof: the surviving boundary derivative is still a fixed-target two-Mobius correlation. The correct next interface for any signed-q smoothing attempt is the boundary correlation (G252.13), not a fictitious Taylor series for the discontinuous Route118 kernel.

**Goldbach remains OPEN.**
