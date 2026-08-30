# G294 TRACE — q-log / complementary-m-log exact symmetry

Date: 2026-08-30  
Durable child: `goldbach-g294-260830`  
Logical session: `s_38c62ebc81fd271c730bb2d9`  
Run: `r_e55d61432ac70af3bfab71f7`

## 0. Scope and protocol

Task packet: `tasks/G294.md`.

Required question: starting from Route123's exact identity
\[
D_R(y)+\widetilde D_R(y)=\nu_R(y)\log y,
\]
construct, if possible, an exact finite deformation of the full Route118 selector packet whose first variation is symmetric in `log q` and complementary `log m`, without Taylor-expanding the discontinuous Type-II kernel; restore Type-I/high-q pieces; decide whether the zeroth-order hard atom is actually reduced.

Hard constraints observed:

- fixed even `N` kept adversarial/fixed;
- no Cauchy/BDH/positive quadraticization introduced;
- no ordinary `q`/`b` localization used as a positive proof mechanism;
- the Route121/126 `q=1`, `k=2` atom obstruction is confronted explicitly;
- no Lean/lake and no push;
- all writes confined to `outputs/G294`.

## 1. Project sources read

Read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `synthesis/PARENT_ROUTE_116_...md` through `PARENT_ROUTE_126_...md`;
- `outputs/G243/RESULT.md` for the exact Route118 selector compression, high-q tail and actual-modulus Type-I deletion;
- `outputs/G247/RESULT.md` for the q=1/support-gap no-free-lunch statement;
- `outputs/G252/RESULT.md` for the exact arithmetic first moment `D_R` and complementary moment identity.

No sibling TRACE file was used.

Relevant exact inherited identities:

\[
\nu_R=c_R*\mu,
\qquad
c_R(q)=1_{P^+(q)\le R}\sum_{s\mid q,\ s\le R}\mu(s),
\]
\[
\mathcal P_R(N)=
\sum_q c_R(q)\sum_{dk+qm=N}\mu(d)\mu(m)\log k,
\]
\[
D_R(y)=\sum_{q\mid y}c_R(q)\mu(y/q)\log q,
\]
\[
\widetilde D_R(y)=\sum_{q\mid y}c_R(q)\mu(y/q)\log(y/q),
\]
\[
D_R+\widetilde D_R=\nu_R\log.
\]

Route123/G252 also gives `D_R(y)=0` on `s_R(y)<=R` and support `D_R!=0 => R<s_R(y)<=R^2`.

## 2. Primary external source audit for the only analytic restoration input

Primary file: `literature/murty_vatwani_chowla.pdf`.

Bibliography read from p.111:

M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, Journal of the Ramanujan Mathematical Society 33 (2018), no. 2, 111–123.

Exact theorem used: Proposition 3, p.115, explicitly cited there as Corollary 1 of Siebert–Wolke. For every `A>0`, there is `B=B(A)>0` such that
\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\bmod q}\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv a\,(q)}\mu(n)\right|
\ll_A \frac{x}{(\log x)^A}.
\]

Important hypotheses checked directly:

- coefficient is exactly the Möbius function `mu(n)`;
- maximum is over **all** residue classes `a mod q`; no `(a,q)=1` condition, so nonprimitive residues are legal;
- maximum over endpoint `y<=x` is built into the proposition;
- averaging variable is the modulus `q` of the progression in that theorem;
- admissible modulus range is `q<=x^{1/2}/(log x)^B`;
- no averaging over the Goldbach target `N` is required.

In G294 it is applied exactly as Route118 does, with theorem-modulus `a=d/(d,q)` and `x=X_q=N/q`; the fixed target only determines one residue class, absorbed by the max over all residues.

## 3. First attempt: two-factor exact Mellin deformation

For real parameters `alpha,beta` and deformation parameter `eta`, define the **full**, finite arithmetic fiber coefficient
\[
F_{\alpha,\beta}(\eta;y)
:=\sum_{qm=y}c_R(q)\mu(m)
q^{-\alpha\eta/L}m^{-\beta\eta/L},
\qquad L=\log(3N).
\]
This changes only coefficients. It does not alter or Taylor-expand the Type-II indicator.

At `eta=0`,
\[
F_{\alpha,\beta}(0;y)=\nu_R(y).
\]
Differentiating the finite divisor sum exactly gives
\[
\partial_\eta F_{\alpha,\beta}(0;y)
=-\frac1L\bigl(\alpha D_R(y)+\beta\widetilde D_R(y)\bigr).
\]
Using Route123,
\[
\partial_\eta F_{\alpha,\beta}(0;y)
=-\frac1L\left((\alpha-\beta)D_R(y)+\beta\nu_R(y)\log y\right).
\]
Therefore on every selector-excluded fiber `nu_R(y)=0`,
\[
\partial_\eta F_{\alpha,\beta}(0;y)
=-\frac{\alpha-\beta}{L}D_R(y).
\]
So equal q/m coefficients (`alpha=beta`) are the natural exact way to enforce the desired first-variation cancellation on the whole excluded side. Any asymmetric choice leaves precisely the Route123 boundary coefficient wherever `D_R` is nonzero.

## 4. Symmetric choice collapses exactly, at finite eta

Set `alpha=beta=1`. Then for every divisor factorization `y=qm`,
\[
q^{-\eta/L}m^{-\eta/L}=y^{-\eta/L}.
\]
Hence **for every real eta**, not merely to first order,
\[
\boxed{
F_{1,1}(\eta;y)=y^{-\eta/L}\nu_R(y).
}
\]
Thus the q-log / m-log cancellation on excluded fibers is not a new oscillatory effect: in the symmetric Mellin family it is simply the original selector projection multiplied by a function of the product `y=qm`.

This is the first exact obstruction found by G294.

## 5. Full deformed selector packet

Define
\[
\mathcal T(\eta;N):=
\sum_{q<N}c_R(q)q^{-\eta/L}
\sum_{dk+qm=N}\mu(d)\mu(m)m^{-\eta/L}\log k.
\]
Exact reassembly gives
\[
\boxed{
\mathcal T(\eta;N)=
\sum_{dk+y=N}\mu(d)\nu_R(y)(\log k)y^{-\eta/L}.
}
\]
In particular
\[
\mathcal T(0;N)=\mathcal P_R(N)
\]
after the exact `Lambda=mu*log` expansion.

The first derivative is
\[
\boxed{
\mathcal T'(\eta;N)
=-\frac1L
\sum_{dk+y=N}\mu(d)\nu_R(y)(\log k)(\log y)y^{-\eta/L}.
}
\]
The excluded side vanishes identically for all eta, but the retained selector support is unchanged.

## 6. Type-I/high-q restoration survives the deformation

For `eta>=0`, both Mellin factors are at most 1.

### High-q tail

Before expanding Lambda inside the absolute majorant,
\[
\left|
\sum_{m<N/q}\mu(m)m^{-\eta/L}\Lambda(N-qm)
\right|
\le \frac{NL}{q}.
\]
The extra factor `q^{-eta/L}` is also <=1. Therefore Route118/G243's exact smooth reciprocal tail estimate is unchanged, and the same subpower `Q_A` deletes `q>Q_A` by `O_A(NL^{-A})`, uniformly in `eta>=0`.

### Actual-modulus Type I

Fix `(q,d)`, put
\[
g=(d,q),\qquad a=d/g,\qquad X_q=N/q.
\]
If `g\nmid N`, there are no solutions. Otherwise `m` lies in one residue class mod `a`; `g` ranges over divisors of q, hence at most `tau(q)` families.

The progression weight is
\[
w_\eta(m)=m^{-\eta/L}\log\frac{N-qm}{d}.
\]
For `eta>=0` it is nonnegative and decreasing on the admissible interval, with size and total variation `O(L)` uniformly in eta. Abel summation therefore costs `O(L)` exactly as in Route118.

Murty–Vatwani Proposition 3 then gives, for `a<=X_q^{1/2}/(log X_q)^B`,
\[
|S^{I}_{q,\eta}|
\ll_C L\tau(q)\frac{X_q}{(\log X_q)^C}.
\]
Summing the selector coefficients uses the already-proved exact ledger
\[
\sum_q\frac{|c_R(q)|\tau(q)}q\ll(\log R)^4,
\]
so
\[
\sum_{q\le Q_A}|c_R(q)|q^{-\eta/L}|S^I_{q,\eta}|
\ll_C N L^{1-C}(\log R)^4
=O_A(NL^{-A})
\]
with spare `C`, uniformly `eta>=0`.

No zero mode exists because no Poisson/Fourier transform is introduced. Endpoints are covered by the maximal endpoint in Proposition 3. No gcd layer is discarded.

Therefore the deformed post-BV Type-II packet differs from the exact full packet by `O_A(NL^{-A})`, uniformly for eta>=0, after the same choice of `B(A),Q_A` as Route118 with spare logarithmic room.

## 7. q=1 atom survives unchanged in theorem difficulty

The deformed q=1 post-BV atom is
\[
\mathcal U_1(\eta;N)=
\sum_{dk+m=N\atop d>\sqrt N/L^B}
\mu(d)\mu(m)m^{-\eta/L}\log k.
\]
The selector support gap `c_R(q)=0` for `2<=q<=R` is unchanged by the deformation. Hence an ordinary smooth q-localizer can still isolate q=1 exactly.

If one also localizes to `k=2` and writes `N=2M`,
\[
\boxed{
\mathcal U_{1,2}(\eta;2M)
=-(\log2)
\sum_{\sqrt N/L^B<d<M}
\mu(d)\mu(M-d)1_{M-d\text{ odd}}
[2(M-d)]^{-\eta/L}.
}
\]
For bounded eta and a central range of `M-d`, the added weight is a bounded positive smooth factor of constant order. Thus the Route121/126 fixed-target additive two-Möbius obstruction is not weakened.

This explicitly confronts the q=1/b=2 no-go rather than hiding it behind a q-average or positive second moment.

## 8. Exact homotopy shows where the atom goes if eta is driven large

The symmetric deformation can suppress large `y` by taking eta large, but this does not create a proof. Since the full sum is finite,
\[
\lim_{\eta\to\infty}\mathcal T(\eta;N)
=\sum_{dk=N-1}\mu(d)\log k
=\Lambda(N-1),
\]
which is negligible at the `N/L` scale.

However the fundamental theorem of calculus gives the exact identity
\[
\boxed{
\mathcal P_R(N)-\Lambda(N-1)
=\frac1L\int_0^\infty
\sum_{dk+y=N\atop y>1}
\mu(d)\nu_R(y)(\log k)(\log y)y^{-\eta/L}
\,d\eta.
}
\]
Termwise,
\[
\frac1L\int_0^\infty (\log y)y^{-\eta/L}\,d\eta=1
\qquad(y>1),
\]
so the identity is exactly tautological: sending the endpoint to an easy damped packet simply moves the original hard selector mass into the eta-derivative integral.

Thus the zeroth-order hard atom is not reduced. The q-only first derivative from Route123 had boundaryized onto `R<s_R<=R^2`; enforcing q/m symmetry cancels that excluded boundary but simultaneously moves the first variation back onto the retained selector support via `nu_R(y)log y`.

## 9. Finite checker

Created `outputs/G294/symmetric_deformation_check.py`.

It checks for `R=5,10,30`, all `y<=2000`:

- `c_R*mu=nu_R` exactly;
- `D_R+Dtilde_R=nu_R log y` numerically;
- exact finite symmetric product deformation for integer exponents `z=-1,1,2` using `Fraction` arithmetic;
- no nonzero q>1 correction divisor occurs on retained fibers;
- excluded fibers with nonzero `D_R` occur.

Run output:

```text
R=5: first excluded D_R != 0 witness (6, 6, -1.791759469228055)
R=10: first excluded D_R != 0 witness (14, 14, -2.6390573296152584)
R=30: first excluded D_R != 0 witness (33, 33, -3.4965075614664802)
all G294 finite checks passed
```

## 10. Research classification

- exact two-factor Mellin first-variation formula: **proved_lemma**;
- symmetric finite deformation `q^{-eta/L}m^{-eta/L}` and exact collapse to `nu_R(y)y^{-eta/L}`: **proved_lemma**;
- uniform restoration of Route118 Type-I/high-q pieces for `eta>=0`: **proved_lemma**, using source-audited Murty–Vatwani Proposition 3 plus inherited Route118 selector tail/ledger;
- q=1/k=2 obstruction survives with smooth m-weight: **proved theorem-interface obstruction**;
- large-eta homotopy makes endpoint easy but represents the original packet exactly by the derivative integral: **proved_lemma / no-go for this deformation**;
- Goldbach: **OPEN**.
