# G212 RESULT — prime–semiprime critical anatomy: a Maynard factor-ratio window, two exact residual bands, and a physical-main-term no-go

Date: 2026-08-30  
Durable child: `goldbach-g212-260830`  
Logical session: `s_c9edb5caab36cc863e736fbd`

## Classification

**Verdict:** `partial_positive / physical_o_no-go / centered_residual_open`.

For the critical arithmetic anatomy
\[
a=p\asymp N^t,\qquad c=rs\asymp N^t,
\qquad b,d\asymp N^{1-t},
\qquad \frac{17}{33}<t<\frac9{17},
\]
where `p,r,s` are primes and, after ordering the semiprime factors,
\[
r\asymp N^\sigma,\qquad s\asymp N^{t-\sigma},\qquad 0<\sigma\le \frac t2,
\]
there is a genuine theorem-facing positive result, but it is not a complete arithmetic-cell deletion.

1. **Reflected Maynard orientation gives an exact centered-discrepancy window.**  Put the semiprime `c=rs` in the modulus and the prime `p` in the Siegel–Walfisz convolution slot.  Maynard's Zhang-type Type-II proposition controls the whole `r,s` modulus family, hence also the prime-prime subfamily, whenever (with fixed positive theorem margins)
   \[
   \boxed{2t-1<\sigma<\frac{4-7t}{5}.}
   \tag{M}
   \]
   With Maynard's explicit theorem parameter `\varepsilon`, the clean sufficient window is
   \[
   \boxed{2t-1+\varepsilon<\sigma<\frac{4-7t}{5}-2\varepsilon,}
   \tag{M-eps}
   \]
   which is nonempty exactly when
   \[
   17t<9-15\varepsilon.
   \]
   On every compact subcell of this window the **centered progression discrepancy** is `O_A(N/log^A N)` after absorbing the two physical logarithms and smooth decomposition losses.

2. **The complement is not vague: it has two exact fixed-exponent bands.**  Ignoring the arbitrarily thin theorem-margin collars, the unhandled semiprime factor ratios are
   \[
   \boxed{0<\sigma\le 2t-1}
   \tag{R-low}
   \]
   and
   \[
   \boxed{\frac{4-7t}{5}\le\sigma\le\frac t2.}
   \tag{R-high}
   \]
   The first is the very-unbalanced/giant-prime semiprime band; the second contains the balanced semiprimes.  The Maynard interval has width
   \[
   \frac{9-17t}{5},
   \]
   and collapses exactly as `t\uparrow9/17`.

3. **If “complete arithmetic-cell `o(N/log N)`” means the uncentered physical prime–semiprime cell itself, that target is false in general.**  The Möbius sign is frozen:
   \[
   \mu(p)\mu(rs)=(-1)(+1)=-1.
   \]
   A direct PNT averaging argument below gives infinitely many even targets `N` on which any fixed positive smooth exponent/share box of this anatomy has magnitude
   \[
   \boxed{\gg \frac{N}{\log N}.}
   \tag{PNT-mass}
   \]
   Thus the principal/zero mode is genuinely main-scale and cannot be discarded anatomy-by-anatomy.  This is fully consistent with Route093.  The only meaningful arbitrary-log target is the **centered discrepancy / nonzero-mode piece**, with the principal term retained for global recombination.

4. **No audited current theorem closes both residual bands.**  Prime-modulus Maynard fails by its length inequality for every `t>1/2`; Fouvry–Radziwiłł's `\Omega=2` mean-value theorem stops at `17/33`; Wright's present unbalanced-convolution ranges are far from the near-balanced `(t,1-t)` convolution; direct Bettin–Chandee remains power-supercritical for fixed `t>17/33`; and a naïve prime-modulus reciprocal/Fourier use misses the target by the fixed power `N^{t-1/2}`.  Yang's 2026 convolution theorem is a striking **exponent-level near-hit** for the reflected factorization, but the exact large prime modulus-factor selector is not well-factorable and Yang's displayed constants depend on the fixed residue `a`; therefore it does not currently give the required Goldbach-uniform exact-prime subfamily estimate.

Accordingly G212 **does not close the prime–semiprime critical cell**, but it sharpens it substantially: the centered part is certified on (M), the physical little-`o` target is ruled out, and the surviving centered problem is exactly `(R-low) \cup (R-high)` plus reduced-residue/gcd boundary layers.

This is not a proof of Goldbach.

---

## 1. The exact critical cell and why the natural physical scale is `N/log N`

Write the local equation as
\[
pb+rsd=N,
\tag{1}
\]
with
\[
p\asymp N^t,\quad r\asymp N^\sigma,\quad s\asymp N^{t-\sigma},
\quad b,d\asymp N^{1-t}.
\tag{2}
\]
The exponent volume before imposing the single additive relation is
\[
t+\sigma+(t-\sigma)+(1-t)+(1-t)=2.
\]
The equation costs one `N`-scale degree of freedom, leaving physical volume `N`.  The three explicit prime variables contribute three prime-density logarithms, while the Route086/088 physical coefficient contributes
\[
(\log b)(\log d)\asymp (\log N)^2.
\]
Hence the first-order scale is exactly
\[
N\cdot\frac{1}{(\log N)^3}\cdot(\log N)^2
\asymp \frac{N}{\log N}.
\tag{3}
\]
There is no Möbius cancellation inside this anatomy because `\mu(p)\mu(rs)=-1` identically on squarefree support.

This log count is not merely heuristic: Section 2 upgrades it to an unconditional average lower bound for the physical cell.

---

## 2. PNT averaging obstruction: the uncentered physical cell is genuinely main-scale

Fix any
\[
\frac{17}{33}<t<\frac9{17}
\]
and any fixed
\[
0<\sigma\le t/2.
\]
If `\sigma=t/2`, take disjoint constant-ratio boxes for `r` and `s` so that `r<s`; if `\sigma<t/2`, ordering is automatic for large scale.

Choose fixed compact intervals of positive relative width
\[
I_p\asymp X^t,\quad I_r\asymp X^\sigma,\quad
I_s\asymp X^{t-\sigma},\quad
I_b,I_d\asymp X^{1-t},
\]
all lying strictly inside one intended exponent/share box.  Let `p,r,s` run over primes in the first three intervals and let `b,d` run over **odd** integers in the last two intervals.  Restrict further to
\[
(b,rs)=1,\qquad (d,p)=1;
\tag{4}
\]
these restrictions remove only an `o(1)` proportion because the excluded primes tend to infinity.

Define
\[
N=pb+rsd.
\tag{5}
\]
Both summands in (5) are odd, so every such `N` is even.  By the fixed share boxes there exist constants `0<c_0<c_1<\infty` with
\[
c_0X<N<c_1X.
\tag{6}
\]
The coprimality restrictions imply the clean primitive conditions
\[
(p,N)=1,\qquad (rs,N)=1
\tag{7}
\]
when the three prime boxes are pairwise disjoint (which we arrange).  Thus this lower-bound family already lies in the reduced primitive sector relevant to the clean Maynard attachment.

By the prime number theorem in fixed-ratio intervals,
\[
\#I_p^{\rm prime}\asymp\frac{X^t}{\log X},\qquad
\#I_r^{\rm prime}\asymp\frac{X^\sigma}{\log X},\qquad
\#I_s^{\rm prime}\asymp\frac{X^{t-\sigma}}{\log X},
\]
while
\[
\#I_b^{\rm odd}\asymp X^{1-t},\qquad
\#I_d^{\rm odd}\asymp X^{1-t}.
\]
Therefore the number of selected tuples is
\[
\asymp
\frac{X^{t+\sigma+t-\sigma+1-t+1-t}}{(\log X)^3}
=rac{X^2}{(\log X)^3}.
\tag{8}
\]
Every tuple contributes to the same-sign physical coefficient with
\[
|\mu(p)\mu(rs)(\log b)(\log d)|
=(1-t)^2(\log X)^2+O(\log X).
\tag{9}
\]
Hence, summing the absolute/signed magnitude over all even targets in (6),
\[
\sum_{c_0X<N<c_1X\atop N\ {
m even}}
|\mathcal C_{t,\sigma}(N)|
\gg \frac{X^2}{\log X}.
\tag{10}
\]
There are only `O(X)` even targets in (6), so some even `N` satisfies
\[
|\mathcal C_{t,\sigma}(N)|\gg\frac{X}{\log X}
\asymp\frac{N}{\log N}.
\tag{11}
\]
Take geometrically separated scales `X_j` with ratio `>c_1/c_0`; the target intervals are disjoint, so (11) holds for infinitely many distinct even `N`.

The same argument works with a nonnegative smooth box weight that is bounded below on the chosen compact subrectangle.  Therefore a blanket statement that the **uncentered physical prime–semiprime anatomy** is `o(N/log N)` is false.

### What this does not say

- It does not give a lower bound for every fixed even `N`.
- It does not produce Goldbach counterexamples.
- It does not obstruct an `o(N/log N)` theorem for the **centered arithmetic-progression discrepancy**.
- It does not obstruct cancellation after the principal terms of several anatomies are recombined globally.

The result says precisely that Route093's principal/zero-mode warning is active here: the main term cannot be erased merely because the off-zero discrepancy is small.

---

## 3. Reflected Maynard orientation: a complete prime–semiprime factor-ratio window

The profitable orientation is **not** to put the prime `p` in the modulus.  Instead reduce (1) modulo the semiprime
\[
c=rs:
\qquad pb\equiv N\pmod{rs}.
\tag{12}
\]
Work first in `(rs,N)=1`, so the residue is reduced.

Let
\[
r\asymp X^\sigma,\qquad s\asymp X^{t-\sigma},\qquad \sigma\le t/2.
\]
In Maynard's Zhang-type Type-II proposition choose the **large** factor as `Q_1` and the small factor as `Q_2`:
\[
Q_1=X^{t-\sigma},\qquad Q_2=X^\sigma,
\qquad Q_1Q_2=X^t=X^{1/2+\delta},
\quad \delta=t-\frac12.
\tag{13}
\]
Use the prime variable `p\asymp X^t` as the Siegel–Walfisz coefficient sequence.  Prime indicators in a fixed dyadic interval satisfy the required Siegel–Walfisz property after the standard partial-summation normalization, and the other factor `b\asymp X^{1-t}` is divisor-bounded after extracting the physical logarithm as a polylogarithmic weight.

Maynard's primary conditions are
\[
Q_1^7Q_2^{12}<X^{4-10\varepsilon}
\tag{14}
\]
and, for the SW factor length `M_1=X^t`,
\[
X^{2\delta+\varepsilon}Q_1<M_1<\frac{X^{1-\varepsilon}}{Q_1}.
\tag{15}
\]
Substituting (13) gives
\[
7(t-\sigma)+12\sigma=7t+5\sigma<4-10\varepsilon,
\]
hence
\[
\sigma<\frac{4-7t}{5}-2\varepsilon.
\tag{16}
\]
Both sides of (15) reduce to the same lower condition
\[
\sigma>2t-1+\varepsilon.
\tag{17}
\]
Thus the exact theorem-facing window is (M-eps).

Its width is
\[
\left(\frac{4-7t}{5}-2\varepsilon\right)
-(2t-1+\varepsilon)
=\frac{9-17t}{5}-3\varepsilon,
\tag{18}
\]
so it is nonempty iff `17t<9-15\varepsilon`.

### Why the prime restrictions on `r,s` are legal here

This is the crucial point.  Maynard's proposition controls an `L^1` sum of absolute discrepancies over the **entire** dyadic `q_1,q_2` modulus family.  Therefore
\[
\sum_{r\ {
m prime}}\sum_{s\ {
m prime}}|\Delta(rs)|
\le
\sum_{q_2\asymp X^\sigma}\sum_{q_1\asymp X^{t-\sigma}}|\Delta(q_1q_2)|.
\tag{19}
\]
No factor-family multiplicity has to be restored after the theorem.  This is exactly the advantage emphasized in G183/G196 over fixed-factor Wright slices.

After choosing Maynard's log-saving parameter `A` large enough, the two physical logarithms, smooth share decomposition, and ordinary dyadic losses are harmless.  Hence on every compact factor-ratio subcell satisfying (M), the **centered** prime–semiprime progression discrepancy is
\[
O_A\!\left(\frac{N}{(\log N)^A}\right)
=o\!\left(\frac{N}{\log N}\right).
\tag{20}
\]
The principal term is retained; Section 2 shows why it must be.

---

## 4. Exact residual factor exponents

Set
\[
\ell(t)=2t-1,
\qquad
u(t)=\frac{4-7t}{5}.
\tag{21}
\]
For `17/33<t<9/17`,
\[
0<\ell(t)<\nu(t)<t/2.
\tag{22}
\]
Indeed
\[
\nu(t)-\ell(t)=\frac{9-17t}{5}>0,
\]
and `\nu(t)<t/2` is equivalent to `t>8/19`, automatic here.

Therefore, away from arbitrarily thin theorem-margin collars, the semiprime anatomy decomposes into exactly three factor-ratio zones:

| semiprime smaller-factor exponent `\sigma` | centered status from audited inputs |
|---|---|
| `0<\sigma\le 2t-1` | **residual low band**; Maynard SW-length lower bound fails |
| `2t-1<\sigma<(4-7t)/5` | **Maynard-covered** centered discrepancy |
| `(4-7t)/5\le\sigma\le t/2` | **residual high/balanced band**; Maynard determinant condition fails |

At the clean witness
\[
t=\frac{21}{40}=0.525,
\]
one gets
\[
\ell(t)=\frac1{20}=0.05,
\qquad
\nu(t)=\frac{13}{200}=0.065,
\qquad
\frac t2=\frac{21}{80}=0.2625.
\tag{23}
\]
So the exact picture is
\[
0<\sigma\le0.05\quad({\rm residual}),
\]
\[
0.05<\sigma<0.065\quad({\rm Maynard}),
\]
\[
0.065\le\sigma\le0.2625\quad({\rm residual}).
\]
At the lower BC boundary `t=17/33`, the limiting Maynard factor window has width `8/165`; as `t\uparrow9/17` it collapses to the single exponent `\sigma=1/17`, which is not covered because the theorem inequalities are strict.

---

## 5. Why putting the prime `p` in Maynard's modulus does not work

The tempting opposite orientation is to reduce (1) modulo `p`:
\[
rsd\equiv N\pmod p.
\tag{24}
\]
Try the degenerate Zhang factorization `Q_1=p`, `Q_2=1`.  The determinant condition `Q_1^7Q_2^{12}<X^4` is harmless in our corridor because `7t<4`.  The fatal condition is the SW-factor length.

Here `\delta=t-1/2`, so the lower bound in Maynard's (15) contains
\[
X^{2\delta}Q_1=X^{3t-1}.
\tag{25}
\]
The two natural convolution lengths are `X^t` and `X^{1-t}`.  For the longer one `X^t`, (25) would require
\[
3t-1<t,
\]
i.e.
\[
t<\frac12,
\]
which is the exact opposite of the G212 corridor.  Using `X^{1-t}` is even worse.  The swapped degenerate assignment `Q_1=1,Q_2=p` requires `12t<4`, impossible.

Thus **prime-modulus Maynard is not a hidden route through the post-root collar**.  The useful Maynard theorem is intrinsically the reflected semiprime-modulus orientation of Section 3.

---

## 6. Yang 2026: exponentically excellent in the reflected orientation, but the coefficient interface fails

Yang's Theorem 1.2 estimates
\[
\sum_d\sum_q\gamma_d\lambda_q
\left(
\sum_{l\sim L}\sum_{p<x/l\atop lp\equiv a\ (dq)}1
-\frac1{\varphi(dq)}\sum_{l\sim L}\sum_{p<x/l\atop(lp,dq)=1}1
\right),
\tag{26}
\]
where `d\sim x^\theta` has an arbitrary divisor-bounded coefficient and `\lambda_q` must be well-factorable.

For the reflected prime–semiprime cell, the formally perfect assignment is
\[
d=r\asymp X^\sigma,\qquad
q=s\asymp X^{t-\sigma},\qquad
l=b\asymp X^{1-t},
\]
with Yang's prime variable equal to our `p`.
Then
\[
\theta=\sigma,\qquad \nu=1-t.
\]
Throughout the G212 corridor,
\[
\frac38<1-t<\frac12,
\]
so Yang's displayed formula gives
\[
\mathcal L(\nu)=\frac14+\nu=\frac54-t
\]
and
\[
\mathcal L(\theta,\nu)=\frac54-t-\sigma.
\tag{27}
\]
The desired `q=s` exponent satisfies
\[
t-\sigma<\frac54-t-\sigma
\iff t<\frac58,
\tag{28}
\]
with a fixed margin throughout our corridor.  The other condition
\[
\theta<\nu
\]
is simply
\[
\sigma<1-t,
\]
also automatic because `\sigma\le t/2` and `t<2/3`.

So **there is no exponent obstruction whatsoever**: Yang would cover the entire factor-ratio range `0<\sigma\le t/2` if the large prime factor `s` could legally be placed in the well-factorable `q` slot and if the residue were uniform in the Goldbach target.

### 6.1 Exact prime selector is not well-factorable at the required level

Yang defines level-`Q` well-factorability by requiring, for **every** split `Q=Q_1Q_2`, a representation
\[
\lambda_q=\sum_{uv=q}\alpha_u\beta_v,
\quad |\alpha_u|,|\beta_v|\le1,
\quad u\le Q_1,\ v\le Q_2.
\tag{29}
\]
Take the equal split `Q_1=Q_2=Q^{1/2}`.  In our mapping the available Yang level exponent is
\[
L_Y=\frac54-t-\sigma,
\]
whereas the selected prime has exponent
\[
S=t-\sigma.
\]
For all `\sigma\le t/2` and `t>1/2`,
\[
S>\frac{L_Y}{2}.
\tag{30}
\]
Indeed (30) is equivalent to `\sigma<3t-5/4`, and
\[
\sigma\le t/2<3t-5/4
\iff t>1/2.
\]
For a prime `s` in that range the only factorizations are `1\cdot s` and `s\cdot1`, but `s>Q^{1/2}`; neither fits (29).  Hence a nonzero exact prime-box selector on these `s` cannot be well-factorable of Yang's required level.

This is a structural coefficient obstruction, not an exponent bookkeeping loss.

### 6.2 Fixed-residue dependence

Yang's displayed bounds are `\ll_{\varepsilon,A,a}` with `a` fixed.  The Goldbach residue is the growing target `a=N`.  Unlike Maynard's proposition, which takes a supremum over reduced residues, the current displayed Yang theorem cannot simply be treated as uniform in `N`.

### 6.3 Upper-bound sieve weights do not repair the exact centered prime cell

Yang also proves variants for upper-bound well-factorable linear-sieve weights.  Those are valuable for one-sided sieve applications, but substituting such a weight for the exact prime selector does not give
\[
\left|\sum_{s\ {
m prime}}\Delta(s)\right|
\le
\left|\sum_s\lambda_s^+\Delta(s)\right|,
\]
because `\Delta(s)` is signed.  At the uncentered physical level a positive upper sieve simply returns the natural `O(N/log N)` main scale from Section 2, not little-`o`.

Thus Yang identifies an extremely plausible **new theorem target**: a Goldbach-residue-uniform convolution BV theorem with one arbitrary prime factor `r` and an outer **prime-modulus-factor family** `s`, at the same exponent level as (27), or an `L^1` version permitting restriction to that prime subfamily.

---

## 7. Fouvry–Radziwiłł, Wright, and Bettin–Chandee do not fill the residual bands

### 7.1 Fouvry–Radziwiłł semiprime AP theorem stops exactly at the old boundary

Fouvry–Radziwiłł Corollary 4 proves, for fixed `k\ge2`, centered distribution of `\Omega(n)=k` to averaged moduli
\[
Q\le x^{17/33-\varepsilon}.
\tag{31}
\]
For `k=2` this is the relevant semiprime benchmark, but G212 has prime modulus size `N^t` with
\[
t>17/33.
\]
So the published semiprime AP result does not enter the critical corridor.  The source explicitly remarks that `k=1` is not handled by that corollary.

### 7.2 Wright's current unbalanced convolution ranges are geometrically wrong here

Wright's current Corollary `cor1.1.5` gives arbitrary-log centered discrepancy for convolutions with one short factor.  In the first range the short length must satisfy
\[
N_{\rm short}\le Q^{-33/28}X^{17/28-\varepsilon}.
\tag{32}
\]
For the near-balanced G212 convolution the shorter exponent is `1-t` and the modulus exponent is `t`.  Ignoring `\varepsilon`, (32) would require
\[
1-t\le\frac{17}{28}-\frac{33}{28}t,
\]
which rearranges to
\[
11+5t\le0,
\]
impossible.  Wright's other displayed ranges require the short factor to be at most `X^{7/90-\varepsilon}` or `X^{101/630-\varepsilon}`, while `1-t\approx0.47` here.

The partially-fixed-modulus improvements audited in G196 do not solve this either: exposing a moving semiprime factor creates a polynomial factor family that Wright's fixed-factor theorem does not itself average.

### 7.3 Bettin–Chandee remains power-supercritical beyond `17/33`

The full Route088 Bettin–Chandee normalization gives the certified symmetric boundary
\[
t<\frac{17}{33}.
\]
Restricting the coefficient `c` to a prime-semiprime subfamily improves `L^2` norms only by logarithmic density factors.  For every fixed
\[
t>17/33
\]
the BC exponent has a positive power deficit.  No finite number of prime-density logarithms can overcome a fixed `N^\eta` loss.  Thus the prime/semiprime restriction does not by itself push the BC exponent polygon into the G212 corridor.

---

## 8. Prime-modulus reciprocal cancellation: a normalization check

Reduce (1) modulo the prime `p` and Poisson-sum the `d` variable of length
\[
D=N^{1-t}.
\]
The nonzero frequency length is
\[
H\asymp \frac pD=N^{2t-1},
\tag{33}
\]
with Poisson prefactor
\[
\frac Dp=N^{1-2t}.
\tag{34}
\]
For a fixed factor-ratio semiprime box, the number of `c=rs\asymp N^t` is
\[
S\asymp\frac{N^t}{(\log N)^2}.
\]
For fixed `p`, even granting clean additive-Fourier orthogonality for
\[
\sum_{h\le H}a_h\sum_c\beta_c\,e_p(Nh\bar c),
\]
one gets only
\[
\ll p^{1/2}H^{1/2}S^{1/2}
\asymp\frac{N^{2t-1/2}}{\log N}.
\tag{35}
\]
After (34), this is
\[
\ll\frac{N^{1/2}}{\log N}
\]
per prime modulus.  Summing the `\asymp N^t/\log N` prime moduli gives
\[
\ll\frac{N^{t+1/2}}{(\log N)^2}
\tag{36}
\]
before the two physical logarithms, hence
\[
\ll N^{t+1/2}
\tag{37}
\]
after restoring them.

Compared with the desired `N/log N`, the miss is the fixed power
\[
N^{t-1/2}
\]
(up to logarithms).  Therefore a prime-modulus large-sieve improvement that saves only one or several logarithms cannot close any fixed `t>1/2` subinterval.  One needs genuinely multilinear cancellation using the factorization `c=rs`, the moving prime modulus family, and the frequency variable **before** generic Cauchy/Fourier separation.

The direct Möbius reciprocal-sum theorems audited in G178 are not a shortcut here either: their favorable coefficient is `\mu(c)`, whereas the exact G212 semiprime selector is positive on `rs`; and after full outer-factor normalization their prime-modulus fixed-power polygons did not enlarge the complete BC region.

---

## 9. Why an upper sieve plus ordinary distribution remains borderline

For one fixed positive factor-ratio cell, there are exactly three prime restrictions: `p,r,s`.  A one-sided upper sieve that treats one or more of them by positive majorants cannot create a fourth prime-density logarithm.  Section 2 proves that the resulting main density is genuinely present on an infinite sequence of targets.

Thus a successful “upper sieve + distribution” route must separate two logically distinct tasks:

1. **evaluate/retain the principal term** at its natural `N/log N` size; and
2. prove the **centered error** is `o(N/log N)`.

Maynard accomplishes task 2 only in (M).  Yang has exponent room for task 2 across the full factor-ratio range but lacks the exact prime-factor weight/uniform-residue interface.  A purely positive sieve bound on the full physical cell accomplishes neither a deletion nor a sign cancellation; at best it certifies `O(N/log N)`.

---

## 10. Parent-facing phase diagram

Let
\[
\mathcal P(t,\sigma)
\]
denote the primitive centered prime–semiprime discrepancy in a fixed smooth factor/share box, with `p\asymp N^t`, `r\asymp N^\sigma`, `s\asymp N^{t-\sigma}`, `b,d\asymp N^{1-t}`.

For fixed
\[
\frac{17}{33}<t<\frac9{17}
\]
and `0<\sigma\le t/2`, the audited theorem picture is:

| zone | exact factor exponents | status |
|---|---|---|
| physical full cell | all `\sigma` | **not uniformly `o(N/log N)`**; PNT averaging gives main-scale examples |
| Maynard centered zone | `2t-1<\sigma<(4-7t)/5` | **covered**, arbitrary-log centered discrepancy on compact subcells |
| low residual | `0<\sigma\le2t-1` | **open from audited inputs** |
| high/balanced residual | `(4-7t)/5\le\sigma\le t/2` | **open from audited inputs** |
| prime-modulus Maynard | all `\sigma` | **fails** because `3t-1<t` would require `t<1/2` |
| FR `\Omega=2` mean value | all `\sigma` | **stops at `17/33`** |
| Wright current unbalanced convolution | all `\sigma` | **short-factor inequalities fail by a power** |
| direct BC | all `\sigma` | **power-supercritical** for fixed `t>17/33` |
| Yang reflected exponent LP | all `\sigma` | **formal exponent near-hit**; exact prime `q` weight is not WF and residue is not Goldbach-uniform |
| generic prime-modulus reciprocal/Fourier | all `\sigma` | **misses by `N^{t-1/2}` power** after normalization |

The Maynard-covered interval shrinks monotonically across the corridor:
\[
\operatorname{width}=\frac{9-17t}{5}.
\tag{38}
\]
This makes the remaining theorem target extremely concrete.

---

## 11. Weakest useful new theorem exposed by G212

The cleanest successor input would estimate the centered reflected discrepancy
\[
\sum_{r\sim N^\sigma\atop r\ {
m prime}}
\sum_{s\sim N^{t-\sigma}\atop s\ {
m prime}}
\left[
\sum_{b\sim N^{1-t}}
\sum_{p\sim N^t\atop p\ {
m prime}}
W\,1_{pb\equiv N\ (rs)}
-\frac{1}{\varphi(rs)}
\sum_{b,p}W\,1_{(pb,rs)=1}
\right]
\tag{39}
\]
with arbitrary logarithmic saving, uniformly in the growing Goldbach residue, for at least one of the residual bands.

Two theorem interfaces would suffice:

- **Maynard-style `L^1` modulus-factor theorem:** include the whole prime `r,s` factor family inside an absolute-discrepancy sum, extending the admissible factor ratio past either `\sigma=2t-1` or `\sigma=(4-7t)/5`; or
- **Yang-style prime-factor extension:** retain Yang's favorable convolution exponents but replace the well-factorable `s` weight by an exact prime-modulus-factor family (or an `L^1` theorem strong enough that the prime subfamily may be restricted), and make the estimate uniform in the residue `N`.

A theorem that only handles the uncentered positive cell cannot be enough because the cell has a real `N/log N` principal mass.  A theorem that fixes one polynomial-size semiprime factor but does not average its family is also insufficient unless its saving survives restoration of that family.

---

## 12. Source audit and reproducibility

Primary/current local sources read directly:

- J. Maynard, *Primes in arithmetic progressions to large moduli III*, source `outputs/G127/sources/maynard_III/Uniform.tex`, especially Proposition `prpstn:Zhang`.
- Z. Yang, *Convolution-type Bombieri-Vinogradov theorem with well-factorable Weights, and its applications* (2026), source `outputs/G191/sources/recent2.tex`, especially equations (1.2)–(1.3), the definition of well-factorability, and Theorems 1.1–1.2.
- É. Fouvry and M. Radziwiłł, source `literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex`, especially Corollary 4 (`\Omega(n)=k`, `Q\le x^{17/33-\varepsilon}`).
- M. Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions* (2026), source `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, especially Corollary `cor1.1.5` and the included Bettin–Chandee trilinear formulation.
- Bettin–Chandee arXiv source archive `literature/bettin_chandee_1502.00769_source` was inspected as the local primary archive; the already-certified Route088 normalization and diagonal boundary were cross-checked against G183/G196 and Wright's source presentation.

Project sources independently read:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G212.md`
- Routes093/097/098
- `outputs/G183/RESULT.md`
- `outputs/G196/RESULT.md`

A quick current web freshness search also surfaced L. Zhao, *On products of primes and almost primes in arithmetic progressions*, Acta Arith. 204 (2022), but that theorem is an existence statement for products modulo a fixed modulus and does not provide the averaged centered prime–semiprime discrepancy needed here; it was not used in any proof above.

Task-local exponent arithmetic was independently checked with exact rational arithmetic.  In particular, at `t=21/40`:
\[
2t-1=1/20,\quad (4-7t)/5=13/200,\quad t/2=21/80,
\]
Yang's reflected level exceeds the required large-factor exponent by exactly `1/5`, and the generic reciprocal normalization misses the target by the power `N^{1/40}` before logarithms.

No Lean/lake command was run.  No push was performed.  This child wrote only under `outputs/G212/`.

## Bottom line

The prime–semiprime critical anatomy is **not** an undifferentiated obstacle.

- Its uncentered physical mass is genuinely critical (`N/log N`) and cannot be deleted anatomy-by-anatomy.
- Its centered discrepancy is already controlled by Maynard on the exact factor-ratio window
  \[
  2t-1<\sigma<(4-7t)/5.
  \]
- The surviving centered obstruction is exactly the low band `\sigma\le2t-1` and the high/balanced band `\sigma\ge(4-7t)/5`.
- Yang 2026 has more than enough exponent room in the reflected geometry; the obstruction is now sharply identified as **prime-modulus-factor well-factorability plus growing-residue uniformity**, not lack of exponent distribution.
- Prime-modulus reciprocal and generic large-sieve reorganizations do not close a fixed post-root interval after all outer factors are restored.

So G212 yields a constructive narrowing of the Route098 residual, plus a no-go certificate against the wrong physical little-`o` target.  Goldbach remains open.
