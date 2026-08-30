# G96 RESULT — complement-side root endpoint is not fully covered; the unique minimal survivor is the off-balanced canonical `Omega=3` crossing

Date: 2026-08-29  
Durable child: `goldbach-g96-260829`  
Logical session: `s_f4bd156abde76b2ed5772590`

**Status: hostile set-theoretic coverage audit. The current parent routes do not prove complete complement-side root-endpoint coverage. The first, and unique minimal, unresolved complement cell is an off-balanced canonical squarefree three-prime crossing. Goldbach remains open.**

No Lean/lake command was run. No push was performed. All G96 writes are confined to `outputs/G96/`.

---

## 1. Executive verdict

Let

\[
\alpha=\frac{\sqrt N}{(\log N)^L},
\qquad
K=\frac{N-1}{\alpha}=\sqrt N(\log N)^{L+o(1)},
\]

and write the squarefree complement in the exact Route006 variables

\[
m=N-n=kd<N,
\qquad d>\alpha.
\]

The high-divisor physical term indexed by `(k,d)` has coefficient

\[
-\mu(d)\log d.
\]

The first important set-theoretic simplification is exact:

\[
\boxed{d>\alpha,\ kd<N,\ k>\alpha
\iff \alpha<k,d<K.}
\tag{1.1}
\]

Thus the question “are both reciprocal factors root-high?” is exactly the dichotomy `k>alpha` versus `k<=alpha`.  The second branch is not a harmless low-modulus tail: the reciprocal high term is absent there, and G80/Route054 show that the resulting low-complement physical mass can occur at the full `N/log^2 N` dyadic scale.

After applying Routes033–035 and 053–057 **with their actual variable semantics**, the complement endpoint is **not closed**.  The unique minimal survivor is

\[
\boxed{
\begin{gathered}
m=p_1p_2p_3<N,\qquad p_1<p_2<p_3,\\
p_1,p_2\le \alpha,\qquad D:=p_1p_2>\alpha,\qquad p_3>\alpha,\\
\alpha<D,p_3<K,\\
D\text{ is outside the polylog-balanced quarter-root core of Route057.}
\end{gathered}}
\tag{OPEN-3}
\]

Equivalently, in a fixed-power witness one may write

\[
p_1=N^{u+o(1)},\qquad
p_2=N^{1/2-u+o(1)},\qquad
p_3=N^{1/2+o(1)},
\]

with `u` lying in a positive-width off-balanced interval below `1/4`; G89 proves the obstruction on every positive-width substrip inside the interval it analyzes.  On this cell the exact divisor-side coefficients are

\[
W_{\rm low}(m)=+\log D,
\tag{1.2}
\]

\[
W_{\rm root-pair}(m)=\log\frac{p_3}{D},
\tag{1.3}
\]

\[
W_{\rm low-complement}(m)=-\log p_3
\qquad(k=1,p_1,p_2),
\tag{1.4}
\]

and therefore

\[
W_{\rm high}(m)=-\log D,
\qquad W_{\rm low}(m)+W_{\rm high}(m)=0.
\tag{1.5}
\]

So exact Route056 excision is algebraically available.  What fails is the **price**: deleting a fixed/polylog-balanced factor box costs only `o(N/log N)`, but G89 shows that aggregating a positive-width internal factor-ratio strip restores one logarithm and can cost `cN/log N`.  That is the same scale as the entire Route008/010 global reserve and is not uniformly budget-safe.

No other mechanism in the cited routes legally closes `(OPEN-3)`:

- Route057 closes only the polylog-balanced core, not a fixed-power off-balanced strip.
- Route033/034 short-prime extraction is a theorem about **prime-side Heath–Brown convolution variables** with the complement divisor acting as the progression modulus.  A prime factor `p_i` of the complement is not Route033's extracted short prime `s` merely because it lies in the same numerical interval.
- Route025/MainProp factor-ratio feasibility can control particular prime-side discrepancy terms for favorable modulus anatomy, but it does not remove the unmatched low-complement physical terms `k=1,p_1,p_2` in (1.4).
- Ordinary/root-minus-log BV does not make the factor-restricted `k=1,p_1,p_2` physical mass small; G80 is precisely a counterexample to that shortcut.
- Route035 is a literal ordered `Omega=4` complement sieve lemma, not an `Omega=3` result.

Hence the strongest defensible verdict is:

\[
\boxed{\text{complement-side physical root endpoint: NOT fully controlled.}}
\]

There are higher-`Omega` cells for which the cited routes also do not provide a complete complement-sector theorem, but `(OPEN-3)` is the **unique minimal survivor**: no squarefree composite cell with fewer than three prime factors survives.

---

## 2. Exact Route006 variable discipline

Huang–Li's primary source defines

\[
\Lambda_\alpha(m)
=\sum_{d\mid m,\ d\le\alpha}\mu(d)\log(1/d),
\]

\[
\widetilde\Lambda_\alpha(m)
=\sum_{d\mid m,\ d>\alpha}\mu(d)\log(1/d),
\]

and, after the squarefree reduction, changes the high divisor to its complementary divisor with the exact moving condition

\[
k<\frac{m}{\alpha}.
\]

Thus for squarefree `m` define

\[
W_{\rm low}(m)
=-\sum_{d\mid m,\ d\le\alpha}\mu(d)\log d,
\]

\[
W_{\rm high}(m)
=-\sum_{d\mid m,\ d>\alpha}\mu(d)\log d.
\]

Then

\[
W_{\rm low}(m)+W_{\rm high}(m)=\Lambda(m).
\tag{2.1}
\]

For every squarefree composite complement `m`, this is zero.  Route056 therefore permits exact deletion of any selected composite sector **provided** its positive low-side price is affordable.  This is a physical identity.  It does not create a factor-restricted centered mean; Route006's mean must remain unfiltered.

For one ordered high divisor `d`, writing `m=kd`, its reciprocal term exists exactly when `k>alpha`.  If both terms exist their sum is

\[
C_{\leftrightarrow}(k,d)
=-\mu(d)\log d-\mu(k)\log k.
\tag{2.2}
\]

If `Omega(m)` is odd, this is `+-log(k/d)`; if `Omega(m)` is even, it is `+-log(kd)`.  Routes053/055 therefore reduce the derivative logarithm on odd-parity mutual-root pairs but do not remove the one-sided `k<=alpha` companions.

---

## 3. Global first cut: the genuine BV/root-minus-log wedge

Route011 is the clean complement-side BV terminal mechanism.  For a dyadic complementary-modulus block `k~H`,

\[
H\ge \sqrt N(\log N)^R
\]

implies arbitrary logarithmic saving after the exact squarefree expansion and corrected AP-main-term cancellation.  Therefore **for every `Omega(m)`**:

\[
\boxed{k\ge\sqrt N(\log N)^R\quad\Longrightarrow\quad\text{BV/root-minus-log controlled}.}
\tag{3.1}
\]

All later root-endpoint discussion may be confined to the central band below that high-`k` wedge.

This use of BV is legitimate because `k` is the actual Route006 progression modulus.  By contrast, the Motohashi/F4 root-minus-log results are prime-side convolution statements and cannot be used to certify an arbitrary complement factor sector merely by relabeling a factor of `m` as an F4/HB variable.

---

## 4. Exhaustive classification through `Omega(m)=4`

Write the prime factors of a squarefree complement in increasing order.

### 4.1 `Omega(m)=1`: no composite root cell

For `m=p` prime, the only complementary factorization is `1*p`; there is no mutual root-high pair.  This is the actual Goldbach-support sector, not a composite error sector to be excised.  On a hypothetical Goldbach counterexample its proper-prime reflected support is absent, but that is not an analytic root-endpoint estimate.

### 4.2 `Omega(m)=2`: exact zero-price cancellation

Let

\[
m=p_1p_2,\qquad p_1<p_2.
\]

A mutual-root pair can occur only when `p_1,p_2>alpha`.  The low divisors are then only `1`, so

\[
W_{\rm low}(m)=0.
\]

Because `m` is composite, (2.1) gives

\[
\boxed{W_{\rm high}(m)=0.}
\tag{4.1}
\]

Explicitly the high coefficients `+log p_1,+log p_2,-log(p_1p_2)` sum to zero.  Therefore every squarefree semiprime complement mutual-root cell is **exactly closed inside the physical high side**, with zero `S1` excision price.

This eliminates every possible composite survivor below `Omega=3`.

### 4.3 `Omega(m)=3`: complete cutoff partition

Let

\[
m=p_1p_2p_3,\qquad p_1<p_2<p_3.
\]

There are two distinct root-capable cutoff types.

#### A. `p_2>alpha`: excision is cheap

Then `p_2,p_3>alpha`.  Since `m<N`,

\[
p_1<\frac{N}{p_2p_3}<\frac{N}{\alpha^2}=(\log N)^{2L}.
\tag{4.2}
\]

Thus the least prime is only polylogarithmic.  The low divisors are `1,p_1`, hence

\[
W_{\rm low}(m)=\log p_1=O_L(\log\log N).
\tag{4.3}
\]

A standard two-linear-form upper sieve applied for fixed `p_1,p_2` to

\[
t=p_3,\qquad N-p_1p_2t
\]

and then summed over the polylogarithmic `p_1` range and the root/polylog `p_2` range gives, with the usual Goldbach local factor,

\[
S_{1,B}
\ll_L
\frac{N(\log\log N)^{O_L(1)}}{\log^2N}
=o(N/\log N).
\tag{4.4}
\]

The exact exponent of `loglog` is immaterial.  Route056 therefore deletes this entire noncanonical branch safely.  If `p_1>alpha` as well, the product would exceed `N` for large `N`, so no omitted three-high-prime case exists.

#### B. `p_2<=alpha`: the canonical crossing

Then also `p_1<=alpha`.  A mutual root pair exists precisely when

\[
D=p_1p_2>\alpha,\qquad p_3>\alpha.
\tag{4.5}
\]

This is exactly the G80/G89 cutoff pattern and has coefficients (1.2)–(1.5).

Split it by semiprime factor ratio.

1. **Polylog-balanced core**
   \[
   p_1,p_2=N^{1/4}(\log N)^{O_L(1)},
   \qquad p_3=N^{1/2}(\log N)^{O_L(1)}.
   \]
   Route057 plus Route056 gives
   \[
   S_{1,B}\ll_L N(\log\log N)^{C_L}/\log^2N=o(N/\log N),
   \]
   so this core is **exact-excision controlled**.

2. **Off-balanced factor-ratio sector**: `(OPEN-3)`.
   G89 shows why one cannot sum the fixed-box estimate through a positive-width internal factor interval.  The factor-scale measure contributes a nonzero integral and restores one logarithm; on every fixed-width substrip in the analyzed range there are infinitely many even targets on which the deletion price is at least `cN/log N`.  Thus exact excision is not uniformly budget-safe, and no cited replacement controls all the physical companions.  This is **OPEN**.

This proves the uniqueness of `(OPEN-3)` at minimal `Omega`.

### 4.4 `Omega(m)=4`: three canonical cutoff types

Let

\[
m=p_1p_2p_3p_4,\qquad p_1<p_2<p_3<p_4,
\]

and set prefix products `P_j=p_1\cdots p_j`.

#### A. `P_2>alpha`: canonical `2+2` crossing — upper-sieve controlled

Route035/G57 proves that ordering and `m<N` force all four primes into the quarter-root polylog shell.  For the ordered physical term

\[
d=P_2=p_1p_2,\qquad k=p_3p_4,
\]

a dimension-two sieve on

\[
t=p_4,\qquad N-(p_1p_2p_3)t
\]

gives per root block

\[
\ll_L
\frac{N(\log\log N)^5}{\log^3N}
+N^{3/4+o(1)}+N^{1/2+o(1)}
=o(N/\log^2N).
\]

There are only finitely many divisors of each four-prime `m`, and each additional physical divisor coefficient is at most `log N`, already of the same type as the audited bound.  Hence the whole selected canonical `Omega=4` tuple family is **upper-sieve controlled**.

#### B. `P_2<=alpha` but `p_3>alpha`: exact zero-price cancellation

Now every divisor involving `p_3` or `p_4` is high, whereas the low divisors are exactly the full divisor lattice of `p_1p_2`.  Therefore

\[
W_{\rm low}(m)
=-\sum_{d\mid p_1p_2}\mu(d)\log d
=\Lambda(p_1p_2)=0.
\tag{4.6}
\]

Since `m` is composite, also `W_high=0`.  This entire branch is **exactly closed at zero price**.

#### C. `P_2<=alpha` and `p_3<=alpha`: residual mutual-root crossings

This is the remaining set-theoretic branch.  It must be restricted further to tuples for which a mutual-root factorization actually exists, i.e. there is a proper divisor `a|m` with

\[
\alpha<a<\frac m\alpha,
\]

so that both `a` and `m/a` exceed `alpha`.

This residual includes two geometrically different possibilities:

- **canonical `1+3` crossing:** `P_3>alpha` and `p_4>alpha`, giving the reciprocal pair `P_3 <-> p_4`;
- **nonprefix `2+2` crossings:** even when `p_4<=alpha`, one may have for example `p_1p_4>alpha` and `p_2p_3>alpha` (or the other cross-pair partition), while the smallest pair `P_2=p_1p_2` remains at or below `alpha`.

The second possibility is why the condition `P_2<=alpha` cannot be followed merely by the prefix test `P_3>alpha,p_4>alpha`; the divisor lattice is not totally ordered by the canonical prime ordering.

None of these residual cells is the Route035 canonical `P_2|(p_3p_4)` sector.  Their low divisor sets are truncated non-lattices in general and can carry derivative-sized coefficients.  None of Routes033–035 or 053–057 supplies a complement-sector theorem with a uniform `o(N/log N)` excision price over their full internal factor scales.  Prime-side HB/F4 decompositions cannot be substituted for these literal complement factorizations.

Accordingly the residual mutual-root part of this branch is **OPEN at higher complexity**.  It does not alter the unique minimality of `(OPEN-3)`.

---

## 5. `Omega(m)>=5`: what is proved, and what is not

The cited routes do not justify a blanket statement that every fixed-`Omega>=5` complement root sector is closed.  A safe set-theoretic rule is the following.

### 5.1 Exact lattice-zero subcells

If the divisors below `alpha` are exactly the full divisor lattice of a proper squarefree **composite** core `a|m`, then

\[
W_{\rm low}(m)
=-\sum_{d\mid a}\mu(d)\log d
=\Lambda(a)=0.
\tag{5.1}
\]

The selected composite sector is then exactly zero-price excisable.  The `Omega=4`, `P_2<=alpha<p_3` case above is the first example.

### 5.2 Polylog-balanced fixed factor boxes

For a genuinely fixed/polylogarithmically many complement factor boxes, the same two-linear-form upper-sieve mechanism that underlies Routes035/057 often produces enough prime-density logarithms to make the selected price negligible.  This is a useful **upper-sieve submechanism**, but the cited routes do not prove that arbitrary fixed-power factor-scale aggregation preserves the needed `o(N/log N)` bound.  G89 warns exactly against such blind aggregation.

### 5.3 Remaining canonical crossings

When the low divisors form a truncated, non-lattice prefix and the internal factor ratios range over a positive-width set, there is no complete complement-sector theorem in the cited material.  Those cells must remain **OPEN** unless a separate constant-budget or switching theorem is supplied.

Thus G96 does **not** certify that `(OPEN-3)` is the only open cell in an absolute sense.  It certifies the stronger useful ordering statement: `(OPEN-3)` is the **only open cell of minimal `Omega`**, and every surviving higher-`Omega` issue lies strictly above it in factor complexity.

---

## 6. Medium-prime / all-gap axis: legal scope of Routes033–034/037

This is the main variable-side trap in the proposed splice.

Route033 considers a prime-side convolution cell

\[
\sum_q\lambda_q\sum_{m,s}\alpha_m\beta_s\,u_1(ms\bar a;q),
\]

where

- `s` is a short prime extracted from an **original Heath–Brown integer variable**;
- `m` is the remaining prime-side long coefficient;
- `q=pr` is the balanced squarefree semiprime **progression modulus**.

The Bettin–Chandee primary theorem indeed allows arbitrary coefficient sequences in its Kloosterman-fraction variables.  That flexibility lets Route033 carry arithmetic weights on the modulus.  It does **not** identify a prime divisor of the physical complement with the extracted prime-side `s`.

Therefore, for any complement cell, one may add an **analytic overlay**:

- if the relevant prime-side HB cell has a medium prime in one of its original variables, Route033 can control the corresponding balanced-semiprime-modulus discrepancy;
- if all at least five independent original prime-side variables avoid the medium interval, Routes034/037 give the all-gap absolute saving for those HB cells.

But neither label is a terminal complement-sector mechanism unless every physical ordered divisor and every low-complement companion has also been assigned.  In particular:

\[
\boxed{\text{“a complement factor is medium” does not imply Route033 applies.}}
\tag{6.1}
\]

and

\[
\boxed{\text{“the complement factors are all-gap” is not Route034's all-gap event.}}
\tag{6.2}
\]

The latter event in Route034 is a Cartesian sieve condition on original HB variables, not on the prime factorization of `m`.

This is why Route034's phrase “full coverage” is correctly read as **full coverage of the Route025 pure-`j=5` theorem-interface obstruction**, not full set-theoretic coverage of the Route006 complement endpoint.

---

## 7. Semiprime factor-ratio axis

There are two distinct uses of a semiprime factor ratio, which must not be conflated.

### 7.1 Semiprime as a progression modulus

Route025/G53 study whether a semiprime progression modulus can be assigned to Lichtman MainProp slots after choosing a prime-side HB Type-II split.  At `nu=2/5` and root total modulus exponent `1/2`, the zero-slack feasible smaller-prime exponent is exactly

\[
1/10\le \sigma\le1/5,
\]
with stricter interior after source epsilon losses.  The balanced point `sigma=1/4` fails direct MainProp, which motivated Routes031–034.

This is a **term-level prime-side theorem-interface map**.

### 7.2 Semiprime as the literal complement core `D=p_1p_2`

In `(OPEN-3)`, `D` is a factor of the physical complement.  The ordered high term with complementary modulus `k=D` may indeed put `D` into a progression-modulus theorem.  But the same fixed complement simultaneously produces the reciprocal root term and the one-sided companions `k=1,p_1,p_2`.  A theorem for the `k=D` term alone does not close the complement cell.

Route057 succeeds on the balanced core precisely because it switches from termwise discrepancy estimates to exact whole-sector excision and can afford the low-side price.  G89 shows that this price argument fails on a positive-width off-balanced strip.  Hence the complement factor-ratio phase diagram has the decisive terminal split

\[
\boxed{
\text{polylog-balanced }D\;\to\;\text{exact excision},
\qquad
\text{fixed-power off-balanced }D\;\to\;\text{OPEN}.
}
\tag{7.1}
\]

within the canonical `Omega=3` crossing.

---

## 8. Master coverage table

| Complement cell | Root/high structure | Medium/all-gap information | Legal terminal mechanism | Verdict |
|---|---|---|---|---|
| Any `Omega`, `k >= sqrt(N)(log N)^R` | actual complementary modulus high | irrelevant | Route011 BV/root-minus-log | **CONTROLLED** |
| `Omega=1` | no mutual root pair | irrelevant | actual Goldbach support, not composite excision | **not an error cell** |
| `Omega=2`, both primes `>alpha` | reciprocal pair only | irrelevant | exact divisor identity, `W_low=W_high=0` | **CONTROLLED** |
| `Omega=3`, `p2>alpha` | two large singleton factors; `p1<=log^{2L}N` | irrelevant | Route056 exact excision + two-linear-form upper sieve for low price | **CONTROLLED** |
| `Omega=3`, `p1,p2<=alpha<D`, `p3>alpha`, polylog-balanced | canonical `D <-> p3` root pair + `k=1,p1,p2` | prime-side overlay optional | Routes056+057 exact excision | **CONTROLLED** |
| `Omega=3`, same cutoff, fixed-power off-balanced `D` | same | prime-side medium-gap may control individual discrepancy terms only | no whole-sector terminal theorem | **OPEN — unique minimal survivor** |
| `Omega=4`, `p1p2>alpha` | canonical `2+2` | irrelevant | Route035/G57 dimension-two upper sieve | **CONTROLLED** |
| `Omega=4`, `p1p2<=alpha<p3` | full small composite-core lattice | irrelevant | exact zero-price divisor identity | **CONTROLLED** |
| `Omega=4`, `p1p2<=alpha`, `p3<=alpha`, and some proper divisor `a` satisfies `alpha<a<m/alpha` | residual `1+3` or nonprefix `2+2` mutual-root crossing | prime-side overlay optional | no cited full complement-sector theorem | **OPEN (higher complexity)** |
| `Omega>=5`, low set = full lattice of a proper composite core | exact lattice cancellation | irrelevant | exact zero-price excision | **CONTROLLED** |
| `Omega>=5`, fixed/polylog factor boxes with a proved two-form bound | depends | irrelevant | upper sieve | **CONTROLLED subcells** |
| `Omega>=5`, arbitrary truncated low-divisor crossings | mixed root/low companions | HB medium/all-gap is only an overlay | none from cited routes | **OPEN unless separately proved** |

The table shows why the answer to the task's global question is negative while the minimal obstruction is still sharply identifiable.

---

## 9. Hostile corrections to tempting parent readings

### 9.1 Route057 does not delete the full Wu fixed-exponent strip

Route057's theorem statement is explicitly polylog-balanced and its final scope paragraph correctly says the wider fixed-exponent strip remains a constant-budget problem.  One sentence saying the “whole canonical `Omega=3` root sector” may be deleted is too broad if read literally.  G89 supplies the counter-audit: fixed-width factor-scale aggregation can cost `N/log N`.

### 9.2 Route034 “full coverage” is not complement coverage

It covers the Route025/G53 **pure `j=5` prime-side HB obstruction** by partitioning the original five HB variables into medium-prime and all-gap cases.  It does not partition literal prime factors of `m=N-n`.

### 9.3 F4/HB factors are not complement prime factors

Routes042/047 and the F4/stable-tail discussion concern prime-side convolution identities.  The effective factors created by HB/F4 algebra do not determine `Omega(m)` and cannot be used as if they were the ordered factors `p_i` of the complement.

### 9.4 Low-complement terms are not ordinary BV errors

The canonical `Omega=3` terms with `k=1,p_1,p_2` are factor-restricted physical correlations.  G80/Route054 produce a varying-target lower bound at the natural `N/log^2N` scale.  Ordinary BV at small `k` addresses a different centered progression object and cannot erase them.

---

## 10. Minimal new theorem required

A complete complement-side root-endpoint closure must at least resolve `(OPEN-3)`.  The minimal useful new input may take either of two forms.

1. **Budgeted whole-sector theorem.**  Prove, uniformly for every even `N`, that the low-side price of the off-balanced canonical three-prime sector is at most
   \[
   (c_* - \delta)\frac{N}{\log N}
   \]
   with the normalization and singular factor matched to the Route008/010 reserve, where `c_*` is the available extremal reserve constant.  G89 rules out replacing this by a generic little-`o` assertion on a fixed-width strip.

2. **Pre-absolute-value cancellation/switching theorem.**  Control the complete physical packet
   \[
   \log(p_3/D)-\log p_3
   \]
   together with its matching low-side contribution before factor-scale absolute values, in exact Route006 variables and with the reflected prime weight retained.  A theorem only for the `k=D` progression term is insufficient.

Until one of these exists, the off-balanced canonical `Omega=3` crossing is a genuine complement-side survivor.

---

## 11. Final classification

- Route011 high-`k` wedge: **proved complement-side BV control**.
- Squarefree `Omega=2` mutual-root sector: **exactly zero**.
- Noncanonical `Omega=3` with `p_2>alpha`: **exact excision at upper-sieve-negligible price**.
- Polylog-balanced canonical `Omega=3`: **exactly excisable at negligible global cost**.
- Fixed-power off-balanced canonical `Omega=3`: **OPEN; unique minimal survivor**.
- Canonical ordered `Omega=4`, `2+2`: **upper-sieve controlled**.
- `Omega=4` with a complete small composite-core lattice: **exactly zero-price excisable**.
- Higher residual crossings (including `Omega=4` canonical `1+3` and nonprefix `2+2` cells): **not globally certified by the cited routes; some remain OPEN at higher complexity**.
- Prime-side medium-gap/all-gap HB mechanisms: **valid analytic overlays, not complement-factor identities**.
- Prime-side F4/HB root-minus-log mechanisms: **must not be relabeled as complement sectors**.
- Full complement-side physical root endpoint: **NOT YET CONTROLLED**.
- Goldbach conjecture: **OPEN**.
