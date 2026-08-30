# G131 TRACE — adversarial least-prime Möbius outer-coefficient audit

Date: 2026-08-29  
Durable child: `goldbach-g131-260829`  
Logical session: `s_4b6a9ab6d27a48717b261f18`  
Session run: `r_83dc07a79b19e31142460f2a`

## T00 — session / isolation

Started a new Local Shell MCP logical session in Goal mode and bound it with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g131-260829 --session-id s_4b6a9ab6d27a48717b261f18
```

Binding succeeded.

Workspace writes were restricted to `outputs/G131`. No Lean/lake command was used. No push was performed.

## T01 — governing packet and protocol

Read:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G131.md`

The packet asks whether the G126 coefficient

```text
lambda_t(q) = sum_{pc=q, p<=alpha, p<P^-(c)} omega_p mu(c)c^(-t)
```

has enough special SW / well-factorability / Type-I/II structure to reduce the missing pre-Cauchy theorem, at the theorem-facing cutoff `alpha=N^(1/10-epsilon_0)`.

The protocol requires exact theorem-side hypothesis matching and an explicit first failure rather than a heuristic Goldbach claim.

## T02 — parent routes / audits read

Read the full cited route syntheses:

- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`
- `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md`
- `synthesis/PARENT_ROUTE_069_eta_phase_minimal_survivor_and_signed_target.md`
- `synthesis/PARENT_ROUTE_070_preCauchy_additive_product_interface.md`

Read the cited audit results:

- `outputs/G99/RESULT.md`
- `outputs/G106/RESULT.md`
- `outputs/G112/RESULT.md`
- `outputs/G114/RESULT.md`
- `outputs/G117/RESULT.md`
- `outputs/G118/RESULT.md`
- `outputs/G119/RESULT.md`
- `outputs/G120/RESULT.md`
- `outputs/G122/RESULT.md`
- `outputs/G126/RESULT.md`
- relevant portions of `outputs/G126/TRACE.md`

Key inherited facts checked rather than assumed:

1. G126's exact prime peel is `mu(r)=-(mu*Lambda)(r)/log r` on `r>1`.
2. The exact additive-product packet is `ab+pcd=N`.
3. Grouping `q=pc` gives the theorem target `sum_q lambda_t(q) sum_d Lambda(d)d^(-t) gamma(N-qd)`.
4. G126's first illegal Wright/AP map is the deletion of `Lambda((N-ab)/q)`.
5. `t=tau/log R` with `0<=tau=O(loglog N)` and `tau=0` is included.
6. The exact centered packet has `omega_p=1`; `omega_p=log p` is a stronger hostile derivative-weighted stress test.

## T03 — primary theorem hypotheses checked

### Wright

Read `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`.

Relevant exact source locations:

- lines 45--50: definition of Siegel--Walfisz;
- lines 54--80: Fouvry--Radziwill unbalanced convolution corollary, requiring both sequences `tau_k`-bounded and one SW;
- lines 128--148: Wright's improved unbalanced convolution corollary, same coefficient assumptions;
- lines 151--177: dispersion setup and the small-modulus mean-square input;
- line 43: even the multiplicative-convolution example `alpha=mu, beta=log` does not yield a fixed positive EH excess in full generality.

The controlled object is a multiplicative congruence `mn=a (mod q)` averaged over an AP modulus `q`.

### Maynard

Read `literature/maynard_2006.08250_source.tar`, member `Uniform.tex`.

Relevant exact source locations:

- lines 305--317: SW definition and the explicit statement that `1`, `mu`, and the prime indicator satisfy it;
- lines 337--347: main Type-II theorem, arbitrary divisor-bounded `alpha_n,beta_m`, one SW, multiplicative congruence `nm=a (mod qr)`;
- lines 364--378 and 397--408: further Type-II variants, same coefficient geometry;
- lines 727--741: an explicit Buchstab roughness decomposition into Type-II pieces;
- lines 904--908: another roughness decomposition / grouping;
- lines 1261--1265: BDH-type mean-square theorem for a SW, divisor-bounded sequence.

### Assing--Blomer--Li

Read `literature/assing_blomer_li_2005.13915.tex`.

Relevant exact source locations:

- Proposition `TypeII`, lines 582--625: two divisor-bounded sequences, multiplicative AP/dispersion geometry, large `a_1` allowed;
- proof and `PrimeAP` route beginning around lines 762ff: one prime in AP with Goldbach-sized residue allowed;
- the theorem does not impose simultaneous primality on the quotient generated after `ab=N (mod q)`.

### Standard well-factorability definition

Read the cached primary text `outputs/G38/runbo_li_2602.20917.txt`:

- lines 197--199 explicitly define a well-factorable level-`Q` weight by requiring a convolution split for every `Q=Q1 Q2`, with factors supported in `[1,Q1]`, `[1,Q2]`.
- lines 385--404 give its Condition A/SW examples.
- later Type-II sections confirm the standard distinction between SW coefficient sequences and factored modulus weights.

## T04 — exact structural simplification

From canonical support

```text
q=pc, p<=alpha, p<P^-(c), mu(c)!=0
```

one gets:

- `p=P^-(q)` uniquely;
- `(p,c)=1`;
- `c` squarefree and therefore `q` squarefree;
- conversely every squarefree `q` with `P^-(q)<=alpha` has the unique representation `p=P^-(q)`, `c=q/p`.

Thus exactly

```text
lambda_t(q)
 = omega_{P^-(q)} mu(q/P^-(q)) (q/P^-(q))^(-t)
 = -omega_{P^-(q)} mu(q) (q/P^-(q))^(-t)
```

on that support, zero otherwise.

For `omega=1,t=0`:

```text
lambda_0(q) = -mu(q) 1_{P^-(q)<=alpha}.
```

No replacement by ordinary `mu(q)` is legal.

## T05 — canonical versus clean selector

Canonical: `P^-(c)>p`.

Clean: `P^-(c)>alpha`.

Canonical permits several primes `<=alpha` in `q`; only the least one is distinguished. Clean makes `p` the unique prime `<=alpha` and gives the exact fixed convolution

```text
a(p)=omega_p 1_{p<=alpha prime}
b_t(c)=mu(c)c^(-t)1_{P^-(c)>alpha}
lambda_t^clean = a*b_t.
```

But canonical-clean difference contains, for example, every squarefree `q=p1 p2` with `p1<p2<=alpha`, so the clean packet is not a free replacement.

## T06 — hostile interval-mean test

For unit weight and

```text
alpha < Q,  2Q < alpha^2,
```

every composite `q in (Q,2Q]` has least prime `<alpha`, while primes have least prime `q>alpha`. Therefore exactly

```text
lambda_0(q) = -mu(q) - 1_prime(q)
```

through the whole dyadic interval.

Hence

```text
sum lambda_0 = -sum mu - (pi(2Q)-pi(Q)) ~ -Q/log Q.
```

This refutes any claim that the Möbius appearance alone makes the `q`-sum small.

A first finite-check attempt used `sympy`, which is not installed in the Local Shell Python environment; it failed before any workspace write. I then rewrote the check with a pure-Python sieve. The successful check was preserved as `outputs/G131/check_lambda.py`.

Finite exact checks:

- structural formula: zero failures for `alpha=5,11,23`, `t=0,0.3,1`, `q<300`;
- interval identity: exact at `(alpha,Q)=(101,1500)` and `(53,500)`;
- canonical/clean support examples behave as predicted.

## T07 — rough Möbius SW proof

Needed auxiliary sequence:

```text
rho_{y,t}(n)=mu(n)n^(-t)1_{P^-(n)>y}.
```

Goal: logarithmic-modulus SW uniformly in the moving threshold `y`.

I used a two-regime proof.

### T07a — small y

Set `Y0=exp((log X)^(1/4))`. For `y<=Y0` and a Dirichlet character `chi mod k`, the exact twisted Dirichlet series is

```text
1/L(s,chi) * product_{ell<=y, ell not| k} (1-chi(ell)ell^(-s))^(-1).
```

On the classical SW zero-free contour, the finite Euler product grows by `exp(O((log X)^(1/4+o(1))))`, smaller than the `exp(-c sqrt(log X))` contour saving. A possible exceptional real zero for conductor `<=log^B X` is handled in the usual ineffective Siegel-Walfisz way: Siegel's theorem is strong enough at logarithmic conductor to retain arbitrary log saving.

Partial summation inserts `n^(-t)` with only polynomial `1+t` cost.

### T07b — large y

For `y>Y0`, expand a squarefree rough number as an ordered product of distinct primes `>y`. Fix all but one prime; the AP condition becomes one prime in a reduced class modulo the small modulus. The remaining prime is at least `y`, so prime SW gives an error exponentially small in `sqrt(log y)`.

Summing over the fixed factors is harmless because

```text
product_{y<p<=2X}(1+1/p) << log X/log y << (log X)^(3/4).
```

Distinctness and auxiliary coprimality restrictions cost at most divisor factors and `X/y`, both log-power negligible here.

This yields arbitrary-log SW uniformly in `y`; large moduli in the formal SW definition are then handled trivially after choosing the small-modulus cutoff exponent in terms of `A`.

Power-sized pointwise moduli are not promoted: exceptional characters are a genuine classical obstruction there.

## T08 — SW for lambda_t

On `q~Q`, split `c=1` and `c>1`.

- `c=1`: `q=p<=alpha`, so the coefficient is either the prime indicator (`omega=1`) or prime log weight (`omega=log p`); classical SW applies.
- `c>1`: `p<P^-(c)` implies `c>p`, hence `p<sqrt(q)` and `c~Q/p >> sqrt(Q)`. The residue relation is

```text
pc=a (mod k) <=> c=a p^(-1) (mod k).
```

Apply T07 to each `c`-sum. Summing the errors over `p` loses `sum 1/p << loglog Q`; `omega=log p` loses one further `log Q`. Both are absorbed by asking for extra logarithmic saving in T07.

Therefore centered `lambda_t` is SW in the exact Wright/Maynard sense over the G126 Mellin range.

Coefficient size:

- centered `omega=1`: `|lambda_t|<=1`, directly divisor-bounded;
- `omega=log p`: `|lambda_t|<=log q`, **not** literally bounded by a fixed `tau_k(q)` (semiprime `q=2r` gives fixed `tau_k` but growing log). Normalize by `log(2Q)` on a dyadic block or pull out `log P`; arbitrary log-saving theorems absorb this scalar. This is a real written-hypothesis issue but not the G126 structural obstruction.

## T09 — exact well-factorability obstruction

Let `D>>alpha`, choose a prime `r` with

```text
sqrt(D) < r <= D/2
```

and set `q=2r<=D`. Then for canonical, and for clean once `r>alpha`,

```text
lambda_t(2r) = -omega_2 r^(-t) != 0.
```

For the balanced split `D1=D2=sqrt(D)`, every convolution of factors supported on `[1,D1]`, `[1,D2]` vanishes at `2r`: the divisors are only `1,2,r,2r` and every factorization contains a factor `>sqrt(D)`.

Thus `lambda_t` is not well-factorable. Every finite/bounded linear combination of level-`D` well-factorable sequences has the same zero at this test point, so that possibility is also excluded. A balanced three-factor split gives the same obstruction to triply well-factorable representation.

Pure-Python finite checks at `D=10^4,10^5,10^6` found the expected empty balanced factorization set and nonzero `lambda_0(2r)`.

## T10 — Type-I/II decomposition survives

Clean selector: exact fixed short-long convolution.

Canonical selector, on `P<p<=2P`:

```text
1_{P^-(c)>p}
 = 1_{P^-(c)>2P} + 1_{p<P^-(c)<=2P}.
```

In the second term, put `ell=P^-(c)`:

```text
c=ell*c1, p<ell<=2P, P^-(c1)>ell, mu(c)=-mu(c1).
```

This gives an exact trilinear Buchstab piece; iteration / separation gives standard Type-I/II/multilinear pieces. This agrees with Maynard's primary roughness decompositions.

Conclusion: **Buchstab/Type-I/II decomposable yes; classical well-factorable no.**

## T11 — exact recombination test

The strongest check against falsely multiplying “Möbius cancellation” by “prime cancellation” is algebraic. For squarefree `r`:

```text
sum_{cd=r} mu(c)c^(-t) Lambda(d)d^(-t)
 = r^(-t) (mu*Lambda)(r)
 = -r^(-t) mu(r) log r.
```

Thus globally combining `lambda_t(q)` with the second prime `Lambda(d)d^(-t)` simply reverses G126's prime peel. The second prime is not an independent cancellation source.

## T12 — theorem-interface audit after SW promotion

### Wright

Coefficient conditions are now satisfied for centered `lambda_t`, but only if `lambda_t` appears as one of the multiplicative sequences `alpha_m,beta_n`. G126 instead has `q` as the outer modulus/dilation and the mandatory quotient prime

```text
Lambda((N-ab)/q).
```

The same first illegal deletion remains.

### Maynard

The SW and roughness side is legal in principle; Maynard explicitly Buchstab-decomposes rough support. But his Type-II statements still concern `nm=a (mod qr)`. Moving G126's `q` into the `n` slot changes the variable geometry. The additive equality `ab+qd=N` and prime `d` remain.

### ABL

ABL permits general divisor-bounded multiplicative coefficients and a Goldbach-sized residue, so neither coefficient size nor residue size is the first failure. It still controls a one-prime/AP or post-dispersion multiplicative object, not simultaneous primality of the reflected quotient.

## T13 — t=0 endpoint audit

G126 uses

```text
1/log(cd) = 1/log R * integral_0^infty c^(-tau/log R)d^(-tau/log R) d tau.
```

The interval `0<=tau<=1` contributes at the natural `1/log R` scale. Therefore positive-`t` decay cannot eliminate the hard `t=0` coefficient. Any route relying on a strong `c^{-1}` or fixed-positive-`t` `l^1` gain does not address the required uniform theorem.

## T14 — first Cauchy / diagonal failure

Since coefficient SW and Buchstab decomposition pass, the first failure is later:

1. fixing `q` and deleting the quotient prime changes the problem;
2. alternatively, Cauchying the signed outer `q` family generates a diagonal with `|lambda_t(q)|^2`, destroying `mu(c)`.

G126/G118 show that the resulting diagonal/main cannot be declared below the global `N/log N` margin from coefficient norms alone. A future theorem must retain an explicit main/diagonal and recombine it with Route064/Route006 centering.

## T15 — final verdict

Classification selected: **(B) partial**.

What is genuinely gained:

- exact closed form for `lambda_t`;
- proved SW property;
- legal centered divisor bound / normalizable `log p` stress weight;
- exact Buchstab/Type-I/II decompositions;
- coefficient-side uncertainty in G126 is materially narrowed.

What is not gained:

- no classical well-factorability or triply well-factorability;
- no small dyadic mean in general;
- no pointwise power-modulus SW;
- no transplant into Wright/Maynard/ABL that retains the simultaneous prime quotient;
- no control of G126 theorem (47);
- no Goldbach proof.

The revised minimal theorem can assume the explicit SW/Buchstab coefficient for free, but must still prove new joint pre-Cauchy cancellation for `ab+pcd=N` with the exact main/diagonal retained.

## T16 — final validation / RESULT hash

`outputs/G131/check_lambda.py` completed successfully with `G131 finite checks: PASS`.

Final `RESULT.md` SHA-256:

```text
81181def0e1930cee55ebb5f1668b25b1eb733f0d9f33c97ac1c5e8be477fa42
```

The final output directory contains only `RESULT.md`, `TRACE.md`, and `check_lambda.py`.
