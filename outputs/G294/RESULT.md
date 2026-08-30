# G294 RESULT — exact q/m-symmetric Mellin deformation collapses to a y-weight; hard atom is not reduced

Date: 2026-08-30  
Durable child: `goldbach-g294-260830`  
Logical session: `s_38c62ebc81fd271c730bb2d9`

## Verdict

**[proved_lemma + exact negative obstruction]**

Route123's complementary first-moment identity can indeed be promoted to a completely legitimate finite deformation of the **full Route118 selector packet**, with no Taylor expansion of the discontinuous Type-II kernel.

But the natural exact symmetrization has a rigidity defect: once the q- and complementary-m Mellin variations are given equal coefficients, the finite weight collapses identically to a function of the product `qm=y`. Hence the deformation is only a smooth reweighting of the original selector
\[
\nu_R(y)=\mu(y)1_{s_R(y)\le R}.
\]
It cancels selector-excluded fibers to **all orders**, but it does not create any new cancellation on selector-retained fibers, where the correction band is absent and the `q=1` atom remains isolated.

After restoring Route118's Type-I and high-q pieces, the same statement survives with arbitrary-log error. The `q=1`, `k=2` slice remains a fixed-target additive two-Möbius correlation with only a smooth positive complementary weight. Driving the deformation to a heavily damped endpoint merely rewrites the original hard packet as an integral of equally hard retained-selector derivative correlations.

So the zeroth-order hard atom is **not reduced**. The q-only first derivative of Route123 boundaryizes onto `R<s_R(y)<=R^2`; enforcing exact q/m symmetry cancels that excluded-side boundary, but moves the first variation back onto the original retained selector support through `nu_R(y) log y`.

**Goldbach remains OPEN.**

---

## 1. Setup

Let
\[
L=\log(3N),
\qquad
R=\exp((\log\log(3N))^3),
\]
and let Route118's exact selector factorization be
\[
\nu_R=c_R*\mu,
\qquad
c_R(q)=1_{P^+(q)\le R}
\sum_{\substack{s\mid q\\s\le R}}\mu(s).
\]
After the exact identity `Lambda=mu*log`, the reflected prime-selector face is
\[
\boxed{
\mathcal P_R(N)
=\sum_{q<N}c_R(q)
\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
}
\tag{G294.1}
\]

Route123 defines
\[
D_R(y)=\sum_{q\mid y}c_R(q)\mu(y/q)\log q,
\]
\[
\widetilde D_R(y)=
\sum_{q\mid y}c_R(q)\mu(y/q)\log(y/q),
\]
and proves exactly
\[
\boxed{D_R(y)+\widetilde D_R(y)=\nu_R(y)\log y.}
\tag{G294.2}
\]
In particular, on selector-excluded fibers `s_R(y)>R`, the two first moments cancel.

---

## 2. Exact two-factor Mellin deformation

For real `alpha,beta,eta`, define the finite divisor-fiber coefficient
\[
F_{\alpha,\beta}(\eta;y)
:=\sum_{qm=y}c_R(q)\mu(m)
q^{-\alpha\eta/L}m^{-\beta\eta/L}.
\tag{G294.3}
\]
This is a legitimate coefficient deformation. The arithmetic equation, gcd conditions, endpoints and Type-II indicator are not expanded or differentiated.

At `eta=0`,
\[
F_{\alpha,\beta}(0;y)=\nu_R(y).
\]
Differentiating the **finite** divisor sum gives
\[
\boxed{
\partial_\eta F_{\alpha,\beta}(0;y)
=-\frac1L\left(
\alpha D_R(y)+\beta\widetilde D_R(y)
\right).
}
\tag{G294.4}
\]
Using (G294.2),
\[
\partial_\eta F_{\alpha,\beta}(0;y)
=-\frac1L\left(
(\alpha-\beta)D_R(y)
+\beta\nu_R(y)\log y
\right).
\tag{G294.5}
\]
Therefore on an excluded fiber,
\[
\boxed{
\nu_R(y)=0
\Longrightarrow
\partial_\eta F_{\alpha,\beta}(0;y)
=-\frac{\alpha-\beta}{L}D_R(y).
}
\tag{G294.6}
\]
So wherever the Route123 boundary coefficient `D_R` is nonzero, exact first-order cancellation of the excluded fiber forces equal q/m Mellin coefficients.

This identifies the natural symmetric choice
\[
\alpha=\beta.
\]

---

## 3. Symmetry collapses the whole finite deformation

Take `alpha=beta=1`. Then each factorization `y=qm` satisfies
\[
q^{-\eta/L}m^{-\eta/L}
=(qm)^{-\eta/L}=y^{-\eta/L}.
\]
Consequently
\[
\boxed{
F_{1,1}(\eta;y)
=y^{-\eta/L}
\sum_{qm=y}c_R(q)\mu(m)
=\nu_R(y)y^{-\eta/L}
}
\tag{G294.7}
\]
for **every real eta**, not just infinitesimally.

This is the main G294 lemma.

It gives more than the requested first-order excluded-fiber cancellation:
\[
s_R(y)>R
\quad\Longrightarrow\quad
F_{1,1}(\eta;y)=0
\qquad\text{for all eta}.
\tag{G294.8}
\]
But the reason is completely rigid: the symmetric deformation has collapsed to a function of `y=qm`, so it is merely the original selector projector multiplied by a smooth complementary-share weight.

Thus the q/m symmetry does **not** produce a new signed averaging family.

---

## 4. Exact deformed full packet

Define
\[
\mathcal T(\eta;N)
:=
\sum_{q<N}c_R(q)q^{-\eta/L}
\sum_{dk+qm=N}
\mu(d)\mu(m)m^{-\eta/L}\log k.
\tag{G294.9}
\]
Reassembling `y=qm` and using (G294.7),
\[
\boxed{
\mathcal T(\eta;N)
=
\sum_{dk+y=N}
\mu(d)\nu_R(y)(\log k)y^{-\eta/L}.
}
\tag{G294.10}
\]
In particular,
\[
\mathcal T(0;N)=\mathcal P_R(N).
\]
Differentiation is again exact because the sum is finite:
\[
\boxed{
\mathcal T'(\eta;N)
=-\frac1L
\sum_{dk+y=N}
\mu(d)\nu_R(y)(\log k)(\log y)y^{-\eta/L}.
}
\tag{G294.11}
\]
At `eta=0`, the symmetric first variation is therefore supported on the **retained** selector fibers, not the Route123 excluded boundary:
\[
\mathcal T'(0;N)
=-\frac1L
\sum_{dk+y=N}
\mu(d)\nu_R(y)(\log k)(\log y).
\tag{G294.12}
\]
So the q-only derivative boundaryization has been traded away, but the price is a return to the original hard selector support.

---

## 5. Type-I and high-q pieces restore uniformly

The deformation does not invalidate Route118's certified analytic cleanup.

For `eta>=0`,
\[
0<q^{-\eta/L},m^{-\eta/L}\le1.
\]

### High-q tail

Before expanding Lambda in the absolute majorant,
\[
\left|
\sum_{m<N/q}
\mu(m)m^{-\eta/L}\Lambda(N-qm)
\right|
\le \frac{NL}{q}.
\tag{G294.13}
\]
Hence Route118/G243's exact smooth reciprocal tail estimate applies with no larger majorant, so the same subpower cutoff
\[
Q_A=\exp(O_A((\log\log N)^4))
\]
removes `q>Q_A` by `O_A(NL^{-A})`, uniformly in `eta>=0`.

### Actual-modulus Type I

Fix `(q,d)`, put
\[
g=(d,q),
\qquad
a=d/g,
\qquad X_q=N/q.
\]
If `g\nmid N` there is no solution; if `g\mid N`, `m` lies in one residue class modulo `a`. For fixed `(q,a)`, the possible `g` are divisors of q, so the family count is at most `tau(q)`.

The exact progression weight is
\[
w_\eta(m)=m^{-\eta/L}
\log\frac{N-qm}{d}.
\]
For `eta>=0` it is nonnegative decreasing, and both its supremum and total variation are `O(L)` uniformly in eta.

The only external theorem used here was independently source-audited from the cached primary paper:

M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111–123, **Proposition 3, p.115** (there attributed to Corollary 1 of Siebert–Wolke). It states that for every `C>0` there is `B=B(C)` such that
\[
\sum_{a\le X^{1/2}/(\log X)^B}
\max_{r\bmod a}\max_{Y\le X}
\left|
\sum_{m\le Y\atop m\equiv r\,(a)}\mu(m)
\right|
\ll_C \frac{X}{(\log X)^C}.
\tag{G294.14}
\]
There is no coprimality restriction on `r`; the endpoint is maximal; the averaging variable is the progression modulus `a`; the fixed Goldbach target N only selects the residue class and endpoint.

After Abel summation,
\[
|S^I_{q,\eta}|
\ll_C
L\tau(q)\frac{X_q}{(\log X_q)^C}.
\tag{G294.15}
\]
Using Route118's exact coefficient ledger
\[
\sum_q\frac{|c_R(q)|\tau(q)}q
\ll(\log R)^4,
\tag{G294.16}
\]
and `log X_q\asymp L` for `q<=Q_A`, one gets
\[
\sum_{q\le Q_A}
|c_R(q)|q^{-\eta/L}|S^I_{q,\eta}|
\ll_C
N L^{1-C}(\log R)^4
=O_A(NL^{-A})
\tag{G294.17}
\]
with spare logarithmic powers, uniformly for `eta>=0`.

Thus the post-BV deformed Type-II packet equals the exact full packet (G294.10) up to arbitrary-log error. No gcd layer, endpoint, zero mode or outer family count is dropped. No Poisson transform is used, so there is no zero mode to hide.

---

## 6. The q=1 atom survives the deformation

The Route118 support gap
\[
c_R(q)=0\qquad(2\le q\le R)
\]
is unchanged. Therefore the ordinary smooth q-localizer from Route121/G247 still isolates q=1.

The deformed post-BV q=1 atom is
\[
\boxed{
\mathcal U_1(\eta;N)
=
\sum_{dk+m=N\atop d>\sqrt N/L^B}
\mu(d)\mu(m)m^{-\eta/L}\log k.
}
\tag{G294.18}
\]
If a theorem is also stable under localization to `k=2`, writing `N=2M` gives
\[
\boxed{
\mathcal U_{1,2}(\eta;2M)
=-(\log2)
\sum_{\sqrt N/L^B<d<M}
\mu(d)\mu(M-d)1_{M-d\text{ odd}}
[2(M-d)]^{-\eta/L}.
}
\tag{G294.19}
\]
This is the same every-target additive two-Möbius obstacle as Route121, only with a smooth positive weight. For bounded eta on a central complementary range, that weight is of constant order.

Hence the exact q/m symmetrization does not evade the `q=1/b=2` no-go. A localization-stable theorem would still be as strong as the old hard atom estimate.

---

## 7. Sending eta to an easy endpoint only moves the obstruction

Because (G294.10) is a finite sum,
\[
\lim_{\eta\to\infty}\mathcal T(\eta;N)
=\sum_{dk=N-1}\mu(d)\log k
=\Lambda(N-1).
\tag{G294.20}
\]
The endpoint is negligible compared with `N/L`.

But integrating (G294.11) gives the exact homotopy identity
\[
\boxed{
\mathcal P_R(N)-\Lambda(N-1)
=
\frac1L\int_0^\infty
\sum_{dk+y=N\atop y>1}
\mu(d)\nu_R(y)(\log k)(\log y)
 y^{-\eta/L}
\,d\eta.
}
\tag{G294.21}
\]
For each fixed `y>1`,
\[
\frac1L\int_0^\infty
(\log y)y^{-\eta/L}\,d\eta=1.
\]
Thus (G294.21) is exactly a redistribution of the original packet, not a saving.

This freezes the first exact obstruction for the proposed symmetry route:

> **Mellin-symmetric deformation no-go.** Giving q and complementary m the same logarithmic deformation coefficient makes excluded-fiber cancellation exact, but then the entire finite deformation collapses to a y-weight on the original selector. The hard q=1 retained-support atom is unchanged in theorem difficulty; suppressing it at a large deformation parameter moves it exactly into the derivative integral.

This is a no-go for this natural exact Mellin deformation family, not a theorem that every conceivable nonlocal signed deformation must fail.

---

## 8. Finite/exact checker

`outputs/G294/symmetric_deformation_check.py` verifies on `R=5,10,30` and all `y<=2000`:

- `c_R*mu=nu_R` coefficientwise;
- `D_R+Dtilde_R=nu_R log y`;
- the finite symmetric product identity exactly for integer exponents `z=-1,1,2` using rational arithmetic;
- q>1 corrections are absent on retained fibers;
- excluded fibers with nonzero `D_R` occur.

Observed first nonzero excluded witnesses:

```text
R=5  : y=6
R=10 : y=14
R=30 : y=33
```

The checker passed in full.

---

## 9. Classification

| Statement | Status |
|---|---|
| two-factor finite Mellin deformation (G294.3) is legal | **PROVED** |
| first derivative is `-(alpha D_R+beta Dtilde_R)/L` | **PROVED** |
| excluded first variation for asymmetric coefficients is `(alpha-beta)D_R/L` | **PROVED** |
| symmetric choice collapses exactly to `nu_R(y)y^{-eta/L}` | **PROVED** |
| excluded fibers cancel for every eta in symmetric family | **PROVED** |
| Type-I/high-q restoration remains arbitrary-log small uniformly `eta>=0` | **PROVED**, source-dependent only through audited Murty–Vatwani Prop. 3 plus Route118's certified tail/ledger |
| q=1/k=2 atom is reduced | **NO** |
| large-eta endpoint gives a new proof mechanism | **NO; exact homotopy returns the original hard packet** |
| some more exotic one-off nonlocal signed deformation could still help | **OPEN** |
| Goldbach conjecture | **OPEN** |

## Bottom line

The exact Route123 identity does support a clean finite q/m-symmetric deformation, but its success on excluded fibers is algebraically tautological: equal Mellin shifts make the weight depend only on `qm=y`, so the selector projector is preserved exactly. The one-toggle derivative boundary disappears, but only because the first variation has been transferred to `nu_R(y)log y` on the original retained support. The q=1 hard atom, including the fixed-k=2 two-Möbius diagnostic under ordinary localization, survives with only a smooth complementary weight.

Therefore G294 is a **negative structural result**: the most natural exact exploitation of q-log versus complementary-m-log symmetry does not reduce the zeroth-order obstruction; it merely relocates it.

**Goldbach remains OPEN.**
