# G377 RESULT — FS Lemma 2.4 retains signed kappa and proves a new lower-prime component

Date: 2026-08-30
Status: **POSITIVE blind source/interface audit; new literature-dependent component lemma. Goldbach OPEN.**

## Verdict

Yes — the Route146 primitive squarefree lower-prime family can retain the signed residual

\[
\kappa(r)=(\mu*\mu)(r)
\]

**inside** the Fouvry–Shparlinski cancellation before the decisive absolute value. The legal source interface is not Theorem 3.3 used as a black box. It is Fouvry–Shparlinski 2011 **Lemma 2.4 + Lemma 2.3** (and the published Corollary 2.6), one layer before the Vaughan/Theorem-3.3 maximum.

At the Route146 root scale

\[
Q=A=N^{1/2},\qquad PR=M=N^\beta,
\qquad P=N^\tau,\quad R=N^{\beta-\tau},
\]

the signed residual may be placed as the arbitrary inner coefficient in the primary double reciprocal sum by taking

\[
\ell=p,\qquad m=r,
\qquad \gamma_r=1_{r\rm\ sq.free}\kappa(r)w(r/R)(r/R)^{it}.
\]

After the outer prime set is enlarged to all integers only **after** the signed r-sum is formed, the primary lemma gives two usable averaged branches. Their fixed-power regions are

\[
\boxed{
3\beta-\frac32<\tau<2-3\beta
}
\tag{1}
\]

and

\[
\boxed{
4\beta-2<\tau<\frac32-2\beta.
}
\tag{2}
\]

Thus the proved G377 component is

\[
\boxed{
\tau\in
\left(3\beta-\frac32,\,2-3\beta\right)
\cup
\left(4\beta-2,\,\frac32-2\beta\right),
\qquad \beta<\frac7{12},
}
\tag{3}
\]
with every boundary understood with fixed positive margin.

This is a genuine improvement beyond the hostile-certified Bettin–Chandee wall `beta=10/19`.

## 1. Exact primary-source mechanism

Primary source:

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285–314, DOI `10.4064/aa150-3-5`.

Cached PDF SHA-256:

`dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.

Printed pp.294–295, Lemma 2.4 treats

\[
S(a,q,\gamma,L,M)
=\sum_{\ell\le L,(\ell,q)=1}
\left|\sum_{m\le M_\ell,(m,q)=1}
\gamma_m e_q(a\overline{\ell m})\right|
\]

for **arbitrary complex** `gamma_m`, with only `||gamma||_infinity` in the bound. This is exactly the position needed for signed `kappa(r)`.

Printed pp.295–296, Corollary 2.6 gives, for `L,M<=Q`,

\[
\sum_{q\sim Q}\max_{(a,q)=1}S
\ll \|\gamma\|_\infty Q^\varepsilon
\left(Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}\right).
\tag{4}
\]

Using instead the second branch of Lemma 2.4 and the same Lemma-2.3/Hölder step gives the equally legal companion

\[
\sum_{q\sim Q}\max_{(a,q)=1}S
\ll \|\gamma\|_\infty Q^\varepsilon
\left(Q^{5/4}L^{3/4}M^{1/2}+QL^{3/4}M\right).
\tag{5}
\]

The paper itself says immediately after Corollary 2.6 that the full Lemma 2.4 gives a series of further estimates; (5) is exactly that one-line companion.

With `L=P`, `M=R`, the four power exponents are

\[
E_{3,1}=\frac58+\frac34\beta-\frac14\tau,
\qquad
E_{3,2}=\frac12+\frac34\beta+\frac14\tau,
\]

\[
E_{2,1}=\frac58+\frac12\beta+\frac14\tau,
\qquad
E_{2,2}=\frac12+\beta-\frac14\tau.
\]

Requiring the corresponding pair to be `<1` yields exactly (1) and (2).

Each interval is nonempty exactly for

\[
\boxed{\beta<7/12.}
\]

## 2. Why this is not a black-box Theorem 3.3 insertion

Fouvry–Shparlinski Theorem 3.3, printed p.301, is the familiar average reciprocal-prime bound

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6})Q^\varepsilon.
\]

Its proof, printed pp.302–303, first forms

\[
\sum_{q\sim Q}\max_{(a,q)=1}|\widetilde S_q(a;x)|
\]

and only then applies Vaughan with

\[
\boxed{U=Q^{1/2},\qquad V=x^{1/2}Q^{-1/4}.}
\]

Therefore a residual r-family placed outside the prime sum has already lost its sign at theorem level. One cannot simply say “Theorem 3.3 also handles signed kappa(r).”

The positive result comes from stopping earlier: use the paper's Section-2 double-sum lemma directly, orient the outer variable as p and the inner signed variable as r, and then allow the source maximum/absolute value.

This also bypasses Theorem 3.3's nontrivial-Vaughan restriction `x>=Q^(3/4)`, so G377 reaches genuinely smaller peeled primes.

## 3. Exact shape beyond the BC wall

For `1/2<beta<4/7`, the intervals (1)–(2) overlap, so the G377 region is the continuous strip

\[
\boxed{
3\beta-\frac32<\tau<\frac32-2\beta.
}
\tag{6}
\]

Important checkpoints are:

\[
\beta=\frac{10}{19}:
\qquad
\boxed{\frac3{38}<\tau<\frac{17}{38}},
\]

and

\[
\beta=\frac{13}{24}:
\qquad
\boxed{\frac18<\tau<\frac5{12}}.
\]

Thus the joint mechanism remains nonempty even at the old Route139/143 `13/24` root boundary, and continues in medium-prime cells all the way to `beta<7/12`.

At `beta=4/7`, the two open intervals touch at the unproved equality line `tau=2/7`. For `4/7<beta<7/12`, the two G377 components are separated by

\[
2-3\beta\le\tau\le4\beta-2.
\]

No endpoint logarithmic saving is claimed.

## 4. p|r, coefficient norms, prime powers, and Mellin twists

The original squarefree prime peel requires `p\nmid r`. To use the source lemma, first remove this condition and then subtract the diagonal. Writing `r=ps` on the diagonal gives the absolute bound

\[
\ll N^{o(1)}QR.
\]

In both regions (1)–(2), `R<Q` with fixed power margin, so this correction is power-saving.

For squarefree r,

\[
|\kappa(r)|=2^{\omega(r)}\le\tau(r)\ll_\varepsilon R^\varepsilon.
\]

Hence the primary `l-infinity` coefficient norm costs only `N^{o(1)}`. Polylogarithmic Mellin twists have modulus one; smooth/tensor decomposition costs only powers of `log N`. Lemma 2.4 has no derivative hypothesis on the residual coefficient.

The successful argument never replaces the prime indicator by `Lambda`, so it introduces **no prime powers**. If one insists on the Vaughan route, its prime-power correction is at most `QRP^(1/2)N^{o(1)}` and is also power-saving throughout (1)–(2). The original `kappa(p^2)=1` square-part layers are outside the primitive-squarefree G377 target and are not silently claimed.

A transient exact checker verified 6,626 squarefree prime-peel local terms for `u<5000` and rechecked `kappa(p)=-2`, `kappa(p^2)=1`, `kappa(p^3)=0`.

## 5. Fixed target and modulus average

The source requires a primitive numerator. In the G377 primitive root layer the numerator is `K_j=Nj`, so the exact source conditions are

\[
\boxed{(N,q)=1,\qquad (j,q)=1.}
\]

The maximum over primitive numerators makes the estimate uniform for the fixed adversarial Goldbach target; there is no average over N.

The `mu(q)` sign and squarefree q restriction cost nothing because the source already sums the complete q-family in `L1`. Nonprimitive frequency descent `(j,q)>1` and nonreduced `(N,q)>1` layers are separate collars; G377 does not assume that the giant-prime descent argument remains valid when both P and R must stay below the descended modulus.

## 6. Combination with Route139/143 and exact remaining collars below 13/24

Route139's primitive Baker powers at `alpha=1/2` are

\[
E_{B,1}=\frac{11}{20}+\beta-\frac15\tau,
\qquad
E_{B,2}=\frac12+\beta-\frac1{12}\tau.
\]

Thus Baker legally saves, in its prime-length window, for

\[
\tau>	au_B(\beta)
:=\max\left(5\beta-\frac94,\,12\beta-6\right).
\tag{7}
\]

The two thresholds cross at `beta=15/28`.

Consequently, after combining the new G377 component with the pre-G366 Route139/143 interfaces:

- for
  \[
  \boxed{10/19<\beta<15/28,}
  \]
  the joint G377 strip overlaps Baker, and Route143 covers `P>=Q`; hence every primitive-squarefree peeled-prime cell with
  \[
  \boxed{\tau>3\beta-3/2}
  \]
  is power-saving. The only peeled-prime collar is the **very-small** region
  \[
  \boxed{\tau\le3\beta-3/2.}
  \]

- at `beta=15/28`, the G377 and Baker boundaries meet at `tau=3/7`, but the equality line has no fixed margin;

- for
  \[
  \boxed{15/28<\beta<13/24,}
  \]
  the remaining primitive-squarefree peeled-prime collars are
  \[
  \boxed{\tau\le3\beta-3/2}
  \]
  and
  \[
  \boxed{\frac32-2\beta\le\tau\le12\beta-6.}
  \]
  Above the latter Baker resumes, and Route143 handles `P>=Q`.

At and beyond `beta=13/24`, the old upper/giant fixed-power margin ends; G377 still proves medium cells up to `beta<7/12`, but does not close the whole prime-peel anatomy.

Additional collars untouched here are nonprimitive numerator layers, nonreduced gcd layers, square-part layers, and the `u=1` squarepart-only anatomy.

## Classification

The G377 joint bound is a **literature-dependent proved component lemma**: the deep input is Fouvry–Shparlinski Lemmas 2.3–2.4, and the companion averaged branch is derived directly from their stated inequalities by Hölder. It is not a Goldbach proof and not a complete Route125 exterior theorem.

**Goldbach remains OPEN.**
