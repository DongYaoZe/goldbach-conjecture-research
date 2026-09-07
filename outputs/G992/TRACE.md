# G992 TRACE — high-omega smooth-number complement / factor-entropy classification

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g992-260901`  
Logical session: `s_e5c98c48f3f74880ebe09def`

## T00 — task resolution and durable bind

Read `tasks/G992.md` first. The task has no STRICT BLIND fence.

LWS registry status identified the authoritative durable child

`goldbach-g992-260901`

with objective `G992 - High-Omega smooth-number complement theorem`. A new logical session was started and bound:

`goldbach-g992-260901 -> s_e5c98c48f3f74880ebe09def`.

A Goal plan with four steps was created. No browser mutation was needed.

## T01 — protocol and current parent frontier

Read `00_RESEARCH_PROTOCOL.md` and the current M2 parent summaries.

The relevant maintained parent is Route421 / Route425:

- G925 localizes the complementary divisor to a polylog `v` collar;
- the `v=1` top face remains critical under positive restoration;
- G926 proves one genuine conductor-density logarithm on every fixed bounded-`omega` sector;
- the hard conductor family is high factor count but potentially low factor entropy;
- G933 gives a separate restricted-Parseval sampling-discrepancy formulation.

G992 is specifically on the factor-entropy branch, so G933 is context only and is not needed as a positive input.

## T02 — positive dependency gate

Directly read and hash-checked:

- frozen G868 RESULT, SHA-256
  `215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a`;
- frozen G926 RESULT, SHA-256
  `38a68e2fd3161a88b6a3f11a679bcd53ec6da307a6470744bd7badddf8fc397f`;
- Route421 SHA-256
  `64ee20057addd359bcb675ed451af612b954afecf43119d591d205b01260a32c`;
- protocol SHA-256
  `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- task SHA-256
  `a262c4af2b198b47f429cb6cda44a9cad7d17375546c8d51a9c37b321578ed4c`.

G868 and G926 were both read-only and their sidecar hashes matched before positive use.

No external theorem is newly imported positively in G992.

## T03 — exact physical density currency

From frozen G868, on one top `v=1` level `r~X=Q/s`,

`|T_r| << P sqrt(H r) / log P`.

Including the physical `H^-1`, `1/phi(s)`, and Route125 `L~log N` weight gives, for a conductor subset `R_s` with `#R_s <= delta(X) X`,

`B(R_s) << Q^2 delta(X)/(s^(3/2) phi(s))`,

because `P/sqrt(H)=sqrt(Q)` and `X=Q/s`, while `L/log P~1` on M2.

The lift series `sum_s 1/(s^(3/2)phi(s))` converges absolutely.

This is the key bridge: conductor counting density transfers with the same logarithmic exponent to the clean physical top scale.

## T04 — elementary ultrasmooth deletion

Instead of importing Dickman/de Bruijn machinery, used a fully internal Rankin estimate.

Fix `0<a<1/2` and

`Y=exp((log X)^a)`.

For squarefree `Y`-smooth integers take

`eta=1/(2 log Y)`, `sigma=1-eta`.

Then

`Psi_sf(Z,Y) <= Z^sigma prod_{p<=Y}(1+p^-sigma)`.

Since `p^eta <= e^(1/2)` and the crude prime harmonic sum is bounded by the full integer harmonic sum,

`prod(1+p^-sigma) <= exp(O(log Y))`.

For `Z~X`, the logarithmic exponent is

`-(1/2)(log X)^(1-a) + O((log X)^a)`.

Because `a<1/2`, this beats every fixed multiple of `loglog X`. Hence fully `Y`-smooth conductors are `O_A(X log^-A X)` for every fixed A, and by T03 their physical contribution is arbitrary-log negligible after any fixed restoration budget.

## T05 — harmonic smooth-tail bound

The low-entropy skeleton count needs `sum 1/m` over smooth tails.

Used dyadic decomposition plus the same Rankin estimate. Up to `log M <= C(log Y)^2`, trivial shell bounds cost only `O((log Y)^2)` shells. Beyond that threshold the Rankin exponent decays geometrically in `log M/log Y`.

Thus internally proved the deliberately non-sharp but sufficient estimate

`sum_{m<=Z, sf, P+(m)<=Y} 1/m << (log Y)^2`.

For the chosen Y this is `<<(log X)^(2a)`.

No Mertens product theorem is needed.

## T06 — canonical positive-power entropy blocks

For fixed integer `k>=2` set

`T=X^(1/(4k))`.

Canonical one-count algorithm:

1. every prime divisor `p>=T` is a singleton giant block;
2. sort remaining primes `<T` decreasingly;
3. multiply until the product first reaches T, record one small composite block, restart;
4. leave the final accumulator as tail.

Every small composite block is in `[T,T^2)` and tail `<T`. The construction is deterministic, squarefree and pairwise coprime, so the exact Mobius sign factors across blocks before any positivity.

If at least k blocks occur, the conductor is entropy-good and supplies k exact positive-power factor scales. Relative to the composite reciprocal modulus `u~Q^(2 beta)`, every block scale is at least `u^(1/(8 beta k)+o(1))`.

This is scale entropy only; no anti-concentration theorem is inferred.

## T07 — low rank implies giant-prime skeleton

Suppose fewer than k canonical blocks occur.

Let A be the product of all singleton giant primes `p>=T`, with g such primes, and let c be the number of small composite blocks. Since `g+c<k`, `c<=k-1-g`.

All non-giant factors together are `<T^(2c+1)`. If g=0, this makes `r<T^(2k-1)<X`, impossible. Hence `1<=g<=k-1`.

Moreover

`A > X / T^(2(k-1-g)+1)`.

The weakest exponent occurs at g=1, yielding

`A > X^(1/2+3/(4k))`.

Thus the exact low-entropy form is

`r=A m`,

with `1<=omega(A)<=k-1`, every prime in A at least `X^(1/(4k))`, A carrying more than half the log mass, and

`m<2 X^(1/2-3/(4k))`, `P+(m)<X^(1/(4k))`.

This is the requested rigorous replacement for the phrase “many factors but low factor entropy.”

## T08 — smooth-tail part of the low-entropy family

Impose additionally `P+(m)<=Y`.

For fixed g and fixed m, the giant skeleton A lies on scale `Z~X/m` with `Z>X^(1/2+3/(4k))`, so `log Z~log X`.

Imported only frozen G926's fixed-factor-count counting lemma:

`#{A~Z: A sf, omega(A)=g} <<_g Z/log Z (loglog Z)^(g-1)`.

Dropping the giant-prime lower cutoff only enlarges this upper bound. Summing over smooth tails with T05 gives

`#E_g(X) << X log^(-1+2a)X (loglog X)^(g-1)`.

Summing g<=k-1 gives

`#E_low,smooth << X log^(-1+2a)X (loglog X)^(k-2)`.

Therefore for every fixed `delta<1-2a`, the low-entropy + subpower-smooth-tail family has density `O(log^-delta X)` and the same physical top-shell saving.

This is a genuine fixed-log gain, not arbitrary-log. Free almost-prime skeleton scales leave an exact one-conductor-log ceiling in this positive counting architecture.

## T09 — structured nonsmooth survivor

If the low-entropy tail is not Y-smooth, define uniquely

`q=P+(m)`.

Then

`Y<q<X^(1/(4k))`

and

`r=A q m'`

with `P+(m')<q`, all factors squarefree/pairwise coprime, and exact `mu(r)=mu(A)mu(q)mu(m')` still linear.

This is the surviving structured subfamily. No positive bound has spent its signs.

High omega does not remove it: arbitrarily many small factors may reside in m'. Therefore G992 explicitly refuses to promote high factor count to high positive-power block entropy.

## T10 — diagnostics

Created dependency-free `outputs/G992/checker.py`.

It verifies the block algorithm and exponent ledger on finite squarefree ranges, plus the physical scale identity.

Output:

```text
ENTROPY_BLOCK_CASES 63804
LOW_RANK_GIANT_SKELETON_CASES 40609
RANKIN_LEDGER_CHECKS 27
PHYSICAL_DENSITY_SCALE_CHECKS 8
ALL_G992_DIAGNOSTICS_PASSED
```

A separate text-level check found equal numbers of `\[` and `\]` display delimiters after repairing two draft LaTeX typos. Finite checks are diagnostic only.

## T11 — final theorem interface

G992 leaves two exact theorem-facing packets:

1. entropy-good: k canonical positive-power squarefree blocks with one-count and exact signs; next task must test actual set cardinality/anti-concentration/coefficient separation against a general-modulus reciprocal theorem;
2. low-entropy nonsmooth: bounded giant-prime skeleton A plus canonical mesoscopic tail prime q and smaller tail m'. A specialized reciprocal theorem may be more natural than forcing this packet into a generic k-block theorem.

The completely ultrasmooth sector is already arbitrary-log deleted. The low-entropy smooth-tail sector has a real nearly-one-log conductor-density gain. Neither statement closes the full M2 top shell.

M2 remains OPEN. Binary Goldbach remains OPEN.

## T12 — scope discipline

No target averaging. No Lean/lake. No push. No shared synthesis file edited. All G992-owned writes are confined to `outputs/G992`.

## T13 — finalization / durable completion

Final protocol checks on 2026-09-01:

- `checker.txt` still reports all G992 diagnostics passed.
- Secret scan over `outputs/G992/**`: no findings before freeze.
- `RESULT.md` frozen read-only.
- Final RESULT SHA-256:
  `ba3d09e7856d6f31340bf477c31126254d1f44231fea873711aebe0f08e67faa`.
- `RESULT.sha256` records the same hash and a post-freeze live recheck matched exactly.
- `child-spawn-status goldbach-g992-260901`: empty; no unresolved spawn.
- Durable completion succeeded with exact literal completion ref:
  `sha256:ba3d09e7856d6f31340bf477c31126254d1f44231fea873711aebe0f08e67faa:outputs/G992/RESULT.md`.

No target averaging. No Lean/lake. No push. G992-owned writes remain confined to `outputs/G992`.
