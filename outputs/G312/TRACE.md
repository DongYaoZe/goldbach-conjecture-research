# G312 TRACE

## Session / scope
- Durable child: `goldbach-g312-260830`.
- LWS logical session: `s_050ae8e7931a2347b329d2e5`; active run `r_ecd74742f004575f673c3ab1`.
- Goal mode enabled and child bound before substantive work.
- Write scope: only `outputs/G312`.
- No sibling RESULT/TRACE files were read. The task did not designate a sibling source as required input.

## Sources read
- `tasks/G312.md`.
- `00_RESEARCH_PROTOCOL.md`.
- Current parent synthesis Routes116--126, in particular:
  - Route118: `nu_R=c_R*mu`, support gap `c_R(q)=0` for `2<=q<=R`.
  - Route121: on `s_R(y)<=R`, only `q=1` can contribute to the divisor decomposition.
  - Route123: `D_R=((c_R log)*mu)`, `D_R+tilde D_R=nu_R log y`, `D_R=0` on retained fibers, and `D_R!=0 => R<s_R(y)<=R^2`.
  - Route126: ordinary q/b localization exposes the q=1/b=2 atom; positive Cauchy/BDH is not a permitted hidden shortcut.
- No external theorem is needed for the G312 algebra below.

## Exact deformation under test
For every positive integer `y` define the finite q-gauge deformation

`A_t(y) = sum_{qm=y} c_R(q) mu(m) q^t`.

It is an exact finite divisor sum for every real/complex `t`, and `A_0(y)=nu_R(y)`. Define the complementary m-gauge

`B_t(y) = sum_{qm=y} c_R(q) mu(m) m^t`.

Because `qm=y`, exactly

`B_t(y)=y^t A_{-t}(y)`.

Differentiating these finite sums at zero gives

`A'_0(y)=D_R(y)`, `B'_0(y)=tilde D_R(y)`,

hence the Route123 identity is the exact infinitesimal complement relation

`A'_0+B'_0=nu_R(y) log y`.

A genuine relative q/m transport is

`T_t(y)=sum_{qm=y} c_R(q)mu(m)(q/m)^t = y^{-t} A_{2t}(y)`.

Thus

`T'_0=D_R-tilde D_R = 2D_R-nu_R log y`.

This is not a formal Taylor expansion: all families are finite exact arithmetic sums and all derivatives are derivatives of finite exponential polynomials.

## First structural finding
On a selector-retained fiber `s_R(y)<=R`, Route121 gives: if `q|y` and `c_R(q)!=0`, then `q=1`. Therefore, exactly for every parameter `t`,

`A_t(y)=mu(y)`,
`B_t(y)=mu(y)y^t`,
`T_t(y)=mu(y)y^{-t}`.

So the q-gauge deformation has a boundary-supported first derivative (`D_R`) but leaves the entire hard q=1 atom fixed for every finite `t`. The relative transport does move the q/m exponent, but its derivative on retained fibers is exactly `-mu(y)log y`, i.e. the hard atom reappears in the derivative.

## Exact integral test
For every finite real `tau`, the fundamental theorem of calculus is exact:

`nu_R(y)=A_tau(y)-integral_0^tau A'_t(y) dt`.

- retained `s_R(y)<=R`: `A_tau(y)=mu(y)` and `A'_t(y)=0` for all `t`; the hard atom stays entirely in the endpoint and is not boundary-integrated;
- excluded `s_R(y)>R`: `A_0(y)=0`, so `A_tau(y)=integral_0^tau A'_t(y)dt`; this is cancellation internal to the excluded fiber and does not transfer mass from the retained q=1 atom.

For the relative transport,

`nu_R(y)=T_tau(y)-integral_0^tau T'_t(y)dt`.

On a retained fiber this becomes exactly

`mu(y)=mu(y)y^{-tau}+mu(y)(1-y^{-tau})`.

Hence the path integral itself carries the retained hard atom. At `tau=1` the integral equals `mu(y)(1-1/y)` pointwise on every retained `y`; it is not supported on the Route123 boundary.

## Infinitesimal rigidity calculation
More generally, let `a(t),b(t)` be C^1 with `a(0)=b(0)=0` and

`F_t(y)=sum_{qm=y} c_R(q)mu(m) q^{a(t)}m^{b(t)}`.

Then exactly

`F'_0=(a'(0)-b'(0))D_R + b'(0)nu_R log y`.

Consequences:
- to cancel *all selector-excluded shares*, including the Route123 boundary where `D_R` can be nonzero, one needs `a'(0)=b'(0)`; then `F'_0=a'(0)nu_R log y`, which is supported on the retained selector rather than on the boundary;
- to make the derivative boundary-supported (zero on retained fibers), one needs `b'(0)=0`; then `F'_0=a'(0)D_R`, which is the q-only deformation to first order and does not move the retained q=1 atom.

Thus the complementary identity does not provide a first-order direction that both cancels excluded shares and converts the retained zeroth-order packet into Route123 boundary support.

## General pinned-atom principle
For any C^1 finite divisor-kernel deformation

`F_t(y)=sum_{qm=y} c_R(q)mu(m) K_t(q,m)`, `K_0(q,m)=1`,

one has on every retained fiber

`F_t(y)=mu(y)K_t(1,y)`.

Therefore, if `partial_t F_t` is supported only on selector-excluded/boundary fibers for all `t` in an interval, then `partial_t K_t(1,y)=0` on every retained `y`, so the endpoint still equals the original hard atom. Conversely, if an endpoint is arranged to remove the retained atom, the exact path integral necessarily contains a q=1 contribution on retained fibers. This is an exact finite-arithmetic obstruction to a boundary-integral representation by divisor-weight deformation alone.

## Fixed-N packet audit
The centered packet is

`P_R(N)=sum_{dk+y=N} mu(d)nu_R(y)log k`.

Applying any of the above deformations share-by-share keeps `N` fixed. On retained `y`, the q=1 atom is pinned, so the packet retains the fixed-target two-Mobius core; if one additionally localizes the slope `k`, Route126's fixed `k=2` diagnostic is still present. No averaging over `N` is introduced.

The exceptional share `y=1` cannot be divided by `log y`; its contribution to `P_R(N)` is exactly `Lambda(N-1)` and is at most `log N`, hence negligible versus `N/log N`. All derivative identities themselves remain valid at `y=1` because both sides are zero there.

## Exact checker
`outputs/G312/CHECKER.py` uses only integer/rational arithmetic plus formal prime-log coefficient vectors. It checks, for `R in {3,5,7,10,13}` and `1<=y<=1500`:
- `c_R*mu=nu_R` exactly;
- the support gap `c_R(q)=0` for `2<=q<=R`;
- `D_R+tilde D_R=nu_R log y` as an exact vector identity in the basis `{log p}`;
- `D_R!=0 => R<s_R(y)<=R^2`;
- the pinned retained-fiber atom: the only active divisor is `q=1`;
- exact integer-parameter identities `B_t=y^t A_{-t}` and `T_t=y^{-t}A_{2t}` for `t=-2,-1,0,1,2`.

Run result: `exact checks passed: fibers=7500, D-nonzero fibers=1128`.

The checker is a finite bug detector; the proofs in RESULT are algebraic and do not rely on finite verification.

## Finalization
- Exact checker re-run after RESULT finalization: `exact checks passed: fibers=7500, D-nonzero fibers=1128`.
- `RESULT.md` was made read-only before hashing.
- Frozen RESULT SHA-256: `edff45bf6d9f223630b6de348a3c6ed32bf3a4d18e4d3d436a9597d532112401`.
- Intended G312 write set: `outputs/G312/RESULT.md`, `outputs/G312/TRACE.md`, `outputs/G312/CHECKER.py` only.
- No Lean/lake command was run. No Git push/reset/clean/rebase was run. No sibling RESULT/TRACE was read.
