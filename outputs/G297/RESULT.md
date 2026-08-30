# G297 RESULT — Route124 hostile duplicate from zero

## Verdict

**CERTIFIED independent duplicate of the strict endpoint polygon.**

Starting from the post-Route111 fixed-target affine two-Möbius block, the exact quotient-isolating Poisson transform is valid and the conservative, displayed form of Wright 2026 Theorem 2.1 at `R=1` proves a power saving throughout

\[
\boxed{
A=X^\alpha,\quad Y=X^\gamma,\quad \alpha\ge \tfrac12,
\qquad 11\alpha+2\gamma<6,
}
\]

with any fixed margin from the boundary. Here `X` is the fixed even Goldbach target scale. If

\[
11\alpha+2\gamma\le 6-\delta,
\]

the binding theorem term is

\[
\ll X^{1-\delta/8+\varepsilon},
\]

before harmless polylogarithmic aggregation. Consequently these smooth endpoint boxes are `o(X/log X)` for fixed `delta>0` and sufficiently small `epsilon`.

The equality face `11 alpha+2 gamma=6` is **not** closed by this input: the fifth theorem term is `X^{1+o(1)}` there. The rest of the fixed-target affine two-Möbius core remains open. Goldbach remains **OPEN**.

## Independence discipline

G297 did **not** read `outputs/G279/RESULT.md` or `outputs/G279/TRACE.md` until after its own quotient transform, complete five-term exponent ledger, zero-mode bound, dyadic aggregation audit, and exact checker had been written to `TRACE.md`.

Unblinding occurred at local workspace time

`2026-08-30T13:34:42+08:00`.

The later G279 comparison did not supply the derivation below.

## Exact gcd extraction

For a smooth dyadic Route111 block

\[
S_{A,B,Y}(X)=
\sum_{ab+y=X}\mu(a)\mu(y)(\log b)
W_A(a/A)W_B(b/B)W_Y(y/Y),
\qquad AB\asymp X,
\]

restrict to nonzero Möbius support and set

\[
d=(a,y),\qquad a=dm,\qquad y=dn,\qquad K=X/d.
\]

Then

\[
d\mid X,\qquad (m,n)=1,\qquad (d,mn)=1,\qquad
\mu(dm)\mu(dn)=\mu(m)\mu(n),
\]

and the equation is exactly

\[
mb+n=K.
\]

For fixed `d`, write

\[
M_0=A/d,\qquad C=Y/d.
\]

The target remains fixed; no average over `X` or `K` is introduced.

## Exact quotient selector and Poisson Jacobian

Choose `rho in C_c^infty((1/2,3/2))` with `rho(1)=1` and define, for fixed coprime `m,n`,

\[
F_{m,n}(t)=W_B(t/B)\log t\;\rho((K-mt)/n).
\]

On the progression `mt congruent K (mod n)`, the quotient `(K-mt)/n` is an integer. The support of `rho` therefore forces that integer to be exactly `1`. Hence the progression representation is exact, not a relaxation of `mb+n=K`.

Poisson summation modulo `n` gives

\[
\sum_{b\equiv K\bar m\;(n)}F_{m,n}(b)
=
\frac1n\sum_{h\in\mathbb Z}
 e(hK\bar m/n)\widehat F_{m,n}(h/n).
\]

With

\[
u=(K-mt)/n,
\qquad t=(K-nu)/m,
\qquad |dt|=(n/m)du,
\]

the Fourier transform contributes the Jacobian `n/m` and the center phase `e(-hK/(mn))`. Thus the Poisson factor `1/n` and the Fourier Jacobian combine to the exact scalar

\[
\boxed{1/m}.
\]

Using

\[
\frac{\bar m}{n}-\frac1{mn}\equiv-\frac{\bar n}{m}\pmod1,
\]

the nonzero phase becomes

\[
\boxed{e(-K h\bar n/m)}.
\]

The new averaging variable `h` is therefore created **before** any Cauchy step, while both Möbius signs are still present.

Repeated integration by parts in the compact selector variable gives rapid decay for `|h|>>M_0 X^epsilon`. After dyadic decomposition, `1<=H<=M_0 X^epsilon`. The remaining smooth three-variable amplitude is separable by Fourier expansion on normalized compact boxes at `X^epsilon` cost.

## Wright theorem map and coefficient norms

Use Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2, Theorem 2.1, p.4, exactly as displayed. At `R=1` map

\[
A_{\rm W}=H\quad(h),\qquad
M_{\rm W}=C=Y/d\quad(n),\qquad
N_{\rm W}=M_0=A/d\quad(m),
\qquad \vartheta=-K=-X/d.
\]

Its coprimality `(m,nR)=1` is precisely our `(n,m)=1` when `R=1`. The theorem condition `M_W << N_W^2` becomes

\[
Yd\ll A^2,
\]

which is automatic in the certified polygon because `d<=Y<A`.

For a separated dyadic `H` block, the three coefficient norms are

\[
\ll C^{1/2},\qquad
\ll M_0^{-1/2}\quad\text{(from the exact `1/m`)},\qquad
\ll H^{1/2}.
\]

Their product is

\[
\ll C^{1/2}H^{1/2}M_0^{-1/2}.
\]

After multiplication by Wright's `(A_W M_W N_W)^{1/2}`, the pre-bracket factor is exactly

\[
HC.
\]

The conductor is

\[
\left(1+\frac{KH}{CM_0}\right)^{1/4}.
\]

Throughout the candidate triangle `alpha+gamma<=3/4<1`, so every nonzero integer frequency lies in the large-conductor regime. Each of the five resulting bounds increases with `H`; the worst block is `H asy M_0`.

## Five-term ledger — conservative displayed theorem

Using Wright Theorem 2.1 **as printed on p.4**, including its weaker third term, the fixed-`d` bounds at `H asy M_0` are, up to `X^epsilon` and logarithms,

| term | fixed-`d` scale | `d` exponent | condition for exponent `<1` |
|---|---|---:|---|
| T1 | `X^(1/4) A^(7/8) Y^(3/4) d^(-15/8)` | `15/8` | `7 alpha+6 gamma<6` |
| T2 | `X^(1/4) A^(9/8) Y^(1/2) d^(-15/8)` | `15/8` | `9 alpha+4 gamma<6` |
| T3 | `X^(1/4) A^(4/5) Y^(17/20) d^(-19/10)` | `19/10` | `16 alpha+17 gamma<15` |
| T4 | `X^(1/4) A Y^(11/20) d^(-9/5)` | `9/5` | `20 alpha+11 gamma<15` |
| T5 | `X^(1/4) A^(11/8) Y^(1/4) d^(-15/8)` | `15/8` | `11 alpha+2 gamma<6` |

Every `d` exponent is greater than `1`, so summing over `d|X` loses no power.

On the closed triangle

\[
\alpha\ge\tfrac12,\qquad \gamma\ge0,
\qquad 11\alpha+2\gamma\le6,
\]

the maxima of the five saving-condition left sides are respectively

\[
5,\qquad \frac{11}{2},\qquad \frac{49}{4},\qquad
\frac{51}{4},\qquad 6.
\]

Thus only T5 touches the boundary. Equivalently

\[
E_5=\frac14+\frac{11}{8}\alpha+\frac14\gamma
=\frac14+\frac{11\alpha+2\gamma}{8}.
\]

This proves the strict polygon and gives the margin `delta/8`.

The exact rational calculation is executable in `outputs/G297/checker.py`.

## Zero mode and aggregation

At `h=0`, the fixed-`d` contribution satisfies trivially

\[
|S_d^{(0)}|
\ll (\log X)\sum_{m\asymp A/d}\frac1m
                 \sum_{n\asymp Y/d}1
\ll (Y/d)\log X.
\]

Hence

\[
\sum_{d\mid X}|S_d^{(0)}|
\ll Y\log X\sum_{d\mid X}\frac1d
\ll Y\log X\log\log(3X)
=o(X/\log X)
\]

throughout the positive polygon (`gamma<=1/4`).

There are only logarithmically many `H` blocks and polylogarithmically many original smooth dyadic/separation boxes. Since all gcd powers are absolutely summable and the nonzero term has a fixed power margin inside `11 alpha+2 gamma<=6-delta`, these outer families do not erase the saving.

## Primary-source audit and a nonbinding source discrepancy

### Bettin–Chandee
S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769, current PDF:

- Theorem 1, p.2: arbitrary coefficients on dyadic supports, `(m,n)=1`, nonzero fixed phase parameter;
- Section 6, p.24: the pre-simplified `C_1` calculation contains the asymmetric terms underlying Wright's proof;
- current equation (7.2), p.25, is a different two-term smooth-phase-perturbation bound.

### Wright
Thomas Wright, arXiv:2604.25177v2 (7 Aug 2026):

- Theorem 2.1, p.4, is the five-term bound used above;
- its printed third term contains `A^{-1/20}`;
- the proof on p.7 ends with the stronger `A^{-3/10}` normalization in that same term.

Wright also says on p.4 that `R=1` “is (7.2) of [BC]”; this does not match the numbering/content of the current Bettin–Chandee arXiv PDF, where (7.2) is the p.25 two-term perturbation statement. The relevant asymmetric material is visible in Bettin–Chandee Section 6 instead.

This source discrepancy is **nonbinding**. G297 deliberately certifies the polygon from Wright's weaker p.4 theorem statement itself. If one uses Wright's stronger proof normalization, only T3 improves; T5 and the polygon are unchanged.

## Hostile comparison with G279 after unblinding

After the independent ledger was complete, G297 read G279. The two derivations agree on the selector, gcd layer, `1/m` Jacobian, reciprocal phase, norm product, theorem map, fifth term, zero mode, and polygon.

G279 used the p.4 printed third term, giving

\[
E_3=\frac14+\frac45\alpha+\frac{17}{20}\gamma,
\]

which is the correct conservative reading of the displayed theorem. G297's pre-unblinding ledger had noticed the stronger p.7/BC-consistent normalization; the revised checker verifies both versions. No false normalization invalidating G279's polygon was found.

## Reusable lemma

**Fixed-target quotient-isolating endpoint lemma.** Let `X` be fixed even and let `S_{A,B,Y}(X)` be a smooth dyadic block of

\[
\sum_{ab+y=X}\mu(a)\mu(y)\log b
\]

with `AB asy X`, `A=X^alpha`, `Y=X^gamma`, `alpha>=1/2`. For each fixed `delta>0`, uniformly on compact smooth boxes with

\[
11\alpha+2\gamma\le6-\delta,
\]

the exact quotient selector followed by progression Poisson and Wright Theorem 2.1 at `R=1` gives

\[
S_{A,B,Y}(X)=O_{\delta,\varepsilon}
\left(X^{1-\delta/8+\varepsilon}\right),
\]

including the zero mode and gcd aggregation. Any polylogarithmic union of such boxes is `o(X/log X)` after taking `epsilon<delta/16`.

The same theorem does not produce a logarithmic saving on `11 alpha+2 gamma=6`.

## Integrity / provenance before freeze

Local primary-source SHA-256 values:

- Bettin–Chandee compressed TeX: `2755E3FDBF4F5E12E5EC1763FB3FCFFF2BFC5D5874657E8A105FCE8BC49CBB22`;
- Wright local TeX: `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`;
- G297 task packet: `1FA308063CBCA74D489A3A9A8F2DEBC0D9412FF37A5ECA36E89C145042E77259`;
- project protocol: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.

Final classification: **Route124 strict polygon certified; equality boundary and remaining Goldbach core open.**

