# G12 — explicit-formula / L-function-zero contributions to binary Goldbach

## Status

**Overall status: open. No proof or disproof of binary Goldbach is claimed.**

The main new outcome is a sharp fixed-target description of when a Siegel-zero local correction can cancel the coarse Goldbach main term, together with a precise diagnosis of the remaining sign-sensitive error scale.

- **[proved_lemma]** In the pointwise Siegel-zero formula of Matomäki–Merikoski, the normalized leading coefficient for a fixed even target `N` is either exactly `0` or at least `2/3`.
- **[proved_lemma]** Exact cancellation of that coarse coefficient forces
  \[
  \frac{q}{(q,N)}\mid 6,
  \qquad\text{hence}\qquad q\mid 6N,
  \]
  where `q` is the primitive quadratic conductor. Thus, apart from at most one missing factor `2` and one missing factor `3`, the conductor must already divide the fixed target.
- **[proved_lemma]** If `q|N`, the coarse coefficient is exactly `1+chi(-1)`: it is `0` for an odd exceptional character and `2` for an even exceptional character.
- **[proved_lemma]** In the dangerous odd case `q|N`, the more precise beta-dependent pole-pole plus exceptional-zero contribution is nevertheless strictly positive. If `beta=1-delta`, `0<delta<=1/4`, and `N` is large, its normalized residual
  \[
  F_N(\delta)=1-B(1-\delta,1-\delta)N^{-2\delta}
  \]
  satisfies, when `delta log N<=1`,
  \[
  F_N(\delta)\asymp \delta\log N.
  \]
- **[open]** Existing pointwise or almost-all error terms are not smaller than this residual in the delicate regime. In Matomäki–Merikoski's parametrization `delta=1/(eta log q)`, `V=log N/log q`, the true residual scale is `V/eta`, while their pointwise error bound contains `(V/eta)(log eta)^6`. Bhowmik–Grimmelt Proposition 8.1 instead has an exceptional set and an error `O((delta log X)^{c'})` with only `c'>0` stated. Neither result certifies the small positive residue for every prescribed target.

The structural conclusion is therefore: **exceptional zeros do not create an intrinsically negative dominant term; they can create a very narrowly constrained near-cancellation class whose positive beta-dependent remainder is below current sign-sensitive error resolution.**

---

## 1. Primary literature used

### 1.1 Bhowmik–Grimmelt (current 2026 source)

**[literature]** Gautami Bhowmik and Lasse Grimmelt, *The exceptional set of the Goldbach problem*, arXiv:2607.27282v2 [math.NT], v1 29 Jul 2026, v2 13 Aug 2026, to appear in *Analysis Mathematica*.

- arXiv: https://arxiv.org/abs/2607.27282
- HTML used: https://arxiv.org/html/2607.27282v2
- arXiv DOI: https://doi.org/10.48550/arXiv.2607.27282

Load-bearing statements:

1. Eq. (6.4) defines the generalized singular series `S(chi1,chi2,N)`.
2. Eq. (6.5), from Pintz's Main Lemma,
   \[
   |\mathfrak S(\chi_1,\chi_2,N)|\le \mathfrak S(N).
   \]
3. Eqs. (6.6)–(6.7): for every sufficiently small threshold `epsilon_s>0` there is an integer `C(epsilon_s)` such that
   \[
   |\mathfrak S(\chi_1,\chi_2,N)|\le \epsilon_s
   \]
   unless simultaneously
   \[
   r_1\mid C(\epsilon_s)N,\qquad
   r_2\mid C(\epsilon_s)N,\qquad
   \operatorname{cond}(\chi_1\overline{\chi_2})<\epsilon_s^{-3}.
   \]
4. Theorem 6.3 (restating Pintz Part I, Theorem 1, and Part II, Theorem A) gives for every even `N` in the stated range the major-arc zero-packet expansion
   \[
   \sum \mathfrak S(\chi_1,\chi_2,N)B(\rho_1,\rho_2)N^{\rho_1+\rho_2-1}
   \]
   plus truncation errors.
5. Lemma 7.4 gives the smoothed explicit formula; the smoothing makes the zero sum absolutely convergent in the needed use.
6. Proposition 7.5 is an `L^2` formula summed over `N`, so it is not pointwise.
7. Eq. (8.1), for a primitive real exceptional character `chi~` of conductor `r~`, gives
   \[
   |\mathfrak S(1,\widetilde\chi,N)|
   \ll \mathfrak S(N)\frac{\widetilde r}{\varphi(\widetilde r)^2},
   \]
   and, if `r~|N`,
   \[
   \mathfrak S(\widetilde\chi,\widetilde\chi,N)
   =\widetilde\chi(-1)\mathfrak S(N).
   \]
8. Proposition 8.1 (Exceptional-zero Goldbach formula) gives, for all but `O_epsilon(X^{3/5+epsilon})` even `N in [X/2,X]`,
   \[
   r_2(N)=\mathfrak S(N)N
   +\mathfrak S(\widetilde\chi,\widetilde\chi,N)
   B(\widetilde\beta,\widetilde\beta)N^{2\widetilde\beta-1}
   \]
   plus
   \[
   O\!\left(\mathfrak S(N)X(\widetilde\delta\log X)^{c'}\right)
   +O\!\left(\mathfrak S(N)N\frac{\widetilde r}{\varphi(\widetilde r)^2}\right)
   +O(X^{1-\varepsilon_0}),
   \]
   for constants `c'>0`, `epsilon_0>0` depending on the circle-method parameter.

### 1.2 Pintz sources behind the generalized singular series

**[literature]** János Pintz,

- *A new explicit formula in the additive theory of primes with applications I. The explicit formula for the Goldbach and Generalized Twin Prime Problems*, arXiv:1804.05561, submitted 16 Apr 2018; *Acta Arithmetica* 210 (2023), 53–94; DOI `10.4064/aa220728-31-3`.
- *A new explicit formula in the additive theory of primes with applications II. The exceptional set in Goldbach's problem*, arXiv:1804.09084, submitted 24 Apr 2018.

The direct old-arXiv HTML endpoint was unavailable in this research turn. The exact formulas used above are reproduced and theorem-numbered by Bhowmik–Grimmelt, who explicitly attribute them to Pintz Part I Theorem 1/Main Lemma and Part II Theorem A.

### 1.3 Matomäki–Merikoski pointwise Siegel-zero formula

**[literature]** Kaisa Matomäki and Jori Merikoski, *Siegel zeros, twin primes, Goldbach's conjecture, and primes in short intervals*, arXiv:2112.11412v2 [math.NT], v1 21 Dec 2021, v2 5 Feb 2022; *International Mathematics Research Notices* 2023, Issue 23, 20337–20384, published online 10 Apr 2023; DOI `10.1093/imrn/rnad069`.

- arXiv: https://arxiv.org/abs/2112.11412
- HTML: https://arxiv.org/html/2112.11412v2
- DOI: https://doi.org/10.1093/imrn/rnad069

Theorem 1.4 is the central pointwise input. Let `chi` be a primitive quadratic character modulo
\[
q=2^r q',\qquad 2\nmid q',
\]
and suppose
\[
\beta_0=1-\frac{1}{\eta\log q},\qquad \eta\ge10
\]
is a real zero of `L(s,chi)`. If `N>=q^10` and
\[
V=\frac{\log N}{\log q}\ge10,
\]
then
\[
\sum_{n_1+n_2=N}\Lambda(n_1)\Lambda(n_2)
=N\mathfrak S_N\bigl(1+C_q(N)\bigr)+E_{MM}(N),
\]
where
\[
C_q(N)=\chi(-1)\mathbf 1_{\varphi(2^r)\mid N}
(-1)^{N/\varphi(2^r)}
\prod_{\substack{p\mid q'\\p\nmid N}}\frac{-1}{p-2},
\]
and
\[
E_{MM}(N)
=O_{C,\varepsilon}\!\left(
\frac{N}{\varphi(N)}N
\left[
 e^{-C\sqrt{V\log\eta}}
 +e^{-C(\log N)^{3/5-\varepsilon}}
 +\frac{V(\log\eta)^6}{\eta}
\right]
\right).
\]
Their displayed singular series satisfies, for even `N`,
\[
\mathfrak S_N\asymp \frac{N}{\varphi(N)}
\]
and is bounded below by an absolute positive constant.

Corollary 1.2 explicitly uses the one-sided sign difference between `chi(-1)=-1` and `chi(-1)=+1` to rule out too-good exceptional zeros under an assumed Goldbach bound at a suitable multiple of `q`.

### 1.4 Contextual predecessor

**[literature]** J. B. Friedlander, D. A. Goldston, H. Iwaniec, A. I. Suriajaya, *Exceptional zeros and the Goldbach problem*, *Journal of Number Theory* 233 (Apr 2022), 78–86, DOI `10.1016/j.jnt.2021.06.004`. Their Theorem 1 shows that a weak Hardy–Littlewood–Goldbach hypothesis would exclude exceptional zeros. This is context, not a load-bearing positivity input below.

---

## 2. Generalized singular series: what conductor sparsity does and does not prove

**[literature]** Pintz's bound as recorded in Bhowmik–Grimmelt is unusually strong:
\[
|\mathfrak S(\chi_1,\chi_2,N)|\le\mathfrak S(N).
\]
Moreover, a generalized-series term cannot remain larger than a chosen small threshold unless both conductors divide a bounded multiple of `N` and the relative character `chi1 overline(chi2)` has very small conductor.

This has two rigorous consequences.

1. **[proved_lemma from literature theorem] Size constraint.** No single generalized singular-series coefficient can be larger in modulus than the classical positive Goldbach singular series.
2. **[proved_lemma from literature theorem] Conductor sparsity.** For a fixed `N` and fixed threshold, all non-small packets lie in a highly restricted family of conductors arithmetically aligned with `N`.

But it does **not** give the required global sign.

A general secondary packet also contains
\[
B(\rho_1,\rho_2)N^{\rho_1+\rho_2-1}.
\]
For nonreal zeros this has oscillatory phase. The generalized singular-series coefficient itself need not be nonnegative. Pairing conjugate zeros restores a real total but does not make every pair positive.

**[open]** No result located here upgrades Pintz's conductor sparsity into a common-sign theorem for all surviving complex-zero packets at one arbitrary fixed even `N`.

The way existing exceptional-set arguments exploit the sparsity is different: they count the relatively few residue classes / conductor combinations that can be bad and discard a power-sized exceptional set. That logic cannot be reversed into positivity for a prescribed member of that exceptional set.

---

## 3. A fixed-N sign gap from the pointwise Siegel-zero formula

Define the normalized leading coefficient from Matomäki–Merikoski Theorem 1.4 by
\[
A_q(N):=1+C_q(N).
\]
Because `chi` is quadratic, this is real.

### Lemma 3.1 — zero-or-gap dichotomy

**[proved_lemma]** For every even `N` in the setup of Theorem 1.4,
\[
\boxed{A_q(N)=0\quad\text{or}\quad A_q(N)\ge\frac23.}
\]

#### Proof

If `phi(2^r)` does not divide `N`, then the indicator vanishes and `A_q(N)=1`.

Assume it divides `N`. Then
\[
|C_q(N)|=
\prod_{\substack{p\mid q'\\p\nmid N}}\frac1{p-2}.
\]
If the missing-prime set contains any `p>=5`, then
\[
|C_q(N)|\le\frac1{p-2}\le\frac13,
\]
so
\[
A_q(N)=1+C_q(N)\ge1-|C_q(N)|\ge\frac23.
\]

If there is no missing prime `p>=5`, then the only possible missing odd conductor prime is `3`. Its factor has modulus `1/(3-2)=1`; hence `C_q(N)=+1` or `-1`, and `A_q(N)=2` or `0`. QED.

This is a genuine fixed-target sign constraint: a single absent conductor prime `p>=5` creates a uniform positive margin and rules out complete leading-order cancellation.

### Lemma 3.2 — explicit necessary conductor divisibility

**[proved_lemma]** If `A_q(N)=0`, then
\[
\boxed{\frac{q}{(q,N)}\mid6},
\qquad\text{so in particular}\qquad
\boxed{q\mid6N}.
\]

#### Proof

Matomäki–Merikoski note that the odd part `q'` of the primitive quadratic conductor is square-free. Lemma 3.1's equality case requires every `p>=5` dividing `q'` also to divide `N`; therefore the odd part of `q/(q,N)` can contain only the prime `3`.

It also requires `phi(2^r)|N`. For `r>=1`,
\[
\varphi(2^r)=2^{r-1},
\]
so at most one factor `2` from the conductor's `2^r` can be absent from `N`. Thus `q/(q,N)` contains at most one `2` and at most one `3`, hence divides `6`. QED.

This is necessary, not sufficient: the remaining phase must still have the cancelling sign.

### Lemma 3.3 — exact multiple-of-conductor sign

**[proved_lemma]** If `q|N`, then
\[
\boxed{A_q(N)=1+\chi(-1)}.
\]
Thus
\[
A_q(N)=0\quad(\chi(-1)=-1),
\qquad
A_q(N)=2\quad(\chi(-1)=+1).
\]

#### Proof

If `q|N`, every odd conductor prime divides `N`, so the product is empty. Also `phi(2^r)|N`. For `r>=1`, divisibility by `2^r` makes `N/2^{r-1}` even; for `r=0`, `N` itself is even. Hence the `(-1)` phase equals `+1`, giving `C_q(N)=chi(-1)`. QED.

This agrees exactly with Bhowmik–Grimmelt Eq. (8.1): when the exceptional conductor divides `N`, the exceptional zero-zero generalized singular series is `chi(-1) S(N)`.

---

## 4. Conditional Goldbach positivity outside the cancellation class

**[conditional]** Suppose the hypotheses of Matomäki–Merikoski Theorem 1.4 hold for a particular even `N`, and suppose its displayed relative error bracket is small enough that the absolute error is less than (say) one half of the `2/3` leading margin after using `S_N asymp N/phi(N)`.

Then Lemma 3.1 implies, outside the exact cancellation class,
\[
\sum_{n_1+n_2=N}\Lambda(n_1)\Lambda(n_2)
\gg \mathfrak S_N N>0.
\]

This can be upgraded from a von-Mangoldt representation to a representation by two actual primes for all sufficiently large `N` under the same positive linear margin. Indeed, the number of proper prime powers `p^k<=N`, `k>=2`, is `O(sqrt(N) log N)`; each ordered pair involving such a number contributes at most `O((log N)^2)`. Therefore all terms involving at least one proper prime power total
\[
O(\sqrt N\log^3N)=o(N).
\]
Since the main lower bound is `>>S_N N>>N`, a positive prime-prime contribution remains.

This statement is **conditional on the existence of the assumed sufficiently strong Siegel zero and on the theorem's error being quantitatively small**. It does not resolve the cancellation class and is not an unconditional Goldbach theorem.

---

## 5. The dangerous odd-character cancellation is not exact in the beta-sensitive formula

Assume now an exceptional primitive real character of conductor `q` has
\[
\beta=1-\delta,
\qquad 0<\delta\le\frac14,
\]
and suppose `q|N` and `chi(-1)=-1`.

Bhowmik–Grimmelt/Pintz then give the two dominant beta-sensitive terms as
\[
\mathfrak S(N)N
-\mathfrak S(N)B(\beta,\beta)N^{2\beta-1}
=\mathfrak S(N)N F_N(\delta),
\]
where
\[
F_N(\delta):=1-B(1-\delta,1-\delta)N^{-2\delta}.
\]

### Lemma 5.1 — strict positivity

**[proved_lemma]** If `N>exp(4/3)`, then
\[
F_N(\delta)>0.
\]
For `N>=exp(8/3)`,
\[
F_N(\delta)\gg\min(1,\delta\log N).
\]

#### Proof

Let `beta=1-delta` and
\[
g(\delta)=\log B(1-\delta,1-\delta).
\]
Using `B(beta,beta)=Gamma(beta)^2/Gamma(2beta)`,
\[
g'(\delta)=2\{\psi(2\beta)-\psi(\beta)\}.
\]
For `3/4<=beta<1`, the digamma integral identity gives
\[
\psi(2\beta)-\psi(\beta)
=\int_0^1 t^{\beta-1}\frac{1-t^\beta}{1-t}\,dt.
\]
Since `t^beta>=t` on `(0,1)` when `beta<=1`, the quotient is between `0` and `1`. Hence
\[
0\le\psi(2\beta)-\psi(\beta)\le\frac1\beta\le\frac43,
\]
so `g'(delta)<=8/3`. Because `g(0)=0`,
\[
B(1-\delta,1-\delta)\le e^{8\delta/3}.
\]
Therefore
\[
B(1-\delta,1-\delta)N^{-2\delta}
\le\exp\{-2\delta(\log N-4/3)\}<1
\]
when `N>exp(4/3)`. The lower bound follows from `1-e^{-x}>>min(1,x)` and `log N>=8/3`. QED.

### Lemma 5.2 — matching upper bound and exact delicate scale

**[proved_lemma]** Under the same hypotheses,
\[
0<F_N(\delta)\le1-N^{-2\delta}\le2\delta\log N.
\]
Consequently, if additionally `delta log N<=1`,
\[
\boxed{F_N(\delta)\asymp\delta\log N}.
\]

#### Proof

The same integral representation shows `g'(delta)>=0`; hence `B(1-delta,1-delta)>=B(1,1)=1`. Therefore
\[
F_N(\delta)\le1-N^{-2\delta}.
\]
Finally `1-e^{-x}<=x` with `x=2delta log N`. Combine this with Lemma 5.1. QED.

Thus the exact beta-sensitive leading terms never cancel completely. The hardest case leaves a positive margin of precisely the relative order `delta log N`.

---

## 6. Why the current theorems still cannot certify that positive margin

### 6.1 Matomäki–Merikoski pointwise precision

Write
\[
\delta=\frac1{\eta\log q},
\qquad
V=\frac{\log N}{\log q}.
\]
Then
\[
\delta\log N=\frac{V}{\eta}.
\]
By Lemma 5.2 the true residual in the cancellation class has relative size
\[
F_N(\delta)\asymp\frac V\eta
\]
in the delicate regime.

But Theorem 1.4's pointwise error bound contains the relative term
\[
\frac{V(\log\eta)^6}{\eta}
=\frac V\eta(\log\eta)^6.
\]

**[proved_lemma / comparison of stated bounds]** The available absolute-error bound is therefore larger than the residual scale by a factor `(log eta)^6`. It cannot establish the sign of the residual by domination.

This explains why the theorem's coarse leading coefficient can be written as exactly zero: at its precision, the positive beta-dependent correction is legitimately below the retained error scale.

### 6.2 Bhowmik–Grimmelt/Pintz precision

**[literature]** Proposition 8.1 preserves the beta-dependent secondary term, but its first displayed exceptional-zero-sensitive error is
\[
O\!\left(\mathfrak S(N)X(\delta\log X)^{c'}\right)
\]
with only `c'>0` asserted. It also holds only outside an exceptional set of `O_epsilon(X^{3/5+epsilon})` even targets.

When `delta log N` tends to zero, a bound `(delta log N)^{c'}` is not known to be `o(delta log N)` unless one knows `c'>1` (and controls constants at the endpoint). The proposition does not state that. Separately, its minor-arc input leaves the power-sized exceptional set.

**[open] Pointwise exceptional-zero precision target.** A sufficient resolution of this particular obstruction would be a formula for every relevant fixed `N` in the odd exceptional-character cancellation class with total remainder
\[
o\!\left(\mathfrak S(N)N\,\delta\log N\right),
\]
or an independent positive contribution of at least that size. Neither cited theorem supplies this.

---

## 7. General complex zeros: sign remains uncontrolled pointwise

**[literature]** The general Pintz/Bhowmik–Grimmelt term has shape
\[
\mathfrak S(\chi_1,\chi_2,N)
B(\rho_1,\rho_2)N^{\rho_1+\rho_2-1}.
\]
The generalized singular series is bounded in modulus and has strong conductor sparsity.

**[literature]** If a strong Siegel zero exists, Deuring–Heilbronn repulsion isolates it from all other zeros sufficiently close to `1` in the range used by Proposition 8.1. Thus near the line `Re(s)=1`, the most dangerous sign issue can indeed be reduced to the single real zero analyzed above.

**[open]** Without such a dominating real zero, the remaining complex packets have oscillatory phases and no pointwise common-sign constraint was found. The current explicit formulas control them strongly enough for second moments and exceptional-set bounds, not enough to prove positivity at every prescribed coefficient.

---

## 8. Stress-test ledger

### Hidden averaging

**Passed for Lemmas 3.1–3.3:** Matomäki–Merikoski Theorem 1.4 itself is pointwise in `N`.

**Still blocking globally:** Bhowmik–Grimmelt Proposition 7.5 is `L^2` in `N`, and Proposition 8.1 excludes `O_epsilon(X^{3/5+epsilon})` targets. No averaged statement is promoted here to all `N`.

### Parity / prime powers

A positive von-Mangoldt sum need not by itself mean two primes because prime powers are included. Section 4 removes them only when a fixed positive linear margin has already been obtained. In the cancellation class the currently certified margin is too small relative to error, so prime-power removal does not solve the hard case.

### Uniformity in conductor / target

Pintz's integer `C(epsilon_s)` depends on the small threshold. Thus conductor sparsity is not a single finite uniform list as the requested accuracy tends to zero. Matomäki–Merikoski's error depends explicitly on `V` and `eta`; the local coefficient by itself is not sufficient when its error bracket is not small.

### Sign

For one exceptional quadratic character the fixed-target leading sign is classified exactly by Lemmas 3.1–3.3. General complex-zero packets do not inherit this sign property.

### Convergence

Bhowmik–Grimmelt Lemma 7.4 uses smoothing and supplies the rigorous explicit formula needed for the zero sums; convergence is not being assumed formally. The remaining obstruction is pointwise error size.

### Finite exceptions / effectiveness

No finite computation is used as an infinite proof step. Standard Siegel bounds are ineffective, so they do not supply a computable final threshold covering all small conductors/targets. No such threshold is claimed.

### Failed route explicitly recorded

**[refuted]** “Conductor divisibility alone forces the exceptional-zero correction to be positive” is false. The local factor can equal `-1`, making the coarse coefficient exactly zero, when all missing odd conductor primes are confined to the prime `3` and the remaining phase is negative. The correct statement is the zero-or-`2/3` dichotomy plus the necessary condition `q/(q,N)|6`.

---

## 9. Unresolved blockers

1. **[open] Pointwise minor arcs.** Current strongest formulas used here still leave an exceptional set or use second moments when treating general zero packets. Goldbach requires every fixed even `N`.
2. **[open] Residual-scale precision.** In the dangerous odd exceptional-character class, one needs an error `o(S(N)N delta log N)` or a comparably large independent positive term. Existing errors are too coarse.
3. **[open] General complex-packet sign.** Conductor sparsity bounds size and arithmetic support but does not enforce a common sign after all nonreal zero contributions are assembled.
4. **[open] Effective finite closure.** Ineffective Siegel bounds cannot by themselves produce an explicit finite threshold; no finite verification is coupled to an effective theorem here.

---

## 10. Bottom line for G12

The search did find a meaningful fixed-`N` obstruction theorem, but not a Goldbach proof:

\[
\boxed{\text{coarse complete cancellation}\ \Longrightarrow\ q/(q,N)\mid6.}
\]

If this necessary conductor alignment fails, the pointwise Siegel-zero local coefficient has a uniform positive gap `>=2/3`. If the full conductor divides `N`, the sign is exactly controlled by parity of the exceptional character: even characters reinforce the main term, odd characters are the dangerous cancellation class.

However, in that dangerous class the beta-sensitive formula shows that cancellation is only apparent: the exact two leading terms leave a strictly positive residue
\[
\asymp \mathfrak S(N)N(1-\beta)\log N.
\]
The present analytic barrier is resolving that small positive quantity pointwise. Two independent modern formulas expose essentially the same obstruction: one is pointwise but loses a factor `(log eta)^6` at the needed scale; the other retains the beta-dependent term but has a coarse power of `delta log X` and a power-sized exceptional set.

**Final claim status: `open`, with the fixed-target conductor/sign lemmas above established as `proved_lemma`. No `candidate_breakthrough` is asserted.**
