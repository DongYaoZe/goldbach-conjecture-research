# G766 RESULT — exploiting the `r <= q^(9/10)` asymmetry in the Li–Liu semiprime branch

Date: 2026-09-01
Durable child: `goldbach-g766-260901`
Logical session: `s_b95bff88ed811ae9e5221f53`

## Verdict

**RIGOROUS NO-GO FOR THE UNCONDITIONAL RAW-DENSITY-DEFICIT STRATEGY. THE `9/10` ASYMMETRY IMPROVES DISTRIBUTION/ERROR GEOMETRY, BUT IT DOES NOT MAKE THE POSITIVE SEMIPRIME BRANCH UNIFORMLY SMALL. NO GOLDBACH CLOSURE.**

Working directly from Li–Liu's current primary TeX for Theorem `(1+1.9)`, G766 finds:

1. In the actual pointwise weighted certificate, the `9/10` condition acts as an **upper cutoff on the smaller semiprime factor**, not as a decaying weight. For the unconditional theorem parameters
   \[
   \alpha=\frac4{53},\qquad \tau=\frac9{19}-\varepsilon,
   \]
   the positively admitted semiprime support has
   \[
   N^\alpha\le r<N^\tau,\qquad m=N-p=rq>\varepsilon N.
   \]
   Hence
   \[
   q>\varepsilon N^{1-\tau}=\varepsilon N^{10/19+\varepsilon},
   \qquad
   \frac rq<\varepsilon^{-1}N^{-1/19-2\varepsilon}.
   \]
   The branch is genuinely very unbalanced, but it still has a full `N/log^2 N`-scale positive main mass.

2. Li–Liu themselves isolate the near-balanced endpoint through
   \[
   G_3=\sum_{N^{9/19-\varepsilon}\le \ell\le N^{1/2}}S(\mathscr A_\ell;\mathscr P(N),\ell)
   \]
   and prove
   \[
   G_3\le 8\log(10/9)\,C(N)\frac{N}{\log^2N}(1+o(1)),
   \]
   with
   \[
   8\log(10/9)=0.842884\ldots.
   \]
   Thus the endpoint asymmetry is already being exploited by the published switching/distribution machinery. It controls a subtractive near-balanced region; it does **not** attach a tiny coefficient to the retained semiprime region.

3. More decisively, an explicitly segregated **target-average no-go lemma** proves that no unconditional uniform estimate of the form
   \[
   D_{\rm semi}(N)<0.0004\,C(N)\frac{N}{\log^2N}
   \]
   can hold for all sufficiently large even `N`. In fact, for arbitrarily large scales there is an even `N` for which a strict interior subfamily with `r` between powers `0.1` and `0.4` already has normalized density at least
   \[
   \frac{\log 6}{13}+o(1)=0.1378276514\ldots,
   \]
   over **344 times** the `0.0004` threshold. This subfamily lies far inside the Li–Liu `9/10` corridor and satisfies the macroscopic condition `N-p>\varepsilon N` with a large fixed margin.

Therefore a future Goldbach argument cannot close the Li–Liu gate by proving a branch-blind, positive, unconditional raw upper bound `D_semiprime < 0.0004 ...` for every `N`: that proposed theorem is false. A viable refinement would have to use information special to a hypothetical Goldbach counterexample, or retain a parity-sensitive/signed coupling between the prime and semiprime branches **before positivity**.

Goldbach remains **OPEN**.

---

## 1. Primary-source interface

Primary source used for the Li–Liu certificate:

- Jiamin Li and Jianya Liu, *Theorem `(1+1.9)` on the Goldbach Conjecture*, arXiv:2606.05224v2 (2026).
- Read-only project copy: `outputs/G745/sources/li_liu_src/1+1.9v2.tex`.
- SHA-256: `819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.

The source defines
\[
D_{1,a}(N)=|\{p\le N:N-p=rq,\ r\le q^{a-1}\}|,
\]
where `p,q` are prime and `r` is either `1` or prime. Its Theorem 1.1 gives, for every sufficiently large fixed even `N`,
\[
D_{1,1.9}(N)>0.0004\,C(N)\frac{N}{\log^2N}.
\tag{1.1}
\]

For `1<a<2`, the genuine semiprime factorization in the allowed order is unique: `r<q`. Therefore the source count decomposes one-count-wise as
\[
D_{1,a}(N)=D_{\rm prime}(N)+D_{\rm semi}^{(a)}(N).
\tag{1.2}
\]
No multiplicity in `(r,q)` is hidden here.

For the average no-go lemma below, G766 also inspected and preserved a direct primary source for explicit prime-counting estimates:

- Pierre Dusart, *Estimates of Some Functions Over Primes without R.H.*, arXiv:1002.0442.
- Preserved source download: `sources/dusart_1002.0442_source`, SHA-256 `09b7ff9827eaf7aa132296286ba997a6685ca849f92b25e2e0bbb52dd528e00e`.
- Extracted TeX: `sources/Dusart_Estimates2.tex`, SHA-256 `684c06ddd78deb4b7a7a6d0b3d275fc9fb3d8c1cca6e3acb8cdd8c9d9763befc`.

The TeX gives explicit upper/lower estimates for `pi(x)` strong enough to imply, uniformly on fixed multiplicative intervals,
\[
\pi((1+\delta)y)-\pi(y)=(\delta+o(1))\frac{y}{\log y}
\tag{1.3}
\]
for every fixed `delta>0`. Only this classical prime-number-theorem input is used in the target-average comparison.

---

## 2. Exact fixed-`N` effect of the `9/10` asymmetry

Li–Liu work with
\[
\mathscr A=\{N-p:p<(1-\varepsilon)N\}.
\tag{2.1}
\]
Thus every `m=N-p` in the certificate obeys
\[
m>\varepsilon N.
\tag{2.2}
\]

Their Proposition 4.1 uses
\[
\tau=\frac{a-1}{a}-\varepsilon
\]
and a pointwise weight whose positive support is exactly:

- `m` prime; or
- `m=rq` with `r,q` prime and
  \[
  N^\alpha\le r<N^\tau.
  \tag{2.3}
  \]

For `a=1.9`,
\[
\tau=\frac9{19}-\varepsilon.
\tag{2.4}
\]
Combining (2.2) and (2.3),
\[
q=\frac mr>\frac{\varepsilon N}{N^\tau}
=\varepsilon N^{10/19+\varepsilon},
\tag{2.5}
\]
and therefore
\[
\boxed{
\frac rq<\varepsilon^{-1}N^{-1/19-2\varepsilon}.}
\tag{2.6}
\]

This is a real fixed-power short/long separation. It is stronger information than merely saying `r<q`.

However, the pointwise coefficient of every admitted semiprime is still exactly `+1`. There is no factor `r/q`, `q^{-c}`, or `N^{-c}` multiplying its positive mass. Hence (2.6) can make a dispersion error easier without making the physical positive count power-small.

The algebraic form of the source condition is also exact. If `m=rq`, then
\[
r\le q^{9/10}
\iff r\le m^{9/19}
\iff q\ge m^{10/19}.
\tag{2.7}
\]
The source uses the slightly interior `N`-power cutoff `r<N^{9/19-\varepsilon}` in Proposition 4.1 so that (2.7) follows uniformly from `m>\varepsilon N`.

---

## 3. Where Li–Liu already exploit the endpoint asymmetry

In the primary proof, the final nested inequality is
\[
\begin{aligned}
4D_{1,1.9}(N)\ge{}&3G_1+G_2-4G_3-G_4-G_5+G_6+G_7\\
&-2G_8-G_9-G_{10}-G_{11}-G_{12}+O(N^{49/53}).
\end{aligned}
\tag{3.1}
\]

The term carrying the `9/19` endpoint is explicitly
\[
G_3=\sum_{\substack{N^{9/19-\varepsilon}\le \ell\le N^{1/2}\\(\ell,N)=1}}
S(\mathscr A_\ell;\mathscr P(N),\ell).
\tag{3.2}
\]
Li–Liu switch/upper-sieve this region and obtain
\[
G_3\le g_3 C(N)\frac{N}{\log^2N}(1+O(e^K\varepsilon)),
\tag{3.3}
\]
where
\[
\boxed{
g_3=8\int_{9/19}^{1/2}\frac{du}{u(1-u)}
=8\log(10/9)\le0.84289.}
\tag{3.4}
\]

The completed theorem then combines constants
\[
3(14.87710)+9.11587-4(0.84289)-23.60636-19.51976+
1.63357+3.79029-2(0.60962)-5.27231-5.40996-0.10191-0.66821
\]
to leave only
\[
0.00172
\tag{3.5}
\]
on the `4D` scale.

Two conclusions follow.

First, the `9/10` asymmetry is **not unused slack**: its endpoint is already built directly into the negative `G_3` term and the source's switching machinery.

Second, the tiny final margin is a difference of much larger sieve constants. It cannot be interpreted as saying that the semiprime branch itself has size `0.0004` or less.

---

## 4. What prime-distribution / switching gains from short `r`

Fix the adversarial even `N` and a prime `r` in the semiprime corridor. The equations are
\[
q\ \text{prime},\qquad p=N-rq\ \text{prime}.
\tag{4.1}
\]
Equivalently, the prime `p` lies in the progression
\[
p\equiv N\pmod r,
\qquad q=\frac{N-p}{r}\ \text{prime}.
\tag{4.2}
\]

Because the certified range has
\[
r<N^{9/19-\varepsilon}<N^{1/2-c},
\tag{4.3}
\]
the modulus side lies below the classical `1/2` average-distribution barrier with a fixed margin. The companion prime variable has length at least
\[
q\gg N^{10/19+\varepsilon}.
\tag{4.4}
\]
This is favorable for Bombieri–Vinogradov-type averaging, well-factorable switching, and bilinear dispersion.

But these tools address the **remainder around a positive sieve main term**. They do not supply a negative factor in that main term. Li–Liu's own treatment makes this explicit: the switched terms are bounded by upper linear-sieve expressions with positive main masses, while the advanced distribution theorems are used to make the remainders acceptable.

Thus the asymmetry can improve an estimate of the form
\[
D_{\rm semi}(N)\le \text{(positive main term)}+o(N/\log^2N),
\tag{4.5}
\]
but there is no mechanism here forcing the positive main coefficient below `0.0004`.

This is not merely a pessimistic assessment: Section 5 proves that a uniform raw coefficient below `0.0004` is false.

---

## 5. Rigorous target-average no-go lemma

**Quantifier warning.** This section deliberately averages over target `N` and is used **only** to disprove a proposed uniform fixed-`N` upper bound. It is not used to prove anything for an arbitrary fixed adversarial `N` and is not an almost-all-to-all upgrade.

Fix a sufficiently small constant `varepsilon`, for example `0<varepsilon<1/100`. Let `X` tend to infinity. Count triples of primes satisfying
\[
\frac X5<p<\frac{3X}{10},
\tag{5.1}
\]
\[
X^{1/10}<r<X^{2/5},
\tag{5.2}
\]
and
\[
X<rq<\frac{11X}{10}.
\tag{5.3}
\]
Set
\[
N=p+rq.
\tag{5.4}
\]
All three primes are odd for large `X`, so `N` is even, and
\[
\frac{6X}{5}<N<\frac{7X}{5}.
\tag{5.5}
\]

### 5.1 Every test triple is safely inside the Li–Liu semiprime corridor

For large `X`, (5.2) has fixed exponent margins relative to every `N` in (5.5):
\[
N^{4/53}<r<N^{9/19-\varepsilon}.
\tag{5.6}
\]
Also `q>X^{3/5}`, while `r<X^{2/5}`, so
\[
r<q^{9/10}
\tag{5.7}
\]
with the huge exponent margin `2/5<27/50`.

The macroscopic condition is automatic:
\[
N-p=rq>X>\frac57N,
\tag{5.8}
\]
so in particular `N-p>\varepsilon N`. Likewise
\[
p<\frac14N<(1-\varepsilon)N.
\tag{5.9}
\]
Thus this is not an endpoint artifact: the test family sits deep inside the exact positive semiprime support used by Proposition 4.1.

Moreover `r<q`, so the factorization is unique. Distinct triples cannot collide in the one-count `(N,p)` through a different allowed factorization of the same semiprime.

### 5.2 Number of test triples

By the prime number theorem, uniformly over the ranges above,
\[
\#\{p:X/5<p<3X/10\}
=\left(\frac1{10}+o(1)\right)\frac{X}{\log X},
\tag{5.10}
\]
and for fixed prime `r` in (5.2),
\[
\#\left\{q:\frac Xr<q<\frac{11X}{10r}\right\}
=\left(\frac1{10}+o(1)\right)\frac{X}{r\log(X/r)}.
\tag{5.11}
\]
Partial summation over prime `r` gives
\[
\sum_{X^{1/10}<r<X^{2/5}}\frac1{r\log(X/r)}
=\frac{1+o(1)}{\log X}
\int_{1/10}^{2/5}\frac{du}{u(1-u)}.
\tag{5.12}
\]
The integral is exact:
\[
\int_{1/10}^{2/5}\frac{du}{u(1-u)}=\log6.
\tag{5.13}
\]
Hence the number `T(X)` of test triples is
\[
\boxed{
T(X)=\left(\frac{\log6}{100}+o(1)\right)
\frac{X^2}{\log^2X}.}
\tag{5.14}
\]

### 5.3 Mean of the Li–Liu singular factor over even targets

Recall
\[
C(N)=C_2\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2},
\qquad
C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right).
\tag{5.15}
\]
Write
\[
\frac{p-1}{p-2}=1+\frac1{p-2}.
\]
Expanding over odd squarefree divisors and averaging over even integers gives the Euler mean
\[
C_2\prod_{p>2}\left(1+\frac1{p(p-2)}\right)=1,
\tag{5.16}
\]
because for every odd prime
\[
\boxed{
\left(1-\frac1{(p-1)^2}\right)
\left(1+\frac1{p(p-2)}\right)=1.}
\tag{5.17}
\]
The divisor expansion is absolutely convergent after division by the divisor, so standard truncation gives, for fixed `0<A<B`,
\[
\sum_{\substack{AX<N<BX\\N\ {m even}}}C(N)N
=\left(\frac{B^2-A^2}{4}+o(1)\right)X^2.
\tag{5.18}
\]
For `A=6/5`, `B=7/5`,
\[
\boxed{
\sum_{\substack{6X/5<N<7X/5\\N\ {m even}}}
C(N)\frac{N}{\log^2N}
=\left(\frac{13}{100}+o(1)\right)
\frac{X^2}{\log^2X}.}
\tag{5.19}
\]

### 5.4 Contradiction to any small uniform raw-semiprime bound

Let `D_semi(N)` denote the genuine `r`-prime branch of `D_{1,1.9}(N)`. Since every test triple contributes to it,
\[
\sum_{6X/5<N<7X/5\atop N\ {m even}}D_{\rm semi}(N)\ge T(X).
\tag{5.20}
\]
If a uniform inequality
\[
D_{\rm semi}(N)\le c\,C(N)\frac{N}{\log^2N}
\tag{5.21}
\]
held for all sufficiently large even `N`, then (5.14), (5.19), and (5.20) would force
\[
\frac{\log6}{100}\le c\frac{13}{100},
\]
so necessarily
\[
\boxed{c\ge\frac{\log6}{13}=0.1378276514\ldots.}
\tag{5.22}
\]

Consequently:
\[
\boxed{
D_{\rm semi}(N)<0.0004\,C(N)\frac{N}{\log^2N}
\quad\text{for every large even }N
\quad\text{is false}.}
\tag{5.23}
\]
Indeed the lower obstruction constant in this deliberately crude interior test cell is larger by
\[
\frac{(\log6)/13}{0.0004}=344.5691\ldots.
\tag{5.24}
\]

This no-go is stronger than needed for the task: it uses only a strict interior subfamily, not the small-`r` tail and not the full Li–Liu semiprime branch.

---

## 6. What the no-go lemma does and does not rule out

It rules out the most direct proposed bridge:

> Li–Liu gives `D_prime + D_semi > 0.0004 ...`; prove unconditionally `D_semi < 0.0004 ...` for every `N`; subtract.

The second sentence is a false theorem.

The average no-go does **not** rule out any of the following stronger-structure approaches:

1. an estimate conditional on `N` being a hypothetical binary-Goldbach counterexample;
2. a signed identity in which prime and semiprime contributions occur with different coefficients before positivity;
3. a two-functional or parity-sensitive weighted sieve that retains cancellation discarded by the raw count;
4. a structural theorem saying large semiprime mass itself forces a prime-prime representation.

Those routes can evade the no-go because they do not assert a branch-blind positive upper bound for `D_semi(N)` on all targets.

---

## 7. Heuristic scale audit — not used as proof

This section is diagnostic only.

For a fixed prime `r` not dividing `N`, the two linear prime conditions
\[
q\ \text{prime},\qquad N-rq\ \text{prime}
\]
have the expected Hardy–Littlewood singular factor
\[
2C(N)\frac{r-1}{r-2}.
\tag{7.1}
\]
On the exponent scale `r=N^u`, summing over prime `r` therefore predicts density proportional to
\[
\frac{du}{u(1-u)}.
\tag{7.2}
\]

For the source interval from `alpha=4/53` to the `9/19` endpoint,
\[
I_{\rm retained}
=\int_{4/53}^{9/19}\frac{du}{u(1-u)}
=2.4001654213\ldots,
\tag{7.3}
\]
whereas the near-balanced strip removed by `9/10` has
\[
I_{\rm balanced}
=\int_{9/19}^{1/2}\frac{du}{u(1-u)}
=\log(10/9)=0.1053605157\ldots.
\tag{7.4}
\]
Thus under this standard prime-pair density model the endpoint restriction removes only
\[
\frac{I_{\rm balanced}}{I_{\rm retained}+I_{\rm balanced}}
=0.0420513\ldots
\tag{7.5}
\]
of the logarithmic semiprime exponent mass above `N^(4/53)`.

The predicted retained semiprime coefficient on the `C(N)N/log^2N` scale is
\[
2I_{\rm retained}=4.8003308427\ldots,
\tag{7.6}
\]
not `0.0004`. This is only a heuristic for a fixed target, but it points in the same direction as the rigorous average no-go.

---

## 8. Reproducible numerical diagnostic

Preserved under `outputs/G766`:

- `geometry_diagnostic.py`;
- `geometry_diagnostic.txt`.

The script evaluates only the elementary integrals/constants above and checks the local identity (5.17) on sample primes. It returns

- retained integral `2.400165421332910`;
- balanced integral `0.105360515657827`;
- `8 log(10/9)=0.842884125262612`;
- average no-go lower coefficient `0.137827651479081`;
- ratio to `0.0004`: `344.569128697703`.

The script is diagnostic only. The algebraic statements and the average no-go proof do not depend on finite computation.

---

## 9. Status table

| Statement | Status |
|---|---|
| Li–Liu Theorem `(1+1.9)` and `0.0004` lower bound | **literature; primary-source audited** |
| `r<=q^(9/10)` iff `r<=m^(9/19)`, `q>=m^(10/19)` | **proved algebraic consequence** |
| Certificate gives `r/q < eps^-1 N^(-1/19-2eps)` | **proved lemma** |
| `9/10` endpoint enters source through `G3` | **primary-source verified** |
| Li–Liu `G3` constant `8 log(10/9)<=0.84289` | **primary-source verified** |
| Uniform raw bound `D_semi < 0.0004 C(N)N/log^2N` for all large even `N` | **false; rigorous average no-go** |
| Average no-go lower obstruction `c >= log 6 / 13` | **proved comparison lemma; target averaging explicitly quarantined** |
| Fixed-target heuristic retained coefficient `~4.80033` | **heuristic only** |
| Counterexample-conditioned / signed branch separation | **open research direction** |
| Goldbach conjecture | **OPEN** |

---

## 10. Parent-facing reusable conclusion

The useful output of G766 is not a new positive semiprime upper bound; it is a theorem-design exclusion.

The Li–Liu `9/10` asymmetry creates a genuine fixed-power short/long separation and is already exploited by switching and prime-distribution estimates. It can reduce analytic errors. But the retained semiprime objects carry coefficient `+1` and occupy a positive main-term family. A direct unconditional raw upper bound below the theorem's `0.0004` constant is not merely unavailable: **it is false uniformly in `N`**, as shown by the strict-interior average no-go family.

Therefore future work on the Li–Liu gate should stop spending effort on branch-blind positive estimates of
\[
D_{\rm semi}(N)
\]
with a universal tiny constant. The next useful theorem must instead preserve branch signs/weights before positivity, exploit a hypothetical-counterexample condition, or prove that substantial semiprime mass forces the missing prime branch by another mechanism.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
