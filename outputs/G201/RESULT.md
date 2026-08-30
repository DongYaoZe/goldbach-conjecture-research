# G201 RESULT — hostile no-free-lunch audit of the balanced-semiprime residual

**Classification:** `negative_certificate + theorem_target`.  This is not an impossibility theorem and not a Goldbach proof.

## 0. Verdict

Start from the complete balanced-semiprime macroscopic cell
\[
q_1q_2 b+p_1p_2 d=N,
\qquad q_i,p_i\asymp P:=N^{t/2},
\qquad a=q_1q_2\asymp A=N^t,\quad c=p_1p_2\asymp C=N^t,
\]
with \(t>1/2\), \(b,d\asymp N^{1-t}\), and all four prime factors genuinely varying.  In the first Maynard corridor, and in particular at
\[
t=\frac{21}{40},
\]
this complete arithmetic cell survives every current theorem attachment audited here.

The obstruction is **not** merely that the modulus is composite.  Bettin--Chandee, Wright, Deng, Maynard's factorable-modulus proposition, and Blomer--Pascadi all permit composite moduli in some form.  The real issue is simultaneous averaging of the four power-sized prime families in the exact reciprocal phase after the physical normalization is restored.

The closest current theorem is the full Bettin--Chandee trilinear estimate.  On the symmetric line its first normalized exponent is
\[
E_{BC,1}(t)=\frac3{20}+\frac{33t}{20}
=1+\Delta_{BC}(t),
\qquad
\Delta_{BC}(t)=\frac{33t-17}{20}.
\]
Thus a new theorem for the **complete four-prime cell** which improves the relevant BC term by \(N^{-\eta}\) is sufficient, in the usual \(N^\varepsilon\)-loss setting, exactly when
\[
\boxed{\eta>\frac{33t-17}{20}.}
\]
At \(t=21/40\) the required gain is only
\[
\boxed{\eta>\frac{13}{800}=0.01625.}
\]
Near the BC endpoint, writing \(t=17/33+\delta\), it is
\[
\boxed{\eta>\frac{33}{20}\delta.}
\]
If the new gain is naturally expressed against one prime-factor family of length \(P=N^{t/2}\), say \(P^{-\sigma}\), then it is enough that
\[
\boxed{\sigma>\frac{33t-17}{10t}.}
\]
At \(21/40\), this is only \(\sigma>13/210\approx0.06190\).  This quantifies the weakest fixed-power semiprime-factor improvement located by this audit.

## 1. Prime-family count and the hard primitive core

Each prime family has cardinality
\[
\#\{q_i\asymp P\},\ \#\{p_i\asymp P\}\asymp \frac{P}{\log N},
\]
so one balanced-semiprime long variable has
\[
\asymp \frac{N^t}{(\log N)^2}
\]
values, and the pair \((a,c)\) has only a logarithmic thinning
\[
\asymp \frac{N^{2t}}{(\log N)^4}.
\]
It is therefore not a power-sparse exceptional set.

The genuinely hard piece may be taken primitive:
\[
(a,cN)=1,
\]
with four independent prime factors.  The omitted target-divisor/shared-prime layers are power-small in the first corridor:

* If a prime \(q\asymp P\) dividing \(a\) also divides the fixed target \(N\), there are only \(O_t(1)\) possibilities for that large prime.  Restoring the other three prime families and using that \(d<a\) for \(t>1/2\) gives at most
  \[
  \ll N^{3t/2}(\log N)^{-1+O(1)}=o(N/\log N)
  \]
  throughout the present corridor (indeed for \(t<2/3\)).
* If \((a,c)>1\), the common prime must divide \(N\) because \((a,c)\mid N\) on the physical equation.  Again only \(O_t(1)\) such primes occur; the remaining two prime families give \(\ll N^t\log^{O(1)}N=o(N/\log N)\).

Hence nonreduced target/gcd layers do not rescue a theorem but also do not create the main obstruction.  The unresolved core is the reduced four-prime family.

## 2. Exact Poisson geometry and principal mode

For the macroscopic fixed-share box, Poisson modulo \(a\) has frequency length
\[
H\asymp \frac{A}{D}=N^{2t-1}
\]
and off-zero phase
\[
e\!\left(Nh\frac{\bar c}{a}\right)
=e\!\left(Nh\frac{\overline{p_1p_2}}{q_1q_2}\right).
\]
The physical prefactor is \(D/A=N^{1-2t}\).

Route093's complete-shell zero-mode cancellation **cannot** be applied to this semiprime arithmetic subsector.  However, no such illegal deletion is needed.  The semiprime principal mode can be retained and bounded directly.  There are \(A/\log^2N\) choices of \(a\), \(C/\log^2N\) choices of \(c\), the local lattice density is \(D/A\), and the physical \(\log b\log d\) weight contributes \(O(\log^2N)\).  Therefore
\[
M_{0,BS}
\ll
\frac{A}{\log^2N}\frac{C}{\log^2N}\frac{D}{A}\log^2N
\ll \boxed{\frac{N}{\log^2N}},
\]
up to fixed smooth-box constants and harmless local factors.  Thus the principal mode is already \(o(N/\log N)\) for this cell.  The missing theorem is an **off-zero discrepancy theorem** for the primitive four-prime family.

This distinction is essential: “do not delete a partial zero mode by complete-shell Möbius cancellation” remains valid, while “the semiprime zero mode itself is hard” is false in the present macroscopic cell.

## 3. Maynard: composite is legal, balanced factor sizes are not

The independently checked Maynard Proposition `prpstn:Zhang` sums over the full two-factor modulus family \(q_1q_2\), so there is no missing factor-family multiplicity inside its legal range.  On the symmetric line the small-divisor window is
\[
N^{2t-1+\varepsilon}<r< N^{(4-7t)/5-2\varepsilon}.
\]
For a balanced semiprime the only nontrivial proper divisors have size \(N^{t/2}\).  Throughout the first collar under discussion,
\[
\frac t2>\frac{4-7t}{5}
\qquad(t>8/19),
\]
so no balanced-semiprime proper divisor enters Maynard's window.

At the two key points:
\[
t=\frac{17}{33}:
\quad r\text{-window }\left(N^{1/33},N^{13/165}\right),
\quad q_i\asymp N^{17/66};
\]
\[
t=\frac{21}{40}:
\quad r\text{-window }\left(N^{1/20},N^{13/200}\right),
\quad q_i\asymp N^{21/80}.
\]
Thus the balanced family is robustly outside the factorable-modulus corridor.  The failure is factor scale, not compositeness.  Maynard also requires reduced residues; the nonreduced target-divisor layers were disposed of above.

## 4. Bettin--Chandee: the current closest theorem

The primary BC theorem estimates
\[
\sum_{h,m,n}\nu_h\alpha_m\beta_n e(\vartheta h\bar m/n)
\]
for arbitrary coefficient sequences with separated \(L^2\) norms.  Therefore both balanced-semiprime supports may be inserted legally at product level; the four prime families are not frozen externally.

For the Goldbach mapping
\[
h\leftrightarrow H,\qquad m=c,\qquad n=a,\qquad \vartheta=N,
\]
the potentially dangerous target factor is harmless:
\[
\frac{|\vartheta|H}{AC}\asymp1.
\]
So the fixed target does **not** create a hidden power loss in BC.

After the exact Route088 prefactor and norms, the two symmetric exponents are
\[
E_{BC,1}=\frac3{20}+\frac{33t}{20},
\qquad
E_{BC,2}=\frac{15t}{8}.
\]
The first term is the obstruction immediately past \(17/33\).  At \(21/40\),
\[
E_{BC,1}=\frac{813}{800}=1+\frac{13}{800},
\qquad
E_{BC,2}=\frac{63}{64}<1.
\]
Restricting both product variables to balanced semiprimes changes the \(L^2\) norms only by logarithms.  Those logarithmic density gains are not an endpoint cure: the original physical \(\log b\log d\) weight is itself \(\asymp\log^2N\), and the primary BC theorem carries an \(N^\varepsilon\) loss.  Hence the exact equality point \(t=17/33\) is not certified by “semiprime sparsity plus logs.”

## 5. Wright fixed-factor slices: why the apparent gain disappears

Wright's current primary theorem estimates a denominator \(nR\) with **one fixed external integer** \(R\).  Put \(R=q_1\asymp N^\rho\) and let \(q_2\) remain inside the theorem.  For a balanced semiprime,
\[
\rho=t/2.
\]
The theorem may legally place the \(p_1p_2\) product in an arbitrary coefficient sequence and \(q_2\) in the other coefficient sequence.  The only missing polynomial family is the fixed \(R=q_1\) family, of size
\[
\asymp \frac{N^\rho}{\log N}.
\]

A crucial target-parameter check is that Wright's conductor factor is not neutral.  Its theorem contains
\[
\left(1+\frac{|\vartheta|A_w}{M_wN_w}\right)^{1/4}.
\]
Here \(A_w=H\), \(M_w=C\), \(N_w=A/R\), \(\vartheta=N\), so
\[
\frac{|\vartheta|H}{C(A/R)}\asymp R.
\]
Hence the growing Goldbach target contributes an extra \(R^{1/4}\).  The previously recorded Wright exponents already include this factor; dropping it would be an illegal improvement.

For the decisive third Wright term, one fixed-\(R\) slice has exponent
\[
W_{3,\mathrm{fixed}}
=\frac{37t+1}{20}-\frac{\rho}{2}.
\]
The legal triangle restoration of the \(R\)-family costs \(N^\rho\) (up to logs).  Even granting a **nonexistent ideal square-root mean** over \(R\) costs \(N^{\rho/2}\), exactly canceling the displayed fixed-slice gain when \(\rho=t/2\).  The optimistic restored exponent is therefore
\[
W_{3,\sqrt R}=\frac{37t+1}{20}
=1+\Delta_W(t),
\qquad
\Delta_W(t)=\frac{37t-19}{20}.
\]
At the key points,
\[
t=\frac{17}{33}:\quad W_{3,\sqrt R}=\frac{331}{330}=1+\frac1{330},
\]
\[
t=\frac{21}{40}:\quad W_{3,\sqrt R}=\frac{817}{800}=1+\frac{17}{800}.
\]
The actual triangle-summed exponent at \(21/40\) is much worse, \(461/400\).

Therefore “apply Wright to each prime factor and Cauchy the factor family” does not close the cell.  To repair Wright by a mean theorem over \(R\), the mean must beat square-root aggregation by
\[
N^{-\kappa},\qquad \kappa>\frac{37t-19}{20}.
\]
In prime-family units \(P^{-\sigma}\), this requires
\[
\sigma>\frac{37t-19}{10t}.
\]
It is already \(\sigma>1/85\) at \(17/33\), and \(\sigma>17/210\) at \(21/40\).  This is strictly stronger than the direct BC-improvement target above.  Hence a new complete four-prime theorem should not be benchmarked against a fixed-factor slice.

## 6. Other current theorem claims

### Shao--Shparlinski--Wijaya

The published Theorem 2.2 fixes a **prime modulus** and controls smooth arguments with an explicit \(y^{1/2}\) factor (unless \(y=N^{o(1)}\) in its special subpower regime).  A balanced semiprime argument has largest prime factor of square-root size, so forcing it into the smooth class requires power-sized \(y\) and loses the needed saving.  Even a special extension from prime to squarefree composite modulus would not repair this factor-size obstruction.  The published squarefree-argument theorem likewise does not isolate the complete balanced-semiprime product cell.

### Deng

Deng's primary theorem is genuinely arbitrary-modulus and gives
\[
S(X,a,q)\ll Xd(q)\left(q^{-1/2}\log^{5/2}X+q^{1/5}X^{-1/5}\log^{13/5}X\right)
\]
for \(q\le X/\log^{3/4}X\).  Thus compositeness is again not the problem.  But the direct Deng polygon has no point in strict symmetric high-high \(t>1/2\); furthermore the theorem is for a Möbius reciprocal sum, not an arbitrary isolated \(\Omega=2\) coefficient.  It does not control the present complete semiprime cell.

### Blomer--Pascadi fixed-modulus completion

The current unequal-length theorem is valid for arbitrary moduli and arbitrary coefficient sequences, but its primary formula contains the positive term
\[
\frac{M^{1/15}+H^{1/15}}{q^{1/15}}.
\]
After the exact finite Fourier completion and Parseval normalization required to convert the reciprocal phase at fixed modulus, this term supplies at best a ratio \(q^{-r/2}\) in the relevant normalization, while a complete symmetric shell with \(H=q^r\) requires \(q^{-r}\).  Thus it cannot close any \(t>1/2\) symmetric shell through that bridge.  The balanced squarefree nature of \(q\) does not remove this global normalization loss.

### Korolev

Korolev's general-modulus multiplicative-coefficient theorems give only logarithmic savings; after restoring a power-sized modulus family this cannot cross a fixed \(t>1/2\) exponent.  The power-saving Möbius theorem is prime-modulus only and gives an unspecified absolute constant in \(q^{-c\varepsilon^4}\).  It therefore does not apply to the balanced semiprime modulus core.

## 7. Weakest useful new theorem, stated directly

Let \(P=N^{t/2}\), \(H=N^{2t-1}\), and let \(\mathcal B_{BS}(t)\) denote the primitive off-zero oscillatory core
\[
\sum_{0<|h|\ll H}\nu_h
\sum_{q_1,q_2\asymp P}^{\mathrm{prime}}
\sum_{p_1,p_2\asymp P}^{\mathrm{prime}}
\alpha_{p_1,p_2}\beta_{q_1,q_2}
 e\!\left(Nh\frac{\overline{p_1p_2}}{q_1q_2}\right),
\]
with the smooth fixed-share amplitude, coprimality conditions, and all four prime families **inside the theorem**.  In exponent-only normalization the critical raw scale for the Goldbach error is \(N^{2t}\).

A clean sufficient theorem is therefore
\[
\boxed{\mathcal B_{BS}(t)\ll N^{2t-\eta}\,\log^{O(1)}N}
\]
for some fixed \(\eta>0\).  At \(t=21/40\), compared with the current BC first term, proving this requires an improvement of just over \(13/800\) in the \(N\)-exponent.  Near \(17/33+\delta\), it requires just over \(33\delta/20\).

The truly critical (weaker, logarithmic) boundary version would allow raw exponent exactly \(2t\), but then it must supply enough **explicit** logarithmic saving to overcome the two physical logarithmic weights and reach \(o(N/\log N)\); an \(N^{o(1)}\) or \(N^\varepsilon\) loss is not enough.  Thus for ordinary \(\varepsilon\)-loss theorems the strict inequalities above are the correct usable target.

An equivalent pre-Poisson formulation would be a Maynard-shaped mean discrepancy theorem for balanced semiprime moduli \(q_1q_2\), with the semiprime argument family \(p_1p_2\) retained, giving arbitrary logarithmic saving after the full \(q_1,q_2,p_1,p_2\) average.  Such a theorem would directly solve this residual cell without any fixed-factor restoration.

## 8. Endpoint discipline

* **BC:** \(t<17/33\) is strict.  At equality the first power is \(N^1\) and the theorem has \(N^\varepsilon\); semiprime density logs do not certify \(o(N/\log N)\) after the physical log weights.
* **Maynard:** the factor window is strict after the \(\varepsilon\)-trim.  Balanced semiprime factors are far outside it anyway.  The diagonal factorable corridor itself ends strictly at \(t<9/17\).
* **Wright:** equality of a normalized exponent with 1 is not enough because of \(N^\varepsilon\)/polylog losses; after even ideal square-root factor aggregation the decisive term is already above 1 at \(17/33\).
* **Zero mode:** no complete-shell cancellation is invoked on the semiprime subsector.  Its own principal contribution is bounded directly; only the off-zero primitive core is assigned to the missing theorem.

## 9. Primary sources independently checked

1. Bettin--Chandee, *Trilinear forms with Kloosterman fractions*, cached primary source `literature/bettin_chandee_1502.00769_source`, SHA-256 `2755E3FDBF4F5E12E5EC1763FB3FCFFF2BFC5D5874657E8A105FCE8BC49CBB22`.
2. James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, primary TeX `outputs/G127/sources/maynard_III/Uniform.tex`, SHA-256 `E7C53EAF47783EC05F6A589A677038831CFD131E17DE91E9B8AB81AD87133DE1`; Proposition `prpstn:Zhang` was read directly.
3. Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, primary TeX `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, SHA-256 `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`.
4. Valentin Blomer--Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, primary TeX `literature/blomer_pascadi_2607.24311/main.tex`, SHA-256 `77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400`.
5. Peiming Deng, *On Kloosterman Sums with Oscillating Coefficients*, primary PDF `outputs/G185/sources/deng_1999.pdf`, SHA-256 `190E399B5F840B1E2E17BF7FA0FBFDAFFF5AE8EEA1034C56E8A02F0AD0C4026B`; theorem text extracted directly from p. 285.
6. Xuancheng Shao--Igor E. Shparlinski--Laurence P. Wijaya, *Sums of Kloosterman sums over square-free and smooth integers*, Bull. Aust. Math. Soc. 113 (2026), 404--416, DOI `10.1017/S0004972725100609`; current published Cambridge HTML checked, especially Theorem 2.2.
7. M. A. Korolev, *On Kloosterman sums with multiplicative coefficients*, arXiv:1610.09171 / Izv. Math. 82 (2018); the theorem interfaces were checked against the current primary/arXiv text.

## 10. Bottom line

The hostile audit **does not refute** the balanced-semiprime residual; it refutes the proposed shortcuts for disposing of it with the current theorem palette.

At \(t=21/40\), the complete primitive four-prime cell needs only a modest new gain beyond Bettin--Chandee—strictly more than \(N^{-13/800}\), or equivalently more than \(P^{-13/210}\) if localized to one prime-factor scale while all other families remain averaged.  Near \(17/33\), the required gain tends linearly to zero as \((33/20)(t-17/33)\).  A fixed-factor Wright mean is a strictly stronger target because even ideal square-root restoration leaves a positive deficit.

**Goldbach remains open.**
