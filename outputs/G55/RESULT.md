# G55 RESULT — hostile audit of Route032 medium-prime partition and MP-AM

Date: 2026-08-29  
Durable child: `goldbach-g55-260829`  
Logical session: `s_d090d7930da4192d9e615a20`

## Executive verdict

**Route032 survives in a corrected form, and its fixed `j=5`, root-adjacent balanced-semiprime obstruction can be removed by published Bettin–Chandee technology. Two statements in the parent route require tightening.**

For

\[
y=\exp((\log x)^{1/10}),\qquad z=x^{1/100},\qquad
\Delta=(\log x)^{-20},
\]

I independently obtain the following.

1. The medium-gap sieve is rigorous. A concrete dimension-one upper beta/Rosser sieve with level `D=x^(1/10)` gives, for each original `n_i\asymp x^{1/5}`,
   \[
   \#\{n_i:p\mid n_i\Rightarrow p\notin[y,z]\}
   \ll x^{1/5}(\log x)^{-9/10}.
   \]
   The fivefold gap-sifted remainder is therefore `O(x/log^(9/2)x)`. After the exact `N-m=0` diagonal, balanced-semiprime divisor multiplicity, centered mean, one Heath–Brown logarithm and one Route006 modulus logarithm are restored, its contribution is
   \[
   O\!\left(x(\log x)^{-5/2}\right)+x^{1/2+o(1)}=o(x/\log x).
   \]

2. The same-fine-cell repeated-prime exception is negligible exactly at the advertised scale. Summing over the cells gives `O(Delta/log y)` in the reciprocal-prime square sum, and after all five variables and the two logarithmic weights the exception is `o(x/log x)`.

3. **Route032's literal claim of immediate exact separability is false as written.** Even after uniqueness of the extracted prime inside its fine cell, the original localization `n_i=s t\asymp x^{1/5}` still makes the allowed `t` range depend on the exact `s`. The cited Fouvry–Radziwiłł construction confirms the right statement: after removing repeated-cell integers one obtains a unique decomposition `n_i=b s c` in which the conditions on `b,c` depend on the cell index but not on the exact `s`, while the sum retains a joint product cutoff. Separating the original smooth cutoff `w_i(st/X_i)` by Mellin inversion **before** collapsing `t` with the other four variables produces genuinely separable short and long coefficients at only polylogarithmic cost. Thus the defect is repairable and is not an exponent obstruction.

4. The published Bettin–Chandee theorem does control the coprime-modulus, `s_1\ne s_2` nonzero-frequency sector after the full ABL Cauchy/Poisson normalization. For
   \[
   S=x^\nu,\quad M=x/S,\quad Q=x^{1/2+\kappa},
   \]
   the two complete second-moment gaps relative to the natural `MS^2=xS` scale are
   \[
   \boxed{g_1=-\frac1{40}+\frac{33}{20}\kappa+\frac95\nu},
   \qquad
   \boxed{g_2=-\frac1{16}+\frac{15}{8}\kappa+\frac{15}{8}\nu}.
   \]
   At the root scale `\kappa=0`, the exact thresholds are
   \[
   \boxed{\nu<1/72},\qquad \boxed{\nu<1/30},
   \]
   so the first Bettin–Chandee term is limiting. At the concrete endpoint `\nu=1/100`,
   \[
   \boxed{g_1=-7/1000},\qquad \boxed{g_2=-7/160}.
   \]
   Thus the main off-diagonal sector has an actual fixed power saving. A deliberately conservative form is `x^{-1/200}` at the second-moment level, hence `x^{-1/400}` after the outer Cauchy inequality, once theorem epsilon and fixed polylogarithmic losses are chosen small enough.

5. **The full MP-AM statement does not have a uniform fixed `x`-power saving over every cell down to `S=y`.** The short-copy diagonal `s_1=s_2` contributes only
   \[
   T_{\rm diag}\ll x(\log x)^C
   \]
   to the second moment, i.e. a relative saving `S^{-1}`. At `S=y=x^{o(1)}` this is not `x^{-c}` for any fixed `c>0`. This is an explicit refutation of the strongest wording in Route032. It is nevertheless more than sufficient because
   \[
   S^{-1/2}\le \exp\!\left(-\tfrac12(\log x)^{1/10}\right)
   =o_A((\log x)^{-A})
   \]
   for every fixed `A`.

6. After the diagonal, shared-modulus-prime sector, zero frequency, sparse norms and smoothing are all restored, every repaired fine cell satisfies the sufficient uniform estimate
   \[
   \boxed{
   |D_\ell|
   \ll x(\log x)^C
   \left(x^{-1/400}+S^{-1/2}+x^{-c_0}\right)
   =O_A\!\left(\frac{x}{(\log x)^A}\right)
   }
   \]
   for every fixed `A`, with some fixed `c_0>0`, uniformly for `y\le S\le z` in the root-adjacent balanced-semiprime box. Since there are only `O((log x)^21)` fine intervals and only fixed/polylogarithmically many other decomposition choices, all cell sums still give `o(x/log x)`.

Accordingly, the correct G55 conclusion is:

> **Corrected MP-AM lemma for the Route032 application.** In the fixed hostile `j=5` cell, for balanced squarefree-semiprime moduli in the Route006/031 root-adjacent range `Q=x^{1/2+o(1)}`, the medium-prime cells have arbitrary logarithmic saving after the exact Cauchy/Poisson normalization, using the published Bettin–Chandee trilinear Kloosterman-fraction theorem. Together with the absolutely negligible gap-sifted and repeated-cell remainders, this removes that fixed `j=5` balanced-semiprime theorem-interface obstruction.

This does **not** prove Goldbach. It does not cover the other Heath–Brown layers, the global signed Route006 aggregate, cross-`j` bookkeeping, or an arbitrary fixed-power beyond-square-root modulus range.

No Wright packaged AP theorem is used.

---

## 1. Primary sources checked

### Assing–Blomer–Li

E. Assing, V. Blomer, J. Li, *Uniform Titchmarsh divisor problems*, Adv. Math. 393 (2021), 108076, arXiv:2005.13915. Local primary TeX:

`literature/assing_blomer_li_2005.13915.tex`.

The relevant Section-4 source was checked directly. In particular:

- `TypeII`/`TypeIIProp` gives `x=MN`, short variable `N`, long variable `M`, and root-scale `Q`;
- after Cauchy and Poisson, `W=q_0\delta_1q_1\delta_2q_2` and `H=W^{1+\epsilon}/M`;
- the Fourier inversion produces the explicit outer factor `M q_0/Q^2` (plus generic small auxiliary factors);
- the nonzero-frequency phase contains
  \[
  e\!\left(a_1h\frac{n_1-n_2}{q_0}
  \frac{\overline{q_1a_2n_0n_2\delta_1}}{n_1\delta_2q_2}\right);
  \]
- the active mapping line has the known source typo `s=n_0\delta_2`; the coefficient definition and gcd verification force `s=n_1\delta_2`.

### Bettin–Chandee

S. Bettin, V. Chandee, *Trilinear forms with Kloosterman fractions*, Adv. Math. 328 (2018), 1234–1262, arXiv:1502.00769. The local compressed primary source was unpacked task-locally as

`outputs/G55/bettin_chandee_primary.tex`.

Their theorem `thm:boundTri` states for arbitrary dyadic coefficients, under `(m,n)=1`,

\[
\sum_{a,m,n}\alpha_m\beta_n\nu_a
 e\!\left(\vartheta a\frac{\bar m}{n}\right)
\]

is at most

\[
\|\alpha\|_2\|\beta\|_2\|\nu\|_2
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}
\]

times

\[
(AMN)^{7/20+\epsilon}(M+N)^{1/4}
+(AMN)^{3/8+\epsilon}(AN+AM)^{1/8}.
\tag{BC}
\]

The arbitrariness of the coefficient sequences is exactly what permits the balanced-semiprime arithmetic modulus weight to remain on the two moving modulus copies after the medium-prime extraction.

### Fouvry–Radziwiłł

The cited primary source was unpacked task-locally as

`outputs/G55/fouvry_radziwill_primary.tex`.

In its fine multiplicative decomposition (local source lines 1275–1338), after excluding integers with two prime factors in one fine interval, an integer is written uniquely as `n=bpc`, with the small/large prime-factor conditions depending only on the interval index. Crucially, the resulting bilinear sum still carries a joint product support `pm\sim x`. This is why Route032 requires a subsequent Mellin/product-cutoff separation rather than claiming exact tensor structure immediately.

---

## 2. Rigorous gap sieve

Put `X=x^{1/5}` and let

\[
P=\prod_{y\le p\le z}p.
\]

For the interval sequence `A=(X,2X]`, every squarefree `d\mid P` has

\[
|A_d|=X/d+O(1).
\]

Use the dimension-one upper beta/Rosser sieve with level

\[
D=X^{1/2}=x^{1/10}.
\]

Since

\[
\frac{\log D}{\log z}=10,
\]

the upper-sieve function is bounded by an absolute constant. The Rosser weights are bounded in modulus by one, so the total remainder is at most

\[
\sum_{d<D,d\mid P}O(1)\ll D=x^{1/10}.
\]

Mertens gives

\[
\prod_{y\le p\le z}\left(1-\frac1p\right)
\asymp \frac{\log y}{\log z}
\asymp (\log x)^{-9/10}.
\]

Because `D=o(X(log x)^(-9/10))`,

\[
|E_i|\ll X(\log x)^{-9/10}.
\]

The five conditions are independent Cartesian restrictions on the five localized variables, so

\[
\#E\ll x(\log x)^{-9/2}.
\]

For a fixed tuple set `m=n_1\cdots n_5`.

- If `N-m\ne0`, an `O(x)` integer has only `O_\rho(1)` prime factors of size at least `x^{1/4-\rho}`, hence only `O_\rho(1)` balanced semiprime divisors in the fixed box.
- If `N=m`, there are at most `\tau_5(N)=x^{o(1)}` tuples and even the crude `O(Q)=x^{1/2+o(1)}` modulus count is negligible.
- The centered mean obeys `\sum_q 1/\phi(q)\ll1` trivially in the fixed box.

After the HB log and the Route006 modulus log, the claimed `o(x/log x)` bound follows.

---

## 3. Same-cell repeated primes and repaired separability

For a fine interval `I_\ell=[Y,(1+\Delta)Y)`, Brun–Titchmarsh gives, uniformly here,

\[
\sum_{p\in I_\ell}\frac1p\ll\frac{\Delta}{\log Y}.
\]

Consequently

\[
\sum_\ell\left(\sum_{p\in I_\ell}\frac1p\right)^2
\ll \frac{\Delta}{\log y}.
\]

For one original variable the count with two not-necessarily-distinct same-cell prime divisors is therefore

\[
\ll X\frac{\Delta}{\log y}+x^{2/100+o(1)}.
\]

Multiplying by the other four `x^{1/5}` variables and restoring the two logarithmic weights yields

\[
\ll x(\log x)^2\frac{\Delta}{\log y}
+x^{4/5+2/100+o(1)}=o(x/\log x).
\]

On the complement choose the first original variable with a medium prime and then the first occupied fine interval. The no-repeat condition makes the selected medium prime unique in that interval. The Fouvry–Radziwiłł factorization gives

\[
n_i=bsc,
\]

with all primes of `b` below `y`, `s\in I_\ell`, and all primes of `c` above the upper endpoint of `I_\ell`. These long-side conditions depend on `\ell`, not on the exact `s`.

The remaining exact-s dependence is the original factor localization `w_i(st/X_i)`, where `t=bc`. Before merging `t` with the other four original variables, use Mellin inversion

\[
w_i(st/X_i)
=\int \widehat w_i(u)\,s^{-iu}t^{-iu}\,du.
\]

The two factors are now separated; `|t^{-iu}|=1`, so the long coefficient remains bounded by a fixed divisor function. A logarithmic HB weight on this factor splits as `\log(st)=\log s+\log t`. Standard truncation/smoothing loses only fixed powers of `\log x`.

Thus separability is valid **after this repair**, not before it.

---

## 4. Specialized ABL-to-BC map

For the Goldbach MP-AM cell one can specialize before the generic ABL auxiliary decompositions:

- `a_1` is the reflected Goldbach target, `a_2=1`, `c=1`, and the centered kernel is the principal-character (`R=1`) discrepancy;
- the two short copies are primes in one fine cell;
- every prime factor of an admissible semiprime modulus is `\asymp x^{1/4+o(1)}`, whereas `s\le x^{1/100}`;
- the `s_1=s_2` sector and the sector `(q_1,q_2)>1` are removed separately below;
- on the remaining sector, `q_0=n_0=1`; the ABL `\delta_1,\delta_2` inversion is unnecessary because `(q,a_1)=1` and the semiprime arithmetic weight may be encoded directly in the arbitrary BC coefficients.

The Poisson quantities reduce to

\[
W=q_1q_2,\qquad H\asymp Q^2/M,
\]

and, after removing ABL's flat CRT term,

\[
e\!\left(
 a_1h(s_1-s_2)\frac{\overline{q_1s_2}}{s_1q_2}
\right).
\]

For fixed `s_1\ne s_2`, put

\[
m'=s_2q_1,\qquad n'=s_1q_2,\qquad a=h,\qquad
\vartheta=a_1(s_1-s_2).
\]

On the coprime-modulus sector `(m',n')=1`. This is exactly `(BC)`.

The sparse q-coefficients have

\[
\|\alpha\|_2\|\beta\|_2\ll Q(\log x)^C,
\]

and the h-coefficient has norm `\ll H^{1/2}(\log x)^C`. The large-shift factor is harmless:

\[
\frac{|\vartheta|H}{m'n'}
\ll
\frac{|a_1|}{x}\frac{|s_1-s_2|}{S}(\log x)^C,
\]

which is only polylogarithmic and in fact carries the fine-cell factor `\Delta` when `|a_1|\asymp x`.

The ABL Fourier weight depending on `q_1q_2` is separated by Mellin inversion; positive/negative h and its range are decomposed dyadically. All these operations cost only fixed powers of `\log x`.

---

## 5. Full exponent calculation

Let

\[
Q=x^{1/2+\kappa},\qquad S=x^\nu,
\qquad M=x^{1-\nu},\qquad H=x^{\nu+2\kappa+o(1)}.
\]

For fixed `s_1,s_2`, the two BC inner terms, including all sparse coefficient norms, have exponents

\[
e_1=\frac{39}{40}+\frac{73}{20}\kappa+\frac95\nu,
\]

\[
e_2=\frac{15}{16}+\frac{31}{8}\kappa+\frac{15}{8}\nu.
\]

The two outer short copies contribute `S^2`, while the ABL Poisson prefactor contributes

\[
M/Q^2=x^{-\nu-2\kappa}.
\]

Comparing with the required second-moment scale `MS^2=xS` gives

\[
g_1=-\frac1{40}+\frac{33}{20}\kappa+\frac95\nu,
\qquad
g_2=-\frac1{16}+\frac{15}{8}\kappa+\frac{15}{8}\nu.
\]

This independently verifies Route031's corrected `1/72` threshold at `\kappa=0`; it is not merely the frozen-variable threshold from G51.

At `\nu=1/100,\kappa=0`, the exact rational computation is

\[
e_1=993/1000,\qquad e_2=153/160,
\]

and after all outer factors

\[
\operatorname{exp}(R_{1,1})=1003/1000,
\qquad
\operatorname{exp}(R_{1,2})=773/800,
\]

against target exponent `101/100`, giving gaps `-7/1000,-7/160`.

Reproducible exact arithmetic is in

- `outputs/G55/bc_mpam_exponents.py`
- `outputs/G55/bc_mpam_exponents.txt`.

---

## 6. Diagonal, gcd sector, and zero frequency

### 6.1 `s_1=s_2`, including `ms=a_1`

After Cauchy, write

\[
A(m,s)=\sum_q\lambda_q
\left(1_{ms\equiv a_1\,(q)}-\frac{1_{(ms,q)=1}}{\phi(q)}\right).
\]

If `ms-a_1\ne0`, there are only `O(1)` balanced semiprime q dividing the nonzero `O(x)` difference, while `\sum_q|\lambda_q|/\phi(q)\ll(\log x)^C`. Hence `A(m,s)\ll(\log x)^C`.

If `ms=a_1`, every modulus is a hard-congruence solution. But m is determined by s, and the number of medium prime divisors of `a_1` is at most `O((log x)^{9/10})`. The crude bound `A(m,s)\ll Q(\log x)^C` therefore still gives only `x^{1+o(1)}` total square mass.

Thus

\[
T_{\rm diag}\ll x(\log x)^C,
\qquad
D_{\rm diag}\ll x(\log x)^C S^{-1/2}.
\]

This is the precise reason a uniform fixed power is false at the lower endpoint but arbitrary logarithmic saving remains true.

### 6.2 Shared prime between `q_1,q_2`

If `q_1,q_2` share a balanced prime `p\asymp x^{1/4+o(1)}`, two hard congruences with `s_1\ne s_2` imply

\[
m(s_1-s_2)\equiv0\pmod p.
\]

The Goldbach coprimality makes m invertible modulo p, while `|s_1-s_2|<z\ll p`; hence this is impossible. The hard-hard off-diagonal vanishes.

There are only `Q^{3/2+o(1)}` ordered semiprime pairs sharing one balanced prime. The remaining hard-mean and mean-mean pieces are

\[
\ll (\log x)^C
\left(MQ^{-1/2}S^2+Q^{1/2}S^2\right),
\]

which saves at least `x^{-1/4+o(1)}` relative to `MS^2` in the target range.

### 6.3 Coprime zero frequency

For `(q_1,q_2)=1`, `s_1\ne s_2`, the hard-hard zero frequency is `M/(q_1q_2)`. Inclusion-exclusion in each squarefree semiprime shows that each hard-mean term and the mean-mean term has the same main mass. The centered combination therefore cancels exactly:

\[
1-1-1+1=0.
\]

The cross floor errors contribute at most `QS^2(log x)^C` and the mean-mean floor error at most `S^2(log x)^C`, both strongly power-saving. The remaining hard-hard nonzero frequencies are the BC sector of Sections 4–5.

Exact exponent checks for these easy sectors are in

- `outputs/G55/easy_sector_exponents.py`
- `outputs/G55/easy_sector_exponents.txt`.

---

## 7. Hidden-loss and scope audit

### Polylogarithmic cell count

There are

\[
O\!\left(\frac{\log(z/y)}{\log(1+\Delta)}\right)
=O((\log x)^{21})
\]

fine intervals. Mellin separation, dyadic h ranges, the five choices of extracted original variable, fixed Buchstab conditions, and both logarithmic weights add only fixed powers of `\log x`. The diagonal's stretched-exponential saving and the off-diagonal fixed power absorb all of them.

### Fixed-power beyond square root

The generalized first gap is

\[
-\frac1{40}+\frac{33}{20}\kappa+\frac95\nu.
\]

At `\nu=1/100` it requires `\kappa<7/1650`. Thus the naked statement `\nu<1/72` is **not** uniform over an arbitrary fixed-power beyond-square-root range. G55 only promotes the application actually needed here: `Q=x^{1/2+o(1)}`, in particular the polylogarithmically root-adjacent Route006/031 band.

### ABL small auxiliaries

In the generic ABL proof `q_0,n_0,\delta_1,\delta_2,a_2,c` carry `x^{O(\delta)}` losses. In the specialized MP-AM main sector they do not remain as hidden positive-power variables:

- `q_0=1` after the common-semiprime-prime sector is removed;
- `n_0=1` for distinct short primes;
- `a_2=c=1` in the Goldbach specialization;
- the `\delta` inversion is avoided because the arbitrary BC q-coefficients directly encode `(q,a_1)=1` and the semiprime weight.

Thus no unaccounted fixed `x^{O(\delta)}` factor destroys the root-adjacent saving.

### Wright

Wright's packaged AP theorem is not invoked. The proof uses the published 2018 Bettin–Chandee theorem directly inside the large-residue ABL geometry.

---

## 8. Classification

| Claim | G55 verdict |
|---|---|
| One-variable medium-gap sieve `(log x)^(-9/10)` | **verified**, with explicit sieve level/remainder |
| Fivefold gap remainder is `o(x/log x)` after exact diagonal/mean/two logs | **verified** |
| Same-fine-cell repeated-prime exception is negligible | **verified** |
| Fine-cell uniqueness alone makes the long coefficient exactly independent of the exact s | **refuted literally** |
| Fouvry–Radziwiłł factorization + Mellin/product-cutoff separation repairs separability with only polylog loss | **verified** |
| Published BC theorem allows the required arithmetic coefficients after medium-prime extraction | **verified** |
| Full ABL-normalized off-diagonal threshold at root scale is `nu<1/72` | **verified independently** |
| At `nu=1/100` the limiting off-diagonal second-moment gap is `-7/1000` | **verified exactly** |
| Large reflected Goldbach target produces a fixed-power BC penalty | **false** in this mapping |
| Sparse L2 norms were omitted | **false**; they are included explicitly |
| `s_1=s_2` has a uniform fixed x-power saving for all `S>=y` | **refuted** |
| `s_1=s_2`, including exact `ms=a_1`, is uniformly negligible after polylog cell summation | **verified** |
| Shared balanced prime between the two modulus copies is dangerous off-diagonal | **refuted**; hard-hard vanishes and the centered remainder is power-saving |
| Coprime zero-frequency main terms leave a residual main term | **refuted**; exact `1-1-1+1` cancellation |
| All smoothing/Mellin/dyadic losses are only polylogarithmic | **verified within the standard smooth dyadic setup** |
| MP-AM has arbitrary-log saving uniformly for `y<=S<=z` in the root-adjacent fixed cell | **proved lemma within the stated localized setup** |
| Route032 entire fixed `j=5` balanced-semiprime root-adjacent cell is removed by gap + medium-prime partition | **proved within the fixed-cell scope** |
| Same conclusion for an arbitrary fixed `Q=x^(1/2+kappa)` range | **not proved; explicit kappa constraint appears** |
| Other HB layers/global Route006 signed aggregate are solved | **false / open** |
| Goldbach conjecture | **open** |

---

## 9. Reproducibility and scope

Task-local audit files:

- `outputs/G55/TRACE.md` — chronological source checks and derivations;
- `outputs/G55/RESULT.md` — this self-contained verdict;
- `outputs/G55/bc_mpam_exponents.py` and `.txt` — exact rational BC normalization;
- `outputs/G55/easy_sector_exponents.py` and `.txt` — diagonal/gcd/floor-error exponent checks;
- `outputs/G55/bettin_chandee_primary.tex` — task-local unpacked primary source;
- `outputs/G55/fouvry_radziwill_primary.tex` — task-local unpacked cited source.

No Lean/lake command was run. No push was performed. G55 intentionally makes no claim beyond the fixed localized `j=5` root-adjacent balanced-semiprime cell.
