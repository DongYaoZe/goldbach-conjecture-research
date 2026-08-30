# G334 RESULT — opening \(\kappa=\mu*\mu\) does **not** beat the Route125 \(10/19\) wall

Status: **negative certificate / first exact no-go**. Goldbach remains **OPEN**.

This is an independent hostile duplicate of G333. I did **not** read `outputs/G333/RESULT.md` or `outputs/G333/TRACE.md`.

## 1. Benchmark independently recovered

Route125 starts from the smooth fixed-target block
\[
\sum_{ab+y=N}\mu(a)\mu(y)(\log b)W_A(a)W_B(b)W_Y(y)
\]
and inserts the exact logarithmic lift
\[
\mu(y)=-\frac1{\log y}\sum_{mf=y}(\mu*\mu)(m)\log f,
\qquad \kappa:=\mu*\mu.
\]
After smooth separation one is reduced to blocks of the form
\[
\sum_{ab+mf=N}\mu(a)\kappa(m)\,w(a,b,m,f),
\]
where logarithms and Mellin/smooth partitions cost only \(N^{o(1)}\).

On the coprime gcd layer \((a,m)=1\), Poisson in the smooth \(f\)-variable gives, for the nonzero frequencies,
\[
T_{A,M}^{\ne0}
\sim \frac FA
\sum_{a\sim A}\mu(a)
\sum_{m\sim M}\kappa(m)
\sum_{0<|h|\ll H}\gamma_h
\,e\!\left(Nh\frac{\overline m}{a}\right),
\]
with
\[
F\asymp \frac NM,
\qquad
H\asymp \frac{AM}{N}.
\]
The general gcd layer has \(a=ga_0,m=gm_0,K=N/g\), phase
\[
e\!\left(Kh\frac{\overline{m_0}}{a_0}\right),
\]
and Route125 correctly keeps \(\kappa(gm_0)\) intact. The layer \(g=1\) is therefore an exact required subfamily of any theorem-by-gcd-layer attachment.

Bettin–Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769v1, Theorem 1, p. 2, equation (1.2), applies to arbitrary coefficient sequences supported on dyadic intervals, with \((m,n)=1\) and nonzero phase parameter. Mapping
\[
M_{BC}=M,\quad N_{BC}=A,\quad A_{BC}=H,\quad \vartheta=N
\]
(or the symmetric naming convention) yields the independently recovered Route125 exponents
\[
E_1=\frac7{10}(\alpha+\beta)+\frac14\max(\alpha,\beta)+\frac3{20},
\]
\[
E_2=\frac78(\alpha+\beta)+\frac18\max(\alpha,\beta),
\]
where \(A=N^\alpha,M=N^\beta\). At \(\alpha=1/2\) and \(\beta\ge1/2\),
\[
E_1=\frac12+\frac{19}{20}\beta,
\]
so the first BC failure is exactly
\[
\boxed{\beta=\frac{10}{19}}.
\]
This benchmark agrees with the hostile-certified parent route.

## 2. Exact rank-one collapse after opening \(\kappa\)

Opening
\[
\kappa(m)=\sum_{uv=m}\mu(u)\mu(v)
\]
does not by itself create a second oscillatory coordinate. For **every** test function \(F\), exactly
\[
\boxed{
\sum_{u,v\ge1}\mu(u)\mu(v)F(uv)
=
\sum_{m\ge1}\kappa(m)F(m).
}
\]
After Poisson, before one uses factor-specific structure, the Kloosterman phase depends on \((u,v)\) only through the product \(m=uv\). Thus flattening the pair \((u,v)\) returns the original arbitrary coefficient \(\kappa(m)\) exactly. This is the first rank-one lattice collapse.

In particular, merely saying that \(u\) and \(v\) are two Möbius variables does not supply a four-dimensional theorem: the published BC theorem still sees one denominator coordinate, namely \(uv\).

## 3. Fixing one factor and applying ordinary BC is strictly worse

Dyadically write
\[
U=N^\rho,\qquad V=N^\sigma,\qquad UV\asymp M,
\qquad \rho+\sigma=\beta.
\]
Fix \(u\sim U\). After reciprocity,
\[
e\!\left(Nh\frac{\overline{uv}}a\right)
=
 e\!\left(-Nh\frac{\overline a}{uv}\right)
 e\!\left(\frac{Nh}{auv}\right),
\]
and the last factor is a bounded smooth perturbation on the dyadic box.

If one simply applies ordinary Bettin–Chandee to the sparse denominator sequence \(n=uv\sim M\) for each fixed \(u\), BC already allows arbitrary/sparse coefficients. The only norm gain is
\[
\|\beta^{(u)}\|_2\asymp V^{1/2}
=M^{1/2}U^{-1/2}
\]
in place of the grouped \(M^{1/2}\), but summing the \(U\) fixed-factor families costs \(U\). Therefore the net loss is
\[
\boxed{U^{1/2}},
\]
so every BC exponent is replaced by
\[
E_i\longmapsto E_i+\frac\rho2.
\]
Hence a polynomially large factor \(U\) makes the \(10/19\) wall strictly worse. If \(U=N^{o(1)}\), there is no polynomial gain and one has essentially returned to the original grouped coefficient.

## 4. Strongest obvious rescue: Wright's fixed-denominator theorem

The nontrivial possibility is Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2, Theorem 2.1, p. 4. Wright bounds
\[
\mathcal B(M,N,A;R)
=
\sum_{a\sim A,m\sim M,n\sim N\atop(m,nR)=1}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\overline m}{nR}\right)
\]
under
\[
M\ll N^2,\qquad R\ll M^C,
\]
by
\[
M^\varepsilon\|\alpha\|\|\beta\|\|\nu\|
(AMN)^{1/2}R^{1/4}
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/4}
\]
times the five-term factor
\[
\frac1{N^{1/8}}
+\frac{R^{1/8}N^{1/8}}{M^{1/4}}
+\frac{M^{1/10}}{R^{3/20}A^{1/20}N^{3/20}}
+\frac{N^{3/20}}{A^{3/20}M^{1/5}}
+\frac{N^{3/8}}{M^{1/2}}.
\]

On the exact \(g=1\) opened Route125 layer, fix \(u\sim U\) and use reciprocity. Wright maps **legally** with
\[
M_W=A,\qquad N_W=V,\qquad A_W=H,\qquad R=u,\qquad \vartheta=-N.
\]
The coprimality condition is exactly \((a,uv)=1\). No condition \((u,v)=1\) is needed. The smooth reciprocal correction
\[
e\!\left(\frac{Nh}{auv}\right)
\]
can be separated at \(N^{o(1)}\) cost (or simply granted for a hostile upper-envelope calculation); it cannot improve exponents.

Let
\[
\eta:=\alpha+\beta-1\ge0,
\qquad H=N^\eta,
\qquad \sigma=\beta-\rho.
\]
Since
\[
\frac{NH}{AV}\asymp U,
\]
the two Wright prefactors \(R^{1/4}\) and \((1+NH/(AV))^{1/4}\) together already contribute \(U^{1/2}\) per fixed family. After the Poisson prefactor \(F/A\), coefficient \(L^2\)-norms, and the outer sum over \(u\sim U\), the five total exponents are
\[
\boxed{W_1=\alpha+\frac78\beta+\frac58\rho,}
\]
\[
\boxed{W_2=\frac34\alpha+\frac98\beta+\frac12\rho,}
\]
\[
\boxed{W_3=\frac{21}{20}\alpha+\frac45\beta+\frac12\rho+\frac1{20},}
\]
\[
\boxed{W_4=\frac{13}{20}\alpha+\beta+\frac7{20}\rho+\frac3{20},}
\]
\[
\boxed{W_5=\frac12\alpha+\frac{11}{8}\beta+\frac18\rho.}
\]
The theorem also requires
\[
\alpha\le 2\sigma=2(\beta-\rho).
\]

Every coefficient of \(\rho\) in \(W_1,\dots,W_5\) is **strictly positive**:
\[
\frac58,\ \frac12,\ \frac12,\ \frac7{20},\ \frac18.
\]
Therefore, for fixed \((\alpha,\beta)\), the best Wright polygon occurs at
\[
\rho=0,
\]
i.e. when the purported fixed factor has only subpower size and there is no genuine polynomial two-factor opening.

### The decisive wall at \(A\asymp N^{1/2}\)

Set \(\alpha=1/2\). The fourth Wright term alone gives the necessary condition
\[
W_4
=
\frac{19}{40}+\beta+\frac7{20}\rho
<1.
\]
Hence
\[
\boxed{
\beta+\frac7{20}\rho<\frac{21}{40}.
}
\]
Even in the best case \(\rho=0\), this only reaches
\[
\boxed{\beta<\frac{21}{40}=0.525},
\]
whereas direct Route125 Bettin–Chandee reaches
\[
\boxed{\beta<\frac{10}{19}=0.526315\ldots}.
\]
The gap is exact:
\[
\frac{10}{19}-\frac{21}{40}=\frac1{760}>0.
\]
At the hostile-certified BC boundary,
\[
W_4\left(\frac12,\frac{10}{19},0\right)=\frac{761}{760}>1.
\]
Thus Wright's partially-fixed-denominator theorem does **not** rescue the opened \(\kappa\) idea; it is already slightly weaker before any polynomial fixed factor is introduced, and every \(\rho>0\) worsens it further.

Fixing \(v\) instead is symmetric: replace \(\rho\) by the exponent of the chosen fixed factor. Hence choosing the smaller factor only lets one approach the \(\rho=0\) boundary; it never crosses it.

## 5. Why the apparent extra averaging cannot be recovered for free

### 5.1 Recombine the factor
If the fixed factor is not kept outside, summing it back into the denominator coefficient gives exactly
\[
\sum_{uv=m}\mu(u)\mu(v)=\kappa(m),
\]
so one is literally back at Route125 and the \(10/19\) BC wall.

### 5.2 Keep it fixed
If it is kept fixed, published BC/Wright bounds are pointwise in that fixed factor. Summing the \(U\) families costs the family cardinality. Wright's theorem partially compensates for a fixed denominator factor, but the exact ledger above shows that this compensation is insufficient.

### 5.3 Cauchy/mean-square over the fixed factor
A Cauchy step gives
\[
\left|\sum_{u\sim U}\mu(u)T_u\right|^2
\le U\sum_{u\sim U}|T_u|^2.
\]
Using only the available pointwise Wright/BC theorem on the right reproduces the same family loss. Expanding a proposed new mean square has a positive same-\(u\) diagonal and new off-diagonal Kloosterman fractions involving two fixed factors. No theorem cited here bounds that four-variable off-diagonal family with the saving needed to beat the diagonal. Taking absolute values at this point would also destroy the Möbius sign that the task explicitly requires us to preserve.

So a genuine improvement would require a **new theorem averaging the fixed denominator factor \(R\)** (or a true four-linear reciprocal-fraction theorem), not merely an algebraic opening of \(\kappa\).

### 5.4 Completion defects
Trying to promote \(u\) to an additional theorem variable while retaining the Poisson frequency \(h\) creates four active indices \((u,h,a,v)\). BC has only three coefficient slots, and Wright keeps \(R=u\) fixed. Any completion that removes this fourth variable either:

- flattens \(uv\) and returns \(\kappa\), or
- fixes one factor and pays its family count, or
- introduces an additional completed frequency/diagonal (including a zero-completion mode) not covered by the original Route125 \(h=0\) audit.

Therefore there is no legal "free fourth average" in the cited machinery.

## 6. gcd layers and zero mode

- The no-go is already exact on the \(g=1\) layer. For \(g>1\), one has \(uv=g m_0\), while the Kloosterman denominator after reciprocity is \(m_0\), and the prime factors of \(g\) can be distributed between \(u,v\). This adds bookkeeping/families; it does not remove the \(g=1\) obstruction. In particular one must **not** write \(\kappa(gm_0)=\kappa(g)\kappa(m_0)\) without coprimality.
- This certificate concerns only the nonzero Poisson family. The Route125 \(h=0\) mode is not reopened; no contradiction with its separate hostile certification was found.
- The target \(N\) remains fixed throughout. In BC/Wright it enters as the fixed nonzero phase parameter \(\vartheta=N\) (or \(N/g\)); no averaging over \(N\) was used.

## 7. Exact checks

Two dependency-free finite checks were run:

1. convolution regrouping
\[
\sum_{uv\le X}\mu(u)\mu(v)F(uv)
=
\sum_{m\le X}\kappa(m)F(m)
\]
for the nontrivial polynomial test \(F(m)=m^2-3m+7\), for every \(1\le X\le79\);
2. reciprocal-fraction identity
\[
\frac{\overline m}{a}+\frac{\overline a}{m}-\frac1{am}\in\mathbb Z
\]
for all \(2\le a,m<80\) with \((a,m)=1\).

The rational exponent checker also verified exactly
\[
\frac{10}{19}-\frac{21}{40}=\frac1{760},
\qquad
\frac{19}{40}+\frac{10}{19}=\frac{761}{760}.
\]
These computations are sanity checks of exact algebra, not evidence for Goldbach.

## 8. Frozen conclusion

The first exact no-go is:

\[
\boxed{
\text{Opening }\kappa=\mu*\mu\text{ does not create a usable extra BC average.}
}
\]

More precisely:

- regrouping the two factors returns the original arbitrary coefficient \(\kappa\) exactly;
- ordinary BC with one factor fixed loses \(U^{1/2}\) after summing the fixed-factor family;
- the strongest directly relevant published repair, Wright Theorem 2.1 for a fixed denominator factor, yields the five exponents \(W_1,\ldots,W_5\) above, all worsening with a positive fixed-factor exponent;
- at \(A\asymp N^{1/2}\), Wright term 4 forces \(\beta<21/40\) even before a polynomial split, which is strictly weaker than the certified BC wall \(\beta<10/19\).

Therefore **no positive polygon beyond \(\beta=10/19\) survives from opening \(\kappa\) using Bettin–Chandee/Wright alone**. Any future improvement must add genuinely new averaging in the fixed factor (or a new four-variable reciprocal-fraction theorem), not merely expose the divisor convolution.

Goldbach remains **OPEN**.
