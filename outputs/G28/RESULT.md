# G28 RESULT — Selberg/GPY positive weights and Goldbach parity

## Bottom line

**[open]** This task does not prove or disprove binary Goldbach.

**[proved_lemma]** In the Goldbach complement sequence, standard nonnegative Selberg/GPY quadratic divisor weights do not by themselves distinguish a prime complement from a two-large-prime complement. The obstruction is structural, not a tuning problem.

**[proved_lemma within the standard Maynard variational framework]** If one tries to use exactly the two Goldbach forms with Maynard's nonnegative quadratic weights, the variational constant satisfies `M_2 <= 2`. Since the prime-detection threshold is governed by `theta M_2/2` and any level of distribution has `theta<=1` (Elliott–Halberstam gives each fixed `theta<1`), the method cannot cross the threshold needed to force both forms prime.

**[literature]** The classical sieve parity problem says that type-I/divisibility information alone cannot in general detect primes. Friedlander–Iwaniec's asymptotic sieve breaks parity only by adding an extra Möbius-sensitive bilinear hypothesis. Chen's theorem reaches the corresponding Goldbach `prime + P_2` conclusion, illustrating the natural almost-prime endpoint.

**[refuted]** A tempting signed repair — truncate the exact Möbius/von-Mangoldt divisor identity near the square-root scale and infer primality from positivity — fails even pointwise on many composite complements and fails in finite Goldbach diagnostics.

**[conditional]** Signed/parity-sensitive weights could in principle detect prime complements if one can additionally prove strong Type-II/bilinear cancellation, schematically a uniform fixed-target estimate for Möbius/Liouville against shifted primes. Establishing such an estimate for every even target is the unresolved blocker; it is not supplied by ordinary Selberg/GPY positivity or prime distribution in arithmetic progressions.

## 1. What a Selberg weight sees in the Goldbach problem

Fix an even target `N` and encode complements by

`a_N(m) = 1_P(N-m)`, for `1 <= m <= N-2`.

Then for every divisor `d`,

`A_d(N) = sum_{d|m} a_N(m) = #{p <= N-2 prime : p == N (mod d)}`.

So the raw sieve data are exactly prime counts in arithmetic progressions.

For a truncated quadratic Selberg weight

`w_R(m) = (sum_{d|m, d<=R} lambda_d)^2 >= 0`,

expansion gives

`sum_m a_N(m) w_R(m)
 = sum_{d,e<=R} lambda_d lambda_e A_[d,e](N)`.

Thus the quadratic form uses congruence information at moduli up to `R^2`. Its square guarantees nonnegativity, but it does not make its support prime-only.

**[proved_lemma] Roughness threshold.** If `m<=N` has no prime factor below `z`, then

`Omega(m) <= floor(log N / log z)`.

Hence `z>N^(1/3)` forces `m` to have at most two prime factors, while `z>sqrt(N)` forces `m` to be prime (apart from `m=1`). This explains the natural gap between an almost-prime complement and a prime complement.

## 2. A pointwise parity obstruction for truncated divisor profiles

**[proved_lemma]** Any weight depending only on the vector `(1_{d|m})_{d<=R}` assigns the same value to every integer having no divisor in `(1,R]`. In particular, it cannot distinguish

- a prime `q>R`, from
- a semiprime `q_1 q_2` with both prime factors `>R`.

This includes arbitrary signed linear divisor sums and arbitrary nonnegative quadratic Selberg weights truncated at `R`.

When `4R^2<X`, Bertrand's postulate gives a prime `q in (R,2R)`, so `q^2<X` is a semiprime with exactly the same `d<=R` divisibility profile as a prime above `R`.

Maynard's standard asymptotic choice is `R=X^(theta/2-delta)`. For `theta<=1`, `R^2 <= X^(1-2delta)` for large `X`, so this indistinguishability persists throughout the distribution-compatible range.

This is already enough to rule out the hope that merely optimizing the divisor coefficients can turn a truncated Selberg/GPY weight into a pointwise primality detector.

## 3. Quantitative two-form obstruction: `M_2 <= 2`

Maynard's positive-weight mechanism considers

`S = sum_n (sum_{i=1}^k 1_P(L_i(n)) - rho) w_n`, with `w_n>=0`.

If `S>0`, some `n` has at least `floor(rho)+1` prime values among the forms.

For Goldbach there are only two relevant forms, formally

`L_1(n)=n`, `L_2(n)=N-n`,

with `n` restricted to a central interval so both values are positive. To force a Goldbach representation by this exact positivity/pigeonhole mechanism one must achieve `rho>1`.

In Maynard's notation, for a test function `F` supported on the simplex

`R_k={t_i>=0, sum t_i<=1}`,

let `I_k(F)` be the integral of `F^2` and `J_k^(i)(F)` the square of the fiber integral in coordinate `i`, integrated over the other coordinates. Define

`M_k = sup_F (sum_i J_k^(i)(F))/I_k(F)`.

For each fiber, Cauchy–Schwarz gives

`(int F dt_i)^2 <= (fiber length) int F^2 dt_i <= int F^2 dt_i`.

Therefore `J_k^(i)(F)<=I_k(F)`. For `k=2`,

`J_2^(1)+J_2^(2) <= 2 I_2`,

so

`M_2 <= 2`.

Maynard Proposition 4.2 makes the attainable prime count depend on `ceil(theta M_k/2)`. Consequently

`theta M_2/2 <= 1`

for every `theta<=1`. Under Elliott–Halberstam, one has every fixed `theta<1`, so the quantity is strictly below `1` in the limiting asymptotic setup. The two-form scheme therefore cannot force two prime values.

This does not prove impossibility for every imaginable nonnegative quadratic construction, but it rigorously blocks the standard Maynard/GPY variational family in the exact two-form Goldbach setting.

## 4. Classical parity model: identical divisor densities, opposite prime content

Let Liouville `lambda(n)=(-1)^Omega(n)` and define nonnegative sequences

`a_n^+ = 1 + lambda(n)`,
`a_n^- = 1 - lambda(n)`.

Using complete multiplicativity,

`sum_{d|n, n<=x} a_n^±
 = floor(x/d) ± lambda(d) L(x/d)`,

where `L(y)=sum_{m<=y} lambda(m)`.

The prime number theorem implies `L(y)=o(y)`. Hence for every fixed `epsilon>0`, uniformly for `d<=x^(1-epsilon)`, both sequences have the same divisibility density `x/d` up to relative `o(1)`.

But for every prime `q`, `lambda(q)=-1`, so

`a_q^+=0`, while `a_q^-=2`.

**[proved_lemma]** Thus arbitrarily accurate type-I/local divisor-density data can coexist with zero prime mass or doubled prime mass. Local congruence information alone cannot logically determine the prime count.

For the Goldbach complement sequence, improving the distribution of the first prime `p` in progressions improves exactly these type-I inputs. It does not supply the missing parity information about `N-p`.

## 5. Signed-weight attempts

### 5.1 Exact von Mangoldt identity

**[proved_lemma]** The exact identity

`Lambda(m) = - sum_{d|m} mu(d) log d`

gives

`R_Lambda(N) := sum_{p<=N-2, p prime} Lambda(N-p)`

`= - sum_{d<=N-2} mu(d) log d * #{p<=N-2 prime : p == N (mod d)}`.

This is genuinely parity-sensitive. A sufficiently strong positive lower bound for `R_Lambda(N)`, after subtracting prime powers of exponent at least two, would force a genuine prime complement.

The obstruction is the tail. The exact sum runs over all `d` up to the complement size with oscillating coefficients. Truncating at a distribution level `D` leaves a signed remainder that has no positivity bound. Bombieri–Vinogradov and Elliott–Halberstam control prime progressions over ranges of moduli, but they do not make this omitted Möbius-weighted tail absolutely small.

### 5.2 Liouville selector

If a preliminary sieve has restricted complements to squarefree `P_2` numbers, then

`(1-lambda(m))/2`

is exactly `1` on primes and `0` on semiprimes.

Algebraically, this solves the parity classification. Analytically, however, inserting it produces a new term such as

`sum_p lambda(N-p) W_R(N-p)`,

which is a fixed-target prime–Liouville correlation. That is new Type-II/parity-sensitive information, not something recoverable from the congruence counts `A_d(N)`.

### 5.3 Finite truncation test

A reproducible modest experiment is in `experiment_signed_weights.py`; exact output is in `experiment_signed_weights.txt`.

At `N=100000`:

- exact `sum_p Lambda(N-p) = 16970.343677`;
- truncating at `D=316=floor(sqrt(N))` gives `18042.770728`;
- 5511 composite complements nevertheless have positive truncated pointwise weight.

At `N=10000`, truncation at `D=100=sqrt(N)` gives a signed sum larger than the exact sum and 775 positive-weight composite complements.

**[refuted]** Therefore “truncate the Möbius/von-Mangoldt identity near `sqrt(N)` and infer a prime complement from positivity” is false.

## 6. What actually breaks parity in the literature

**[literature]** Friedlander–Iwaniec's 1998 `Asymptotic sieve for primes` adds a bilinear hypothesis `(B)` involving Möbius factors to the classical sieve hypotheses. Their Theorem 1 then gives an asymptotic prime-detection formula. The paper explicitly explains that the classical remainder hypothesis `(R)` alone cannot capture primes even with level `D(x)=x^(1-epsilon)`, while `(B)` is the new ingredient that breaks parity.

For the Goldbach complement sequence `a_m=1_P(N-m)`, their bilinear input becomes schematically

`sum_m | sum_{n in a dyadic range} gamma(n) mu(mn) 1_P(N-mn) |` small.

**[conditional]** A uniform estimate of this strength, with the necessary local factors and with `N` moving over every even target, is the sort of extra analytic input that could turn sieve density into actual prime-complement detection.

**[open]** No such uniform Goldbach-specific bilinear estimate is proved here. Establishing it is the unresolved parity-breaking blocker.

## 7. Stress tests

- **Hidden averaging:** average-over-moduli distribution does not automatically give fixed-target parity cancellation. Average-over-target Goldbach results would also not imply every even `N` without eliminating exceptional targets.
- **Parity:** independently detected by the Liouville twin model, large-prime/large-semiprime divisor-profile identity, and the `M_2<=2` Maynard bound.
- **Uniformity:** GPY/Maynard normally fix their tuple while the scale grows. Goldbach has a moving form `N-n` and requires a statement uniform in every large even target.
- **Sign:** nonnegative weights allow an existential conclusion only for the property explicitly inserted into the positive bracket. Signed truncations lose that monotonicity.
- **Convergence/tails:** the exact von Mangoldt divisor identity is finite; the problem is not convergence but control of the signed omitted tail after truncation.
- **Prime powers:** `Lambda` detects prime powers as well as primes. Exponent `>=2` complements must be subtracted in any genuine proof.
- **Local factors:** moduli sharing factors with `N` must be separated and contribute the usual Goldbach singular-series factors. A positive singular series is not itself a lower bound for the actual representation count.
- **Finite exceptions:** even a proof for all sufficiently large even `N` would need a separate finite verification. No such finite verification is part of G28.

## 8. Unresolved blockers

1. **[open] Fixed-target parity cancellation.** Prove a strong Möbius/Liouville correlation estimate against `1_P(N-m)` or a comparable bilinear form, uniformly for every sufficiently large even `N`.
2. **[open] Uniform moving-form asymptotics.** Any imported GPY/Maynard/Friedlander–Iwaniec machinery must be made uniform in the target-dependent form `N-n` and its local factors.
3. **[open] Full lower-bound bookkeeping.** A successful parity-sensitive asymptotic must dominate prime-power errors and all analytic remainder terms with a positive margin.
4. **[open] Finite range.** After an asymptotic theorem, remaining even targets must be verified separately.

No `candidate_breakthrough` is claimed.

## 9. Primary references

1. Daniel A. Goldston, János Pintz, Cem Y. Yıldırım, **“Primes in tuples I,”** *Annals of Mathematics* 170 (2009), no. 2, 819–862. DOI: `10.4007/annals.2009.170.819`. arXiv: `math/0508185`. Journal: `https://annals.math.princeton.edu/2009/170-2/p10`. Relevant: Section 3, equations (3.5)–(3.10), Theorem 2.
2. James Maynard, **“Small gaps between primes,”** *Annals of Mathematics* 181 (2015), no. 1, 383–413. DOI: `10.4007/annals.2015.181.1.7`. Official PDF: `https://annals.math.princeton.edu/wp-content/uploads/annals-v181-n1-p07-p.pdf`. Relevant: equations (2.1)–(2.4), Proposition 4.1, Proposition 4.2.
3. John Friedlander, Henryk Iwaniec, **“Asymptotic sieve for primes,”** *Annals of Mathematics* 148 (1998), no. 3, 1041–1065. DOI: `10.2307/121035`. arXiv: `math/9811186`. Annals: `https://annals.math.princeton.edu/articles/13036`. Relevant: hypothesis `(B)`, Theorem 1 / equation (1.17), and the discussion immediately after Theorem 1.
4. John Friedlander, Henryk Iwaniec, **“Using a parity-sensitive sieve to count prime values of a polynomial,”** *PNAS* 94 (1997), no. 4, 1054–1058. DOI: `10.1073/pnas.94.4.1054`. Open article: `https://pmc.ncbi.nlm.nih.gov/articles/PMC19742/`.
5. Jing-Run Chen, **“On the representation of a larger even integer as the sum of a prime and the product of at most two primes,”** *Scientia Sinica* 16 (1973), 157–176. DOI: `10.1360/YA1973-16-2-157`.

## Final assessment

**[proved_lemma / literature synthesis]** Nonnegative quadratic Selberg/GPY weights are excellent concentration devices, but in the binary Goldbach problem they do not supply the parity information needed to distinguish a prime complement from a two-large-prime complement. The standard two-form Maynard framework is quantitatively blocked by `M_2<=2`, and more generally classical type-I sieve information is parity-blind.

**[conditional / open]** A signed weight becomes genuinely prime-sensitive only when accompanied by a new Möbius/Type-II cancellation theorem. That is the correct direction for breaking the barrier, but proving the required fixed-target uniform estimate remains essentially the unsolved analytic core rather than a consequence of the sieve weights themselves.
