# G276 TRACE — coordinate change / selector convolution orders

Date: 2026-08-30
Role: research
Durable child: `goldbach-g276-260830`
Logical session: `s_b9bbb10bfffe57ee7bc971f0`

## Discipline / sources read

Read independently, without opening any sibling `RESULT.md` or `TRACE.md`:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G276.md`
- `synthesis/PARENT_ROUTE_109_nonboundary_Mobius_selector.md`
- `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`
- `synthesis/PARENT_ROUTE_116_centered_nonboundary_prime_selector_candidate.md`
- `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`
- `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`
- `synthesis/PARENT_ROUTE_120_selector_zero_moment_but_first_log_moment_revives.md`
- `synthesis/PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md`
- `synthesis/PARENT_ROUTE_122_quantitative_polynomial_uniformity_near_miss.md`

Primary-source check actually used below:

- M. Ram Murty and Akshaa Vatwani, **“A remark on a conjecture of Chowla”**, *J. Ramanujan Math. Soc.* 33 no. 2 (2018), 111–123. Local PDF `literature/murty_vatwani_chowla.pdf`.
- Proposition 3, printed p. 115, explicitly states: for every `A>0` there exists `B=B(A)` such that
  `sum_{q <= x^(1/2)/(log x)^B} max_{a mod q} max_{y<=x} |sum_{n<=y,n=a mod q} mu(n)| << x/(log x)^A`.
  The maximum is over all residue classes, not only reduced classes, and over all endpoints `y<=x`. Murty–Vatwani attribute it to Corollary 1 of Siebert–Wolke (1971). The original Siebert–Wolke paper is not locally archived.

No Lean/lake commands were run. No push.

## Setup

Write

`L = log N`,
`R = exp((log log(3N))^3) = N^{o(1)}`,

and

- `b_R(s) = mu(s) 1_{s<=R}`,
- `h_R(h) = 1_{P^+(h)<=R}`,
- `a_R(u) = mu(u) 1_{P^-(u)>R}`,
- `nu_R(n) = mu(n) 1_{s_R(n)<=R}`.

Route109 gives `nu_R=b_R*a_R`. Independently, Euler factors give the exact identity

`a_R = h_R * mu`.

Indeed, at primes `p<=R`, convolution with the full geometric `h_R` Euler factor cancels the Möbius factor; at primes `p>R`, only the `h=1` term remains, leaving the squarefree Möbius Euler factor. Hence

`nu_R = b_R*h_R*mu = c_R*mu`, where `c_R=b_R*h_R`.

After also opening `Lambda=mu*log`, the reflected prime-selector face has the exact fully opened form

`P_R(N) = sum_{d k + s h m = N} mu(d) mu(s) mu(m) log k`,

with `s<=R` and `P^+(h)<=R`.

Equivalently,

1. `b*a` order:
   `P_R(N)=sum_{d k+s u=N} mu(d) mu(s) a_R(u) log k`, `s<=R`.
2. `c*mu` order:
   `P_R(N)=sum_q c_R(q) sum_{d k+q m=N} mu(d)mu(m)log k`.
3. `e*h` order, with `e_R=b_R*mu`:
   `P_R(N)=sum_{d k+t h=N} mu(d)e_R(t)h_R(h)log k`.

All signs were retained in these identities.

## Order 1: `c_R*mu` — best compression, but the unit slope survives exactly

Route118 proves

- `c_R(q)=0` for `2<=q<=R`;
- after the signed high-`q` tail, only `q=1` or `R<q<=Q_A` remains, with
  `Q_A=exp(O_A((log log N)^4))=N^{o(1)}`;
- `sum |c_R(q)|/q << (log R)^2` and
  `sum |c_R(q)| tau(q)/q << (log R)^4`;
- for `X_q=N/q`, the Möbius-BV actual-modulus range
  `d/(d,q) <= X_q^(1/2)/(log X_q)^B`
  is arbitrary-log negligible.

The `q=1` contribution is exactly

`U(N)=sum_{d k+m=N} mu(d)mu(m)log k
     =sum_{d,k} mu(d)mu(N-dk)log k`.

After the already-certified square-root collar, this is the Route111/121 hard affine two-Möbius slice, up to the harmless `m<=R` endpoint. That endpoint is at most `R L = N^{o(1)}L = o(N/L)` before any cancellation is requested.

Thus compression does not create a second selector averaging variable; it exposes the fixed-target obstruction in its cleanest form.

## Order 2: `b_R*a_R` — atom hidden, but one-variable rough-Möbius Fourier control loses `N^{1/2}`

The exact form is

`P_R(N)=sum_{s<=R} mu(s) sum_{u<N/s} a_R(u) Lambda(N-su)`.

Route109 supplies, for macroscopic `Y`, arbitrary-log one-variable Fourier cancellation

`sup_beta |sum_{u<=Y} a_R(u)e(u beta)| <<_B Y/L^B`.

This is not sufficient at fixed `N`. For fixed `s`, Fourier inversion and Cauchy only on the partner Fourier integral give

`|T_s| <= ||S_{a,s}||_infty ||S_Lambda||_1
       <= (N/(s L^B)) (sum_{n<=N} Lambda(n)^2)^(1/2)`.

Using only the trivial `Lambda(n)<=L`,

`(sum Lambda(n)^2)^(1/2) <= N^(1/2)L`,

so

`|T_s| << N^(3/2)/(s L^(B-1))`.

Even after summing the short selector coefficient reciprocally,

`sum_{s<=R}|T_s| << N^(3/2) log R / L^(B-1)`.

Relative to the required `N/L`, the loss is

`N^(1/2) log R / L^(B-2)`,

which diverges for every fixed `B`. This quantifies the exact forbidden early-Cauchy loss: arbitrary powers of `log N` cannot pay for the missing `N^(1/2)`.

So `b*a` hides the `q=1` atom syntactically, but does not supply a fixed-target averaging source.

## Cross-side gcd change in the `b*a` form

There is one mildly useful exact coordinate change. In a nonzero term, `d` and `s` are squarefree. Put

`g=(d,s)`, `d=g alpha`, `s=g beta`.

Then `g,alpha,beta` are pairwise coprime and squarefree, and

`mu(d)mu(s)=mu(alpha)mu(beta)`.

The equation becomes

`alpha k + beta u = N/g`,

so necessarily `g|N`, with `g beta=s<=R`. Hence exactly

`P_R(N)= sum_{g|N, g<=R} mu(g)^2
          sum_{beta<=R/g,(beta,g)=1} mu(beta)
          sum_{alpha>=1,(alpha,g beta)=1} mu(alpha)
          sum_{alpha k+beta u=N/g} a_R(u)log k`,

where the Möbius coefficients themselves enforce squarefreeness.

This does cancel the shared gcd sign `mu(g)^2`, but it does **not** create an averaged Goldbach target. The new targets are only the deterministic divisor family `N/g` with `g|N`, `g<=R`; there are at most `R=N^{o(1)}` possible `g`, and `beta<=R/g` is also subpower.

For fixed `(g,alpha,beta)`, since `(alpha,beta)=1`, all solutions lie on one lattice line

`k=k_0+beta t`, `u=u_0-alpha t`.

Thus the linear Diophantine equation itself supplies only one free solution parameter `t`. Any second long variable must be the slope/modulus `alpha`; this is again the fixed-target two-Möbius architecture, not a new common-shift average.

## Order 3: `(b_R*mu)*h_R` — the internal Möbius is reinforced on the rough sector

Define

`e_R(t)=(b_R*mu)(t)=sum_{s|t,s<=R} mu(s)mu(t/s)`.

This order does not reveal a new oscillatory coefficient. If `P^-(t)>R`, the only divisor `s<=R` is `s=1`, so exactly

`e_R(t)=mu(t)`.

More generally, for squarefree `t`, every nonzero divisor term has the same sign:

`e_R(t)=mu(t) # {s|t : s<=R}`.

Hence grouping `b_R` with the final Möbius does not cancel the unit Möbius component; on the entire `R`-rough sector it leaves it unchanged, and on squarefree integers it adds divisor multiplicity coherently. The remaining `h_R` factor is unsigned. This is worse, not better, for the desired two-sign cancellation.

## Fully open `b_R*h_R*mu`: a long smooth variable does not enlarge the BV range

One might refuse to compress `q=sh` so that the smooth factor `h` looks like a second long variable:

`d k + s h m=N`.

But for fixed `(s,h,d)`, the progression geometry depends only on the product `q=sh`. Put

`g=(d,sh)`, `d=g a`, `sh=g b`, `(a,b)=1`.

Solvability forces `g|N` and gives

`a k+b m=N/g`.

The actual Möbius progression modulus is therefore exactly

`a=d/(d,sh)=d/(d,q)`,

and the ambient length is exactly

`X=N/(sh)=N/q`.

These are precisely the modulus and length in Route118. Thus opening `q` into `(s,h)` does **not** enlarge the Möbius-BV Type-I region by even a power or logarithm; recompressing the fibres gives the same theorem-facing coordinate.

If one instead tries to regard `h` and `k` as two independent long variables, then

`m=(N-dk)/(s h)`

is determined and comes with the divisor spike `1_{sh | N-dk}`. This is not a two-dimensional box of independent polynomial shifts; it is a factorization of the fixed polynomial value `N-dk`. Fixed `N` remains explicit.

## Unit-fibre invariance under selector-only regrouping

The two non-Möbius selector factors satisfy

`b_R(1)=h_R(1)=1`.

In the fully opened expansion, the fibre

`(s,h)=(1,1)`

is exactly

`sum_{d k+m=N} mu(d)mu(m)log k`.

Any regrouping obtained solely from associativity/commutativity of the selector-side Dirichlet convolutions either:

- exposes this fibre as `q=1` (`c_R*mu`), or
- hides it inside a grouped coefficient (`b_R*a_R` or `e_R*h_R`).

It cannot turn the factorization `1=sh` into a long selector variable: positive integers multiplying to one are individually one. Therefore any estimate stable under reopening/localizing the selector factors necessarily contains the hard unit fibre. The only logically possible escape is a **nonlocal cross-fibre cancellation theorem** that mixes `(s,h)=(1,1)` with `sh>R` correction fibres across different additive shares. Route121 already shows there is no same-share `q>R` correction on selector-retained shares.

This is a coordinate-change no-go, not a lower bound: it does not rule out such a specially weighted global cross-share theorem.

## Determinant / two-long-variable audit

After every legal order examined:

- selector-derived outer parameters are either `s<=R`, or after compression `q<=Q_A=N^{o(1)}`, or deterministic divisors `g|N` bounded by one of these subpower cutoffs;
- fixing those parameters reduces the equation to one lattice line `a k+b m=M` with `M=N/g` fixed;
- the remaining long sign variables are the same affine two-Möbius pair already isolated by Routes111/117/121;
- no coordinate order creates a macroscopic independent average in the target `N` or in a common additive shift.

So the requested “two genuinely long independent variables and no isolated q=1 atom” was not obtained. The first exact obstruction is the selector unit fibre, together with the fact that hiding it in `a_R` gives only one-variable pseudorandomness whose natural Fourier/Cauchy use loses `N^(1/2)`.

## Finite algebra sanity check (not proof)

A local Python check (no files written) verified for `R=3,5,7`, `n<=80` that

- `a_R=h_R*mu`,
- `nu_R=b_R*a_R`,
- `nu_R=(b_R*h_R)*mu`.

For `N=60,R=5`, direct `Lambda ⊕ nu_R` and the fully opened five-variable sum agreed to floating error (`~7e-15`). This was only a sign/convolution sanity check.

## Candidate reusable statement

**Selector convolution-order no-free-lunch lemma.** For the G276 selector factors `b_R,h_R,mu`, associative/commutative reordering alone cannot remove the hard fixed-target two-Möbius fibre. Compression `b_R*h_R` exposes it as the isolated `q=1` atom; compression `h_R*mu` hides it in `a_R` but available one-variable Fourier cancellation loses `N^(1/2)` against the reflected prime partner; compression `b_R*mu` leaves the Möbius coefficient exactly unchanged on the `R`-rough sector. Fully opening all factors yields the same actual progression modulus `d/(d,sh)` and length `N/(sh)` as Route118 after `q=sh`, so the certified BV region is coordinate-invariant. Any genuine improvement must therefore be a new nonlocal fixed-`N` cross-fibre theorem, not a convolution reorder.

Goldbach remains OPEN.

## Freeze / completion audit

`RESULT.md` was frozen read-only after the final structural audit.

Final SHA-256:

`d818dc4f722e7f02c42e4df87f44684818bfc01d129b8d5b3c6e8c1723e0aa75`

No edits to `RESULT.md` are permitted after this hash.
