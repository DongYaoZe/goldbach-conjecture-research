# G14 RESULT — singular series, Ramanujan expansions, and a positive rough-number main term

## Verdict

**[open] Binary Goldbach is not proved or disproved here.**

The main successful structural result is a rigorous, convergence-free decomposition of the weighted Goldbach convolution into a **manifestly nonnegative main term of the correct Hardy–Littlewood size** plus an exact error. The positive main term is obtained by truncating the Ramanujan expansion by **prime support** (`q | W_z`, where `W_z` is a primorial), rather than by denominator size (`q <= R`). This prime-support truncation factors exactly into the nonnegative Cramér rough-number model.

For a suitable fixed small `c>0` and `z=c log N`, the positive model convolution satisfies, uniformly for even `N`,

`C_z(N) = N S(N) (1+o(1))`,

where `S(N)` is the classical Goldbach singular series and `S(N) >= 2 C_2 > 0`.

The unresolved step is the exact discrepancy

`Err_z(N) := R_Lambda(N)-C_z(N)`.

No pointwise bound of the strength `Err_z(N)=o(N)` for **every** even `N` was derived or found in the literature. Explicit finite tests also show that `Err_z(N)` has both signs, so there is no free one-sided sign inequality. This is the same global obstruction that appears as the minor-arc / exceptional-set / parity problem in modern circle-method and transference formulations.

No item in this report has `candidate_breakthrough` status.

---

## 1. Notation and weighted/unweighted distinction

To avoid a collision with papers that use `r_2(N)` for different objects, write

`R_Lambda(N) := sum_{1 <= n < N} Lambda(n) Lambda(N-n)`

for the von-Mangoldt-weighted Goldbach convolution.

The actual strong Goldbach assertion concerns prime+prime representations. Positivity of `R_Lambda(N)` by itself is not enough at a tiny scale because proper prime powers occur. However:

**[proved_lemma]** The total weighted contribution from representations in which at least one summand is a proper prime power is

`O(sqrt(N) (log N)^2)`.

Indeed, there are `O(sqrt N)` proper prime powers up to `N`, and every product of von Mangoldt weights is at most `(log N)^2`. Therefore any future pointwise lower bound `R_Lambda(N) >= delta N` with fixed `delta>0` for all sufficiently large even `N` would imply an actual prime+prime representation for all sufficiently large even `N`; a finite initial range would then remain to be checked separately.

---

## 2. The classical singular series: the infinite Ramanujan series is rigorous for each fixed N

Define the Ramanujan sum `c_q(N)`. The classical Goldbach singular series has the Ramanujan expansion

`S(N) = sum_{q>=1} mu(q)^2 c_q(N) / phi(q)^2`.

### 2.1 Absolute convergence

**[proved_lemma]** For every fixed integer `N`, this series is absolutely convergent.

Only squarefree `q` contribute. For a prime `p`,

- if `p | N`, then `c_p(N)=p-1`, so the absolute local increment is `1/(p-1)`;
- if `p does not divide N`, then `c_p(N)=-1`, so the absolute local increment is `1/(p-1)^2`.

There are only finitely many primes dividing fixed `N`, while `sum_p 1/(p-1)^2 < infinity`. Hence

`sum_q mu(q)^2 |c_q(N)|/phi(q)^2`

converges, and rearrangement into an Euler product is legitimate for fixed `N`.

A quantitative fixed-`N` tail is also available. Write squarefree `q=ab` with `a=(q,rad(N)) | rad(N)` and `(b,N)=1`. Then

`mu(q)^2 |c_q(N)|/phi(q)^2 = 1/(phi(a) phi(b)^2)`.

For any fixed `0<delta<1`, Rankin's trick yields

`sum_{b>Y} mu(b)^2/phi(b)^2 = O_delta(Y^-delta)`

because `prod_p (1+p^delta/(p-1)^2)` converges. Consequently

`sum_{q>Q} mu(q)^2 |c_q(N)|/phi(q)^2`
`= O_delta(Q^-delta sum_{a|rad(N)} a^delta/phi(a))`.

This is deliberately stated with its `N`-dependence: fixed-`N` absolute convergence does not give an `N`-uniform trivial majorant.

### 2.2 Euler product and positivity

**[proved_lemma]** Absolute convergence gives

`S(N)=prod_p (1+c_p(N)/(p-1)^2)`.

For odd `N`, the `p=2` factor is zero. For even `N`,

`S(N)=2 C_2 prod_{p|N, p>2} (p-1)/(p-2)`,

where

`C_2 = prod_{p>2} (1-1/(p-1)^2) > 0`.

Therefore every even `N` satisfies

`S(N) >= 2 C_2 > 0`.

So positivity of the classical singular series itself is not the difficulty.

---

## 3. Exact finite Ramanujan decomposition of the true weighted convolution

Define the incomplete von Mangoldt function

`Lambda_N(x) := - sum_{d|x, d<=N} mu(d) log d`.

The elementary identity

`sum_{q|d} c_q(x) = d * 1_{d|x}`

gives the exact finite Ramanujan expansion

`Lambda_N(x) = sum_{q<=N} A_N(q)c_q(x)`,

with

`A_N(q) := - sum_{d<=N, q|d} mu(d) log d / d`.

For squarefree `q`, equivalently,

`A_N(q) = -mu(q)/q * sum_{m<=N/q, (m,q)=1} mu(m) log(qm)/m`,

and `A_N(q)=0` for nonsquarefree `q`.

Since every divisor of `x<=N` is at most `N`, one has `Lambda_N(x)=Lambda(x)` throughout the Goldbach summation range. Thus all following identities are finite and exact.

### 3.1 Matched-frequency diagonal plus Farey off-diagonal

Expanding the Ramanujan sums into reduced rational frequencies and separating equal frequencies gives

`R_Lambda(N)=D_N+E_N`,

where

`D_N=(N-1) sum_{q<=N} A_N(q)^2 c_q(N)`

and `E_N` is the explicit sum over distinct reduced frequencies, with geometric kernel

`G_{N-1}(theta)=sum_{n=1}^{N-1} e(n theta)`.

**[proved_lemma]** This decomposition has no convergence or interchange issue: every sum is finite.

The diagonal is a natural finite analogue of `N S(N)` because for each fixed `q`, standard prime-number-theorem/Möbius cancellation gives `A_N(q) -> mu(q)/phi(q)`. But that fixed-`q` limit is not uniform up to `q=N`, so replacing all `A_N(q)` by their limits inside the full diagonal is not justified without a new uniform estimate.

The diagonal also has the exact periodic-autocorrelation form

`D_N/(N-1) = (1/L) sum_{x=1}^L Lambda_N(x)Lambda_N(x+N)`,

where `L=lcm(1,...,N)`. This is not manifestly positive: a nonzero-shift autocorrelation can have either sign.

### 3.2 Stress tests of this decomposition

**[finite_verified]** Direct computation found `D_N>0` for every even `N<=2500`. This is evidence only; no all-`N` proof of `D_N>0` was found.

**[refuted]** The off-diagonal `E_N` does not have a fixed sign. For even `N<=2500`, it was positive for 575 tested targets and negative for 674. For example, the saved experiment gives

- `N=16`: `D_N≈8.49272`, `E_N≈+9.61763`;
- `N=284`: `D_N≈494.116`, `E_N≈-157.507`.

So neither `E_N>=0` nor `E_N<=0` can be a universal shortcut.

**[refuted]** A tempting proof of diagonal positivity via global nonnegativity of `Lambda_N` fails already at

`Lambda_10(30)=-log 2<0`.

**[open]** Absolute termwise control of `E_N` is also too weak. Distinct Farey fractions with denominators `q,r<=N` can be separated by only `1/(qr)`, while

`|G_{N-1}(theta)| <= min(N-1, 1/(2||theta||))`.

Thus an absolute-value estimate loses the cancellation needed to reach `o(N)`. This is a finite-frequency version of the minor-arc / large-sieve obstruction.

---

## 4. The clean positive decomposition: truncate by prime support, not denominator size

This is the strongest result of G14.

Let

`W_z := prod_{p<z} p`

and define the finite Ramanujan polynomial

`P_z(n) := sum_{q|W_z} mu(q)c_q(n)/phi(q)`.

The index set `q|W_z` contains every squarefree product of the selected primes, so multiplicativity closes exactly:

`P_z(n)=prod_{p<z} (1-c_p(n)/(p-1))`.

For each prime `p<z`, the local factor is `0` when `p|n` and `p/(p-1)` otherwise. Therefore

`P_z(n) = kappa_z 1_{(n,W_z)=1} >= 0`,

where

`kappa_z=W_z/phi(W_z)=prod_{p<z}p/(p-1)`.

Thus `P_z` is exactly the normalized Cramér rough-number model.

### 4.1 Why the usual q<=R truncation does not preserve positivity

The familiar finite model

`Lambda_R(n)=sum_{q<=R} mu(q)c_q(n)/phi(q)`

cuts the squarefree divisor lattice by denominator size. It is not closed under multiplication of selected primes, so it does not factor into the corresponding Euler product.

**[refuted]** Magnitude truncation is not nonnegative. The saved exact small counterexample is

`Lambda_3(6)=1-1-1=-1`.

By contrast, the complete prime-support polynomial for primes `2,3` vanishes at `6`, exactly as the rough-number product predicts.

This distinction is also explicitly emphasized in Bhowmik–Grimmelt 2026 around their equations (2.6)–(2.7).

### 4.2 Finite singular series as an exact positive autocorrelation

Ramanujan orthogonality over one complete period gives

`(1/W_z) sum_{a mod W_z} P_z(a)P_z(N-a)`
`= sum_{q|W_z} mu(q)^2 c_q(N)/phi(q)^2`
`=: S_z(N)`.

The right side factors exactly as

`S_z(N)=prod_{p<z}(1+c_p(N)/(p-1)^2)`.

**[proved_lemma]** For even `N`, every local factor is positive. Thus `S_z(N)` is manifestly positive in two independent exact forms:

1. a finite positive Euler product;
2. an average of products of nonnegative functions.

This gives the exact finite bridge

`nonnegative rough-number model <-> primorial-divisor Ramanujan polynomial <-> finite singular Euler product`.

No limit or infinite interchange occurs here.

---

## 5. A manifestly positive main term of the correct N S(N) scale

Define

`C_z(N):=sum_{n=1}^{N-1} P_z(n)P_z(N-n) >= 0`.

Let `F_z(n):=Lambda(n)-P_z(n)`. Then the true weighted Goldbach convolution has the exact finite decomposition

`R_Lambda(N)=C_z(N)+Err_z(N)`,

where

`Err_z(N)`
`=2 sum_{n<N} P_z(n)F_z(N-n)`
` + sum_{n<N} F_z(n)F_z(N-n)`.

This is literally a **manifestly positive main piece plus exact error**, as requested.

### 5.1 Explicit positive lower bound

For even `N`, the number of residue classes `a mod W_z` such that both `(a,W_z)=1` and `(N-a,W_z)=1` is

`A_{W_z}(N)`
`=prod_{p<z,p|N}(p-1) * prod_{p<z,p∤N}(p-2)`.

Consequently

`(A_{W_z}(N)/W_z) kappa_z^2=S_z(N)`.

Counting complete `W_z`-periods in `1<=n<=N-1` yields

`C_z(N) >= floor((N-1)/W_z) W_z S_z(N)`.

Hence, whenever `W_z<=(N-1)/2`,

`C_z(N) >= ((N-1)/2) S_z(N)`.

For even `N`, `S_z(N)>=2C_2`, so

`C_z(N) >= (N-1) C_2`.

**[proved_lemma]** The positive model therefore already has a uniform linear lower bound for every even `N` whenever the primorial fits into less than half the interval.

### 5.2 Uniform comparison with the full singular series

Choose `z=c log N` with a sufficiently small fixed `c>0`. A standard Chebyshev estimate `theta(z)=sum_{p<=z}log p=O(z)` lets `c` be chosen so that

`W_z=exp(theta(z)) <= N^alpha`

for some fixed `alpha<1` and all sufficiently large `N`.

For even `N`, the omitted Euler tail satisfies uniformly

`|log(S(N)/S_z(N))|`
`<= O(sum_{p>=z}1/p^2) + O(sum_{p|N,p>=z}1/p)`
`<= O(1/z) + O(log N/(z log z))`.

With `z=c log N`, this is `O(1/log log N)`, because the number of distinct prime divisors of `N` at least `z` is at most `log N/log z`. Thus

`S_z(N)=S(N)(1+O(1/log log N))`

uniformly over even `N`.

Complete-period counting also gives

`C_z(N)=N S_z(N)+O(kappa_z^2 W_z+S_z(N))`.

No Mertens theorem is needed for the boundary term: since every factor is greater than one,

`kappa_z=prod_{p<z}p/(p-1)`
`<=prod_{2<=m<z}m/(m-1)<z`.

Therefore `kappa_z^2W_z <= z^2N^alpha=o(N)`. Hence:

**[proved_lemma]** For a fixed sufficiently small `c>0`, with `z=c log N`, uniformly for even `N`,

`C_z(N)=N S(N)(1+o(1))`.

This is the desired positive main piece on the exact Hardy–Littlewood scale.

---

## 6. Why the positive decomposition still does not prove Goldbach

The full difficulty is concentrated in

`Err_z(N)=R_Lambda(N)-C_z(N)`.

Since `C_z(N)~N S(N)` and `S(N)>=2C_2`, any one of the following would be sufficient for all sufficiently large even `N`:

- `Err_z(N)=o(N)` pointwise;
- or a fixed one-sided margin `Err_z(N)>=-(1-epsilon)C_z(N)` for some `epsilon>0`;
- or any other lower bound that leaves `R_Lambda(N)>=delta N` with fixed `delta>0`.

**[open]** No such all-`N` estimate is known or obtained here.

### 6.1 The exact error has both signs

The saved finite experiment chooses, for each even `6<=N<=1000`, the largest initial primorial satisfying `W_z<=(N-1)/2` and compares `R_Lambda(N)` with the corresponding `C_z(N)`.

**[finite_verified]** Among 498 tested even targets, `Err_z(N)` was positive 164 times and negative 334 times.

Explicit examples are

- `N=16`, `W_z=6`: `C_z=18`, `R_Lambda≈18.1103515`, so `Err_z≈+0.1103515`;
- `N=14`, `W_z=6`: `C_z=27`, `R_Lambda≈12.5915773`, so `Err_z≈-14.4084227`.

**[refuted]** Neither universal sign conjecture `Err_z>=0` nor `Err_z<=0` is viable.

### 6.2 Sieve-depth tradeoff

**[heuristic]** The positive model displays the familiar parity/depth barrier sharply.

- At `z~c log N`, `W_z` is short enough that periodic local-density counting proves `C_z(N)~NS(N)`, but many `z`-rough composites remain. The error must distinguish primes from those composites.
- At `z>sqrt N`, every `z`-rough integer `1<n<N` is prime, but `W_z` is vastly longer than the interval, so the complete-period argument supplies no existence information.
- Around `z>N^(1/3)`, the remaining rough composites are essentially at most semiprime depth, matching the regime in which Chen-type methods approach Goldbach but still face parity.

This is an explanatory tradeoff, not an impossibility theorem.

---

## 7. What current literature says about the missing pointwise error

### 7.1 Bhowmik–Grimmelt 2026

**[literature]** Gautami Bhowmik and Lasse Grimmelt, **“The exceptional set of the Goldbach problem”**, arXiv:2607.27282v2 [math.NT], first submitted 29 Jul 2026 and revised Aug 2026; stated to appear in *Analysis Mathematica*.

- URL: https://arxiv.org/abs/2607.27282
- arXiv DOI: https://doi.org/10.48550/arXiv.2607.27282
- Relevant locations: equations (2.6)–(2.10); Lemma 4.2; Theorem 4.3; Section 7, especially Lemma 7.4 and Proposition 7.5; Theorem 9 / their explicit Pintz-formula discussion.

Their exposition separates a pointwise major-arc main term of shape `N S(N)` from a minor-arc contribution. The major-arc approximation is individually strong, while the minor-arc estimate used for the exceptional-set result is mean-square. Thus positivity of `S(N)` does not become an all-target theorem.

Section 7 also gives a smoothed explicit zero formula with convergence controlled by smoothing; its residual is again estimated in mean square rather than pointwise for every `N`.

### 7.2 Grimmelt–Teräväinen 2025/2026

**[literature]** Lasse Grimmelt and Joni Teräväinen, **“The Exceptional Set in Goldbach's Problem with two Chen Primes”**, arXiv:2508.16400v2, submitted 22 Aug 2025, revised 29 Jul 2026.

- URL: https://arxiv.org/abs/2508.16400
- arXiv DOI: https://doi.org/10.48550/arXiv.2508.16400
- Equation (1.6) defines the same normalized rough-number Cramér model used above.
- Theorem 7.9 gives a Fourier approximation to primes by the Cramér model, with a separate exceptional-zero correction when needed.

Their framework is designed to give a power-saving exceptional set, not a coefficientwise estimate for every Goldbach target.

A crude norm test confirms that their stated Fourier-supremum bound cannot by itself give the needed individual coefficient bound through a direct Cauchy/Parseval argument: under `R^40<=P<=N^(1/5)`, one has `R<=N^(1/200)`, far below the scale that the worst-case norm estimate would require. This only refutes that crude norm route, not more structured future arguments.

### 7.3 Laporta 2024: the Ramanujan-correlation cancellation is an extra hypothesis

**[literature]** Maurizio Laporta, **“On Ramanujan expansions and primes in arithmetic progressions”**, *Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg* 94 (2024), 209–224, published 23 Aug 2024.

- DOI: https://doi.org/10.1007/s12188-024-00282-4
- arXiv:2204.01581
- Equations (4)–(6) give the incomplete-von-Mangoldt finite Ramanujan expansion used in Section 3 above.
- Theorem 1 assumes the Delange-type convergence condition in equation (8).
- Remark 2 states that this hypothesis would imply the Hardy–Littlewood twin-prime conjecture and notes that the required correlation cancellation is not known unconditionally.

This is a direct warning that finite Ramanujan algebra is rigorous but smallness of the resulting correlation discrepancy is not automatic.

### 7.4 Finite Ramanujan-expansion background

**[literature]** Giovanni Coppola, M. Ram Murty, and Biswajyoti Saha, **“Finite Ramanujan expansions and shifted convolution sums of arithmetical functions”**, arXiv:1612.03136; *Journal of Number Theory* 174 (2017), 78–92; DOI `10.1016/j.jnt.2016.10.011`.

**[literature]** Giovanni Coppola and M. Ram Murty, **“Finite Ramanujan expansions and shifted convolution sums of arithmetical functions, II”**, arXiv:1705.07193; *Journal of Number Theory* 185 (2018), 16–47; DOI `10.1016/j.jnt.2017.09.022`.

These support the finite algebraic framework but do not supply the missing all-target Goldbach error estimate.

### 7.5 Abel/Wiener–Khintchine caution

**[literature]** H. Gopalakrishna Gadiyar and Ramanathan Padma, **“Ramanujan-Fourier series and the conjecture D of Hardy and Littlewood”**, *Czechoslovak Mathematical Journal* 64 (2014), no. 1, 251–267; DOI `10.1007/s10587-014-0098-5`. The paper explicitly treats the relevant derivation as heuristic because certain limit interchanges are not justified.

**[literature]** John Washburn, **“Abel Summation of Ramanujan-Fourier Series”**, arXiv:1309.2716. Theorems 2–3 regularize with an Abel factor before obtaining a Wiener–Khintchine-type mean identity. This is an Abel-summed/averaged statement, not an ordinary finite-`N` pointwise Goldbach lower bound.

**[literature / caution]** Maurizio Laporta, arXiv:2006.04547 (2020), originally titled **“The Hardy-Littlewood conjectures on the twin primes and the binary Goldbach problem are true”**, is currently described by the author as a failed attempt with a fatal error in Lemma 1. It is not evidence for a proof; it is a caution against unverified correlation/interchange steps.

---

## 8. Convergence and interchange audit

- **[proved_lemma] Fixed-N singular series:** absolutely convergent; Euler-product rearrangement is valid.
- **[proved_lemma] Incomplete-von-Mangoldt decomposition:** finite; no convergence issue.
- **[proved_lemma] Primorial-divisor/Cramér model:** finite; exact Euler factorization and orthogonality use only finite sums.
- **[refuted] Naive denominator-truncation-to-Euler-product substitution:** false in general; the index set `q<=R` is not multiplicatively closed.
- **[literature] Abel/Wiener–Khintchine identities:** valid only with their stated regularization/averaging order and cannot be promoted to a pointwise finite-`N` lower bound.
- **[open] Uniform prime-correlation error:** this, not convergence of `S(N)`, is the real unresolved step.

---

## 9. Adversarial stress checklist

- **Parity — passed for stated lemmas.** The `p=2` singular factor is zero for odd `N` and equals `2` for even `N`. All positivity claims relevant to Goldbach are restricted to even targets.
- **Hidden averaging — explicit blocker.** The exact finite identities are pointwise. Literature mean-square/exceptional-set estimates are never upgraded to all-target estimates.
- **Uniformity — audited.** Fixed-`N` absolute convergence is distinguished from uniform-in-`N` control. The `z=c log N` comparison of `S_z` and `S` is uniform over even `N`.
- **Sign — refuted as a shortcut.** Both the exact finite-Ramanujan off-diagonal and the exact Cramér-model error take both signs in explicit tests.
- **Convergence — passed for claims used.** Infinite rearrangement is used only where fixed-`N` absolute convergence was proved; the key positive decomposition is entirely finite.
- **Exceptional zeros — not assumed away.** Modern Cramér-approximation literature includes an exceptional-zero correction. Positivity of the rough model does not control the remaining error.
- **Prime powers — explicitly separated.** A linear weighted lower bound would dominate their `O(sqrt N log^2 N)` contribution.
- **Finite exceptions — open operationally.** No all-large-`N` pointwise theorem was proved, so there is no finite threshold to close computationally.

---

## 10. Unresolved blockers

1. **[open] Pointwise prime-minus-rough convolution error.** For `z=c log N`, prove for every sufficiently large even `N` a one-sided estimate strong enough to keep `R_Lambda(N)>0`; the clean target is `Err_z(N)=o(N)` uniformly.
2. **[open] Pointwise off-diagonal cancellation.** In the exact finite Ramanujan decomposition, control the distinct-Farey-frequency sum without hidden averaging or an absolute-value loss.
3. **[open] Parity/depth transition.** Explain how to distinguish primes from the numerous rough composites while keeping the modulus/period short enough for uniform local-density control.
4. **[open] Exceptional-zero/sign-sensitive correction.** Any route based on modern prime approximations must include the exceptional-character term rather than assuming it absent.
5. **[open] Finite-threshold closure.** Even a sufficiently-large theorem would need an effective threshold plus certified verification below it.

---

## 11. Final claim-status summary

- **[proved_lemma]** `S(N)=sum_q mu(q)^2c_q(N)/phi(q)^2` is absolutely convergent for each fixed `N` and equals the classical Euler product.
- **[proved_lemma]** For even `N`, `S(N)>=2C_2>0`.
- **[proved_lemma]** The primorial-divisor Ramanujan polynomial `P_z` factors exactly into the nonnegative Cramér rough-number model.
- **[proved_lemma]** Its convolution `C_z(N)` is an exact manifestly nonnegative main term, and for `z=c log N` with sufficiently small fixed `c`, `C_z(N)=N S(N)(1+o(1))` uniformly over even `N`.
- **[proved_lemma]** `R_Lambda(N)=C_z(N)+Err_z(N)` is an exact finite decomposition with no interchange issue.
- **[refuted]** Denominator-size Ramanujan truncation need not be nonnegative (`Lambda_3(6)=-1`).
- **[refuted]** Neither the finite-Ramanujan off-diagonal nor the Cramér exact error has a universal fixed sign.
- **[finite_verified]** The finite matched-frequency diagonal `D_N` was positive for all even `N<=2500` tested, but no theorem of all-`N` positivity was found.
- **[open]** No known or derived pointwise all-even-`N` bound makes `Err_z` smaller than the positive main term.
- **[open]** Binary Goldbach therefore remains unresolved by this route.
