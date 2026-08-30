# G412 RESULT — exact finite-depth Route166 recursion map

Date: 2026-08-30
Durable child: `goldbach-g412-260830`
Logical session: `s_3b5a521d0416afbb194b9a35`

## Verdict

**CONDITIONAL POSITIVE INTEGRATION MAP, NOT AN END-TO-END CERTIFIED DELETION. Goldbach remains OPEN.**

Route166 is certified. During the G412 run, G410's `RESULT.md` became frozen and was then imported; it gives a **mathematical PASS** for the depth-`k` all-low absolute lemma (while recording a procedural blind-fence contamination). G411 still has no output. Consequently the safe current conclusion is:

- the finite-depth low/high recursion is exact after one small early-terminal correction;
- the depth-`k` all-low branch is now a frozen mathematical PASS, independently rederived by G412;
- the principal, endpoint-diagonal and zero-frequency parts of a high-exit prefix are stable by direct rederivation;
- the decisive off-zero/noncoprime ABL–Bettin–Chandee prefix interface, including complete prefix-compatible squarefree restoration, remains **G411-pending**;
- therefore the phrase **“the `s<=R` core is gone” is still not an unconditional theorem and is never a global theorem**. Conditional only on G411, it is valid in the restricted sense described below inside the inherited Route166 theorem region.

## 1. Correct globally exact grouped recursion

For squarefree `y>1`, define

\[
A_j(c;y)=
\sum_{(q_1,\ldots,q_j):\ \prod q_i=c}
\prod_{i=1}^j
\frac{\log q_i}
{\log(y/(q_1\cdots q_{i-1}))},
\qquad A_0=1,
\]

where `c` is squarefree, `omega(c)=j`, and all `q|c` satisfy `q<=R`.

The exact depth-`k` identity is

\[
\boxed{
\begin{aligned}
\mu(y)={}&
\mu(y)1_{\{P^+(y)\le R,\ \omega(y)<k\}}\\
&+\sum_{0\le j<k}
\sum_{\substack{c\mid y\\\omega(c)=j\\P^+(c)\le R}}
\sum_{\substack{s\mid y/c\\s>R\ {
m prime}}}
(-1)^{j+1}A_j(c;y)
\frac{\log s}{\log(y/c)}\mu(y/(cs))\\
&+\sum_{\substack{c\mid y\\\omega(c)=k\\P^+(c)\le R}}
(-1)^kA_k(c;y)\mu(y/c).
\end{aligned}}
}
\tag{G412.1}
\]

The first line is an **early all-low terminal leaf** omitted from the unqualified Route167 display. Example: if `R>2`, `k=2`, `y=2`, the two displayed Route167 sums vanish although `mu(2)=-1`. An exact rational-weight checker found zero failures for (G412.1) on 1,270 finite configurations and found failures of the uncorrected formula exactly on such early terminals.

On a macroscopic Route166 cell, fixed `k` and `y>R^k` make the early term identically zero, so this correction does not change the intended application.

The identity is disjoint in **recursion-path space**, not a physical least-prime partition. Several selected high-prime terms can live on the same integer `y`.

## 2. High-exit branch and complete prefix

For a depth-`j<k` high exit, write

\[
y=cs\ell,\qquad L=c\ell.
\]

Then

\[
(-1)^{j+1}\mu(\ell)=-\mu(L),
\]

and after multiplying by the outer full-`Q_R` sign the exact local equation/coefficient are

\[
\boxed{dpb+sL=N,\qquad c\mid L,\qquad s>R,}
\]

\[
\boxed{
\mu(d)\mu(L)\log(pb)
A_j(c;sL)\frac{\log s}{\log(sL/c)}
}
\]

up to the inherited smooth factors.

For fixed `j`, `c<=R^j=N^{o(1)}` and

\[
\boxed{
\sum_{\omega(c)=j,\ P^+(c)\le R}
\frac{|A_j(c;y)|}{c}
\ll_j
\left(\frac{\log R}{\log N}\right)^j.
}
\tag{G412.2}
\]

Thus the complete prefix family is harmonic; it must not be restored as a raw `R^j` family in endpoint-sensitive pieces.

## 3. What is already stable with the prefix

The following parts can be reconstructed without the missing G411 off-zero theorem.

**Principal term.** Let `e=(c,d)`. The congruence `scm=N (mod d)` is empty unless

\[
e\mid N.
\]

If compatible, `m` is one residue class modulo `d/e`; all-residue Möbius-BV handles it. The map `d->d/(c,d)` has multiplicity at most `2^j`, and (G412.2) prevents any `R^j` loss.

**Literal endpoint diagonal.** For fixed `c`, compatible `s_1=s_2` terms put `L` in one class modulo `lcm(c,d_1,d_2)`, and

\[
\sum_{d_1,d_2\le R}
\frac1{\operatorname{lcm}(c,d_1,d_2)}
\ll_j\frac{(\log R)^3}{c}.
\]

Hence

\[
D_{\rm diag}(c)
\ll |A_j(c)|
\left(
\frac{N}{c\sqrt S}(\log N)^C(\log R)^{3/2}
+R\sqrt{N/c}(\log N)^C
\right),
\]

which remains arbitrary-log small at `S asy R` after summing `c`.

**Zero frequency.** On compatible unequal-giant-prime sectors the four centered densities are all

\[
1/(\operatorname{lcm}(c,d_1,d_2)p_1p_2),
\]

so the zero mode still cancels as `1-1-1+1`.

For off-zero hard-hard pairs the exact support compatibility is

\[
\boxed{
(c,d_1)\mid N,
\qquad(c,d_2)\mid N,
\qquad(d_1,d_2)\mid N(s_1-s_2).
}
\tag{G412.3}
\]

The last condition cannot be simplified when the target shares factors with `(d_1,d_2)`.

What is **not** yet certified is the resulting three-modulus/noncoprime Poisson–ABL/Drappeau normalization and Bettin–Chandee phase with the common prefix included. This is exactly G411's theorem-facing job. The complete prefix-compatible `s\nmid L` squarefree repair is included in that pending gate.

## 4. All-low remainder and an explicit depth choice

For the depth-`k` all-low leaf,

\[
dpb+c\ell=N,
\qquad \omega(c)=k,\quad P^+(c)\le R.
\]

For fixed `(c,d,ell)`, after removing `b=0`, at most one prime `p>sqrt N` can divide `(N-cell)/d`; `b` is then fixed. If `e=(c,d)`, the `ell` congruence is empty unless `e|N`, otherwise it is one class modulo `d/e`.

The exact harmonic estimate

\[
\sum_{d\le R}\mu^2(d)\frac{(c,d)}d
\ll 2^k(1+\log R)
\]

and the prefix symmetric sums yield

\[
\boxed{
|\mathcal C_{\rm low,k}|
\ll_k
N(\log N)^{C_*}\log R
\left(\frac{\log R}{\log N}\right)^k
+ (\log N)^{C_*}R
\left(\frac{R}{\log N}\right)^k.
}
\tag{G412.4}
\]

The second term is `N^{o(1)}` for fixed `k`. Therefore a safe explicit choice for a requested final logarithmic power `A` is

\[
\boxed{k(A)=\lceil A+C_*\rceil+3,}
\tag{G412.5}
\]

which gives

\[
\mathcal C_{\rm low,k}=O_A(N(\log N)^{-A}).
\]

G412 thus finds no hidden `R^k` restoration or `+1`-term obstruction. Before G412 freeze, G410's RESULT became frozen and independently gave a **mathematical PASS** for precisely this lemma. G410 additionally handles `y<=N^{1/4}` by an `N^{1/4+o(1)}` absolute collar and confirms the `+1` term is only `N^{o(1)}`. Its intended blind fence was technically contaminated by a grep leak, a procedural caveat preserved here.

## 5. Exact conditional residual theorem

Let `k=k(A)`. Import the frozen G410 mathematical PASS for (G412.4), and assume only that G411 certifies complete high-exit prefix stability. Then, on a fixed Route166 post-root/additive-share cell:

1. **all-low depth-k remainder:** already G410-certified deleted at arbitrary logarithmic power;
2. **first-high `s>R`, subpower `S=N^{o(1)}`:** deleted at arbitrary logarithmic power, including the literal `(R,2R]` block, with no `S/R->infinity` requirement;
3. **first-high `s=N^nu`, fixed positive power:** deleted with fixed power saving whenever
   \[
   \boxed{33\alpha+36\nu<17,
   \qquad \alpha+\nu<8/15}
   \tag{G412.6}
   \]
   with fixed margin;
4. **fixed positive-power high exits outside (G412.6): remain.** Finite-depth recursion does not enlarge the Route166/I29B polygon.

Under `alpha<=17/33-delta_1`, a uniform positive-power band may take any `nu<11 delta_1/12` with spare margin.

So, even after successful G410/G411, the correct statement is:

> the **pure all-low recursion obstruction** disappears inside the inherited Route166 theorem region.

It is **not** correct to state globally that “the `s<=R` core is gone.” The recursion of that core produces above-`R` high exits, and positive-power exits outside the I29B polygon survive. Cells outside the inherited alpha/share margins and early subpower reflected-share terminals also survive unless handled separately.

## 6. Route119 is not this branch

Route119's unresolved ordinary central corridor is

\[
17/33<\sigma_-\le\sigma_+<9/17,
\qquad
\sigma_+ +\frac{11}{12}\sigma_-\ge1.
\]

Both ordinary crossing exponents are above `17/33`. Route166 instead works on the post-root reflected branch with giant exponent `1/2<alpha<17/33` and a reflected prime/Möbius variable. The exponent regions are separated by the `17/33` wall and the arithmetic objects differ.

Therefore Route119 remains completely open after the Route166/finite-depth recursion progress. The branches must not be conflated.


### G410 procedural qualification

G410's frozen RESULT explicitly says its mathematical all-low lemma passes, but its intended blind audit was technically contaminated by a pre-provisional grep that exposed a few Route167/168 lines. G412 uses the frozen mathematical verdict and preserves this procedural caveat.

## Status matrix

| Item | G412 status |
|---|---|
| Route166 literal subpower `s>R` endpoint | **CERTIFIED input** |
| Route166 fixed-power I29B polygon | **CERTIFIED input** |
| corrected finite-depth recursion | **PROVED EXACT** |
| early terminal omission in unqualified Route167 display | **CORRECTED by G412** |
| high-exit sign/prefix equation | **PROVED EXACT** |
| principal prefix stability | **RE-DERIVED POSITIVE** |
| endpoint diagonal prefix stability | **RE-DERIVED POSITIVE** |
| zero-mode prefix stability | **RE-DERIVED POSITIVE** |
| off-zero/squarefree complete prefix stability | **OPEN / G411-PENDING** |
| all-low absolute bound | **G410 FROZEN MATHEMATICAL PASS + G412 rederivation** |
| end-to-end `s<=R` deletion | **CONDITIONAL ONLY ON G411, and only inside Route166 region** |
| fixed-power exits outside I29B | **OPEN** |
| Route119 exterior | **OPEN / DISTINCT** |
| Goldbach | **OPEN** |
