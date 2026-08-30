# G57 TRACE — hostile audit of Route035 canonical Omega=4 two-dimensional upper sieve

Status: completed.

Durable logical session: `s_045257cf34887f7b5257f635`, run `r_34c1ce3d6b73cee438448285`, bound to LWS child `goldbach-g57-260829`.

Constraints observed: write only under `outputs/G57`; no Lean/lake; no push.

## 1. Inputs read

Read in full:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G57.md`
- Routes 006 (both current signed-scalar/triangular notes), 011, 018, 019, 026, 027, 028, 035
- `outputs/G54/RESULT.md` and `outputs/G54/TRACE.md`

Primary/standard source checks started:

- Jing-Jing Huang and Huixi Li, *On a variant of the Elliott-Halberstam conjecture and the Goldbach conjecture* (2019 PDF), especially Lemma 1. The statement requires `log N << log R` and gives the two initial sums with errors `O(exp(-c sqrt(log R)))`.
- Robert C. Vaughan, Math 571 Chapter 4 *The Selberg Sieve* (2025 lecture notes), twin-prime example: for the polynomial product of two primitive linear factors, the local root function has generic value 2 and the interval counting remainder is bounded by the number of roots. This is the standard model needed for Route035.

## 2. First hostile algebra checks

### Quarter shell

From `p1 p2 > alpha = N^(1/2)/(log N)^L`, ordering `p1<=p2<=p3<=p4`, and product `<N`:

- `p2^2 >= p1 p2 > alpha`, hence `p2 > N^(1/4)(log N)^(-L/2)`;
- `(p1p2)p2^2 <= (p1p2)(p3p4)<N`, hence `p2 < N^(1/4)(log N)^(L/2)`;
- `p1 > alpha/p2 > N^(1/4)(log N)^(-3L/2)`;
- `p3^2 <= p3p4 < N/(p1p2) < N^(1/2)(log N)^L`, hence `p3 < N^(1/4)(log N)^(L/2)`;
- `p4 < N^(1/2)(log N)^L/p3 < N^(1/4)(log N)^(3L/2)`.

So Route035 (2.1) is algebraically correct. The shell has logarithmic width `3L log log N+O_L(1)` in log-scale, hence `O_L(log log N)` dyadic intervals per variable and `O_L((log log N)^4)` four-boxes.

If a dyadic box `(Pi,2Pi]` intersects the physical region, the intersecting tuple gives `P1P2P3P4<N`; consequently every point in the enlarged product box has product `<16N`. This part is correct.

### Exact local root count for the two forms

For fixed `A=p1p2p3`, put `F(t)=t(N-At)`. For a prime `q`, let `rho(q)` be the number of roots of `F` mod `q`.

If `(A,N)=1`:

- `q` divides neither `A` nor `N`: `rho(q)=2`;
- `q|A` xor `q|N`: `rho(q)=1`;
- because `N` is even and quarter-shell primes are odd for large N, `rho(2)=1`.

Thus the exact singular factor is

`S(A,N)=prod_q (1-rho(q)/q)(1-1/q)^(-2)`

`= 2 C_2 * prod_{q|AN, q>2} (q-1)/(q-2)`,

where `C_2=prod_{q>2} q(q-2)/(q-1)^2`.

If a prime divides both `A` and `N`, then `rho(q)=q`: the product has a fixed prime divisor and the dimension-2 admissible sieve is singular. This is exactly the `(A,N)>1` sector that must be split off, not silently included in (4.1).

### No dimension-1 degeneration from many divisors of N

When `(A,N)=1`, exceptional primes `q|AN` merely change `rho(q)` from 2 to 1. They contribute the correction product above. Even if N contains a primorial segment, the correction is only `O(log log N)`; the generic primes still have `rho(q)=2`, so the sieve remains dimension 2. This is not a true dimension-1 collapse.

Further derivations and the exact Route011 H-range are pending.


## 3. Standard upper-sieve source and exact local factor

Primary/standard source verification:

- Huang--Li, arXiv:2005.03811, Lemma 1 was inspected in the author PDF. Its stated hypothesis is `log N << log R`; the two conclusions are the `mu(d)/phi(d)` logarithmic initial sum equal to the Goldbach singular series plus `O(exp(-c sqrt(log R)))`, and the unweighted initial sum `O(exp(-c sqrt(log R)))`.
- Robert C. Vaughan, *Math 571 Chapter 4: The Selberg Sieve*, Examples 4--5 was inspected. Example 4 records the standard twin-prime sieve data `A_d=(rho(d)/d)X+R_d`, `rho(p)=2` generically and `|R_d|<=rho(d)`. Example 5 gives the Goldbach analogue with `rho(p)=1` for primes dividing the target and `rho(p)=2` otherwise. This is exactly the CRT mechanism needed here.

For `F(t)=t(N-At)` with `(A,N)=1`, direct CRT gives the multiplicative root count used in RESULT:

`rho(2)=1`, `rho(q)=2` for odd `q` not dividing `AN`, and `rho(q)=1` for odd `q|AN`.

Therefore

`S(A,N)=2 C_2 prod_{q|AN,q>2}(q-1)/(q-2)`.

The local correction obeys

`(q-1)/(q-2) = q/(q-1) * (1 + 1/(q(q-2)))`.

The second factor has an absolutely convergent Euler product, so the correction is bounded by a constant times `rad(AN)/phi(rad(AN)) << log log(3AN) << log log(3N)`.

A pure-Python numerical sanity check (not used as proof) verified this algebra prime-by-prime through `10^5` and showed the primorial correction growing proportionally to `log log` rather than a power of `log`. An earlier optional check attempted to import `sympy` and failed because that package is absent; it made no workspace changes. The replacement dependency-free check succeeded.

## 4. Arbitrary p4 subinterval and dimension attack

For fixed `p1,p2,p3`, all physical restrictions on `p4` are interval restrictions, so the allowed set is a single interval `J` inside `(P4,2P4]`.

To avoid any short-interval ambiguity, enlarge `J` to the entire dyadic `p4` interval of length `X=P4`. For squarefree sieve modulus `d`, CRT gives exactly

`#{t in interval: d|t(N-At)} = rho(d) X/d + O(rho(d))`,

uniformly in `A,N`. The classical Selberg upper sieve therefore applies with the local product above. Prime values of the reflected form below the chosen small-prime sieve level are separately power-negligible; the actual variable prime `t~P4` is automatically above that level. This gives the uniform `P4/log^2 P4` count needed by Route035.

Hostile dimension-1 search: the only genuine fixed-divisor collapse is a prime `q|(A,N)`, for which `N-At` is identically divisible by `q`. It is split separately. If `(A,N)=1`, even a primorial-like `N` merely changes `rho(q)` from 2 to 1 at its prime divisors. The total correction is `O(log log N)` and generic primes retain two forbidden residue classes. No global logarithm is lost.

## 5. Proper prime powers

For `(A,N)=1` and `N-Ap4=ell^e`, `e>=2`:

- `ell<=sqrt N`;
- the quarter-shell lower bounds give `A>N^(3/4)(log N)^(-5L/2)>sqrt N`, hence `ell<A` uniformly;
- `ell` is a unit modulo every `p_j|A`;
- modulo `p_j`, the number of solutions to `x^e=N` is at most `gcd(e,p_j-1)`;
- CRT gives at most `prod_j gcd(e,p_j-1)<=e^3` roots modulo `A`, explicitly allowing the gcds to be large;
- because `ell<A`, each root class gives at most one positive `ell`;
- summing `e^3` for `2<=e<=log_2 N` costs `O(log^4 N)` per triple.

Using `P1P2P3<N/P4` and the quarter-shell lower bound on `P4`, even after discarding all prime-density savings and restoring both logarithmic weights plus all box losses, this is `N^(3/4+o(1))`.

A dependency-free finite CRT sanity check on several small squarefree moduli verified `#roots <= prod gcd(e,p_j-1) <= e^3`; it is diagnostic only.

## 6. The fixed-divisor sector gcd(A,N)>1

If one prime `p|A` also divides `N`, every reflected value is divisible by `p`. A nonzero von Mangoldt value must therefore be `p^e`. If two distinct primes of `A` divide `N`, the reflected value has two distinct prime divisors and Lambda vanishes.

In the one-shared-prime case, quarter-shell size forces `e=O_L(1)`, and each exponent determines at most one `p4`. The number of quarter-shell prime divisors of `N` is `O_L(1)` by multiplying their lower bounds. After selecting the shared prime, the other two primes in `A` are the only free quarter-scale variables; `p4` is determined. Total weighted size is `N^(1/2+o(1))`.

A prime divisor of `N` that equals the variable `p4` but does not divide `A` is not a fixed divisor of both forms; it is included in the ordinary `q|N` local correction and is harmless.

## 7. Log budget and box budget

For each proper-prime reflected box:

- fixed triple two-form sieve plus reflected `Lambda` costs `P4 loglog N / log N`;
- the other three prime boxes cost `P1P2P3/log^3 N`;
- intersecting boxes have `P1P2P3P4<N`;
- before the Route006 coefficient the box is `O(N loglog N/log^4 N)`;
- restoring `|mu(d)log d|<=log N` gives `O(N loglog N/log^3 N)`;
- the four-variable dyadic partition costs `(loglog N)^4`.

Thus the final proper-prime term is `O_L(N (loglog N)^5/log^3 N)=o(N/log^2 N)`. Proper prime powers and fixed-divisor cases are power smaller.

If one additionally sums over all root-adjacent dyadic H, order gives `k=p3p4>=p2^2>=p1p2=d>alpha`, while `dk<N` gives `k<N/alpha`. Hence `alpha/2<H<N/alpha`, only `O_L(loglog N)` H-blocks. Even this extra loss leaves `o(N/log^2 N)`.

## 8. Route011 mean: exact Huang--Li range

For a nonempty block, `J_{H,m}` is a difference of two initial sums whose cutoffs are both comparable to `H`. Huang--Li Lemma 1 can be applied uniformly by this proof when

`log N << log H`,

for example `H>=N^delta` with fixed `delta>0`. It is not a cited theorem for arbitrary subpolynomial `H`.

Writing `log(k/m)=log(R/m)-log(R/k)` gives each initial sum as

`-S(N)+O(log N exp(-c sqrt(log R)))`.

The common `-S(N)` cancels between endpoints. Hence the block mean is `O_A(N/log^A N)` for every fixed A in the stated H-range.

The canonical cell automatically satisfies a much stronger lower bound: `k=p3p4>=p2^2>=p1p2=d>alpha`; since `k<2H`, `H>alpha/2=N^(1/2)(log N)^(-L)/2`. Thus `log H=(1/2+o(1))log N`, and the mean estimate is valid independently of Route011's later physical-BV condition `H>=sqrt N (log N)^R`.

## 9. Verdict checkpoint

No hostile check refuted the canonical physical Omega=4 deletion. The only repairs are presentational/quantitative:

1. state the full singular factor including `2C_2`;
2. state the actual Huang--Li hypothesis `log N << log H` for the block-mean proof rather than suggesting arbitrary subpolynomial H.

Neither repair changes the root-adjacent conclusion. `RESULT.md` records the self-contained proof and keeps the G54 limitations: no Wu-to-Route006 transport is supplied and noncanonical/unbalanced higher-Omega cells remain open.


## 10. Completion record

`RESULT.md` SHA-256:

`B71DDDD35BF56EBA4D3E81E0137442EC7486689E5E44A53C5AD2BCB2679E2DE9`

Final scoped check: `outputs/G57/` contains exactly `TRACE.md` and `RESULT.md`; both have zero trailing-whitespace lines and no NUL bytes. No Lean/lake and no push were run.
