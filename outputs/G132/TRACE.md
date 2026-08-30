# G132 TRACE — circle/minor-arc audit of the exact pre-Cauchy `ab+pcd=N` packet

Date: 2026-08-29  
Durable child: `goldbach-g132-260829`  
Logical session: `s_cdc3dd2763729e896f2fe24f`  
Active run: `r_0467c769921668b236116a8a`

## Scope and write discipline

Task: starting from G126/Route070, test a direct additive Fourier/circle-method treatment of

`ab+pcd=N`

before the first large `q=pc` Cauchy, with the Möbius sign in `c` and all least-prime/rough selectors preserved. The target normalization is the parent margin `o(N/log N)` after recombining block errors and explicit mains.

Write restriction obeyed: task-created workspace files are confined to `outputs/G132/{TRACE.md,RESULT.md}`. No synthesis/shared source was edited. No Lean/lake command was run. No push was performed.

## T01 — durable session and binding

Started a fresh Local Shell MCP logical session in Goal mode:

- session: `s_cdc3dd2763729e896f2fe24f`;
- run: `r_0467c769921668b236116a8a`.

Bound the requested durable child from the LWS repository with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g132-260829 --session-id s_cdc3dd2763729e896f2fe24f
```

Binding returned successfully.

## T02 — sources read

Workspace sources read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G132.md`;
- `synthesis/PARENT_ROUTE_070_preCauchy_additive_product_interface.md`;
- `outputs/G126/RESULT.md`, `outputs/G126/TRACE.md`;
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`;
- `synthesis/PARENT_ROUTE_065_alpha_tradeoff_parity_density.md`;
- `synthesis/PARENT_ROUTE_068_eta_one_third_sign_phase.md`;
- `synthesis/PARENT_ROUTE_069_eta_phase_minimal_survivor_and_signed_target.md`;
- prior circle/parity audits `outputs/G07/RESULT.md` and `outputs/G06/RESULT.md`.

A recursive workspace search for `circle`, `minor arc`, `Davenport`, `Möbius exponential`, and `Fourier` was used to identify the relevant earlier audits rather than assuming Route070 was the only prior circle work.

Primary/reference statements checked against public sources:

1. Davenport 1937, uniform linear exponential sums with Möbius, QJM os-8, Parts I/II.
2. Green–Tao, *The Möbius function is strongly orthogonal to nilsequences*, Annals 175 (2012); in particular the degree-one comparison with Davenport.
3. Pilatte, *Improved bounds for the Fourier uniformity conjecture*, arXiv:2604.26564 (2026): short-interval Fourier uniformity averaged over interval starting points.
4. Classical Vaughan/Vinogradov prime exponential-sum bound; the same shape is quoted in local G07 from Bhowmik–Grimmelt Proposition 4.1.
5. Bhowmik–Grimmelt, *The exceptional set of the Goldbach problem*, arXiv:2607.27282v2, for current binary minor-arc/exceptional-set calibration.

No almost-all statement was promoted to a fixed-`N` statement.

## T03 — exact starting block

G126 supplies, for each nonboundary Vaughan class `j=2,3,4`,

`T_j = - sum_{ab+pcd=N} omega_p alpha_j(a) beta_j(b) mu(c)Lambda(d)/log(cd) * Xi`.

Here `Xi` retains squarefree, least-prime/roughness, gcd, dyadic, and physical endpoint selectors. The two outer cases are:

- `omega_p=1`: the actual centered rough Möbius packet (up to the Route064 singular factor);
- `omega_p=log p`: derivative-weighted hostile stress test.

G126 also proves the exact peel

`mu(r)=-(1/log r) sum_{cd=r} mu(c)Lambda(d)`.

On squarefree `r`, every prime-divisor term has the same original `mu(r)` sign and the normalized `log d/log r` weights sum to one. This was treated as a partition of sign, not as a cancellation theorem.

## T04 — exact circle representation

On a dyadic block `B=(A,B,P,C,D)` define

`F_j(theta)=sum_{a,b} alpha_j(a) beta_j(b) Xi_ab e(theta ab)`

and

`G_B(theta)=sum_{p,c,d} omega_p mu(c)Lambda(d)/log(cd) Xi_pcd e(theta pcd)`.

Any selector that still couples the two sides is retained by a finite physical/end-point partition; it is not deleted. Fourier orthogonality gives exactly

`T_j(B) = - integral_0^1 F_j(theta) G_B(theta) e(-N theta) dtheta`.

No congruence approximation, Cauchy, or quotient deletion occurs here.

Consistency check: if every `D` block is summed back before absolute values, the `c,d` coefficient collapses by the peel identity to the original `mu(r)`. Hence the circle expansion cannot claim an artificial gain from the prime-divisor decomposition itself.

## T05 — hostile selector test: Davenport is not a theorem for the required `c` sequence

Classical Davenport controls the **complete** sum

`sum_{n<=X} mu(n)e(alpha n)`

with arbitrary fixed log saving uniformly in `alpha`.

The required factor is instead

`sum_{c~C} mu(c) 1_{P^-(c)>p} W(c;p,d,N)e(alpha pdc)`.

The moving roughness selector is essential. It cannot be deleted merely because Davenport is uniform in frequency.

Exact countergeometry: if `p~P`, `c~C`, `P^-(c)>p`, and after shrinking fixed dyadic constants `2C<P^2`, then `c` cannot be composite. A composite `c` would contain at least two prime factors each `>p`, so `c>P^2`. Thus every admissible `c` is prime and

`mu(c)=-1` identically.

This is the first exact failure of the naive “use Möbius Fourier cancellation in `c`” plan.

## T06 — concrete fixed-power survivor

Set exponents

`rho=1/10`, `kappa=3/20`, `delta=3/4`.

Then

- `rho+kappa+delta=1`;
- `kappa<2rho`;
- `P=N^rho`, `C=N^kappa`, `D=N^delta`;
- after multiplying one scale by a fixed constant `c0<1`, `PCD=c0N` and `ab=N-pcd` remains macroscopic.

The scales satisfy `P<C<D`, so `p,c,d` are primes in disjoint ranges and the product `m=pcd` has a unique ordered representation inside the block. The exact selectors `d>p` and `(c,d)=1` are automatic there; removing the finitely many fixed-target gcd exceptions changes only lower-order mass.

This box is intentionally simple: it does not rely on a subtle distribution theorem to create the obstruction.

## T07 — exact `G` Parseval calculation

Let `L=log N`. On the block,

`Lambda(d)/log(cd) = delta/(kappa+delta)+o(1)`.

PNT gives the three prime counts

`#p ~ P/(rho L)`, `#c ~ C/(kappa L)`, `#d ~ D/(delta L)`.

For `omega_p=1`, uniqueness of `pcd` gives exact Parseval at main order:

`||G||_2^2 ~ [delta/(rho*kappa*(kappa+delta)^2)] * PCD/L^3`.

Thus

`||G||_2 ~ sqrt(N)/L^(3/2)`.

The numerical constant in the square norm for `(rho,kappa,delta)=(.1,.15,.75)` is

`delta/(rho*kappa*(kappa+delta)^2) = 61.7283950617...`.

For `omega_p=log p`, the square norm is multiplied by `(rho L)^2`, so

`||G_logp||_2 ~ sqrt(N/L)`.

At `theta=0` all selected coefficients have one sign. Hence

- unit packet: `|G(0)| ~ N/L^3`;
- log-p packet: `|G_logp(0)| ~ N/L^2`.

Therefore an arbitrary-log uniform Davenport estimate is not merely unproved for this selected `G`; it is false because of the explicit major main.

## T08 — optimistic recombination of the Vaughan side

To give the circle route the best possible norm budget, first recombine the Vaughan decomposition back to the full macroscopic prime polynomial

`S_Lambda(theta)=sum_{n~N} Lambda(n)e(theta n)`.

PNT/Parseval gives

`||S_Lambda||_2^2 ~ N L`, hence `||S_Lambda||_2 ~ sqrt(NL)`.

Cauchy against the exact unit `G` block gives

`sqrt(NL) * sqrt(N)/L^(3/2) = N/L`.

This is **exactly** the parent margin, with no `h(N)->infinity` saving. The log-p stress packet gives `~N`.

Important interpretation: this is a norm obstruction, not a lower bound proving that the actual signed minor integral equals `N/L`. It proves that separate `L2` information, even after favorable prime-side recombination, cannot certify the required `o(N/L)`.

## T09 — individual Vaughan `L2` budget

For `gamma(n)=sum_{ab=n}alpha(a)beta(b)`, use

`|gamma(n)|^2 <= tau(n) sum_{ab=n}|alpha(a)beta(b)|^2`

and `tau(ab)<=tau(a)tau(b)`.

V2:

- `|alpha_2(a)|<=log a`;
- `sum tau(a)|alpha_2(a)|^2 << A L^3`;
- `sum tau(b)<<B L`;
- therefore `||F2||_2 << sqrt(N)L^2`.

V3:

- `alpha_3=mu(a)`, `beta_3=log b`;
- the same moment calculation gives `||F3||_2 << sqrt(N)L^2`.

V4:

- `alpha_4=-Lambda(a)`, `|c_V(b)|<=tau(b)`;
- `sum tau(a)Lambda(a)^2 << A L`;
- `sum tau(b)^3 << B L^7`;
- therefore `||F4||_2 << sqrt(N)L^4`.

Against unit `G`, these give

- V2/V3: `N L^(1/2)`, losing `L^(3/2)` relative to `N/L`;
- V4: `N L^(5/2)`, losing `L^(7/2)` relative to `N/L`.

The log-p stress test adds one further factor `L`.

A short Python arithmetic check reproduced:

- `rho+kappa+delta=1`;
- `kappa<2rho`;
- recombined product exponent `L^-1`;
- V2/V3 product exponent `L^(1/2)` and ratio `L^(3/2)` to `N/L`;
- V4 product exponent `L^(5/2)` and ratio `L^(7/2)` to `N/L`.

## T10 — `L^infinity` audit

### Exact selected `G`

The honest global bound from the coefficient `l1` norm is

`||G||_infty << N/L^3`

in the unit survivor, and this order is attained at `theta=0`. No selector-compatible arbitrary-log improvement exists uniformly across the circle.

A tempting alternative is to fix `p,d` and invoke Davenport on `c`. That replaces

`mu(c)1_{P^-(c)>p}`

by bare `mu(c)`, which changes the exact block; in the survivor it replaces a prime sum of fixed sign by a completely different sequence. This was rejected as the first illegal step.

Even granting the illegal bare-Davenport replacement, `L^infinity(G)` times `L^1(S_Lambda)<=L^2(S_Lambda)` produces a power `N^(3/2)` before logs, so an arbitrary **fixed** logarithmic saving cannot compensate for the missing `N^(1/2)`. Thus the shortcut fails also at normalization.

### Prime/Vaughan side on minor arcs

The standard Vinogradov–Vaughan estimate, for `|theta-a/q|<q^-2`, is

`S_Lambda(theta) << (N q^(-1/2) + N^(4/5) + (Nq)^(1/2)) L^O(1)`.

In a central minor range `q~N^(1/2)`, this is `N^(4/5)L^O(1)`.

Using only

`||G||_1 <= ||G||_2 ~ sqrt(N)L^(-3/2)`

on a set of measure at most one gives

`int_m |S_Lambda G| << N^(13/10)L^(-3/2+O(1))`,

which misses `N/L` by `N^(3/10-o(1))`.

This is deliberately a favorable test: it uses the recombined prime sum rather than the lossier individual Vaughan pieces.

The opposite one-sided route is not better with the exact selected `G`: the available global `G` sup is much larger than its `L2` scale, and dilation `theta -> theta pc` means that a minor frequency for the ambient `N` problem need not stay minor for every inner prime `d` sum. A theorem would have to analyze that joint dilation structure rather than quote a single-variable prime bound uniformly.

## T11 — why interpolation alone cannot cross the endpoint

On a frequency set of measure `<=1`, separate Hölder norms are constrained by the `L2` endpoint. The optimistic Cauchy product is already `N/L`. Interpolating either factor between `L2` and a larger `Linf` norm cannot create an unbounded saving.

The missing ingredient must therefore see the joint phase `e(-N theta)` and correlation between `F` and `G`; it cannot be another phase-blind absolute-value step.

This matches the earlier G07/G08 diagnosis for binary Goldbach: the hard object is a specific signed Fourier coefficient, not the total Fourier energy.

## T12 — major arcs and explicit local main

In the sign-frozen block, `p,c,d` are three primes. For a reduced rational `a/q` with polylogarithmic `q`, all three fixed-power prime variables are eventually units modulo `q`.

For every unit residue `r mod q`, there are exactly `phi(q)^2` triples of units `(u,v,w)` with `uvw=r`. Therefore

`sum_{u,v,w units} e(a uvw/q) = phi(q)^2 c_q(a)`.

After the three prime progression densities `1/phi(q)^3`, the rational factor is

`c_q(a)/phi(q)=mu(q)/phi(q)`

for squarefree reduced `q`: exactly the same rational factor as a single prime exponential sum.

After Vaughan recombination, the reflected prime side also has `mu(q)/phi(q)`. Summing reduced numerators against `e(-Na/q)` gives

`sum_q mu(q)^2 c_q(N)/phi(q)^2`,

the usual Goldbach singular-series kernel.

Thus the unit block has a standard principal term

`+ S(N) J_B * PCD/[rho*kappa*(kappa+delta)L^3] + o(N/L^3)`

with positive archimedean box factor `J_B`. The plus sign here is for the G126 peeled block: the outer minus combines with `mu(c)=-1`.

The log-p packet is larger by `~rho L`, hence has scale `N/L^2`.

Decision: this main is not discarded. The full Route064 centered scalar includes its own singular-series Möbius term and physical `-log p` boundary. Since summing the prime-divisor peel restores original `mu(r)` exactly, local mains must be recombined with the complete centering before any global lower-bound conclusion.

## T13 — cutoff phase comparison

### Fixed `alpha=N^(1/10-epsilon)`

Best first theorem-facing regime among those tested. Nevertheless the first rough band `rho<kappa<2rho` is prime-only and produces the exact endpoint obstruction.

A general upper-sieve norm heuristic consistent with the exact witness is

`||G||_2 << sqrt(N)/(sqrt(L) log P)`

for the unit least-prime family. Recombined prime-side Cauchy is then `N/log P`. For fixed `P=N^rho`, this is constant-times `N/L`, not little-o.

### `eta=1/3`

At top shell `p~N^(1/3)`, composite rough `c` would have `c>p^2`; with `d>p`, then `pcd>p^4>N`. Hence `c` is forced prime throughout the macroscopic top shell. The Möbius-Fourier idea is therefore worse, not better, at the sign threshold.

Route068's separate advantage remains valid: rough squarefree composite complements are favorable in the **full centered sign** analysis. That is not the same mechanism as Fourier cancellation in `c`.

### Subpower `alpha=exp((loglog N)^3)`

Now `log P=o(L)`. The phase-blind scale `N/log P` is already about `N/(loglog N)^3`, much larger than `N/L`; Route065 adds further parity-density cost after summing the family. Rough `c` may have unboundedly many prime factors, and no finite factor-depth decomposition removes the exact moving selector uniformly.

Therefore subpower is worse for this direct circle route unless a new selector-compatible theorem exists precisely because of the shorter cutoff.

## T14 — modern Fourier/Gowers hostility

Davenport / linear Green–Tao:

- valid for full `mu` against a linear phase;
- invalid transplant to `mu(c)1_{P^-(c)>p}`;
- prime-only survivor gives an explicit selected main.

Green–Tao nilsequence theory:

- powerful for fixed-complexity nilsequences;
- the growing least-prime sieve selector is an `N`-dependent arithmetic condition, not a fixed-complexity phase;
- no checked theorem gives the necessary uniform constants for this selected sequence.

Pilatte 2026:

- Fourier-uniformity threshold is very short;
- theorem averages over interval starting points `x`;
- does not give the required prescribed dyadic interval/fixed Goldbach target, does not impose the exact least-prime selector, and does not supply the complementary prime correlation.

Current Goldbach minor-arc results:

- strong frequency bounds and second-moment/exceptional-set results exist;
- they cannot be upgraded from almost all targets to the fixed arbitrary even `N` required here.

## T15 — isolated new theorem target

The circle dual of Route070's missing signed dispersion theorem is now explicit. For every fixed even `N`, every exact dyadic G126 block, and each Vaughan class, one would need a joint estimate

`int_minor F_j(theta) G_B(theta) e(-Ntheta) dtheta << N/[L h(N)]`

with `h(N)->infinity`, together with explicit major mains compatible with Route064 centering.

The surviving unit block shows why “some logarithmic saving in a separate factor” is not a sufficient formulation: the honest `L2` product is already exactly `N/L`.

## T16 — conclusion before output verification

Status: **negative current-tool result, positive obstruction localization.**

The exact circle method does not circumvent Route070's pre-Cauchy parity obstruction. In the fixed-power least-prime geometry there is a macroscopic prime-only `c` cell where the Möbius sign is frozen; the exact quotient-side `L2` norm and the optimistically recombined prime-side `L2` norm land exactly at the parent `N/log N` boundary. Major arcs of this cell contain a real Goldbach singular-series main. Current separate Davenport/Vaughan/modern Fourier bounds do not supply the needed fixed-`N`, selector-preserving, phase-sensitive extra saving.

Goldbach remains open.

## T17 — final output verification and hash

Final scope check found exactly two task files under `outputs/G132`: `RESULT.md` and `TRACE.md`. Scoped `git status --short -- outputs/G132` reports only the new untracked child output directory; no shared synthesis/source file was modified by G132.

Final `RESULT.md` SHA-256:

`5F780724D30010DACBF0CA87B7D68B74CF9AFE5C3429402ACF5B012A1B1E3B7B`

This hash is the durable completion reference. `RESULT.md` was not modified after hashing. No Lean/lake command was run. No push was performed.

LWS completion verified: durable task `goldbach-g132-260829` returned status `completed` with generation 1 and completion reference `outputs/G132/RESULT.md#sha256=5F780724D30010DACBF0CA87B7D68B74CF9AFE5C3429402ACF5B012A1B1E3B7B`.

