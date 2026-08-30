# G14 Research Trace

Chronological trace for `goldbach-g14-260828`.

## 2026-08-28 — initialization

- Started fresh Local Shell durable session `s_9168247e25f4bec376cb9530`, active run `r_5336a655f4e41f7c2f75529b`.
- Bound it to LWS child `goldbach-g14-260828` from the LWS repository.
- Started Goal-mode plan `263736b108324476841157093a19d300`.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G14.md`. Write scope is only `outputs/G14/`; local Lean compilation is forbidden.
- Objective: analyze exact Euler/Ramanujan representations of the binary Goldbach singular series and whether `r_2(N)` can be decomposed into a manifestly positive main term plus a genuinely pointwise-controlled error.
- Initial hazard list to stress-test: conditional vs absolute convergence of Ramanujan expansions; illegal interchange of infinite sums/integrals; parity obstruction; uniformity in `N`; sign of remainder; finite exceptions; confusion between weighted Goldbach `R(N)=sum_{m+n=N} Lambda(m)Lambda(n)` and unweighted prime-pair count `r_2(N)`.

## First mathematical setup

For even `N`, the classical Hardy–Littlewood singular series is expected to be

`S(N) = 2 C_2 prod_{p|N, p>2} (p-1)/(p-2)`, where `C_2 = prod_{p>2} p(p-2)/(p-1)^2`.

A standard Ramanujan-series candidate is

`S(N) = sum_{q>=1} mu(q)^2 / phi(q)^2 * c_q(N)`,

with `c_q(N)` the Ramanujan sum. This identity must be checked carefully: local Euler factors, parity (`q=2`), and convergence mode all matter. The series is not absolutely convergent uniformly by the crude bound `|c_q(N)| <= (q,N)`, so any product/sum interchange requires a more precise argument (e.g. fixed-N factorization over squarefree q plus control of tails, or a justified summation method).

## 2026-08-28 — correction: fixed-N absolute convergence is actually available

The initialization note was deliberately cautious but too pessimistic about the classical singular-series series. For fixed `N`, the series

`sum_q mu(q)^2 c_q(N)/phi(q)^2`

**is absolutely convergent.** Reason: only squarefree `q` occur, and the coefficient is multiplicative in `q`. For a prime `p`,

- if `p | N`, then `c_p(N)=p-1`, so the absolute local increment is `1/(p-1)`;
- if `p ∤ N`, then `c_p(N)=-1`, so the absolute local increment is `1/(p-1)^2`.

Only finitely many primes divide fixed `N`, while `sum_p 1/(p-1)^2 < infinity`. Hence

`sum_q mu(q)^2 |c_q(N)|/phi(q)^2 = prod_p (1 + mu(p)^2 |c_p(N)|/phi(p)^2) < infinity`.

This fully justifies rearrangement into the Euler product for each fixed `N`. What fails is **uniform absolute convergence with an N-independent trivial majorant**: primes dividing `N` contribute the larger local factor `1+1/(p-1)`, so any uniform tail estimate needs explicit dependence on the prime divisors of `N`.

A useful quantitative fixed-N tail bound follows by writing squarefree `q=ab`, where `a=(q,rad(N)) | rad(N)` and `(b,N)=1`. Then `|c_q(N)|=phi(a)` and

`mu(q)^2 |c_q(N)|/phi(q)^2 = 1/(phi(a) phi(b)^2)`.

For any fixed `0<delta<1`, Rankin's trick gives

`sum_{b>Y} mu(b)^2/phi(b)^2 <= Y^{-delta} prod_p (1+p^delta/(p-1)^2) = O_delta(Y^{-delta})`,

because the prime-factor logarithm is `O(sum_p p^{delta-2})`. Therefore

`sum_{q>Q} mu(q)^2 |c_q(N)|/phi(q)^2 = O_delta(Q^{-delta} * sum_{a|rad(N)} a^delta/phi(a))`.

This is enough to make all fixed-N Euler/Ramanujan interchanges rigorous, while clearly displaying the non-uniform arithmetic factor.

## Euler product and positivity

Absolute convergence yields

`S(N)=prod_p (1+c_p(N)/(p-1)^2)`.

For odd `N`, the `p=2` factor is zero. For even `N`, the `p=2` factor is `2`, and for `p>2`

- `p∤N`: factor `1-1/(p-1)^2 = p(p-2)/(p-1)^2`;
- `p|N`: factor `1+1/(p-1)=p/(p-1)`.

Thus

`S(N)=2 C_2 prod_{p|N,p>2} (p-1)/(p-2)`, `C_2=prod_{p>2}(1-1/(p-1)^2)`.

So for every even `N`, `S(N)>0` and in fact `S(N)>=2 C_2`. The singular series itself therefore already has a manifestly positive factorization; the hard issue is not positivity of `S(N)` but proving a pointwise remainder smaller than `N S(N)` for the true Goldbach convolution.

## Literature checkpoint 1

Primary/current source checked: Gautami Bhowmik and Lasse Grimmelt, **“The exceptional set of the Goldbach problem”**, arXiv:2607.27282v2 (initial 29 July 2026; v2 listed 31 July / updated metadata 13 Aug 2026). Relevant equations in the accessible HTML rendering: (6) truncated Ramanujan model `Lambda_R`; (9) truncated singular series; (10) the Euler product; §4.2 equation giving the individual-major-arc asymptotic; Theorem 9 / equation (40) for Pintz's explicit major-arc formula; equations (36)–(39) for generalized singular series and their bounds. URL: https://arxiv.org/abs/2607.27282 .

Important content: their §2 explicitly warns that the **truncated sum** `Lambda_R(n)=sum_{q<=R} mu(q)c_q(n)/phi(q)` cannot in general be replaced by the naive prime Euler product, even though both ingredients are multiplicative. In contrast, the singular-series coefficients are squared and have enough decay for the infinite series/product to converge rigorously. Their §4.2 states that major arcs alone recover `N S(N)` with exponentially small error for every individual `N`; the unresolved obstacle is the minor-arc contribution.

Primary peer-reviewed source checked: Maurizio Laporta, **“On Ramanujan expansions and primes in arithmetic progressions”**, Abh. Math. Semin. Univ. Hambg. 94 (2024), 209–224, published 23 Aug 2024, DOI 10.1007/s12188-024-00282-4, arXiv:2204.01581. Theorem 1 assumes a Delange-type convergence condition (equation (8)); under it, the discrepancy `Delta(N,h)` is `O_epsilon((N+h)^epsilon)`. Remark 2 explicitly says this Delange hypothesis implies the Hardy–Littlewood twin-prime conjecture, and that the needed cancellation `Delta(N,2k)=o(N)` is not known unconditionally. This is a useful warning against treating Ramanujan-expansion interchange/correlation steps as automatic.

Historical caution: Maurizio Laporta, arXiv:2006.04547 (2020), originally titled **“The Hardy-Littlewood conjectures on the twin primes and the binary Goldbach problem are true”**. Current author-provided metadata describes it as a failed attempt and points to a fatal error in Lemma 1. Therefore it is not evidence for a proof; it is evidence that finite-Ramanujan manipulations can conceal a decisive convergence/correlation gap.

## 2026-08-28 — exact finite Ramanujan decomposition of the weighted Goldbach convolution

I switched from the infinite formal Ramanujan series for `Lambda` to the finite **incomplete von Mangoldt** identity, which avoids every convergence/interchange issue at this stage.

For fixed `N`, define

`Lambda_N(x) := - sum_{d|x, d<=N} mu(d) log d`.

Using the elementary Ramanujan identity

`sum_{q|d} c_q(x) = d * 1_{d|x}`,

we get the exact finite expansion

`Lambda_N(x) = sum_{q<=N} A_N(q) c_q(x)`

with

`A_N(q) := - sum_{d<=N, q|d} mu(d) log d / d`.

Equivalently, for squarefree `q`,

`A_N(q) = -mu(q)/q * sum_{m<=N/q, (m,q)=1} mu(m) log(qm)/m`,

and `A_N(q)=0` for nonsquarefree `q`. Since `x<=N` implies all divisors of `x` are `<=N`, one has the exact equality `Lambda_N(x)=Lambda(x)` for `1<=x<=N`.

Hence the weighted binary Goldbach convolution

`R(N) := sum_{n=1}^{N-1} Lambda(n)Lambda(N-n)`

has the completely finite identity

`R(N)=sum_{q,r<=N} A_N(q)A_N(r) K_{q,r}(N)`

where

`K_{q,r}(N):=sum_{n=1}^{N-1} c_q(n)c_r(N-n)`.

Now expand each Ramanujan sum as a sum over reduced rational frequencies. Equality of two reduced frequencies `a/q = b/r (mod 1)` forces `q=r` and `a=b`. Separating these matched frequencies gives the exact decomposition

`R(N)=D_N+E_N`,

`D_N := (N-1) sum_{q<=N} A_N(q)^2 c_q(N)`,

and

`E_N := sum_{(q,a)!=(r,b)} A_N(q)A_N(r) e(bN/r) G_{N-1}(a/q-b/r)`,

where `a (mod q), b (mod r)` run over reduced residue classes and

`G_M(theta)=sum_{n=1}^M e(n theta)`.

This is an exact identity of finite sums. No infinite Ramanujan expansion, limit interchange, or summability convention is present. The diagonal `D_N` is the natural finite analogue of the Hardy--Littlewood singular-series contribution because, for each fixed `q`, standard PNT/Mobius cancellation gives `A_N(q) -> mu(q)/phi(q)` as `N -> infinity` (with `q` fixed). Crucial warning: this fixed-`q` convergence is not uniform up to `q=N`, so one may not replace all `A_N(q)` by `mu(q)/phi(q)` inside the full diagonal without a new uniform estimate.

### Interpretation as a periodic autocorrelation

Let `L=lcm(1,...,N)`. Orthogonality of reduced rational frequencies gives

`(1/L) sum_{x=1}^L Lambda_N(x)Lambda_N(x+N) = sum_{q<=N} A_N(q)^2 c_q(N)`.

Thus `D_N/(N-1)` is a full-period autocorrelation of the periodic arithmetic function `Lambda_N`. This representation is exact but **not manifestly positive**, because an autocorrelation at a nonzero shift need not be nonnegative.

## 2026-08-28 — finite stress tests of the exact decomposition

Scripts/data saved inside the allowed output directory:

- `experiment_ramanujan.py` and `experiment_ramanujan.txt`;
- `experiment_diagonal_stress.py` and `experiment_diagonal_stress.txt`.

These are falsification-oriented finite checks only.

1. For every even `4<=N<=300`, direct evaluation found `D_N>0`.
2. Extending to every even `N<=2500` still found no negative `D_N`. This is only `[finite_verified]` evidence; no proof of positivity for all even `N` follows.
3. The off-diagonal remainder definitely has **no fixed sign**: for even `N<=2500`, it was positive for 575 values and negative for 674 values. Already `N=16` gives `D_N≈8.49272`, `E_N≈+9.61763`, while `N=284` gives `D_N≈494.116`, `E_N≈-157.507`. Therefore any proposed shortcut `E_N>=0` or `E_N<=0` is `[refuted]` by explicit finite examples.
4. On the small range tested, `|E_N|` can be a substantial fraction of the diagonal/main scale (at `N=16`, `|E_N|/D_N>1`). Thus even if `D_N` were proved positive, a pointwise lower bound for `R(N)` would still require a nontrivial lower bound on `E_N`.

### Failed positivity proof for the diagonal

A tempting route was: prove `Lambda_N(x)>=0` for all `x`, then hope the periodic autocorrelation is nonnegative. The premise is false. A direct exact check gives

`Lambda_10(30) = -log 2 < 0`.

Indeed, truncating the divisor identity for `Lambda` can destroy positivity away from the interval `x<=N`. This route is `[refuted]`. Even global nonnegativity would not by itself force every nonzero-shift autocorrelation positive, so there were two separate logical hazards here.

### Off-diagonal Farey-spacing obstacle

The geometric factor satisfies

`|G_{N-1}(theta)| <= min(N-1, 1/(2||theta||))`.

For distinct reduced fractions with denominators `q,r<=N`, the spacing can be as small as `1/(qr)`, i.e. order `N^-2`. Therefore a termwise absolute bound sees factors as large as `N`; summing over all Farey frequencies destroys the desired `o(N)` scale. Any useful control must exploit cancellation/orthogonality across many off-diagonal pairs. This is the same structural role played by minor-arc/large-sieve estimates in the circle method. Truncating to `q,r<=Q<<N` improves spacing but creates a tail whose pointwise control is precisely the nonuniform approximation problem one was trying to avoid.

## Shared-note cross-check

I read only the already-completed `G01`, `G03`, and `G06` result notes because they directly overlap this route. They independently identify the same global obstruction in modern language: the classical singular series is positive, but current Goldbach formulas leave either a pointwise-uncontrolled minor-arc term, a generalized-singular-series/zero term with possible adverse sign, or an exceptional set. This G14 finite-Ramanujan decomposition does not evade that obstruction; it repackages it as the off-diagonal Farey-frequency sum `E_N`.

## 2026-08-28 — literature checkpoint 2: finite Ramanujan expansions are legitimate, correlation cancellation is not automatic

Primary peer-reviewed source rechecked in full text:

- Maurizio Laporta, **“On Ramanujan expansions and primes in arithmetic progressions”**, *Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg* 94 (2024), 209–224; published 23 Aug 2024; DOI `10.1007/s12188-024-00282-4`; arXiv `2204.01581`.
- Equations (4)–(6) give exactly the incomplete-von-Mangoldt identity used above: `sum_{q|m} c_q(n)=m 1_{m|n}`, the finite expansion of `Lambda_N`, and `hat Lambda_N(q)=-mu(q)/q sum_{d<=N/q,(d,q)=1} mu(d)log(dq)/d`, with the general bound `<< (log N)^2/q`.
- Theorem 1 assumes convergence of its Delange series (8) and then proves `Delta(N,h)<<_eps(N+h)^eps`.
- Remark 2, equations (10) and surrounding text, says this hypothesis implies the Hardy--Littlewood twin-prime conjecture and that the needed cancellation `Delta(N,2k)=o(N)` is not known unconditionally.

Decision: finite Ramanujan algebra itself is safe. The dangerous step is not the finite expansion but any claim that the resulting correlation/off-diagonal discrepancy is automatically small. Laporta's theorem makes that distinction explicit.

Primary finite-expansion background also checked:

- Giovanni Coppola, M. Ram Murty, Biswajyoti Saha, **“Finite Ramanujan expansions and shifted convolution sums of arithmetical functions”**, arXiv:1612.03136 (9 Dec 2016), later *J. Number Theory* (2017), DOI `10.1016/j.jnt.2016.10.011`.
- Giovanni Coppola, M. Ram Murty, **“Finite Ramanujan expansions and shifted convolution sums of arithmetical functions, II”**, arXiv:1705.07193 (19 May 2017), *J. Number Theory* 185 (2018), 16–47, DOI `10.1016/j.jnt.2017.09.022`.

These support using finite Ramanujan expansions as an exact algebraic device; Part II explicitly discusses heuristic shifted-convolution formulae, so it is not a license to infer a pointwise Goldbach asymptotic.

## 2026-08-28 — a genuinely manifestly positive exact main piece via the Cramér rough-number model

The finite diagonal `D_N` is not manifestly positive. A better answer to the task's requested shape comes from the nonnegative Cramér model.

Fix a sifting threshold `P` and let

`W := prod_{p<P} p`,  `kappa := prod_{p<P}(1-1/p)^(-1)=W/phi(W)`,

`r_P(n):=kappa * 1_{(n,W)=1}`.

This is nonnegative. Define its exact Goldbach convolution

`C_P(N):=sum_{n=1}^{N-1} r_P(n) r_P(N-n) >=0`.

Let `F_P(n):=Lambda(n)-r_P(n)`. Then the **exact finite identity**

`R(N)=C_P(N)+2 sum_{n<N} r_P(n)F_P(N-n)+sum_{n<N}F_P(n)F_P(N-n)`

holds. Thus we have a literal `manifestly positive main piece + exact error` decomposition with no convergence issue.

### Exact local density of the positive piece

Over one complete residue system modulo `W`, the number of residues `a` for which both `(a,W)=1` and `(N-a,W)=1` is, for even `N`,

`A_W(N)=prod_{p<P,p|N}(p-1) * prod_{p<P,p∤N}(p-2)`.

(The `p=2` local count is `1`, since `2|N`.) Consequently

`(A_W(N)/W) * kappa^2 = S_{<P}(N)`,

where

`S_{<P}(N)=prod_{p<P,p|N} p/(p-1) * prod_{p<P,p∤N} p(p-2)/(p-1)^2`

is the finite positive Euler product. This is exactly the same local factor pattern as the Hardy--Littlewood singular series.

Writing `M=N-1`, complete periods give the rigorous lower bound

`C_P(N) >= floor(M/W) * A_W(N) * kappa^2 = floor(M/W) W S_{<P}(N)`.

Hence, whenever `W <= (N-1)/2`,

`C_P(N) >= (N-1-W) S_{<P}(N) >= ((N-1)/2) S_{<P}(N)`.

Moreover, for every even `N`, `S_{<P}(N)>=2 C_2`, because replacing any baseline nondivisor factor by the divisor factor only increases the product and a finite baseline product is larger than its infinite limit. Therefore

`C_P(N) >= (N-1) C_2`

whenever `W <= (N-1)/2`.

This is `[proved_lemma]`: the Cramér-model main piece can be made explicitly, uniformly, linearly positive for every even `N` while allowing `P` to grow subject only to the primorial condition.

### Why this does not prove Goldbach

All difficulty moves into

`Err_P(N)=2(r_P*F_P)(N)+(F_P*F_P)(N)`.

To conclude `R(N)>0`, one needs `Err_P(N)>-C_P(N)` for every even `N`, i.e. a genuinely pointwise one-sided bound on the prime-vs-rough discrepancy. This is not supplied by the positivity or local Euler factors.

## Literature checkpoint 3: modern Cramér approximation gets very close structurally, but not pointwise enough

Primary current source:

- Lasse Grimmelt and Joni Teräväinen, **“The Exceptional Set in Goldbach's Problem with two Chen Primes”**, arXiv:2508.16400v2, submitted 22 Aug 2025, revised 29 Jul 2026; arXiv DOI `10.48550/arXiv.2508.16400`.
- Equation (1.6) defines exactly `r_P(n)=prod_{p<P}(1-1/p)^(-1) 1_{p∤n}` and calls it the normalised indicator of `P`-rough integers.
- Their general approximation relation in §1.2.1 is explicitly designed to be negligible only outside a **power-saving exceptional set**, not for every target.
- Theorem 7.9 (“Fourier-approximating primes by Cramér”), under `exp(sqrt(log N)) <= R^40 <= P <= N^(1/5)`, gives in the no-exceptional-zero case equation (7.21): `||Lambda^* - r_P - E||_infty^hat << N R^(-1/3)`, plus the pointwise auxiliary bound (7.22). In the exceptional-zero case, equation (7.23) replaces the base model by `r_P(n)(1-n^(beta~-1) chi~(n))` (up to the stated sign convention for `E`). The base exceptional-zero factor is itself nonnegative because `|chi~(n)|<=1` and `0<n^(beta~-1)<=1`.

The structural message is favorable: a state-of-the-art paper deliberately constructs a nonnegative rough-number approximation to primes. But its approximation framework still targets an exceptional-set conclusion.

### Crude pointwise Fourier-norm stress test

Suppose on an interval of length `~N` we know only

`||hat F||_infty <= N R^(-1/3)`

for `F=Lambda-r_P-E`. For a single convolution coefficient,

`|(F*g)(N)| <= ||hat F||_infty ||hat g||_1 <= ||hat F||_infty ||g||_2`.

For the Cramér model, `||r_P||_2` is naturally of size about `sqrt(N kappa)` (up to boundary effects), hence the crude estimate has scale

`N^(3/2) R^(-1/3) sqrt(kappa)`.

To make this `o(N)` by this norm argument alone would require roughly `R^(1/3) >> N^(1/2)`, i.e. `R >> N^(3/2)`. But Theorem 7.9 has `R^40<=P<=N^(1/5)`, hence `R<=N^(1/200)`. Therefore its Fourier supremum bound is nowhere near sufficient for a direct all-`N` coefficient estimate by Cauchy/Parseval.

This is a `[proved_lemma]` about the **crude norm route**, not a theorem that no structured argument can improve it. Grimmelt--Teräväinen obtain useful exceptional-set results precisely by exploiting more structure and averaging rather than this worst-case coefficient bound.

## 2026-08-28 — prime-support (primorial-divisor) Ramanujan truncation preserves positivity exactly

This is the cleanest Euler/Ramanujan structural observation of G14.

Let `z>2`, `W_z=prod_{p<z}p`, and define the finite Ramanujan polynomial

`P_z(n):=sum_{q|W_z} mu(q)c_q(n)/phi(q)`.

Because the divisor set `q|W_z` is the full Boolean cube of the primes `<z`, multiplicativity gives an **exact**, not asymptotic, factorisation

`P_z(n)=prod_{p<z}(1-c_p(n)/(p-1))`.

For each prime `p<z`, the local factor is `0` if `p|n` and `p/(p-1)` otherwise. Hence

`P_z(n)= (W_z/phi(W_z)) * 1_{(n,W_z)=1} = r_z(n) >=0`.

This explains precisely why denominator truncation and prime-support truncation behave differently:

- `Lambda_R(n)=sum_{q<=R} mu(q)c_q(n)/phi(q)` cuts the divisor lattice by **size** and is not closed under multiplying allowed primes, so it does not equal the corresponding Euler product in general.
- `P_z(n)=sum_{q|W_z} ...` keeps every squarefree product of the chosen primes, so the Euler product is exact and positivity is automatic.

Bhowmik--Grimmelt 2026, equations (2.6)–(2.7), explicitly warn that the `q<=R` sum cannot in general be replaced by the prime Euler product. A tiny reproducible counterexample from `experiment_truncated_model.py` is

`Lambda_3(6)=1 + [mu(2)c_2(6)/phi(2)] + [mu(3)c_3(6)/phi(3)] = 1-1-1 = -1`,

whereas the complete prime-support product for primes `2,3` is exactly `0` at `n=6`.

Thus the positivity-preserving finite Ramanujan approximation is not the usual magnitude truncation; it is the primorial-divisor truncation.

### Exact complete-period convolution identity

Ramanujan orthogonality on a complete period `W_z` gives

`(1/W_z) sum_{a mod W_z} P_z(a)P_z(N-a)`
`= sum_{q|W_z} mu(q)^2 c_q(N)/phi(q)^2`
`=: S_z(N)`.

The right side factors exactly as

`S_z(N)=prod_{p<z}(1+c_p(N)/(p-1)^2)`.

For even `N`, every local factor is positive. Hence the **finite singular series** `S_z(N)` is manifestly positive both as an Euler product and as the average of a product of nonnegative functions.

This gives a rigorous finite bridge:

`positive rough-number model  <->  primorial-divisor Ramanujan polynomial  <->  finite singular Euler product`.

No convergence or interchange is involved anywhere in this finite identity.

### Uniform asymptotic relation to the full singular series

Choose `z=c log N` with a sufficiently small fixed `c>0`. A standard Chebyshev bound `theta(z)=sum_{p<=z}log p=O(z)` allows `c` to be chosen so that `W_z=exp(theta(z)) <= N^alpha` for some fixed `alpha<1` and all sufficiently large `N`.

For even `N`, the omitted Euler tail satisfies

`|log(S(N)/S_z(N))|`
`<= O(sum_{p>=z}1/p^2) + O(sum_{p|N,p>=z}1/p)`
`<= O(1/z) + O(log N/(z log z))`.

The second bound uses that the number of distinct prime divisors of `N` that are at least `z` is at most `log N/log z`. With `z=c log N`, this is `O(1/log log N)`. Hence, uniformly over even `N`,

`S_z(N)=S(N)(1+O(1/log log N))`.

On the interval `1<=n<=N-1`, counting complete `W_z`-periods gives

`C_z(N):=sum_{n<N}P_z(n)P_z(N-n)`
`=N S_z(N) + O(kappa_z^2 W_z + S_z(N))`,

where `kappa_z=W_z/phi(W_z)`. Since `kappa_z` grows only polylogarithmically (Mertens; even a crude elementary bound suffices here) and `W_z<=N^alpha`, the boundary error is `o(N)`. Therefore

`C_z(N)=N S(N)(1+o(1))`

**uniformly for even `N`**, while `C_z(N)` is termwise nonnegative.

Status: `[proved_lemma]`, using only standard Chebyshev/Mertens-type estimates for the final uniform asymptotic. This is a genuine manifestly positive main piece of the correct Hardy--Littlewood scale. It still does not control the exact difference `R(N)-C_z(N)`.

## 2026-08-28 — convergence/interchange stress test against the Ramanujan--Wiener--Khintchine literature

Two older primary sources make the exact logical hazard unusually explicit:

- H. Gopalakrishna Gadiyar and Ramanathan Padma, **“Ramanujan-Fourier series and the conjecture D of Hardy and Littlewood”**, *Czechoslovak Mathematical Journal* 64 (2014), no. 1, 251–267, DOI `10.1007/s10587-014-0098-5`, URL `https://dml.cz/handle/10338.dmlcz/143964`. The authors label their derivation heuristic and state that its failure is the lack of justification for interchanging certain limits.
- John Washburn, **“Abel Summation of Ramanujan-Fourier Series”**, arXiv:`1309.2716`, URL `https://arxiv.org/abs/1309.2716` (submitted 11 Sep 2013; later revisions). Theorem 2 inserts an Abel factor `z^q`, `0<z<1`, to obtain uniform convergence. Theorem 3 proves an **Abel-summed** Wiener--Khintchine-type relation for pointwise convergent Ramanujan-Fourier expansions. In §4 it applies this to `(phi(n)/n)Lambda(n)=sum_q mu(q)c_q(n)/phi(q)`.

This does not yield the ordinary unsmoothed, finite-`N`, pointwise Goldbach correlation. The order of operations is crucial: first regularise with `z<1`, then take an averaged `N->infinity` limit, then `z->1^-`. None of those operations licenses a lower bound for one specified even integer.

Historical primary source:

- H. Gopalkrishna Gadiyar and R. Padma, **“Ramanujan–Fourier series, the Wiener–Khintchine formula and the distribution of prime pairs”**, *Physica A* 269 (1999), 503–510, DOI `10.1016/S0378-4371(99)00171-5`. Its abstract describes the evidence as “experimental”.

Additional cautionary source:

- Maurizio Laporta, arXiv:`2006.04547`, **“The Hardy-Littlewood conjectures on the twin primes and the binary Goldbach problem are true”** (submitted 4 Jun 2020), URL `https://arxiv.org/abs/2006.04547`. The current author-provided description explicitly calls it a failed attempt and identifies a fatal mistake in Lemma 1. This is not used as mathematical evidence; it is a concrete warning that finite-Ramanujan correlation arguments can conceal a decisive invalid step.

Decision: G14 will use only (i) absolutely convergent fixed-`N` singular-series identities, or (ii) finite Ramanujan polynomials where every interchange is finite. Abel/averaged identities are recorded as literature but will not be upgraded to pointwise statements.

## Small correction to the positive-model asymptotic proof

The previous checkpoint invoked Mertens only for convenience. It is unnecessary. The elementary telescoping bound

`kappa_z=prod_{p<z} p/(p-1) <= prod_{2<=m<z} m/(m-1) < z`

already gives `kappa_z^2 W_z <= z^2 N^alpha=o(N)` once `W_z<=N^alpha`, `alpha<1`. Thus the uniform positive-main asymptotic needs only a standard Chebyshev upper bound `theta(z)=O(z)`, not Mertens' theorem.

## 2026-08-28 — sign stress test for the exact positive Cramér decomposition

`experiment_cramer_error.py` chooses, for each even `N<=1000`, the largest initial primorial `W` built greedily from `2,3,5,...` that still satisfies `W<=(N-1)/2`, forms the exact positive convolution `C_z(N)`, and compares it with the exact weighted Goldbach convolution `R(N)`.

Among 498 even targets `6<=N<=1000`, the exact error `R(N)-C_z(N)` was positive 164 times and negative 334 times; there were no zeros at floating precision. Examples:

- `N=16`, `W=6`: `C_z=18`, `R≈18.1103515`, error `≈+0.1103515`;
- `N=14`, `W=6`: `C_z=27`, `R≈12.5915773`, error `≈-14.4084227`.

Status: `[refuted]` for either universal sign conjecture `R-C_z>=0` or `R-C_z<=0`. This is finite evidence only for sign-indefiniteness; the explicit examples themselves rigorously refute a universal sign statement once evaluated exactly/symbolically if desired (the displayed decimals come from logarithms of small primes).

## Sieve-depth tradeoff

The positive model also makes the classical parity/depth obstruction transparent.

- If `z` is only `~c log N`, then `W_z` is short enough that complete-period counting proves `C_z(N)~N S(N)` uniformly, but `z`-rough integers below `N` include many composites. The discrepancy `Lambda-P_z` must distinguish primes from those rough composites.
- If `z>sqrt(N)`, then every `z`-rough integer `1<n<N` is prime, so the positive model's support has essentially become the prime set itself. But now `W_z=prod_{p<z}p` is vastly larger than the interval; the complete-period/local-density argument gives no existence information. Proving the needed lower bound at that depth is effectively the original problem.
- Intermediate `z>N^(1/3)` leaves at most semiprime-type rough composites, aligning with why Chen-type/sieve results can approach but not cross the two-prime parity barrier pointwise.

This is not a formal impossibility theorem, but it identifies the exact tradeoff that any pointwise error argument must beat.

## Prime powers and the distinction between weighted and unweighted Goldbach

Throughout G14, `R(N)=sum_{n<N}Lambda(n)Lambda(N-n)` is the weighted convolution. Positivity of `R(N)` alone does **not** logically force a prime+prime representation, because a representation could involve proper prime powers.

However, the total weighted contribution from representations in which at least one summand is a proper prime power is

`O(sqrt(N) (log N)^2)`:

there are `O(sqrt N)` proper prime powers up to `N`, and each pair has weight at most `(log N)^2`. Therefore any pointwise lower bound `R(N)>=delta N` with fixed `delta>0` for all sufficiently large even `N` would imply an actual prime+prime representation for all sufficiently large `N`; only finitely many smaller cases would remain. This finite-exception conversion must be included in any claimed proof.

## Final stress-test checklist before synthesis

- **Parity:** passed for the main terms. The `p=2` singular factor is zero for odd `N`, equals `2` for even `N`. G14 makes no claim for odd targets.
- **Hidden averaging:** the fixed-`N` singular-series Euler product and the primorial-divisor identities are pointwise/finite. The modern minor-arc and transference estimates cited from the literature are explicitly average/exceptional-set statements and are not promoted to all-`N` bounds.
- **Uniformity:** fixed-`N` absolute convergence is separated from uniform-in-`N` estimates. The `z=c log N` comparison `S_z(N)/S(N)=1+O(1/log log N)` was checked with explicit dependence on large prime divisors of `N`.
- **Sign:** `S(N)` and `C_z(N)` are positive for even `N`; both the finite-Ramanujan off-diagonal `E_N` and the Cramér exact error `R-C_z` have both signs in explicit tests. No sign claim is made for them.
- **Convergence/interchange:** infinite singular series is absolutely convergent for fixed `N`; the two exact model decompositions use only finite sums. Ordinary unsmoothed Wiener--Khintchine/Ramanujan limit interchange is not used.
- **Finite exceptions:** unresolved because no universal pointwise error bound was obtained. Even a future linear weighted lower bound would still require subtracting prime-power contamination and checking a finite initial range.
- **Exceptional zeros:** current Cramér-model literature includes a separate exceptional-zero term (Grimmelt--Teräväinen Theorem 7.9(2)); G14 does not assume it away. The base factor `1-n^(beta-1)chi(n)` is nonnegative, but the accompanying error still lacks the all-target control required here.

Decision: the positive main piece has been successfully constructed and tied exactly to a finite Euler/Ramanujan expansion. The research bottleneck is now sharply localized: prove a one-sided pointwise bound for the prime-minus-rough convolution error (equivalently, beat the minor/off-diagonal/parity obstruction) on every even target. No such bound was found in the literature or derived here.

## 2026-08-28 — final synthesis decision

Final `RESULT.md` was rewritten as a self-contained synthesis. The strongest proved structural statement is the positivity-preserving primorial-divisor Ramanujan/Cramér decomposition `R_Lambda=C_z+Err_z`, with `C_z=N S(N)(1+o(1))` uniformly for even `N` at `z=c log N`. No sign or pointwise `o(N)` estimate for `Err_z` was found. Consequently G14 closes as `[open]` with a sharpened interface, not as a Goldbach proof or `candidate_breakthrough`.

## 2026-08-28 — completion checkpoint before LWS close

- Final `RESULT.md` SHA-256: `fe3ec619c9a1a14f41e39a087d4ac3bf7b85e4b7370bee0274001e517775e0c7`.
- Durable Local Shell session: `s_9168247e25f4bec376cb9530`; active run: `r_5336a655f4e41f7c2f75529b`.
- Goal plan: `263736b108324476841157093a19d300`, Goal mode active at this checkpoint; research steps `g14-1` through `g14-5` completed, administrative completion step `g14-6` active.
- Unresolved blockers remain exactly those summarized in `RESULT.md`: pointwise prime-minus-rough error; pointwise Farey/minor-frequency cancellation; parity/depth plus exceptional-zero sign handling; eventual effective finite-threshold closure.
- Required artifacts `TRACE.md` and `RESULT.md` exist. All created experiment scripts/data are confined to `outputs/G14/`. No local Lean command was run and nothing was pushed.
