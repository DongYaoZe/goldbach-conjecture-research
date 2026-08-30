# G323 TRACE — independent hostile rederivation of Route125 zero mode

## Session / protocol

- Durable child: `goldbach-g323-260830`
- Fresh logical session: `s_c679eafb1b8e8c1e86994fd1`
- Active run: `r_92e3956424b0f3ec2ebc8fa3`
- Goal mode plan created before substantive work.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G323.md` first.
- G323 is an independent duplicate. Before the independent RESULT was durably written, **did not read `outputs/G302/RESULT.md` or `TRACE.md`**. To preserve stronger blindness, also deferred `PARENT_ROUTE_128_log_lift_zero_mode_deletion_candidate.md` until after freezing the independent verdict.
- No Lean/lake commands. No push.

## Authorized project context read before verdict

Read independently:

- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`
- `synthesis/PARENT_ROUTE_126_wave1_live_obstruction_map.md`
- `synthesis/PARENT_ROUTE_088_symmetric_Poisson_Bettin_Chandee_candidate.md`
- `synthesis/PARENT_ROUTE_094_certified_symmetric_coordinate_phase_diagram.md`
- `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`
- `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`
- `outputs/G273/RESULT.md` for the already-certified Route125 off-zero coordinate and its explicit zero-mode formula.

The current Route125 parent note already states only the *headline* of G302's provisional candidate (`N L^{-J}+N^{31/32+o(1)}`), as required by the task's instruction to read current parent synthesis. No G302 derivation or proof details were inspected before the blind RESULT.

## Primary sources read independently

Temporary source copies were downloaded only under `outputs/G323/sources`.

1. Ethan Simpson Lee and Nicol Leong, *New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function*, arXiv:2208.06141v4 (26 Jul 2024).
   - Primary PDF SHA-256: `5C4A5E5286EE01333824808C9829C535042C0EE3E01EB8EA663027AD3285C4E6`.
   - Theorem 1.1, printed p.1: `M(x) << x exp(-c sqrt(log x))` with explicit constants for all sufficiently large x.
2. J. Barkley Rosser and Lowell Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois J. Math. 6 (1962), 64--94.
   - Primary PDF SHA-256: `8E37B06F82E09421BCEB2502578C47B61469141F0287E6ACEDB70E01765AB556`.
   - Theorem 15, printed pp.71--72, equations (3.41)--(3.42): explicit `n/phi(n) << log log n`.

No external spectral, BV, or Bettin--Chandee theorem is used in the G323 zero-mode estimate itself.

## Blind derivation

### A. Starting zero mode

From Route125's exact log lift

`mu(y) = -(1/log y) sum_{mf=y} (mu*mu)(m) log f`,

put `kappa=mu*mu`. A smooth dyadic lifted box is

`-sum_{ab+mf=N} mu(a) kappa(m) log b log f / log(mf) * W`.

Set `g=(a,m)`, `a=g a0`, `m=g m0`, and `N=g N0`. Every contributing term has `(a0,m0)=1`; since `mu(a)!=0`, `g` is squarefree. Keep `kappa(gm0)` intact.

Poisson in `f` modulo `a0` has zero mode `(1/a0) int Phi(t) dt`.

### B. Exact change of variables

Set

`u = m0*t/N0 = mf/N`.

Then exactly

- `t=N0 u/m0`,
- `dt=N0/m0 du`,
- `b=N0(1-u)/a0`,
- `log(g m0 t)=log(Nu)`.

Hence `1/log(mf)` depends only on `(N,u)`. For fixed `u`, the `a0` and `m0` weights split exactly: `log b` and `W_B` are on the a-side; `log f` and `W_F` are on the m-side. Product-share weights become u-weights.

On central/macroscopic boxes, `u,1-u >= L^{-K-O(1)}`, so `log(Nu)~L` and all u-derivative losses are polylogarithmic.

### C. Coprime expansion

Use

`1_(a0,m0)=1 = sum_{d|a0,d|m0} mu(d)`.

Define separated factors `A_{g,d}(u)` and `K_{g,d}(u)`. Effective `d` are squarefree. If `(d,g)>1`, the a-side coefficient `mu(g a0)` is zero because `d|a0` gives a repeated prime in `g a0`; hence effective `q=gd` is squarefree.

### D. Repeated-prime kappa audit

Exact local values:

- `kappa(p)=-2`,
- `kappa(p^2)=1`,
- `kappa(p^e)=0` for `e>=3`.

Thus `|kappa(n)|<=tau(n)`, but factorization across `g,m0` is illegal in general. Witness: `kappa(4)=1` while `kappa(2)^2=4`.

Using only `|kappa|<=tau`, submultiplicativity of tau, and the elementary identity

`sum_{n<=X} tau(n)/n = sum_{rs<=X}1/(rs) <= (1+log X)^2`,

obtained

`|K_{g,d}(u)| << tau(g) tau(d) L^C / d`.

### E. Uniform squarefree-multiplier Möbius harmonic lemma

For squarefree `q`,

`mu(qr)=mu(q) mu(r) 1_(r,q)=1`.

Let `h_q(s)=1` when all prime factors of s divide q. Dirichlet-series multiplication gives the exact coefficient identity

`mu(r)1_(r,q)=1 = (mu*h_q)(r)`.

Therefore

`sum_r mu(qr)/r V(r/X)`

is, up to `mu(q)`,

`sum_{s in S(q)} 1/s * sum_t mu(t)/t V(st/X)`.

For `X>=exp(C ell^2)`, split at `s<=sqrt(X)`.

- Small s: inner t-length `>=sqrt(X)`; Lee--Leong Theorem 1.1 plus partial summation gives arbitrary fixed powers of `L^{-1}` by choosing C large. Total reciprocal s-mass is `q/phi(q)<<ell` by Rosser--Schoenfeld Theorem 15.
- Large s: Rankin with `eta=1/(4 ell)` gives
  `X^{-eta/2} prod_{p|q}(1-p^{-1+eta})^{-1}`.
  Split primes at `p<=L^2`. For small primes, the product is a fixed power of `q/phi(q)`; for `p>L^2`, each contribution is `O(L^-2)` and there are at most `L/(2ell)` such prime divisors. Hence the Euler product is `ell^O(1)` and the tail is `L^{-C/8+O(1)}`.

Conclusion: for any fixed J, if `X>=E_J:=exp(C_J ell^2)`, then uniformly for squarefree `q<=N`,

`sum_r mu(qr)/r V(r/X) <<_J L^-J`.

### F. Main versus tail in the product q=gd

Set `T=A/E_J`.

- If `gd<=T`, write `a0=dr`. The Möbius length is exactly `A/(gd)>=E_J`, so the harmonic lemma yields `A_{g,d}(u)<<L^{-J-C}/d`.
- Main outer mass is polylogarithmic, not `tau(N)`:
  `sum_{g|N,sqfree} tau(g)/g = prod_{p|N}(1+2/p) <= (N/phi(N))^2 << ell^2`,
  and `sum_d tau(d)/d^2=zeta(2)^2`.
  Hence main `<<_J N L^-J`.
- For `gd>T`, keep reciprocal weights and apply Rankin jointly:
  `sum tau(g)tau(d)/(g d^2) 1_{gd>T}`
  `<=T^-eta prod_{p|N}(1+2p^{-1+eta}) zeta(2-eta)^2`.
  The Euler product is again `ell^O(1)`. Route111 gives `A>=N^(1/2)L^-B`, so `log T>=L/2-O_J(ell^2)` and therefore `T^-eta<=exp(-cL/ell)<<_J L^-J`.
  Hence tail also `<<_J N L^-J`.

This is the decisive strengthening over the provisional power cutoff: cutting `g` and `d` separately loses the reciprocal Euler-product structure; cutting their product `gd` and using Rankin deletes the full complement logarithmically.

## Finite/exact checker

Ran a transient Python exact checker, saving no additional output artifact.

For every even `N` from 20 through 120 and every lifted solution with `mu(a)kappa(m)!=0`, it checked using exact rational arithmetic:

- `g=gcd(a,m)`, `g|N`, `(a0,m0)=1`;
- `u=m0 f/N0=mf/N`;
- `b=N0(1-u)/a0`, `f=N0u/m0`;
- the coprime divisor identity.

Count: `53,066` lifted solutions. Result: `PASS`.

Also checked `kappa(2)=-2`, `kappa(4)=1`, `kappa(8)=0`, and the illegal-factorization witness `4 != 1`.

## Independent pre-unblind verdict

Before reading G302, wrote `outputs/G323/RESULT.md` with the conclusion

`Z^(0)_{A,B,M,F}(N) <<_J N (log N)^(-J)`

for every fixed J on all central/macroscopic Route125 post-Route111 boxes. This is pointwise in every fixed even N. It removes the Route125 zero-mode barrier but leaves the large-M/short-f nonzero-frequency region open, so Goldbach remains OPEN.

The RESULT was frozen and hashed before the G302 unblinding step. Post-unblind comparison is recorded below; the frozen RESULT was not altered.

## Post-unblind comparison with G302 / Route128

After freezing the independent RESULT at SHA-256

`fa90e7b6ee1da4c926fa105d6b1def615c88118a2802cd7c676542bc54aeaafa`,

read:

- `outputs/G302/RESULT.md`, SHA-256 `ebaf96f730f401adb93df202004cea35a5f9868cc83cedb3e6997e47226de18e`;
- `outputs/G302/TRACE.md`, SHA-256 `232a6fd7835aef0ec3275d46443f68ed905b81814eb0ff2af76a982b269e38b7`;
- `synthesis/PARENT_ROUTE_128_log_lift_zero_mode_deletion_candidate.md`.

The comparison is strongly concordant on the structural mathematics:

1. Both derivations independently obtain the exact `u=mf/N` change and `log(mf)=log(Nu)` separation.
2. Both expand `(a0,m0)=1` through a Möbius divisor `d` and isolate a long harmonic Möbius sum before taking absolute values on the `kappa` side.
3. Both preserve `kappa(gm0)` intact and record the repeated-prime values `kappa(p)=-2`, `kappa(p^2)=1`, `kappa(p^e)=0` for `e>=3`.
4. Both are pointwise in every fixed even N and do not use target averaging, Cauchy, BDH, or a localization shortcut.
5. Both conclude that the Route125 zero-mode barrier is removable while the large-M/short-f nonzero-frequency region remains open.

The quantitative difference is an improvement, not a contradiction. G302 deliberately chooses separate cutoffs

`g,d <= N^(1/16)`

and treats their complements crudely, yielding

`Z^(0) <<_J N L^-J + N^(31/32+o(1))`.

G302 explicitly states those exponents are nonoptimized. G323 instead notices that the actual Möbius length is `A/(gd)` and cuts the **product** `gd`. On the complement, retaining the reciprocal factors `1/g` and `1/d^2` permits a joint Rankin estimate whose Euler product is only polylogarithmic. Since `A>=N^(1/2)L^-B0`, that tail is itself arbitrary-log small. Thus G323 strengthens the zero-mode estimate to

`Z^(0) <<_J N L^-J`

for every fixed J in the same central/macroscopic geometry.

The analytic inputs are also genuinely independent. G302 uses the `k=1` consequence of Siebert--Wolke's maximal Möbius theorem. G323 instead uses Lee--Leong Theorem 1.1 for the ordinary Mertens function plus Rosser--Schoenfeld Theorem 15 for `q/phi(q)`. The two paths therefore give independent support for the same zero-mode mechanism.

Conclusion after unblinding: G323 **confirms and strengthens** G302 / Route128. This does not affect the remaining Route125 off-zero boundary and does not close Goldbach.
