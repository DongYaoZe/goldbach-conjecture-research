# G891 TRACE — M1 low-shell relative-trace theorem

Date: 2026-09-01  
Durable logical session: `s_371035828dab08c87ba32923`

## 0. Task and protocol

Task: `tasks/G891.md` — continue from the surviving low primitive/conductor shell after the G842 transform; seek a signed relative-trace/Poisson theorem retaining both physical Möbius factors and both centered semiprime structures, with a fixed `K`-power on the true residual shell.

Hard constraints honored:

- fixed adversarial even target `N`; no averaging in `N`;
- no physical Möbius/centered-semiprime sign is reused after positivity;
- no Lean/lake;
- no push;
- task-owned writes only under `outputs/G891`;
- finite computations used diagnostically only.

## 1. Durable/Goal setup

Started durable logical session

`goldbach-g891-260901`

with session id

`s_371035828dab08c87ba32923`.

Started Goal plan with four steps: dependency gate, mathematical research, artifacts, final verification.

## 2. Dependency gate and dispatch chronology

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G891.md`;
- frozen G842 RESULT;
- frozen G841/G736/G787/G738/G710 RESULTS for maintained M1 geometry and no-free-lunch context.

The task explicitly warns that G824 and G830 were unfinished at dispatch.

At the dependency gate:

- G842: RESULT read-only and hash matched `RESULT.sha256`; legal positive input.
- G841/G736/G787/G738/G710: RESULT read-only and hash matched their hash files; legal positive/context inputs.
- G824: by the dependency gate it had become read-only and hash-valid, but it is M2-side and G891 does not use it positively.
- G830: `RESULT.md` was not read-only and `RESULT.sha256` was absent. It remained non-frozen. It was treated only as provisional/status evidence and is not used in any G891 theorem.

A later G890 result was not available; no unfinished sibling result was promoted.

## 3. Frozen starting formula

G842 gives on the favorable-coprime G736 sector

`T_C(rho) = C sum_{d|C} mu(d)/d sum_k W((rho-kC/d)/R)`

with `C=c1*c2`, while the physical outer coefficient remains linear in

`mu(q1) mu(q2) beta_K^circ(b1) conjugate(beta_K^circ(b2)`.

G842 already deletes original divisor shells `d>=Y`, `Y=K^eta`, with a fixed `K^{-eta+o(1)}` pointwise trace saving before outer positivity.

The G891 object is therefore the coherent low shell

`T_C^{<Y}`.

## 4. First exploration: original d-shells are not geometric orbits

The initial observation was that distinct pairs `(d,k)` can have exactly the same center `kC/d`. Example: `k/d=1/2` appears as `(d,k)=(2,1),(6,3),(10,5),...` whenever those divisors occur.

Therefore a second triangle inequality in `d` would be analytically wasteful and would violate the task's instruction to preserve shell Möbius interference before positivity.

The correct coordinate is the reduced rational number `k/d mod 1`.

## 5. Exact reduced-rational reindexing

For every squarefree contributing `d|rad(C)`, uniquely write

`k/d = ell + a/r`, `(a,r)=1`, `0<=a<r`, with `r|d`.

Then `d=rm`, `(m,r)=1`, and `k=m(a+r ell)`.

Every term with the same `(r,a,ell)` has the same geometric center

`C(ell+a/r)`.

Summing its Möbius coefficients exactly gives

`A_{C,Y}(r) = mu(r)/r * sum_{m|rad(C)/r, (m,r)=1, rm<Y} mu(m)/m`.

This produced the exact orbit decomposition later stated in RESULT (0.6)--(0.7).

No absolute value occurred here.

## 6. Full coefficient check and correction to the isolated d=1 reading

Removing the truncation gives

`A_C(r)=mu(r)/r prod_{p|rad(C)/r}(1-1/p)`

and therefore

`A_C(r)=mu(r) phi(rad(C)/r)/rad(C)`

`= phi(rad(C))/rad(C) * mu(r)/phi(r)`.

For `r=1`, the complete integer-center orbit coefficient is

`phi(rad(C))/rad(C)`.

This corrects a possible over-reading of the isolated G842 `d=1` term. G842 correctly identifies that term as the physical identity shell, but once all geometrically coincident shells are reassembled, the entire integer orbit has the combined coefficient above.

This does not solve the problem: the factor is at best logarithmic/subpower in general and is not a uniform fixed `K` power.

## 7. New reduced-denominator tail deletion

For the truncated coefficient,

`|A_{C,Y}(r)| <= r^{-1} sum_{m|rad(C)/r} 1/m <= r^{-1} C^{o(1)}`.

For fixed `r<Y`, compact support of `W` leaves `O(1+r/V)` relevant centers in one compact rho-window, with `V=C/R`.

On strict M1, `Y<<V`, so this is `O(1)`.

Choose

`Z=K^zeta`, `0<zeta<eta`.

Summing over squarefree reduced denominators `Z<=r<Y` uses only `C^{o(1)}` divisor multiplicity and gives

`T_{Z<=r<Y}^{<Y} << C K^{-zeta+o(1)}`.

Only after obtaining this pointwise trace gain was the inherited positive envelope invoked, yielding outer scale

`ARK^{2-zeta+o(1)}`.

This is the principal positive result of G891.

## 8. Small rational orbit separation

For distinct reduced fractions `a/r,b/s`,

`|a/r-b/s| >= 1/(rs)` modulo integers.

Thus for `r,s<Z`, transformed centers are separated by at least `C/Z^2`.

On strict M1, `V=C/R~Q K^{o(1)}` and `K=N^kappa`, `kappa<1/12`. Choose fixed `zeta` small enough that `K^{2zeta}=o(Q)`. Then

`C/Z^2 >> R`.

Therefore compact windows attached to distinct surviving small reduced rational orbits do not overlap.

Consequence: there is no pointwise cancellation mechanism between different small rational orbits. Any further cancellation has to be arithmetic cancellation in the physical outer measure inside each orbit.

## 9. Identity-orbit obstruction

The truncated integer-orbit coefficient is

`S_C(Y)=sum_{d|C,d<Y} mu(d)/d`.

If `P^-(C)>=Y`, then no divisor `d>1` lies below `Y`; hence

`S_C(Y)=1`.

The maintained M1 favorable-coprime packet contains no hypothesis forcing every circle modulus to possess a small prime factor below `Y`.

Therefore a uniform fixed-power estimate for the identity orbit cannot be proved from shell Möbius cancellation alone.

This was the decisive no-free-lunch result.

## 10. Relation to frozen M1 obstructions

G736: separable square-root gains in the two semiprime slots, two row/Möbius slots, and common-quotient Poisson exactly reconstruct the critical `ARK^2` scale. So the small rational survivor must use a genuinely joint theorem.

G841: bounded-mode scalar Möbius/Fourier energy contains an untwisted coprime-Mertens channel. A generic fixed-power raw affine theorem would imply fixed-power Mertens cancellation and, under natural uniformity, a fixed zero-free strip for zeta. This supports the conclusion that the identity/small-rational orbit is not a routine BDH upgrade.

G710: after imposing an individual physical equation, its natural additive/multiplicative detector becomes flat. Thus one cannot collapse a low rational orbit first and hope to recover a fresh useful character later.

These are frozen context/guardrails; no new external theorem is imported.

## 11. Final residual theorem

After G842 high-`d` deletion and G891 medium reduced-denominator deletion, the favorable-coprime survivor has only

`r<Z=K^zeta`.

The theorem-facing coefficient must still contain jointly

`mu(q1) mu(q2) beta_K^circ(b1) conjugate(beta_K^circ(b2))`

plus exact one-count/localizer factors.

Any fixed estimate

`<< ARK^{2-delta} N^{o(1)}`

with `delta>0` on that complete small-rational aggregate would suffice for this M1 component.

G891 does not prove it.

## 12. Finite diagnostics

Created `outputs/G891/check_g891.py`.

The checker uses exact rational arithmetic and verifies:

- direct divisor-shell expression equals reduced-rational reindexing for thousands of small cases and several truncations;
- full closed orbit coefficient formula;
- `Y`-rough central coefficient exactly equals `1`;
- Farey separation.

Observed output:

```text
PASS reduced-rational orbit reindexing 3006
PASS full orbit coefficient formula 796
PASS Y-rough central identity 42
PASS Farey separation 2252
G891 DIAGNOSTIC PASS
```

Finite checks are diagnostic only.

## 13. Source/hash ledger before final freeze

Verified inputs:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
d39aa941441733ef0481c38e5679d31db78a9a89ae321dae7b9cae77213e2ddc  tasks/G891.md
549c5af666f99c70e2b2fba846031627a8e630924509f164c4a6bbd667da4bd8  outputs/G842/RESULT.md
2474605b822623300e4341b6fe3b8171071609eebda950b36e024c49780f690b  outputs/G841/RESULT.md
c2f245649a32b28e94f8e1ff2ea04996bd4be29c37df6d23548396901512fbd8  outputs/G736/RESULT.md
96b7be3f8517327346416b2bf64b454f383365e78da99cd7e8782abcee6a932b  outputs/G787/RESULT.md
21d599ec4cfd706e3fc5e9e79f8f9111f3f0a5c0aaf2ad074b4de365c611b334  outputs/G738/RESULT.md
9fda57dd2033d4921c86d3923e12d2255ce8932a94191eb2b17de00aaa895a4b  outputs/G710/RESULT.md
```

G824 status at dependency gate: later frozen/hash-valid but not used positively.  
G830 status at dependency gate: not read-only, no RESULT.sha256; not used positively.

## 14. Bottom line

G891 does not close M1. It finds the correct second compression of the G842 low shell: first merge all geometrically identical divisor shells into reduced rational orbits, then delete all reduced denominators above `K^zeta` with a new fixed power. The remaining small rational arcs are separated, and the identity arc can carry coefficient exactly `1` on rough circle moduli. Thus no further fixed power is available from pointwise shell interference alone.

The residual problem is a profile-specific signed four-structure covariance theorem inside finitely many low rational arcs, with the physical identity/common-quotient orbit among them.

M1 remains OPEN. Binary Goldbach remains OPEN.


## 15. Final closeout

Final `RESULT.md` SHA-256:

`7aa3d0de659809fb68bfa866ea9ca15220f625d58966542ae98cc8a831ad87f6`

`RESULT.md` was marked read-only; post-freeze hash matched `RESULT.sha256`. Final diagnostic rerun passed, text-integrity scan passed, secret scan was clean, and scope validation showed task-owned writes only under `outputs/G891`.
