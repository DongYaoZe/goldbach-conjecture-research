# G1063 RESULT — small-composite two-prime H4 commutator theorem

Date: 2026-09-02  
Task: `G1063`  
Durable logical session: `s_9bdfb4e89f6e377076137c3f`  
Durable LWS child: `goldbach-g1063-260901`

## Executive verdict

\[
\boxed{\textbf{REQUESTED UNIFORM FIXED-LOG BACKGROUND-STABLE TWO-PRIME COMMUTATOR THEOREM NOT PROVED.}}
\]

G1063 does not delete the complete small-composite-`q` H4 family. It does, however, sharpen G1005 in three exact ways.

1. **The second toggle removes the standalone affine/logarithmic defect exactly.**  For a fixed background assignment of the other target primes and two distinct primes `p,r|q`, write the four complete zero-extended physical coefficients after removing only the explicit logarithmic factor as `K_00,K_10,K_01,K_11`. If
   \[
   L_U:=\log(e_Uk_2),\qquad a:=\log p,\qquad b:=\log r,
   \]
   then the exact mixed physical Walsh block is
   \[
   \boxed{
   L_U(K_{00}-K_{10}-K_{01}+K_{11})
   +a(K_{11}-K_{10})+b(K_{11}-K_{01}).
   }
   \tag{1063.1}
   \]
   There is no independent `ab`, `log p`, or `log r` remainder. In particular, if the complete non-logarithmic physical coefficient is transfer-covariant on the four corners, the mixed commutator is exactly zero. This is the complete-coefficient form of G1005's ratio-flat affine cancellation.

2. **The reduced determinant/reflection arithmetic is background-stable under the two toggles.**  Fix squarefree `q=de`, an arbitrary legal assignment of all primes of `q` except `p,r`, and toggle `p,r` between `d` and `e`. Across all four corners,
   \[
   q,\quad k_2,\quad E_1,\quad n_2,\quad c_2
   \]
   are unchanged. Consequently the later G681/Route331/Route345/G708/G729 determinant variables built from the reduced equation
   \[
   k_2E_1+an_2=c_2
   \]
   are unchanged on matched reduced states. In particular `g,h,s,M`, `P=akgh`, the descended reflection target, and after G834 the fixed-master target and root step are common to the four-corner packet. Thus the root/reflection lattice itself is not the intrinsic second-order defect.

3. **A new absolute tail deletion reduces the mixed theorem to a polylog-prime composite core.**  Using G948's per-state reciprocal envelope and the fixed-target divisor count, for every requested final logarithmic precision `A` there is a fixed `B_A` such that all composite squarefree `q|c` with
   \[
   q<H_A,\qquad \omega(q)\ge2,\qquad P^+(q)\ge L^{B_A},\qquad L:=\log N,
   \]
   are `O_A(XYL^{-A})` after the complete fixed logarithmic restoration, without using any surviving Mobius/Walsh/kappa/root-number sign. Hence the unresolved two-prime commutator theorem may be restricted to the family in which **every prime divisor of `q` is polylogarithmically small**.

The remaining obstruction is now sharper than in G1005. After exact cell transport and full restoration, the G672 ratio-survivor inequality is toggle-covariant and internal factor-cell boundaries telescope. What remains is the mixed transport defect of the **complete physical coefficient**: the parent ratio/support boundary and any assignment dependence of the retained localizer, one-count, kappa/orientation/root-number and outer physical coefficient. No frozen theorem gives a negative logarithm for this mixed defect at one fixed adversarial target.

The obstruction is already visible for the fixed layer `q=6`. The two ratio shifts are `2 log 2` and `2 log 3`, both fixed nonzero distances. G609 smoothness/BV bounds therefore do not make the second finite difference tend to zero with `N`; equivalently G1005's material-frequency multiplier for `q=6` is nonzero at fixed material frequencies. This is an architecture no-go for a smoothness-only proof, not a lower bound for the true H4 arithmetic.

Therefore the weakest sufficient successor theorem is:

> **Polylog-background two-prime physical H4 theorem.** For every fixed `B`, every squarefree `q|c` with `1<q<H_A`, `omega(q)>=2`, and every prime divisor of `q` at most `L^B`, every pair of distinct `p,r|q`, and every legal background assignment of the remaining target primes, retain the complete zero-extended physical coefficient before positivity, including ratio integration, parent support, exact one-count, Mobius/kappa/orientation/root-number chronology and the matched fixed-master reflection arithmetic. Prove uniformly
> \[
> |\Delta_p\Delta_r A_q(U)|\ll \frac{Y}{q}L^{-A_*}
> \]
> with arbitrarily large fixed `A_*` after the fixed legal smooth/restoration budget is specified.

By G1005's exact two-prime reduction and divisor restoration, this theorem would delete the entire remaining small-composite-`q` family.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Protocol and frozen dependency gate

G1063 is not marked STRICT BLIND. The task/protocol and the exact predecessor chain needed for the mixed commutator were read directly. Positive frozen inputs were verified read-only with matching SHA-256 sidecars:

```text
G609   40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364
G672   60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966
G681   2403bf398d40d3713ae31e738cc6ab6f55ab36795d1a603735b65c7c58c44a4d
G708   d76b1e6d9966d6664f689048d2e0ff0d8448c9305d2b0b7df06528b2c2419994
G729   61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370
G834   48ab1c7801a7caa15163e9402d5e3c1a96621b7551fb22ac5c8e11459eff251b
G885   6dc6e32c27c72abc02fa7e762165662afc12f8b802ef39ddef6a3dfcc161b449
G947   d8fd2d669c142441a0fe7781342d75150599a6f487b8a641598976d902235f27
G948   e6b7ae90a1d4cfaac19f3b7b34b9adb65fb3486e6ad69fb8fd8aaababc1db450
G1004  3443b1b73ba597fa6dd467b9b5c0309221291067c2dae86d1a9ea881af335f14
G1005  60f51fa67027e3085d95455aca3da6780f802e1f1d9b14fac3de452af3ca11db
```

Protocol SHA-256:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Task SHA-256:

`690e08e4af6d60a881e449d14154cdf303603f27a7ca8ccb705ccfe9d36cdb59`.

No external theorem is used positively in the new G1063 lemmas. The new statements are exact finite-difference algebra, direct dependency transport through frozen project variables, and elementary fixed-target divisor bookkeeping. Hence no new literature correction/withdrawal dependency is introduced.

The target remains one fixed sufficiently large adversarial even `N`; no target averaging occurs.

---

## 2. Four-corner physical packet and sign chronology

Fix a squarefree target-gcd product

\[
q=de\mid c,
\qquad 1<q<H_A,
\qquad \omega(q)\ge2,
\]

a legal background assignment `U` of the primes in `q` other than two distinct primes `p,r`, and orient the two toggles so that adjoining a prime to the Boolean subset means moving that prime from the `d` side to the `e` side.

G672 writes each corner as

\[
E=d_SE_1,\qquad k=e_Sk_2,\qquad n=qn_2,\qquad c=qc_2,
\tag{1063.2}
\]

with the same reduced equation

\[
\boxed{k_2E_1+an_2=c_2.}
\tag{1063.3}
\]

The surviving target-gcd Walsh sign is `mu(e_S)`. G1005 forms the top-Walsh block before positivity and uses that sign exactly once. G1063 does the same. The already-spent `mu(d)^2=1` is never revived. The residual `mu(E_1)mu(n_2)`, inherited `mu(u)`, primitive-collapse sign and all kappa/orientation/root-number/Liouville information remain inside the complete physical coefficient.

Missing physical corners are represented by coefficient zero, as in G1004/G1005. Therefore support and hard-cell boundary terms are not discarded.

**Classification:** frozen exact input + exact zero-extension convention.

---

## 3. Exact second-order logarithmic Leibniz identity

Let `K_00,K_10,K_01,K_11` be the complete integrated physical coefficients at the four corners after removing only the explicit `log(e_S k_2)` and the outer Walsh sign. Every `K` still contains all support/localizer/one-count/kappa/root-number/reflection data.

Put

\[
L_U=\log(e_Uk_2),\qquad a=\log p,\qquad b=\log r.
\]

The four logarithms are

\[
L_U,\quad L_U+a,\quad L_U+b,\quad L_U+a+b.
\]

With the G1005 mixed-difference sign convention,

\[
\begin{aligned}
\Delta_p\Delta_r A_q(U)
={}&L_UK_{00}-(L_U+a)K_{10}-(L_U+b)K_{01}\\
&+(L_U+a+b)K_{11}.
\end{aligned}
\tag{1063.4}
\]

Collecting terms proves (1063.1):

\[
\boxed{
\Delta_p\Delta_r A_q(U)
=L_U\Delta_p\Delta_r K
+a(K_{11}-K_{10})+b(K_{11}-K_{01}).
}
\tag{1063.5}
\]

Consequences:

- if all four `K` are equal, the mixed block is exactly zero;
- a degree-one logarithmic coefficient has zero pure second Boolean derivative;
- unlike the first-order `q=p` problem, there is no standalone `-log p` term surviving when the physical coefficient is covariant;
- nevertheless first and mixed differences of the physical coefficient remain, so (1063.5) is not itself a smallness theorem.

For a common ratio profile, (1063.5) is exactly equivalent to G1005's repeated finite-difference formula for the affine-times-profile function `G(x)`.

**Classification:** new `proved_lemma / exact algebra`.

---

## 4. Background-stable covariance of the reduced determinant/reflection core

The prime-transfer map moves one target prime between `d` and `e` while preserving `q=de`. From (1063.2), every corner has the same

\[
(k_2,E_1,n_2,c_2).
\]

This argument does not use `q=p`; an arbitrary frozen assignment of the other primes of `q` is harmless.

G681 and the later Route331/Route345/G708/G729 chronology begins from the descended reduced equation. The Plancherel pair

\[
E'=E+ar,\qquad n'=n-kr
\]
there uses the descended variables, i.e. the common reduced `E_1,k_2,n_2` with notation suppressed. Therefore matched internal states have the same

\[
g,h,s,M,\qquad P=akgh,
\]

the same descended reflection target `2c_2`, and the same root step. G834's master lift then multiplies by the same common `q` at every corner, so the fixed master target `2c` and master root step are also common.

Thus G1004's correction to G947 extends to the complete background-stable two-toggle cube:

\[
\boxed{\text{matched reduced determinant/reflection arithmetic is four-corner covariant.}}
\tag{1063.6}
\]

This does **not** assert equality of the complete physical coefficients. Parent support/localizer data and any one-count/kappa/root-number dependence not proved to be a function only of the reduced state remain inside `K`.

**Classification:** new `proved_lemma` from exact dependency chronology of frozen inputs.

---

## 5. Ratio gate and cell-boundary transport

G1004 proves for one toggle that G672's survivor inequality transports exactly when the physical factor scale is moved with the state. The same calculation is background-independent.

Indeed, moving `p` from `d` to `e` changes

\[
(d,e,E_0)\mapsto(d/p,ep,E_0/p),
\]
while `q=de` and hence `Y/q` stay fixed. Both sides of the ratio inequality acquire the same factor `p^{-2}`. Iterating for `r` gives exact four-corner compatibility.

Therefore the G672 ratio-survivor gate itself is not a mixed boundary defect.

Likewise, if a parent ratio weight is partitioned into smooth cells, restoring the complete partition telescopes internal cell boundaries. Zero extension still leaves the translated **parent physical support**. Under two toggles this produces the ordinary mixed translation boundary of the parent weight. No frozen estimate shows that the symmetric-difference/mixed-boundary mass under the fixed shifts `2log p,2log r` is `L^{-delta}`.

**Classification:** exact compatibility + remaining boundary obstruction.

---

## 6. Smoothness-only mechanism fails already at q=6

Take `q=6`, `p=2`, `r=3`. The ratio shifts are

\[
2\log2,\qquad 2\log3,
\]
fixed nonzero numbers independent of `N`.

G609 supplies fixed-polylog smooth/BV seminorms for the legal ratio class, not a shrinking support scale. Hence a generic smooth profile may have a fixed nonzero second finite difference across these two shifts. Equivalently, G1005 computes for `q=pr` the material-frequency multiplier

\[
C_{pr}(\tau;k_2)=4i(\log p)(\log r)\tau+O((1+\log k_2)\tau^2)
\]
near zero, and it is nonzero at fixed material frequencies.

Thus the implication

\[
\text{smooth/BV + small composite }q
\Longrightarrow L^{-\delta}\text{ mixed commutator}
\]

is false as a theorem-design mechanism. Any actual gain must use the retained physical arithmetic/sign structure or a genuinely new coefficient-specific transport theorem.

This is not a counterexample to H4: the actual H4 `K` is not an arbitrary smooth profile.

**Classification:** sharp architecture obstruction inherited from G1005 and strengthened by (1063.5)--(1063.6).

---

## 7. New large-prime-factor deletion inside the small-composite family

G948 gives, after fixing the legal physical logarithmic restoration exponent `C_phys`, an absolute envelope of the form

\[
\ll XY L^{C_{\rm phys}}
\sum_{q\mid\operatorname{rad}(c)}\frac{2^{\omega(q)}}q
\tag{1063.7}
\]
for complete assignment states; restricting to the small-composite survivor only makes this smaller.

Let `P>=2` and restrict to squarefree `q|c` containing at least one prime divisor `p>=P`. By the union bound,

\[
\begin{aligned}
\sum_{\substack{q\mid\operatorname{rad}(c)\\P^+(q)\ge P}}
\frac{2^{\omega(q)}}q
&\le
\sum_{\substack{p\mid c\\p\ge P}}
\frac{2}{p}
\prod_{\substack{\ell\mid c\\\ell\ne p}}
\left(1+\frac2\ell\right)\\
&\le
2\prod_{\ell\mid c}\left(1+\frac2\ell\right)
\sum_{\substack{p\mid c\\p\ge P}}\frac1p.
\end{aligned}
\tag{1063.8}
\]

As in G1005,

\[
\prod_{\ell\mid c}\left(1+\frac2\ell\right)
\le (1+\log|c|)^2\ll L^2.
\tag{1063.9}
\]

As in G1004, because the fixed row target is polynomially bounded,

\[
\sum_{\substack{p\mid c\\p\ge P}}\frac1p
\le \frac{\log|c|}{P\log P}
\ll \frac{L}{P\log P}.
\tag{1063.10}
\]

Combining,

\[
\boxed{
\sum_{\substack{q\mid\operatorname{rad}(c)\\P^+(q)\ge P}}
\frac{2^{\omega(q)}}q
\ll \frac{L^3}{P\log P}.
}
\tag{1063.11}
\]

Choose `P=L^{B_A}` with

\[
B_A>A+C_{\rm phys}+4.
\]
Then the complete family in (1063.11), and therefore its `1<q<H_A`, `omega(q)>=2` subfamily, contributes

\[
\boxed{O_A(XYL^{-A}).}
\tag{1063.12}
\]

No Mobius/Walsh/kappa/root-number sign is used. All those signs remain available on the surviving all-polylog-prime core.

**Classification:** new `proved component theorem / absolute deletion`.

---

## 8. Exact remaining theorem target

After (1063.12), fix a large enough constant `B` for the desired final precision. It suffices to control squarefree

\[
1<q<H_A,\qquad \omega(q)\ge2,\qquad p\mid q\Rightarrow p<L^B.
\]

For any two distinct `p,r|q`, any background assignment `U`, and the complete physical scalar before positivity, prove

\[
\boxed{
|\Delta_p\Delta_r A_q(U)|
\ll \frac{Y}{q}L^{-A_*}
}
\tag{1063.13}
\]

uniformly with enough fixed spare logarithms.

G1005 then gives

\[
\mathcal H_q
=\sum_U(-1)^{|U|}\Delta_p\Delta_r A_q(U),
\]
and pays the background signs only after the pair theorem. Its divisor restoration

\[
\sum_{q\mid c}\frac{2^{\omega(q)}}q\ll L^2
\]
then makes the complete small-composite family arbitrary-log negligible.

Equation (1063.5) shows exactly what (1063.13) must beat: a mixed physical transport defect plus two first-difference defects weighted by `log p,log r`. Equation (1063.6) removes the reduced reflection lattice from the list of intrinsic moving objects, but no current frozen theorem controls the remaining complete coefficient defect.

**Status:** OPEN.

---

## 9. Claim ledger

| Claim | G1063 status |
|---|---|
| G1005 exact reduction of every composite Walsh block to two-prime mixed commutators | frozen proved input |
| standalone first-order logarithmic defect survives a second exact toggle | **NO** |
| exact complete-coefficient identity (1063.5) | **NEW PROVED LEMMA** |
| matched reduced determinant/reflection core is background-stable across the four corners | **NEW PROVED LEMMA** |
| G672 ratio survivor itself creates an unmatched two-toggle boundary | **NO** |
| internal factor-cell boundaries survive complete restoration | **NO; they telescope to parent support translation** |
| parent support/localizer/one-count/kappa/root-number mixed defect is fixed-log small | **OPEN** |
| smoothness alone gives fixed-log saving for `q=6` | **NO / architecture obstruction** |
| small-composite states with `P^+(q)>=L^B` are arbitrary-log negligible | **NEW PROVED COMPONENT THEOREM** |
| remaining mixed theorem may be restricted to all-polylog-prime `q` | **YES** |
| complete small-composite-`q` family deleted | **OPEN** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing promotion statement

> **G1063 small-composite sharpening.** G1005's second-order target is genuinely cleaner than the first-order prime collar: on a fixed background assignment, the complete four-corner logarithmic block satisfies `Delta_p Delta_r A = L_U Delta_p Delta_r K + (log p)(K_11-K_10)+(log r)(K_11-K_01)`, so the degree-one `log(e k_2)` coefficient has no standalone second-order defect and the block vanishes exactly for a transfer-covariant physical coefficient. Moreover the G1004 dependency correction extends to arbitrary background: all four corners have the same `q,k_2,E_1,n_2,c_2`, hence the descended determinant/reflection core and fixed-master root lattice are common. G672's ratio-survivor condition is also exactly transport-covariant after natural cell-scale transport. The unresolved object is therefore narrower: the mixed transport of the complete parent support/localizer/one-count/kappa/root-number coefficient. Fixed `q=6` shows that O(1)-scale ratio shifts and smoothness alone cannot yield `log^{-delta}N`. Independently, G948's `1/q` envelope plus fixed-target large-prime-divisor counting gives `sum_{P^+(q)>=P}2^{omega(q)}/q << L^3/(P log P)`, so for every requested precision all small-composite states containing a target prime `>=L^B` are absolutely negligible. The remaining theorem only needs all-polylog-prime composite `q`. It is not presently proved. H4 and Goldbach remain open.

\[
\boxed{\textbf{G1063: exact second-order cleanup + new large-prime-factor tail deletion; requested commutator closure remains OPEN.}}
\]
