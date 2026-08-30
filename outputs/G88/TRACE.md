# G88 TRACE — counterexample-specific support attack on the G80 low-complement term

Date: 2026-08-29
Durable child: `goldbach-g88-260829`
Logical session: `s_21225302189b28584b37d715`

## Protocol / session

- Started a new Goal-mode Local Shell MCP logical session.
- Bound durable task `goldbach-g88-260829` with the requested LWS CLI.
- Child write scope kept to `outputs/G88`.
- No Lean/lake command used. No push performed.

## Required route/audit reading

Read the project protocol and G88 packet, then the requested parent chain:

- Route006 exact triangular signed criterion and BV scalar formulation;
- Routes010, 012, 013, 014;
- Routes053, 054;
- G45, G46, G47;
- G70, G74;
- G78, G79, G80, G81.

G82/G83 were initially still running. Before freezing G88, both became available and were read in full. G82 independently verifies G80's all-even-N PNT averaging obstruction; G83 independently replicates it again, proves an explicit positive normalized limsup, and identifies G81's final global little-o status as the logical error while retaining G81's fixed-target theorem-interface warning.

## Primary-source checks

Directly checked cached source where it matters to the theorem-interface background:

1. `literature/assing_blomer_li_2005.13915.tex`:
   - Theorem `PrimeAp` permits a large residue numerator (`a_1 <= x^{1+delta}`) and moduli through `x^{1/2+delta}`, but its displayed statement is an unweighted aggregate over all moduli, not an arbitrary balanced-semiprime selector.
   - The uniform Titchmarsh argument has an explicit nonzero main term; strong AP error does not make the prime/divisor density disappear.
2. `literature/maynard_2006.08250_source.tar`, `Uniform.tex`:
   - weak fully uniform theorem requires a factor `Q1 <= x^{1/10-3delta}/log^C x`;
   - good-error theorem uses genuine three-factor geometry with a small middle/third factor;
   - the paper explicitly says balanced four-factor / balanced-convolution configurations are not covered by the completely uniform estimates used there.

These source checks agree with G81's theorem-interface diagnosis, but G88's main support-neutrality result below is elementary and does not depend on any unproved prime-pair asymptotic.

## Exact algebra reconstructed

For a canonical squarefree complement

`m = p1 p2 p3`, `p1 < p2 < p3`,

Route053 leaves the low complementary moduli `k=1,p1,p2` with exact combined physical coefficient

`+log(p1p2p3) - log(p2p3) - log(p1p3) = -log p3`.

Thus

`L_low(N) = - sum_C Lambda(N-p1p2p3) log p3`.

The term is physical and sign-definite after this recombination. It is not by itself one centered Route006 dyadic block; in particular the exact `k=1` centered discrepancy is zero, so any parent-budget comparison must retain the appropriate mean/cross-sector bookkeeping.

## Counterexample support attack

Let `q=q(N)` be the least odd prime not dividing N. Routes012/014 give

`q <= (1+o(1)) log N`.

In the balanced canonical subcell

`p1,p2 = N^(1/4+o(1))`, `p3=N^(1/2+o(1))`,

all three primes are therefore much larger than q. Hence the exact support exclusion

`(k,N)=1, k>1 => k>=q`

does not remove `k=p1,p2`.

For the proper-prime part `n=N-p1p2p3`, if any `p_i|N`, then `p_i|n`; except for the standard prime-power degeneration, this is incompatible with `n` being a proper prime. Thus the critical proper-prime mass is automatically in `(p1p2p3,N)=1`. The prime-power/gcd degeneration was already proved power-negligible in G78/G80/G81.

A separate size check shows that even without using primality, N can contain only O(1) prime divisors in a fixed quarter-root shell (eventually at most 4) and O(1) in a fixed root shell (eventually at most 2), whereas PNT gives growing numbers of shell primes. So divisors of N cannot remove a positive proportion of the shell.

## Exact local singular factor

For fixed `A=p1p2` with `(A,N)=1`, consider

`L1(t)=t`, `L2(t)=N-At`.

The local root count is:

- `rho(2)=1`;
- odd `ell|AN`: `rho(ell)=1`;
- odd `ell∤AN`: `rho(ell)=2`.

Therefore

`S_A(N) = 2 C2 prod_{ell|AN,ell>2} (ell-1)/(ell-2)`

and exactly

`S_A(N) = S(N) a_{p1} a_{p2}`,

where `a_p=(p-1)/(p-2)`. On the canonical shell,

`a_{p1}a_{p2}=1+o(1)`,

and it is greater than 1. So the N-support local factors enhance rather than deplete the two-form density.

A finite sanity check at `N=30030`, `A=17*19` verified root count 1 for primes dividing N or A and root count 2 at generic odd primes.

Because every prime below q divides N,

`S_A(N) >= 2 C2 prod_{3<=p<q} a_p`.

For q tending to infinity this is `(e^gamma+o(1)) log q`. Thus larger forced small-prime support makes the local factor larger.

## Primorial-like compatibility

Take the support model

`N_y = 2 prod_{3<=p<=y} p`.

Then the least missing odd prime satisfies `q~y~log N_y`. Every canonical quarter/root prime is enormously larger than y, hence automatically coprime to `N_y`; the shell and exact Route006 moving endpoints remain geometrically available.

Moreover

`S_A(N_y) ~ e^gamma log y ~ e^gamma loglog N_y`.

For every small prime `ell|N_y`, `N_y-Ap3 ≡ -Ap3 (mod ell)` is nonzero in the primitive shell, so the forced primorial factors remove a local obstruction rather than create one.

Nothing in Routes010/012/013/014 rules out this support regime for a hypothetical counterexample. Goldbach failure itself only forbids prime+prime; a term here is prime + three-prime-composite and is pointwise compatible with that hypothesis.

## Parent-budget normalization

Let

`F(N)=S(N)(1-Acal(N))`

and let `J_q` be G45's exact positive count of potentially relevant low dyadic blocks. The parent counterexample witness is of size

`F(N) N / J_q`.

If a matching dangerous subfunctional can only be bounded by

`(C+o(1)) S(N) N/log^2 N`,

then a necessary constant comparison is

`C < Ccrit(N) := (1-Acal(N)) log^2 N / J_q`.

For the primorial-like support above,

`S(N_y)~e^gamma loglog N_y`,
`F(N_y)~e^gamma/log N_y`,
`1-Acal(N_y)~1/(log N_y loglog N_y)`,
`J_q~log N_y/(2 log 2)`.

Hence

`Ccrit(N_y) ~ 2 log 2 / loglog N_y -> 0`.

Therefore no fixed positive constant multiplying the natural N-specific singular factor can uniformly beat the Route010 parent budget in the worst support regime. This is stronger than merely saying current constants are numerically too large: the support-normalized admissible constant itself tends to zero.

This is a conditional comparison criterion, not a theorem that every possible larger signed reorganization must retain a positive `C*S(N)` main term.

## Regime nuance

The same formula shows why small q is not the universal obstruction. Since `1-Acal(N)>=1/[q(q-1)]` and `J_q~log N/(2log2)` when `log q=o(log N)`, one has the lower envelope

`Ccrit(N) >= (2 log 2+o(1)) log N/q^2`.

So if `q^2=o(log N)` and one actually had a fixed-C, whole-matching-sector bound of the displayed `S(N)N/log^2N` form, the enlarged Route013/014 counterexample budget could dominate it. But G79 shows no such full canonical low-sector fixed-C bound is currently available after factor-scale aggregation, and the physical/centered allocation issue remains. The hard universal branch is the large-q / primorial-like one, where `Ccrit->0`.

## Hostile verdict

- No q-support exclusion removes the balanced `p1,p2,p3` cell.
- Prime divisors of N remove only a negligible shell subset; the proper-prime main branch is automatically primitive.
- The exact pair singular factor is `S(N)(1+o(1))`, with a factor >1, not a depleted factor.
- Primorial-like Route010 extremizers are fully compatible with the canonical shell and make the local factor grow like `loglog N`.
- Any positive fixed constant times the natural singular factor fails the parent-budget comparison in that worst support regime because the admissible normalized constant tends to zero.
- Smaller-q regimes have a larger parent margin and could be easier if a genuinely uniform full-sector bound existed, but current G78/G79/G81 interfaces do not provide it.
- The isolated low physical remainder is not itself one centered dyadic block, so a constant comparison that drops the mean/cross-sector bookkeeping is invalid.
- G82 verifies G80's all-even-N average obstruction; it still does not establish the same lower bound on hypothetical counterexamples.
- No theorem here rules out a new counterexample-specific cross-sector cancellation or a functional not carrying the natural positive singular factor.
- Goldbach remains open.


## Final hash

RESULT.md SHA-256: `994267A6D6BC222F071CB7FF074A816563E97A24E66DAA1584EFEB7BE2370023`

## Durable completion

LWS child status: `completed`
Completion ref: `sha256:994267A6D6BC222F071CB7FF074A816563E97A24E66DAA1584EFEB7BE2370023`
