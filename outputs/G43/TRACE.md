# G43 TRACE — hostile audit of exact joint-margin extremizer

Date: 2026-08-28
Session: `s_60b85073efa6ca635e28f22c`
LWS child: `goldbach-g43-260828`

## Constraints
- Only write under `outputs/G43`.
- No local Lean/lake compile.
- No push.
- Hostile audit: attempt refutation first.

## Inputs read
1. `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
2. `tasks/G43.md`, SHA-256 `e7fb5098ead09fbc6ba05cbc7ea28899bb7c5d26bf08dd4078201a01c36afb57`.
3. `synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md`, SHA-256 `0ad8b88658ba5bdb575c9532b561171b94696aa964bc9ab74aa80088115af680`.

## Audit log

### Step 1 — identify vulnerable claims before recomputation
Targets selected for hostile checking:
- exact algebra and sign of the one-prime threshold `T_p`;
- strict inequality `B_p>T_p`, especially `p=3,5` and whether the displayed elementary tail bound actually proves `p=5`;
- two-prime exchange sign and monotonicity of `T(t)` and `r(t)`;
- global optimization under the product budget, including supports of unequal size and prime powers;
- passage from primorial subsequence asymptotics to the full step function `min_{N<=X}F(N)`;
- `liminf F(N) log N=e^gamma`, where non-primorial values of `N` with the same support can alter `log N` while leaving `F` fixed;
- Route007 block-count constant `2 e^gamma log 2` and whether averaging preserves the sign/normalization claimed.

No conclusion yet.

### Step 2 — exact algebra and first falsification sweep
A first local symbolic attempt failed because the Local Shell workbuddy Python lacks `sympy` (`ModuleNotFoundError`). This failure is retained because the protocol requires failed derivations/tools to remain visible. I then did the algebra independently and used only exact `Fraction` arithmetic / elementary numerical code.

For
`a_p=(p-1)/(p-2)` and `b_p=(p^2-p-1)/(p(p-1))`, adding a missing prime `p` gives
`R_p(A)=a_p(1-A/b_p)/(1-A)`. Since for a finite support `0<A<b_p<1`, all denominators are positive. Thus
`R_p(A)<1` iff
`a_p-1 < (a_p/b_p-1)A`, iff
`A > b_p(a_p-1)/(a_p-b_p)`.
Exact simplification gives
`T_p=(p^2-p-1)/(p^2-2)`.
No sign reversal occurs.

For `T(t)=(t^2-t-1)/(t^2-2)`, direct differentiation gives
`T'(t)=(t^2-2t+2)/(t^2-2)^2=((t-1)^2+1)/(t^2-2)^2>0` for `t>sqrt(2)`.
For
`r(t)=t(t-1)^2/((t-2)(t^2-t-1))`, direct quotient differentiation simplifies to
`r'(t)=-(t-1)(t^3+t^2-6t+2)/((t-2)^2(t^2-t-1)^2)`.
The cubic is positive at `t=3` (value 20) and has derivative `3t^2+2t-6>0` for `t>=3`; hence `r'(t)<0` for `t>=3`.

The displayed elementary tail proof survives the hostile checks. For `p>=5`,
`sum_{prime r>=p}1/(r(r-1)) <= sum_{n=p,p+2,...}1/(n(n-1))`
and
`1/(n(n-1))=((n+1)/n)/(n^2-1) <= ((p+1)/p)/(n^2-1)`.
The telescoping odd-step identity is
`sum_{n=p,p+2,...}1/(n^2-1)=1/(2(p-1))`.
Therefore
`B_p >= 1-(p+1)/(2p(p-1))`.
Subtracting `T_p` gives numerator `p^3-5p^2+4p+2=p^2(p-5)+4p+2`, strictly positive already at `p=5` (22), so all `p>=5` are covered. For `p=3`, the stated split gives
`(5/6)(19/20)(19/21)=1805/2520≈0.7162698 > 5/7≈0.7142857`.
The infinite-product inequality follows by taking limits of the finite inequality `prod(1-x_i)>=1-sum x_i`, since the positive tail sum converges.

A numerical prime-tail sweep through primes `<=2,000,000` found comfortable margins, e.g. truncated products: `B_3≈0.74791165` vs `T_3=5/7`, `B_5≈0.89749398` vs `T_5=19/23`; at `p=1009`, margin was still about `8.63e-4`. These truncations are upper approximations to the true infinite `B_p`, so they are sanity checks only; the elementary proof above is the rigorous part.

A finite-universe brute force over the first 10 odd primes (`2^10` supports), with the analogous finite Euler product, found **zero downward-exchange violations**. Product-budget searches at budgets 3, 15, 105, 1155, 1500, 15015, 50000, 255255, and 1,000,000 always selected the longest feasible initial prime prefix. This is falsification evidence, not proof.

### Step 3 — global optimizer, prime powers, and asymptotic constant
Let `D` be feasible with `k` odd primes. If it is not the first-`k` prefix, choose its least missing prime `p` and any included `q>p`; Step 2 plus `A(D\{q})>=B_p>T_p` gives a strict exchange to `(D\{q})∪{p}` with both smaller `F` and smaller support product. Iterating reaches the prefix `D_k`, so every non-prefix `k`-support is strictly worse than `D_k`.

The product of any `k` odd primes is at least the product of the first `k`; hence feasibility implies `k<=K(X)`. For prefixes, adding the next prime `p_k` starts from missing-prime product exactly `B_{p_k}>T_{p_k}`, so `F(D_k)<F(D_{k-1})`. Therefore every feasible support has
`F(D)>=F(D_k)>=F(D_{K(X)})`, with equality only for the support `D_{K(X)}`. This closes the unequal-support-size gap.

Prime powers do not change `F`, but the complete description of integer minimizers should mention powers of **2 as well as the odd prefix primes**: all even `N<=X` whose odd prime support is exactly `D_{K(X)}` minimize `F`. The parent sentence “powers of its primes may be added” is slightly incomplete if read as referring only to `D_k`, because extra powers of 2 are also harmless. This does not affect (7) or the canonical primorial minimizer. For exact small `X`, one should also define `D_0=∅` and allow `K(X)=0`; the asymptotic theorem is unaffected.

For the primorial `N_y=prod_{p<=y}p`, exact local cancellation gives
`S(N_y)= [prod_{p<=y}(1-1/p)^(-1)] * prod_{p>y}(1-1/(p-1)^2)`.
Mertens' prime-product theorem gives the first factor `~e^gamma log y`, while the convergent tail product tends to 1. Thus `S(N_y)~e^gamma log y`.
Also `A(N_y)=prod_{p>y}(1-1/(p(p-1)))`. If `x_p=1/(p(p-1))`, then `sum_{p>y}x_p~1/(y log y)` by PNT + partial summation, while `sum_{p>y}x_p^2=o(1/(y log y))`; hence
`1-A(N_y)~1/(y log y)`. Therefore `F(N_y)~e^gamma/y`.

For the step function `m(X)=min_{even N<=X}F(N)`, if `y=p_k` is maximal with `N_y<=X` and `y'=p_{k+1}`, then
`theta(y)<=log X<theta(y')`. PNT gives `theta(t)~t` and `y'/y->1`, hence **uniformly throughout the entire primorial gap** `log X/y->1`. Therefore `m(X)=F(N_y)~e^gamma/log X`; the parent’s passage across consecutive primorials is valid once this argument is stated.

The liminf also follows rigorously: for every even `N`, `F(N)>=m(N)=(e^gamma+o(1))/log N`, so `liminf F(N)log N>=e^gamma`; along primorials, `F(N_y)log N_y->e^gamma`, giving equality. Prime powers cannot lower this liminf because they leave `F` fixed while increasing `log N`.

A local numerical stress test using primes through 5,000,000 showed the expected slow convergence: `F(N_y)*y` was about 0.953 (`y=7`), 1.265 (`31`), 1.463 (`101`), 1.572 (`1009`), and 1.610 (`10007`), trending toward `e^gamma≈1.781072418`. Numerical truncation is not used as proof.

### Step 4 — literature search
A workspace `file_grep` attempt against `literature/*.md` failed because that directory currently has no matching local files; retained as a search failure. I therefore searched current primary literature on the web.

Primary sources found:
1. Jing-Jing Huang and Huixi Li, *On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture*, arXiv:2005.03811 (2020). Their equations (2) and (7) give exactly the project’s Goldbach singular series and `A(N)=prod_{p∤N,p>2}(1-1/(p(p-1)))`. Their proof later uses a crude least-missing-prime argument; I found no exact extremal theorem for the joint product `S(N)(1-A(N))` there.
2. Ethan Simpson Lee and Rowan O’Clarey, *On the sum of a prime and a number that is not square-free*, Archiv der Mathematik 127 (2026), 153–163, DOI `10.1007/s00013-026-02275-6`, published 5 Aug 2026. They define `P(n)=prod_{p∤n}(1-1/(p(p-1)))`; for even `n`, this is exactly the present `A(n)`. Proposition 2.3 proves an explicit upper bound `P(n)<1-W(n)+W(n)^2/2`, with `W(n)` of order `1/(log n log log n)`. Their proof rewrites the product using Artin's constant, bounds the number/largest size of prime divisors, and reduces to a prime tail. This is very close current literature for the `1-A` factor, but it does **not** state the exact minimizer of the joint quantity `S(N)(1-A(N))` or the sharp joint constant `e^gamma`.
3. Standard primorial/Mertens literature (e.g. Nicolas-type extremal results for `n/phi(n)`) explains the appearance of `e^gamma` in the Mertens factor, but targeted searches did not locate a published exact theorem matching the combined `F` optimization.

Conclusion of the search: there is directly relevant 2026 primary literature on the same Artin-type factor and its correct worst-case order, but I did not locate the exact joint extremal statement. This is **not** evidence of novelty; it is only a negative search result.

### Step 5 — Route007 witness constant
Route006/007 were read to audit the dependency rather than treating (11) as a free averaging claim. For a Goldbach counterexample, `r_tilde(N)=O(sqrt(N) log^2 N)` because every nonzero von Mangoldt pair contains at least one proper prime power. This is `o(N/log N)`.

From the arbitrary-log squarefree estimate,
`C_mu(N) <= |C_mu(N)| <= A(N)N + O_B(N/log^B N)`.
After multiplication by `S(N)` and choosing `B` with enough slack, the error is `o(N/log N)`. The exact optimizer gives the uniform bound
`S(N)(1-A(N)) >= (e^gamma-o(1))/log N`.
Hence
`S(N)(N-C_mu(N)) >= (e^gamma-o(1))N/log N`.
Substituting in the exact triangular identity yields, for every sufficiently large counterexample,
`E_triangle(N;alpha) <= -(e^gamma-o(1))N/log N`.
The sign is correct: the small nonnegative prime-power convolution is subtracted from a positive main baseline when solving for `E_triangle`.

Now `alpha=N^(1/2)/(log N)^L` and
`K=(N-1)/alpha=N^(1/2)(log N)^L(1-1/N)`.
The dyadic blocks are `[2^j,2^(j+1))∩[2,K)`, with `j>=1`. Exactly, for large `K`, their number is `J=ceil(log_2 K)-1` (up to the harmless convention at an exact dyadic endpoint). Therefore
`J=log N/(2 log 2)+O(log log N)`.
The `k=1` discrepancy is exactly zero, so these blocks partition the entire signed aggregate.

By averaging, some block satisfies
`E_{triangle,H} <= E_triangle/J`.
Since
`1/J=(2 log 2/log N)(1+O(log log N/log N))`, the forced block obeys
`E_{triangle,H}(N;alpha) <= -(2 e^gamma log 2-o(1)) N/(log N)^2`.
The numerical constant is
`2 e^gamma log 2 = 2.46909064980598...`.
No factor `1/2` is lost here: Route007's earlier conservative statement inserted `-M/2`, but Route010 is using the sharper asymptotic lower baseline directly. The leading constant is therefore correct, conditional only on the already-stated Route006 decomposition/squarefree input.

### Step 6 — hostile verdict
No counterexample or algebraic sign failure was found. The exact optimizer, the `e^gamma` sharp constant, and the Route007 constant `2e^gamma log 2` survive the hostile audit. Two minor presentation corrections remain: (i) all minimizers may also carry extra powers of 2, not just powers of the odd prefix primes; (ii) if (7) is advertised literally for every `X>=4`, define the empty prefix `D_0` and `K(X)=0` for the small endpoint range. Neither affects the asymptotic or Route007 consequence.

### Step 7 — completion bookkeeping
`RESULT.md` SHA-256 was computed independently from the filesystem as `637e44c5aa9abcdf923e4484dc16e16c637890179f4f6b716aaac9a6df6bd22c` and recorded in `RESULT.sha256`.
LWS child `goldbach-g43-260828` was marked `completed` with completion reference `sha256:637e44c5aa9abcdf923e4484dc16e16c637890179f4f6b716aaac9a6df6bd22c`; legacy task state is `COMPLETED`.
