# G232 TRACE — global aggregation of the Route106 centered stopping parity

Date: 2026-08-30
Durable child task: `goldbach-g232-260830`
Durable logical session: `s_28ec30befd22881af7d62c32`
Active run during research: `r_30c79774353ce034193e55ff`
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`
Write boundary: **only `outputs/G232/`**.

## 0. Task and discipline

Task G232 asks for a genuinely global treatment of the centered Route086 / Route106 term
\[
\mathfrak S(N)\sum_{x+y=N}Q_R(x)\mu(y)\mathbf 1_{y>R},
\qquad
R=\exp((\log\log(3N))^3),
\]
without paying an `R^2`-sized family factor after the unique Buchstab first crossing.  In particular, the residual sign `mu(h)` must be retained until an averaged progression/dispersion/Fourier input can see it.  One-variable Davenport by itself is not allowed to be mistaken for a fixed-`N` correlation estimate.

No Lean/lake was run.  No push was performed.

## 1. Sources read independently

### 1.1 Governing/project sources

Read in full before deriving the result:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G232.md`
- `synthesis/PARENT_ROUTE_082_subpower_rough_Mobius_Davenport_candidate.md`
- `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`
- `synthesis/PARENT_ROUTE_100_low_boundary_union_physical_parity_candidate.md`
- `synthesis/PARENT_ROUTE_102_truncated_mu_log_boundary_compression.md`
- `synthesis/PARENT_ROUTE_105_small_radical_boundary_decomposition.md`
- `synthesis/PARENT_ROUTE_106_two_toggle_cutoff_boundary.md`
- `outputs/G153/RESULT.md`, `outputs/G153/TRACE.md`
- `outputs/G219/RESULT.md`, `outputs/G219/TRACE.md`
- `outputs/G221/RESULT.md`, `outputs/G221/TRACE.md`
- `outputs/G225/RESULT.md`, `outputs/G225/TRACE.md`
- `outputs/G226/RESULT.md`, `outputs/G226/TRACE.md`

For consistency with earlier centered reductions I also read:

- `synthesis/PARENT_ROUTE_063_centered_dilation_derivative_concentration.md`
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`
- `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md`

Route064 is particularly useful as a consistency check: it already identifies a rough shifted Möbius--prime obstruction after the full off-divisor mean is restored, and proves that changing the admissible cutoff only reorganizes the parity obstruction.  G232 below refines the *stopping aggregation* and identifies a full classical BV collar that can be removed before the genuinely hard remainder.

### 1.2 Primary sources

#### Murty--Vatwani / Siebert--Wolke Möbius Bombieri--Vinogradov

Cached primary PDF:

`literature/murty_vatwani_chowla.pdf`

SHA-256:

`8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`

M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018).  Proposition 3 (citing Siebert--Wolke Corollary 1) states that for every fixed `A>0` there is `B=B(A)` such that
\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{r\pmod q}\max_{z\le x}
\left|\sum_{\substack{n\le z\\n\equiv r\pmod q}}\mu(n)\right|
\ll_A \frac{x}{(\log x)^A}.
\tag{T.1}
\]
Crucially: maximum over **all** residue classes, maximum over the endpoint, and no coprimality hypothesis on the residue.

The same paper's introduction treats the genuine two-Möbius Chowla correlation as conjectural; Theorem 1 has one unsquared Möbius factor and the remaining factors squared, so it is not a theorem for the affine `mu(a)mu(N-ba)` remainder found below.

#### Fouvry--Radziwiłł

Extracted primary TeX:

`literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex`

SHA-256:

`6206814742ED079D75742556D0A214F3E8DB97419AA813D4C0CB4E6ACB052CB7`

Title: *Level of distribution of unbalanced convolutions*, Étienne Fouvry and Maksym Radziwiłł.

Their dispersion theorem is an **outer modulus average of multiplicative-convolution AP discrepancies**.  A short sequence must satisfy a Siegel--Walfisz-type input.  The published corollary allowing level beyond `1/2` still requires the short support length to be at least
\[
\exp((\log X)^\varepsilon),
\]
which is much larger than our
\[
R=\exp((\log\log N)^3)=N^{o(1)}.
\]
Their general small-modulus error lemma gives, for a divisor-bounded SW sequence `beta` supported at length `M_0`,
\[
\mathcal E^*(\beta,M_0,Q)
\ll_B M_0^2Q(\log 2M_0)^{-B}(\log 2Q)^{k^2-1}+M_0^{7/4}Q.
\tag{T.2}
\]
This does not by itself turn powers of `log R=(loglog N)^3` into arbitrary powers of `log N`.

#### Wright

Primary TeX:

`literature/wright_2604.25177/b-c_with_fixed_R_4.tex`

SHA-256:

`C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*.

The general theorem has the same outer-modulus discrepancy architecture, with improved Kloosterman-fraction terms.  Its clean corollary again assumes a short SW sequence of length at least `exp((log X)^epsilon)`.  The general theorem contains an `E^*` input instead of magically removing the short-sequence distribution problem.  Therefore I do **not** promote Wright to a theorem for the present ultra-short `R` stopping factor.

## 2. Imported certified facts

Let
\[
L=\log N,\qquad \ell=\log\log(3N),\qquad R=e^{\ell^3}.
\]

From Route102/G225,
\[
Q_R(n)=(\mu_{>R}*\log)(n)
      =\Lambda(n)-(M_R*\Lambda)(n),
\tag{T.3}
\]
where
\[
M_R(m)=\sum_{\substack{d\mid m\\d\le R}}\mu(d).
\]

From Route082/G153, for
\[
a_R(n):=\mu(n)\mathbf 1_{P^-(n)>R},
\qquad a_R(1)=1,
\tag{T.4}
\]
and every fixed `eta>0`, every macroscopic `X` with `N^eta<=X<=N`, and every fixed `A>0`,
\[
\sup_{\theta\in\mathbb R}
\left|\sum_{n\le X}a_R(n)e(n\theta)\right|
\ll_{A,\eta} XL^{-A}.
\tag{T.5}
\]
This uses the exact smooth-divisor identity `a_R=h_R*mu` and Davenport, with no raw count of the `R`-rough family.

From Route100/G219 and (T.1), weighted fixed-residue sums of `mu` may be summed over every modulus up to the classical Möbius-BV level.  Route100 only needed `a<=R` because that was its low-boundary packet; the theorem itself is not restricted to `R`.

## 3. First hostile correction: G221's `p_j>R => j=1` statement is false

For squarefree `y>R`, write its distinct prime factors increasingly and let `j` be the unique minimal index with
\[
c_*=p_1\cdots p_j>R,
\qquad c_*/p_j\le R.
\tag{T.6}
\]
Route106's stopping identity
\[
\mu(y)=(-1)^j\mu(h),\qquad h=y/c_*,\qquad P^-(h)>p_j
\tag{T.7}
\]
is correct.

However G221 then says: if `p_j>R`, necessarily `j=1` and `y` is `R`-rough.  This is false.

Counterexample:
\[
R=10,\qquad y=22=2\cdot 11.
\]
Then the first crossing is
\[
c_*=22,\qquad p_j=11>R,\qquad j=2,
\]
although `y` is not `R`-rough.

The correct invariant is the **small-prime radical**
\[
s_R(y):=\prod_{\substack{p\mid y\\p\le R}}p.
\tag{T.8}
\]
For squarefree `y>R`:

- `p_j<=R` iff `s_R(y)>R`; then `c_*<=R^2`.
- `p_j>R` iff `s_R(y)<=R`; then the prefix before `p_j` is exactly `s_R(y)`.
- `j=1` iff `s_R(y)=1`, i.e. iff `y` is genuinely `R`-rough.

Proof of the middle statement: if `p_j>R` and any earlier prime were also `>R`, then `c_*/p_j>R`, contradiction.  Hence all earlier primes are `<=R`, their product is `s_R(y)`, and it is `<=R`.  Conversely, if `s_R(y)<=R`, multiplying all small primes by the first prime `>R` gives the first crossing.

This correction matters: the “giant-prime crossing” is not just the pure rough branch; it includes a mixed low-radical collar `1<s_R(y)<=R`.

## 4. Exact global stopping identity — no `R^2` family factor

Define
\[
\mathcal C_R
:=\{c>R:\ c\text{ squarefree},\ c/P^+(c)\le R\}.
\tag{T.9}
\]
Then for every integer `y>=1`,
\[
\boxed{
\mu(y)\mathbf 1_{y>R}
=
\sum_{\substack{c\mid y\\c\in\mathcal C_R\\P^-(y/c)>P^+(c)}}
\mu(c)\mu(y/c).
}
\tag{T.10}
\]

For squarefree `y>R`, exactly one term survives: the unique first prefix crossing (T.6).  Conversely, any surviving `c` must contain an initial segment of the ordered prime factors of `y`, and `c/P^+(c)<=R<c`, so it is that unique first crossing.  If `y` is not squarefree, a nonzero right-hand term would force both factors squarefree and disjoint in prime support because `P^-(y/c)>P^+(c)`, hence would force `y` squarefree; therefore both sides vanish.

Writing `c=pd` with `p=P^+(c)` gives the exact parameterization
\[
d\le R,\qquad p>P^+(d),\qquad p>R/d,
\tag{T.11}
\]
but (T.10) is the useful form: the family is disjoint before any absolute value.

## 5. New crossing-radical convolution identity

Let
\[
\mu_{\le R}(d):=\mu(d)\mathbf 1_{d\le R},
\qquad
g_R:=\mu_{\le R}*a_R.
\tag{T.12}
\]
Then exactly, coefficient by coefficient,
\[
\boxed{
g_R(n)=\mu(n)\mathbf 1_{s_R(n)\le R}.}
\tag{T.13}
\]
Define also
\[
b_R(n):=\mu(n)-g_R(n)
       =\mu(n)\mathbf 1_{s_R(n)>R}.
\tag{T.14}
\]
Thus Route106's two stopping anatomies aggregate globally as

- `g_R`: first crossing occurs at a prime `>R` (including `s_R>1`, not only the pure rough case);
- `b_R`: first crossing occurs at a prime `<=R`, hence the first-crossing radical is `<=R^2`.

### Proof of (T.13)

Expand
\[
g_R(n)=\sum_{\substack{d\mid n\\d\le R}}
\mu(d)a_R(n/d).
\]
A nonzero term forces `n/d` to be squarefree and `R`-rough.  If any prime `<=R` divides `n` to exponent at least two, `d` would have to contain that prime to exponent at least two, impossible because `mu(d)!=0`; if a prime `>R` occurs twice, it remains squared in `n/d`.  Hence `n` must be squarefree.  For squarefree `n`, `n/d` is `R`-rough exactly when `d` contains *all* prime factors of `n` up to `R`.  Since `d<=R`, it cannot contain a prime `>R`.  Hence the only possible `d` is
\[
d=s_R(n),
\]
and it is admissible iff `s_R(n)<=R`.  The surviving coefficient is `mu(s_R(n))mu(n/s_R(n))=mu(n)`.

This is the clean global replacement for summing over individual stopping data.

## 6. Global Fourier aggregation: both stopping branches retain arbitrary-log cancellation

From (T.12), for `X` macroscopic,
\[
\sum_{n\le X}g_R(n)e(n\theta)
=
\sum_{d\le R}\mu(d)
\sum_{h\le X/d}a_R(h)e(dh\theta).
\tag{T.15}
\]
Because `R=N^{o(1)}`, if `X>=N^eta`, then `X/d>=N^{eta/2}` for all `d<=R` and large `N`.  Apply (T.5) with spare logarithms:
\[
\left|\sum_{h\le X/d}a_R(h)e(dh\theta)\right|
\ll_B \frac Xd L^{-B}.
\]
Therefore
\[
\sup_\theta\left|\sum_{n\le X}g_R(n)e(n\theta)\right|
\ll_B XL^{-B}\sum_{d\le R}\frac1d
\ll_B XL^{-B}\log R.
\tag{T.16}
\]
Since `log R=ell^3`, choosing one spare power of `L` gives
\[
\boxed{
\sup_\theta\left|\sum_{n\le X}g_R(n)e(n\theta)\right|
\ll_A XL^{-A}.
}
\tag{T.17}
\]
Ordinary Davenport gives the same for `mu`, hence from `b_R=mu-g_R`,
\[
\boxed{
\sup_\theta\left|\sum_{n\le X}b_R(n)e(n\theta)\right|
\ll_A XL^{-A}.
}
\tag{T.18}
\]

**Aggregation loss ledger:** the unique stopping family costs only the harmonic factor `sum_{d<=R}1/d=O(log R)=O(ell^3)`, not `R`, `R^2`, or `exp(O(ell^3))`.

This solves the stopping aggregation problem at the one-variable Fourier level.  It does **not** yet solve the fixed-`N` reflected correlation; the usual `L^infty/L^1` or Parseval/Cauchy step loses a square-root-scale amount, exactly as G153 warned.

## 7. Subpower Möbius-BV aggregation for the stopped branches

The same global convolution structure upgrades the Route082 input from Fourier cancellation to a genuinely averaged progression statement for all fixed subpower modulus powers.

For an arithmetic function `f`, write
\[
\mathcal B_f(X,Q)
:=
\sum_{q\le Q}\max_{r\pmod q}\max_{Y\le X}
\left|\sum_{\substack{n\le Y\\n\equiv r\pmod q}}f(n)\right|.
\tag{T.19}
\]

### Lemma

For every fixed `C>0`, `A>0`, and macroscopic `X` (`N^eta<=X<=N`),
\[
\boxed{
\mathcal B_{a_R}(X,R^C)
+
\mathcal B_{g_R}(X,R^C)
+
\mathcal B_{b_R}(X,R^C)
\ll_{A,C,\eta} XL^{-A}.
}
\tag{T.20}
\]

### Proof for `a_R`

Use the exact Euler-product convolution
\[
a_R=h_R*\mu,
\qquad
h_R(s)=\mathbf 1_{P^+(s)\le R}.
\tag{T.21}
\]
Expand a progression sum over `s`.  For fixed `s,q`, let `g=(s,q)`.  If `g` does not divide the residue there is no contribution; otherwise division by `g` turns the inner Möbius sum into one residue class modulo
\[
q'=q/g.
\]
For a fixed `q'`, there are at most `tau(s)` possible original `q`, because `g|s`.

Split `s<=D:=X^{1/4}` and `s>D`.

For `s<=D`, the ambient Möbius length is `X/s>=X^{3/4}`.  Since
\[
R^C=\exp(C\ell^3)
\ll (X/s)^{1/2}(\log(X/s))^{-B}
\]
for every fixed `B`, Murty--Vatwani Proposition 3 applies.  With spare logarithms,
\[
\sum_{s\le D}\tau(s)\frac Xs L^{-B}
\ll XL^{-B}(\log D)^2
\ll XL^{-A}.
\tag{T.22}
\]

For the smooth tail, choose
\[
\delta=\frac1{2\log R}.
\]
Rankin gives
\[
\sum_{\substack{s>D\\P^+(s)\le R}}\frac1s
\le
D^{-\delta}
\prod_{p\le R}(1-p^{-1+\delta})^{-1}
\le
\exp\!\left(-c\frac{\log X}{\log R}+O(\log R)\right).
\tag{T.23}
\]
Even after summing trivially over all `q<=R^C`, this is smaller than `L^{-A}` for every fixed `A`, because `log R=ell^3=o(log X/ell^3)`.  Hence
\[
\mathcal B_{a_R}(X,R^C)\ll_A XL^{-A}.
\tag{T.24}
\]

### From `a_R` to `g_R` and `b_R`

From `g_R=mu_{<=R}*a_R`, repeat the same gcd/modulus reduction for `d<=R`.  The additional loss is at most
\[
\sum_{d\le R}\frac{\tau(d)}d\ll (\log R)^2=O(\ell^6),
\tag{T.25}
\]
which is absorbed by spare logarithms.  Thus `B_{g_R}<<XL^-A`.

Finally `b_R=mu-g_R`; Murty--Vatwani applies directly to `mu` throughout `q<=R^C`, so `B_{b_R}<<XL^-A` as well.

This is the requested **Möbius-BV aggregation of the entire subpower stopping branch** without summing `R^2` stopping data individually.  What it controls is a progression discrepancy.  It still does not license inserting a second reflected Möbius coefficient before taking the modulus average.

## 8. Strongest genuine fixed-`N` saving: remove the whole classical BV collar in the original `Q_R` divisor

Now return to the actual centered Route102 term without the harmless prefactor `mathfrak S(N)`:
\[
E_R(N)
:=
\sum_{\substack{x+y=N\\y>R}}Q_R(x)\mu(y).
\tag{T.26}
\]
Expanding `Q_R=mu_{>R}*log` **before** any stopping partition gives the exact global formula
\[
\boxed{
E_R(N)
=
\sum_{a>R}\mu(a)
\sum_{\substack{b\ge1\\ab<N-R}}
(\log b)\,\mu(N-ab).
}
\tag{T.27}
\]
No `c_*` family remains.

Fix a desired final `A`.  Let `B=B(A+10)` be supplied by Murty--Vatwani Proposition 3 and put
\[
Q_{\rm BV}:=\frac{N^{1/2}}{L^B}.
\tag{T.28}
\]
For fixed `a`, define
\[
B_a(t):=
\sum_{\substack{n\le t\\n\equiv N\pmod a}}\mu(n).
\tag{T.29}
\]
The substitution `n=N-ab` turns the inner sum into a weighted sum over the interval `R<n<=N-a` in this fixed residue class, with weight
\[
w_a(n)=\log\frac{N-n}{a}.
\]
Its endpoint size and total variation are both `O(L)`.  Abel summation therefore gives
\[
\left|
\sum_{\substack{b\ge1\\ab<N-R}}
(\log b)\mu(N-ab)
\right|
\ll L\max_{t\le N}|B_a(t)|.
\tag{T.30}
\]
Summing (T.30) over `R<a<=Q_BV` and applying (T.1),
\[
\boxed{
\sum_{R<a\le Q_{\rm BV}}\mu(a)
\sum_{ab<N-R}(\log b)\mu(N-ab)
=O_A(NL^{-A}).
}
\tag{T.31}
\]
The outer `mu(a)` is harmless here because the Möbius-BV theorem is applied **after** fixing `a` and before any second oscillating coefficient is introduced into the progression sum.

Route100 only used the same mechanism for `a<=R` because of its geometric low-boundary packet.  Formula (T.31) shows that the centered Route102 convolution itself permits the mechanism all the way to the full square-root Möbius-BV level.

Since Route100 records
\[
\mathfrak S(N)\ll\log\log(3N),
\]
one spare logarithm absorbs the singular-series prefactor.  Therefore the entire centered sector (T.31), with the Route086 prefactor, is genuinely arbitrary-log negligible at fixed `N`.

This is stronger than a one-variable Fourier observation: it directly estimates a sector of the reflected fixed-`N` correlation.

## 9. Exact residual obstruction after the BV collar

For `a>Q_BV`, (T.27) implies
\[
b<\frac{N}{Q_{\rm BV}}=N^{1/2}L^B.
\]
Hence the remaining term is exactly
\[
\boxed{
E_R^{>Q_{\rm BV}}(N)
=
\sum_{2\le b\le N^{1/2}L^B}
(\log b)
\sum_{\substack{Q_{\rm BV}<a<(N-R)/b}}
\mu(a)\mu(N-ba).
}
\tag{T.32}
\]
(`b=1` has zero logarithmic weight.)

This is the clean obstruction exposed by G232.  It is a **pointwise-in-`N` affine two-Möbius correlation**, with one linear form `a` and the reflected form `N-ba`, summed over `b` up to the reciprocal square-root range.  Murty--Vatwani Proposition 3 no longer applies because the progression sum now carries the extra coefficient `mu(a)`.  Their Theorem 1 is not a two-unsquared-Möbius theorem either.

If one inserts the exact stopping aggregation
\[
\mu(N-ba)=g_R(N-ba)+b_R(N-ba),
\tag{T.33}
\]
then both branches separately have the strong Fourier and subpower-BV properties (T.17)--(T.20), but the factor `mu(a)` remains.  Taking Cauchy/Parseval or a Fourier `L^infty/L^1` bound at this point reintroduces a square-root-scale loss, exactly the kind of premature absolute value prohibited by the task.

Thus the family-count obstruction has been removed; the remaining obstruction is genuinely a **two-sequence signed correlation**.

A concrete next theorem target is, for the `B` arising from (T.1),
\[
\boxed{
\sum_{2\le b\le N^{1/2}L^B}(\log b)
\sum_{Q_{\rm BV}<a<(N-R)/b}
\mu(a)\mu(N-ba)
=o(N/L),
}
\tag{T.34}
\]
with an arbitrary-log bound preferable.  A stopping-sensitive version would prove (T.34) separately after replacing the second `mu` by `g_R` and by `b_R`, while preserving the sign of the first `mu(a)` until the final dispersion step.

## 10. Why current Wright / Fouvry--Radziwiłł does not yet close (T.32)

There are three distinct interface failures.

1. **Wrong object.**  Their theorems estimate an outer average over AP moduli of a multiplicative convolution.  (T.32) is a fixed additive relation with two Möbius coefficients and a growing reflected target `N`.

2. **Ultra-short factor.**  The clean unbalanced-convolution corollaries require a short SW factor of length at least `exp((log X)^epsilon)`, whereas our natural stopping factor is at most `R=exp(ell^3)`.  The general theorem retains an `E^*` term; the published generic bound (T.2) does not automatically turn `log R` savings into arbitrary powers of `log N`.

3. **Pure rough `d=1` subbranch.**  In `g_R=mu_{<=R}*a_R`, the term `d=1` is the original `R`-rough Möbius sequence.  It contains no nontrivial short convolution factor to hand to an unbalanced dispersion theorem.  Any argument that only handles `d>1` leaves this genuine branch untouched.

Therefore the cited dispersion papers are valuable theorem-interface guides but do not certify (T.34).

## 11. Loss ledger / hostile audit checklist

- Naive number of first-crossing data `c_*<=R^2`: **never paid**.
- Global stopping identity: exact, disjoint.
- Fourier aggregation loss: `sum_{d<=R}1/d=O(log R)=O(ell^3)`.
- Subpower-BV aggregation loss: `sum_{d<=R}tau(d)/d=O(log^2 R)=O(ell^6)`.
- Smooth-divisor tail: `exp(-c log X/log R+O(log R))`, stronger than every negative power of `L`.
- Abel summation in the fixed-`N` BV collar: one factor `O(L)`.
- Singular series: `O(ell)`, absorbed by a spare `L` power.
- No Cauchy applied to `M_R`, `g_R`, `b_R`, or the stopping family before the signed correlation is identified.
- No claim that one-variable Davenport alone controls the reflected correlation.
- No claim that Wright/FR applies below its stated short-sequence interface.

## 12. Independent finite checker

Preserved under the task output directory:

`outputs/G232/independent_stopping_check.py`

SHA-256:

`02afc6a5784d80a9481ff4b24d0d6ea20218be8c33c5c51f956cb8f7403bbfba`

It uses no external packages and checks finite instances of:

- the exact convolution identity (T.13),
- the exact unique-stopping identity (T.10),
- the counterexample `R=10,y=22` to G221's `p_j>R=>j=1` claim.

Run result:

```text
G232 finite exact stopping checks: PASS
Counterexample: R=10, y=22 has c*=22, p_j=11>R, j=2.
```

The checker is only a sanity check; the identities above are proved algebraically and are not inferred from finite data.

## 13. Research classification

- Route106 unique first crossing: **exact and retained**.
- G221 claim `p_j>R => j=1`: **refuted; corrected by the small-radical criterion (T.8)**.
- Exact global stopping divisor identity (T.10): **proved**.
- Exact radical convolution `g_R=mu*1_{s_R<=R}` (T.13): **proved**.
- Global arbitrary-log Fourier cancellation for `g_R,b_R`: **proved from G153/Route082 with only harmonic subpower loss**.
- Subpower Möbius-BV for `a_R,g_R,b_R` through every `R^C`: **proved from Murty--Vatwani Prop. 3 plus exact smooth-divisor convolution and Rankin tail**.
- Fixed-`N` centered original-divisor collar `R<a<=sqrt(N)/L^B`: **proved arbitrary-log negligible by Abel + Möbius-BV**.
- Remaining `a>sqrt(N)/L^B` sector: **reduced exactly to the affine two-Möbius form (T.32); not controlled by cited current machinery**.
- Goldbach conjecture: **open**.

## Bottom line

G232 removes the *aggregation* obstruction.  The Route106 first-crossing family can be collapsed exactly by the small-prime radical into two global sequences `g_R` and `b_R`; both preserve arbitrary-log Fourier cancellation and Möbius-BV on every fixed subpower modulus range, with only poly-`ell` losses.  More importantly, abandoning the individual stopping data and returning to the exact Route102 divisor coordinate lets Möbius-BV kill the entire fixed-`N` collar from `R` all the way to `sqrt(N)/log^B N`.

What survives is not an uncontrolled `R^2` family but the precise pointwise affine two-Möbius correlation (T.32).  Any next theorem should attack that signed object (or its `g_R/b_R` branchwise version) without an early Cauchy/absolute value.  This is a genuine narrowing of the analytic frontier, not a proof of Goldbach.
