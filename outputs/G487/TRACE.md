# G487 TRACE — intermediate-residual hybrid Cauchy/prime average for Route213

Date: 2026-08-30
Durable child: `goldbach-g487-260830`
Logical session: `s_ce3b7dbe034a05d16f59dc5d`

## T0. Protocol and scope

Task: on the Route213 giant-prime/tiny-residual complement, for intermediate
\[
0<\rho<\lambda:=2\beta-1,
\qquad \frac9{16}<\beta<\frac7{12},
\]
do not automatically pay the residual family `r~R=N^rho` in L1. Test whether Cauchy/large sieve in `r`, combined with a prime reciprocal theorem in the giant prime `p` and the Route205 reciprocal modulus average `n~N^beta`, yields enough gain to beat the exact Route213 deficit `(lambda-rho)/4`.

No sibling-duplicate blind fence is stated in `tasks/G487.md`. Only `outputs/G487` is writable. Fixed adversarial `N` throughout. No Lean/lake. No push. Goldbach remains open.

Fresh Goal-mode LWS session was started and bound normally:

`goldbach-g487-260830 session=s_ce3b7dbe034a05d16f59dc5d`.

Pre-write baseline: `outputs/G487` was absent and scope-restricted Git status was empty.

## T1. Source ledger

Read project sources:

- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G487.md` — SHA-256 `ddc8d0ff67f972831ba6d6289db8aed5eb55166df10023d7cdf791e1749e3aab`.
- Route205 — SHA-256 `633d37c5a1716cc27c5160a4d0b4678296c8f6795d3860d4444871e74c8207fd`.
- Route210 — SHA-256 `bca58ea99708ef79ea4101be5f0e812970193ca9e690f298c1cab92023b00ee8`.
- Route213 — SHA-256 `27d258e8bef74d3d51aee927c6ae5d85c900b9e50425516dbe3ee24e19cd3e20`.
- G471 RESULT — SHA-256 `f67830dc522b3d3fbe577ca1b7564736d69650920cb0d5f1a821ee81117725bc`.
- G474 RESULT — SHA-256 `806757ebe9ee4e9d2ba3adaff87d1bc15fe8c29699cadc0b2057b849c076173e`.

Primary sources independently inspected:

1. Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156 (2012), Theorem 2. Cached PDF SHA-256:
   `2b1b0690e08489b077bb632fef2d6ea777ebe6684dc02efe5d6af9e67127cbda`.
   Printed theorem:
   \[
   \sum_{q\asymp Q}\max_{(a,q)=1}|S_q(a;x)|
   \ll_\varepsilon
   \bigl(Q^{11/10}x^{4/5}+Qx^{11/12}\bigr)Q^\varepsilon,
   \qquad Q^{1/2}\le x\le2Q.
   \tag{T1.1}
   \]
   Section 3 proves the same shape for short multiplicative prime intervals.

2. A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2. Cached PDF SHA-256:
   `e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.
   Source TeX SHA-256:
   `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.
   Theorem 1.1 states
   \[
   \sum_{q\asymp Q}\max_{(a,q)=1}|S_q(a;x)|
   \ll_ε
   \left(Q^{5/4}x^{5/8}+Qx^{9/10}+Q^{7/6}x^{13/18}\right)Q^\varepsilon,
   \tag{T1.2}
   \]
   for `Q^(2/3)<=x<=Q^(3/2)`.
   Irving also quotes Baker's stronger shorter-prime-range bound (T1.1).

The main G487 conclusion below depends on the *interface form* of these theorems: they are L1 averages over the modulus of a scalar **maximum over one numerator**. They are not vector-valued L2 theorems in a family of numerators indexed by `r`.

## T2. Exact Route213 model after reciprocity

On the Route205 complement write
\[
q=pr\asymp N^{1/2},
\qquad p\text{ prime},
\qquad r\asymp R=N^\rho,
\qquad p\asymp Y=N^{1/2-\rho}.
\tag{T2.1}
\]
Because `q` is squarefree and `p\nmid r`,
\[
\boxed{\mu(q)=-\mu(r).}
\tag{T2.2}
\]
Thus the residual Möbius sign is genuinely available and must not be discarded before testing a hybrid theorem.

Route205 additive reciprocity turns the grouped Type-III product
\[
n=d\ell k\asymp X=N^\beta
\tag{T2.3}
\]
into the modulus. At one nonzero material frequency `h`, up to inherited smooth/log factors, the core is
\[
\boxed{
\mathcal S_h
=\sum_{n\asymp X}\eta_n
\sum_{r\asymp R}\mu(r)
\sum_{p\asymp Y\atop p\ { \rm prime}}
 e_n\!\left(-K\overline{rp}\right),
}
\tag{T2.4}
\]
where `K=Nh`, `|h|\ll H=QP/N=N^{\beta-1/2}`, and `|\eta_n|\le N^{o(1)}` after grouping the Type-III representations.

The Archimedean reciprocity factor `e(K/(npr))` has bounded variation because on physical support `|K|\ll npr`; partial summation costs only `N^{o(1)}`.

The Route125 `H^{-1}` Poisson normalization and the complete material-frequency family of length `H` cancel at fixed-power scale, exactly as in Route205/G471. G487 therefore compares the restored exponent of (T2.4) directly against `1`. No hidden `H^{1/2}` credit is taken.

## T3. Route213 deficit to beat

With the residual `r` used as Irving's short factor, Route213 obtains
\[
E_1=\beta+\frac14+\frac\rho2,
\qquad
E_2=\frac\beta2+\frac34-\frac\rho4.
\tag{T3.1}
\]
On the full complement `0<=rho<=lambda`, `E_1<1`; the only obstruction is
\[
\boxed{
E_2-1
=\frac{2\beta-1-\rho}{4}
=\frac{\lambda-\rho}{4}.
}
\tag{T3.2}
\]
This is the exact local deficit that any hybrid theorem must beat.

## T4. Scalar Baker plus absolute residual restoration gives no cell

For fixed `r`, multiplication by `\bar r` only changes Baker's numerator. With
\[
Q_{\rm Baker}=X=N^\beta,
\qquad x=Y=N^{1/2-\rho},
\tag{T4.1}
\]
Baker's range condition `X^(1/2)<=Y<=2X` holds throughout the Route213 strip: the lower inequality is
\[
\frac12-\rho\ge\frac\beta2,
\]
which follows from `rho<=2beta-1` and `beta<2/3`; the upper inequality is automatic.

Paying the residual family in L1 gives
\[
R\left(X^{11/10}Y^{4/5}+XY^{11/12}\right)N^{o(1)}.
\tag{T4.2}
\]
The two restored exponents are
\[
\boxed{F_{\rm abs,1}=\frac{11}{10}\beta+\frac25+\frac15\rho,}
\tag{T4.3}
\]
\[
\boxed{F_{\rm abs,2}=\beta+\frac{11}{24}+\frac1{12}\rho.}
\tag{T4.4}
\]
Both exceed `1` throughout `9/16<beta<7/12`, `rho>=0`. Already at the most favorable wall point `(beta,rho)=(9/16,0)` they are
\[
F_{\rm abs,1}=\frac{163}{160}>1,
\qquad
F_{\rm abs,2}=\frac{49}{48}>1.
\tag{T4.5}
\]
So the scalar prime theorem alone opens no Route213 cell.

## T5. What a genuine square-root residual theorem would achieve

Suppose, as the desired hybrid, that the entire residual family could be restored only through its L2 norm `||c||_2`, so for `c_r=mu(r)` one pays `R^{1/2}` rather than `R`:
\[
\sum_{n\asymp X}
\left|
\sum_{r\asymp R}c_r
\sum_{p\asymp Y\atop p\ { \rm prime}}
 e_n(K\overline{rp})
\right|
\ll
\|c\|_2
\left(X^{11/10}Y^{4/5}+XY^{11/12}\right)N^\varepsilon.
\tag{T5.1}
\]
Then the restored exponents would be
\[
\boxed{F_{\rm vec,1}=\frac{11}{10}\beta+\frac25-\frac3{10}\rho,}
\tag{T5.2}
\]
\[
\boxed{F_{\rm vec,2}=\beta+\frac{11}{24}-\frac5{12}\rho.}
\tag{T5.3}
\]
The two conditions `<1` are
\[
\rho>\frac{11\beta-6}{3},
\tag{T5.4}
\]
\[
\rho>\frac{12}{5}\left(\beta-\frac{13}{24}\right).
\tag{T5.5}
\]
Their difference is
\[
\frac{11\beta-6}{3}
-\frac{12}{5}\left(\beta-\frac{13}{24}\right)
=\frac{38\beta-21}{30}>0
\tag{T5.6}
\]
for `beta>9/16`, so (T5.4) is binding.

Hence the exact hypothetical deletion band is
\[
\boxed{
\frac{11\beta-6}{3}<\rho<\lambda=2\beta-1,
}
\tag{T5.7}
\]
with fixed positive margins. Its width is
\[
\boxed{
\lambda-\frac{11\beta-6}{3}
=\frac{3-5\beta}{3}>0
}
\tag{T5.8}
\]
throughout the whole Route213 beta strip.

Examples:
\[
\begin{array}{c|c|c|c}
\beta&\lambda&\rho_{\min}&\text{band width}\\ \hline
9/16&1/8&1/16&1/16\\
23/40&3/20&13/120&1/24\\
7/12\ (\text{limit})&1/6&5/36&1/36
\end{array}
\tag{T5.9}
\]
Thus the square-root residual loss would indeed still leave a genuine nonempty fixed-power band. This is a positive theorem target, not a published theorem consequence.

Against the Route213 deficit, the gains of (T5.2)--(T5.3) over `E_2` are
\[
E_2-F_{\rm vec,1}
=\frac{7-12\beta+\rho}{20},
\tag{T5.10}
\]
\[
E_2-F_{\rm vec,2}
=\frac7{24}-\frac\beta2+\frac\rho6.
\tag{T5.11}
\]
Requiring either to exceed `(lambda-rho)/4` reproduces exactly (T5.4)--(T5.5).

## T6. Hostile check: ordinary Cauchy does NOT prove (T5.1)

For fixed primitive modulus `n`, define the prime reciprocal sum
\[
S_n(a;Y):=\sum_{p\asymp Y\atop p\text{ prime}}w_p\,e_n(a\bar p).
\tag{T6.1}
\]
The Route213 numerators are
\[
a_r=-K\bar r\pmod n.
\tag{T6.2}
\]
Cauchy in the residual family gives
\[
\left|\sum_{r\asymp R}\mu(r)S_n(a_r;Y)\right|
\le
R^{1/2}
\left(\sum_{r\asymp R}|S_n(a_r;Y)|^2\right)^{1/2}.
\tag{T6.3}
\]
But Baker Theorem 2 supplies only the scalar quantity
\[
M_n:=\max_{(a,n)=1}|S_n(a;Y)|
\tag{T6.4}
\]
and its L1 modulus average. From that theorem alone,
\[
\left(\sum_r|S_n(a_r)|^2\right)^{1/2}
\le R^{1/2}M_n,
\tag{T6.5}
\]
so (T6.3) becomes
\[
\left|\sum_r\mu(r)S_n(a_r)\right|\le R M_n.
\tag{T6.6}
\]
The second square root has been restored. Summing over `n` gives exactly (T4.2), not (T5.1).

This is the central negative result of G487:

> a scalar `max_a` prime reciprocal theorem cannot be converted into a single-`R^{1/2}` residual theorem by ordinary Cauchy.

A vector-valued/numerator-second-moment theorem is genuinely new input.

## T7. Complete numerator Parseval is legal but too weak

There is an exact elementary L2 route. For primitive `n`, because `R<n`, the map
\[
r\mapsto-K\bar r\pmod n
\tag{T7.1}
\]
is injective on each compatible residual interval after fixing the numerator gcd stratum. Complete additive Parseval in the numerator yields, up to divisor/log factors,
\[
\sum_{a\bmod n}|S_n(a;Y)|^2
\ll nY\,N^{o(1)}.
\tag{T7.2}
\]
Therefore
\[
\sum_{r\asymp R}|S_n(a_r;Y)|^2
\ll nY\,N^{o(1)}.
\tag{T7.3}
\]
Cauchy in `r` and then a trivial L1 sum over `n~X` gives
\[
\sum_{n\asymp X}
\left|\sum_r\mu(r)S_n(a_r;Y)\right|
\ll
X^{3/2}(RY)^{1/2}N^{o(1)}.
\tag{T7.4}
\]
But `RY=N^{1/2}`, hence the exponent is
\[
\boxed{F_{\rm Parseval}=\frac32\beta+\frac14.}
\tag{T7.5}
\]
At `beta=9/16` this is `35/32`; at `beta=7/12` it tends to `9/8`. It is far above the critical exponent `1`.

Combining Baker L1 and complete Parseval only gives, pointwise in the modulus family,
\[
|U_n|\le\min\{R M_n,\sqrt{RnY}\},
\tag{T7.6}
\]
whence globally only
\[
\sum_n|U_n|
\ll
\min\left\{
R B(X,Y),\ X^{3/2}(RY)^{1/2}
\right\}N^{o(1)}.
\tag{T7.7}
\]
Both alternatives exceed `N` on the entire strip. Threshold decomposition or Hölder using only these two positive inputs cannot manufacture a better exponent than their minimum.

So the obvious `r`-large-sieve/Parseval hybrid does not close any band.

## T8. Irving's scalar prime average is also insufficient

For completeness, replacing Baker by Irving Theorem 1.1 and granting the same *hypothetical* one-time `R^{1/2}` restoration, its first term gives exponent
\[
F_{I,1}^{\rm hyp}
=\frac54\beta+\frac5{16}-\frac18\rho.
\tag{T8.1}
\]
The condition `<1` becomes
\[
\rho>10\beta-\frac{11}{2}.
\tag{T8.2}
\]
At `beta=9/16`, the right side is exactly `1/8=lambda`; for every `beta>9/16` it exceeds `lambda`. Thus even the idealized square-root residual version of Irving Theorem 1.1 opens no post-wall Route213 cell. Baker Theorem 2 is the relevant scalar prime theorem in this shorter prime range.

## T9. Nonprimitive numerator descent is not the obstruction

Baker's theorem is stated for primitive numerator. In (T2.4), `K=Nh` may share a factor with `n`. Put
\[
g=(K,n),\qquad n=gn',\qquad K=gK',
\qquad (K',n')=1.
\tag{T9.1}
\]
Since `(pr,n)=1` on the reciprocal support,
\[
\boxed{
e_n(-K\overline{pr})
=e_{n'}(-K'\overline{pr}).}
\tag{T9.2}
\]
For each exact gcd `g|K`, the reduced modulus has scale `X/g`. The number of gcd strata is `tau(K)=N^{o(1)}`.

Baker's lower length condition
\[
Y\ge(X/g)^{1/2}
\tag{T9.3}
\]
holds already at `g=1` throughout Route213. The upper condition `Y<=2X/g` is valid for
\[
g\ll D:=X/Y.
\tag{T9.4}
\]
The small-g strata therefore retain the same Baker exponents, and `g=1` is worst.

For `g>D`, count the possible `n` trivially. Since a fixed `g` restricts `n` to multiples of `g`, summing over divisors of `K` gives at most
\[
\ll \frac{X\tau(K)}D
\tag{T9.5}
\]
moduli. The complete `(r,p)` family has cardinality `RY=N^{1/2}`. Thus the large-g tail is
\[
\ll \frac{X}{D}N^{1/2+o(1)}
=Y N^{1/2+o(1)}
=N^{1-\rho+o(1)},
\tag{T9.6}
\]
which is power-saving for every fixed intermediate `rho>0`.

Therefore the primitive-numerator condition does not kill the hypothetical band. The actual obstruction remains the missing vector-valued residual second moment.

## T10. Exact missing proposition

The weakest clean G487 theorem target suggested by this audit is the following vector-valued Baker extension.

Let
\[
X=N^\beta,\qquad R=N^\rho,
\qquad Y=N^{1/2-\rho},
\qquad 0<\rho<2\beta-1,
\tag{T10.1}
\]
and let `K` be one inherited nonzero material-frequency numerator. For bounded residual coefficients `c_r`, smooth dyadic prime weights, and the exact reciprocal coprimality support, require
\[
\boxed{
\sum_{n\asymp X}
\left|
\sum_{r\asymp R}c_r
\sum_{p\asymp Y\atop p\text{ prime}}
 w_{n,r}(p)
 e_n(K\overline{rp})
\right|
\ll_\varepsilon
\|c\|_2
\left(X^{11/10}Y^{4/5}+XY^{11/12}\right)N^\varepsilon,
}
\tag{T10.2}
\]
after the exact numerator-gcd descent of T9. Smooth weights may carry the already-audited bounded-variation reciprocity factor.

For `c_r=mu(r)`, `||c||_2<=R^{1/2}`, so (T10.2) deletes exactly the strict band (T5.7).

This theorem is stronger than Baker Theorem 2: Baker controls one worst numerator per modulus, whereas (T10.2) asks for coherent L2 control of a structured family of `R` numerators. G487 found no published theorem in the audited sources that implies it.

A weaker theorem with a residual penalty `R^theta`, `1/2<=theta<=1`, can be evaluated similarly. Replacing the L1 restoration `R` by `R^theta`, the first Baker branch exponent is
\[
\frac{11}{10}\beta+\frac25+\left(\theta-\frac45\right)\rho.
\tag{T10.3}
\]
The square-root case `theta=1/2` is the natural threshold tested here. Any theorem weaker than this can be optimized against (T3.2) by the same ledger, but no such current vector theorem was certified.

## T11. Principal/zero/component guardrails

1. Fixed adversarial target `N` is preserved. No `N`-average is used.
2. The physical squarefree modulus is selected once as `q=pr` with unique giant prime; no divisor multiplicity is introduced.
3. The sign `mu(q)=-mu(r)` is retained until the hybrid theorem interface. G487 does not take credit from unproved Möbius cancellation.
4. G487 concerns the inherited **nonzero balanced Type-III reciprocal component**. It does not sectorwise discard or recompute the Route125/135 zero/principal contribution.
5. Dyadic/smooth/logarithmic families and numerator gcd strata are `N^{o(1)}` and must be paid explicitly as such.
6. Material frequency restoration is the already-certified Route205 cancellation of the frequency count with the Poisson prefactor; no extra frequency Cauchy is inserted.
7. Strict inequalities are required in the hypothetical band. Equality surfaces remain transition collars.
8. A positive conditional band is not a whole-box theorem and does not close the residual cells below its lower boundary.

## T12. Final mathematical verdict before freeze

- Exact Route213 deficit `(lambda-rho)/4`: **confirmed**.
- Scalar Baker + absolute residual family: **no deletion**.
- Ordinary Cauchy applied to Baker's `max_a` theorem gives only the original L1 residual cost: **proved no-gain interface statement**.
- Complete numerator Parseval/large sieve: **legal but quantitatively too weak**.
- Irving Theorem 1.1: **also too weak for this hybrid even under ideal square-root residual restoration**.
- Nonprimitive numerator gcd descent: **harmless in fixed intermediate rho cells**.
- If a genuine vector-valued Baker theorem pays only `||c||_2`, the strict nonempty band
  \[
  (11\beta-6)/3<\rho<2\beta-1
  \]
  is deleted: **conditional exact exponent theorem**.
- Published audited machinery proves that vector theorem: **NO**.
- Whole Route213 complement closed: **NO**.
- Goldbach conjecture: **OPEN**.

## T13. Finalization evidence

- Final classification: **PARTIAL / exact conditional theorem target + negative current-interface certificate**.
- RESULT.md frozen read-only at SHA-256 $hash.
- Pre-write baseline: outputs/G487 was absent.
- Final scope: exactly two files (TRACE.md, RESULT.md) under outputs/G487; scope-restricted Git status reports only outputs/G487/.
- No Goldbach-workspace write occurred outside outputs/G487.
- No Lean/lake and no push were run.
