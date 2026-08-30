# G90 RESULT — moving-modulus MQW pre-Cauchy attack

Date: 2026-08-29  
Durable child: `goldbach-g90-260829`  
Logical session: `s_becf57fbc86a825241f523b0`

## Executive verdict

**Negative for closure; positive architecture sharpening.** I found no legal use of MQW or another checked 2025–26 theorem that closes the surviving Goldbach root cell while retaining the moving endpoint, diagonal, large residue, and exact reflected/Friedlander–Iwaniec Möbius weight.

The key correction is that the G59 internal modulus was **already moving in Lichtman’s original proof**. At the `nu=3/10` endpoint, after Cauchy and product-combination Lichtman reaches a joint `(b,c)` exponential-fraction sum and applies Deshouillers–Iwaniec spectrally with `c` still summed inside the absolute value. The fixed-`c` G59/G71 route is an alternative insertion which deliberately sacrifices that horizontal cancellation in order to use modern fixed-modulus bilinear Kloosterman estimates.

Three hostile tests reject the obvious repairs:

1. **MQW Theorem 2.1 is structurally fixed-modulus.** Applying it separately to each `c` and recombining only by triangle/Cauchy cannot gain anything over G71’s restored family cost. The local `x^{-1/20}` saving still leaves `W_off << x^{3/2+o(1)}` versus the required `x^{27/20-o(1)}`, a deficit `x^{3/20+o(1)}`.
2. **Wright 2026’s partially-fixed-denominator trilinear theorem does not save at the exact pre-Cauchy lengths.** The most favorable direct map already loses `x^{3/100}` with the large scalar suppressed and `x^{37/400}` in the worst Goldbach-sized scalar range, before restoring the nonseparable congruence/window conditions.
3. **Pascadi’s 2026 horizontal/level-averaged Kloosterman machinery improves the wrong exceptional parameter.** Its proved gain concerns the Archimedean exceptional Maaß spectrum. The primary source explicitly leaves improvement of the large scalar at finite places as an extension. That finite-place scalar factor is exactly what kills Lichtman’s `nu=3/10` cell.

The sharpest new theorem exposed by G90 is therefore **not** a full moving-MQW theorem. At the bare analytic-cell level it is enough to improve the finite-place scalar exponent from `7/32` to any fixed exponent `<1/5` while retaining the coupled moving family. The existing condition misses by only

\[
\frac{7}{32}-\frac15=\frac{3}{160}.
\]

For the exact Goldbach transport, however, this improvement must be proved before the Cauchy step destroys the Friedlander–Iwaniec/reflected Möbius coefficient and must retain the physical moving endpoint. No checked theorem does this.

Goldbach remains open.

---

## 1. Exact source chronology: where the moving modulus is actually lost

Reopening Lichtman’s primary TeX gives the relevant sequence of transformations.

Before the decisive Cauchy step, the phase is schematically

\[
e\!\left(
 a h f\,
 \frac{\overline{r_1s_1n_2}}{n_1r_2s_2}
\right),
\qquad fdq=n_1-n_2.
\tag{1}
\]

Lichtman then applies Cauchy–Schwarz in `f,n_1,n_2,r_1,r_2,s_2`. After this step the outer variables occur only through a positive square. He next drops the congruence for an upper bound and combines

\[
b=n_2r_1,
\qquad
c=n_1r_2s_2.
\tag{2}
\]

At the relevant `R=1` endpoint,

\[
\boxed{c=n_1s_2},
\qquad
n_1\asymp x^{3/10},\quad s_2\asymp x^{1/4},\quad c\asymp x^{11/20}.
\tag{3}
\]

After expanding the remaining square and putting

\[
y=f(h_1s_1-h_2s_2),\qquad z=s_1s_2,
\]

the off-diagonal is of the form

\[
\sum_{z,y} b_{z,y}
\left|
\sum_b\sum_c g(b,c)
 e\!\left(a y\frac{\overline{zb}}c\right)
\right|.
\tag{4}
\]

Thus the original Deshouillers–Iwaniec input already estimates a **joint moving-`c` sum**. The fixed-`c` G59/G71 insertion is not restoring something absent from Lichtman; it breaks (4) into individual moduli so that modern bilinear Kloosterman theorems can be used.

The diagonal `h_1s_1=h_2s_2` is not the problem. At `nu=3/10`, `R=1`, `S=x^{1/4}`, its source condition contains

\[
N^2R^2S=x^{17/20},
\]

which has a fixed power margin against `x`.

---

## 2. MQW cannot supply a moving-family gain as a black box

MQW arXiv:2511.07550, Theorem 2.1, fixes `q` and a divisor `s|q` and proves a bilinear Kloosterman estimate for that one modulus. Its proof first Cauchy-squares one bilinear variable and then performs Weyl differencing inside the fixed modulus. The intermediate square-sum theorem is also fixed-`q` and contains its own diagonal.

Hence “uniform for all moduli `q`” means pointwise uniformity, not averaging over moduli.

Let `T_c` denote the fixed-`c` transformed bilinear form. If MQW gives comparable dyadic pointwise bounds

\[
|T_c|\le B,
\]

then triangle gives `#c·B`, while Cauchy followed only by the same pointwise theorem gives

\[
\sum_c |T_c|
\le (\#c)^{1/2}
 \left(\sum_c |T_c|^2\right)^{1/2}
\le (\#c)^{1/2}(\#c\,B^2)^{1/2}
=\#c\,B.
\tag{5}
\]

So no cross-modulus saving follows from Theorem 2.1 plus norm inequalities alone.

G71’s exact fixed-`c` specialization gives local relative saving

\[
x^{-1/20+o(1)}.
\]

After all outer normalization is restored,

\[
W_{\mathrm{off}}\ll x^{31/20-1/20+o(1)}=x^{3/2+o(1)},
\tag{6}
\]

while the source target is

\[
W_4\ll x^{27/20-o(1)}.
\tag{7}
\]

Thus a hybrid theorem that insists on keeping MQW as the local input must provide an additional **genuine signed cross-modulus gain**

\[
\boxed{x^{-3/20-\eta}}
\tag{8}
\]

for some fixed `eta>0`, not merely another Cauchy step.

For orientation, fixing `s_2~x^{1/4}` leaves `n_1~x^{3/10}`. Even the optimistic random-phase square-root benchmark over that entire cofactor family is exactly `x^{-3/20}`—only the boundary, with no epsilon margin. This is a benchmark, not a universal lower bound; it shows how tight a one-parameter moving-MQW hybrid would be.

---

## 3. Direct pre-Cauchy Wright 2026 test fails by a power

Thomas Wright’s arXiv:2604.25177 improves Bettin–Chandee for fractions with a fixed denominator factor:

\[
\sum_{a,m,n}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{nR}\right).
\tag{9}
\]

At the exact Lichtman endpoint the most favorable direct identification fixes `s_2` and uses

\[
M_W=x^{11/20},\qquad
N_W=x^{3/10},\qquad
A_W=x^{1/10},\qquad
R_W=x^{1/4},
\tag{10}
\]

because `m=s_1n_2`, `n=n_1`, `a_{var}=hf`, and `H=F=x^{1/20}`. The hypothesis `M_W\ll N_W^2` is satisfied.

The five relative terms in Wright’s bracket have exponents

\[
-\frac3{80},\quad
-\frac{11}{160},\quad
-\frac{13}{400},\quad
-\frac2{25},\quad
-\frac{13}{80}.
\tag{11}
\]

The dominant one is `-13/400`, but the theorem also carries

\[
R_W^{1/4}=x^{1/16}.
\]

Therefore even suppressing the large scalar completely gives net relative exponent

\[
\frac1{16}-\frac{13}{400}=\frac3{100}>0.
\tag{12}
\]

In the actual worst Goldbach-sized scalar range `|\vartheta|=x^{1+o(1)}`,

\[
\frac{|\vartheta|A_W}{M_WN_W}=x^{1/4+o(1)},
\]

so Wright’s scalar factor contributes another `x^{1/16}`. The net relative loss becomes

\[
\boxed{\frac{37}{400}}.
\tag{13}
\]

This is an optimistic audit: it ignores the actual nonseparable condition

\[
n_1\equiv n_2\pmod{df},
\]

the exact `q`-window in `(n_1-n_2)/(df)`, and the moving endpoint. The theorem is already non-saving before those are restored.

---

## 4. Current horizontal spectral averages do not remove the finite-place scalar loss

Pascadi’s arXiv:2404.04239 / Forum Math. Pi 2026 paper is very close in shape to what G90 asks for. Its multilinear corollaries average complete Kloosterman sums horizontally over the modulus; a further corollary also averages over varying spectral levels and permits level-dependent coefficient sequences.

But its primary source makes the limitation explicit:

- the new large-sieve gain concerns exceptional Maaß eigenvalues `lambda<1/4`, i.e. the **Archimedean** exceptional spectrum;
- in the varying-level proof, the regular spectrum is still bounded pointwise in the level, while the level-average large sieve is used on an exceptional spectral factor;
- the paper explicitly says that extending the method to forms exceptional at **finite places** should improve the dependence on the scalar `a` when `aN>q`.

That finite-place extension is not proved there.

Blomer–Pascadi arXiv:2607.24311 has the same issue for G90. Its improved bilinear Kloosterman theorem is fixed-modulus, and its large-sieve application again concerns the Archimedean exceptional Maaß spectrum.

Therefore neither theorem removes the finite-place factor responsible for Lichtman’s failing condition.

---

## 5. The exact FI/reflected Möbius weight is lost before `c=n_1s_2`

G75 shows that on squarefree support the exact Friedlander–Iwaniec modulus coefficient is

\[
\boxed{
\sum_{pb=q}(\log p)\mu(b)
=-\mu(q)\log q.
}
\tag{14}
\]

The corresponding physical `q`-slice has exact moving endpoints

\[
K_-(q)=\lceil H\rceil,
\qquad
K_+(q)=\min\!\left(\lceil2H\rceil-1,
\left\lfloor\frac{N-1}{q}\right\rfloor\right).
\tag{15}
\]

In the alternative orientation the sign becomes the quotient weight

\[
\mu\!\left(\frac{N-w}{k}\right)
\log\!\left(\frac{N-w}{k}\right),
\qquad
0<w<N-\alpha k.
\tag{16}
\]

The crucial G90 point is that the original modulus is eliminated before the internal Kloosterman modulus is formed. From

\[
fdq=n_1-n_2
\]

one has

\[
q=\frac{n_1-n_2}{df}.
\tag{17}
\]

So the exact FI weight becomes

\[
-\mu\!\left(\frac{n_1-n_2}{df}\right)
\log\!\left(\frac{n_1-n_2}{df}\right),
\tag{18}
\]

together with the exact window

\[
Qdf\le n_1-n_2\le Q'df.
\tag{19}
\]

This is a nonseparable coefficient coupling `n_1,n_2,f`. It is **not** a harmless weight on the later product `c=n_1s_2`.

Therefore any claimed “pre-Cauchy Möbius gain” has to act before Lichtman’s Cauchy step and preserve (18)–(19). Passing to `W3/W4`, dropping the congruence/window, and replacing the factorization by divisor multiplicity destroys precisely the sign and moving endpoint G90 was asked to retain.

---

## 6. Sharpest sufficient new spectral theorem

At `nu=3/10`, the only failing Lichtman MainProp condition identified by G59 is the finite-place scalar condition

\[
a^\theta N R^2S^5Q<x^2.
\tag{20}
\]

With

\[
N=x^{3/10},\quad R=1,\quad S=Q=x^{1/4},
\]

the non-scalar exponent is

\[
\frac3{10}+5\cdot\frac14+\frac14
=\frac95.
\tag{21}
\]

The finite-place Hecke exponent used there is `theta=7/32`. For a worst-case Goldbach scalar `a=x^{1+o(1)}`,

\[
\frac95+\frac7{32}
=\frac{323}{160}
=2+\frac3{160}.
\tag{22}
\]

So the current proof misses this condition by only `x^{3/160+o(1)}`.

This isolates the following sufficient new input.

### `FPLS-FI(eta)` — finite-place moving-family large sieve

For the exact `nu=3/10` pre-Cauchy dispersion sequence, retain

- the large Goldbach scalar;
- the coupled moving internal modulus/factorization;
- the `k=0` diagonal separately;
- the FI/reflected Möbius coefficient (18) when transporting the exact Route006 block;
- the physical moving endpoint/window (15), (16), or equivalently (19) in the transformed variables.

Prove the same nonzero-frequency strength used by Lichtman, except that the effective scalar factor in (20) is

\[
a^\kappa,
\qquad
\boxed{\kappa\le\frac15-\eta}
\tag{23}
\]

for some fixed `eta>0`, with no compensating loss in the regular-spectrum or diagonal terms.

Since

\[
\frac7{32}-\frac15=\frac3{160},
\]

this requires only a fixed improvement beyond `3/160` in the scalar exponent. It is much weaker than full Ramanujan and, at the power level, much weaker than the `x^{-3/20-eta}` extra family saving required by an MQW-based hybrid.

Pascadi’s 2026 primary source points directly toward a finite-place analogue of its exceptional-spectrum large sieve as a possible mechanism for improving the scalar `a`, but no checked published theorem proves (23) for this exact signed moving family.

---

## 7. Classification

| Claim | G90 verdict |
|---|---|
| G59 internal `c` is intrinsically fixed | **refuted**; original Lichtman/DI12 sums it jointly |
| fixed-`c` MQW gain `x^{-1/20}` closes after restoration | **refuted**; residual gap `x^{3/20}` |
| Cauchy over the modulus family turns pointwise MQW into a square-root gain | **refuted as a black-box deduction** |
| MQW “uniform in `q`” means an average over `q` | **refuted by primary source** |
| source diagonal is the obstruction | **refuted**; fixed power margin |
| Wright 2026 fixed-factor trilinear theorem saves at exact W2 lengths | **refuted**; relative loss `x^{3/100}` even without the large scalar, `x^{37/400}` with it |
| Pascadi 2026 moving-level theorem removes Lichtman’s large-scalar loss | **refuted**; proved gain is Archimedean, not finite-place |
| Blomer–Pascadi 2026 supplies a moving-modulus substitute | **no**; fixed-modulus bilinear input plus Archimedean exceptional large sieve |
| exact FI sign becomes a separable weight on `c=n_1s_2` | **refuted**; it becomes the coupled difference weight (18) |
| current theorem gives a legal moving-modulus reduction with all weights/endpoints retained | **none verified** |
| `FPLS-FI(eta)` with effective scalar exponent `<1/5` would repair the analytic-cell obstruction | **conditional sufficient** |
| an MQW-based moving theorem with extra `x^{-3/20-eta}` would also suffice | **conditional sufficient, but stronger than necessary** |
| Goldbach conjecture | **open** |

## Bottom line

The obstruction is not that nobody has yet remembered to sum the internal moduli before Cauchy: Lichtman already does so. The obstruction is that the strongest available horizontal spectral architecture pays a finite-place large-residue factor, while the strongest modern fixed-modulus bilinear inputs avoid that factor only by giving up the horizontal family and then lose too much when the family is restored.

A future attack should therefore target the **finite-place large-sieve interface for the exact signed moving family**, not merely improve the fixed-`c` Kloosterman exponent. The numerical target is unexpectedly narrow: reduce the effective scalar exponent from `7/32` to any value below `1/5`, while keeping the FI/reflected Möbius weight and moving endpoint alive through the decisive oscillatory estimate.
