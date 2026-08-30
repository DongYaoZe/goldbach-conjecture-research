# G155 RESULT — rough-Möbius BV transfer clears the power Type-I sector, but not Type II

Date: 2026-08-31  
Durable child: `goldbach-g155-260829`  
Logical session: `s_3ce37fb152e2d71d1588d897`

## Executive verdict

Let
\[
\rho_y(n):=\mu(n)\mathbf 1_{P^-(n)>y},
\qquad
g_y(n):=\mathbf 1_{P^-(n)>y}.
\]
For the Route082/084 admissible subpower ranges, including the enlarged G154 all-orders window, the rough Möbius sequence really does satisfy a **uniform arbitrary-log Bombieri--Vinogradov theorem**. The dependence of `y` on the ambient `N` is not a fatal quantifier defect: Granville--Shao 1706.05710 explicitly introduces uniform finite-`x` versions precisely because the abstract global theorem is otherwise awkward for functions whose definition depends on `x`.

More precisely, on a macroscopic length `X` with `log X \asymp log N`, for every fixed `A>0` there is a fixed `B=B(A)` such that, uniformly for every allowed moving threshold `2<=y<=alpha(N)`,
\[
\boxed{
\sum_{q\le \sqrt X/(\log X)^B}
\max_{(a,q)=1}
|\Delta(\rho_y,X;q,a)|
\ll_A \frac{X}{(\log X)^A}.
}
\tag{G155.1}
\]
The same statement holds for `g_y`. Dyadic intervals, endpoint truncations, and fixed powers of logarithmic weights follow by differencing/partial summation with spare log powers.

The exact structural inputs are all valid:
\[
\boxed{\rho_y*g_y=\delta_1,}
\tag{G155.2}
\]
both functions are 1-bounded multiplicative functions in Granville--Shao's class `C`, and on primes
\[
\rho_y(p)=-\mathbf1_{p>y},
\qquad
g_y(p)=\mathbf1_{p>y}.
\tag{G155.3}
\]
The prime-restricted BV hypothesis therefore reduces to the classical prime Bombieri--Vinogradov theorem plus deletion of the primes `p<=y`. Because every admissible `y=N^{o(1)}`, the total deletion error up to root-minus-log moduli is `N^{1/2+o(1)}`, hence smaller than `N/log^A N` for every fixed `A`.

For `rho_y`, Route082/G153/G154's uniform additive-phase cancellation supplies the needed Siegel--Walfisz input. For `g_y`, the nonzero sieve main must be retained: the one-dimensional fundamental lemma, at level at least a fixed power below `X`, gives equidistribution of `y`-rough integers in reduced polylogarithmic progressions with relative error governed by the rough depth. In the G154 all-orders window
\[
u:=\frac{\log X}{\log y},\qquad
\frac{u\log u}{\log\log X}\to\infty,
\tag{G155.4}
\]
that error beats every fixed logarithmic power. Thus both SW hypotheses required by the Granville--Shao inverse criterion are uniform in the moving threshold.

There is an independent cross-check: Fouvry--Tenenbaum, *Multiplicative functions in large arithmetic progressions and applications* (arXiv:2004.04766), prove a uniform root-minus-log BV theorem for their class of essentially periodic multiplicative functions. The step-function prime values of `rho_y` and `g_y` fit that framework after placing the moving threshold at a partition boundary. This independently confirms the root-minus-log conclusion and removes any residual concern that the Granville--Shao proof constants secretly depend on a fixed global function.

### Consequence for G152

For a fixed least prime `p`, the long rough variable has natural length
\[
X_p\asymp N/p.
\]
Hence the legal rough-Möbius modulus range is
\[
Q_p\le
\frac{\sqrt{N/p}}{(\log N)^{B(A)}}.
\tag{G155.5}
\]
Uniformly for every `p<=alpha`, the worst case is
\[
\boxed{
Q_*:=\frac{\sqrt{N/\alpha}}{(\log N)^{B(A)}}.
}
\tag{G155.6}
\]
Since `alpha=N^{o(1)}`, this contains `N^{1/2-delta}` for every fixed `delta>0` once `N` is large. It should **not** be advertised uniformly as `sqrt N/log^C N`, because `alpha` itself may exceed every fixed power of `log N`.

At the exact pre-peel Type-I equation
\[
ab+pr=N,
\tag{G155.7}
\]
fixing the Vaughan divisor `a` gives the rough progression
\[
r\equiv N\bar p\pmod a.
\tag{G155.8}
\]
The existing Route064 primitive/nonprimitive bookkeeping is important here. After the globally arbitrary-log-negligible nonprimitive packet is removed, `(pr,N)=1`; because `a|(N-pr)`, this implies `(a,N)=1`, and (G155.8) is a reduced residue. Thus no illegal application of a reduced-residue BV theorem is needed. The already-audited proper-prime-power/nonprimitive sectors remain separate negligible bookkeeping.

With the illustrative old choice `U=V=N^{1/3}`, the `a_3` Type-I modulus is `a<=V`, but the `a_2` coefficient can reach `a<=UV=N^{2/3}`. Therefore one may **not** simply append (G155.1) to the frozen G126 parameters and claim every Type-I term is gone: there remains the formal band `Q_*<a<=N^{2/3}` in `a_2`.

That band is a parameter artifact, not a structural obstruction. Vaughan's identity is exact for arbitrary `U,V>1`. Retune, for example,
\[
U=V\asymp Q_*^{1/2}(\log N)^{-C}
\tag{G155.9}
\]
with enough fixed logarithmic slack. Then
\[
UV<Q_*,\qquad V<Q_*,
\]
so every `a_2` and `a_3` Type-I modulus lies inside the rough-Möbius BV range. The short `a_1` boundary becomes even smaller than in the old `N^{1/3}` choice. Coefficients `|alpha_2(a)|<<log N`, the `log b` weight in `a_3`, dyadic/end-point decompositions, the outer prime sum
\[
\sum_{p<=alpha}\frac1p\ll\log\log\alpha
\]
and even the hostile stress weight
\[
\sum_{p<=alpha}\frac{\log p}{p}\ll\log\alpha\le\log N
\]
all cost only fixed logarithmic powers after the fixed `A` in (G155.1) is increased. No Cauchy in the least-prime variable is needed.

Thus the G152 classification is sharpened to
\[
\boxed{
\text{all genuine Vaughan Type-I discrepancy blocks can be removed to arbitrary logs.}
}
\tag{G155.10}
\]
This statement includes power-size Type-I moduli up to the natural root-minus-subpower boundary (G155.6), after legal Vaughan retuning. The explicit principal/local mains must still be retained and recombined with the complete Route085/G151 centering; BV controls discrepancies, not raw sums with their mains deleted.

What remains is the `a_4`/balanced bilinear sector. After the sign-preserving quotient-prime peel, its theorem-facing geometry is still
\[
\boxed{ab+pcd=N.}
\tag{G155.11}
\]
Retuning Vaughan merely moves the Type-I/Type-II boundary downward to roughly `N^{1/4-o(1)}` per factor; it does not produce cancellation in the simultaneous prime quotient. The outer `p,c` Möbius sign must still survive until it interacts with the reflected-prime structure. No Granville--Shao, Fouvry--Tenenbaum, Bettin--Chandee, DFI, ABL, Wright, or current 2026 rough-Cramér-model theorem audited here supplies the fixed-even-`N` pre-Cauchy Type-II estimate required by Route070/085.

Therefore:

- rough-Möbius one-variable BV: **proved uniformly to arbitrary logarithmic order**;
- power-range Vaughan Type I: **cleared after legal parameter retuning**;
- frozen `U=V=N^{1/3}` by itself: **not enough; leaves an artificial `a_2` band**;
- balanced Type II / `ab+pcd=N`: **still open**;
- coupled Route085 minor coordinate: **still the logically correct remaining object**;
- Goldbach conjecture: **open**.

---

## 1. Exact inverse and class-C audit

At every prime power, (G155.2) is coefficientwise exact.

If `p<=y`, both `rho_y(p^k)` and `g_y(p^k)` vanish for `k>=1`, so their convolution is zero at every positive prime-power exponent.

If `p>y`,
\[
g_y(p^j)=1\quad(j>=0),
\qquad
\rho_y(1)=1,\quad \rho_y(p)=-1,\quad \rho_y(p^j)=0\ (j>=2),
\]
so the local convolution is `1-1=0` at every `p^k`, `k>=1`.

Their Dirichlet series are
\[
G_y(s)=\prod_{p>y}(1-p^{-s})^{-1},
\qquad
R_y(s)=\prod_{p>y}(1-p^{-s}),
\]
so `R_y(s)G_y(s)=1`. The generalized von Mangoldt coefficients have magnitude exactly `Lambda(p^k)` on primes `p>y` and vanish for `p<=y`; hence both functions lie in class `C`, uniformly in `y`. Also `|rho_y(n)|,|g_y(n)|<=1`.

---

## 2. What Granville--Shao actually says

The primary TeX of arXiv:1706.05710 defines
\[
\Delta(f,x;q,a)
=\sum_{n\le x\atop n\equiv a(q)}f(n)
-\frac1{\phi(q)}\sum_{n\le x\atop(n,q)=1}f(n),
\]
and its BV hypothesis as
\[
\sum_{q\le \sqrt x/(\log x)^B}
\max_{(a,q)=1}|\Delta(f,x;q,a)|
\ll_A x(\log x)^{-A}
\]
for every fixed `A`, with a suitable `B(A)`.

Its global main theorem says, for convolution inverses `f,g in C`, that BV for both is equivalent to SW for both plus BV for the prime restriction. Crucially, the paper immediately warns that the global formulation is inconvenient when `f` depends on the chosen `x`, and then states uniform finite-`x` versions. The quantitative theorem used in the forward direction takes a fixed ambient `x`, assumes prime-restricted BV uniformly over the necessary `X` interval and a sufficiently strong SW estimate over `X` comparable to `x`, and concludes root-minus-log BV at `x`. All constants are controlled by the displayed exponents, not by a hidden globally fixed `f`.

Applying that uniform theorem first to `rho_y` and then to `g_y` is legitimate because their prime restrictions differ only by sign and the moving finite deletion `p<=y`.

---

## 3. Uniform SW for rho_y

Route082/G153 proves on macroscopic intervals
\[
\sup_{\theta\in\mathbb R}
\left|\sum_{n\le X}\rho_y(n)e(n\theta)\right|
\ll_A X(\log X)^{-A}
\tag{G155.12}
\]
uniformly in the promoted moving threshold. G154 re-optimizes the smooth-divisor Rankin tail and extends the all-orders sufficient range to (G155.4).

For a reduced residue `b mod k`, finite Fourier inversion gives
\[
\sum_{n\le X\atop n\equiv b(k)}\rho_y(n)
=\frac1k\sum_{h(k)}e(-bh/k)
\sum_{n\le X}\rho_y(n)e(hn/k),
\]
so (G155.12) directly gives arbitrary-log cancellation in one residue class with **no factor `k` loss**: the `k` characters are accompanied by `1/k`.

The coprime average is treated by the same bound after the standard finite inclusion/exclusion over the primes dividing a polylogarithmic modulus, with spare log powers; equivalently one may use G131's rough-Möbius SW lemma. Therefore
\[
\Delta(\rho_y,X;k,b)\ll_A X(\log X)^{-A}
\]
for every fixed polylogarithmic modulus range required by Granville--Shao.

This is stronger than merely saying the total mean is small: it supplies the exact `1/phi(k)` normalization in their definition.

---

## 4. Uniform SW for g_y and its nonzero main

For
\[
g_y(n)=\mathbf1_{(n,P(y))=1},
\qquad P(y)=\prod_{p\le y}p,
\]
one must not replace the sequence by a mean-zero model. The principal sieve density is nonzero.

Apply the one-dimensional fundamental lemma to the progression `n\equiv b (mod k)`, `(b,k)=1`, with a sieve level `D` chosen as a fixed power of `X` below the natural square-root barrier. The local density is the same as the density in the full coprime population, so the main term is exactly the Granville--Shao normalization
\[
\frac1{\phi(k)}
\sum_{n\le X\atop(n,k)=1}g_y(n).
\]
The fundamental-lemma error has exponential decay in the sieve depth `s=log D/log y`; after optimization it is of the familiar form
\[
X\,\operatorname{polylog}(X)\exp\{-c u\log(2+u)\},
\qquad u=\frac{\log X}{\log y}.
\tag{G155.13}
\]
Hence (G155.4) makes it `O_A(X/log^A X)` uniformly in `y`. Polylogarithmic `k` only changes the local factor and costs fixed logs.

This is exactly why the larger G154 cutoff remains legal: the rough-number SW input has the same optimized `u log u` frontier as the rough-Möbius Rankin/Perron ledger. No fixed-`y` assumption is needed.

---

## 5. Prime restriction

On primes,
\[
\rho_y\mathbf1_{\mathbb P}=-\mathbf1_{p>y}
=-\mathbf1_{\mathbb P}+\mathbf1_{p\le y}.
\]
Classical prime BV handles the complete prime sequence.

For the deleted initial primes, trivially
\[
\sum_{q\le Q}\max_a
|\Delta(\mathbf1_{p\le y},X;q,a)|
\ll Q\pi(y)+\pi(y)\log Q
\ll Qy\log X.
\]
At `Q<=sqrt X/log^B X` and `y=X^{o(1)}` this is
\[
X^{1/2+o(1)}=O_A(X/log^A X)
\]
for every fixed `A`. The same argument applies to the prime restriction of `g_y`.

Thus the moving cutoff causes no prime-BV leakage.

---

## 6. Why the 1703.06865 theorem must not be confused with this result

Granville--Shao 1703.06865 has two distinct statements relevant to the audit.

First, its broad theorem for an arbitrary class-C multiplicative function satisfying only a `1`-SW condition saves merely about
\[
(\log x)^{1-\varepsilon}.
\]
That is qualitatively useful but cannot replace an arbitrary-log Type-I requirement.

Second, the paper proves a beyond-root result up to
\[
Q\le x^{20/39-\delta}
\]
for a **fixed integer residue** satisfying
\[
1\le |a|\ll Q.
\]
This does not match the Goldbach Type-I switching. The residue is `N\bar p mod q` and therefore varies with the modulus; representing it by the fixed integer `N` violates `|a|<<Q` in the relevant range. Thus the `20/39` theorem cannot be imported to enlarge (G155.6).

The correct theorem-facing range for the Goldbach Type-I application is the max-over-reduced-residue root-minus-log theorem (G155.1), not the fixed-residue `20/39` theorem.

---

## 7. Exact Type-I insertion before Cauchy

Before quotient-prime peeling, Route070/G126 has
\[
\sum_{p\le\alpha}\omega_p
\sum_r\rho_{y_p}(r)\Xi_{p,N}(r)\Lambda(N-pr),
\]
with `y_p=p` for the canonical least-prime packet or `y_p=alpha` for the clean packet.

Vaughan gives the three nonboundary convolution classes. In the `a_2` and `a_3` classes, fixing the short convolution variable `a` leaves the rough progression (G155.8). The long variable has scale `N/p`, so (G155.5) is the exact BV interface.

The Type-I coefficients cost only logarithms:
\[
|\alpha_2(a)|\le\log a,
\qquad
\beta_3(b)=\log b.
\]
BV is maximal over the residue, so the residue's dependence on `p` is harmless after primitivity. Initial/dyadic moving endpoints are handled by applying BV at the two endpoints and partial summation. The squarefree selector is already built into `rho_y`; the rough selector is its definition rather than an extra weight.

Summing the fixed-`p` discrepancy over `p` gives at worst the harmonic factors recorded in the executive verdict. Therefore enough spare fixed log powers make the complete Type-I error `O_A(N/log^A N)`.

No large Cauchy in `p`, `r`, or `q=pc` occurs in this clearance, so the Möbius sign is not squared away.

---

## 8. Parameter retuning and the exact survivor

With the old illustrative `U=V=N^{1/3}`:

- `a_1`: short boundary, negligible;
- `a_3`: short modulus `a<=V=N^{1/3}`, now inside (G155.6);
- `a_2`: modulus may reach `UV=N^{2/3}`, so its upper range is not covered by root-minus-log BV;
- `a_4`: genuine bilinear Type II.

Choosing instead (G155.9) makes the first three bullets completely legal while preserving an exact Vaughan identity. One has `U,V=N^{1/4-o(1)}` in the adaptive subpower regime. The resulting `a_4` block has both factors bounded below at roughly this scale and is the genuine balanced sector.

After the exact quotient-prime peel, it becomes the same signed simultaneous-prime packet
\[
\sum_{ab+pcd=N}
\omega_p\alpha_a\beta_b\mu(c)\Lambda(d)
\frac{\Xi}{\log(cd)}.
\]
No one-variable BV theorem controls that object. In particular, fully recombining the `c,d` peel simply reconstructs the original rough Möbius parity coefficient, while performing Cauchy first destroys its sign. G150/G151 remove the local major only after legal whole-packet recombination; Route085 leaves the coupled fixed-target minor coordinate.

Thus G155 removes a genuine intermediate obstruction but leaves the final one exactly where the previous hostile audits placed it.

---

## 9. Current-literature check through 2026

Besides the two Granville--Shao primary sources, this audit checked:

- Fouvry--Tenenbaum, arXiv:2004.04766, whose central absolute-value theorem gives root-minus-log arbitrary-log distribution uniformly for a large multiplicative-function class and independently corroborates the rough-selector conclusion;
- the current Grimmelt--Teräväinen rough/Cramér-model source used in the project generation, including its power-saving BV with low-conductor-character mains and its rough-model fundamental-lemma machinery.

The latter is powerful for its intended Chen/transference setting but does not provide a stronger directly matching theorem for the signed fixed-target `ab+pcd=N` packet. No audited 2026 source upgrades the relevant **max-over-residue, selector-preserving, fixed-even-N** Type-II interface beyond the conclusion above.

---

## 10. Hostile classification

| claim | verdict |
|---|---|
| `rho_y*g_y=delta_1` | **exact coefficientwise identity** |
| `rho_y,g_y` are 1-bounded class-C multiplicative | **yes, uniformly in y** |
| moving `y(N)` invalidates Granville--Shao | **no; uniform finite-x theorem addresses this** |
| rough-Möbius SW | **arbitrary logs in Route084/G154 window** |
| rough-number `g_y` SW | **arbitrary logs with nonzero sieve main retained** |
| prime restriction BV | **classical prime BV + negligible moving initial deletion** |
| full `rho_y` BV | **yes, root-minus-log, arbitrary logs** |
| full `g_y` BV | **yes, root-minus-log, arbitrary logs** |
| uniform modulus range over `p<=alpha` | **`sqrt(N/alpha)/log^B N`** |
| may call that `sqrt N/log^C N` uniformly | **no** |
| every fixed `N^(1/2-delta)` Type-I modulus eventually legal | **yes** |
| 1703 general theorem gives arbitrary logs | **no; only `log^(1-eps)` in that branch** |
| 1703 `20/39` theorem applies to Goldbach residue | **no; fixed/small-residue interface mismatch** |
| frozen `U=V=N^(1/3)` clears all Type I | **no; artificial `a_2` band remains** |
| legal Vaughan retuning clears all Type I | **yes** |
| explicit Type-I local mains may be discarded | **no; retain/recombine them** |
| balanced Type II is closed | **no** |
| `ab+pcd=N` survivor removed | **no** |
| Goldbach proved | **no** |

## Final research status

**G155 succeeds as a Type-I upgrade.** The one-variable rough Möbius selector has the full arbitrary-log root-minus-log distribution that G152 lacked, and after a legal choice of Vaughan parameters the power-range Type-I sector is no longer an independent obstruction. The first genuinely surviving analytic problem is still the balanced selector-preserving fixed-target Type-II/coupled-minor correlation. No Goldbach closure follows.
