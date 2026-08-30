# G126 TRACE — pre-Cauchy additive-product audit of the reflected rough Möbius packet

Date: 2026-08-29

Durable child: `goldbach-g126-260829`

Logical session: `s_a80186ca3c87a8a12d41340d`

Active run: `r_765f66a4a04c040a32229087`

## Scope and write discipline

Task: start from the exact least-prime / rough Möbius packet, prioritize the fixed-power cutoff `alpha=N^(1/10-epsilon)`, expand the reflected prime weight and the quotient Möbius weight **before the first large Cauchy step**, derive exact additive product equations, and test Bettin--Chandee / Deshouillers--Iwaniec / ABL / Wright / MQW interfaces with the global `N/log N` normalization restored.

Write restriction obeyed: only `outputs/G126/{TRACE.md,RESULT.md}` are written. No Lean/lake command. No push.

## T01 — session and protocol

Started a new Local Shell MCP Goal-mode durable logical session and bound it exactly as requested:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g126-260829 --session-id s_a80186ca3c87a8a12d41340d
```

Binding succeeded.

Read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G126.md`;
- parent Routes 064, 065, 066, 067, 068;
- adversarial outputs G99, G100, G112, G114, G117, G118, G87, G90, G71;
- primary/local Bettin--Chandee TeX;
- primary/local Assing--Blomer--Li TeX;
- primary/local Wright 2604.25177 TeX;
- Maynard local source for the standard HB/Vaughan architecture and uniform-residue comparison;
- current MQW arXiv source/statement (2511.07550) plus the existing G71 source-level specialization audit.

## T02 — exact starting object and normalization

Route064 gives the full-centered unique-small-prime coefficient, for squarefree `m=pr`, `p<=alpha<P^-(r)`, as

`-log p - S(N) mu(r) + negligible`,

where `S(N)` denotes the Route064 singular factor. Thus the genuine centered parity term is a rough shifted Möbius-prime correlation `mu(r)Lambda(N-pr)`; the physical `-log p` boundary is a distinct term. G112 also audits the canonical least-prime variant with `P^-(r)>p`.

For the algebra below I use a generic exact selector `Xi_{p,N}(r)` which may encode either the clean unique-small-prime support `P^-(r)>alpha` or the canonical least-prime support `P^-(r)>p`, plus squarefree, gcd, dyadic, and physical endpoint conditions. No selector is dropped when deriving the equations.

The theorem-facing core is

`T = sum_p omega_p sum_r mu(r) Xi_{p,N}(r) Lambda(N-pr)`,

where `omega_p=1` for the Route064 centered Möbius core (up to the common factor `S(N)`), and `omega_p=log p` covers the harder derivative-weighted variants used as stress tests in G112/G114.

Route065/G114 normalization:

- unit-weight alpha-rough absolute envelope: `~ N loglog(alpha)/log(alpha)`;
- log-p weighted envelope: `~ N`;
- parent counterexample/closure margin: only `N/log N`.

At `alpha=N^(1/10-epsilon)` the unit-weight packet therefore needs only an iterated-log amount of genuine signed cancellation beyond the absolute sieve scale, whereas the log-p variant needs roughly one full `log N` factor. Subpower alpha makes the parity budget much worse unless it unlocks a theorem unavailable at fixed power.

## T03 — shortest exact quotient identity

For every `r>1`,

`mu(r) log r = -(mu*Lambda)(r)`.

Hence exactly

`mu(r) = -(1/log r) sum_{cd=r} mu(c)Lambda(d)`.

On the squarefree support of the least-prime packet, `Lambda(d) != 0` forces `d` to be a prime divisor of `r`; then `(c,d)=1`. More importantly, for every such prime divisor `d|r`,

`-mu(c) log d/log r = mu(r) log d/log r`.

Thus all prime-peel terms have the **same sign as the original mu(r)** and

`sum_{d|r, d prime} log d/log r = 1`.

This is a decisive hostile point: the exact two-factor expansion is norm-preserving in the prime-divisor family, but it does not manufacture cancellation across that family. It merely transfers the parity into `mu(c)` while introducing a second von Mangoldt factor `Lambda(d)`.

Finite in-memory check on all squarefree `r<=200` found max identity error `2.3e-16` and zero prime-peel sign mismatches.

Substitution gives the exact pre-Cauchy form

`T = - sum_{p,c,d} omega_p mu(c)Lambda(d)/log(cd) * Xi_{p,N}(cd) * Lambda(N-pcd)`.

For the canonical least-prime selector, squarefree support becomes `p < P^-(c)`, `d>p`, `(c,d)=1`; for the clean unique-small-prime selector replace `p` by `alpha` in the rough inequalities.

## T04 — exact separation of the 1/log(cd) weight

The apparent two-variable denominator is not a structural obstruction. For `cd>1`, exactly

`1/log(cd) = integral_0^infty (cd)^(-t) dt = integral_0^infty c^(-t)d^(-t) dt`.

On a dyadic block `cd~R`, write `t=tau/log R`. Then the integral carries an overall `1/log R`, and the integrand decays exponentially in `tau`; a theorem with arbitrary log saving only needs uniformity through `tau=O(log log N)` after truncating an exponentially small tail.

So `1/log(cd)` can be separated without changing signs or taking absolute values.

## T05 — exact Vaughan expansion of Lambda(N-pcd)

Use the standard four-piece Vaughan identity already finite-checked in G11. For parameters `U,V>1`, define

`c_V(k)=sum_{e|k,e<=V} mu(e)`.

Then `Lambda(n)=a1(n)+a2(n)+a3(n)+a4(n)`, with

- `a1(n)=Lambda(n) 1_{n<=U}`;
- `a2(n)=-sum_{m e h=n, m<=U,e<=V} Lambda(m)mu(e)`;
- `a3(n)= sum_{e h=n,e<=V} mu(e) log h`;
- `a4(n)=-sum_{m k=n,m>U,k>1} Lambda(m)c_V(k)`, effectively `k>V`.

Choose, for a concrete short-boundary audit, `U=V=N^(1/3)` (fixed log slack may be inserted). The `a1` contribution is power-small in a genuine least-prime parametrization because each complement has a unique least prime: even with one or two logarithmic weights it is `N^(1/3) log^O(1) N`, far below `N/log N`.

Each nonboundary Vaughan piece is exactly a two-factor product `n=ab` after collapsing the short internal variables in `a2`:

1. V2: `alpha_2(a)=-sum_{m e=a,m<=U,e<=V} Lambda(m)mu(e)`, `beta_2(b)=1`.
2. V3: `alpha_3(a)=mu(a)1_{a<=V}`, `beta_3(b)=log b`.
3. V4: `alpha_4(a)=-Lambda(a)1_{a>U}`, `beta_4(b)=c_V(b)1_{b>V}`.

Therefore every nonboundary term of G126 has the exact additive-product equation

`ab + p c d = N`.

Precisely,

`T_j = - sum_{ab+pcd=N} omega_p alpha_j(a) beta_j(b) mu(c)Lambda(d) Xi_{p,N}(cd)/log(cd)`

for `j=2,3,4`, with the stated roughness, squarefree, coprimality, dyadic and endpoint support carried by `Xi`.

An independent finite in-memory check for `N=50,80,100,140`, `p<=7`, squarefree `r` with `P^-(r)>p`, comparing the original `sum mu(r)Lambda(N-pr)` to the fully expanded `Lambda=mu*log` four-product equation, agreed to floating error below `3e-14` in every case.

The `Lambda=mu*log` check is not used as a replacement for Vaughan in the theorem audit; it is a direct sign check of the same `ab+pcd=N` geometry.

## T06 — dyadic ranges and coefficient norms

Let `L=log N`. On a block `p~P`, `a~A`, `b~B`, `c~C`, `d~D`, nonemptiness requires the exact equality `ab+pcd=N`; after additionally localizing `n=ab~X` and `m=pcd~Y`, the actual values `n=ab` and `m=pcd` satisfy `n+m=N`, while the dyadic scales obey `AB~X` and `PCD~Y`. Thus `X,Y` are scale parameters, not exact summands.

At the prioritized cutoff,

`P <= alpha = N^(1/10-epsilon_0)`.

In every macroscopic complement cell `Y~N`,

`CD~N/P >= N^(9/10+epsilon_0)`,

so at least one of `C,D` has length `>= N^(9/20+epsilon_0/2)`. Thus the quotient prime-peel does **not** produce two short quotient factors; one of them is necessarily very long in the macroscopic cells.

Safe dyadic L2 norms, before using rough density, are:

- V2: `|alpha_2(a)|<=sum_{m|a}Lambda(m)<=log a`, hence `||alpha_2||_2 << A^(1/2)L`; `||beta_2||_2 << B^(1/2)`.
- V3: `||alpha_3||_2 <= A^(1/2)`; `||beta_3||_2 << B^(1/2)L`.
- V4: `||alpha_4||_2 << A^(1/2)L` trivially; `|c_V(b)|<=tau(b)` and the standard divisor-square mean gives `||beta_4||_2 << B^(1/2)L^(3/2)` (any fixed larger log power is harmless).
- quotient Möbius coefficient: `||mu(c)||_2<=C^(1/2)` before rough-density gain.
- prime quotient coefficient: `||Lambda(d)/log(CD)||_2 << (D log D)^(1/2)/log(CD)` on prime support, and crudely `<<D^(1/2)L/log(CD)`.
- outer prime family: unit weight `||1_{p~P}||_2 << (P/log P)^(1/2)`; log-p weight `||log p||_2 << (P log P)^(1/2)`.

The normalized peel weights satisfy an exact family identity, so summing all `D`-blocks costs at most a dyadic logarithm, not a hidden power. A weighted Cauchy in the prime-divisor peel can also use `sum_d log d/log r=1`; it creates no gain and no power-size loss.

A crude five-variable dyadic decomposition uses at most `O(L^5)` blocks. Thus a convenient sufficient future per-block error `N/L^7` would sum to `O(N/L^2)`, safely below the global `N/L` margin. The logically weakest requirement is only that the **recombined** total error be `o(N/L)`.

## T07 — exact regrouping to the weakest bilinear interface

For fixed Laplace parameter `t`, group `q=pc` **before any absolute value**. Under the least-prime condition the factor `p=P^-(q)` is unique. Define the special signed coefficient

`lambda_t(q) = sum_{pc=q, p<=alpha, p<P^-(c)} omega_p mu(c)c^(-t)`

(with `alpha<P^-(c)` in the clean unique-small-prime packet and the exact squarefree/gcd support included).

Then each Vaughan block is equivalently

`T_j = - integral_0^infty sum_q lambda_t(q) sum_d Lambda(d)d^(-t) gamma_j(N-qd) Xi(q,d) dt`,

where `gamma_j=alpha_j*beta_j` on the localized Vaughan block and `Xi` retains `d>p`, `(q,d)=1`, the exact moving endpoint, and all physical selectors.

Expanded again, `gamma_j(N-qd)` is exactly the equation `ab+qd=N`, i.e. `ab+pcd=N`.

This grouped form is useful because it identifies the genuinely weakest missing theorem as a **special signed q-average of a shifted prime-product correlation**, not a general arbitrary-coefficient Kloosterman theorem.

## T08 — Bettin--Chandee test

Primary BC input is a trilinear Kloosterman-fraction form `sum_{a,m,n} alpha_m beta_n nu_a e(theta a mbar/n)` with separated L2 coefficients. Their determinant-equation corollary has smooth weights on two determinant variables.

The G126 equation `ab+pcd=N` is not itself a BC kernel. To reach an inverse phase one must first convert the exact equality to a congruence and complete/Poisson-transform a variable, or square/cross-correlate a dispersion expression. If one uses the natural modulus `q=pc`, the exact congruence is `ab == N (mod pc)` but the quotient is not free: it is exactly `d=(N-ab)/(pc)` and carries `Lambda(d)` plus rough/coprime support. Deleting this quotient factor is the first illegal step. Keeping it leaves a coefficient depending jointly on `(a,b,q)` and outside the BC theorem.

The determinant corollary also does not directly match the plus-product equation with positive variables while retaining the arithmetic `p,c` decomposition and its rough Möbius sign.

Verdict: BC is a plausible downstream engine **after a new dispersion reduction**, not a direct pre-Cauchy estimate for G126.

## T09 — Deshouillers--Iwaniec / ABL test

ABL's source-level spectral theorem estimates a quintilinear Kloosterman-fraction sum with a smooth `(c,d,...)` weight and an arbitrary sequence `b_{n,r,s}`. It is again a downstream Kuznetsov/Kloosterman input, not a theorem for the additive equality `ab+pcd=N` itself.

ABL's Titchmarsh theorem is unusually uniform in the additive shift and has an explicit main term, while ABL PrimeAP allows a Goldbach-sized residue. Thus **large residue size is not the fatal issue here**.

The fatal coefficient mismatch is earlier:

- before quotient peeling the progression `n==N (mod p)` carries `mu((N-n)/p)`;
- after quotient peeling and using modulus `pc`, the quotient is prime and carries `Lambda((N-ab)/(pc))`;
- ABL's Titchmarsh inputs cover `tau` or fixed-character convolutions, not this `mu*Lambda` derivative coefficient / prime quotient;
- ABL PrimeAP counts one prime in a progression but does not require the quotient to be prime.

Verdict: no legal direct ABL/DI closure before the first large Cauchy.

## T10 — Wright test

Wright's current product-AP dispersion theorem controls centered sums of `sum_{ab == a0 (mod q)} alpha_a beta_b` under specific unbalanced factor ranges, with one Siegel--Walfisz coefficient; its fixed-factor BC refinement is an exponential-sum input later in that argument.

For G126, taking `q=pc` gives exactly

`sum_{ab == N (mod q)} alpha_a beta_b * Lambda((N-ab)/q)/log(c(N-ab)/q)`

with the quotient required positive, prime, rough relative to the least prime, and coprime to `q`.

Wright controls the expression **after the displayed reflected quotient factor is deleted**. That deletion is not a harmless weight removal; it is precisely the parity-bearing second-prime condition introduced by the exact Möbius peel.

Taking `q=p` instead leaves the full `(mu*Lambda)((N-ab)/p)` quotient. Taking `q=pcd` removes the quotient only by putting the entire complement into the modulus, which is `~N` in macroscopic cells and outside the relevant distribution range.

There is an additional range failure in hard Vaughan blocks near root-scale moduli: with `U=V=N^(1/3)`, the V4 hard block has both product factors `>N^(1/3)`, while Wright's root-scale branch only admits a drastically shorter convolution factor. But this is secondary; the quotient-prime mismatch already kills the exact map.

Verdict: no legal Wright application.

## T11 — MQW test

MQW 2511.07550 Theorems 1.1/2.1 are fixed-modulus bilinear Kloosterman-kernel estimates with arbitrary L2 coefficient sequences. The current primary statement explicitly starts from a periodic kernel `Kl_2(cmn;q)` for a fixed modulus `q`; G71's source-level specialization found a genuine local improvement in a different post-dispersion endpoint.

G126 has no Kloosterman kernel before the required dispersion/completion. Producing one by fixing `q=pc` again leaves the reflected prime quotient `Lambda((N-ab)/q)`, and a pointwise fixed-q theorem has no mechanism to preserve cancellation across the signed least-prime `q=pc` family. Triangle over that family restores the full family cost; a second Cauchy squares away the Möbius sign.

Therefore the G71/G90 local MQW gain cannot be transplanted as a black box to the present pre-Cauchy packet.

Verdict: MQW remains a downstream fixed-modulus engine, not the missing pre-Cauchy theorem.

## T12 — diagonal and main-term audit

Two distinct warnings must be kept separate.

1. **Prime-divisor peel diagonal.** The `d|r` expansion itself is benign in size because the normalized weights `log d/log r` sum to 1. It yields no hidden family gain.

2. **First large dispersion Cauchy.** Cauchy in the signed `q=pc`/`p,c` family replaces `mu(c)` by positive square weights on the diagonal. There is then no reason for the diagonal to sit below the `N/log N` global margin merely from coefficient norms. In the physical transition packet this warning is concrete rather than hypothetical: G118 constructs a fixed-sign subpacket of order `N`, so an approach that tries to prove every transition/dyadic component is `o(N/log N)` is false. A legal theorem must expose an explicit local main/diagonal and show how it recombines with the full Route064/Route006 centering.

Thus a theorem which estimates only an off-diagonal Kloosterman remainder after discarding the exact main is not enough.

## T13 — weakest new theorem interface isolated

The minimal useful new input can be stated in the grouped `q=pc` variables.

Let `alpha=N^(1/10-epsilon_0)`. For each nonboundary Vaughan block `gamma=alpha_j*beta_j`, dyadic `q~Q`, `d~D`, fixed even `N`, and `t=tau/log R` with `0<=tau<=C log log N`, define

`E_q(N;D,t) = sum_{d~D,(d,q)=1} Lambda(d)d^(-t) gamma(N-qd) Xi(q,d) - M_q(N;D,t)`.

Here `Xi` retains the exact least-prime roughness, squarefree condition and physical moving endpoint; `M_q` is an explicit main term, not assumed zero.

Define the exact special signed least-prime coefficient

`lambda_t(q)=sum_{pc=q, p<=alpha, p<P^-(c)} omega_p mu(c)c^(-t)`.

A theorem sufficient for G126 would prove, jointly before Cauchy,

`|sum_{q~Q} lambda_t(q) E_q(N;D,t)| << N/log^A N`

for enough fixed `A` (a convenient local version is `A>=7` under the crude `O(log^5 N)` dyadic count), uniformly in all admissible Vaughan blocks and fixed target `N`.

For the full-centered unit-weight packet the logically required aggregate is only `o(N/log N)` after all blocks and mains are recombined. For the derivative-weighted stress-test packet the same final target requires a full logarithmic gain over its `O(N)` absolute envelope.

Equivalent ungrouped theorem:

`sum_{ab+pcd=N} omega_p alpha_a beta_b mu(c)Lambda(d)/log(cd) * Xi = explicit main + small error`,

jointly in `p,c,d` and without taking absolute values in `p` or `c` first.

This theorem is weaker than a general four-variable arbitrary-coefficient result: `q` is restricted to the exact least-prime coefficient generated above and `gamma` only has to range over the three Vaughan classes.

## T14 — conclusion

Status: **negative for current-tool closure; positive exact reformulation.**

The quotient Möbius sign can be expanded exactly and cleanly, but the shortest expansion transfers the parity obstruction into a second von Mangoldt factor. After Vaughan on the reflected prime, the first exact hard object is `ab+pcd=N`, or equivalently a signed least-prime `q=pc` average of `Lambda(d) gamma(N-qd)`. Existing BC/DI/MQW estimates start only after a Kloosterman phase has been created, and existing ABL/Wright AP theorems omit the prime/reflected quotient that is essential here.

No current theorem checked gives the required pre-Cauchy signed family estimate with the exact main and global normalization. Goldbach remains open.

## T15 — final output verification and hash

Final scope check found exactly two files under `outputs/G126`: `TRACE.md` and `RESULT.md`. Scoped `git status --short -- outputs/G126` reports only the new untracked output directory; no file outside `outputs/G126` was written by this task.

Final `RESULT.md` SHA-256 after all content edits:

`A86327838688DE3097FBC6F1EF267245528CCD661B7A55FC0F4C3FFE1566A819`

No Lean/lake command was run. No push was performed.
