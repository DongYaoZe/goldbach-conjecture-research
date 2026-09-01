# G873 RESULT — hostile duplicate and optimization of G823 divisor component deletion

Date: 2026-09-01  
Logical session: `s_62496c28e984dda3e91f68c8`

## Verdict

\[
\boxed{\textbf{G823 PRIME--PRIME DIVISOR FRONTIER HOSTILE-CERTIFIED AND SOURCE-PARAMETER OPTIMAL}}
\]

and, independently,

\[
\boxed{\textbf{NEW MARKED COMPLEMENTARY-PRIME COMPONENT DELETION FROM THE SAME BOURGAIN--GARAEV PRIMARY SOURCE.}}
\]

Starting from the frozen exact M2 coherent divisor shell and directly reading Bourgain--Garaev's published primary source, G873 independently verifies G823's component theorem:

\[
D=Q^\delta,\qquad E=Q^{1-\delta},\qquad H=Q^\eta,\qquad P=Q^\beta,
\qquad \beta=\frac{1+\eta}{2},\qquad \frac17<\eta<\frac16,
\]

with `P^2=QH`. The direct prime--prime reciprocal theorem deletes every compact shell

\[
\boxed{\delta<1-\frac{\eta}{3}},
\]

equivalently every shell with

\[
\boxed{E>H^{1/3}}
\]
by a fixed power. At the literal top shell `D\asymp Q`, the theorem still supplies only `H^{-1/2}` against a required `H^{-1}`, leaving the exact power deficit

\[
\boxed{H^{1/2}}.
\]

G873 strengthens the audit in two ways.

First, it optimizes **all source parameters** `k_1,k_2>=1` in Bourgain--Garaev's prime--prime corollary. The result is exact: `k_1=k_2=1` is the unique choice giving strict power saving on the equal M2 prime lengths. Every choice with some `k_i>=2` is power-critical or worse. Hence G823's frontier is not merely the frontier of a convenient parameter choice; it is the optimal frontier available from that printed prime--prime corollary on the exact `P,P` shell.

Second, the same Bourgain--Garaev paper contains the stronger source-legal prime/almost-prime reciprocal corollary. Restore the complementary divisor inside the coherent phase, write

\[
 e=t\ell,
\]

where `ell` is a marked prime divisor in a dyadic range

\[
\ell\asymp R=Q^\rho,
\qquad t\asymp E/R,
\]

and fix `d,h,t` and all small lift/descendant indices. The exact coherent phase is then

\[
\boxed{
 e_d\!\left(A_{d,t,N}\,h\,\overline{p_1p_2\ell}\right),
}
\]

with a unit numerator. Bourgain--Garaev's `cor:doubleKloostWithAlmostPrimes` applies literally to `(p_1,p_2,ell)` because its coefficient `beta(q;r)` is allowed to depend jointly on the large prime and the small prime. The physical `1/phi(e)` coefficient factorizes as

\[
\frac1{\phi(e)}=\frac1{\phi(t)}\frac1{\ell-1};
\]

on `ell\asymp R`, the factor `R/(ell-1)` is bounded, so it is absorbed into the theorem coefficient, while `1/phi(t)` is restored afterwards. The fixed Route125 tensor decomposition supplies the required separated prime coefficient and permits all remaining dependence to sit in the allowed joint coefficient.

Put

\[
E=Q^\xi,\qquad R=Q^\rho,\qquad 0<\rho\le\xi\le\frac\eta3.
\]

The optimized source choice is again `k_1=k_2=1`, and the restored marked-prime component has power scale

\[
\boxed{
Q^{\,2+(\eta-3\xi-\rho)/2+o(1)}.
}
\]

Therefore every compact marked-prime component satisfying

\[
\boxed{\rho>\eta-3\xi}
\]

is fixed-power negligible. In physical variables this is

\[
\boxed{
R>\frac{H}{E^3}.
}
\]

Choosing the largest prime factor of the squarefree complementary divisor gives the clean component theorem

\[
\boxed{
P^+(e)>\frac{H}{E^3}
\quad\Longrightarrow\quad
\text{that divisor component is fixed-power deleted.}
}
\]

This strictly penetrates G823's survivor collar. In particular, on the component where `e` itself is prime (`rho=xi`), the critical equation is

\[
4\xi=\eta,
\]

so every compact prime-complement shell

\[
\boxed{E>H^{1/4}}
\]

is deleted. At the M2 endpoint values this improves the prime-complement divisor frontier from

\[
\delta<\frac{20}{21}\quad\text{to}\quad\delta<\frac{27}{28}
\qquad(\eta=1/7),
\]

and from

\[
\delta<\frac{17}{18}\quad\text{to}\quad\delta<\frac{23}{24}
\qquad(\eta=1/6).
\]

This is a **component deletion**, not a whole-collar deletion. The surviving geometry includes

\[
E\le H^{1/4},
\]

and, for

\[
H^{1/4}<E\le H^{1/3},
\]

the complementary divisors whose largest prime factor obeys

\[
P^+(e)\le H/E^3
\]
(up to the usual compact fixed-power margins). At `E=1` there is no complementary prime to spend, so the top `H^{1/2}` deficit is untouched.

No complete M2 estimate follows. **M2 remains OPEN. Goldbach remains OPEN.**

---

## 1. Dependency chronology and fixed-target scope

G873 was assigned with G824 and G830 explicitly unfinished at dispatch. At G873's dependency gate:

- G823 was frozen/read-only and its `RESULT.md` hash matched `RESULT.sha256`;
- G824 had by then become frozen/read-only and hash-valid, but G873 deliberately did **not** read its mathematical content before freezing its own result, in order to preserve an independent hostile duplicate/optimization;
- G830 still had no `RESULT.sha256` and its `RESULT.md` was not read or used positively.

All positive arguments keep one fixed adversarial even target `N`. No target average or almost-all-target substitute is used.

The controlling frozen project inputs read independently were G794 for the exact coherent divisor contraction and G418/G491 for the legal Route125 tensor/localizer class and the physical `H^{-1}` normalization.

---

## 2. Exact theorem-facing M2 divisor shell

After fixing the polylogarithmic inducing-lift and descendant coordinates, one separated legal pre-`h`-Poisson cell has the form

\[
\mathcal B_D
=H^{-1}
\sum_{r\asymp Q}^{\rm sf}\mu(r)
\sum_{\substack{d\mid r\\d\asymp D}}
\frac1{\phi(e)}
\sum_{h\asymp H}
\sum_{p_1,p_2\asymp P}
W_{r,d,h}(p_1,p_2)
 e_d\!\left(A_{r,d,N}h\overline{p_1p_2}\right),
\qquad e=r/d.
\tag{2.1}
\]

The exact unit masks inherited from the coherent contraction make `p_1,p_2` and the numerator units modulo `d`.

G418's frozen tensor statement writes the normalized smooth compact-box localizer as a `log^{O(1)}N`-controlled superposition of one-variable weights in the conductor/material/prime coordinates, with arbitrary-power truncation error. Consequently, after fixing `(r,d,h)` the two prime weights in (2.1) are arbitrary bounded prime coefficient sequences up to a fixed logarithmic normalization. Dyadic prime boxes are handled by zero-extension to a prefix; primes failing the unit mask receive coefficient zero.

No physical sign is reused after an absolute-value theorem is applied.

### Shell restoration mass

For `D E\asymp Q`, the number of squarefree `(d,e)` pairs in a dyadic shell is at most `DE Q^{o(1)}`, while

\[
\frac1{\phi(e)}\ll E^{-1}Q^{o(1)}.
\]

Hence the absolute shell coefficient/count mass is

\[
\boxed{D Q^{o(1)}}.
\tag{2.2}
\]

The material sum has cardinality `H` and cancels only the physical prefactor `H^{-1}`. Thus before reciprocal cancellation the restored shell is

\[
D P^2Q^{o(1)}=Q^{\delta+1+\eta+o(1)}.
\tag{2.3}
\]

The M2 critical scale is `Q^2`.

---

## 3. Primary source: Bourgain--Garaev

G873 directly read the cached primary TeX

`outputs/G451/sources/bourgain_garaev_residue_rings.tex`,

SHA-256

`f357df07ff019761adbbe971a72851c8c6059eccf3f8b2967fb0bfa0273e0eac`.

The publisher record was independently checked on 2026-09-01:

J. Bourgain and M. Z. Garaev, *Kloosterman sums in residue rings*, Acta Arithmetica 164 (2014), 43--64, DOI `10.4064/aa164-1-4`.

No withdrawal/correction affecting the two corollaries used here was found.

### 3.1 Prime--prime corollary

The source label `cor:doubleKloostWithPrimes` states, for arbitrary positive integers `k_1,k_2`, arbitrary modulus `m`, `(a,m)=1`, and bounded complex coefficients on primes,

\[
\begin{aligned}
|S|<{}&C(k_1,k_2)
\left(
\frac{N_1^{k_1-1}}{m^{1/2}}
+
\frac{m^{1/2}}{N_1^{k_1}}
\right)^{1/(2k_1k_2)}\\
&\times
\left(
\frac{N_2^{k_2-1}}{m^{1/2}}
+
\frac{m^{1/2}}{N_2^{k_2}}
\right)^{1/(2k_1k_2)}N_1N_2
\end{aligned}
\tag{3.1}
\]

for the phase `e_m(a p^{-1}q^{-1})`.

### 3.2 Prime/almost-prime corollary

The source label `cor:doubleKloostWithAlmostPrimes` states, with `2L<K`,

\[
\sum_{p\le N}
\sum_{K/2<q\le K}
\sum_{r\le L}
\alpha(p)\beta(q;r)e_m(a p^{-1}q^{-1}r^{-1}),
\tag{3.2}
\]

where all three summation variables are prime and, crucially,

\[
\boxed{|\alpha(p)|\le1,\qquad |\beta(q;r)|\le1}
\]

with `beta(q;r)` allowed arbitrary joint dependence. Its bound is the same moment shape as (3.1), with effective lengths

\[
N_1=N,\qquad N_2=KL,
\]

up to the printed fixed `k_i` constants.

This joint coefficient class is exactly what permits the marked complementary-prime attachment in Section 6 below.

---

## 4. Hostile optimization of every prime--prime source parameter

Set

\[
D=Q^\delta,\qquad P=Q^\beta,
\qquad \beta=\frac{1+\eta}{2}>\frac12.
\]

For the Bourgain--Garaev bracket at moment parameter `k`, define its power exponent

\[
b_k(\delta)
=
\max\left((k-1)\beta-\frac\delta2,
\frac\delta2-k\beta\right).
\tag{4.1}
\]

The prime--prime theorem contributes the relative exponent

\[
\Theta_{k_1,k_2}
=
\frac{b_{k_1}(\delta)+b_{k_2}(\delta)}{2k_1k_2}.
\tag{4.2}
\]

For `k>=2`, since `delta<=1`,

\[
(k-1)\beta-\frac\delta2
\ge \beta-\frac12
=\frac\eta2>0,
\]

and this is the dominant branch. Thus every `b_k` with `k>=2` is positive.

For `k=1`,

\[
b_1(\delta)=
\begin{cases}
-\delta/2,&\delta\le\beta,\\
\delta/2-\beta,&\delta\ge\beta,
\end{cases}
\tag{4.3}
\]

which is negative.

If one parameter equals `1` and the other is `k>=2`, then

\[
b_1+b_k=
\begin{cases}
(k-1)\beta-\delta\ge0,&\delta\le\beta,\\
(k-2)\beta\ge0,&\delta\ge\beta.
\end{cases}
\tag{4.4}
\]

If both are at least `2`, the sum is strictly positive. Therefore

\[
\boxed{(k_1,k_2)=(1,1)\text{ is the unique strictly power-saving source choice.}}
\tag{4.5}
\]

This proves source-parameter optimality rather than merely testing a few integer pairs.

---

## 5. Re-derivation of the G823 global divisor frontier

With `k_1=k_2=1`, (3.1) gives

\[
|S_d(h)|
\ll
P^2\left(D^{-1/2}+\frac{D^{1/2}}P\right)Q^{o(1)}.
\tag{5.1}
\]

Restoring (2.2) and cancelling the `h` cardinality only against `H^{-1}` gives

\[
|\mathcal B_D|
\ll
\left(D^{1/2}P^2+D^{3/2}P\right)Q^{o(1)}.
\tag{5.2}
\]

The exponents are

\[
E_1(\delta)=1+\eta+\frac\delta2,
\qquad
E_2(\delta)=\frac{3\delta}{2}+\beta.
\tag{5.3}
\]

`E_1<2` throughout `0<=delta<=1`. The second branch is below the critical exponent exactly when

\[
\frac{3\delta}{2}+\frac{1+\eta}{2}<2,
\]

i.e.

\[
\boxed{\delta<1-\frac\eta3.}
\tag{5.4}
\]

Writing `E=Q^xi`, `delta=1-xi`, the excess of the binding branch is

\[
\boxed{\frac{\eta-3\xi}{2}.}
\tag{5.5}
\]

Hence the survivor is `E<=H^{1/3}`.

At the top shell `delta=1`, the second source factor is

\[
Q^{1/2}/P=Q^{-\eta/2}=H^{-1/2},
\]

and (5.2) becomes

\[
\boxed{Q^2H^{1/2+o(1)}}.
\tag{5.6}
\]

Thus the exact remaining power deficit is `H^{1/2}`. Prime-density improvements can change logarithms but not this power.

**G873 hostile verdict on G823:** PASS.

---

## 6. New optimization: spend one marked prime factor of the complementary divisor

The coherent contraction itself contains more reciprocal structure than the fixed-`e` prime--prime placement spends. From G794's exact identity, the divisor phase contains the inverse of

\[
e=r/d.
\]

Work inside the G823 survivor collar and mark a prime factor

\[
\ell\mid e,
\qquad \ell\asymp R=Q^\rho,
\qquad e=t\ell,
\qquad t\asymp E/R.
\tag{6.1}
\]

Fix `d,t,h` and all polylogarithmic lift/descendant coordinates. Since the primitive conductor is squarefree, `(t ell,d)=1` and `ell` occurs once. The phase is

\[
 e_d\!\left(Ah\overline{t\ell p_1p_2}\right)
=
 e_d\!\left(A_t h\overline{p_1p_2\ell}\right).
\tag{6.2}
\]

The localizer legality is important:

1. Route125 tensor separation supplies a one-variable coefficient in the conductor coordinate and independent one-variable prime coefficients.
2. After fixing `d,t`, the conductor coefficient becomes a bounded function of `ell`.
3. The source allows an arbitrary joint coefficient `beta(p_2;ell)`, so all allowed `ell`-dependence may be absorbed there without pretending two physical localizers are equal.
4. Since
   \[
   1/\phi(e)=1/(\phi(t)(\ell-1)),
   \]
   normalize `R/(ell-1)` into the bounded theorem coefficient and restore `1/(R\phi(t))` outside.
5. Summing `t\asymp E/R` afterwards has weighted mass
   \[
   \sum_{t\asymp E/R}\frac1{\phi(t)}\ll Q^{o(1)},
   \]
   so no hidden `E/R` power is restored.

The source condition `2L<K` is satisfied with `K\asymp P`, `L\asymp R`, because throughout the collar

\[
R\le E\le H^{1/3}\ll P.
\]

Thus (3.2) is a literal theorem match.

### 6.1 Exponent ledger

Set

\[
E=Q^\xi,
\qquad R=Q^\rho,
\qquad 0<\rho\le\xi\le\eta/3.
\tag{6.3}
\]

The two source effective lengths are

\[
P=Q^\beta,
\qquad PR=Q^{\beta+\rho}.
\]

Both are below `D` but above `D^{1/2}` in the maintained collar. With `k_1=k_2=1`, the two Bourgain--Garaev bracket exponents are

\[
\frac\delta2-\beta=-\frac{\eta+\xi}{2},
\]

and

\[
\frac\delta2-(\beta+\rho)
=-\frac{\eta+\xi}{2}-\rho.
\]

Taking the square root of their product gives theorem factor

\[
Q^{-(\eta+\xi+\rho)/2+o(1)}.
\tag{6.4}
\]

The restored pre-theorem shell exponent is

\[
\delta+1+\eta=2+\eta-\xi.
\]

Therefore

\[
\boxed{
|\mathcal B_{D,R}^{\rm marked}|
\ll
Q^{\,2+(\eta-3\xi-\rho)/2+o(1)}.
}
\tag{6.5}
\]

Hence every compact component with

\[
\boxed{\rho>\eta-3\xi}
\tag{6.6}
\]

is fixed-power deleted.

Since `R=Q^rho`, `E=Q^xi`, `H=Q^eta`, condition (6.6) is exactly

\[
\boxed{R>H/E^3.}
\tag{6.7}
\]

Choosing the largest prime factor is optimal among one-marked-prime placements.

### 6.2 Source-parameter optimization for the almost-prime corollary

Let the two effective length exponents be

\[
\lambda_1=\beta,
\qquad
\lambda_2=\beta+\rho.
\]

In the survivor collar `delta>lambda_2`. For `k=1`, the source bracket exponent is `delta/2-lambda`. For `k>=2`, it is `(k-1)lambda-delta/2`.

- `(1,1)` gives
  \[
  \Theta_{11}=-(\eta+\xi+\rho)/2.
  \]
- `(1,k)` with `k>=2` is non-saving.
- `(k,1)` with `k>=3` is non-saving.
- the only other potentially saving choice is `(2,1)`, giving `-rho/4`, which is strictly weaker than `Theta_{11}`.

Therefore the component frontier (6.6) is also optimal within this printed prime/almost-prime corollary.

---

## 7. Consequences for the complementary-divisor geometry

Let `P^+(e)` be the largest prime factor of squarefree `e>1`.

On a dyadic largest-prime-factor component, (6.7) gives

\[
\boxed{
P^+(e)>H/E^3
\Longrightarrow
\text{fixed-power deletion.}
}
\tag{7.1}
\]

This has three useful interpretations.

### 7.1 Prime complement

If `e` itself is prime, then `R=E`, so (6.7) becomes

\[
E^4>H.
\]

Thus

\[
\boxed{E>H^{1/4}}
\tag{7.2}
\]

is deleted on every compact prime-complement component.

Endpoint divisor frontiers:

\[
\boxed{
\delta<27/28\quad(\eta=1/7),
\qquad
\delta<23/24\quad(\eta=1/6).
}
\tag{7.3}
\]

At `E=H^{1/4}` the source is only power-critical, so the inequalities are strict modulo a fixed compact margin.

### 7.2 Smooth-complement residual

For

\[
H^{1/4}<E\le H^{1/3},
\]

the only complement states not removed by the one-marked-prime theorem satisfy

\[
\boxed{P^+(e)\le H/E^3.}
\tag{7.4}
\]

Thus the upper part of G823's collar is reduced to an explicitly smooth complementary-divisor sector.

### 7.3 Why the top survives

If `E=1`, there is no complementary prime factor to mark. The almost-prime theorem has no extra variable, so the only literal direct placement is the prime--prime one. Its restored bound is still (5.6), leaving

\[
\boxed{H^{1/2}}
\]

unpaid.

Therefore G873's optimization does not close M2.

---

## 8. Other theorem permutations

G873 also checked the other source-legal two-variable placements exposed by the exact phase.

### Complementary divisor × one prime

Fix `d,h,p_2` and sum `e,p_1` using Bourgain--Garaev's general interval double-Kloosterman theorem. The Route125 conductor weight makes this coefficient placement legal after the same normalization of `1/phi(e)`.

On the survivor collar the `e` length is extremely short. Optimizing its moment parameter gives at most a small saving which vanishes as `E` approaches the top; after restoring the untouched second prime the resulting shell remains power-supercritical throughout the G823 collar. It never dominates the direct `p_1,p_2` placement.

### Material variable

The material variable `h` occurs directly, not reciprocally. Replacing it by `h^{-1}` sends an interval to a reciprocal set rather than an interval and is not covered by the printed Bourgain--Garaev interval theorem. Thus there is no legal permutation which simply treats `(h,p_i)` as the two reciprocal variables.

### Iterating marked prime factors

After applying the prime/almost-prime theorem and taking an absolute bound, its oscillation is spent. One may choose the best marked prime factor, but one may not multiply independent savings from several prime factors of `e` without a new multilinear theorem. Hence `P^+(e)` is the correct one-step optimized statistic.

---

## 9. Current-literature audit as of 2026-09-01

The positive theorem used by G873 is only the published Bourgain--Garaev source above. A fresh current-literature check did not identify a stronger **literal fixed-modulus reciprocal prime--prime / prime--almost-prime theorem with the required coefficient class** that can replace it in (2.1).

Relevant current papers are important but theorem-facing mismatches:

1. Blomer--Pascadi, arXiv:2607.24311, gives stronger bilinear bounds for **complete Kloosterman sums** for arbitrary moduli. Its Theorem 1.1 is not the raw reciprocal phase in (2.1). An exact completion introduces the conductor-width additive Fourier vector; frozen G742/G754 show that positive restoration of that vector is a genuine cost, so its saving cannot simply be stacked onto (5.1) or (6.5).
2. Milićević--Qin--Wu, arXiv:2511.07550, and Pascadi's 2026 non-abelian amplification results likewise concern bilinear forms of complete Kloosterman sums rather than the literal prime reciprocal kernel.
3. Wright, arXiv:2604.25177, improves Bettin--Chandee in a partially fixed-modulus Kloosterman-fraction setting; it does not give a printed theorem that directly spends the exact fixed-modulus `(p_1,p_2,ell)` reciprocal packet with the coefficient class in Section 6 and does not remove the top restoration deficit in the previously audited placement.
4. Wright, arXiv:2608.27732 (posted 2026-08-27), sharpens trilinear Kloosterman-fraction estimates when two variables lie in subdyadic intervals. Its Theorem 2.1 is still a Bettin--Chandee-type trilinear fraction theorem, and its main distribution theorem averages over an external modulus family. It is therefore not a literal fixed-`d` prime--prime / prime--almost-prime replacement for Sections 5--6; no positive G873 step uses it.
5. Dong--Robles--Zeindler, arXiv:2601.00292, originally advertised an improved bilinear Kloosterman-fraction bound, but the current preprint metadata records a missed `L^2` factor and states that the argument no longer yields the claimed improved bound. It is therefore not admissible as a stronger positive replacement.

This is a no-match survey, not a claim that no future theorem can improve (6.5).

---

## 10. Exact diagnostics

`outputs/G873/check_g873.py` uses exact rational arithmetic. It checks:

1. the endpoint G823 frontiers `20/21` and `17/18`;
2. the exact top deficits `1/14` and `1/12` in `Q`-exponent, i.e. `H^{1/2}`;
3. exhaustive `k_1,k_2<=15` optimization on a rational mesh for the equal prime--prime theorem, confirming `(1,1)`;
4. exhaustive source-parameter optimization for the marked-prime/almost-prime placement on a rational collar mesh;
5. the exact component exponent `2+(eta-3 xi-rho)/2`;
6. the prime-complement critical frontiers `27/28` and `23/24`.

Preserved successful output ends with

```text
G873 EXACT EXPONENT / PARAMETER OPTIMIZATION PASS
```

The computation is diagnostic only; Sections 4--7 give the exact algebraic proofs.

---

## 11. Claim classification

| Claim | G873 classification |
|---|---|
| G823 exact M2 shell and `D Q^{o(1)}` restoration mass | **hostile rechecked / PASS** |
| Bourgain--Garaev prime--prime source match | **primary literature / PASS** |
| `k_1=k_2=1` merely convenient | **REVISED: it is source-parameter optimal** |
| whole-shell deletion `delta<1-eta/3` | **proved / hostile-certified** |
| survivor `E<=H^(1/3)` under prime--prime theorem | **proved** |
| top deficit `H^(1/2)` | **proved exact power ledger** |
| Bourgain--Garaev prime/almost-prime source match after `e=t ell` | **primary literature / PASS** |
| marked complementary-prime component `rho>eta-3xi` | **NEW PROVED COMPONENT DELETION** |
| equivalent condition `R>H/E^3` | **proved** |
| prime complement `E>H^(1/4)` | **NEW PROVED COMPONENT DELETION** |
| residual upper collar is smooth: `P^+(e)<=H/E^3` | **proved one-step residual classification** |
| several marked-prime savings may be multiplied after positivity | **NO** |
| current complete-Kloosterman theorems insert directly into raw packet | **NO** |
| whole M2 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 12. Provenance ledger

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
6ddbe066082fe6755d78581d0f21b09fda4a17ed1ac9534c41fcdd361fd7e75c  tasks/G873.md
54d0ae18ebc6740cec9f39793f431555cf5fca57695097827516cd1c4612b9c5  outputs/G823/RESULT.md
b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45  outputs/G794/RESULT.md
7005a9ef592fdc99ce9fdf66388498f87f67a97e8681432fa82e60ab6b1f6b07  outputs/G418/RESULT.md
9cbec6c9b849400b344666cbee62516d2bc7d70f36d5f816c28bc869e61a8a8e  outputs/G491/RESULT.md
f357df07ff019761adbbe971a72851c8c6059eccf3f8b2967fb0bfa0273e0eac  Bourgain--Garaev primary TeX
```

G824 was not read before this RESULT was frozen. G830 was not used.

No Lean/lake. No push. All writes are confined to `outputs/G873`.

---

## Parent-facing reusable statement

> **G873 hostile certification and optimization of G823.** On the exact fixed-target M2 coherent divisor shell, Bourgain--Garaev's published general-modulus prime--prime reciprocal corollary applies to the separated physical prime coefficients and gives `D<Q^(1-eta/3)` as a fixed-power deleted range. A complete optimization of every printed moment choice proves `k1=k2=1` is the unique strictly power-saving choice, so the G823 frontier is optimal within that source theorem. The top `D~Q` bound remains `Q^2 H^(1/2+o(1))`, hence the missing power is exactly `H^(1/2)`. There is, however, an additional source-legal component deletion in Bourgain--Garaev's prime/almost-prime corollary. Write the complementary divisor `e=t ell` and mark a prime factor `ell~R`; after fixing `d,t,h`, the exact phase is `e_d(Ah overline{p1 p2 ell})`, and the source's arbitrary joint coefficient `beta(p2;ell)` absorbs the legal localizer and normalized `1/(ell-1)` factor. If `E=Q^xi`, `R=Q^rho`, the restored marked component is `Q^(2+(eta-3xi-rho)/2+o(1))`; hence every component with `rho>eta-3xi`, equivalently `R>H/E^3`, is deleted. Choosing `ell=P^+(e)` shows that the upper G823 collar reduces to smooth complements `P^+(e)<=H/E^3`. In particular prime complements are deleted for `E>H^(1/4)`, giving endpoint frontiers `delta<27/28` and `delta<23/24`. This does not touch the literal top `E=1` shell, so M2 and Goldbach remain open.
