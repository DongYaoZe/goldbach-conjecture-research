# G288 — Primary-source mining for exact `mu(m) Lambda(a-bm)` estimates

Date: 2026-08-30
Role: research / independent primary-source audit

## Verdict

**Negative certificate / theorem near-miss, with one small positive cleanup.**

I found no unconditional published primary theorem that gives, for every fixed even target `N`, the cancellation required for
\[
S_q(N):=\sum_{m<N/q}\mu(m)\Lambda(N-qm)
\]
at the scale needed by Route118, either for the isolated atom `q=1` or uniformly over the selector range
\[
q=1\quad\hbox{or}\quad R<q\le Q_A,
\qquad
R=\exp((\log\log(3N))^3),
\qquad
Q_A=\exp(O_A((\log\log N)^4))=N^{o(1)}.
\]
The closest *structurally exact* source is Huang--Li's Möbius-twisted Elliott--Halberstam condition, which is explicitly a **conjectural hypothesis** for the reflected fixed-`N` sequence `Lambda(n) mu(N-n)`. The strongest unconditional shifted-prime Möbius results instead average the additive shift; dispersion theorems of Fouvry--Radziwiłł and Wright average a modulus for a multiplicative convolution; Fouvry--Iwaniec obtain parity-breaking only because an independent geometric variable remains to average. None can be specialized to every fixed Goldbach target.

A useful positive cleanup is that direct prime-form nonprimitive residue classes are degenerate: if `(N,q)>1` and `p equiv N (mod q)`, then the prime `p` divides `(N,q)`. Their entire selector contribution for `q<=Q_A` is `N^{o(1)}=o(N/log N)`. Thus primitive/nonprimitive residue restrictions are not the central obstruction in the *direct* `S_q` form; the fixed-target Möbius--prime correlation is.

**Goldbach: OPEN.**

## Averaging source

There is **no averaging source that preserves the required every-fixed-`N` statement** in the audited unconditional literature.

The available averaging variables are instead:

1. **shift `h`** in Lichtman and Lichtman--Teräväinen;
2. **modulus `q`** (and factorization variables) in Fouvry--Radziwiłł and Wright;
3. an **independent geometric variable** in Fouvry--Iwaniec's Gaussian-prime theorem;
4. a **logarithmic common variable `n`** in Tao's two-point Chowla theorem, with all affine coefficients fixed independently of the scale;
5. a conjectural **modulus average for the already fixed reflected target `N`** in Huang--Li and Murty--Vatwani type twisted Elliott--Halberstam hypotheses.

Fixing `N` removes exactly the average that would be needed to turn items 1--4 into the Route118/121 theorem.

## Fixed-N audit and literal target substitution

Put `L=log N` and
\[
X_q=N/q.
\]
Route118 gives
\[
\mathcal P_R(N)=\sum_{q<N}c_R(q)S_q(N),
\qquad
\sum_q\frac{|c_R(q)|}{q}\ll (\log R)^2,
\]
and after the high-`q` tail only `q=1` and `R<q<=Q_A=N^{o(1)}` matter. Hence `X_q=N^{1-o(1)}` throughout the nontrivial selector band.

A clean sufficient pointwise theorem would be: for some fixed `eta>0`, uniformly for every sufficiently large even `N` and every selector-supported `q<=Q_A`,
\[
|S_q(N)|\ll \frac{N}{qL^{1+\eta}}.
\tag{G288.1}
\]
Then
\[
\sum_{q\le Q_A}|c_R(q)S_q(N)|
\ll \frac{N}{L^{1+\eta}}
      \sum_q\frac{|c_R(q)|}{q}
\ll \frac{N(\log R)^2}{L^{1+\eta}}
=o(N/L),
\]
since `(log R)^2=(loglog N)^6=o(L^eta)`.

But (G288.1) contains the atom
\[
S_1(N)=\sum_{m<N}\mu(m)\Lambda(N-m)
      =\sum_{p<N}(\log p)\mu(N-p)+O(N^{1/2}\log N),
\tag{G288.2}
\]
which is precisely the fixed reflected Möbius--prime correlation isolated by Routes116/121. No audited unconditional theorem provides even the required uniform every-`N` cancellation here, let alone the spare full power of `log N` required by the present route.

Equivalently, in prime coordinates
\[
S_q(N)=\sum_{\substack{p<N\\p\equiv N\pmod q}}
 (\log p)\mu((N-p)/q)
 +O(N^{1/2}\log N),
\tag{G288.3}
\]
where the displayed error is only the harmless prime-power replacement if one begins with `Lambda`; it is not the hard term.

### Nonprimitive classes are a removable side issue

Let `g=(N,q)>1`. If a prime `p` satisfies `p equiv N (mod q)`, then `g|p`; hence `p` is one of the prime divisors of `g`. Therefore
\[
|S_q(N)|\ll \omega(g)L+O(N^{1/2}L\,1_{\text{prime powers, if separated}})
\]
in the direct prime sum, and without separating prime powers the same degeneracy applies to prime support while proper prime powers are already negligible in the parent reduction. For the prime contribution alone,
\[
\sum_{\substack{q\le Q_A\\(q,N)>1}}|c_R(q)|\,\omega((N,q))L
\ll Q_A(\log R)^2 L\log Q_A=N^{o(1)}=o(N/L),
\tag{G288.4}
\]
using `sum |c_R(q)| <= Q_A sum |c_R(q)|/q`. Thus a theorem stated only for reduced prime residue classes can, at the direct-prime level, be supplemented by this trivial cleanup. It does **not** cure the fixed-`N` correlation for primitive `q`, especially `q=1`.

## Quantitative ledger

| quantity | current size / requirement | consequence |
|---|---:|---|
| `R` | `exp((loglog(3N))^3)` | `N^{o(1)}` |
| selector cutoff `Q_A` | `exp(O_A((loglog N)^4))` | `N^{o(1)}` |
| inner length `X_q` | `N/q` | `N^{1-o(1)}` for all retained `q` |
| reciprocal coefficient mass | `sum |c_R(q)|/q << (log R)^2=(loglog N)^6` | a fixed spare power of `log N` absorbs it |
| target for total selector face | `o(N/L)` | positivity-scale requirement inherited from parent |
| sufficient pointwise target | `S_q(N) << (N/q)L^{-1-eta}` | would close after coefficient aggregation |
| isolated atom | `S_1(N)=sum mu(m)Lambda(N-m)` | no unconditional every-`N` theorem found |
| Lichtman average shift saving | roughly `L^{-1/3+delta}` after restoring a `Lambda` weight | wrong averaging variable **and** too weak for `N/L` |
| Lichtman--Teräväinen average shift saving | `loglog H/log H` | wrong averaging variable; for polylog `H` far weaker than `1/L` |
| Fouvry--Iwaniec | arbitrary log saving in a two-dimensional norm average | fixed fiber `N` removes the geometric average |
| Fouvry--Radziwiłł / Wright | arbitrary log saving after modulus average for multiplicative convolution | equation and averaging variable are wrong |
| Huang--Li reflected twisted EH | arbitrary log saving in modulus average, fixed `N` | **conditional hypothesis**, not an unconditional theorem |

## Primary-source ledger and theorem audits

### 1. Jared Duker Lichtman, *Averages of the Möbius Function on Shifted Primes*

Primary source: *Quarterly Journal of Mathematics* 73 (2022), 729--757, Theorem 1.1, p. 729; DOI `10.1093/qmath/haab054` (preprint arXiv:2009.08969).

**Exact interface.** If `H<X` and `log H/log_2 X -> infinity`,
\[
\sum_{h\le H}\left|\sum_{p\le X}\mu(p+h)\right|=o(H\pi(X)).
\]
For `H=X^theta`, fixed `0<theta<1`, and every fixed `delta>0`, the paper gives the quantitative bound
\[
\ll_{\theta,\delta}\frac{H\pi(X)}{(\log X)^{1/3-\delta}}.
\]
The introduction explicitly describes the corresponding statement for one fixed shift `h` as conjectural.

**Fixed/averaged target.** The theorem averages `h`; one cannot choose an arbitrary fixed `h=N` from the `L^1` average. It also has the common-slope geometry `mu(p+h)`, not the reflected complement `mu(N-p)` or quotient `mu((N-p)/q)`.

**`b`/modulus uniformity.** No dilation `b` and no AP modulus are part of Theorem 1.1. The shift family is additive with coefficient `+1`.

**Primitive/nonprimitive residues.** Not applicable: this theorem is not an AP statement.

**Intervals/weights.** Sharp cutoff `p<=X`; unweighted prime sum. Partial summation can insert a `log p` at a cost on the natural `X` scale but does not repair the missing fixed shift.

**Level / literal substitution.** Taking `X~N`, the theorem controls an average over many `h`, not `h=N` and not the reflected `S_1(N)`. Even ignoring that fatal geometry issue, the quantitative `1/3-delta` logarithmic saving would yield a `Lambda`-weighted average scale roughly `N/L^{1/3-delta}`, much larger than `N/L`.

**Verdict.** Strong unconditional shifted-prime Möbius theorem, but a double near-miss: wrong averaging and insufficient log saving for this route.

### 2. Jared Duker Lichtman and Joni Teräväinen, *On the Hardy--Littlewood--Chowla conjecture on average*

Primary source: *Forum of Mathematics, Sigma* 10 (2022), e57, Theorem 1.2 p. 2 and Corollary 1.4 p. 3.

**Exact interface.** For fixed `epsilon>0`, fixed integers `k,l>=1`, fixed distinct shifts other than the one being averaged, and
\[
(\log X)^{l+\epsilon}\le H\le \exp((\log X)^a),
\]
Theorem 1.2(i) gives an `h_1`-average bound of shape
\[
\sum_{h_1\le H}
\left|\sum_{n\le X}
 \prod_{j=1}^k\mu(n+h_j)
 \prod_{i=1}^l\Lambda(n+a_i)
\right|
\ll HX\frac{\log\log H}{\log H}.
\]
Part (ii) gives an exceptional-set result when `H` is a power of `log X`; Corollary 1.4 specializes this to shifted primes for all but `o(H)` shifts.

**Fixed/averaged target.** The essential average is `h_1`; an exceptional fixed `N` is permitted. All forms are common additive translates of one averaged `n`.

**`b`/modulus uniformity.** No variable dilation `b=q`; fixed additive shifts only.

**Primitive/nonprimitive.** Not an AP theorem.

**Intervals/weights.** `n<=X`; bounded products of Möbius factors and von Mangoldt factors as displayed. Fixed shifts do not grow like the target `N` in the required reflected fashion.

**Level / literal substitution.** With `X~N` and a polylogarithmic shift window, `loglog H/log H` is only a log-log-scale saving. It neither selects an arbitrary fixed `N` nor reaches `1/log N`.

**Verdict.** Unconditional average-shift near-miss, not a fixed-target theorem.

### 3. Ram Murty and Akshaa Vatwani, *Twin primes and the parity problem*

Primary source: *Journal of Number Theory* 180 (2017), 643--659; fixed-shift discussion and Theorem 1.1 on p. 646.

**Exact interface.** The paper treats
\[
\sum_{n\le x}\Lambda(n)\mu(n+h)=o(x)
\]
for fixed nonzero even `h` as a parity-breaking conjectural correlation, and defines a shifted Möbius Elliott--Halberstam hypothesis `EH_{mu_h}(x^eta)` with a modulus average, endpoint maximum, and maximum over **reduced** residue classes. Theorem 1.1 derives twin-prime consequences from ordinary EH at level `theta` together with the twisted hypothesis at complementary level `1-theta` (with the stated logarithmic enlargement on the ordinary-EH side).

**Fixed/averaged target.** `h` is fixed, which is closer than Lichtman's theorem, but the needed distribution is assumed, not proved.

**`b`/modulus uniformity.** The conjecture averages moduli up to a power level. It concerns the same-slope product `Lambda(n)mu(n+h)`, not `Lambda(N-qm)mu(m)`.

**Primitive/nonprimitive.** The modulus maximum is over `(a,q)=1`.

**Intervals/weights.** Maximal endpoint `y<=x`; von Mangoldt times shifted Möbius.

**Literal substitution.** Setting `h=N` is illegal because the hypothesis is formulated for a fixed shift in the asymptotic parameter, and even doing so would leave the wrong sign/slope geometry. More importantly, the central estimate is conjectural.

**Verdict.** Precise parity-barrier diagnostic, not usable as an unconditional input.

### 4. Jing-Jing Huang and Huixi Li, *On a Variant of the Elliott--Halberstam Conjecture and the Goldbach Conjecture*

Primary source: arXiv:2005.03811 (2020), pp. 2--3, definition of `EH_mu` and Theorem 1; author-hosted PDF also inspected.

**Exact interface.** For a fixed even target `N`, their twisted hypothesis `EH_mu(N^theta)` asserts, for every `A>0`, a bound of the form
\[
\sum_{q\le N^\theta}\max_{y\le N}\max_{(a,q)=1}
\left|
\sum_{\substack{n\le y\\n\equiv a\pmod q}}
 \Lambda(n)\mu(N-n)
-\frac1{\phi(q)}\sum_{n\le y}\Lambda(n)\mu(N-n)
\right|
\ll_A \frac{N}{L^A}.
\]
Theorem 1 assumes ordinary `EH(N^theta L^{2A+8})` and `EH_mu(N^{1-theta})` and obtains a Goldbach lower bound; Corollary 2 states the corresponding sufficiently-large-even Goldbach consequence. The theorem also records the equivalence between the expected weighted Goldbach asymptotic and cancellation of the global reflected correlation `sum_{n<N} Lambda(n)mu(N-n)=o(N)`.

**Fixed/averaged target.** This is the closest geometry found: `N` stays fixed and the modulus is averaged. But `EH_mu` is explicitly a **conjecture/hypothesis**.

**`b`/modulus uniformity.** Power-sized modulus average, much broader than Route118's `Q_A=N^{o(1)}`. However its discrepancy subtracts the global mean. At `q=1` that discrepancy is identically zero, so the hypothesis itself supplies no bound on the isolated mean `S_1(N)`.

**Primitive/nonprimitive.** Reduced residue classes only. For the direct selector prime sum, nonprimitive classes can be peeled by (G288.4), so this is secondary.

**Intervals/weights.** Maximal endpoints `y<=N`, exact `Lambda(n)mu(N-n)` weight.

**Literal substitution.** Route121's `q=1` atom is exactly the global reflected mean that survives outside the discrepancy. Thus even this structurally exact conjectural distribution package does not magically estimate the isolated atom without additional input; its Goldbach theorem uses the full sieve argument and the global correlation equivalence.

**Verdict.** Closest exact fixed-`N` theorem *interface*, but conditional and therefore a no-go as an imported proof.

### 5. Étienne Fouvry and Henryk Iwaniec, *Gaussian primes*

Primary source: *Acta Arithmetica* 79 (1997), 249--287, Theorem 1 p. 250.

**Exact interface.** For arbitrary coefficients `|lambda_l|<=1`,
\[
\sum_{l^2+m^2\le x}\lambda_l\Lambda(l^2+m^2)
=
\sum_{l^2+m^2\le x}\lambda_l\psi(l)
+O_A(x(\log x)^{-A}),
\]
with the explicit local factor `psi(l)` in the paper. In particular, choosing prime-detecting coefficients in `l` yields a prime--prime asymptotic with arbitrary logarithmic error saving. The paper notes fixed primitive congruence-class variants in the relevant development, with constants depending on a fixed modulus.

**Averaging source.** The essential source of cancellation is the two-dimensional `l,m` norm-form average; `lambda_l` can be arbitrary because the independent `m` variable remains long.

**`b`/modulus uniformity.** No growing `b=q` in a linear reflected form. Fixed congruence variants do not give the uniformity for growing `q<=Q_A` required here.

**Primitive/nonprimitive.** Congruence variants are primitive/fixed; the main Theorem 1 is not itself an AP theorem.

**Intervals/weights.** Disk/norm region `l^2+m^2<=x`; arbitrary bounded one-coordinate coefficients.

**Literal substitution.** Replacing the norm constraint by the fiber `l^2+m^2=N`, or trying to identify one variable with the fixed target in `N-qm`, destroys the independent geometric average. No theorem statement is uniform over such fixed fibers.

**Verdict.** Genuine parity-breaking model theorem, but its successful averaging geometry is absent from the fixed Goldbach hyperplane.

### 6. Étienne Fouvry and Maksym Radziwiłł, *Level of distribution of unbalanced convolutions*

Primary source: *Annales scientifiques de l'École Normale Supérieure* 55 (2022), 537--568, DOI `10.24033/asens.2501`; Corollary 1.1, pp. 539--540 (arXiv:1811.08672).

**Exact interface.** Let `alpha_m`, `beta_n` be divisor-bounded on dyadic intervals `m~M`, `n~N_0`, with `beta` satisfying the stated Siegel--Walfisz condition and `MN_0/2<=x<=4MN_0`. Corollary 1.1 gives, for every `A`,
\[
\sum_{Q\le r\le2Q\atop(r,a)=1}
\left|
\sum_{x<mn\le2x\atop mn\equiv a\,(r)}\alpha_m\beta_n
-\frac1{\phi(r)}
\sum_{x<mn\le2x\atop(mn,r)=1}\alpha_m\beta_n
\right|
\ll_A x(\log x)^{-A},
\]
under one of three explicit ranges. In case (i), for example,
\[
\exp((\log x)^\epsilon)\le N_0
\le Q^{-11/12}x^{17/36-\epsilon};
\]
cases (ii),(iii) permit `Q<=x^{53/105-epsilon}` with the paper's corresponding upper bounds on `N_0`.

**Averaging source.** The theorem averages the AP modulus `r` and exploits a **multiplicative convolution** `mn`.

**Fixed target.** The residue `a` is fixed (subject to a size condition), but the arithmetic object is `mn equiv a (mod r)`, not the additive equation `p+qm=N`. There is no fixed-target complement factor `mu(N-p)`.

**Primitive/nonprimitive.** `(r,a)=1`; the Siegel--Walfisz definition also uses reduced residues.

**Weights.** Divisor-bounded `alpha,beta`, one sequence Siegel--Walfisz; dyadic multiplicative convolution.

**Literal substitution.** Setting `x~N` and trying to identify selector `q` with `r` leaves the inner equation multiplicative and does not produce `Lambda(N-qm)`. Identifying `a=N` also forces `(r,N)=1` and still leaves the wrong product geometry. The favorable `Q>x^{1/2}` range is therefore irrelevant to the isolated `q=1` Goldbach atom.

**Verdict.** Powerful arbitrary-log dispersion theorem, but wrong convolution and wrong averaging variable.

### 7. Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*

Primary source: arXiv:2604.25177v2 (7 Aug 2026), Corollary 2.2 p. 4.

**Exact interface.** Wright proves an updated arbitrary-log dispersion estimate for divisor-bounded `alpha_m,beta_n`, with `beta` Siegel--Walfisz, for
\[
\sum_{Q\le r\le2Q\atop(r,a)=1}
\left|\sum_{X<mn\le2X\atop mn\equiv a\,(r)}\alpha_m\beta_n-	ext{expected coprime mean}\right|,
\]
under three explicit unbalanced ranges. Case (i) allows
\[
\exp((\log X)^\epsilon)\le N_0
\le Q^{-33/28}X^{17/28-\epsilon},
\]
with `1<=|a|<=X/12`; cases (ii),(iii) include `Q<=X^{45/89-epsilon}` and the stated smaller bounds on the short factor (`X^{7/90-epsilon}` or `X^{101/630-epsilon}`).

**Averaging source.** Again the modulus `r`, within a multiplicative convolution `mn`.

**Fixed target / `b`.** The fixed residue parameter `a` is not the Goldbach target in an additive complement. The selector slope `q` changes a dilation and the length `N/q`; it is not the averaged modulus in Wright's product congruence.

**Primitive/nonprimitive.** `(r,a)=1`.

**Weights.** Divisor-bounded coefficients, one Siegel--Walfisz sequence, dyadic product interval.

**Literal substitution.** With `X~N` and current selector `q<=Q_A=N^{o(1)}`, there is no substitution turning `mn equiv a (mod r)` into `N-qm` prime while preserving the theorem's long averaged modulus family. The preprint itself frames fixed positive level beyond `1/2` for primes as an open benchmark; the gain comes from convolution smoothing.

**Verdict.** 2026 strengthening of the relevant dispersion technology, still a theorem near-miss rather than a fixed-`N` affine Möbius--prime estimate.

### 8. Terence Tao, *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*

Primary source: *Forum of Mathematics, Pi* 4 (2016), e8, Theorem 1.2, pp. 2--3; arXiv:1509.05422.

**Exact interface.** For fixed natural `a_1,a_2` and fixed integers `b_1,b_2` with nonzero determinant, and `omega(x)->infinity`, Tao proves logarithmically averaged two-point Liouville cancellation of the shape
\[
\sum_{x/\omega(x)<n\le x}
\frac{\lambda(a_1n+b_1)\lambda(a_2n+b_2)}{n}
=o(\log\omega(x)).
\]

**Averaging source.** Logarithmic averaging in the common scale variable `n`.

**Fixed target.** All affine coefficients/translations are fixed as `x->infinity`. Taking `b_2=N` with `N` simultaneously the asymptotic scale is outside the theorem's uniformity. The theorem is for Liouville/bounded multiplicative functions, not a `Lambda` factor.

**`b`/modulus.** Fixed affine coefficients only; no uniform growing selector slope family.

**Primitive/nonprimitive.** Not an AP theorem.

**Intervals/weights.** Logarithmic `1/n` weight, not the unweighted long sum required by Route111/121.

**Literal substitution.** Freezing a selector slope but letting the translation grow like `N` is not licensed. Removing the log average and adding the prime weight are both additional unresolved steps.

**Verdict.** Conceptually close to post-`Lambda` two-Möbius affine slices, but no legal fixed-target substitution.

### 9. N. A. Carella, *Results for the Mobius Function and Liouville Function over the Shifted Primes*

Primary source inspected: arXiv:2206.12956v3. This source is included because web/literature searches can make it look like an unconditional fixed-shift theorem, and it is important not to import it incorrectly.

**Exact dependency audit.** Theorem 1.1 is stated under **Hypothesis 2.1**. Hypothesis 2.1 (p. 6) is itself a Bombieri--Vinogradov-type distribution assertion for `mu(p+a)` / `lambda(p+a)` over primes in APs. Theorem 2.4 (p. 7) states a fixed-shift power-log bound, but its proof explicitly invokes Hypothesis 2.1. Later fixed-shift `Lambda(n)mu(n+a)` bounds (including the theorem in Section 4) inherit this conditional input through the earlier result.

**Fixed/averaged target.** The shift is fixed, but the needed cancellation is assumed through a new shifted-prime distribution hypothesis.

**`b`/modulus.** Same-slope additive shift; not reflected/dilated `N-qm`.

**Primitive/nonprimitive.** The hypothesis is formulated with reduced residue conditions in its AP component.

**Intervals/weights.** Sharp long intervals; Möbius/Liouville on shifted primes, with later von Mangoldt-weighted consequences.

**Literal substitution.** Even if Hypothesis 2.1 were granted, setting the fixed shift to a growing target `N` is outside a fixed-shift asymptotic and does not convert `n+a` into `N-n`. Unconditionally, there is nothing to substitute because the key input is an unproved hypothesis.

**Verdict.** **Rejected as an unconditional citation.** This is a useful source-warning, not a positive theorem for G288.

## Reusable statement

### G288 no-go / theorem-interface lemma

Let
\[
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\quad
R=\exp((\log\log(3N))^3),
\quad
Q_A=\exp(O_A((\log\log N)^4)),
\]
and let `c_R` be the Route118 selector coefficient. Then:

1. The part with `(q,N)>1` in the direct prime form is `o(N/log N)` after summing `q<=Q_A`, by the elementary degeneracy `p equiv N (mod q) => p | (N,q)` and the bound `sum|c_R(q)|/q <<(log R)^2`.
2. Therefore reduced-residue restrictions in prime-AP theorems are not the main obstacle for this short selector range.
3. Any estimate uniform under an ordinary localization that isolates `q=1` must in particular control
   \[
   \sum_{m<N}\mu(m)\Lambda(N-m)
   \]
   for every sufficiently large even `N` at the route's required scale.
4. The unconditional primary theorems audited above do not provide such an every-fixed-target estimate. Their cancellation is earned by averaging a shift, a modulus in a multiplicative convolution, a geometric variable, or a logarithmic common variable with fixed coefficients.
5. A genuinely new theorem of the form
   \[
   S_q(N)\ll \frac{N}{q(\log N)^{1+\eta}}
   \]
   uniformly for every even `N` and all selector-supported `q<=Q_A`, for any fixed `eta>0`, would be sufficient for the selector face because the coefficient loss is only `(log R)^2`. But its `q=1` specialization is presently outside the audited unconditional literature and is a parity/Goldbach-strength fixed-target correlation.

This is the first exact obstruction. No further optimization of the cutoff `R`, the subpower `Q_A`, or logarithmic savings in the already-averaged theorems changes it.

## Goldbach

**OPEN.** No full closure is claimed.
