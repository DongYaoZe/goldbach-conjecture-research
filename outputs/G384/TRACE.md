# G384 TRACE

## Protocol / scope

- Fresh durable logical session: `s_8d52cb54d25b5cef5bba1cec`.
- Bound to `goldbach-g384-260830` before substantive work.
- Read `tasks/G384.md` and `00_RESEARCH_PROTOCOL.md` first.
- Read current parent Routes143, 147, 148, 149, 151.
- Independently inspected the cached primary text of Fouvry--Shparlinski 2011, especially Lemmas 2.3, 2.4 and Corollary 2.6, before using G378 as project evidence for the certified Vaughan gap list.
- Writes restricted to `outputs/G384`.
- No Lean/lake. No push.
- Goldbach remains OPEN.

## Primary source audit

Primary source: E. Fouvry and I. E. Shparlinski, “On a ternary quadratic form over primes,” Acta Arith. 150.3 (2011), 285--314.

Cached primary text inspected at `outputs/G362/sources/fouvry_shparlinski_2011.txt`.

Exact interfaces:
- Lemma 2.3, p.294: `sum_{q~Q} J_K(q) << (K^2 Q+K^4)K^eps`.
- Lemma 2.4, p.295, (2.3): `(a,q)=1`, `L,M<=q`, arbitrary `M_l<=M`, arbitrary complex inner coefficient `beta_m`, bound by `||beta||_inf` times the three Cayley-energy alternatives.
- Corollary 2.6, pp.295--296: modulus average of the third branch. The second averaged branch follows by the identical Hölder step and Lemma 2.3.
- The theorem has no Goldbach target variable; fixed `N` enters only via the phase numerator and is legal on the primitive layer because of `max_(a,q)=1`.

## Exact anatomy derivation

For `kappa=mu*mu`, support is cube-free. Unique `m=u v^2`, `u,v` squarefree coprime. Prime-power values: `kappa(p)=-2`, `kappa(p^2)=1`, hence `kappa(m)=kappa(u)`.

Route125 gcd split:
`g=(a,m)`, `a=g a0`, `m=g m0`, then Route139 `g=h g1`, `m0=h m1`, so `m=h^2 g1 m1`. Put `m1=r p v^2`.

Then phase:
`e_{a0}((N/g)j overline{h r p v^2})`.
Since `(m0,a0)=1`, both `h,v` are units modulo `a0`. Absorb `overline{h v^2}` into numerator. Therefore gcd with modulus is unchanged; squareparts do not alter primitive/nonprimitive classification.

Coefficient:
`kappa(m)=kappa(g1)kappa(rp)`. Prime peel leaves `kappa(r) log p/log u`. No `v` coefficient; `kappa(v^2)=1`. For fixed gcd layer `kappa(g1)=N^o(1)` and `kappa(r)=N^o(1)` in sup norm.

## Direct Lemma-2.4 ledger

Primitive root:
`Q=N^(1/2)`, `V=N^nu`, `P=N^tau`, `R=N^rho`, `rho=beta-2nu-tau`.

For fixed v, two averaged branches:
- `Q^(5/4) P^(1/2) R^(3/4) + Q P R^(3/4)`;
- `Q^(5/4) P^(3/4) R^(1/2) + Q P^(3/4) R`.

Restore V outside. N-exponents:
- `5/8+3beta/4-nu/2-tau/4`;
- `1/2+3beta/4-nu/2+tau/4`;
- `5/8+beta/2+tau/4`;
- `1/2+beta-nu-tau/4`.

So v count never worsens a term. FS windows:
A: `3beta-2nu-3/2 < tau < 2-3beta+2nu`.
B: `4beta-4nu-2 < tau < 3/2-2beta`.
Literal source lengths: `0<tau<=1/2` and `0<=beta-2nu-tau<=1/2`.

Exact max/min intervals written in RESULT.

Projection: branch A width iff `nu>3beta/2-7/8`; compatibility with physical `tau<=beta-2nu` iff `beta<3/4`. Under beta>1/2 and nu<beta/2, remaining inequalities follow. This yields root projection `1/2<beta<3/4`, `0<=nu<beta/2`, `nu>3beta/2-7/8`.

## Route148 restoration

For fixed v use effective residual-product parameter `h_v=2beta-4nu-1`, `sigma=2tau`. Per-v G378 gap list is in Q-exponents. Restoring `V=N^nu=Q^(2nu)` means each operative gap must exceed `2nu`, not merely be positive.

Solving for the Vaughan split c gives:
- lower `c>3h_v+8nu`;
- upper `c<(1-6h_v-16nu)/2`;
- upper `c<sigma-4h_v-8nu`;
- upper `c<sigma-h_v-2nu`;
- `sigma<1-3h_v-8nu`.

For h_v>0 the binding conditions reduce to:
`h_v<1/12-(8/3)nu`, `sigma>7h_v+16nu`, `sigma<1-3h_v-8nu`.
Equivalent N variables are recorded in RESULT. The beta interval exists only if `nu<1/32`.

Prime-power and p|r restored errors have weaker requirements than this lower sigma bound.

## Trivial collars

Tagged prime peel pair count is at most `U N^o(1)` with `U=RP=N^(beta-2nu)`. q*v*u total is `N^(1/2+beta-nu+o(1))`, so trivial power saving when `nu>beta-1/2`.

u=1 layer: m=v^2, coefficient 1, family `q*v` is `N^(1/2+beta/2+o(1))`, saving for beta<1. No attempt to force diagonal `overline{v^2}` into FS Lemma 2.4.

## Status

Mathematical verdict: positive component extension. Direct FS squarepart count is not a fatal loss; it is neutral/favorable term-by-term. Route148 needs a stricter gap ledger after V restoration and only handles very small fixed-power squareparts. Whole anatomy remains open.

## Pre-freeze checker

`checker.py` PASS after the final text-only RESULT typo repair. Verified cube-free anatomy, phase primitivity invariance, four direct-FS exponents, exact tau-projection region, Route148 v-family gap algebra, and trivial/u=1 collars.

## Freeze checkpoint

RESULT.md frozen read-only. SHA-256: `e780165e144816487b3c1d0fe9e62a16823f74ae57de2093f0a533b368026e3a`. Sidecar `RESULT.sha256` written. RESULT will not be modified after this point.

## Scope validation

PASS. Owned directory contains exactly `RESULT.md`, `TRACE.md`, `checker.py`, `RESULT.sha256`; no subdirectories. Frozen RESULT hash matches sidecar, readonly attribute present, checker PASS, and scoped git status is only `?? outputs/G384/`.
