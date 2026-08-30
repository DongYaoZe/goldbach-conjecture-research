# G510 RESULT — quantifying Bourgain–Garaev Theorem 13 and an explicit later-literature G489 tensor cell

## Classification

**CORRECTED POSITIVE.** Two distinct conclusions survive the hostile audit.

1. **Bourgain–Garaev Theorem 13 itself still does not yield a numerical exponent from its printed/cited constant chain.** After correcting one exponent typo in its use of Theorem 1, all of the Hölder/energy bookkeeping can be made explicit for `n=3`, but the cited Bourgain multilinear lemma contains an absolute constant `C_B` with no numerical value. A safe conditional lower bound is
   \[
   \boxed{
   \eta_{BG13}(\varepsilon,3)
   >
   \frac{(\varepsilon/48)^{3C_B}}
        {(2\lceil 2/\varepsilon\rceil)^3}
   }
   \tag{G510.1}
   \]
   for sufficiently large prime modulus. Thus the exact BG13 blocker is now isolated: **the unknown numerical value of `C_B`**, plus ineffective/unspecified thresholds hidden in `o(1)` factors. The latter affect the starting modulus, not the displayed power exponent.

2. **A later explicit replacement does certify a numerical post-`9/16` G489 tensor–CRT component.** Macourt–Petridis–Shkredov–Shparlinski (2020), Theorem 6.1, has the required arbitrary bounded unary-weight interface. Applied after G489's full residual residue split to the three inverse translated intervals, together with the interval multiplicative-energy bound, it gives the strict Route200 deletion polygon
   \[
   \boxed{68\beta+69\rho<39.}
   \tag{G510.2}
   \]
   Inside the inherited G489 anatomy
   \[
   \frac9{16}<\beta<\frac7{12},
   \qquad
   0\le \rho\le 2\beta-1,
   \tag{G510.3}
   \]
   this is nonempty and genuinely post-wall. For example
   \[
   \boxed{
   \beta=\frac{113}{200},\qquad
   \rho=\frac1{200}
   }
   \tag{G510.4}
   \]
   is certified. Its surplus after paying the exact G489 Route200 deficit is
   \[
   \boxed{\frac{47}{31200}}
   \tag{G510.5}
   \]
   in the `N`-exponent, before the harmless `o(1)` losses. Hence, for sufficiently large fixed adversarial `N`, one may reserve (for example) half that margin and retain a fixed power saving.

This is a **component theorem**, not a proof of all Route213 residual cells and not a proof of Goldbach.

---

## 1. Exact G489 theorem-facing geometry

G489 works on the Route205/G471/Route213 giant-prime/tiny-residual Type-III cell
\[
q=pr\asymp N^{1/2},
\qquad
p\asymp N^{1/2-\rho}\text{ prime},
\qquad
r\asymp N^\rho,
\]
with
\[
0\le\rho\le\lambda:=2\beta-1,
\qquad
\frac9{16}<\beta<\frac7{12},
\]
and a Type-III factorization
\[
n=d\ell k\asymp N^\beta,
\qquad
 d,\ell,k\asymp T=N^{\beta/3}.
\]

Full tensor residue splitting modulo `r` writes each short variable in a fixed residue class. On each residue triple the `r`-phase is constant and the giant-prime phase is a three-inverse prime-field phase on translated intervals of common length
\[
K\asymp \frac Tr=N^{\beta/3-\rho}.
\tag{G510.6}
\]
The fixed Route200 coefficients remain arbitrary bounded **unary** weights on those three intervals. Summing over residue triples by their actual block volumes restores the original `T^3` volume and does not create an `r^{1/2}` or `r^3` loss.

G489's direct Route200 deficit is
\[
\boxed{
\Delta_{200}(\beta)=\frac{16\beta-9}{24}.
}
\tag{G510.7}
\]
Thus a prime-field relative saving `p^{-\eta}` deletes this component whenever
\[
\eta(1/2-\rho)>\Delta_{200}(\beta).
\tag{G510.8}
\]

---

## 2. Bourgain–Garaev Theorem 13: exact source chain

The local primary TeX source is the cached arXiv source

`outputs/G418/sources/bourgain_garaev_1211.4184.ungz`

for Bourgain–Garaev, *Sums of Kloosterman sums in prime fields and their applications* / arXiv:1211.4184. Its Theorem 13 states, in the notation needed here, that if intervals `I_j` satisfy
\[
|I_1|\cdots |I_n|>p^{1/2+\varepsilon},
\]
then for arbitrary `|\alpha_j|\le1` one has a relative power saving
\[
W_n<p^{-\eta}\prod_j|I_j|
\]
for some `\eta=\eta(\varepsilon,n)>0`.

The proof reduces, after harmless interval refinements, to
\[
p^{\varepsilon/(2n)}<N_j<p^{1/2},
\qquad
p^{1/2+\varepsilon}<N_1\cdots N_n<2p^{1/2+\varepsilon},
\tag{G510.9}
\]
and chooses
\[
k=\lceil 2/\varepsilon\rceil
\tag{G510.10}
\]
(up to the floor/ceiling notation difference between versions). Applying Hölder `n` times gives
\[
W_n^{(2k)^n}
\le
(N_1\cdots N_n)^{(2k)^n-2k}
\sum_{\lambda_1,\dots,\lambda_n}
T_1(\lambda_1)\cdots T_n(\lambda_n)
 e_p(a\lambda_1\cdots\lambda_n).
\tag{G510.11}
\]
Set
\[
\gamma_j(\lambda)=\frac{T_j(\lambda)}{N_j^{2k}}.
\]
Then `||\gamma_j||_1\le1`. The two remaining ingredients are:

- Bourgain–Garaev Theorem 1, controlling the reciprocal additive energy `J_{2K}`;
- Bourgain's 2009 multilinear lemma, quoted as their Lemma 1.

No other hidden prime-field theorem enters the nontrivial exponent in Theorem 13.

---

## 3. A source-level exponent typo in the printed proof

Bourgain–Garaev Theorem 1 says, for a fixed positive integer `K`,
\[
J_{2K}
<
\left(
 |I|^{2K^2/(K+1)}+\frac{|I|^{2K}}p
\right)|I|^{o(1)}.
\tag{G510.12}
\]

In Theorem 13, `\sum_\lambda T_j(\lambda)^2` is a `J_{4k}` quantity, so one must put `K=2k` in (G510.12). The first exponent is therefore
\[
\frac{2(2k)^2}{2k+1}
=
\frac{8k^2}{2k+1}
=
4k-2+\frac{2}{2k+1}.
\tag{G510.13}
\]
The printed/arXiv Theorem 13 proof instead writes
\[
4k-2+\frac{1}{2k+1}.
\tag{G510.14}
\]
So (G510.14) is stronger than what its own Theorem 1 supplies by a factor `N_j^{-1/(2k+1)}`.

This is a real typo, but **not fatal**. Using the correct weaker exponent (G510.13) still leaves a fixed entropy margin because `k\asymp 1/\varepsilon`.

Define
\[
a_k:=\frac{4k}{2k+1}=2-\frac{2}{2k+1}.
\tag{G510.15}
\]
Then, after dividing by `N_j^{4k}` and absorbing an arbitrarily small Theorem-1 `o(1)` loss,
\[
\sum_\lambda \gamma_j(\lambda)^2
\ll
N_j^{-a_k+o(1)}+p^{-1+o(1)}.
\tag{G510.16}
\]
Since `N_j<p^{1/2}` and `a_k<2`, the `p^{-1}` term is no larger than the first term at the exponent level.

---

## 4. Quantifying every exponent in Theorem 13 except Bourgain's absolute constant

Now specialize to `n=3`, and assume `0<\varepsilon\le1`. Choose the `o(1)` allowance in (G510.16) so that, for sufficiently large `p`,
\[
\sum_\lambda\gamma_j(\lambda)^2
\le
N_j^{-a_k+\varepsilon/8}.
\tag{G510.17}
\]
This use of “sufficiently large” can be made for each fixed `k,\varepsilon`; the numerical threshold is not printed because Theorem 1 itself is stated with `N^{o(1)}` / an unspecified constant `c(k;\tau)`.

From `N_j>p^{\varepsilon/6}`,
\[
\|\gamma_j\|_2
\le
p^{-(a_k-\varepsilon/8)\varepsilon/12}.
\tag{G510.18}
\]
Also
\[
\prod_{j=1}^{3}\|\gamma_j\|_2
\le
p^{-(1/2+\varepsilon)(a_k-\varepsilon/8)/2}.
\tag{G510.19}
\]
Because `k=\lceil2/\varepsilon\rceil`, one has
\[
a_k>2-\varepsilon/2.
\]
Consequently the safe explicit choice
\[
\boxed{\delta_0=\varepsilon/16}
\tag{G510.20}
\]
satisfies both hypotheses of Bourgain–Garaev Lemma 1:
\[
\|\gamma_j\|_2<p^{-\delta_0},
\qquad
\prod_j\|\gamma_j\|_2<p^{-1/2-\delta_0}.
\tag{G510.21}
\]
The exact rational inequalities were checked independently for the worst allowed range `0<\varepsilon\le1`.

Their Lemma 1, citing Bourgain 2009, gives
\[
\delta'>(\delta_0/n)^{C_B n}
\tag{G510.22}
\]
for an **absolute constant `C_B`**. For `n=3` and (G510.20),
\[
\delta'>(\varepsilon/48)^{3C_B}.
\tag{G510.23}
\]
Finally, (G510.11) must be taken to the `(2k)^3`-th root, so the theorem-facing saving is
\[
\eta_{BG13}
=\frac{\delta'}{(2k)^3}.
\]
This proves the conditional explicit lower bound (G510.1).

### What is and is not effective here

There are two different non-explicit phenomena and they should not be conflated.

1. **Theorem 1 / interval-energy `o(1)` constants.** The proof uses multiplicative-energy/divisor-type estimates, including the Ayyad–Cochrane–Zheng input quoted as
   \[
   (|I_1||I_2|)^{1+o(1)}.
   \]
   For fixed desired exponent loss these can be absorbed once `p` is sufficiently large. They make the starting threshold `p_0(\varepsilon)` non-numerical in the source as written, but they do not remove the fixed exponent in (G510.1).

2. **Bourgain's multilinear constant `C_B`.** This constant occurs *inside the power exponent itself* in (G510.22). The Bourgain–Garaev paper gives no numerical value. Bourgain's 2010 primary restatement of the prime-field theorem again records `\delta'>(\delta/r)^{Cr}` with an unspecified absolute `C`. Therefore the printed/cited chain does not determine a numerical `\eta_{BG13}`.

Thus it would be invalid to choose a convenient value of `C_B` and advertise a numerical G489 endpoint.

---

## 5. What a numerical `C_B` would have bought

This calculation isolates the blocker sharply.

Take, for example,
\[
\rho=\frac1{16},
\qquad
\varepsilon_{BG}=\frac14.
\]
At the old wall `\beta=9/16`, the G489 entropy ratio is
\[
\frac{\beta-3\rho}{1/2-\rho}
=
\frac67
>
\frac34
=
\frac12+\varepsilon_{BG},
\]
so there is a fixed source margin.

Here `k=8`, and (G510.1) would give
\[
\eta_C
=
\frac{(1/192)^{3C_B}}{4096}.
\tag{G510.24}
\]
For `\rho=1/16` and `\beta=9/16+t`, the G489 tensor threshold is
\[
\eta_{\rm tensor}=\frac{32t}{21}.
\]
Hence, if a finite numerical `C_B` were supplied, every sufficiently small
\[
0<t<\frac{21}{32}\eta_C
\tag{G510.25}
\]
would be an explicit post-wall interval. For instance the safer choice `t=(21/64)\eta_C` would retain a factor-two margin.

So the missing number `C_B` is not cosmetic: it is exactly the number that prevented G489 from turning its qualitative BG13 theorem into a printed numerical endpoint.

---

## 6. Later explicit replacement: Macourt–Petridis–Shkredov–Shparlinski 2020

The literature search found a stronger route that avoids the unknown Bourgain constant.

Macourt, Petridis, Shkredov and Shparlinski, *Bounds of Trilinear and Trinomial Exponential Sums*, SIAM J. Discrete Math. 34 (2020), 2124–2136, arXiv:2003.03493, Theorem 6.1, treats
\[
S(\mathcal X,\mathcal Y,\mathcal Z;\alpha,\beta,\gamma)
=
\sum_{x\in\mathcal X}\sum_{y\in\mathcal Y}\sum_{z\in\mathcal Z}
\alpha_x\beta_y\gamma_z e_p(xyz)
\]
with arbitrary bounded unary weights and, when `Y\le p^{1/2}`, proves
\[
|S|
\lesssim
p^{1/4}X^{3/4}Y^{21/26}Z^{1/2}
E^\times(\mathcal Z)^{1/8}.
\tag{G510.26}
\]
Here `\lesssim` is the paper's `p^{o(1)}` convention.

This interface is legal for G489: after fixing residue classes modulo `r`, the three variables enter as inverses of translated intervals, and the inherited Route200 coefficients are still arbitrary bounded unary weights.

For one translated interval `I` of length `K`, set `\mathcal Z=I^{-1}`. Multiplicative energy is invariant under inversion:
\[
E^\times(I^{-1})=E^\times(I),
\]
because
\[
x^{-1}y^{-1}=z^{-1}t^{-1}
\iff xy=zt.
\]
Since throughout the G489 range
\[
K^2<p
\tag{G510.27}
\]
(the inequality is automatic from `\beta<7/12<3/4` and `\rho\ge0`), the interval multiplicative-energy estimate quoted in Bourgain–Garaev gives
\[
E^\times(I)\le K^{2+o(1)}.
\tag{G510.28}
\]
Putting `X=Y=Z=K` in (G510.26),
\[
|S|
\le
p^{1/4+o(1)}K^{30/13}.
\tag{G510.29}
\]
Relative to the trivial block volume `K^3`, this is
\[
\boxed{
K^3\,p^{1/4+o(1)}K^{-9/13}.
}
\tag{G510.30}
\]
The theorem condition `K\le p^{1/2}` is also automatic in the whole inherited `\beta<7/12` range.

---

## 7. Exact restored exponent and new post-wall polygon

Substitute
\[
K=N^{\beta/3-\rho},
\qquad
p=N^{1/2-\rho}
\]
into the relative factor in (G510.30). The prime-field theorem supplies the `N`-power saving
\[
\boxed{
 g_{2020}(\beta,\rho)
 =
 \frac{9}{13}\left(\frac\beta3-\rho\right)
 -\frac14\left(\frac12-\rho\right)
 =
 \frac{3\beta}{13}-\frac18-\frac{23\rho}{52}.
}
\tag{G510.31}
\]
There is no residual restoration loss: G489's actual-volume residue summation restores the full Type-III volume exactly.

To delete the direct Route200 packet one needs
\[
g_{2020}(\beta,\rho)>\Delta_{200}(\beta).
\]
Using (G510.7) and (G510.31),
\[
 g_{2020}-\Delta_{200}
 =
 \frac14-\frac{17\beta}{39}-\frac{23\rho}{52}.
\]
Multiplying by `156`, the exact strict condition is
\[
\boxed{68\beta+69\rho<39.}
\tag{G510.32}
\]
This is (G510.2).

Useful boundary data:

- at `\rho=0`,
  \[
  \beta<\frac{39}{68}=0.573529\ldots,
  \]
  so the numerical extension past `9/16` has width
  \[
  \frac{39}{68}-\frac9{16}=\frac3{272};
  \]
- at the wall `\beta=9/16`, the explicit theorem permits
  \[
  \rho<\frac1{92};
  \]
- this is a small-`\rho` component, not the whole Route213 residual range.

The old BG13 entropy condition is no longer needed for this explicit replacement; nevertheless (G510.32) lies well inside the easy size regime needed for the inverse-interval energy estimate.

---

## 8. Explicit positive-power witness

Choose
\[
\boxed{
\beta=\frac{113}{200}=0.565,
\qquad
\rho=\frac1{200}=0.005.
}
\]
Then
\[
68\beta+69\rho
=
\frac{7753}{200}
=38.765<39,
\]
and the inherited Route213 residual ceiling is
\[
\rho\le 2\beta-1=\frac{13}{100},
\]
so the cell is structurally allowed.

The residue-block length and giant-prime scale are
\[
K=N^{11/60},
\qquad
p=N^{99/200},
\]
and indeed `K^2<p`.

The 2020 theorem contributes
\[
g_{2020}=\frac{33}{10400},
\]
while
\[
\Delta_{200}=\frac1{600}.
\]
Their difference is
\[
\boxed{
\frac{33}{10400}-\frac1{600}
=
\frac{47}{31200}>0.
}
\tag{G510.33}
\]
Thus after all G489 tensor restoration and the Route200 deficit, the component has an extra factor
\[
N^{-47/31200+o(1)}.
\]
For sufficiently large `N`, reserving half the margin gives an honest fixed power, for example
\[
N^{-47/62400}.
\]
This is the requested **explicit numerical post-`9/16` tensor–CRT cell**.

---

## 9. Comparison with the explicit bounds already tested in G489

G489 had already checked two older explicit trilinear inputs after the same tensor residue split:

- Bourgain–Garaev's older explicit trilinear bound, producing the condition
  \[
  69\beta+41\rho<34,
  \]
  which fails already at `\beta=9/16,\rho=0`;
- Petridis–Shparlinski's earlier explicit weighted trilinear bound, producing
  \[
  11\beta+9\rho<6,
  \]
  which also fails at the wall.

The 2020 Theorem 6.1 is materially different because it retains the multiplicative energy `E^\times(\mathcal Z)` and the G489 theorem sets are inverse intervals, for which that energy is almost minimal. Exploiting this extra structure is what changes the answer from G489's previous negative explicit certificate to (G510.32).

Kerr–Macourt's 2019/2021 multilinear theorem has a broader weight class but its main theorem starts at `n\ge4`; it is not a three-variable replacement for the G489 block. The 2020 theorem above already has exactly the required three-variable unary interface.

No newer source found in the targeted search was needed to improve (G510.32).

---

## 10. Fixed-target and component guardrails

Nothing in G510 averages the Goldbach target `N`. The new input is applied inside the already-fixed G489 tensor block for one fixed adversarial even target.

The following G489 structures are inherited unchanged:

- the exact signed Möbius/`\kappa` coefficients;
- the full tensor residue split modulo `r`;
- the material-frequency Poisson normalization;
- zero/principal components, which are not swallowed into the trilinear theorem;
- the exceptional `p\mid Nh` sector, already isolated by G489;
- the actual-volume summation over residue triples;
- component-versus-whole scope.

The new theorem proves only that the **direct Route200 tensor component** is power-small in the strict polygon (G510.32), subject to the inherited anatomy (G510.3). It does not prove that every Route213 residual cell has a usable small residual, and it does not close the rest of the Goldbach argument.

---

## 11. Source audit summary

Primary/project sources checked:

1. `00_RESEARCH_PROTOCOL.md`.
2. `tasks/G510.md` and Batch 14 manifest.
3. `outputs/G489/RESULT.md` and `TRACE.md` for the tensor-CRT geometry and exact Route200 deficit.
4. Bourgain–Garaev arXiv primary TeX cached at `outputs/G418/sources/bourgain_garaev_1211.4184.ungz`, especially Theorem 1, Lemma 1, and Theorem 13 proof.
5. Ayyad–Cochrane–Zheng, *J. Number Theory* 59 (1996), via the exact cited multiplicative-energy interface recorded in the Bourgain–Garaev source.
6. J. Bourgain, *Multilinear exponential sums in prime fields under optimal entropy condition on the sources*, GAFA 18 (2009), through the exact lemma statement quoted by Bourgain–Garaev and Bourgain's 2010 primary restatement, both retaining an unspecified absolute `C`.
7. S. Macourt, G. Petridis, I. D. Shkredov, I. E. Shparlinski, *Bounds of Trilinear and Trinomial Exponential Sums*, SIAM J. Discrete Math. 34 (2020), arXiv:2003.03493, Theorem 6.1.
8. G. Petridis–I. E. Shparlinski (2017/2019) and B. Kerr–S. Macourt (2019/2021) for interface comparison.

Independent exact rational ledgers verified:

- corrected `J_{4k}` exponent;
- the safe `\delta_0=\varepsilon/16` Bourgain-lemma input;
- conditional formula (G510.1);
- G489 entropy example at `\rho=1/16,\varepsilon=1/4`;
- the 2020 relative exponent (G510.31);
- equivalence of the deletion inequality to `68\beta+69\rho<39`;
- witness `(113/200,1/200)` and surplus `47/31200`.

---

## Final verdict

The answer to G510 is therefore sharper than “the constants are unavailable.”

- **BG13 itself:** numerically non-effective at the exponent level because the Bourgain multilinear constant `C_B` is unspecified. The corrected conditional exponent is (G510.1). There is also a nonfatal exponent typo in the printed BG13 proof.
- **Later literature:** yes, there is an explicit replacement with the required arbitrary bounded unary coefficient interface. After exploiting the inverse-interval multiplicative energy, it certifies
  \[
  \boxed{68\beta+69\rho<39}
  \]
  for the G489 direct tensor–CRT Route200 component.
- **Concrete post-wall cell:** `(\beta,\rho)=(113/200,1/200)` with strict exponent surplus `47/31200`.

\[
\boxed{\text{Goldbach remains open.}}
\]
