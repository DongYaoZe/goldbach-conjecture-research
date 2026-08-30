# G343 RESULT — matched-shift prime-pair main does not cancel under selector signs

Date: 2026-08-30

Classification: **negative main-term recombination certificate / proved local lemma + finite exact countercheck.** No Goldbach closure.

## Verdict

Within Route137, opening **only** the prime pair
\[
\Lambda(N-gau)\Lambda(N-gau-g\ell)
\]
does **not** produce a Hardy--Littlewood main that is annihilated by the outer selector/Möbius signs.

There are two precise ways to state the surviving main.

1. At finite local-prime cutoff `z`, the honest prime-pair local model is a positive periodic multiplier which must remain **inside** the exact signed selector sum. After summing all `g,a,b,u,v` decompositions back together, it is exactly
   \[
   \boxed{
   \mathcal M_{z,h}(N)
   :=\sum_y \nu_R(y)\nu_R(y+h)
   \Lambda^{\rm loc}_z(N-y)\Lambda^{\rm loc}_z(N-y-h),
   }
   \tag{G343.1}
   \]
   where
   \[
   \Lambda^{\rm loc}_z(m)
   :=\prod_{p\le z}\frac{p}{p-1}\,1_{p\nmid m}.
   \tag{G343.2}
   \]
   There is no coefficientwise zero identity in (G343.1).

2. If one makes the **additional nontrivial equidistribution step** of replacing the local multiplier by its unweighted Hardy--Littlewood density, then the hard atom `g=a=b=1` leaves
   \[
   \boxed{
   \mathfrak S(\ell)
   \sum_u a_R(u)a_R(u+\ell)W(u),
   \qquad
   a_R(u)=\mu(u)1_{P^-(u)>R},
   }
   \tag{G343.3}
   \]
   not zero. This is a rough two-point Möbius/Chowla correlation. Averaging `ell` does not kill the factor `mathfrak S(ell)`; its local mean is positive, and for `g=1` its truncated mean is **exactly 1**.

Thus the proposed simplification

> prime-pair main + exact selector signs = 0

is false as an algebraic/main-term recombination principle. The prime-pair main merely exposes a different form of the same matched Hardy--Littlewood--Chowla obstruction. Current theorems do not provide the prime-pair error at Route137's polylogarithmic shift range, and the remaining selector main is not small enough by known averaged-Chowla estimates to meet Route131's required logarithmic scale.

Goldbach remains open.

---

## 1. Exact Route137 cell and its affine prime pair

Route137 starts from
\[
C_h(N)=\sum_y\nu_R(y)\nu_R(y+h)
\Lambda(N-y)\Lambda(N-y-h),
\tag{G343.4}
\]
with
\[
\nu_R=b_R*a_R,
\qquad
b_R(s)=\mu(s)1_{s\le R},
\qquad
a_R(u)=\mu(u)1_{P^-(u)>R}.
\]
After differencing and only then opening the selector,
\[
C_h(N)=
\sum_{g\mid h}\sum_{ga,gb\le R}^{*}\mu(a)\mu(b)
T_{g,a,b,h/g}(N),
\tag{G343.5}
\]
where `*` contains the pairwise-coprime restrictions and, writing `h=g ell`,
\[
bv-au=\ell.
\tag{G343.6}
\]
The common Möbius sign has already cancelled exactly:
\[
\mu(ga)\mu(gb)=\mu(a)\mu(b).
\]

Fix one admissible cell `(g,a,b,ell)`. Since `(a,b)=1`, choose the unique `u_0 mod b` with
\[
a u_0\equiv-\ell\pmod b,
\]
and put
\[
u=u_0+bn,
\qquad
v=v_0+an,
\qquad
v_0=\frac{a u_0+\ell}{b}.
\tag{G343.7}
\]
The two von Mangoldt arguments become two affine forms of the **same slope**
\[
L_1(n)=N-ga u_0-gabn,
\qquad
L_2(n)=L_1(n)-g\ell.
\tag{G343.8}
\]
Thus the relevant prime-pair gap is `g ell` and the common slope is `gab`.

---

## 2. Proved local-factor lemma for one Route137 cell

For a prime `p`, let `rho_p` be the number of residue classes `n mod p` for which
\[
p\mid L_1(n)L_2(n).
\]
The local Hardy--Littlewood density is
\[
\sigma_p=
\frac{1-\rho_p/p}{(1-1/p)^2}.
\tag{G343.9}
\]
Using the pairwise coprimality of `g,a,b` and `(ab,ell)=1`, the cases are exact.

### 2.1 Primes not dividing the slope

If `p` does not divide `gab`, each form has one root. They coincide iff `p|g ell`, hence
\[
\rho_p=
\begin{cases}
1,&p\mid g\ell,\\
2,&p\nmid g\ell.
\end{cases}
\tag{G343.10}
\]
This is the ordinary prime-pair local factor for gap `g ell`.

### 2.2 Primes dividing `g`

If `p|g`, then
\[
L_1(n)\equiv L_2(n)\equiv N\pmod p.
\]
So the cell is locally impossible if `p|N`; otherwise `rho_p=0`.

### 2.3 Primes dividing `a`

If `p|a`, then
\[
L_1(n)\equiv N,
\qquad
L_2(n)\equiv N-g\ell\pmod p.
\]
The cell is locally impossible if `p|N(N-g ell)`; otherwise `rho_p=0`.

### 2.4 Primes dividing `b`

From `a u_0=-ell mod b`, if `p|b` then
\[
L_1(n)\equiv N+g\ell,
\qquad
L_2(n)\equiv N\pmod p.
\]
The cell is locally impossible if `p|N(N+g ell)`; otherwise `rho_p=0`.

In particular, because the Goldbach target `N` is even, admissibility forces
\[
2\nmid gab,
\qquad
2\mid\ell.
\tag{G343.11}
\]
Together with the odd-prime conditions, a convenient exact admissibility statement is
\[
(gab,N)=1,
\quad
(a,N-g\ell)=1,
\quad
(b,N+g\ell)=1,
\quad
2\mid\ell.
\tag{G343.12}
\]

Let `mathfrak S(h)` denote the ordinary two-prime singular series for gap `h`. On an admissible cell, comparison of (G343.9) with the ordinary local factors gives the exact formal Euler product
\[
\boxed{
\mathfrak S_{g,a,b,\ell}(N)
=
\mathfrak S(g\ell)
\prod_{p\mid g}\frac{p}{p-1}
\prod_{p\mid ab}\frac{p}{p-2}.
}
\tag{G343.13}
\]
All primes in the displayed products are automatically odd. If any condition in (G343.12) fails, the local series is zero.

**Status:** (G343.9)--(G343.13) are `proved_lemma`, by direct residue counting. `local_main_checker.py` verifies the finite-prime version exactly for several admissible and inadmissible cells.

The important sign fact is immediate: whenever the cell is admissible, the prime-pair local factor is **positive**. It supplies no alternating sign capable of automatically cancelling `mu(a)mu(b)`.

---

## 3. The matched-shift singular series has positive, not zero, mean

Define the truncated ordinary prime-pair series
\[
\mathfrak S_z(h)
=
\prod_{p\le z}
\frac{1-\rho_p(h)/p}{(1-1/p)^2},
\qquad
\rho_p(h)=1+1_{p\nmid h}.
\tag{G343.14}
\]
Let
\[
P(z)=\prod_{p\le z}p.
\]
Averaging `ell` over a complete period modulo `P(z)` gives an exact product calculation:
\[
\boxed{
\frac1{P(z)}\sum_{\ell\bmod P(z)}
\mathfrak S_z(g\ell)
=
\prod_{\substack{p\le z\\p\mid g}}\frac{p}{p-1}.
}
\tag{G343.15}
\]
Indeed, for `p not dividing g`, the event `p|ell` has probability `1/p`; averaging the collision factor `p/(p-1)` and the generic factor `p(p-2)/(p-1)^2` gives exactly `1`. For `p|g`, the collision factor is always `p/(p-1)`.

Consequently, for the first hard atom `g=1`,
\[
\boxed{
\frac1{P(z)}\sum_{\ell\bmod P(z)}\mathfrak S_z(\ell)=1.
}
\tag{G343.16}
\]
Thus **averaging the matched shift does not cancel the prime-pair main**. It normalizes it to a positive mean. Since Route137's `g` is squarefree, once `z` exceeds every prime factor of `g`, the right-hand side of (G343.15) is exactly `g/phi(g)`, not zero.

This exact finite-prime identity is stronger for the present audit than merely citing a mean-value theorem: there is no hidden negative local main waiting to pair with the selector signs.

---

## 4. Exact selector recombination of the finite local prime main

To avoid assuming an unproved prime-pair asymptotic, use the finite local model (G343.2). Its pair product is
\[
\mathcal L_{z,h}(m)
:=\Lambda_z^{\rm loc}(m)\Lambda_z^{\rm loc}(m-h)
=
\prod_{p\le z}\left(\frac p{p-1}\right)^2
1_{p\nmid m(m-h)}.
\tag{G343.17}
\]
For an unweighted affine progression its exact average modulo `P(z)` is the corresponding truncated singular series.

Now insert only (G343.17) in place of the two Lambdas in Route137, while leaving every selector coefficient untouched. Because `nu_R=b_R*a_R` is an exact coefficient identity, summing all selector decompositions back together gives
\[
\boxed{
\sum_{g\mid h}\sum_{ga,gb\le R}^{*}\mu(a)\mu(b)
\mathcal M_{z;g,a,b,h/g}(N)
=
\sum_y\nu_R(y)\nu_R(y+h)\mathcal L_{z,h}(N-y).
}
\tag{G343.18}
\]
This is simply the same exact push-forward identity as Route131, with the prime pair replaced by its finite local density.

Equation (G343.18) answers the task's recombination question directly:

> **The signed selector summation does not cancel the prime-pair local main. It recombines to a selector-pair autocorrelation with a positive local prime weight.**

Nothing in the exact convolution identity sets the right-hand side to zero.

There is an important guardrail here. One may **not** replace `mathcal L_{z,h}(N-y)` inside (G343.18) by the unweighted scalar `mathfrak S_z(h)` merely because its average over an unrestricted residue class is that scalar. The weights `nu_R(y)nu_R(y+h)` are arithmetic and correlated with the same small-prime residue classes. Pulling the scalar outside requires a genuine selector-compatible distribution theorem; it is not a main-term identity.

---

## 5. First surviving hard atom

For `g=a=b=1`, Route137 contains
\[
\sum_u a_R(u)a_R(u+\ell)
\Lambda(N-u)\Lambda(N-u-\ell).
\tag{G343.19}
\]
The honest local main is
\[
\boxed{
\mathcal M^{\rm hard}_{z,\ell}(N)
=
\sum_u a_R(u)a_R(u+\ell)
\mathcal L_{z,\ell}(N-u).
}
\tag{G343.20}
\]
For `z<=R`, the rough selector forces `u` and `u+ell` to avoid every prime `p<=z`. There is therefore no small-prime Möbius sign left that could cancel the nonnegative local factor in (G343.20); the only possible cancellation comes from the remaining Möbius parity of primes greater than `R`.

If a further prime-pair equidistribution theorem justified replacing the local multiplier by its scalar Hardy--Littlewood mean, then (G343.20) would become the formal residual
\[
\boxed{
\mathfrak S(\ell)
\sum_u\mu(u)\mu(u+\ell)
1_{P^-(u(u+\ell))>R}\,W(u),
}
\tag{G343.21}
\]
for the inherited smooth/dyadic support `W`.

Equation (G343.21) is **not zero** by any selector identity. It is precisely a rough averaged-Chowla object, now multiplied by the positive prime-pair singular series.

This is the smallest residual main that G343 freezes.

---

## 6. Exact finite noncancellation certificate

`outputs/G343/local_main_checker.py` uses only Python's standard library and exact rational arithmetic.

For the finite selector `R=5`, target `N=102`, shift `h=2`, and local-prime cutoff `z=11`, it computes
\[
\sum_y\nu_5(y)\nu_5(y+2)\mathcal L_{11,2}(102-y)
=\boxed{\frac{17787}{256}},
\tag{G343.22}
\]
and on the hard rough atom
\[
\sum_y a_5(y)a_5(y+2)\mathcal L_{11,2}(102-y)
=\boxed{\frac{5929}{64}}.
\tag{G343.23}
\]
Both are nonzero.

The checker also verifies (G343.15) exactly for several `z,g`, and verifies the cell local-factor formula (G343.13) against direct enumeration modulo the finite primorial.

These finite calculations are **not evidence for an asymptotic**. Their role is narrower and rigorous: they disprove any proposed universal algebraic identity saying that exact selector/Möbius signs automatically annihilate the local prime-pair main.

---

## 7. Primary theorem interfaces: why the residual is not currently accessible at the needed scale

### 7.1 Matomäki--Radziwiłł--Tao prime-pair average

Primary cached source:

- K. Matomäki, M. Radziwiłł, T. Tao, *Correlations of the von Mangoldt and higher divisor functions I. Long shift ranges*, `outputs/G112/sources/mrt_hl/correlations-repaired.tex`, arXiv:1707.01315 / Proc. Lond. Math. Soc. 118 (2019).

Their **Theorem 1.3** (source label `unav-corr`), item (i), gives
\[
\sum_{X<n\le2X}\Lambda(n)\Lambda(n+h)
=\mathfrak S(h)X+O_{A,\varepsilon}(X\log^{-A}X)
\]
for all but `O(H log^{-A}X)` shifts in a window of length `H`, provided
\[
\boxed{H\ge X^{8/33+\varepsilon}}.
\]
The averaging variable is the **prime-pair shift h**. Route137 has `h,ell` only polylogarithmic in `N`, while the prime-position variable is macroscopic. Thus this theorem cannot supply the required prime-pair opening. Its Goldbach item (iv) instead averages the target `N`, which is explicitly forbidden here because G343 keeps one adversarial fixed even `N`.

### 7.2 Lichtman--Teräväinen Hardy--Littlewood--Chowla average

Primary cached source:

- Jared Duker Lichtman and Joni Teräväinen, *On the Hardy--Littlewood--Chowla conjecture on average*, `outputs/G112/sources/lichtman_teravainen/main.tex`, arXiv:2111.08912.

**Theorem 1.2** (source label `thm_hybrid`) reaches
\[
H\ge(\log X)^{\ell+\varepsilon}
\]
for correlations containing `k>=1` Möbius factors and `ell>=1` von Mangoldt factors, with averaged bound
\[
\ll HX\frac{\log\log H}{\log H}.
\]
However its forms have one common orientation `n+fixed shift`; all shifts besides the one averaged parameter are fixed. In the Route137 hard atom, writing the Möbius pair in the `u` orientation makes the prime pair
\[
N-u,\quad N-u-\ell
\]
reflected with slope `-1`; reversing the variable fixes the prime orientation but reflects the Möbius pair instead. The growing intercept `N` therefore cannot be put into the printed fixed-shift HLC theorem while preserving multiplicativity of the Möbius argument. So this theorem is **no-match** for (G343.19).

### 7.3 Averaged Chowla after formally extracting the prime main

Primary cached source:

- K. Matomäki, M. Radziwiłł, T. Tao, *An averaged form of Chowla's conjecture*, `outputs/G112/sources/mrt_chowla/Chowla.tex`, arXiv:1503.05121, Theorem `main` and Theorem `elliott-thm`.

For `k=2`, **Theorem 1.2** (source label `main`) gives
\[
\sum_{1\le h\le H}
\left|\sum_{n\le X}\mu(n)\mu(n+h)\right|
\ll
HX\left(\frac{\log\log H}{\log H}
+rac1{\log^{1/3000}X}\right),
\tag{G343.24}
\]
and the source explicitly notes that the same argument works with Möbius in place of Liouville. The more general **Theorem 1.7** (source label `elliott-thm`) allows fixed affine coefficients, with an `A^2` loss.

The hard rough coefficient `a_R` is multiplicative and agrees with Möbius on all primes above `R`. Since the project's
\[
R=\exp((\log\log(3N))^3)
\]
is far below the Vinogradov--Korobov prime range used in the source's pretentious-distance lower bound, the same nonpretentious mechanism remains available in principle for a **pure** rough-Möbius two-point average.

But this does not close G343:

- for `H=(log N)^K`, the relative saving `loglog H/log H` is only of order
  \[
  \frac{\log\log\log N}{\log\log N},
  \]
  far weaker than the `log^{-2-2 delta}N` scale required by Route131;
- the singular-series/local-prime multiplier in (G343.20) is not removed by this pure Chowla theorem;
- general Route137 cells have affine coefficients `a,b` growing up to the subpower cutoff, whereas the printed Elliott estimate pays polynomially in the coefficient bound and cannot simply be summed over the entire growing family.

Hence even **granting** a legal prime-main extraction, the surviving main is not theorem-accessible at the required quantitative scale.

---

## 8. Frozen residual main and what a useful new theorem would need

The rigorous finite-local residual is
\[
\boxed{
\mathcal M_{z,h}(N)
=
\sum_y\nu_R(y)\nu_R(y+h)
\mathcal L_{z,h}(N-y).
}
\tag{G343.25}
\]
The first irreducible cell is (G343.20). Under a future theorem that genuinely separates the prime-pair local density from the rough selector, this projects to the simpler but still open main (G343.21).

A useful new theorem would have to do more than average the Hardy--Littlewood singular series. It must give, at fixed adversarial `N` and polylogarithmic `H`, enough cancellation in the **same moving shift** across the reflected prime local factor and the selector pair, or prove a selector-compatible prime-pair asymptotic whose main is then accompanied by a rough-Chowla estimate with at least the logarithmic strength needed by Route131.

This is a Hardy--Littlewood--Chowla-strength matched moving-coefficient theorem, not an ordinary averaged-prime-pair main-term calculation.

---

## 9. Final classification

- Route137 affine parameterization `(u,v)=(u0+bn,v0+an)`: **EXACT**.
- Cell prime-pair local factor (G343.13), including parity and `N`-local obstructions: **PROVED LEMMA**.
- Truncated matched-shift singular-series mean (G343.15): **PROVED EXACTLY**.
- Hard-atom mean at `g=1` equals zero: **REFUTED**; it equals `1` at every finite local cutoff.
- Exact selector sum annihilates the finite local prime main: **REFUTED** by the recombination identity (G343.18) and exact finite countercheck (G343.22).
- Legal factorization `prime main = S(h) × selector autocorrelation` without a selector-residue theorem: **NOT PROVED / ILLEGAL AS AN IDENTITY**.
- Formal first residual after such a factorization: rough Chowla main (G343.21): **OPEN**.
- MRT 2019 averaged prime-pair theorem at Route137 polylog shifts: **NO-MATCH (shift range too long)**.
- Lichtman--Teräväinen polylog HLC theorem for the reflected fixed-`N` geometry: **NO-MATCH (orientation/growing intercept mismatch)**.
- MRT averaged Chowla sufficient for Route131 scale after prime-main extraction: **NO; quantitative saving far too weak and full growing affine family not covered**.
- Goldbach conjecture: **OPEN**.
