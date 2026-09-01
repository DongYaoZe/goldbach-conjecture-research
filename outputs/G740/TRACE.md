# G740 TRACE

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g740-260831`  
Logical session: `s_241a88cece03f8d899d799bf`  
Write scope: `outputs/G740/` only

## T00 — task acquisition and durable binding

User supplied only `G740`, continuing the established Goldbach child-worker protocol.

Started a new durable Local Shell logical session in Goal mode:

`session=s_241a88cece03f8d899d799bf`, label `Goldbach G740`.

Read first:

- `tasks/G740.md`, SHA-256 `e916e0bd78bc9a1264381eb45a2b98b206e40bbe82c36d4a78e4d60159761116`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

An initial guessed bind `goldbach-g740-260901` was rejected as unknown. Instead of inventing a task id, read `tasks/BATCH_23_G714_G745_MANIFEST.md`, SHA-256 `71ebcfebed4a2437010cfa94f821495fe9d895d76f27e4f35839eb8f674f7379`, which identifies Wave32 parent `goldbach-wave32-260831`. Checked frozen G726/G718 traces for the actual date-suffix convention. Then

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g740-260831 --session-id s_241a88cece03f8d899d799bf
```

succeeded.

Created Goal plan `b1a2884e9e274071877b8b5a154943f9` with five protocol steps.

## T01 — task objective

G740 asks for a direct attack on M2 squarefree-composite near-primitive conductors retaining all `Omega(r)` and factor scales jointly, specifically testing:

- physical `mu(r)=(-1)^Omega(r)` before positivity;
- primitive Gauss/root-number/CRT phases;
- Ramaré identities;
- multiplicative-function decompositions;
- a genuinely signed operator across distinct complementary conductors.

Target: any fixed `L^-delta` gain for the unrestricted composite near-primitive family, fixed adversarial even `N`, with exact one-count/sign structure and descendants.

## T02 — controlling M2 ancestry read

Read independently:

- Route194 hostile-certified repaired M2 conductor critical, SHA `e7565d430c0b32ffcaec57a0212ba554d604c8e875ac080107af9b6567b54a58`;
- Route201 certified primitive divisor-projector, SHA `d7ff913e9e1e32b2463be5e775f2eacf7ef09c2a0fd093892d054579a579f404`;
- Route204 certified Gauss/root-number reassembly no-free-lunch, SHA `72f6814c81327637c814ef99cd08c1e275a396e436037a1259d184a896f31f0f`;
- Route206 hostile-certified polylog lift compression, SHA `3c015cc956e009b8cb7852cc600ff182b1cf0b99812c08384e75121709f40fc1`;
- Route249 hostile-certified repaired common-frequency/small-quotient geometry, SHA `11564b68aa26e732550cb61da477218d66d9da610653be02f657848afc59e099`;
- Route338 M2 near-primitive log boundary candidate, SHA `8e45694c560d88fc25146e122f0e2a5596952e086f192416886dc2f466bebb07`;
- Route358 hostile-certified prescribed composite component, SHA `ded5a2432aa30584497fce2bda46a3d9caa804d605146fe35a100b100a1fa75`.

Read frozen sibling results:

- G476 root-number saturation, SHA `0aeebf8e1ee2b0447fa538d9db5014a13d956ed43c46b71757e91a1325f45359`;
- G571 repaired common-frequency descendants, SHA `b559886fcb9b9b5b479f0961633e08ca2e9b5ab56bdc440225fb666b1ad69624`;
- G679 near-primitive one-log boundary, SHA `db61c69482a754fbf5b57434be75a56b50973a11f6d571d60d8ab848e7ef20d3`;
- G695 prescribed composite-factor component theorem, SHA `492530726645317a9817a6ef7a7a758e9f24279d5e1c50f581b3cdfcfdd0b76a`;
- G711 previous cross-factor-scale attack, SHA `28299184bf3433bd08ef1ca9f6caacf7791670a7adff25ee997928a14a0b1d76`;
- G718 strict-blind mask-aware repair/refutation, SHA `56c500ef238421da614bbec9b87ca2ec7d64a234fab2dffc4d6e2f09a53df485`.

Before using them as certified evidence, explicitly checked every listed RESULT is read-only and its `RESULT.sha256` matches the current file. All six checks passed.

## T03 — crucial frontier correction from G718

Wave32 G740 was written against the then-current Route365 composite-state-collapse frontier. Frozen G718 later refuted Route365's central state algebra.

The exact inducing lift `s=q/r` retains `(h,s)=1`. Mask-aware h-Poisson has period `ds`, produces Ramanujan factor `c_s(k)`, and leaves common frequency `j=vk`, not `svk`.

Therefore G740 must use G718's corrected states:

```text
G=(q,j), R0=q/G,
v|G, w|R0,
s=(G/v)w, d=R0/w, r=vd, k=j/v.
```

Exact state weight after Ramanujan collapse:

```text
omega_vw = mu(R0)/G * mu(v)*v / [w*phi(v)*phi(w)].
```

Centered projector:

```text
Pi_d = 1_{d | N-j p1 p2} - 1/phi(d).
```

This correction changed the G740 target materially. No Route365 cancellation claim was reused.

## T04 — exact cross-Omega summation

For fixed `(q,j,w)` put `d=R0/w` and impose composite true primitive conductor `r=vd`, i.e. `omega(vd)>=2`.

Derived

```text
F(G)=sum_{v|G} mu(v) v/phi(v) = mu(G)/phi(G).
```

Then

```text
S_G(d)=sum_{v|G, omega(vd)>=2} mu(v)v/phi(v)
      = F(G)       if d composite,
        F(G)-1     if d prime.
```

`d=1` has another elementary expression, but the exact centered projector `Pi_1` is zero.

Hence the complete composite-primitive-conductor state at fixed `(q,j)` is exactly

```text
mu(R0)/G * sum_{w|R0,d>1} S_G(d)/(w phi(w)) * Pi_d,
d=R0/w.
```

This is a useful compression: all `Omega(r)` sectors reduce to a complete `d` shell plus one prime-`d` boundary correction.

Classification: proved exact finite divisor algebra.

## T05 — first sign audit and correction of an exploratory overstatement

During exploration rewrote, on composite `d`, the coefficient as

```text
mu(G) mu(w) mu(d) / [G phi(G) w phi(w)].
```

Initially described this informally as cross-factor `w/d` Möbius interference. Hostile self-audit caught the issue:

at fixed `(q,j)`, `R0=wd` is fixed, so

```text
mu(w)mu(d)=mu(R0)
```

is constant. The exact Ramanujan lift sign and the physical `d` sign have already reassembled. There is **no independent fixed-q w-sign left to exploit**.

Final RESULT explicitly distinguishes:

- state summation at fixed physical `q`, where the `w` weights are positive apart from a fixed global sign;
- cross-conductor variation, where `R0`, `d`, or `w` genuinely changes and a Möbius theorem may act before positivity.

This correction prevents illegal sign reuse.

## T06 — cross-factor-scale constant-mode no-free-lunch

To test a genuinely cross-conductor complementary-factor operator, fixed the opposite factor and studied

```text
T(R)=sum_{a|R} mu(a)/(a phi(a)).
```

Exact Euler product:

```text
T(R)=prod_{p|R}(1-1/[p(p-1)]).
```

Because `sum_p 1/[p(p-1)]` converges and every factor is positive,

```text
inf_R T(R) >= prod_p (1-1/[p(p-1)]) > 0.
```

Thus the constant Mellin/factor-scale mode is uniformly nonzero. There is no automatic `o(1)` from this signed complementary factor.

A seeded finite diagnostic over the first 15 primes gave truncated product approximately `0.37542434`, consistent with the positive limiting product. The proof is the convergent Euler product, not the finite number.

Classification: proved no-free-lunch constant-mode lemma.

## T07 — corrected hard divisor zero mode

Let `M` have `k` eligible distinct prime divisors. For the unlocalized hard incidence, after the exact v-sum,

```text
Z_G(M)=sum_{d|M,d>1} mu(d) S_G(d).
```

Using

```text
sum_{d|M,d>1}mu(d)=-1,
sum_{p|M}mu(p)=-k,
```

obtained

```text
Z_G(M)=k-F(G)=k-mu(G)/phi(G).
```

This is the corrected G718-state analogue of G711's older composite-only zero-mode `k-1`.

It does not lower-bound the localized physical packet. It proves only that full cross-`Omega` plus prime-boundary recombination does not create an algebraic zero at factor-scale frequency zero.

Classification: proved exact functional no-free-lunch.

## T08 — Ramaré test

Checked two exact identities for squarefree `d>1`:

```text
mu(d) = -(1/omega(d)) sum_{p|d} mu(d/p),
mu(d) log d = -sum_{p|d} mu(d/p) log p.
```

The second gives a canonical one-count prime-factor partition using weights `log p/log d`.

Summing the identities back over the complete divisor family reproduces the same `mu(d)` functional. In finite diagnostics the composite-only zero mode remained exactly `omega(M)-1`, and the corrected v-summed mode remained `omega(M)-mu(G)/phi(G)`.

Conclusion: Ramaré can expose a bilinear interface, but no saving follows from the identity itself. A positive norm after the split spends the sign.

## T09 — multiplicative-function decomposition and positive principal-baseline component

Searched project evidence for rigorous Mertens inputs. To avoid importing a theorem only through a sibling, directly inspected the primary PDF:

`outputs/G357/sources/lee_leong_2208.06141v4.pdf`

SHA-256 `5c4a5e5286ee01333824808c9829c535042c0ee3e01eb8ea663027ad3285c4e6`.

Primary source: Ethan Simpson Lee and Nicol Leong, *New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function*, arXiv:2208.06141v4, 26 Jul 2024.

Inspected Theorem 1.1 directly. It gives explicit constants in

```text
|M(x)| < c1(x0) x exp(-c2(x0) sqrt(log x))
```

for sufficiently large x. Only the qualitative classical zero-free-region decay is used.

Derived exact convolution for

```text
f(n)=mu(n)/phi(n), h(n)=mu(n)/n:
f=h*g,
g(p^k)=-1/[p^k(p-1)] for k>=1.
```

Verified symbolically for every `n<300` in `checker.py`.

For every fixed `0<theta<1`, the Euler product gives

```text
sum |g(n)| n^theta < infinity.
```

For fixed smooth compactly supported W,

```text
sum_n f(n)W(n/X)
 = sum_d g(d) sum_m mu(m)/m W(dm/X).
```

Split at `d=X^(1/2)`. For small d, Lee--Leong plus partial summation gives arbitrary fixed negative logarithms uniformly. For large d, the weighted absolute tail of g is fixed-power small. Therefore

```text
sum mu(n)/phi(n) W(n/X) <<_{A,W} log(X)^(-A)
```

for every fixed A.

Removing prime n from the full squarefree family leaves

```text
sum_{omega(n)>=2} mu(n)/phi(n)W(n/X)
 = sum_p W(p/X)/(p-1) + O_A(log(X)^-A)
 << 1/log X
```

by elementary Chebyshev prime counting.

This is the one genuinely positive new analytic component of G740.

## T10 — scope audit of the Mertens component

Important limitation: ordinary smooth Mertens does not control

```text
mu(d) 1_{d | N-jp1p2} W(d/X).
```

The divisibility selector is discontinuous and depends on the fixed target and physical primes. Therefore the positive lemma is claimed only for the clean smooth conductor-only/principal-baseline coordinate after fixing other state variables sufficiently that the remaining d-dependence is smooth.

G740 does not claim uniform reattachment through every Route249/G571 target/numerator/coprimality mask. A future integrator may combine this component with separately certified target-uniform Mertens technology, but that is outside G740's positive claim.

This scope restriction is deliberate: it prevents the principal Mertens saving from being silently transferred to the hard incidence.

## T11 — root-number/CRT audit

Frozen G476 and certified Route204 were used as exact no-free-lunch inputs.

Primitive Gauss/root-number summation linearly reassembles the original reciprocal/divisor-projector kernel, including a coefficient-one full-conductor face. Thus root-number phases are not an independent random sign source.

After a positive Hilbert/character norm, all unit phases and the external Möbius sign are spent. Before positivity, one is simply proving cancellation in the same signed reciprocal/divisor shell.

No new external theorem was used here.

## T12 — checker construction and diagnostics

Created only under `outputs/G740/`:

- `checker.py`.

It tests exact algebra only:

1. `F(G)=mu(G)/phi(G)` and the composite-state v-sum;
2. direct corrected `(v,w)` state sum versus collapsed `S_G(d)` formula;
3. nonvanishing complementary-factor Euler product;
4. older composite-only zero mode `omega(M)-1` and Ramaré repartition;
5. corrected v-summed hard zero mode `omega(M)-mu(G)/phi(G)`;
6. exact convolution `mu/phi=(mu/n)*g` for `n<300`.

Final checker output:

```text
PASS cross-Omega v-state compression
PASS corrected composite-state collapse formula
PASS Artin-type nonvanishing complementary-factor mode
PASS composite zero mode = omega(M)-1 and Ramare repartition
PASS corrected v-summed hard zero mode = omega(M)-mu(G)/phi(G)
PASS exact f=(mu/n)*g convolution through n<300
ALL G740 EXACT DIAGNOSTICS PASS
```

Ran an additional seeded hostile random audit on 320 squarefree `(q,j,M)` systems. The direct and collapsed corrected state sums agreed in all 320 cases.

Finite checks are diagnostic only.

## T13 — mathematical conclusion

No source-legal unrestricted `L^-delta` theorem was found.

The sharp structural outcome is:

- cross-`Omega` primitive-conductor states collapse exactly to an all-d shell plus a prime boundary;
- fixed-q factor-scale Möbius interference is not available because the exact Ramanujan/physical signs have already reassembled;
- genuine cross-conductor complementary-factor constant mode is uniformly nonzero;
- the corrected hard zero mode is `omega_eligible(M)-mu(G)/phi(G)`, not zero;
- Ramaré identities are exact repartitions only;
- smooth conductor-only `mu/phi` principal mass is arbitrary-log small, with composite restriction leaving one prime-boundary logarithm;
- the hard fixed-target localized divisor incidence remains open.

Minimal successor theorem: a fixed-log centered Möbius-divisor covariance for the corrected G718 state packet on `N-jp1p2`, including exact lift/Ramanujan and Route249/G571 descendants, before positivity.

Goldbach remains OPEN.

## T14 — protocol status before closeout

No Lean/lake command was run. No push was performed. No shared synthesis file was edited. All writes are confined to `outputs/G740/`.

`RESULT.md` and this `TRACE.md` were written after the hostile sign audit and after validating the frozen sibling hashes.

## T15 — final freeze/hash/scope/secret/durable closeout

Final diagnostic rerun passed all exact checks. Placeholder scan found no `TODO`, `TBD`, `PLACEHOLDER`, or `FIXME` in the owned markdown files. Git scope reports only the untracked owned directory `outputs/G740/`; no shared project file was edited by this child.

Frozen `RESULT.md` read-only and wrote `RESULT.sha256`.

Final RESULT SHA-256:

```text
cec7c6ae13eb112132b0c478a5d8257e8e3d39a4704c77d885cc73cecf1d3a72
```

Re-read after freezing: hash matches `RESULT.sha256`, and `RESULT.md` remains read-only.

Local Shell `secret_scan` on `outputs/G740` returned zero findings.

Durable completion command:

```powershell
$env:PYTHONPATH='src'; python -m lws child-complete goldbach-g740-260831 --completion-ref sha256:cec7c6ae13eb112132b0c478a5d8257e8e3d39a4704c77d885cc73cecf1d3a72 --json
```

returned:

```text
durable_task_status: completed
legacy_task_state: COMPLETED
```

No Lean/lake. No push. Goldbach remains OPEN.
