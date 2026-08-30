# G223 TRACE — Li 2026 general/almost-all moduli versus the Route097 nonfactorable complement

Date: 2026-08-30  
Durable child: `goldbach-g223-260830`  
Logical session: `s_920ec63305a3caa15419ac24`  
Status: completed source/interface audit; overall no Route086/097 closure

## 0. Scope and question

G223 asks whether Runbo Li's 2026 v6 general-moduli and almost-all-moduli prime bounds can control the positive-density non-Maynard-factorable modulus complement isolated by G197, especially in a signed `mu(q)`-weighted Route086/097 packet.

The answer has three layers:

1. **General-modulus `t22` does not give a route-grade exceptional-set estimate.** In Li v6 it is stated only for "almost all" moduli, with no explicit exceptional-set cardinality/rate and no weighted exceptional-set bound such as `sum_{q in E} 1/phi(q)`.
2. **The strong full-mean theorem `t21` is for constructed prime minorants/majorants, not the prime indicator itself; and Section 2.5 explicitly says that for `theta >= 1/2` there is no nontrivial lower bound for the full-mean constant `C_0(theta)`.** The positive `C_0^*(theta)` belongs to the almost-all prime theorem, so it does not repair (1).
3. **The factored/bilinear Section 4 package does make a formal fixed-residue contact with part of the giant-prime/cofactor anatomy as printed, but it still requires a factorization, does not cover prime moduli, has only qualitative prime transfer at the relevant `C'_0=C'_1=1` interface, and—decisively—Li explicitly works with a fixed residue `a`, whereas Route086/097 requires the growing Goldbach residue `a=N`.**

Thus the overall classification is `route_negative / fixed-residue-only partial touch`, not a new complete-shell theorem.

Goldbach remains open.

## 1. Sources read independently

1. `00_RESEARCH_PROTOCOL.md`, SHA-256  
   `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
2. `tasks/G223.md`, SHA-256  
   `370b7f99acda87bc5eb64981f9b6dae1e22e9f3da3e6c6d9a71d2ab3c1b2a6ae`.
3. `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`, current SHA-256  
   `a5ee7904585a68e0ed23e218ef095a754c11f65c991b3f99cab04c56d359347d`.
4. `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`, SHA-256  
   `0d94e1659f8dac15ff571454916a800c0b46fccc340c921f2c9d831caa29d864`.
5. `outputs/G197/RESULT.md`, SHA-256  
   `66751b5a18465cd92e6294d7a05f05ba31ab111425a7c022b6229299ae604c02`, and its TRACE.
6. `outputs/G191/RESULT.md`, SHA-256  
   `c455e9a1e2dde5bf13b1f89b7b886d4cecfb1a30c950c990e4f090e6a960a67d`.
7. Runbo Li, 2026 v6 primary arXiv source archive  
   `literature/runbo_li_2602.20917v6.tar`, SHA-256  
   `B0FC912E5FA29B6D14A6D17DE487E67C703A9CAD87888AB39E9464A3D97AE392`.
   Its exact `main.tex` was extracted into the child-owned cache `outputs/G223/sources/main.tex`, SHA-256  
   `B4199A6AD96DB87E18DC8A055A14132DC99DA6532FCB2074723F0F06B3E51FD4`.

No Lean/lake command was used. No push was performed.

## 2. Route object and residual anatomy

Route086 has the exact identity

\[
T_N=\sum_{ab+cd=N}\mu(a)\mu(c)\log b\,G_N(d),
\]

and Route097, on a fixed smooth `d>1` share and primitive sector `(a,N)=1`, exposes a centered progression packet schematically

\[
\Delta(a)=\sum_{c\asymp C}\mu(c)\sum_{d\asymp D}(\log d)W(a,c,d)
\left(1_{cd\equiv N\pmod a}-\frac{1_{(cd,a)=1}}{\phi(a)}\right).
\]

On the symmetric line `a ~ X^t`, Maynard factorability covers moduli having a divisor with exponent

\[
2t-1<s<\frac{4-7t}{5},
\qquad \frac{17}{33}<t<\frac9{17}.
\]

G197 proved that the complement is not sparse. For any fixed

\[
0<s_0<s_1<2t-1,
\]

there is a positive-density squarefree family

\[
q=pm\asymp X^t,
\qquad X^{s_0}<m<X^{s_1},
\]

with `p` prime and no legal Maynard divisor. Its absolute Möbius mass is `asymp X^t`; each Möbius sign separately has positive density. Prime residuals have size `asymp Q/log Q`, and fixed-open semiprime residuals have size `asymp Q/log X` with fixed sign `mu=+1`.

These are the families against which Li's exceptional-set and factorization statements must be tested.

## 3. Li explicitly fixes the residue

This is a decisive theorem-interface issue independent of every exceptional-set calculation.

In the introduction of the primary TeX, immediately before the large-modulus survey, Li writes (line 141 of the cached source):

> `From here, we suppose that a in Z \ {0} is fixed.`

The paper later describes its purpose as studying average distributions in **fixed residue classes** (around line 205). Main Theorem `t11` is also explicitly stated for **any fixed** nonzero integer `a` (around lines 208--218).

Sections 2--4 locally write phrases such as "for any `a`", but they are inside this global convention; no range such as `|a| <= x^C`, no maximum over residues, and no implied-constant uniformity in a growing `a` is stated.

Route086/097 requires the congruence residue

\[
cd\equiv N\pmod q,
\]

so Li's residue would be

\[
a_{\rm Li}=N,
\]

which grows on the same asymptotic scale as `x ~ N`.

Therefore the published Li v6 theorem interface **cannot be invoked with `a=N`**. Restricting to `(q,N)=1` repairs reducedness only; it does not repair the missing growing-residue uniformity. This independently agrees with the analogous fixed-residue obstruction found in G191 for Yang 2026.

Everything below therefore grants fixed residue as a hypothetical favorable interface in order to decide whether there is any additional obstruction.

## 4. Section 2: what `t21` actually gives

Section 2 takes general moduli `q ~ Q=x^theta` and constructs sieve functions `rho_0,rho_1` satisfying

\[
\rho_0(n)\le 1_{\mathbb P}(n)\le\rho_1(n).
\]

Theorem `t21` gives the **full modulus L1 discrepancy** for each constructed weight:

\[
\sum_{q\sim Q,(q,a)=1}
\left|
\sum_{n\le x,n\equiv a(q)}\rho_j(n)
-
\frac1{\phi(q)}\sum_{n\le x,(n,q)=1}\rho_j(n)
\right|
\ll_A \frac{x}{(\log x)^A}.
\tag{4.1}
\]

This is quantitatively excellent for `rho_j`. In particular, if one defines a `rho_j`-exceptional set by

\[
|\Delta_{\rho_j}(q)|>\frac{x}{Q(\log x)^B},
\]

then Markov applied to (4.1) gives

\[
\#E_{\rho_j}\ll \frac{Q}{(\log x)^{A-B}}.
\]

So **Li's approximants themselves do have arbitrarily strong logarithmic exceptional control**.

However, this is not yet a theorem for primes. The quality of the transfer depends on the global masses of `rho_0,rho_1`, encoded by `C_0(theta),C_1(theta)`.

## 5. Section 2.5 explicitly kills the full-mean lower-bound route for `theta >= 1/2`

The detailed lower-bound subsection is unambiguous. After decomposing the prime sieve, Li writes (around lines 1114--1121):

> `However, we cannot give an asymptotic formula ... for the last sum above. Hence we cannot get any nontrivial lower bound for C_0(theta) for theta >= 1/2.`

Thus the schematic positivity written in the early statement of `t21` must **not** be read as a usable quantitative prime minorant density beyond the square-root barrier. The detailed theorem construction explicitly provides no nontrivial full-mean lower bound there.

This prevents the following tempting but invalid argument:

1. use the arbitrarily-log-saving L1 estimate (4.1) for `rho_0`;
2. replace `rho_0` by primes at negligible cost;
3. thereby obtain a quantitative exceptional-set theorem for the prime indicator.

Step 2 has no source support for `theta>=1/2` because `C_0(theta)` has no nontrivial lower bound there.

## 6. `t22` and `C_0^*(theta)`: positive almost-all lower bounds, but no quantitative exceptional set

Theorem `t22` states that **for almost all** `q <= Q`,

\[
\frac{C_0^*(\theta)x}{\phi(q)\log x}
\le \pi(x;q,a)\le
\frac{C_1^*(\theta)x}{\phi(q)\log x}.
\tag{6.1}
\]

The source gives useful positive values of `C_0^*` throughout the first Route097 collar below `17/32`. For example, Table 2.6 gives

\[
C_0^*(0.517)\ge 0.6033,
\quad
C_0^*(0.525)\ge0.4499,
\quad
C_0^*(0.529)\ge0.3579,
\quad
C_0^*(0.530)\ge0.3339,
\]

and the method remains nontrivial up to `theta=17/32-epsilon`. The source then explicitly says that this method collapses for `theta>=17/32` and there is no intermediate grey area.

So in the symmetric Route097 interval

\[
\frac{17}{33}<t<\frac9{17},
\]

`C_0^*(t)>0` is genuinely meaningful for almost all moduli in the subrange below `17/32`.

But this does **not** yield the needed signed centered estimate:

- (6.1) is only a constant-factor lower/upper bound, not an asymptotic formula with a small relative error;
- Route086/097 has a signed `mu(q)` coefficient, so a one-sided inequality is not cancellation;
- partial arithmetic cells can carry real principal terms of `N/log N` scale, which cannot be discarded before the Route093-style global principal recombination;
- most importantly, `t22` says only "almost all".

A search of the full v6 primary TeX found **no stated quantitative cardinality for the exceptional set in `t22`**, no rate in the `o(Q)` implicit in "almost all", and no bound of the form

\[
\sum_{q\in E}\frac1{\phi(q)}\ll (\log x)^{-B}
\]

or a Möbius-weighted analogue.

The high-dimensional Harman sieve inputs used specifically for the `C_0^*,C_1^*` argument (e.g. Lemmas `l218`, `l219`, `l220`, `l221`) are likewise stated merely as holding "for almost all" moduli (the last one: almost all prime moduli), without an explicit exceptional cardinality in Li v6.

Hence one cannot simply transfer the arbitrary `A` in (4.1) to the actual-prime `t22` exceptional set.

## 7. Why the unquantified exceptional set is fatal for the G197 residual

In the usual density-one meaning, "almost all `q~Q`" allows an exceptional family of any size `o(Q)`. In particular,

\[
\#E=\frac{Q}{\log x}
\tag{7.1}
\]

is fully compatible with the printed `t22` statement.

This already has the exact scale of G197's robust residual cells:

- prime moduli: `asymp Q/log Q` and fixed sign `mu=-1`;
- every fixed-open semiprime exponent cell: `asymp Q/log x` and fixed sign `mu=+1`.

Therefore **the entire prime residual or an entire fixed-open semiprime residual may lie inside the unquantified `t22` exceptional set without contradicting Li's theorem**.

The positive-density giant-prime/cofactor family cannot be wholly exceptional, but an arithmetic subfamily of size `Q/log x` can be, and G197 shows both Möbius signs occur with large support. Cardinality alone therefore gives no signed cancellation.

There is also a direct scale check. Grant the favorable prime-AP reduction and `q~Q=x^t`. A natural prime-count packet has size

\[
\asymp \frac{x}{Q\log x}
\]

per modulus. On an exceptional family of size `Q/log x`, the corresponding `Lambda`-weighted packet can have scale

\[
\frac{Q}{\log x}\cdot\frac{x}{Q}\asymp\frac{x}{\log x}.
\]

This is already the Route086 target scale `N/log N`. Restoring the other fixed-share logarithmic factor `log b ~ log N` permits **N-scale raw mass** before the required centered/global recombination.

This is not a claim that such concentration occurs; it is the precise statement that **Li's printed almost-all theorem does not exclude it**.

## 8. Section 3: first 2-factored moduli still require the Maynard-type factor conditions for full-mean lower bounds

Section 3 writes `q=q_1q_2`, with `Q_i=x^{theta_i}`. Theorem `t31` gives a full L1 theorem for the sieve approximants and `t32` gives an almost-all prime inequality for moduli possessing that factorization.

For the full-mean lower constant, Section 3.4 says that nontrivial `C_0(theta_1,theta_2)` requires at least

\[
2\theta_1+\theta_2\le1-2\varepsilon,
\tag{8.1}
\]

and

\[
7\theta_1+12\theta_2\le4-\varepsilon.
\tag{8.2}
\]

It explicitly states that if either condition fails, no nontrivial lower bound is obtained. These are the same Maynard-type factor restrictions that do not solve the giant-prime complement after optimizing the Route097 split.

Thus Section 3's first factored package does not convert the general positive-density complement into a full-mean theorem.

## 9. Section 4: a real formal contact with the giant-prime/cofactor anatomy as printed

Section 4 replaces the Section 3 absolute value in the modulus variables by arbitrary divisor-bounded bilinear coefficients. Theorem `t41` has the form

\[
\sum_{q_1\sim Q_1}\sum_{q_2\sim Q_2}
\lambda_{1,q_1}\lambda_{2,q_2}\,\Delta_{\rho_j}(q_1q_2)
\ll_A \frac{x}{(\log x)^A},
\tag{9.1}
\]

for arbitrary divisor-bounded complex `lambda_1,lambda_2` (again under fixed residue).

This weight class is, in principle, compatible with a selected factorization of a squarefree giant-prime/cofactor modulus `q=pm`: one can put the prime indicator on the giant factor and `mu(m)` or the fixed-sign squarefree cofactor indicator on the other factor. Since

\[
1_{\mu(m)=\pm1}=\frac{\mu(m)^2\pm\mu(m)}2,
\]

fixed Möbius-sign cells are finite linear combinations of divisor-bounded factor weights.

More strikingly, the source repeatedly prints in Theorems `t47` and `t413` the condition

\[
C_1'(\theta_1,\theta_2)=C_0'(\theta_1,\theta_2)=1
\]

whenever, among other alternatives,

\[
\theta_1+3\theta_2<1,
\quad
\theta_1+\theta_2<\frac{29}{56},
\quad
\theta_2<\max\left(\frac{1-2\theta_1}{2},\frac{2-2\theta_1}{5}\right).
\tag{9.2}
\]

Map the G197 giant-prime family by

\[
\theta_1=t-s,\qquad \theta_2=s,
\qquad 0<s<2t-1.
\]

For

\[
\frac{17}{33}<t<\frac{29}{56},
\tag{9.3}
\]

all of (9.2) hold:

- `theta_1+theta_2=t<29/56`;
- `theta_1+3theta_2=t+2s<5t-2<1` (indeed `t<3/5`);
- the first branch of the max is unavailable for `t>1/2`, but the second asks
  \[
  s<\frac{2(1-t)}3,
  \]
  and `s<2t-1` implies this throughout `t<5/8`.

Thus, **as printed in Li v6**, the Section 4 `C'_0=C'_1=1` region formally touches every positive-exponent giant-prime/cofactor band in the narrow sliver

\[
\boxed{\frac{17}{33}<t<\frac{29}{56}},
\qquad
\frac{29}{56}-\frac{17}{33}=\frac5{1848}\approx0.00270563.
\tag{9.4}
\]

This is a genuine factored fixed-residue contact that the pure general-moduli `t22` discussion would miss.

### 9.1 Why this is not yet a certified Route086 cell

There are four independent reasons not to promote (9.4) to Route closure.

**(i) Growing residue.** The theorem is still inside Li's global fixed-`a` convention. Route086 requires `a=N`. This alone blocks direct use.

**(ii) Prime moduli remain outside the two-positive-exponent factorization.** The G197 prime cell (`asymp Q/log Q`, fixed `mu=-1`) has no `q=q_1q_2` decomposition with two growing factors, so Section 4 does not exhaust the residual shell.

**(iii) Quantitative prime transfer.** `t41` is a theorem for the constructed `rho_j`. The equalities `C'_0=C'_1=1` allow a qualitative sandwich transfer to actual primes on nonnegative factor-weight cells: the global mass of `rho_1-rho_0` is `o(x/log x)`, and after splitting Möbius signs into nonnegative cells one obtains at best a qualitative `o(x/log x)` prime discrepancy at this interface. The source does not state the stronger log-power rate needed after restoring Route086 logarithmic weights. Multiplication by a remaining `log N` can turn `o(N/log N)` into only `o(N)`, not the required `o(N/log N)`.

**(iv) Source-internal provenance warning.** The introduction states Fouvry's actual-prime bilinear condition (its equation (6)) as
\[
Q_1Q_2^3<x,
\quad Q_1Q_2<x^{29/56},
\quad
Q_1<\max(x^{1/2}Q_2^{-1},x^{2/5}Q_2^{-2/5}).
\tag{9.5}
\]
For the giant orientation `(theta_1,theta_2)=(t-s,s)` with `t>1/2` and `s<2t-1`, the last inequality in (9.5) fails in both branches. Yet (9.2), printed repeatedly in the Section 4 theorem lists, passes. The proof of `t47/t413` only says that statements (2)--(6) follow from a list of earlier results (BV, `t11`, Baker--Harman and Fouvry) and does not identify which source supplies each branch. Therefore (9.4) should be treated as a **formal Li-package contact requiring a hostile provenance check**, not as an independently certified direct Fouvry prime theorem.

These issues are stronger than merely saying the contact is small.

## 10. Why `C_0^*(theta)>0` is not a one-sided Route086 escape

One could try to use the sign of `mu(q)` and a lower bound for primes on good moduli. This does not produce the needed complete centered estimate.

For good `q`, `C_0^*>0` proves a positive density of primes in the progression. But the gap to the expected principal can be a fixed fraction:

\[
\left(1-C_0^*(\theta)\right)\frac{x}{\phi(q)\log x},
\]

which is a principal-scale quantity, not an error. Changing the sign with `mu(q)=\pm1` changes which one-sided inequality is favorable but does not make this fixed principal uncertainty cancel. In addition, the exceptional set can be chosen from fixed-sign prime/semiprime residuals at size `Q/log x`.

Route086/093 bookkeeping also forbids deleting a partial arithmetic main sectorwise: individual cells can have genuine `N/log N` mains, and principals must be recombined globally. Therefore `C_0^*>0` is useful for an almost-all existence statement, but **not for the signed centered Route086 deletion required here**.

## 11. Final theorem-interface classification

### General moduli (`t21/t22`)

- `t21` full L1 for `rho_j`: **match for approximants only**, with arbitrary logarithmic mean saving.
- nontrivial `C_0(theta)` for `theta>=1/2`: **explicitly unavailable in Section 2.5**.
- `t22` actual primes: **positive constant-factor lower bound for almost all q**, not a centered asymptotic.
- `t22` exceptional cardinality/rate: **not stated quantitatively in Li v6**.
- exceptional `sum 1/phi(q)` or Möbius weight: **not stated**.
- entire prime or fixed-open semiprime G197 cell may be exceptional: **yes, compatible with the printed theorem**.
- Route-scale exceptional mass `N/log N`, and after the remaining log weight `N`: **not excluded**.

### Factored moduli (Sections 3--4)

- Section 3 full-mean lower bound still needs Maynard-type factor inequalities: **does not solve the nonfactorable anatomy**.
- Section 4 arbitrary bilinear modulus weights can encode `mu(pm)` after selecting the factorization: **yes**.
- Printed `C'_0=C'_1=1` branch touches giant-prime/cofactor bands for `17/33<t<29/56`, `0<s<2t-1`: **formal fixed-residue partial touch**.
- prime modulus residual: **not covered by two-growing-factor package**.
- quantitative log-power transfer to actual prime Route086 packet: **not stated**.
- provenance of the surprising branch versus the introduction's explicit Fouvry inequality: **requires hostile check before promotion**.

### Residue

- Li v6 assumes fixed nonzero `a`: **explicit**.
- Route086/097 requires `a=N` growing with `x`: **no-match**.
- uniform growing-residue theorem supplied by Li v6: **none stated**.

## 12. Verdict

**`route_negative / fixed-residue-only partial touch`.**

Li 2026 materially illuminates the residual problem but does not provide a usable theorem for the signed Route086/097 complement as currently stated. The general-moduli almost-all theorem is too weakly quantified on its exceptional set and too one-sided/constant-factor on good moduli; the full-mean minorant has no nontrivial `C_0(theta)` beyond `1/2`; and every potentially stronger factored application retains the fixed-residue obstruction. Section 4 contains a narrow formal giant-prime/cofactor contact below `29/56`, but it is not a complete-shell result and is not valid for the growing Goldbach residue without new uniformity.

The weakest genuinely useful extension would need, at minimum, a **growing-residue-uniform** fixed-share theorem and either:

1. an actual-prime signed/factored discrepancy with enough logarithmic saving after all Route weights are restored, plus exhaustive treatment of prime and other nonfactorable moduli; or
2. an almost-all theorem with an explicit exceptional-set **weighted mass** small enough that the exceptional contribution is `o(N/log N)` after the Route086 logarithmic weights, not merely `o(Q)` cardinality.

Goldbach remains open.
