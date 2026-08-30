# G304 RESULT — newest reciprocal-fraction theorem mining does not extend the Route125 endpoint

Date: 2026-08-30  
Durable child: `goldbach-g304-260830`  
Logical session: `s_54cb0cec75ff13622eac076a`  
Session run: `r_dc7534ef66bcb2a628780357`

## Executive verdict

**NEGATIVE LITERATURE CERTIFICATE, with one especially close incomplete-sum interface.**

I searched current 2024--2026 primary literature for trilinear, bilinear, and incomplete reciprocal/Kloosterman-fraction estimates that could improve the certified Route125 off-zero endpoint. I included Wright and Blomer--Pascadi and searched beyond them through the current arXiv record up to 2026-08-30. The strongest relevant sources I audited were:

- Thomas Wright, arXiv:2604.25177v2, Theorem 2.1;
- Valentin Blomer--Alexandru Pascadi, arXiv:2607.24311, Theorem 1.1 and the general arbitrary-modulus theorem;
- Alexandru Pascadi, arXiv:2404.04239v3 / Forum Math. Pi 14 (2026), Assumption 14 and current arXiv Corollary 18 (the result cited in later work as Corollary 5.14);
- Qixiang Shen, arXiv:2607.06575, Theorems 2--4, and arXiv:2607.07710, Lemma 1;
- Djordje Milićević--Xinhua Qin--Xiaosheng Wu, arXiv:2511.07550, Theorem 1.1;
- Alexandru Pascadi, arXiv:2511.08445, arbitrary-modulus bilinear Kloosterman-sum theorems;
- Zhiyuan Yang, arXiv:2608.13299, Theorems 1.1--1.2 and its source-level copy of Pascadi's incomplete-Kloosterman corollary;
- the current arXiv record for Dong--Robles--Zeindler, arXiv:2601.00292, whose claimed improvement has been withdrawn after a missing factor was found.

The conclusion is

\[
\boxed{\text{no audited 2024--2026 theorem produces a nonempty extension of Route125 past }\beta=10/19\text{ at }\alpha=1/2.}
\]

Here, for a fixed even Goldbach target `X`, Route125 uses

\[
A=X^\alpha,\qquad M=X^\beta,
\]

and after the exact log lift, gcd extraction, and Poisson summation in the smooth `f` variable, its primitive off-zero cell is schematically

\[
\boxed{
\frac1H
\sum_{a_0\asymp A/g}\mu(ga_0)
\sum_{m_0\asymp M/g}(\mu*\mu)(gm_0)
\sum_{0<|h|\asymp H}\nu_h
 e\!\left(\frac{K h\overline{m_0}}{a_0}\right),
}
\tag{1}
\]

with

\[
K=X/g,\qquad
H\asymp \frac{AM}{gX},\qquad
(a_0,m_0)=1.
\tag{2}
\]

The `h=0` Poisson zero mode is separate and remains open. Since the `g=1` cell is already a legal fixed-target cell, failure there is enough to rule out a claimed theorem covering the whole Route125 hard region.

The strongest exact findings are:

1. **Wright Theorem 2.1 maps directly, but at `R=1`.** Its five-term asymmetric estimate gives two explicit exponent polygons depending on orientation. At `alpha=1/2`, the direct orientation stops at
   \[
   \beta<11/21=0.523809\ldots,
   \]
   and the reciprocity-swapped orientation stops at
   \[
   \beta<21/40=0.525.
   \]
   Both are **strictly weaker** than Route125's already-certified ordinary Bettin--Chandee endpoint
   \[
   \boxed{\beta<10/19=0.526315\ldots.}
   \]
   Wright's improvement for `R>1` cannot be invoked on the whole family because the exact denominator `a_0` has no common nontrivial fixed factor `R`.

2. **Pascadi's 2026 incomplete-Kloosterman Corollary is the closest structural match.** One can give it both arithmetic sign variables without Cauchy by taking, schematically,
   \[
   r=m_0,\quad s=a_0,\quad n=Kh,\quad c=d=1,
   \]
   and placing the two Möbius coefficients in the arbitrary joint coefficient `w_{r,s}`. But the fixed multiplier `K` forces the theorem's `n`-scale to be
   \[
   N_{\rm Pas}=KH=(A/g)(M/g)=RS.
   \]
   In the published bound this makes
   \[
   \mathscr I\asymp RS,
   \]
   while the coefficient norm is `~(RSH)^{1/2}`. After restoring the Route125 Poisson prefactor `1/H`, Pascadi gives only
   \[
   \boxed{\ll RS\sqrt{K}\,X^{o(1)}},
   \tag{3}
   \]
   i.e. at `g=1`
   \[
   X^{\alpha+\beta+1/2+o(1)}.
   \]
   This is worse than the trivial Route125 scale by exactly `sqrt K`. The obstruction is already present in the non-spectral term of Pascadi's `\mathscr I`; increasing its structured-sequence parameter `Y_N` does not remove it.

3. **Shen's new pointwise reciprocal theorems do not accept the Route125 inverse variable.** In arXiv:2607.06575, Theorems 2--3 allow arbitrary coefficients only on the direct `r` variable in
   \[
   \sum_{r\sim R}\alpha_r\sum_{n\le N}e(kr\bar n/q);
   \]
   the inverse `n` sum is unweighted and has `N<q`. In the hard Route125 slice `alpha=1/2`, `beta>1/2`, the inverse variable has `M>A=q`, and it also carries `(mu*mu)(m)`. Thus both the length and coefficient hypotheses fail. Shen's arXiv:2607.07710 Lemma 1 is also unweighted and additionally needs squarefree moduli with very small prime factors for its strong exponent-pair range.

4. **Completing the Route125 inverse variable to use the newest complete Kloosterman-sum theorems loses the gain.** The exact completion produces a full dual interval of length `a_0`, because the Möbius-convolution coefficient has no Fourier localization modulo `a_0`. Blomer--Pascadi's general bound then contains an unavoidable unit-sized term when one bilinear length equals the modulus. Milićević--Qin--Wu makes the numerical incompatibility especially transparent: in its applicable completed range at `alpha=1/2` one must have `beta<=5/8`, while its first saving term decays only once `beta>2/3`. The useful interval is empty.

5. **The apparent Dong--Robles--Zeindler 2026 improvement is not available.** The current arXiv record explicitly states that a missing factor `L^2` changes `L^5` to `L^7` and that the argument no longer gives the claimed improved bound. The current source is withdrawn.

6. **Yang's August 2026 convolution theorem is newer, but it is an AP theorem with well-factorable modulus weights.** Its reciprocal ingredient is precisely the Pascadi incomplete-Kloosterman estimate audited in item 2. It does not create a fixed-target arbitrary-sign Route125 theorem.

Therefore the Route126 live obstruction is unchanged: the off-zero log-lift continuation still needs a theorem genuinely adapted to a fixed target, two arithmetic coefficient variables, a varying reciprocal modulus, and a short frequency carrying a large fixed multiplier. Goldbach remains open.

---

## 1. Exact Route125 theorem-facing geometry

Let the fixed Goldbach target be `X` to avoid collision with theorem variables. The Route125 log lift is

\[
\mu(y)
=-\frac1{\log y}\sum_{mf=y}(\mu*\mu)(m)\log f.
\]

In a smooth macroscopic cell of

\[
ab+mf=X,
\qquad a\asymp A,\quad m\asymp M,
\qquad AB\asymp MF\asymp X,
\]

put

\[
g=(a,m),\qquad a=ga_0,\quad m=gm_0,\quad K=X/g.
\]

Then

\[
a_0b+m_0f=K,\qquad (a_0,m_0)=1,
\]

so

\[
f\equiv K\overline{m_0}\pmod{a_0}.
\]

Poisson summation in the smooth `f` variable has prefactor

\[
\frac{F}{a_0}\asymp \frac{gX}{AM}=\frac1H
\]

and nonzero frequency length

\[
\boxed{H\asymp\frac{AM}{gX}.}
\tag{4}
\]

This gives (1), up to smooth Mellin/partial-summation factors and fixed logarithmic powers. For exponent geometry take `g=1`, write

\[
A=X^\alpha,\qquad M=X^\beta,
\qquad H=X^\eta,\qquad \eta=\alpha+\beta-1.
\tag{5}
\]

The hard Route125 continuation begins in the macroscopic region `eta>=0`, and its first unresolved point on the vertical line `alpha=1/2` is

\[
\boxed{\beta=10/19.}
\tag{6}
\]

The conductor in every direct Bettin--Chandee/Wright map is benign:

\[
\frac{|K|H}{(M/g)(A/g)}\asymp1.
\tag{7}
\]

So the failure below is not a large-target conductor failure.

---

## 2. Baseline Bettin--Chandee polygon

Route125's certified ordinary Bettin--Chandee calculation gives

\[
E_1(\alpha,\beta)
=\frac7{10}(\alpha+\beta)
+\frac14\max(\alpha,\beta)
+\frac3{20},
\tag{8}
\]

\[
E_2(\alpha,\beta)
=\frac78(\alpha+\beta)
+\frac18\max(\alpha,\beta).
\tag{9}
\]

A box is power-saving when both are `<1`.

On the hard orientation `beta>=alpha`, (8) is

\[
\frac7{10}\alpha+\frac{19}{20}\beta+\frac3{20}<1,
\]

or

\[
\boxed{14\alpha+19\beta<17.}
\tag{10}
\]

At `alpha=1/2`, this is exactly

\[
\boxed{\beta<10/19.}
\]

The second term allows the larger range `7alpha/8+beta<1`, so (10) is binding at the Route125 endpoint.

---

## 3. Wright 2026 Theorem 2.1: exact map and exact near-miss

### 3.1 Primary theorem

Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2, Theorem 2.1, PDF p.4, defines

\[
\mathcal B(M,N,A;R)
=\sum_{a,m,n\atop(m,nR)=1}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{nR}\right)
\]

and, under

\[
M\ll N^2,\qquad R\ll M^{A_0}
\]

for some fixed large `A_0`, proves

\[
\begin{aligned}
\mathcal B
\ll{}& M^\varepsilon
\|\alpha\|\|\nu\|\|\beta\|
(AMN)^{1/2}R^{1/4}
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/4}\\
&\times\left[
N^{-1/8}
+R^{1/8}N^{1/8}M^{-1/4}
+\frac{M^{1/10}}{R^{3/20}A^{1/20}N^{3/20}}
+\frac{N^{3/20}}{A^{3/20}M^{1/5}}
+\frac{N^{3/8}}{M^{1/2}}
\right].
\end{aligned}
\tag{11}
\]

Wright explicitly states immediately after the theorem that **when `R=1`, (11) is Bettin--Chandee equation (7.2)**.

### 3.2 Direct Route125 orientation

Map

\[
M_{W}=M,\qquad N_W=A,\qquad A_W=H,
\qquad \vartheta=K,\qquad R=1.
\tag{12}
\]

The original Poisson factor is `1/H`. The coefficient norms contribute `(AMH)^{1/2}`, while the theorem contributes another `(AMH)^{1/2}`. Thus the base exponent before the five bracket savings is `alpha+beta`.

The five Wright exponents are

\[
\begin{aligned}
D_1&=\frac78\alpha+\beta,\\
D_2&=\frac98\alpha+\frac34\beta,\\
D_3&=\frac45\alpha+\frac{21}{20}\beta+\frac1{20},\\
D_4&=\alpha+\frac{13}{20}\beta+\frac3{20},\\
D_5&=\frac{11}{8}\alpha+\frac12\beta.
\end{aligned}
\tag{13}
\]

So the direct Wright polygon is

\[
\boxed{
\begin{gathered}
7\alpha+8\beta<8,\qquad
9\alpha+6\beta<8,\\
16\alpha+21\beta<19,\qquad
20\alpha+13\beta<17,\\
11\alpha+4\beta<8.
\end{gathered}}
\tag{14}
\]

At `alpha=1/2`, the respective beta thresholds are

\[
\frac9{16},\ \frac7{12},\ \frac{11}{21},\ \frac7{13},\ \frac58.
\]

Hence the binding threshold is

\[
\boxed{\beta<11/21=0.523809\ldots<10/19.}
\tag{15}
\]

### 3.3 Reciprocity-swapped orientation

Giving the theorem every reasonable advantage, use the standard reciprocal identity to swap the inverse and denominator variables and absorb the smooth correction by the same partial-summation separation used in the already-audited reciprocal coordinates. This maps

\[
M_W=A,\qquad N_W=M,\qquad A_W=H,\qquad R=1.
\]

The corresponding five inequalities are

\[
\boxed{
\begin{gathered}
8\alpha+7\beta<8,\qquad
6\alpha+9\beta<8,\\
21\alpha+16\beta<19,\qquad
13\alpha+20\beta<17,\\
4\alpha+11\beta<8.
\end{gathered}}
\tag{16}
\]

At `alpha=1/2` the thresholds are

\[
\frac47,\ \frac59,\ \frac{17}{32},\ \frac{21}{40},\ \frac6{11},
\]

so the binding one is

\[
\boxed{\beta<21/40=0.525<10/19.}
\tag{17}
\]

Thus even the most favorable `R=1` asymmetric Wright orientations stop slightly **before** the existing Route125 boundary.

### 3.4 Why `R>1` is not a free improvement

The exact denominator in (1) is `a_0`. There is no nontrivial integer `R>1` dividing every `a_0` in the complete Möbius family. Writing `a_0=Rn` only after selecting a factor of each modulus makes `R` vary with the term. Wright Theorem 2.1 is a fixed-`R` theorem, not an average over this new factor family with the Route125 Möbius coefficient retained.

Applying (11) separately for each chosen `R` and then taking absolute values introduces an outer factor-family count; no audited theorem recombines that family with the original `mu(a_0)` sign. Therefore the `R>1` gain is a genuine theorem feature but not a legal whole-Route125 insertion.

---

## 4. Pascadi 2026 incomplete Kloosterman theorem: closest exact phase, wrong scale

### 4.1 Primary statement

Pascadi, *Large sieve inequalities for exceptional Maass forms and the greatest prime factor of n^2+1*, arXiv:2404.04239v3 / Forum Math. Pi 14 (2026), current arXiv PDF p.37, Corollary 18 (cited by Yang as Corollary 5.14), proves an incomplete reciprocal estimate

\[
\begin{aligned}
&\sum_{r\sim R,s\sim S\atop(r,s)=1}w_{r,s}
\sum_{n\sim N_P}a_{n,r,s}
\sum_{c,d\atop(rd,sc)=1}
\Phi_{r,s}\left(\frac n{N_P},\frac dD,\frac cC\right)
 e\!\left(\pm n\frac{\overline{rd}}{sc}\right)\\
&\qquad\ll_arepsilon
(RSN_PCDZ)^{O(\varepsilon)}
\|w_{r,s}A_{r,s}\|_2\,\mathscr I,
\end{aligned}
\tag{18}
\]

where

\[
\boxed{
\mathscr I^2
=D^2N_PR
+\left(1+\frac{C^2}{R^2S Y_N}\right)^{2\theta_{\max}}
CS(C+DR)(RS+N_P),
}
\tag{19}
\]

with `theta_max=7/64` unconditionally. The coefficient sequence must satisfy Pascadi's large-sieve Assumption 14; arbitrary complex sequences are allowed with the baseline parameter `Y_N=1` and an `l^2` norm majorant. The theorem also permits arbitrary joint coefficients `w_{r,s}`.

### 4.2 Exact favorable Route125 map

This theorem is much closer to Route125 than a complete Kloosterman-sum theorem. **Even granting** the favorable constant-scale singleton specialization of the smooth `c,d` variables (if the printed `C,D\gg1` convention is read as excluding it, the interface fails even earlier), set

\[
r=m_0,\qquad s=a_0,\qquad c=d=1,
\tag{20}
\]

put both arithmetic signs and divisor-bounded factors into `w_{r,s}`, and encode the short frequency by

\[
n=Kh.
\tag{21}
\]

Then the phase in (18) is exactly the phase in (1). Importantly, no Cauchy step has erased either Möbius sign.

But (21) forces the theorem's `n` scale to be

\[
\boxed{
N_P=KH
=\frac Xg\frac{AM}{gX}
=\frac A g\frac M g
=RS.
}
\tag{22}
\]

The sequence has only about `H` nonzero coefficients on this `RS`-length interval, so its natural `l^2` norm is `H^{1/2}`. I grant the sharper arbitrary-sequence normalization written explicitly in Yang's source-level copy of Pascadi's assumption; using the weaker normalization printed in one version of Pascadi only worsens the estimate. With divisor-bounded `w`,

\[
\|wA\|_2\ll (RSH)^{1/2}X^{o(1)}.
\tag{23}
\]

For `C,D` fixed and `N_P=RS`, (19) gives

\[
\mathscr I^2\asymp R^2S^2
\qquad(R,S\to\infty),
\tag{24}
\]

because the second term contains

\[
S(1+R)(RS+N_P)\asymp R^2S^2.
\]

This term is already present with spectral factor at least `1`; no improvement in `Y_N` can remove it.

Therefore Pascadi's theorem yields for the raw trilinear part

\[
\ll RS\sqrt{RSH}\,X^{o(1)}.
\]

After restoring the original Route125 Poisson factor `1/H`, and using `RS=KH`, this is

\[
\boxed{
\frac{RS\sqrt{RSH}}H
=RS\sqrt{K}\,X^{o(1)}.
}
\tag{25}
\]

The trivial raw estimate after the same `1/H` normalization is only `RS X^{o(1)}`. Thus Corollary 18 loses exactly `sqrt K`, which at `g=1` is `X^{1/2}`.

In exponent language, (25) is

\[
\boxed{X^{\alpha+\beta+1/2+o(1)}.}
\tag{26}
\]

At the old endpoint `alpha=1/2, beta=10/19`, the exponent is `29/19=1.526315...`. Hence this very close phase match is quantitatively far from a Route125 deletion.

This is the strongest new incomplete-sum near-miss found in G304.

---

## 5. Shen 2026: new pointwise reciprocal savings, but not for the signed inverse variable

### 5.1 Prime-modulus bilinear reciprocal theorems

Shen, *A problem of D. H. Lehmer in short intervals. II*, arXiv:2607.06575, PDF p.2, Theorems 2 and 3, studies

\[
\Sigma_k(\alpha;R,N_S,q)
=\sum_{r\sim R}\alpha_r
\sum_{n\le N_S}
 e\!\left(\frac{kr\bar n}{q}\right),
\tag{27}
\]

for prime `q`, `(k,q)=1`. Theorem 2 assumes

\[
1<R<q/2,\qquad R<N_S<q,
\]

and gives the explicit high-moment bound printed in the source. Theorem 3 removes `R<N_S` but still assumes

\[
1<N_S<q
\]

and proves

\[
\Sigma_k
\ll \|\alpha\|_\infty RN_S\log q
\left(
\frac{s q^{1+1/s}\log q}{RN_S^2}
+\frac{s}{N_S}
\right)^{1/(2s)}.
\tag{28}
\]

The arbitrary coefficient is only on `r`; the inverse-variable sum over `n` is unweighted.

For Route125 one would need

\[
q=a_0\asymp A,\qquad r=h\asymp H,\qquad n=m_0\asymp M,\qquad k=K.
\]

In the hard vertical slice

\[
\alpha=1/2,\qquad \beta>1/2,
\]

one has

\[
M>A=q,
\]

so `N_S<q` fails before any exponent saving is available. Independently, `m_0` carries `(mu*mu)(gm_0)`, whereas (27)--(28) require an unweighted inverse variable. Also Shen assumes `(K,q)=1`, which is not automatic in every fixed-target gcd cell.

Hence Shen's new pointwise theorem has **no Route125 exponent polygon** in the hard slice: the exact interface is empty.

### 5.2 Smooth squarefree moduli

Shen, *A problem of D. H. Lehmer in short intervals. I*, arXiv:2607.07710, PDF p.2, Lemma 1, proves for squarefree `q` all of whose prime factors are at most `q^eta`

\[
\sum_{n\in I\atop(n,q)=1}e(h\bar n/q)
\ll
\frac{|I|}{q}(h,q)
+q^{\kappa+\varepsilon}|I|^{\lambda-\kappa+O(\eta)}(h,q),
\tag{29}
\]

with

\[
(\kappa,\lambda)
=\left(
\frac1{2^{j+2}-2},
\frac{2^{j+2}-j-3}{2^{j+2}-2}
\right).
\]

For a general modulus the source notes that only the `j=0` range is available, becoming nontrivial only for intervals longer than `q^{1/2+epsilon}`.

Again (29) is an **unweighted interval** estimate. Route125 needs a divisor-bounded Möbius-convolution coefficient on the inverse variable and makes no smooth-prime-factor promise for every squarefree `a_0`. The result can help special unsigned modulus anatomies, not the full signed fixed-target cell.

---

## 6. Completion to modern bilinear Kloosterman-sum theorems

A natural attempt is to complete the `m_0` variable modulo `a_0`. This is where the 2025--2026 complete-sum advances enter.

For fixed primitive `a=a_0`, write

\[
C_a(r)=\sum_{m\asymp M\atop m\equiv r\ (a)}(\mu*\mu)(m)W(m),
\]

and Fourier-expand `C_a` modulo `a`. Then, granting the primitive fixed-multiplier cell so that the usual Kloosterman rescaling is legal,

\[
\sum_m C(m)\sum_h\nu_h e(Kh\bar m/a)
=
\frac1a\sum_{n\bmod a}\widehat C_a(n)
\sum_h\nu_h S(n,Kh;a).
\tag{30}
\]

Because `C(m)` is arithmetic rather than smooth, there is no dual localization: `n` occupies the **full modulus length `a`**. Parseval and Cauchy give only

\[
\|\widehat C_a\|_2\ll M X^{o(1)}
\qquad(M\ge a).
\tag{31}
\]

### 6.1 Blomer--Pascadi 2026

Blomer--Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311, Theorem 1.1, PDF p.1, proves in the balanced case

\[
\sum_{m,n}\alpha_m\beta_nS(am,n;c)
\ll
\|\alpha\|\|\beta\|c^{1+o(1)}
\left(
\frac{N^{1/8}}{c^{3/32}}
+\frac{N^{5/16}}{c^{3/16}}
+\frac{N^{2/3}}{c^{7/18}}
\right),
\tag{32}
\]

and its later general theorem permits unequal lengths with an explicit function `H(M,N,c)`.

In (30) one of those lengths is the full dual length `N=c=a`. In the source's general `H`, the term

\[
\left(\frac{N^2}{c^2}+\cdots\right)^{1/16}
\tag{33}
\]

is then at least `1`. Hence the general theorem supplies no fixed-modulus power saving for this completed Route125 geometry. This is the exact completion obstruction: the new `c^{-1/32}` critical saving is a square-root-length phenomenon, whereas Route125 completion creates a full-length dual coefficient array.

### 6.2 Milićević--Qin--Wu 2025: exact empty interval

Milićević--Qin--Wu, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550, Theorem 1.1, PDF p.2, proves for normalized Kloosterman sums and arbitrary coefficients

\[
\begin{aligned}
\sum_{m\le M_K,n\le N_K}\alpha_m\beta_n\mathrm{Kl}_2(cmn;q)
\ll{}& q^\varepsilon\|\alpha\|_2\|\beta\|_2(M_KN_K)^{1/2}\\
&\times\left(
M_K^{-1/2}q^{1/6}
+M_K^{-3/25}N_K^{-3/10}q^{1/5}
+(M_KN_K)^{-3/16}q^{11/64}
\right),
\end{aligned}
\tag{34}
\]

under

\[
M_K\le N_Kq^{1/4},\qquad
M_K^{7/5}N_K<q^{3/2},\qquad
M_KN_K\le q^{5/4}.
\tag{35}
\]

For (30), set

\[
q=N_K=A=X^{1/2},\qquad M_K=H=X^{\beta-1/2}.
\]

The last condition in (35) requires

\[
H\le A^{1/4}
\quad\Longleftrightarrow\quad
\boxed{\beta\le5/8.}
\tag{36}
\]

But the first term in (34) is

\[
H^{-1/2}A^{1/6},
\]

which decreases only when

\[
H>A^{1/3}
\quad\Longleftrightarrow\quad
\boxed{\beta>2/3.}
\tag{37}
\]

The intervals (36) and (37) are disjoint. Thus even before the outer `a` family is restored, Theorem 1.1 has **no nontrivial completed Route125 range on `alpha=1/2`**.

Pascadi's 2025 non-abelian Kloosterman-sum theorem and the later Blomer--Pascadi theorem are powerful complete-sum results, but they do not remove the full-dual-length obstruction (30)--(33).

---

## 7. Yang 2026 and well-factorable convolution theorems

Yang, *Convolution-type Bombieri-Vinogradov theorem with well-factorable Weights, and its applications*, arXiv:2608.13299, Theorems 1.1--1.2, PDF p.3 onward, gives explicit piecewise exponents of distribution for prime convolutions against **well-factorable modulus weights**. For example Theorem 1.1 gives levels `x^{L(nu)-epsilon}` with `L(nu)>=4/7`, and its proof uses Pascadi's triply-well-factorable proposition together with the incomplete-Kloosterman result (18).

This is a genuine newest improvement in its own AP setting. But Route125 is not an AP discrepancy with a freely chosen well-factorable modulus coefficient. Its modulus `a_0` itself carries a Möbius sign and is coupled to `(mu*mu)(m_0)` and the fixed-target phase (1). Replacing that coefficient by a well-factorable weight changes the object.

The theorem's strongest reciprocal ingredient is exactly the Pascadi corollary already mapped in Section 4, where the Route125 fixed multiplier forces the `sqrt K` loss. Therefore Yang's distribution theorem does not yield an additional Route125 polygon.

---

## 8. Withdrawn 2026 bilinear-fraction claim

The current arXiv metadata for Anji Dong--Nicolas Robles--Dirk Zeindler, arXiv:2601.00292, states:

> a missing factor `L^2` turns `L^5` into `L^7`; the rest of the argument remains valid, but it no longer gives the claimed improved bound.

The current e-print source is marked withdrawn/unavailable. Therefore its original advertised improvement over DFI/Bettin--Chandee cannot be used in a current 2026 theorem ledger.

---

## 9. Averaging-variable and fixed-target ledger

| Source | Arithmetic coefficients accepted | Oscillatory object | Averaging / modulus | Route125 verdict |
|---|---|---|---|---|
| Wright 2604.25177v2 Thm 2.1 | arbitrary three sequences | trilinear reciprocal fraction | denominator has fixed factor `R`; fixed multiplier `vartheta` | **exact at R=1**, but polygons (14),(16) stop before `10/19`; no common `R>1` |
| Pascadi 2404.04239 Cor. 18 | arbitrary `w_{r,s}` + sequence `a_n`; `c,d` smooth | incomplete reciprocal `e(n overline{rd}/sc)` | averages `r,s,n,c,d` | **exact phase map exists**, but fixed multiplier forces `N_P=RS`; theorem loses `sqrt K` |
| Shen 2607.06575 Thms 2--3 | arbitrary direct-variable coefficient only | prime-modulus reciprocal fraction | pointwise prime `q` | inverse variable must be unweighted and `<q`; both fail in hard slice |
| Shen 2607.07710 Lemma 1 | unweighted interval | incomplete reciprocal fraction | pointwise smooth squarefree `q` | wrong coefficient; wrong modulus anatomy for whole family |
| Blomer--Pascadi 2607.24311 | arbitrary two coefficients | **complete Kloosterman sums** | fixed arbitrary modulus | completion creates full dual length and a unit term; no saving |
| Milićević--Qin--Wu 2511.07550 Thm 1.1 | arbitrary two coefficients | normalized complete Kloosterman sums | fixed arbitrary modulus | completed applicability `beta<=5/8`, first-term saving only `beta>2/3`: empty |
| Yang 2608.13299 Thms 1.1--1.2 | divisor-bounded convolution + well-factorable modulus weights | AP discrepancy; reciprocal sums downstream | averages factorable moduli | wrong coefficient/object; underlying reciprocal input already fails as above |
| Dong--Robles--Zeindler 2601.00292 | advertised arbitrary coefficients | bilinear reciprocal fraction | fixed | current claimed improvement **withdrawn** |

No theorem in this ledger replaces the required every-fixed-`X` Route125 estimate by an almost-all-target statement. In every direct map above, `X` stays fixed.

---

## 10. Zero mode, gcds, endpoints, and family counts

The literature search does not touch the Route125 Poisson zero mode. All reciprocal-fraction savings are off-zero statements. Thus even a hypothetical extension of an off-zero polygon would still leave a separate zero-mode problem.

The gcd extraction is not suppressible. Equation (1) uses

\[
g=(a,m),\quad a=ga_0,\quad m=gm_0,
\]

and all inverses are only on `(a_0,m_0)=1`. For a positive theorem with a uniform `X^{o(1)}` margin, the eventual sum over `g|X` would cost only `X^{o(1)}`. For the present negative result it is enough to inspect `g=1`, where every failed exponent/interface is already visible.

Similarly, a theorem requiring a primitive fixed multiplier has been granted that favorable primitive subcase in the completion tests. Failure even after this grant is stronger than relying on nonprimitive complications.

The divisor-bounded coefficients `(mu*mu)(m)` and all log-lift weights cost only powers of `log X` in the exponent calculations. They cannot repair a missing fixed power such as the `sqrt K` loss in (25), nor can they move the rational endpoint comparisons in Sections 2--3.

---

## 11. Reusable theorem target left by G304

The literature gap is now narrower than the generic phrase "improve Bettin--Chandee." A theorem that would actually move Route125 must control, for every fixed even `X`, smooth dyadic cells of

\[
\boxed{
\frac1H
\sum_{a\asymp A}\alpha_a
\sum_{m\asymp M}\beta_m
\sum_{0<|h|\asymp H}\nu_h
 e\!\left(Xh\frac{\bar m}{a}\right),
\qquad H\asymp AM/X,
}
\tag{38}
\]

with arbitrary/divisor-bounded arithmetic coefficients of Möbius type on **both** `a` and `m`, fixed target `X`, and no ordinary localization promise that would force a singleton affine two-Möbius theorem elsewhere in the selector coordinate.

On the immediate missing vertical slice it must improve the existing BC exponent for

\[
\boxed{
A=X^{1/2},\qquad
M=X^\beta,\qquad
\beta\ge10/19,\qquad
H=X^{\beta-1/2}.
}
\tag{39}
\]

Equivalently, at the first endpoint it must save a positive power over a configuration with

\[
(A,M,H)=\left(X^{1/2},X^{10/19},X^{1/38}
ight).
\tag{40}
\]

The newest audited incomplete theorem can carry the two arithmetic signs but pays a `sqrt X` fixed-multiplier spacing loss; the newest complete-sum theorems remove that spacing only by Fourier completion, which creates a full-modulus dual coefficient array. A genuinely new theorem must avoid **both** losses simultaneously.

---

## 12. Exact-checker output

`outputs/G304/exponent_ledger.py` uses rational arithmetic to verify the polygons and thresholds. Its recorded output confirms:

- standard BC endpoint at `alpha=1/2`: `beta<10/19`;
- Wright direct binding threshold: `11/21`;
- Wright reciprocity-swapped binding threshold: `21/40`;
- no Wright `R=1` extension on a rational grid above `10/19`;
- completed Milićević--Qin--Wu applicability: `beta<=5/8`;
- its first bracket term saves only for `beta>2/3`;
- Pascadi incomplete map with the fixed-multiplier spacing has normalized exponent `alpha+beta+1/2`.

At `beta=10/19`, the exact rational exponents are

\[
(E_1,E_2)=\left(1,\frac{293}{304}\right),
\]

while Wright's direct five terms include

\[
D_3=\frac{381}{380}>1,
\]

and the swapped five terms include

\[
S_4=\frac{761}{760}>1.
\]

These two one-unit-over-denominator failures quantify how close the newest `R=1` asymmetric forms come while still not moving Route125.

---

## Final classification

- Route125 ordinary BC endpoint `alpha=1/2, beta<10/19`: **reconfirmed exactly**.
- Wright 2026 Theorem 2.1, `R=1`, direct orientation: **legal but weaker here**, binding `beta<11/21`.
- Wright 2026 Theorem 2.1 after favorable reciprocity swap: **still weaker here**, binding `beta<21/40`.
- Wright `R>1` as a whole-family Route125 theorem: **no exact common fixed factor; not legally available**.
- Pascadi 2026 incomplete Kloosterman Corollary: **closest exact sign-preserving phase match, but theorem bound loses `sqrt K` and is worse than trivial**.
- Shen 2026 prime-modulus reciprocal estimates: **wrong inverse-variable length and coefficient class on the hard slice**.
- Shen 2026 smooth-squarefree incomplete estimate: **wrong coefficient class and only special modulus anatomy**.
- Blomer--Pascadi 2026 complete Kloosterman improvement: **full-dual completion obstruction; no Route125 saving**.
- Milićević--Qin--Wu 2025 complete Kloosterman theorem: **exact empty completed interval (`beta<=5/8` versus saving only `beta>2/3`)**.
- Yang 2026 newest convolution-BV theorem: **well-factorable AP object, not the fixed-target signed Route125 reciprocal form**.
- Dong--Robles--Zeindler claimed 2026 fraction improvement: **withdrawn/currently unavailable as an improvement**.
- Route125 Poisson zero mode: **untouched**.
- Goldbach conjecture: **OPEN**.

## Bottom line

The 2024--2026 literature contains real advances both for incomplete reciprocal sums and for complete bilinear Kloosterman sums, but they miss Route125 from opposite directions. Pascadi's incomplete theorem can preserve the two arithmetic coefficient variables, yet the fixed Goldbach multiplier stretches the theorem's frequency coordinate to length `RS` and costs `sqrt X`. The complete-sum theorems can exploit arbitrary coefficients after Fourier completion, but completion destroys the short-frequency advantage by creating a full-modulus dual array. Wright's fixed-factor theorem is the only direct trilinear-fraction improvement with all three arbitrary sequences, but Route125 has no common `R>1`, and its `R=1` asymmetric polygons stop at `11/21` or `21/40`, both just before the already-known `10/19` boundary.

So the newest-theorem mining produces a sharp **no-extension certificate**, not a new positive region. The next theorem must be an incomplete varying-modulus reciprocal estimate with arbitrary arithmetic coefficients on both modulus and inverse variables, stable for a large fixed multiplier and strong at `(A,M,H)=(X^{1/2},X^{10/19},X^{1/38})`. Goldbach remains open.
