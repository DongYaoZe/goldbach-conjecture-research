# G86 RESULT — exact high-face cancellation, with a surviving semiprime invariant

Status: **[proved exact high-side cancellation + proved no-go for complete same-support algebraic cancellation]**. Goldbach remains open.

## Main result

For the Route006 physical high-divisor coefficient

`H_alpha(m) = -sum_{d|m, d>alpha} mu(d) log d`,

there is an exact Boolean-face identity. If `m=pA`, `p>alpha`, `(p,A)=1`, then every divisor `pe` (`e|A`) lies on the high side and

`-sum_{e|A} mu(pe) log(pe) = -Lambda(A)`.

Hence

`H_alpha(pA)=H_alpha(A)-Lambda(A)`.

In particular, if `A` is squarefree composite,

`H_alpha(pA)=H_alpha(A)`.

### Canonical Route053/G80 Omega=3 cell

Let

`m=p1 p2 p3`, `p1<p2<p3`,

with

`p1,p2<alpha<p1p2` and `p3>alpha`.

The three Route053 low-complement terms `k=1,p1,p2` have exact combined coefficient

`C_low=-log p3`.

The separate high factorization

`(d,k)=(p3,p1p2)`

has coefficient `+log p3`. Therefore

`boxed: C_low + C_{d=p3,k=p1p2}=0`.

Equivalently, **all four high divisors containing `p3` cancel as a complete Möbius face**. The only surviving canonical high-divisor term is

`(d,k)=(p1p2,p3)`

with coefficient

`boxed: -log(p1p2)`.

So G86 does find a genuine, same-`m`, pre-absolute-value, non-circular cancellation of the isolated Route053/G80 low derivative.

## Why this is not a new saving

This exact cancellation merely changes coordinates:

`log(p3/(p1p2)) - log p3 = -log(p1p2)`.

Route053 spends the `+log p3` vertex in reciprocal pairing, giving a small log-ratio but leaving `-log p3`. G86 instead spends the same vertex to kill `-log p3`, which restores the bare semiprime derivative `-log(p1p2)`. The positive vertex cannot be used twice.

The G80 PNT averaging obstruction transfers to the survivor. In G80's boxes

`p1p2 in [0.42,0.4331] sqrt(X)`,
`p3 in [0.45,0.46] sqrt(X)`,
`q=N-p1p2p3` prime,

so `log(p1p2)/log p3 -> 1` uniformly. Thus the surviving physical weight

`-(log(p1p2))(log q)`

has the same main scale as G80's `-(log p3)(log q)`. The same averaging argument gives infinitely many even targets with a negative contribution of order `N/log^2 N`. Hence the face collapse does **not** produce uniform little-o.

## Exhaustion of matching neighboring sectors

On the proper-prime tuples `n=q` used by G80:

- Route038 positive HB-Möbius-slot sectors (`t>=1`) vanish pointwise: a nonunit slot `<=U<q` cannot divide prime `q`.
- Route040 has `F_1(q)=log q` and `F_s(q)=0` for `s>=2`; there is no `F4` or higher pure-sector partner.
- Route049's stable tail satisfies `Q(q)=0` pointwise. Completing it globally reintroduces the explicit `Lambda`/Goldbach term.
- Route050's `t=2, Omega(R)=4` prime-side sector requires a nontrivial composite factorization of `n`, so it has no support at proper prime `q`.
- Wu 2008's canonical `Omega=3` point coefficient `3+1-2-2=0` belongs to a **one-sided** Chen/Wu sieve certificate, not an equality for the Route006 logarithmic derivative. Wu's proof already drops a nonnegative term; Li's `S11` switching factors a different switched variable `A'`. No same-`m` exact partner for `-log(p1p2)` is produced.

The only same-`m` coefficient that exactly cancels the final `-log(p1p2)` is the Route006 low-divisor piece

`+log p1 + log p2 = +log(p1p2)`.

But adding it is precisely

`L_alpha(m)+H_alpha(m)=Lambda(m)=0`

for the composite squarefree complement. Globally that reconstructs the second von Mangoldt factor and therefore the original Goldbach convolution. It is the forbidden circular closure.

## Conclusion for the parent

The correct exact reorganization of the canonical `Omega=3` physical sector is:

`Route053:  [small reciprocal log-ratio] + [-log p3]`

or, equivalently,

`G86:       [0 from the complete p3-face] + [-log(p1p2)]`.

Thus Route053 did not remove the derivative; it transported it. G86 can cancel the low-complement derivative exactly, but the invariant reappears as the canonical semiprime high-divisor coefficient. Pure same-`m` divisor-lattice, HB cross-`j`, stable-tail, or published Wu/Li algebra does not erase that final coefficient without reconstructing `Lambda`.

A viable continuation therefore needs genuinely new analytic/counterexample-specific cancellation for the surviving `(d,k)=(p1p2,p3)` sector, or a new transport theorem carrying the Wu ordered zero into the actual centered Route006 functional before absolute values.

See `TRACE.md` for the full audit and `coefficient_probe.*`, `face_probe.*` for dependency-free checks.
