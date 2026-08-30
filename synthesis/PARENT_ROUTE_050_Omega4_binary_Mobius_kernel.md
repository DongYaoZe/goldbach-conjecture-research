# Parent Route 050 — exact Omega=4 cross-j survivor as a binary Möbius kernel; Banks–Shparlinski mismatch

Date: 2026-08-29

Status: **[exact reduction; current 2026 multiple-Möbius theorem does not directly apply]**.

## 1. Start from Route006 and Route038

Route006's exact centered high-divisor aggregate is
\[
\mathcal E_\triangle(N;\alpha)
=\sum_{\substack{k<K\\(k,N)=1}}\mu(k)D_k(N),
\qquad
K\asymp \sqrt N(\log N)^L,
\]
with
\[
D_k(N)=
\sum_{\substack{n<N-\alpha k\\ n\equiv N\pmod k}}
\Lambda(n)\mu(N-n)\log\frac{k}{N-n}
-
\frac1{\varphi(k)}
\sum_{n<N-\alpha k}
\Lambda(n)\mu(N-n)\log\frac{k}{N-n}.
\tag{1}
\]

Apply the order-5 Heath--Brown identity to the **prime-side variable** `n`, and use Route038 before individual `n_i` localization.  Fix exactly two ordered nonunit HB Möbius slots `a_1,a_2`, put
\[
A=a_1a_2,
\]
and let `R=n/A` be the residual integer.  Route038/G60 prove that residual `Omega(R)<=3` cancels exactly across `j=2,3,4,5`, while the first survivor has `Omega(R)=4` and coefficient
\[
60\mu(a_1)\mu(a_2)\log R
\]
on squarefree residual support (with the standard factorial correction for prime powers).

Therefore the squarefree `Omega(R)=4` contribution to (1) is exactly
\[
60\sum_{a_1,a_2}\mu(a_1)\mu(a_2)
\sum_{\Omega(R)=4}\log R\,
\mathcal K_{N,\alpha}(N-A R),
\tag{2}
\]
with all inherited roughness/window cutoffs retained, where
\[
\boxed{
\mathcal K_{N,\alpha}(m)
:=
\mu(m)
\sum_{\substack{k<m/\alpha\\(k,N)=1}}
\mu(k)\log\frac{k}{m}
\left(1_{k\mid m}-\frac1{\varphi(k)}\right).
}
\tag{3}
\]
The strict inequality `k<m/alpha` is exactly the triangular boundary; no rectangularization has been made.

## 2. Combine the two prime-side Möbius slots

Because after cross-j summation the external arithmetic dependence is through their product `A` (provided one retains only total-R admissible window predicates as in G60), define the ordered truncated convolution
\[
\boxed{
c_U(A):=
\sum_{\substack{a_1a_2=A\\1<a_i\le U}}
\mu(a_1)\mu(a_2).
}
\tag{4}
\]
It is a truncated `mu*mu`, i.e. a `1/zeta(s)^2`-type coefficient rather than two unrelated bounded sequences.

For every admissible total-residual weight `beta_4(R)` (rough `Omega(R)=4`, total two-block window, etc.), the survivor takes the compact form
\[
\boxed{
\mathcal E_{2,4}(N)
=
60\sum_A c_U(A)
\sum_R\beta_4(R)(\log R)\,
\mathcal K_{N,\alpha}(N-A R).
}
\tag{5}
\]
This is the current sharp parent-facing endpoint after the exact positive-m cross-j cancellation.

## 3. Physical part of the kernel

If `m` is squarefree and `k|m`, put `h=m/k`.  Then
\[
\mu(m)\mu(k)=\mu(h),
\qquad
\log(k/m)=-\log h.
\]
Hence the progression/physical part of (3) is
\[
-\sum_{\substack{h\mid m\\h>\alpha\\(m/h,N)=1}}
\mu(h)\log h.
\tag{6}
\]
Ignoring the already-separated nonprimitive local sector, this is precisely the Route006 high-divisor derivative coefficient
\[
\sum_{\substack{h\mid m\\h>\alpha}}\mu(h)\log(1/h).
\]
Thus the outer progression Möbius sign has disappeared completely; the surviving sign is on the **complementary high divisor** `h`.

The mean part is different.  With
\[
J_N(m)=
\sum_{\substack{k<m/\alpha\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m},
\]
Route006/Huang--Li Lemma 1 gives, away from the negligible small-complement range,
\[
J_N(m)=-\mathfrak S(N)+O_A((\log N)^{-A}).
\tag{7}
\]
Therefore the centered kernel is schematically
\[
\mathcal K_{N,\alpha}(m)
=H_{>\alpha}(m)+\mathfrak S(N)\mu(m)+\text{superlog error},
\tag{8}
\]
where `H_{>alpha}` denotes the exact squarefree high-divisor Möbius-log sum.

Equation (8) makes the parity content explicit: the endpoint needs cancellation in a fixed-reflection Möbius-type kernel, not another support-density logarithm.

## 4. Important variable-separation correction: G54 is not this pair

G54's canonical Wu cell uses
\[
d=pr\mid m=N-n
\]
as an ordered **high divisor of the complement**, with residual cofactor `m/d`.

By contrast, the two values `a_1,a_2` in (2)--(5) divide the **prime-side HB argument** `n`.  Consequently
\[
(a_1,a_2)\quad\text{and}\quad(p,r)\text{ of G54}
\]
are not the same factor pair and live on opposite sides of the reflection `n+(N-n)=N`.

Therefore G54's exact residual-P1 zero cannot simply be multiplied into the Route038 coefficient `mu(a_1)mu(a_2)`.  Any useful Wu-to-Route006 transport must be built on the **complement-side kernel (6)/(8)** before Cauchy/absolute values; identifying the two pairs would double-count/misassign prime factors.

## 5. Banks--Shparlinski 2026: close in spirit, wrong geometry

Banks--Shparlinski, *Multiple sums with the Möbius function*, QJM 77 (2026), Theorem 2.1, studies
\[
\sum_{f(n_1)+g(n_2)+\wp(n_3)=M}
 u_{n_1}v_{n_2}\mu(n_1n_2n_3),
\tag{9}
\]
where `f` and `g` are separately injective single-variable maps and `wp` is a one-variable bracket polynomial.  They obtain arbitrary logarithmic cancellation when all three variables have the required ranges.  Their Section 7.6 explicitly states that the degeneration to the binary case (`H=1` in their model) remains out of reach and is Chowla-like.

The Route050 physical equation before summing the divisor is
\[
A R+k h=N,
\tag{10}
\]
and after collapsing either product it is a **binary additive equation between two structured products**.  There is no representation of `AR` as
\[
f(A)+g(R)
\]
with `f,g` separately single-variable maps, nor of `kh` as a one-variable polynomial while `k` remains free.  Fixing `A` or `k` collapses (10) to a two-variable/binary problem; taking one of Banks--Shparlinski's two long additive variables to be a singleton makes their bound no better than the relevant trivial scale.

Thus Theorem 2.1 and the logarithmically-small-third-variable Section 7.6 do **not** directly estimate (5) or (10).  The mismatch is structural, not merely an exponent mismatch.

## 6. What a genuinely new theorem would look like

A direct endpoint theorem can now be stated without HB bookkeeping noise.  One sufficient form is: for the Route038 ranges and total-residual windows,
\[
\boxed{
\sum_A c_U(A)
\sum_R\beta_4(R)(\log R)\,
\mathcal K_{N,\alpha}(N-A R)
=o\!\left(\frac{N}{\log^2N}\right)
}
\tag{11}
\]
uniformly for every sufficiently large even `N`.

A still more local input would estimate the physical bilinear equation (10) and its Motohashi-centered mean together, preserving the `c_U(A)` sign and the complementary-divisor Möbius sign `mu(h)`.

The key novelty required beyond Banks--Shparlinski is cancellation for a **fixed target binary additive equation of two multiplicative products**, with one product carrying a truncated `mu*mu` coefficient and the complementary product carrying a Möbius derivative/divisor coefficient.

## 7. Status

- cross-j coefficient and `Omega=4` first survivor: **proved/audited by G60**;
- compression of the two HB Möbius slots into `c_U`: **exact algebra** under G60's allowed total-R localization;
- kernel formula (3), physical simplification (6), mean approximation (7): **exact/Route006 sourced**;
- direct identification with G54's `d=pr`: **refuted; different sides of the reflection**;
- Banks--Shparlinski Theorem 2.1 directly closes Route050: **refuted by theorem geometry**;
- endpoint estimate (11): **open**;
- Goldbach conjecture: **open**.

No Lean/lake command was used.
