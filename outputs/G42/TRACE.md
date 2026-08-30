# G42 TRACE — optimize singular-series × squarefree-gap product

Date: 2026-08-28
Task: `goldbach-g42-260828`
Durable session: `s_8d39991390577205ce35f391`

## Constraints / sources read
- Read `00_RESEARCH_PROTOCOL.md`, `tasks/G42.md`, `synthesis/PARENT_ROUTE_008_joint_margin.md`.
- Write scope obeyed: only `outputs/G42`.
- No Lean/lake; no push.

## Step 1 — exact reformulation and one-prime marginal
For a finite set `D={p>2:p|N}` define
`a_p=(p-1)/(p-2)` and `b_p=1-1/(p(p-1))`.
Let `A_0=prod_{p>2} b_p` (the all-missing baseline). Then

`S(D)=2 C_2 prod_{p in D} a_p`,
`A(D)=A_0/prod_{p in D} b_p`,
so
`F(D)=2 C_2 prod_{p in D} a_p * (1-A(D))`.

If a missing prime p is added to D, with current `A=A(D)`, then

`F(D∪{p})/F(D) = a_p (1-A/b_p)/(1-A)`.

Thus adding p decreases F iff

`A > T_p := b_p(a_p-1)/(a_p-b_p) = (p^2-p-1)/(p^2-2)`.

This shows the optimization is not monotone from the empty divisor set: at small A, adding a prime can increase F; once A is close enough to 1, adding sufficiently small missing primes becomes favorable. Therefore a rigorous extremal argument needs more than 'small primes are always best'.

## Step 2 — two-prime exchange setup
If a base set D0 misses both p<q, compare adding p versus q:

`F_p/(2C_2 S0factor)=a_p(1-A0/b_p)`,
`F_q/(2C_2 S0factor)=a_q(1-A0/b_q)`.

The crossover is

`A0 = (a_p-a_q)/(a_p/b_p-a_q/b_q)`
`= ((p^2-p-1)(q^2-q-1))/(p^2 q^2-2p^2-3pq+4p-2q^2+4q-2)`.

Hence even pairwise exchange depends on the ambient missing-prime product A0; a naive unconditional exchange 'replace q by smaller p' is false in general. Numerical/global optimization is needed to see the eventual worst-case regime.

## Step 3 — first numeric audit attempt failed (environment only)
Tried an exhaustive small-prime audit using `sympy.primerange`, but the Local Shell workbuddy Python environment has no `sympy` (`ModuleNotFoundError`). No mathematical conclusion drawn. Retried with a self-contained prime generator.

The retry used `C2≈0.6601618158468696`, odd-prime Artin tail `A_odd≈0.7479116272384047`, exhaustive subsets of the first 10 odd primes, and every least-missing-prime exchange among subsets of the first 9 odd primes. Results:
- `A_odd-T_3≈0.0336259>0`.
- Tail threshold margins `B_p-T_p` were positive for p=3,5,7,11,13,17,19,23.
- For each prefix-product budget through the first 8 odd primes, the minimum among all subsets of the first 10 odd primes was exactly the corresponding prefix.
- Exchange bad cases among all tested subsets: `0`.
These checks are evidence only; the proof below is exact.

## Step 4 — exact tail-threshold lemma
Let
`B_p := prod_{r prime, r>=p} b_r` for an odd prime p.
Claim: `B_p > T_p` for every odd prime p.

For p>=5, use `prod(1-x_i) >= 1-sum x_i` and dominate primes by all odd integers n>=p:

`sum_{r prime,r>=p} 1/(r(r-1)) <= sum_{n>=p,n odd} 1/(n(n-1))`.

Since
`1/(n(n-1))=((n+1)/n)/(n^2-1) <= ((p+1)/p)/(n^2-1)`
and
`sum_{n=p,p+2,...} 1/(n^2-1)=1/(2(p-1))`, we get

`B_p >= 1-(p+1)/(2p(p-1))`.

Subtracting `T_p=(p^2-p-1)/(p^2-2)` gives

`[p^3-5p^2+4p+2]/[2p(p-1)(p^2-2)] > 0`
for p>=5, because the numerator is `p^2(p-5)+4p+2`.

For p=3, split off 3 and 5 and use the same odd-tail bound from 7:

`B_3 >= (5/6)(19/20)(1-2/21)=1805/2520 > 1800/2520=5/7=T_3`.

Thus `B_p>T_p` exactly for every odd prime p.

## Step 5 — exact exchange theorem
The threshold function
`T(t)=(t^2-t-1)/(t^2-2)` has derivative
`T'(t)=(t^2-2t+2)/(t^2-2)^2>0` for t>2.
Also
`r(t):=a_t/b_t=t(t-1)^2/((t-2)(t^2-t-1))`
has derivative
`r'(t)=-(t-1)(t^3+t^2-6t+2)/((t-2)^2(t^2-t-1)^2)<0`
for t>=3.

Take p<q and a base divisor set D0 missing both p,q. Put A=A(D0). Up to the common positive factor, choosing p gives
`f_p(A)=a_p(1-A/b_p)` and choosing q gives `f_q(A)=a_q(1-A/b_q)`.
At A=T_p, p is neutral versus adding nothing: `f_p(T_p)=1-T_p`. Since `T_p<T_q`, q is still harmful there, so `f_q(T_p)>1-T_p=f_p(T_p)`. Moreover `(f_p-f_q)'=-(r_p-r_q)<0`. Therefore for every `A>T_p`,

`f_p(A)<f_q(A)`.

Now let D be any finite odd-prime divisor set, p its least missing odd prime, and q>p any prime in D. Put D0=D\{q}. Because all primes below p lie in D0, the missing primes of D0 form a subset of the primes >=p. Hence
`A(D0)>=B_p>T_p`.
The preceding comparison gives

`F((D\{q})∪{p}) < F(D)`.

At the same time the squarefree divisor cost drops by the factor p/q<1. Therefore every inversion (a larger included prime above the least missing prime) can be exchanged away while improving both feasibility cost and F.

## Step 6 — exact minimizer under N<=X
For a finite support D of odd prime divisors, let `P(D)=prod_{p in D}p`. If even N<=X has support D then `2P(D)|N`, so `P(D)<=X/2`. Conversely every D with `P(D)<=X/2` is realized by `N=2P(D)`.

Repeated exchange from Step 5 converts any feasible D with k primes to the first k odd primes, strictly lowering F and also lowering P(D). Let `D_k={3,5,...,p_k}` be the first k odd primes. For the prefix D_{k-1}, the current A is exactly `B_{p_k}>T_{p_k}`, so adding p_k strictly decreases F. Hence, if

`K(X)=max{k: prod_{j<=k}p_j <= X/2}`,

then the exact minimum over even N<=X is attained at the prefix support D_{K(X)} (integer powers do not change F), canonically at

`N_y=2 prod_{3<=p<=y}p = prod_{p<=y}p`,

where y=p_{K(X)}. Thus primorial support is not merely an example: it is the exact global optimizer of F under the squarefree log-budget.

## Step 7 — sharp asymptotic and leading constant
For the canonical primorial N_y,

`S(N_y)=2 prod_{3<=p<=y} p/(p-1) * prod_{p>y}(1-1/(p-1)^2)`.

Mertens' prime product theorem and convergence of the tail product give

`S(N_y) ~ e^gamma log y`.

Also
`A(N_y)=prod_{p>y}(1-1/(p(p-1)))`.
By PNT plus partial summation,
`T_y:=sum_{p>y}1/(p(p-1)) ~ 1/(y log y)`;
the sum of squares is `o(T_y)`, so
`1-A(N_y)~T_y~1/(y log y)`.
Therefore

`F(N_y) ~ e^gamma/y`.

Since `log N_y=theta(y)~y`, and for X between consecutive primorials the maximizing y still satisfies y~log X,

`min_{4<=N<=X, N even} F(N) ~ e^gamma/log X`.

Equivalently,
`liminf_{N even, N->infty} F(N) log N = e^gamma`,
and the liminf is attained along even primorials. This gives the exact worst-case scale and the sharp leading constant. In particular a universal improvement to `(log N)^(-1+epsilon)` or to a larger leading constant is impossible using only F.

## Step 8 — Route007 audit/usefulness
Read `synthesis/PARENT_ROUTE_007_counterexample_dyadic_witness.md`. An attempted simultaneous read of `outputs/G37/RESULT.md` failed because that file does not exist (the G37 directory currently contains TRACE/scripts); this did not affect the present optimization proof.

The exact minimizer strengthens Route008 from an unspecified `F(N)>>1/log N` to the sharp universal asymptotic

`F(N) >= (e^gamma-o(1))/log N`.

Conditional on the Route006 identity and the stated arbitrary-log squarefree estimate, a sufficiently large Goldbach counterexample therefore forces

`E_triangle(N;alpha) <= -(e^gamma-o(1)) N/log N`.

For `alpha=N^(1/2)(log N)^(-L)`, the number of dyadic k-blocks is
`J=(log N)/(2 log 2)+O(log log N)`. Thus pigeonhole yields at least one block with

`E_{triangle,H}(N) <= -(2 e^gamma log 2-o(1)) N/(log N)^2`,

provided the negligible local terms are handled exactly as in Route007.

Analytic significance: this is a genuine one-log strengthening of the required bad-block magnitude (from N/log^3 N to N/log^2 N), and the leading baseline constant is now optimal. It does not change the fixed-target parity nature of the central Type-II block. Ranges already controlled with arbitrary logarithmic saving gain little qualitatively; the central/beyond-square-root range still needs a sign-sensitive bound of size o(N/log^2 N) (or a sufficiently small explicit constant at that scale). Generic large-sieve/dispersion estimates do not automatically provide this. Therefore further optimization of S(N)(1-A(N)) cannot by itself close Route007; future progress must exploit extra structure of the dyadic discrepancy.

## Step 9 — final verification
- `outputs/G42` contains exactly `TRACE.md` and `RESULT.md`.
- No Lean/lake command was run; no push was run.
- SHA-256 of `RESULT.md` (PowerShell `Get-FileHash`):
  `8b04cfcbde8d733a144594f012346264686e7c6e362e379ee5736567b8194223`.
- LWS completion reference will use this SHA-256 certificate.
