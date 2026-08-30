# G302 RESULT — Route125 Poisson zero mode is negligible in the central post-BV region

Date: 2026-08-30
Durable child: `goldbach-g302-260830`

## Verdict

**Positive lemma.** The Route125 `h=0` Poisson mode is not the original fixed-target two-Möbius obstruction in disguise. After the exact change of variable

\[
u=\frac{mf}{N},
\]

the zero Fourier mode becomes a continuous product-type harmonic average. The crucial denominator simplifies exactly:

\[
\log(mf)=\log(Nu),
\]

so it no longer couples the two arithmetic coefficient variables. The surviving inner arithmetic kernel has one long Möbius harmonic sum. Preserving that sign and using the maximal Möbius theorem only after the exact coprime expansion gives, for every fixed `J`,

\[
\boxed{
Z_{A,B,M,F}^{(0)}(N)
\ll_J N(\log N)^{-J}+N^{31/32+o(1)}
}
\tag{302.1}
\]

for every Route125 smooth central/macroscopic box with

\[
A\ge N^{1/2}(\log N)^{-B_0},
\qquad
AB,MF\asymp N
\]

up to fixed powers of `log N` in the usual smooth dyadic sense. In particular,

\[
\boxed{Z_{A,B,M,F}^{(0)}(N)=o(N/\log N).}
\tag{302.2}
\]

Thus the zero mode listed as barrier 1 in Route125 is removable throughout the central post-Route111 geometry. At `A\asymp N^{1/2}`, combining this lemma with Route125/G273's already-established nonzero-frequency Bettin--Chandee estimate gives a complete `o(N/log N)` treatment of every smooth box in the Route125 off-zero region, including the square-root box and, on the large-`M` side, `M<N^{10/19-\varepsilon}`. The remaining Route125 obstruction is therefore the **large-`M` / short-`f` nonzero-frequency sector**, not the zero mode.

Goldbach remains **OPEN**.

---

## 1. Exact zero-mode identity

Write

\[
\kappa:=\mu*\mu.
\]

Route125 starts from the exact logarithmic lift, valid for `y>1`,

\[
\mu(y)
=-\frac1{\log y}
\sum_{mf=y}\kappa(m)\log f.
\tag{302.3}
\]

A smooth dyadic component of the fixed-target core therefore has the form

\[
\mathcal C(N)=
-\sum_{ab+mf=N}
\mu(a)\kappa(m)
\frac{\log b\,\log f}{\log(mf)}
W_A(a)W_B(b)W_M(m)W_F(f),
\tag{302.4}
\]

where the four `W` are fixed-shape smooth dyadic weights; additional standard smooth partition factors may be absorbed into them. In the Route125 central regime the two additive shares are macroscopic up to fixed powers of `L=\log N`, so on support

\[
mf\gg N L^{-C_0},\qquad ab\gg NL^{-C_0}.
\tag{302.5}
\]

Fix `a,m`, put

\[
g=(a,m),\qquad a=ga_0,\quad m=gm_0,
\qquad (a_0,m_0)=1.
\tag{302.6}
\]

A solution requires `g|N`; write `N=gN_0`. Then

\[
a_0b+m_0f=N_0,
\qquad
f\equiv N_0\overline{m_0}\pmod{a_0}.
\tag{302.7}
\]

Poisson summation in the smooth real extension of `f` gives the zero mode

\[
\begin{aligned}
Z^{(0)}
=-\sum_{g\mid N}
\sum_{(a_0,m_0)=1}
&\mu(ga_0)\kappa(gm_0)
W_A(ga_0)W_M(gm_0)\\
&\times\frac1{a_0}
\int_{\mathbb R}
W_B\!\left(\frac{N_0-m_0t}{a_0}\right)
W_F(t)
\frac{\log((N_0-m_0t)/a_0)\log t}
{\log(gm_0t)}\,dt,
\end{aligned}
\tag{302.8}
\]

with the usual scale normalization understood inside the `W`'s.

Now make the exact change of variable

\[
u=\frac{m_0t}{N_0}=\frac{mf}{N},
\qquad dt=\frac{N_0}{m_0}\,du.
\tag{302.9}
\]

Then

\[
f=\frac{N_0u}{m_0}=\frac{Nu}{gm_0},
\qquad
b=\frac{N_0(1-u)}{a_0}=\frac{N(1-u)}{ga_0},
\tag{302.10}
\]

and, decisively,

\[
\boxed{gm_0f=Nu.}
\tag{302.11}
\]

Hence `1/log(mf)` separates **exactly**, with no Taylor expansion and no Mellin approximation. Define

\[
U_{g,u}(a_0):=
W_A(ga_0)
W_B\!\left(\frac{N(1-u)}{ga_0}\right)
\log\!\left(\frac{N(1-u)}{ga_0}\right),
\tag{302.12}
\]

\[
V_{g,u}(m_0):=
W_M(gm_0)
W_F\!\left(\frac{Nu}{gm_0}\right)
\log\!\left(\frac{Nu}{gm_0}\right).
\tag{302.13}
\]

Then the zero mode is exactly

\[
\boxed{
Z^{(0)}
=-N\int
\frac1{\log(Nu)}
\sum_{g\mid N}\frac1g
\sum_{(a_0,m_0)=1}
\frac{\mu(ga_0)\kappa(gm_0)}{a_0m_0}
U_{g,u}(a_0)V_{g,u}(m_0)\,du.
}
\tag{302.14}
\]

On support, `u` and `1-u` are at least inverse fixed powers of `L`, so `log(Nu)\asymp L`; all displayed weight sizes and first derivatives cost at most a fixed power of `L`.

Equation (302.14) is the central structural point of G302. The fixed target `N` remains fixed. No target averaging, `q`-localization, slope localization, Cauchy, BDH, or positive second moment has been introduced.

---

## 2. Coprime expansion without losing the Möbius sign

For fixed `g,u`, denote the inner double sum in (302.14) by `S_g(u)`. Use the exact identity

\[
1_{(a_0,m_0)=1}
=\sum_{d\mid(a_0,m_0)}\mu(d).
\tag{302.15}
\]

Writing `a_0=dr`, `m_0=ds` gives

\[
\boxed{
S_g(u)
=\sum_{d\ge1}\frac{\mu(d)}{d^2}
A_{g,d}(u)K_{g,d}(u),
}
\tag{302.16}
\]

where

\[
A_{g,d}(u)
:=\sum_r\frac{\mu(gdr)}r\,U_{g,u}(dr),
\tag{302.17}
\]

\[
K_{g,d}(u)
:=\sum_s\frac{\kappa(gds)}s\,V_{g,u}(ds).
\tag{302.18}
\]

If `\mu(gd)=0`, then `A_{g,d}=0`. Otherwise `gd` is squarefree and

\[
\mu(gdr)=\mu(gd)\mu(r)1_{(r,gd)=1}.
\tag{302.19}
\]

Thus the sign that matters has been isolated as one long **coprime Möbius harmonic sum**. Only after estimating that sum do we take absolute values on the `\kappa` side.

For later use, the elementary prime-power formula

\[
\kappa(p)=-2,\qquad \kappa(p^2)=1,\qquad \kappa(p^e)=0\ (e\ge3)
\tag{302.20}
\]

gives

\[
|\kappa(n)|\le 2^{\omega(n)}.
\tag{302.21}
\]

Also

\[
2^{\omega(n)}=\sum_{d\mid n}\mu(d)^2\le\tau(n),
\tag{302.22}
\]

so by the elementary hyperbola count

\[
\sum_{n\le x}\tau(n)\le x(1+\log x)
\tag{302.23}
\]

one has uniformly on every dyadic interval

\[
\sum_{s\asymp X}\frac{2^{\omega(s)}}s\ll \log(2X).
\tag{302.24}
\]

Consequently

\[
\boxed{
|K_{g,d}(u)|
\ll L^{C_1}\,2^{\omega(g)}2^{\omega(d)}.
}
\tag{302.25}
\]

The fixed power `C_1` absorbs the logarithmic amplitude and smooth-weight norms.

---

## 3. Internal lemma: coprime Möbius harmonic cancellation

The only external analytic input used by G302 is the primary Siebert--Wolke maximal Möbius theorem recorded in Section 7 below. Its `k=1` term implies, for every fixed `J`,

\[
\max_{y\le X}\left|\sum_{n\le y}\mu(n)\right|
\ll_J \frac{X}{(\log X)^J}.
\tag{302.26}
\]

From this, G302 needs a uniform coprime smooth variant.

### Lemma 302.A

Fix `\xi>0`. Let `X\ge N^\xi`, `Q\le N^{1/8}`, and let `W` be a smooth compactly supported dyadic weight whose first derivative norms are at most `L^{C}`. Then for every fixed `J`,

\[
\boxed{
\sum_{(n,Q)=1}\frac{\mu(n)}n W(n/X)
\ll_{J,C,\xi} L^{-J}.
}
\tag{302.27}
\]

#### Proof

Let `\mathcal S(Q)` be the multiplicative semigroup of positive integers all of whose prime factors divide `Q`. The Euler-product identity

\[
\prod_{p\nmid Q}(1-p^{-s})
=\zeta(s)^{-1}\prod_{p\mid Q}(1-p^{-s})^{-1}
\]

gives the exact coefficient identity

\[
\boxed{
\mu(n)1_{(n,Q)=1}
=\sum_{\substack{\ell r=n\\ \ell\in\mathcal S(Q)}}\mu(r).
}
\tag{302.28}
\]

Therefore

\[
\sum_{(n,Q)=1}\frac{\mu(n)}nW(n/X)
=
\sum_{\ell\in\mathcal S(Q)}\frac1\ell
\sum_r\frac{\mu(r)}r W(\ell r/X).
\tag{302.29}
\]

For `\ell\le X^{1/2}`, the inner variable has scale `X/\ell\ge X^{1/2}\ge N^{\xi/2}`. Abel summation applied to (302.26) gives arbitrary powers of `L^{-1}` uniformly. The reciprocal mass of the small `\ell` family is

\[
\sum_{\ell\in\mathcal S(Q)}\frac1\ell
=\prod_{p\mid Q}(1-p^{-1})^{-1}
\ll L^{C_2}.
\tag{302.30}
\]

The last crude polylogarithmic bound is elementary: if `p_1<\cdots<p_k` are the distinct prime divisors of `Q`, then `p_i\ge i+1`, and

\[
\log\prod_{i=1}^k(1-p_i^{-1})^{-1}
\ll 1+\sum_{i=2}^k\frac1i
\ll\log(k+1)\ll\log L.
\]

For `\ell>X^{1/2}`, take absolute values only in this already-tail range. Rankin gives

\[
\sum_{\substack{\ell\in\mathcal S(Q)\\\ell>X^{1/2}}}\frac1\ell
\le X^{-1/4}
\prod_{p\mid Q}(1-p^{-1/2})^{-1}.
\tag{302.31}
\]

Again `p_i\ge i+1`, so the last product is at most

\[
\exp\!\left(C\sum_{i\le O(L)}i^{-1/2}\right)
\le \exp(C\sqrt L)=N^{o(1)}.
\tag{302.32}
\]

Thus (302.31) is power-small because `X\ge N^\xi`. Combining the two ranges and requesting enough spare logarithms in (302.26) proves (302.27). `\square`

This lemma is not an AP average over the Goldbach target. It is a one-variable Möbius estimate inside the exact zero-mode factorization.

---

## 4. Quantitative zero-mode ledger

Route111/125 gives

\[
A\ge N^{1/2}L^{-B_0}.
\tag{302.33}
\]

Choose fixed cutoffs

\[
\boxed{G=D=N^{1/16}.}
\tag{302.34}
\]

### 4.1 Small gcd and small coprime divisor

Suppose

\[
g\le G,\qquad d\le D.
\]

The `r` variable in (302.17) has scale

\[
\frac{A}{gd}
\ge N^{3/8}L^{-B_0}.
\tag{302.35}
\]

Moreover

\[
Q=gd\le N^{1/8}.
\tag{302.36}
\]

Hence Lemma 302.A applies to (302.19). For every fixed `J`,

\[
|A_{g,d}(u)|\ll_J L^{-J}.
\tag{302.37}
\]

Together with (302.25),

\[
\sum_{d\le D}\frac{|A_{g,d}K_{g,d}|}{d^2}
\ll_J
2^{\omega(g)}L^{-J+C_3}
\sum_{d\ge1}\frac{2^{\omega(d)}}{d^2}
\ll_J2^{\omega(g)}L^{-J+C_3}.
\tag{302.38}
\]

### 4.2 Small gcd, large coprime divisor

For `d>D`, use only the trivial harmonic bound for `A_{g,d}` and (302.25). Since `2^{\omega(d)}\le\tau(d)` and

\[
\sum_{d\ge1}\frac{\tau(d)}{d^{3/2}}
=\zeta(3/2)^2<\infty,
\]

one has

\[
\sum_{d>D}\frac{2^{\omega(d)}}{d^2}
\ll D^{-1/2}.
\tag{302.39}
\]

Therefore

\[
\sum_{d>D}\frac{|A_{g,d}K_{g,d}|}{d^2}
\ll 2^{\omega(g)}L^{C_4}N^{-1/32}.
\tag{302.40}
\]

### 4.3 Summing the small gcd layers

The reciprocal divisor weight has only a polynomial-log cost:

\[
\sum_{g\mid N}\frac{2^{\omega(g)}}g
\le
\prod_{p\mid N}\left(1+\frac2{p-1}\right)
\ll L^{C_5},
\tag{302.41}
\]

again by ordering the distinct prime divisors `p_i\ge i+1`. Thus all `g\le G` contribute to (302.14)

\[
\boxed{
\ll_J NL^{-J+C_6}+N^{31/32}L^{C_6}.
}
\tag{302.42}
\]

### 4.4 Large gcd layers

For `g>G`, do not expand the coprimality condition. Absolute values are now harmless because the zero-mode prefactor already supplies `1/g`. Directly from the dyadic harmonic sums and (302.21),

\[
|S_g(u)|\ll L^{C_7}2^{\omega(g)}.
\tag{302.43}
\]

Rankin's inequality gives

\[
\sum_{\substack{g\mid N\\g>G}}
\frac{2^{\omega(g)}}g
\le
G^{-1/2}
\sum_{g\mid N}\frac{2^{\omega(g)}}{g^{1/2}}.
\tag{302.44}
\]

The remaining divisor sum factors as

\[
\sum_{g\mid N}\frac{2^{\omega(g)}}{g^{1/2}}
\le
\prod_{p\mid N}\left(1+\frac2{\sqrt p-1}\right)
\le \exp(C\sqrt L)=N^{o(1)},
\tag{302.45}
\]

again using `p_i\ge i+1`. Since `G^{-1/2}=N^{-1/32}`,

\[
\boxed{
\text{large-}g\text{ zero mode}
\ll N^{31/32+o(1)}.
}
\tag{302.46}
\]

Combining (302.42) and (302.46), and absorbing the fixed weight/logarithm powers by choosing `J` larger, proves (302.1)--(302.2).

The constants `1/16` and `1/32` are deliberately nonoptimized. Any fixed cutoffs with `GD\le N^{1/2-\delta}` leave a positive-length Möbius variable; the displayed choice makes the bookkeeping transparent.

---

## 5. Fixed-N and Route126 atom audit

The argument never averages over `N`. The target enters only through:

- the divisor condition `g|N`;
- the smooth arguments `N(1-u)/(ga_0)` and `Nu/(gm_0)`;
- the harmless scalar `N` in front of (302.14).

Siebert--Wolke is applied only to the independent long Möbius variable `r` in (302.17). Its input length is `A/(gd)` and its target is ordinary one-variable summation; no Goldbach shift is being averaged.

This also does **not** violate Route126's `q=1/b=2` atom no-go. G302 does not introduce a theorem uniform under `q`- or `b`-localization, and it does not claim to estimate the full fixed-slope two-Möbius atom. It estimates only the **Poisson zero projection after Route125's exact log lift**. The nonzero frequencies still carry the fixed-target reciprocal phase, and the large-`M`/short-`f` off-zero sector remains open.

Thus the mechanism is genuinely orthogonal to the forbidden shortcut: the zero mode becomes easy because it has lost the reciprocal phase and retained a long harmonic Möbius variable, not because the original hard atom was localized and squared.

---

## 6. Consequence for Route125

Route125/G273 proves, for the nonzero frequencies, the fixed-target bound

\[
\mathcal C^{\ne0}_{A,M}(N)
\ll N^{\max(E_1,E_2)+o(1)},
\]

with

\[
E_1=\frac7{10}(\alpha+\beta)+\frac14\max(\alpha,\beta)+\frac3{20},
\qquad
E_2=\frac78(\alpha+\beta)+\frac18\max(\alpha,\beta),
\]

where `A=N^\alpha`, `M=N^\beta`. G302 does not re-prove that literature attachment; it closes only the zero-mode item in its remainder list.

Therefore, on every compact Route125 box where G273 has `E_1<1` and `E_2<1`, the **complete Poisson decomposition** is now `o(N/log N)`: nonzero modes by Route125, zero mode by (302.2).

In particular:

- `A\asymp M\asymp N^{1/2}` is completely controlled at this transformed-box level;
- on `\alpha+\beta=1`, the full Route125 interval `2/5<\alpha,\beta<3/5` has no zero-mode gap;
- at `A\asymp N^{1/2}`, the transformed box is complete for `M<N^{10/19-\varepsilon}`;
- the first Route125 barrier on the large-`M` side is now the **off-zero** boundary `M=N^{10/19+o(1)}`.

This is a local/dyadic theorem-interface improvement. It does not by itself prove that all remaining Route111/selector boxes lie in the Route125 positive polygon.

---

## 7. Primary-source ledger

### External theorem actually used by G302

**Hartmut Siebert and Dieter Wolke, “Über einige Analoga zum Bombierischen Primzahlsatz,” _Mathematische Zeitschrift_ 122 (1971), 327--341, Korollar 1, p. 328.**

G302 independently obtained and visually inspected the original Göttingen Digitalisierungszentrum scan; the retained page is

`outputs/G302/sources/siebert_wolke_p328.jpg`.

Korollar 1 states that for every `A>0` there is `B=B(A)>0` such that

\[
\sum_{k\le x^{1/2}/(\log x)^B}
\max_l\max_{y\le x}
\left|\sum_{\substack{n\le y\\n\equiv l\pmod k}}\mu(n)\right|
\ll \frac{x}{(\log x)^A}.
\tag{302.47}
\]

Audit points:

- **coefficient:** exactly the Möbius function `mu(n)`;
- **moduli:** averaged over all `k` up to the displayed square-root/log range;
- **residue condition:** maximum over residue classes `l`; no primitive-residue restriction appears in the corollary;
- **endpoint:** maximum over every `y<=x`;
- **uniformity:** every fixed `A>0`, with `B` depending on `A`;
- **averaging variable used by G302:** none beyond taking the single nonnegative `k=1` term of the theorem's modulus sum;
- **fixed Goldbach target:** `N` is not a theorem variable and is not averaged;
- **derived input:** taking `k=1` gives (302.26), after which Abel summation and the internally proved semigroup identity (302.28) give Lemma 302.A.

No other external analytic theorem is needed for the zero-mode estimate. The bounds for `kappa`, `2^omega`, divisor harmonic sums, and Rankin tails are proved directly above.

### Project inputs used but not re-imported as external premises

- Route111/117: the post-BV hard coordinate has `A>=N^{1/2}L^{-B_0}`.
- Route125/G273: exact log lift, gcd/Poisson setup, and the already-established nonzero-frequency BC polygon.
- Route126: localization/positive-quadraticization guardrails.
- Route124/G279: comparison showing that a different endpoint transform also has a small zero mode; G302 does not use G279's theorem in the proof.

---

## 8. Exact finite checker

`outputs/G302/check_zero_mode_algebra.py` verifies independently on finite ranges:

1. the exact vector-valued logarithmic identity behind (302.3) through `y=300`;
2. `kappa=mu*mu`, `|kappa(n)|<=2^omega(n)`, and `2^omega(n)=sum_{d|n}mu(d)^2` through `n=1000`;
3. the coprime Möbius expansion (302.15) on an `80 x 80` grid;
4. the rational identities in the zero-mode substitution (302.9)--(302.11) on 48,640 exact small solution tuples.

The preserved run output `check_zero_mode_algebra.txt` reports `PASS`. This checker is a guard against sign/gcd/change-of-variable errors; it is not evidence for the infinite analytic estimate.

---

## 9. Reusable statement

### Lemma — Route125 zero-mode deletion

Let `N` be fixed even and let a smooth Route125 dyadic block after the exact log lift have

\[
a\asymp A,\quad m\asymp M,
\qquad
AB,MF\asymp N
\]

up to fixed powers of `log N`, with

\[
A\ge N^{1/2}(\log N)^{-B_0}.
\]

Assume the smooth support stays in `mf>1` and both additive shares are macroscopic up to fixed logarithmic factors, as in Route125. Then the `h=0` term obtained by Poisson summation in `f` satisfies, for every fixed `J`,

\[
\boxed{
Z^{(0)}(N)
\ll_J N(\log N)^{-J}+N^{31/32+o(1)}.
}
\tag{302.48}
\]

The proof is pointwise in `N`. It preserves the `mu` sign until the coprime harmonic sum is estimated, uses only the `k=1` consequence of Siebert--Wolke Korollar 1, and takes absolute values on the `kappa` side only after the `d`-expansion has exposed that long Möbius sum.

Hence

\[
Z^{(0)}(N)=o(N/\log N).
\]

### Updated Route125 obstruction

After this lemma, Route125's remaining theorem-facing obstruction is:

\[
\boxed{
\text{large-}M\text{/short-}f\text{ nonzero Poisson frequencies outside the current BC polygon.}
}
\]

At `A\asymp N^{1/2}`, the first published-theorem boundary remains `M=N^{10/19+o(1)}`. G302 supplies no estimate beyond that off-zero frontier.

---

## 10. Classification

- exact zero-mode change of variables (302.14): **proved lemma**;
- exact coprime expansion (302.16): **proved lemma**;
- coprime Möbius harmonic Lemma 302.A: **proved from primary-source Siebert--Wolke Korollar 1 plus elementary convolution/tail estimates**;
- zero-mode bound (302.48): **proved lemma**;
- Route125 zero-mode barrier: **removed in the central/macroscopic post-Route111 geometry**;
- Route125 large-`M`/short-`f` off-zero barrier: **OPEN**;
- full fixed-target affine two-Möbius master core: **OPEN**;
- Goldbach conjecture: **OPEN**.
