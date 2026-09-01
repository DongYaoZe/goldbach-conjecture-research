# G696 TRACE — M2 common-frequency h-Poisson / centered large-prime-factor theorem across composite conductors

Date: 2026-08-31
Durable child: `goldbach-g696-260831`
Logical session: `s_8c287362582b0bb09fa07668`

## Protocol

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G696.md` first.
- Bound the durable task to the new logical session.
- Wrote only under `outputs/G696`.
- No Lean/lake invocation. No push.
- Fixed adversarial even `N` throughout; no target average was introduced.
- Every sign used analytically was retained until the exact point stated; no Möbius/root-number sign was reused after a positive norm.

## Project inputs inspected

Main structural inputs:

1. `synthesis/PARENT_ROUTE_194_hostile_certified_repaired_M2_conductor_critical.md` — exact conductor decomposition and near-primitive family.
2. `outputs/G448/RESULT.md` — exact induced Gauss factorization; lift `mu(s)` cancellation; surviving coefficient `chi*(s)/phi(s)`.
3. `outputs/G478/RESULT.md` and `outputs/G490/RESULT.md` — hostile-certified arbitrary-log compression of the lift family to `s <= log^B N`.
4. `outputs/G462/RESULT.md` — exact squarefree primitive Gauss projector/divisor formula.
5. `synthesis/PARENT_ROUTE_249_hostile_certified_repaired_M2_common_frequency_small_quotients.md` plus `outputs/G566/RESULT.md` and `outputs/G571/RESULT.md` — common-frequency Poisson coordinate and repaired descendant `(t,c)` ledger.
6. `outputs/G580/RESULT.md` — direct unified M2 theorem/interface audit.
7. `outputs/G518/RESULT.md` — prime-modulus centered large-prime-factor projector.
8. `outputs/G679/RESULT.md` and `synthesis/PARENT_ROUTE_338_candidate_M2_near_primitive_log_boundary.md` — prime-conductor `N/log N` benchmark and missing-log formulation.

## Positive primary source inspected directly

Task-owned copy made under `outputs/G696/sources/`:

- M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111–123.
- PDF SHA-256: `8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.
- Text extraction SHA-256: `3FCDA2C3E936D66AE4280565D9FC0783B6A41A21F2A721DFC15C872FE28ACF61`.
- Proposition 3 was checked directly: it records a maximal-endpoint, all-residue Bombieri–Vinogradov estimate for the bare Möbius function, the external input used by the target-uniform Mertens infrastructure inherited from G644.

No other external theorem is used positively by G696. Iwaniec prime-moduli, Assing–Blomer–Li, Drappeau–Topacogullari and recent large-prime-factor work are comparison/no-attachment items only.

## Exact derivation

Balanced M2 scales:

`Q=N^(1/2)`, `H=N^(beta-1/2)`, `P=N^(beta/2)`, `P^2=QH`, `J=Q/H`, `JP^2=N`, with `4/7<beta<7/12`.

After conductor decomposition write `q=rs`, `(r,s)=1`, with primitive conductor `r` and lift `s`. After G478/G490 it is enough, for any requested logarithmic accuracy, to retain `1<=s<=L^B`.

G462 primitive projection at squarefree `r` gives

`(1/phi(r)) sum_{chi mod r}^* tau_r(chi) chi(a) overline{chi(b)} = sum_{v|r} phi(v)^(-1) e_{r/v}(b bar(a) bar(v))`.

Insert `a=s p1 p2`, `b=N h`, put `d=r/v`, and perform smooth Poisson in `h` before any positive moment. The material dual congruence is

`d | N - s v k p1 p2`.

Define the common physical frequency

`j = s v k`.

Since `q=srv?` more precisely `q=s r=s v d`, the Poisson localizer obeys exactly

`H k/d = H j/q`.

Therefore every lift/projector divisor has the same top scale `j~Q/H` and incidence

`d | N-j p1 p2`.

On exact primitive/unit support, `(d,k)=1`, `(v,d)=1`, `(s,r)=1`, and `v|j`; hence

`(r,j)=v`,
`(q,j)=s v=s(r,j)`,
`q/(q,j)=r/(r,j)=d`.

The factors `1/phi(s)` and `1/phi(v)` combine to `1/phi((q,j))`. Thus the clean composite physical arithmetic kernel is

`mu(r)/phi((q,j)) * 1_{q/(q,j) | N-jp1p2}`.

The conductor lift `s` is retained as a genuine primitive-conductor state; it is not falsely collapsed merely because several `s` can divide the same `(q,j)`.

## Exact principal centering

Let `g=(q,j)`, `d=q/g`, `M=N-jp1p2`. Principal multiplicative detection modulo the reduced squarefree modulus `d` has density `1/phi(d)`. Since `(g,d)=1`,

`1/[phi(g)phi(d)] = 1/phi(q)`.

Hence exactly, before positivity,

`mu(r)/phi(g) * 1_{d|M}`
`= mu(r)/phi(q) + mu(r)/phi(q) * (phi(d)1_{d|M}-1)`.

The second term is the centered composite projector.

For each `p|d` define `Delta_p(M)=1_{p|M}-1/(p-1)`. Then

`phi(d)1_{d|M}=prod_{p|d}(1+(p-1)Delta_p(M))`.

This gives the exact CRT expansion into all nonempty products of centered local prime-divisor factors. For prime `q=r`, `s=1`, `(q,j)=1`, it reduces exactly to

`mu(q)(1_{q|M}-1/(q-1))`,

plus the principal baseline `mu(q)/(q-1)`, reproducing the G679/G518 prime projector.

## New positive component: principal baseline deletion

The baseline coefficient is

`mu(r)/phi(q)=phi(s)^(-1) mu(r)/phi(r)`.

A useful exact identity on Möbius support is

`mu(n)/phi(n) = sum_{dm=n,(d,m)=1} mu(d)mu(m)/(d phi(d) m)`.

Using the target-uniform raw Mertens theorem inherited from G644 and directly source-backed by Murty–Vatwani Proposition 3, partial summation gives, for fixed smooth dyadic `W` and any fixed `A,K`, uniformly for polynomial-size excluded-prime target `C`,

`sum_n mu(n)/phi(n) 1_(n,C)=1 W(n/X) << (log X)^(-A)`.

In the G696 baseline, after fixing `s,j,p1,p2` and the legal exact selectors, the `r`-dependence is a smooth dyadic weight through `q=sr`, `Hj/q` together with polynomial-size coprimality exclusions. Thus the lemma applies at `r~Q/s`.

Scale check: the top family has `j` count `~J/s`, semiprime count `~U/L^2`, and lift coefficient `1/phi(s)`. Therefore before the inherited physical positive logarithm,

`H * sum_{s<=L^B} [1/phi(s)] [J/s] [U/L^2] L^(-A)`
`<< H Q^2 L^(-A-2)`

because `JU=Q^2` and `sum_s 1/(s phi(s))` converges. Restoring the exact Route125 `H^-1` cancels `H`; restoring its single macroscopic positive logarithm leaves `N L^(-A-1)`. Choosing `A` arbitrarily large proves arbitrary-log negligibility of the complete ordinary principal baseline on the clean near-primitive layer. Descendant uniformity remains a required theorem hypothesis rather than being silently assumed.

This is the main new positive G696 component.

## Remaining theorem / no-go

The surviving centered family is

`mu(r)/phi(q) * [phi(q/(q,j)) 1_{q/(q,j)|N-jp1p2} - 1]`

with squarefree composite `q`, polylog lift `s`, fixed adversarial `N`, both prime variables, common `j~Q/H`, and the full Route249 `(a,m,t,c)` descendants/localizers/signs.

In G679 counting normalization the two prime densities supply `L^-2`; the physical Route125 factor restores one positive `L`. Thus any further fixed `L^-delta` in the centered composite family would improve the critical `N/L` scale; a clean full-extra-log target is `Q^2 L^-3` before physical restoration.

No current maintained source/interface audit gives a literal theorem with these simultaneous hypotheses. Prime-modulus sparsity is not available for the positive-density squarefree composite family. Existing Titchmarsh/shifted-prime/large-factor results have different averaging/modulus/variable geometry. No no-go theorem against new mathematics is claimed.

M2 remains OPEN. Binary Goldbach remains OPEN.

## Finite diagnostics

`checker.py` checks:

1. primitive squarefree-composite Gauss projector against explicit primitive-character enumeration;
2. nontrivial lift/projector common-frequency map and `v=(r,j)`;
3. exact composite principal/centered CRT factorization;
4. prime-boundary specialization.

The previously obtained output was:

`PASS primitive composite Gauss projector: 784 unit pairs; maxerr 6.466036496704425e-14`
`PASS lift+projector common-frequency map: 9 cases`
`PASS exact composite principal/centered CRT factorization: 1629 cases`
`PASS G679 prime-boundary specialization`
`ALL G696 DIAGNOSTIC CHECKS PASS`

Finite checks validate algebra/bookkeeping only, not the infinite analytic theorem or Goldbach.

## Final hostile checks before freeze

- Corrected a malformed TeX fraction in equation (696.3).
- Added a missing display terminator after equation (696.7).
- Repaired provenance wording so G696 does not claim direct inspection of Iwaniec's comparison theorem; the direct positive source inspection is Murty–Vatwani.
- Rechecked that the lift sign `mu(s)` never reappears after Route194/G448 cancellation.
- Rechecked that `s` and primitive projector divisor `v` are not confused with Route249 descendant variables `m,t,c`.
- Rechecked that principal cancellation uses `mu(r)` only before any positive norm.
- Rechecked prime specialization exactly matches the G679 centered divisor projector.

Pending at the time this TRACE entry was written: rerun checker, whitespace/scope/secret checks, freeze/hash RESULT, write sidecar, durable-complete and close Goal/session.
