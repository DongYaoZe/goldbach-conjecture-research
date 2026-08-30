# G37 TRACE — hostile audit of exact triangular Route 006

Status: in progress. This file records substantive checks, failed attacks, and decisions. No Lean/lake/local formal compilation was run.

## 0. Scope and immutable inputs

Task: adversarially audit `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md` under `tasks/G37.md`, writing only in `outputs/G37/`.

Input hashes as read through Local Shell MCP:

- `00_RESEARCH_PROTOCOL.md`: SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G37.md`: SHA-256 `12c3f56e795e798abc0dd71bf01c5027dd9a1b547150d0286095bdd7dc4eedc0`
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`: SHA-256 `f83902716ff2c99ed9731e8b032ac40816a8bf7baff990968c1121c96fe87f00`
- cached primary-source TeX for Huang–Li, `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`: SHA-256 `9b9a204484ea053eac27eca53ff515075fb6c48bf29f7550711cfb2983f8ee4f` (used only as a source copy, not G35's verdict).

Protocol conflict note: the global protocol says to append every substantive step to `audit/ACTIVITY.jsonl`, while G37's task-specific ownership says the only write scope is `outputs/G37/`. I obey the narrower ownership rule and put the complete activity trace here instead of writing outside G37.

## 1. Exact high-divisor / triangular change of variables

Let `m=N-n`, and on the squarefree-supported high-divisor piece let `d|m`, `d>alpha`, and `k=m/d`. Then

`d>alpha  <=>  m/k>alpha  <=>  k<m/alpha  <=>  n<N-alpha*k`.

All inequalities are strict. Since `1<=m<=N-1`, every occurring `k` satisfies `k<(N-1)/alpha=:K`. Conversely, if `k<K`, `n<N-alpha*k`, and `n == N (mod k)`, then `k|m` and `k<m/alpha`, so the original divisor condition is recovered. I find no missing wedge in the parent's triangular formula; this is precisely the wedge that was lost by the rectangularized Huang–Li equation (18)-style rewrite.

For squarefree `m` and `k|m`, `mu^2(m) mu(m/k)=mu(m)mu(k)`. In fact the stated use is valid because `mu^2(m)` has already restricted support to squarefree `m`.

For fixed `m`, the largest integer satisfying `k<m/alpha` is exactly

`x_m = ceil(m/alpha)-1`.

This remains correct when `m/alpha` is an integer: if `m/alpha=t in Z`, then `k<t` means `k<=t-1=ceil(t)-1`. No floor/ceiling defect found.

Decision: **exact triangular geometry survives the first hostile check.**

## 2. `(k,N)>1` contribution — parent bound is slightly too casual, but harmless

If `(k,N)>1`, `n == N (mod k)` and `Lambda(n)!=0`, write `n=p^a`. Any prime dividing `(k,N)` divides `n`, hence is `p`; on the `mu(k)!=0` support, `(k,N)` is squarefree and therefore is exactly the single prime `p` (not a product of two distinct primes).

The parent writes the absolute contribution as `<< K (log N)^2`. Repeating Huang–Li's displayed crude argument literally is not enough to justify exactly two powers of `log N`: one outer `|log(k/(N-n))|` costs `O(log N)`, and a completely indiscriminate sum over `p|N` and prime-power exponents can introduce another `omega(N)`-type factor.

A safe count is obtained by using `p|k`. Ignoring the further divisibility `k | (N-p^a)`, for each `p|N` there are at most `K/p` squarefree `k<K` divisible by `p`. Also `sum_{a: p^a<N} Lambda(p^a) <= log N`. Hence

`E_nc <= C K (log N)^2 * sum_{p|N} 1/p`.

The reciprocal-prime sum over divisors of `N` is at worst very slowly growing (certainly `O(log log N)` by a crude universal bound), so

`E_nc << K (log N)^2 log log N`

is immediate; even the much rougher `K (log N)^3` is enough. With `K ~ N^(1/2)(log N)^L`, either bound is `o(N/(log N)^A0)` for every fixed `A0,L`.

Decision: **equation (5)'s exact displayed `K(log N)^2` needs either a sharper counting lemma or a harmless extra slow logarithm. This is a repairable presentation flaw, not a failure of Route 006.**

## 3. Low-divisor BV range with one fixed `L`

Huang–Li Section 3.1 expands `mu^2` by `sum_{b^2|m}mu(b)`, truncates at `B=(log N)^(A+4)`, groups by `z=[b^2,d]`, uses multiplicity `<=tau_3(z)`, and after Cauchy–Schwarz needs a BV/EH-type L1 discrepancy saving of size roughly `N/(log N)^(2A+12)` in order to end with `N/(log N)^A`.

For Route 006,

`alpha B^2 = N^(1/2) / (log N)^(L-2A0-8)`.

The standard arbitrary-log-saving Bombieri–Vinogradov theorem has the form: for every desired discrepancy saving exponent `D`, there is a fixed modulus slack exponent `C_BV(D)` such that the L1 discrepancy to `sqrt(N)/(log N)^C_BV(D)` is `O(N/(log N)^D)` (up to standard endpoint normalization). Taking `D=2A0+12` (or a little larger to absorb endpoint conventions) and then one fixed

`L > 2A0+8+C_BV(D)`

puts every `z` in the required BV range. No `L` varying with `N` is needed.

Other Section 3.1 errors remain harmless after replacing `N^theta` by `alpha`:

- large `b>B` tail was bounded by `N(log N)^4/B = N/(log N)^A0`, essentially independently of the precise `d` cutoff because Huang–Li upper-bounded `d<N`;
- noncoprime `(bd,N)>1` was bounded there by `alpha*B*(log N)^2`, which for `alpha=sqrt(N)/(log N)^L` is power-saving relative to `N/(log N)^A0`;
- the main-term Lemma S11 in Huang–Li is stated for `d<=N^theta`, but inspection of its proof shows the cutoff only enters through logarithmic-size bounds and through their series lemma at `R=cutoff`. The same proof works for `R=alpha` because `log alpha ~ (1/2)log N`, hence `log N << log alpha` and the exponential zero-free-region error is smaller than every fixed log power.

Decision: **the low-divisor BV claim is supportable, but the parent should explicitly say it is re-running Huang–Li's proof with `R=alpha`, not literally invoking their N^theta-stated lemma without adaptation. A single fixed L suffices.**

## 4. Variable-`x_m` use of Huang–Li / Goldston–Yıldırım Lemma 1

Primary-source statement (Huang–Li Lemma 1, citing Goldston–Yıldırım Lemma 2.1): for any positive integer `N` and real `R` with `log N << log R`, there is an absolute `c1>0` such that

`sum_{d<=R,(d,N)=1} mu(d)/phi(d) log(R/d) = S(N)+O(exp(-c1 sqrt(log R)))`,

and

`sum_{d<=R,(d,N)=1} mu(d)/phi(d) = O(exp(-c1 sqrt(log R)))`.

For Route 006's large complementary range `x_m>=N^(1/4)`, we have `log N <= 4 log x_m`. Thus the hypothesis holds uniformly over every such `m`, with a fixed ratio. Also `x_m <= m/alpha <~ sqrt(N)(log N)^L`, so no upper-range pathology appears.

From `x=ceil(t)-1` with `t=m/alpha`, one has `x<t<=x+1`; when `x>=N^(1/4)`,

`m/x = alpha*t/x <= alpha(1+1/x) <= 2 alpha`

for large N. Therefore `log(m/x)=O(log N)` uniformly. The sign decomposition is exact:

`log(k/m) = -log(x/k)-log(m/x)`.

Hence

`J_N(m)=-S(N)+O(log N exp(-c' sqrt(log N)))`

uniformly on the large-`x_m` range. No sign error found.

## 5. Small-`m` / singular-series tail

If `x_m<N^(1/4)`, then from `m/alpha<=x_m+1` we get

`m<alpha(N^(1/4)+1) << N^(3/4)(log N)^(-L)`.

Using `sum_{k<=x}1/phi(k)<<log(2x)` and `|log(k/m)|<=O(log N)`, `|J_N(m)|<<log^2 N`. Trivially `Lambda<=log N`, so the corresponding part of `M_triangle` is

`O(N^(3/4)(log N)^(3-L))`,

which is `o(N/(log N)^A)` for every fixed A, even with fixed L, because of the factor `N^(-1/4)` relative to N.

To replace the truncated `m>alpha` correlation by the full `C_mu(N)`, one must also include the omitted `m<=alpha` terms. The parent's phrase “same small m range” is slightly compressed, but the same trivial estimate covers all `m < alpha(N^(1/4)+1)`, including `m<=alpha`. With the standard `S(N)<<log N`, this omitted piece of `S(N) C_mu(N)` is also power-saving.

Decision: **equation (18) survives, subject to making the inclusion of `m<=alpha` explicit.**

## 6. Positivity criteria — preliminary logical comparison

Using the already-derived decomposition (once the above repairable details are made explicit), one has at scale `X=N/log^2 N`

`r_tilde(N) = S(N)(N-C_mu(N)) + E_triangle(N;alpha) + o(X)`.

Therefore:

- `(TSC-G): E_triangle=o(X)` is manifestly much stronger than mere Goldbach existence. Goldbach only says `r_tilde>0` (after excluding prime-power contamination); it imposes no reason for the deviation from `S(N)(N-C_mu)` to be `o(X)`.
- `(TSC-G)` implies a detailed asymptotic identity coupling the Goldbach weighted count to the reflected Möbius correlation. No converse from Goldbach is visible.
- `(TSC-1S)` is genuinely one-sided and is weaker than `(TSC-G)`, but it should not be described as merely “equivalent to weighted abundance”. Substituting the exact decomposition shows it is essentially the target-dependent lower bound

  `r_tilde >= S(N)[N-C_mu(N)-(1-delta)(1-A(N))N] + o(X)`.

  Since `C_mu(N)` is not known to sit near its extremal upper bound `A(N)N`, the right-hand side can be much larger than `X` for some targets. What is certainly true is that `(TSC-1S)` **forces** `r_tilde >> X`, because `N-C_mu >= (1-A(N))N+o(X)`, `S(N)>>1`, and `1-A(N)>>1/log^2 N`. Thus it is quantitatively stronger than mere existence, and potentially substantially stronger than just a uniform `>>X` lower bound.

I will sharpen this logical comparison in RESULT after checking all error signs and the literature.

## 7. Direct high-divisor identity `(HD)`

Starting directly from the high-divisor piece,

`S2 = sum_n Lambda(n) mu^2(m) sum_{d|m,d>alpha} mu(d) log(1/d)`, `m=N-n`,

one gets exactly

`S2 = - sum_{d>alpha} mu(d) log d sum_{k<N/d} mu^2(dk) Lambda(N-dk)`.

For squarefree d, `mu^2(dk)=mu^2(k) 1_{(d,k)=1}`. Conversely in the complementary-divisor representation `m=kr`, squarefree support gives

`mu(k)mu(kr)=mu^2(k)mu(r)` when `(k,r)=1`, and zero otherwise.

Thus the apparent outer complementary-modulus `mu(k)` is not a free independent phase: after expanding the reflected Möbius sign, the oscillation sits on the high divisor `r=d`. This supports the parent's parity warning. No algebraic square-root cancellation principle appears.

Decision: **(HD) and the “phase moves back to the high divisor” claim are correct.**

## 8. Primary/current literature search so far

Primary/current items located:

1. Jing-Jing Huang and Huixi Li, *On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture*, arXiv:2005.03811; later in CANT proceedings (Springer, 2021). Their Lemma 1 is the Goldston–Yıldırım singular-series estimate used above. Their published proof's high-divisor reorder is rectangularized; Route 006 intentionally restores the missing moving boundary.
2. Marco Cantarini, *Averages of diagonal Elliott-Halberstam problem twisted by Möbius function with Sobolev and Hölder-Zygmund weights*, arXiv:2607.09110v1 (10 Jul 2026). The paper explicitly defines a **diagonal endpoint** conjecture `dEH_{mu,log}` at `y=N`, separately for `g=mu` and `g=mu log`, and says this endpoint hypothesis suffices for the Huang–Li-style Goldbach theorem. Its later results concern weighted averages under GRH plus additional zero hypotheses. This is close in theme but, on the evidence inspected so far, it does **not** state the Route-006 moving-endpoint signed scalar criterion.
3. Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522 (2023), gives beyond-square-root distribution for primes with special well-factorable weights and applications to Goldbach upper bounds. This is not a theorem on the reflected Möbius discrepancy of TSC.
4. Jiamin Li and Jianya Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224 (Jun 2026), is a new weighted-sieve advance toward Goldbach but does not, from the primary abstract, assert the TSC reflected-Möbius criterion.

No known theorem found yet that directly proves or names the exact moving-endpoint signed scalar `E_triangle` at `K ~ sqrt(N) log^L N`. Search continues.

## 9. Independent finite identity stress tests

I wrote `exact_identity_check.py` from scratch in G37. It checks 24 cases with `N in {18,24,30,42,60,84}` and several real cutoffs, including `alpha=2.5`, `alpha=3`, and nonintegral cutoffs. It independently computes:

1. the original squarefree high-divisor definition of `S2`;
2. the exact triangular complementary-divisor form;
3. the direct high-divisor form `(HD)`;
4. the coprime triangular term versus `M_triangle+E_triangle`;
5. `M_triangle` versus the swapped `m`-sum with `x_m=ceil(m/alpha)-1`;
6. the logical equivalence `k<m/alpha <=> k<=x_m`, including exact-boundary cases.

Output is in `exact_identity_check.txt`. All 24 boundary tests returned true. The largest discrepancies between algebraically equal floating-point sums were `8.53e-14` (S2/Tri and S2/HD) and `5.68e-14` (Tri/M+E and M/Mswap), consistent with floating roundoff. This is finite evidence only, not proof, but it attacks exactly the floor/sign identities at issue.

## 10. Current Cantarini theorem inherits the rectangular wedge defect

The current primary preprint Marco Cantarini, arXiv:2607.09110v1 (10 Jul 2026), Section 2, Theorem 7 claims a Goldbach lower bound from a diagonal endpoint hypothesis. In the arXiv HTML, the proof defines the correct original `S2(alpha)` and then, at its equations displayed around lines 256--264, writes

`S2(alpha)=S3(alpha)-S4(alpha)+...`

with outer `k<(N-1)/alpha` but **inner endpoint `n<N`**, for both `S3` and `S4`. The exact complementary-divisor condition is instead `n<N-alpha*k`. Thus this 2026 proof repeats the same rectangularization gap as Huang--Li at exactly the point Route 006 was designed to repair.

I independently wrote `rectangular_wedge_check.py`. It compares the exact triangular sum to the rectangularized one. The omitted wedge is visibly nonzero. Examples (`rectangular_wedge_check.txt`):

- `N=18, alpha=2.5`: triangle `16.627524946328`, rectangle `17.5884309741644`, difference `0.960906027836401`;
- `N=24, alpha=3`: triangle `29.9107495920194`, rectangle `32.3246475136446`, difference `2.41389792162517`;
- `N=60, alpha=3`: difference `3.62084688243776`.

Therefore Cantarini Theorem 7 **cannot presently be imported as a valid theorem implying Route 006 or Goldbach** unless this wedge is separately controlled/repaired. This is not a claim about the later weighted-average analytic estimates in that paper; it is a specific algebraic objection to the Section 2 Goldbach reduction.

## 11. Positivity-margin error: a real issue in the parent wording, repairable from Huang--Li's stronger estimate

This is the most consequential defect found in the parent write-up.

The parent states only

`sum_{n<N} Lambda(n) mu^2(N-n) = A(N)N + o(N/log^2 N)`

and from this writes

`|C_mu(N)| <= A(N)N + o(N/log^2 N)`.

It also uses `S(N)<<log N`. Multiplying the correlation inequality by `S(N)` changes the error to

`S(N) * o(N/log^2 N)`,

which from `S(N)<<log N` is only known to be `o(N/log N)`. That can dominate the claimed positive margin of order `S(N)(1-A(N))N`, whose guaranteed lower scale is only `N/log^2 N`. Thus **the positivity conclusion does not follow from the weak `o(N/log^2 N)` squarefree-mass statement exactly as written**. The same issue propagates to `(TSC-1S)` if one uses only that weak error.

However this does not refute the criterion. Huang--Li's primary proof actually establishes, for arbitrarily prescribed fixed `A`,

`sum_{n<N} Lambda(n) mu^2(N-n) = A(N)N + O(N/log^(A+1) N)`.

Choose the saving exponent large enough, e.g. `A+1>3` (and in Route 006 it is natural to synchronize it with `A0>3`). After multiplication by `S(N)<<log N`, the error is `O(N/log^A N)=o(N/log^2 N)`. Then the positive margin survives. So the correct parent statement should import the **arbitrary-log-saving** squarefree-mass estimate, not merely its weakened `o(N/log^2 N)` corollary.

Decision: **parent Route 006 is not promotion-ready verbatim because its stated positivity inputs are quantitatively insufficient; with the stronger Huang--Li squarefree estimate already available in the cited proof, the defect is cleanly repairable.**

## 12. Strength/equivalence verdict for TSC-G and TSC-1S

After repairing the quantitative error above, the exact decomposition is

`r_tilde(N) = S(N)(N-C_mu(N)) + E_triangle(N;alpha) + o(N/log^2 N)`.

Consequently:

- `TSC-G: E_triangle=o(N/log^2 N)` is a **strictly stronger quantitative hypothesis than Goldbach existence in the ordinary logical/mathematical sense**. It forces a near-identity for the full weighted mass, not just positivity. No converse can be derived from existence; a single Goldbach representation gives only a positive weighted contribution of logarithmic-squared size, with no control of `E_triangle` at scale `N/log^2 N`.
- `TSC-1S` is strictly weaker than `TSC-G` as a sufficient condition, because two-sided `o(X)` implies its lower bound for large N while the one-sided condition permits positive or moderately negative errors of main-term scale.
- `TSC-1S` is still not a disguised restatement of Goldbach. It forces a uniform abundance `r_tilde(N) >> N/log^2 N`. In fact, after substituting the exact decomposition, its required lower bound depends on the actual `C_mu(N)` and can be stronger than a bare `>>N/log^2 N` statement when `C_mu` is far below its extremal upper bound `A(N)N`.
- I do **not** claim formal logical non-equivalence in every conceivable arithmetic universe/model; the mathematically relevant point is that neither criterion follows from the known content of the Goldbach existence assertion and both impose substantially more quantitative information.

## 13. Literature search conclusion

Primary web search on 2026-08-28 covered at least:

- Huang--Li, arXiv:2005.03811;
- Cantarini, arXiv:2607.09110v1 (10 Jul 2026);
- Lichtman, arXiv:2309.08522;
- Li--Liu, arXiv:2606.05224 (1 Jun 2026).

Lichtman's beyond-square-root theorem concerns primes in arithmetic progressions with special well-factorable weights; it does not supply the fixed-target reflected-Mobius moving-endpoint scalar demanded by TSC. Li--Liu's `(1+1.9)` weighted-sieve advance is also not such a theorem. Cantarini is the closest named current development, but its endpoint Goldbach reduction itself has the wedge defect documented above. I found no primary theorem that proves, contradicts, or gives a standard name to the exact triangular moving-endpoint signed criterion.

This is a search result, **not a novelty theorem**: absence from the searched literature cannot prove the criterion is new.

## 14. 2026-08-30 takeover/revalidation note

The durable G37 session was resumed on 2026-08-30 because LWS reported that `goldbach-g37-260828` was already bound to this logical session; a fresh replacement session was therefore cancelled rather than rebinding the child.

I re-read the required protocol/task/parent files through Local Shell MCP. The **current** parent file now hashes to `6bcffb24af24b915d092c036db7788ac6fba077b092f6ed3f1b73ec0a5ccb63e`, whereas the snapshot originally audited by G37 hashed to `f83902716ff2c99ed9731e8b032ac40816a8bf7baff990968c1121c96fe87f00`. The current parent text has already incorporated several G37 findings (notably the arbitrary-log-saving squarefree estimate, the extra `log log N` slack for the noncoprime term, and later Route008 material). Therefore `RESULT.md` will state its verdict against the originally audited snapshot and separately note that the live parent synthesis has since been revised; G37 does not edit shared synthesis.

Fresh web verification on 2026-08-30 re-located the primary/current items already recorded above: Huang--Li arXiv:2005.03811, Cantarini arXiv:2607.09110 (10 Jul 2026), Lichtman arXiv:2309.08522, and Li--Liu arXiv:2606.05224 (1 Jun 2026). Their abstracts/topics remain consistent with the prior classification: none supplies the exact fixed-target moving-endpoint signed scalar estimate `E_triangle`; Cantarini remains the closest endpoint-diagonal development. No new primary result was found in this recheck that invalidates the mathematical verdict.
