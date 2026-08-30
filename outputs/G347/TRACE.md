# G347 TRACE — independent source-level audit of Route138 pre-Poisson Maynard attachment

Date: 2026-08-30
Task: G347
Durable child: `goldbach-g347-260830`
Logical session: `s_f2e61b6c63c652cee11ee4a1`
Status vocabulary: literature / proved_lemma / open as in `00_RESEARCH_PROTOCOL.md`.

## 0. Scope and independence

Read independently:
- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G347.md`;
- current parent synthesis Routes125, 128, 135, 136, 138;
- Route097, because Route138 explicitly imports its Maynard parameter map;
- James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250v1 (15 Jun 2020), directly from the primary PDF and TeX.

Forbidden siblings `G348`–`G350` RESULT/TRACE were not read.

The withdrawn Dong–Robles–Zeindler arXiv:2601.00292 v1 was not used.

Fresh primary-source cache created only under this child:
- `outputs/G347/sources/maynard_2006.08250.pdf`, SHA-256 `561508E19CD9B56A8CBB68BE5C238B213F58AA3973DBEC3EB201B7834AD56F4C`;
- `outputs/G347/sources/maynard_2006.08250.txt`, generated from the PDF for line/page inspection.

Independent local primary TeX read from the existing source cache:
- `outputs/G127/sources/maynard_III/Uniform.tex`, SHA-256 `E7C53EAF47783EC05F6A589A677038831CFD131E17DE91E9B8AB81AD87133DE1`.

No prior G196/G199 result was used to establish the theorem mapping below; Route097 itself was read only as current parent synthesis/context.

## 1. Parent input and exact pre-Poisson algebra

Route125 starts from the logarithmically lifted smooth box
\[
\mathcal S_{A,B,M,F}(N)
=-\sum_{ab+mf=N}\mu(a)\kappa(m)
\frac{\log b\,\log f}{\log(mf)}W(a,b,m,f),
\qquad \kappa=\mu*\mu,
\]
with `mf>1`, central/macroscopic additive shares, and smooth dyadic scales
\[
a\asymp A,\quad b\asymp B,\quad m\asymp M,\quad f\asymp F.
\]
In the H5 geometry, `MF=N^{1+o(1)}`; write
\[
A=N^\alpha,\qquad M=N^\beta,\qquad F=N^{1-\beta}
\]
at exponent level. Polylogarithmic displacement of `MF` from `N` changes exponents only by `o(1)` and is harmless only for fixed-margin cells.

For fixed `a`, the equation is exactly equivalent to
\[
mf\equiv N\pmod a,
\qquad b=\frac{N-mf}{a}>0.
\]
Restrict the reduced sector
\[
(a,N)=1.
\]
Then any solution automatically has
\[
(mf,a)=1.
\]
Therefore the exact Maynard-centered discrepancy for this sector is
\[
\Delta_a
:=\sum_{m\asymp M}\sum_{f\asymp F}
\kappa(m)G_N(a,m,f)
\left(
1_{mf\equiv N\,(a)}
-\frac{1_{(mf,a)=1}}{\phi(a)}
\right),
\]
where
\[
G_N(a,m,f)
=\frac{\log((N-mf)/a)\,\log f}{\log(mf)}
W\!\left(a,\frac{N-mf}{a},m,f\right).
\]
The original reduced selected anatomy is **not** equal to the discrepancy. It is exactly
\[
\mathcal S_{\rm sel}^{\rm red}
=\mathcal P_{\rm sel}^{\rm red}
-\sum_{a\in\mathcal A_{\rm sel}}\mu(a)\Delta_a,
\]
with retained principal contribution
\[
\boxed{
\mathcal P_{\rm sel}^{\rm red}
=-\sum_{a\in\mathcal A_{\rm sel}}\frac{\mu(a)}{\phi(a)}
\sum_{m,f\atop (mf,a)=1}\kappa(m)G_N(a,m,f).
}
\]
This principal term is kept throughout G347. Route128/135 estimates the zero mode only after the complete smooth-box anatomy is restored; that theorem is not sectorwise permission to delete the displayed principal term.

## 2. Exact primary theorem audit — Maynard Proposition 5.3

### 2.1 Siegel–Walfisz definition

Primary PDF p. 8, Definition 1, equation (4.1): a complex sequence `alpha_n` satisfies Maynard's Siegel–Walfisz condition if, for every `d,q>=1`, `(a,q)=1`, and every `A>1`,
\[
\left|
\sum_{n\sim N\atop n\equiv a(q),(n,d)=1}\alpha_n
-\frac1{\phi(q)}
\sum_{n\sim N\atop (n,dq)=1}\alpha_n
\right|
\ll_A \frac{N\tau(d)^{O(1)}}{(\log N)^A}.
\]
The source explicitly notes that `1`, `mu`, and the prime indicator satisfy this condition.

### 2.2 Proposition 5.3

Primary PDF p. 9, Proposition 5.3, “Type II estimate near `x^{1/2}`” (source label `prpstn:Zhang`). It assumes:
- `alpha_n`, `beta_m` are complex sequences with divisor-function bounds;
- `alpha_n` satisfies the above Siegel–Walfisz condition;
- `Q_1Q_2=x^{1/2+delta}`;
- `NM\asymp x`;
- for the paper's same fixed small `epsilon`, 
\[
Q_1^7Q_2^{12}<x^{4-10\epsilon},
\]
\[
x^{2\delta+\epsilon}Q_1<N<\frac{x^{1-\epsilon}}{Q_1}.
\]
Then, for arbitrary requested logarithmic saving exponent (the proposition's parameter `A`),
\[
\sum_{q_1\sim Q_1}\sup_{(b,q_1)=1}
\sum_{q_2\sim Q_2}
\sup_{\substack{(a,q_1q_2)=1\\a\equiv b\,(q_1)}}
\left|
\sum_{n\sim N}\alpha_n\sum_{m\sim M}\beta_m
\left(1_{nm\equiv a(q_1q_2)}
-\frac{1_{(nm,q_1q_2)=1}}{\phi(q_1q_2)}\right)
\right|
\ll_A \frac{x}{(\log x)^A}.
\]

Important source-facing facts:
1. The theorem already sums the complete dyadic `q_1,q_2` family in L1. There is no later polynomial factor-pair count to restore.
2. The residue is not fully arbitrary independently at the two levels: for fixed `q_1` one first chooses `b mod q_1`, then for each `q_2` one may choose any primitive residue `a mod q_1q_2` lifting that `b`. The fixed residue `N mod q_1q_2` satisfies this exactly in the reduced sector: choose
   \[
   b\equiv N\pmod{q_1},\qquad a_{\rm res}\equiv N\pmod{q_1q_2}.
   \]
3. The source fixes one sufficiently small `epsilon` globally. Hence inequalities below with `epsilon=0` are only open-limit shorthand. For any fixed compact point in the open limiting polygon, choose one fixed sufficiently small source epsilon below the available margin before applying the theorem.

## 3. Coefficient audit

### 3.1 The arbitrary coefficient

\[
\kappa(m)=(\mu*\mu)(m)=\sum_{d|m}\mu(d)\mu(m/d),
\]
so exactly
\[
|\kappa(m)|\le \tau(m).
\]
After smooth cutoffs and bounded Mellin twists, the `m`-sequence remains divisor-bounded. No Siegel–Walfisz property of `kappa` is claimed or required.

### 3.2 The smooth `f` factor really is Siegel–Walfisz

This is a proved lemma, not an imported statement.

Let `w` be a complex smooth weight supported on `f\asymp F` with
\[
\|w\|_\infty+\int |w'(t)|dt\ll (\log N)^C,
\]
and assume `F>=N^eta` for fixed `eta>0`. Then `alpha_f=w(f)` satisfies Maynard's Definition 1 uniformly.

Proof: for a reduced residue `r mod q`, expand only the `d`-coprimality:
\[
1_{(n,d)=1}=\sum_{e|d,e|n}\mu(e).
\]
Terms with `(e,q)>1` have no solution to `n\equiv r mod q`. For `(e,q)=1`, CRT leaves one progression modulo `eq`, and elementary weighted progression counting gives
\[
\sum_{n\sim F\atop n\equiv r(q),\ e|n}w(n)
=\frac1{eq}\int w+O(\|w\|_\infty+\operatorname{Var}(w)).
\]
Therefore
\[
\sum_{n\sim F\atop n\equiv r(q),(n,d)=1}w(n)
=\frac1q\prod_{p|d,p\nmid q}\left(1-\frac1p\right)\int w
+O(\tau(d)(\log N)^C).
\]
Averaging this identity over the `phi(q)` reduced residues gives exactly the main term in Maynard Definition 1; hence the discrepancy is
\[
O(\tau(d)(\log N)^C).
\]
Since `F>=N^eta`, for every fixed `J` this is
\[
\ll_J F\tau(d)^{O(1)}(\log F)^{-J}.
\]
Thus the smooth sequence is Siegel–Walfisz.

The same argument is uniform after multiplying `w(f)` by normalized `\log f`, by `f^{it}`, or by other Mellin factors with `|t|<= (\log N)^C`: the total variation remains polylogarithmic. In the claimed beta window, `F=N^{1-\beta}` has exponent at least about `2/5`, so the required fixed positive `eta` is available.

### 3.3 Logarithmic normalization

The raw `log f` is not itself bounded by a fixed power of `tau(f)` at primes. It must be normalized before applying Proposition 5.3. Write, on a fixed dyadic box,
\[
\log f=(\log N)\,\frac{\log f}{\log N},
\]
where the normalized factor is `O(1)`. Likewise `log b/log(mf)=O(1)` up to a global `O(log N)` scale for the full product weight. The theorem is invoked with an arbitrarily large logarithmic saving parameter so these restored logarithms are harmless.

## 4. Coupled quotient/log weight separation

The only non-product coefficient is
\[
G_N(a,m,f)
=\frac{\log((N-mf)/a)\log f}{\log(mf)}
W\left(a,\frac{N-mf}{a},m,f\right).
\]
On a central/macroscopic smooth box, `mf` and `N-mf` are positive and at least inverse-polylogarithmic fractions of `N`. Normalize `a=A u`, `m=M x`, `f=F y`. After pulling out the normalized `log f`, the remaining dependence is a smooth function
\[
H_N(u,xy)
\]
of `u=a/A` and the product `xy=mf/(MF)`. Derivatives in logarithmic coordinates cost at worst fixed powers of `log N` in the allowed macroscopic endpoint geometry.

Apply two-dimensional Mellin inversion to `H_N(u,v)` on its positive compact support:
\[
H_N(u,v)=\iint \widehat H_N(s,t)u^{is}v^{it}\,ds\,dt.
\]
Since `v=xy`, each Mellin component factors exactly:
\[
u^{is}v^{it}=u^{is}x^{it}y^{it}.
\]
Thus after inversion each term has:
- a bounded modulus weight depending on `a=q_1q_2`;
- a divisor-bounded `m` coefficient `kappa(m)` times a bounded Mellin twist;
- a smooth Siegel–Walfisz `f` coefficient times a bounded Mellin twist.

Truncate Mellin frequencies at a fixed polylogarithmic height. Smoothness gives an arbitrary-log tail; the transform L1 norm and the SW total-variation constants cost only `(log N)^{O(1)}`. Hence Proposition 5.3's arbitrary-log saving absorbs the separation cost.

This is the legal bridge for the coupled `log b/log(mf)` weight. No prime-quotient coefficient is introduced.

## 5. Fixed target and residue audit

The Goldbach target `N` remains fixed throughout. Maynard does not average over this target; instead its nested residue suprema are uniform enough to choose the residue `N` separately for every modulus.

On `(a,N)=1`, with selected factorization `a=q_1q_2`, choose
\[
b_{q_1}=N\pmod{q_1},
\qquad
a_{q_1,q_2}=N\pmod{q_1q_2}.
\]
Then `(b_{q_1},q_1)=1`, `(a_{q_1,q_2},q_1q_2)=1`, and
\[
a_{q_1,q_2}\equiv b_{q_1}\pmod{q_1}.
\]
So Proposition 5.3 applies without any almost-all-`N` substitution.

## 6. Factor-family ledger

Restrict to squarefree `a` (already forced by `mu(a) != 0`) possessing a selected ordered factorization
\[
a=q_1q_2,
\qquad q_1\asymp Q_1,
\quad q_2\asymp Q_2.
\]
Choose one canonical eligible factorization for each selected `a` (for example the first divisor in the chosen dyadic bin). Then the map from selected `a` to ordered pairs `(q_1,q_2)` is injective. After the theorem is legally applicable,
\[
\left|\sum_{a\in\mathcal A_{\rm sel}}\mu(a)\Delta_a\right|
\le \sum_{(q_1,q_2)\in\mathcal F_{\rm sel}}|\Delta_{q_1q_2}|
\]
and this is a sub-sum of Maynard's existing L1 family. There is no `Q_1`, `Q_2`, `A`, or `tau(a)` cardinality factor to restore.

If one later covers a bounded exponent interval by ordinary dyadic divisor bins, the number of bins is only `O(log N)`, again absorbable by the arbitrary-log theorem. This does **not** cover moduli with no divisor in the required window.

Signs are preserved inside `kappa(m)` until Maynard's theorem applies to the arbitrary coefficient. The outer `mu(a)` sign is discarded only after reaching Maynard's L1 discrepancy theorem.

## 7. Exact exponent elimination

Let the Maynard scale be
\[
x\asymp MF=N^{1+o(1)}.
\]
Write
\[
Q_1=x^\rho,
\qquad Q_2=x^{\alpha-\rho},
\qquad Q_1Q_2=x^\alpha=x^{1/2+\delta},
\]
so
\[
\delta=\alpha-\frac12.
\]
Use the smooth `f` variable as Maynard's SW factor. Its length exponent is
\[
\gamma=1-\beta.
\]

### 7.1 Literal Maynard inequalities

The modulus condition gives
\[
7\rho+12(\alpha-\rho)<4-10\epsilon,
\]
that is
\[
\boxed{\rho>\frac{12\alpha-4+10\epsilon}{5}.}
\]

The SW-length lower bound gives
\[
\rho+2\alpha-1+\epsilon<\gamma,
\]
and the upper bound gives
\[
\gamma<1-\rho-\epsilon.
\]
Thus
\[
\boxed{
\frac{12\alpha-4+10\epsilon}{5}
<\rho<
\min(\gamma-2\alpha+1-\epsilon,\,1-\gamma-\epsilon).
}
\]
Substituting `gamma=1-beta`,
\[
\boxed{
\frac{12\alpha-4+10\epsilon}{5}
<\rho<
\min(2-\beta-2\alpha-\epsilon,\,\beta-\epsilon).
}
\tag{G347-rho}
\]

### 7.2 Eliminated polygon

In the Route125 relevant range `alpha>=1/2`, the lower bound in (G347-rho) is positive. Existence of `rho` is equivalent to
\[
\boxed{22\alpha+5\beta<14-15\epsilon,}
\]
\[
\boxed{12\alpha-5\beta<4-15\epsilon.}
\tag{G347-poly}
\]
The two inequalities together make the auxiliary `rho<alpha` requirement harmless. Adding them yields
\[
34\alpha<18-30\epsilon,
\]
so, for Maynard's sufficiently small fixed `epsilon`, `alpha<9/17-(15/17)epsilon` implies
\[
\frac{12\alpha-4+10\epsilon}{5}<\alpha.
\]
Thus the lower endpoint lies below `alpha`; if either Maynard upper endpoint exceeds `alpha`, choose `rho` below `alpha` as well. The positivity of the Maynard upper endpoints follows from their being larger than the positive lower endpoint.

Equivalently the literal nonempty polygon may be written
\[
\boxed{
\frac12\le\alpha<\frac9{17}-\frac{15}{17}\epsilon,
\qquad
\frac{12\alpha-4+15\epsilon}{5}<\beta<
\frac{14-22\alpha-15\epsilon}{5}.
}
\tag{G347-exact-polygon}
\]
The parent Route138 epsilon-free inequalities are therefore correct as open-limit shorthand, but the source-level statement requires the displayed fixed epsilon trimming.

## 8. The alpha=1/2 window

Set `alpha=1/2`. Then (G347-rho) is
\[
\frac25+2\epsilon<\rho<\min(\beta-\epsilon,1-\beta-\epsilon).
\]
This interval is nonempty exactly when
\[
\boxed{
\frac25+3\epsilon<\beta<\frac35-3\epsilon.
}
\tag{G347-beta-window}
\]
Thus the claimed epsilon-free window
\[
2/5<\beta<3/5
\]
is **certified as the open limiting window**, with the necessary literal epsilon margin above.

It is useful to express the anatomy by the small complementary divisor exponent
\[
\sigma:=\alpha-\rho=\frac12-\rho.
\]
Then at `alpha=1/2`,
\[
\boxed{
|\beta-1/2|+\epsilon<\sigma<1/10-2\epsilon.
}
\]
So Maynard's `q_1` is the large factor and `q_2` is the selected small factor. This is a genuine factorability condition, not a theorem for all squarefree `a` near `sqrt N`.

## 9. Exact rational witness beyond the Route135 Bettin–Chandee wall

Take
\[
\alpha=1/2,
\quad \beta=11/20=0.55,
\quad \epsilon=1/1000,
\quad \rho=17/40=0.425.
\]
Then `gamma=9/20=0.45` and
\[
12\alpha-5\rho=31/8=3.875<3.99=4-10\epsilon,
\]
\[
\rho+2\alpha-1+\epsilon=213/500=0.426<0.45=\gamma,
\]
\[
\gamma=0.45<287/500=0.574=1-\rho-\epsilon.
\]
Also
\[
11/20>10/19.
\]
Hence there is an exact fixed-margin Maynard factorable discrepancy cell strictly beyond Route135's `beta=10/19` BC wall.

A Python exact-rational sanity checker reproduced these inequalities. This is only a parameter checker; the asymptotic theorem remains literature-dependent on Maynard Proposition 5.3.

## 10. Quantitative ledger to the Goldbach scale

For one separated component, Maynard gives
\[
O_K(x(\log x)^{-K})
\]
for arbitrary fixed `K` after choosing the proposition's saving parameter large enough. Restore:
- one net logarithmic factor from `log b log f/log(mf)`: at most `L^{O(1)}`;
- two-dimensional Mellin separation/truncation: `L^{O(1)}` total transform norm and arbitrary-log tail;
- any ordinary dyadic scale partitions needed to freeze `A,B,M,F,Q_1,Q_2`: `L^{O(1)}` total count;
- **no polynomial factor-pair count**, because Proposition 5.3 already sums the full dyadic `q_1,q_2` family.

Therefore, for every fixed `J`, choosing `K` larger than the finite bookkeeping exponent gives the reduced selected centered discrepancy bound
\[
\boxed{
\sum_{a\in\mathcal A_{\rm sel}}\mu(a)\Delta_a
\ll_J N(\log N)^{-J}.
}
\]
In particular it is `o(N/log N)`.

But the exact anatomy identity remains
\[
\boxed{
\mathcal S_{\rm sel}^{\rm red}
=\mathcal P_{\rm sel}^{\rm red}+O_J(NL^{-J}),
}
\]
with `P_sel^red` retained. No G347 argument makes that principal term small by itself.

## 11. Verdict

**CERTIFIED PARTIAL THEOREM ATTACHMENT, with epsilon-trimmed correction.**

Route138's Maynard attachment is source-legitimate for the centered discrepancy of the reduced, selected factorable modulus anatomy. At `A~sqrt N`, its open limiting beta window is exactly
\[
2/5<\beta<3/5,
\]
and the literal source-level window is
\[
2/5+3\epsilon<\beta<3/5-3\epsilon.
\]
This includes a genuine discrepancy subsector beyond the hostile-certified Route135 Bettin–Chandee wall `beta=10/19`.

What is **not** certified:
1. deletion of the selected anatomy itself, because its Maynard principal term remains;
2. deletion of nonfactorable squarefree moduli (prime/giant-prime/inconvenient anatomy);
3. a whole Route125 exterior box;
4. transfer of Route128/135 complete-box zero-mode cancellation to one selected anatomy sector.

The exact remaining theorem-facing problem is anatomy completion plus signed recombination of principal terms, not optimization of Proposition 5.3 on the already-legal factorable discrepancy class.

Goldbach remains OPEN.

## 12. Freeze and validation record

Pre-freeze `RESULT.md` SHA-256:
`511E50A109FF74919337FDCF1962298A79A63DA8932F72205FD5BFEEAA83652D`.

Validation before freeze:
- all child-created project artifacts are under `outputs/G347`;
- `git diff --check -- outputs/G347` clean;
- `git status --porcelain=v1 -- outputs/G347` reports only the owned untracked directory;
- secret scan under `outputs/G347` found no secrets;
- no Lean/lake command was run;
- no push was performed.

`RESULT.md` is frozen read-only after this TRACE update; its hash is rechecked after the attribute change before durable completion.
