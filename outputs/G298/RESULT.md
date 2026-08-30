# G298 RESULT — Route124 primary-source exponent audit

## Verdict

**The Route124 Bettin--Chandee/Wright exponent ledger itself passes.** After exact quotient isolation and Poisson, the correct largest-frequency theorem map is
\[
\boxed{A_{\rm th}\asymp A/d,\quad M_{\rm th}=Y/d,\quad N_{\rm th}=A/d,\quad R=1,\quad \vartheta=\pm N/d,}
\]
with Poisson prefactor `d/A` and conductor
\[
\boxed{\left(1+\frac{|\vartheta|A_{\rm th}}{M_{\rm th}N_{\rm th}}\right)^{1/4}
=\left(1+\frac NY\right)^{1/4}.}
\]
The fifth Wright term is exactly
\[
\boxed{N^{1/4}A^{11/8}Y^{1/4}N^{o(1)}},
\]
so for `A=N^alpha`, `Y=N^gamma`,
\[
\boxed{E_5=\frac{2+11\alpha+2\gamma}{8}},
\qquad
\boxed{E_5=1\iff 11\alpha+2\gamma=6}.
\]
Thus `11 alpha+2 gamma <= 6-delta` gives the advertised `N^{1-delta/8+o(1)}` power margin. The other four terms are strictly smaller throughout the Route124 polygon `alpha>=1/2`, `gamma>=0`.

However, the audit found **two primary-source citation/text errors** and **one structural redundancy**. Route124 should be patched accordingly; Goldbach remains open.

## 1. Exact phase and theorem map

Write `d=(a,y)`, `a=dm`, `y=dn`, `K=N/d`. On nonzero Möbius support, `d,m,n` are pairwise coprime, `d|N`, and
\[
mb+n=K,\qquad m\asymp A/d,\quad n\asymp Y/d.
\]
Use a smooth `V` supported around 1 and containing no other integer to replace the equality exactly by the progression `b\equiv K\bar m (mod n)` with multiplier `V((K-mb)/n)`. Poisson in `b` gives
\[
\frac1n e\!\left(\frac{hK\bar m}{n}\right)
\int F(x)V\!\left(\frac{K-mx}{n}\right)e\!\left(-\frac{hx}{n}\right)dx.
\]
Changing variables `u=(K-mx)/n` contributes `1/m` and the phase `e(-hK/(mn))`. Since
\[
\frac{\bar m}{n}+\frac{\bar n}{m}\equiv\frac1{mn}\pmod1,
\]
the phase becomes **exactly**
\[
\boxed{e\!\left(-\frac{Kh\bar n}{m}\right)}.
\]
So no reciprocity correction was discarded: it cancels with the Poisson-integral change-of-variable phase.

The `u`-integral truncates to `|h|\ll(A/d)(\log N)^C`; after dyadic decomposition the largest block has `H\asymp A/d`. Smooth separation of the normalized joint amplitude costs only polylogs. Splitting signs of `h` gives `vartheta=\mp K`, so the Wright variables are precisely those in the verdict.

## 2. Hypotheses and nonprimitive phases

Wright 2026, Theorem 2.1 (arXiv:2604.25177v2, printed p.4) assumes `M_th\ll N_th^2` and `R\ll M_th^C`. Here
\[
M_{\rm th}\ll N_{\rm th}^2
\iff Yd\ll A^2.
\]
In the claimed polygon, `gamma<=1/4<alpha`; also `d\ll Y`. Hence `Yd\ll Y^2\ll A^2`, so the hypothesis holds with room. `R=1` makes the second hypothesis automatic.

The fixed target is legal: Wright's setup takes `vartheta` to be a nonzero integer, and `d|N` makes `vartheta=\pm N/d` exactly such an integer. The theorem is pointwise in `vartheta`, with its dependence shown by the conductor; it does not require averaging the Goldbach target.

At `R=1`, the only inverse condition is `(m_th,n_th)=1`, here `(n,m)=1`. There is **no** theorem requirement `(vartheta,n_th)=1`, `(h,n_th)=1`, or primitive additive frequency. Thus no suppressed unit/nonprimitive condition blocks this application.

## 3. All five exponents

After L2 norms, the theorem length factor, the Poisson factor `d/A`, and the conductor, the common power before Wright's five bracket terms is
\[
N^{1/4}AY^{3/4}d^{-2}N^{o(1)}.
\]
Using Theorem 2.1 **as stated** gives
\[
\begin{array}{c|c|c}
 i & \text{bound before }d\text{-sum} & E_i\text{ for }A=N^\alpha,Y=N^\gamma\\ \hline
1&N^{1/4}A^{7/8}Y^{3/4}d^{-15/8}&\frac14+\frac78\alpha+\frac34\gamma\\
2&N^{1/4}A^{9/8}Y^{1/2}d^{-15/8}&\frac14+\frac98\alpha+\frac12\gamma\\
3&N^{1/4}A^{4/5}Y^{17/20}d^{-19/10}&\frac14+\frac45\alpha+\frac{17}{20}\gamma\\
4&N^{1/4}AY^{11/20}d^{-9/5}&\frac14+\alpha+\frac{11}{20}\gamma\\
5&N^{1/4}A^{11/8}Y^{1/4}d^{-15/8}&\frac14+\frac{11}{8}\alpha+\frac14\gamma.
\end{array}
\]
Every `d` exponent is `<-1`, so the `d|N` family causes no power loss.

Inside `alpha>=1/2`, `gamma>=0`, `11 alpha+2 gamma<=6`,
\[
\begin{aligned}
E_5-E_1&=(\alpha-\gamma)/2,\\
E_5-E_2&=(\alpha-\gamma)/4,\\
E_5-E_3&=(23\alpha-24\gamma)/40,\\
E_5-E_4&=3(5\alpha-4\gamma)/40,
\end{aligned}
\]
all strictly positive. Hence the fifth term is uniquely binding and the boundary `11 alpha+2 gamma=6` is exact.

Reusable exact checker: `outputs/G298/exponent_audit.py`; recorded run: `CHECK_OUTPUT.txt`.

## 4. Primary-source corrections

### Bettin--Chandee equation number

Bettin--Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769v1 / Adv. Math. 328 (2018), printed p.25:

- equation **(7.1)** is the four-term unperturbed asymmetric estimate with conductor exponent `1/4`;
- equation **(7.2)** is the two-term **smooth-perturbation** estimate with conductor exponent `1/2`, used for the reciprocity swap.

Wright p.4 says that his Theorem 2.1 with `R=1` “is (7.2) of [BC]”. For the audited BC primary source this is not literally correct. The relevant unperturbed source is **BC (7.1)**; Wright's five-term `R=1` proof is a de-absorbed/weaker presentation of that estimate.

So Route124 should **not cite BC (7.2) as the five-term theorem**.

### Wright term-3 typo/inconsistency

Wright Theorem 2.1 on printed p.4 states term 3 with denominator `A^{1/20}`, while the final proof display on printed p.7 has `A^{3/10}`. The latter agrees with the preceding proof algebra and with BC (7.1) when `R=1`. It is stronger for `A>=1`, so the weaker p.4 theorem statement used above is still supported; the binding fifth term and boundary are unchanged.

With the proof-corrected third term one gets the still smaller
\[
E_{3,\rm proof}=\frac14+\frac{11}{20}\alpha+\frac{17}{20}\gamma,
\qquad d^{-33/20}.
\]

## 5. Zero mode and a stronger literal-block bound

The Poisson zero mode satisfies
\[
|S_{d,h=0}|\ll (Y/d)\log N,
\]
so after `d|N` it is harmless throughout the claimed polygon.

More importantly, **for the literal Route124 block as written, Bettin--Chandee is unnecessary in this polygon**. Fixing `y` leaves `ab=N-y`, hence
\[
|S_{A,B,Y}(N)|
\ll (\log N)\sum_{y\asymp Y}\tau(N-y)
\ll YN^{o(1)}\log N.
\]
The Route124 polygon has `gamma<=1/4`, so this is already `N^{1/4+o(1)}`, much stronger than the BC/Wright endpoint estimate. Route111's exact residual supplies no compensating `N/Y` outer family; only polylogarithmic factors are restored.

Therefore the source-level BC/Wright exponent statement is correct, but **Route124 does not create genuinely new coverage for the literal displayed block**. Any intended normalization or replicated outer family that makes the BC estimate necessary must be written explicitly before novelty is claimed.

## Final classification

- quotient-isolating Poisson/reciprocity phase: **PASS**;
- `A_th,M_th,N_th`, conductor, fixed `vartheta`: **PASS**;
- Wright `M_th\ll N_th^2`: **PASS**;
- hidden primitive/unit condition: **NO**;
- five exponent ledger: **PASS**;
- exact boundary `11 alpha+2 gamma=6`: **PASS**;
- Wright -> BC `(7.2)` citation: **INCORRECT; use BC (7.1)**;
- Wright p.4/p.7 term-3 `A` exponent: **SOURCE TYPO/INCONSISTENCY; proof is stronger**;
- genuinely new Route124 coverage for the literal block: **NO, trivial divisor bound already dominates**;
- **Goldbach conjecture: OPEN**.
