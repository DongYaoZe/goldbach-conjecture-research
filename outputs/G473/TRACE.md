# G473 TRACE — modern complete-Kloosterman bridge for weighted Type III

Date: 2026-08-30
Durable child: `goldbach-g473-260830`
Logical session: `s_f06f6dc46e380caf0b97d1e6`
Active run: `r_8618e57a1ef98fb3ab2bd86a`
Write boundary: only `outputs/G473/`.

No Lean/lake command is used. No push is performed. Goldbach remains OPEN.

## T00 — protocol, task, bind

Read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G473.md`;
- `tasks/G473_PROMPT.txt`.

`outputs/G473` was absent at start.

Started a new Local Shell MCP durable logical session in Goal mode and bound

```text
goldbach-g473-260830 -> s_f06f6dc46e380caf0b97d1e6
```

successfully.

G473 has no sibling-blindness restriction. The task is specifically a modern complete-Kloosterman bridge for Route200's exact balanced weighted Type III cell, not a general survey of Kloosterman estimates.

## T01 — project packet reconstructed independently

Read the exact parent/decomposition chain:

- `synthesis/PARENT_ROUTE_200_certified_post_9_16_TypeIII_geometry.md`;
- `synthesis/PARENT_ROUTE_202_main_Vaughan_cutoff_conservation_lemma.md`;
- `synthesis/PARENT_ROUTE_203_wave16_postacceptance_live_map.md`;
- `outputs/G451/RESULT.md` and `TRACE.md`;
- `synthesis/PARENT_ROUTE_024_pascadi_blomer_kloosterman_interface.md`;
- Wave16 manifest and neighboring task statements only to disambiguate scope.

Recovered the exact balanced cell:

```text
Q=N^(1/2), P=N^beta, 9/16<beta<7/12,
T=P^(1/3),
d~T, ell~T, k~T,
T_q(K)=sum mu(d)Lambda(ell)c(k)e_q(K inv(d ell k)).
```

Route200's pre-completion extra theorem target is `T^(-delta)` with

```text
delta > 2 - 9/(8 beta),
```

reaching `1/14` at `beta=7/12`.

Route202 was used as a decomposition guardrail: pure Vaughan cutoff tuning cannot be counted as an analytic gain because sufficiently large product cutoffs recombine exactly to Lambda.

## T02 — primary/current literature audit

Current sources were checked independently at theorem level.

### Milićević–Qin–Wu

Djordje Milićević, Xinhua Qin, Xiaosheng Wu,
*Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550v1 (2025), Theorem 1.1.

Relevant literal hypotheses include

```text
1 <= M <= N q^(1/4),
M^(7/5) N < q^(3/2),
M N <= q^(5/4).
```

The theorem is for arbitrary modulus q and L2 coefficient arrays on additive intervals.

### Pascadi

Alexandru Pascadi,
*Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, arXiv:2511.08445v2 (2026).

Checked:

- headline general/factorable-modulus theorems;
- exact factorized-modulus Theorem 7.1;
- general arbitrary-length Theorem 7.8 forms (7.5) and (7.6);
- modulus-average corollary.

Important correction during the audit: Theorem 7.8 does permit arbitrary coefficient arrays on intervals up to the full modulus, so a q-dependent sparse reciprocal-image array is not automatically illegal for a fixed-q application. The relevant question is normalization against the best available trivial/operator bound.

### Blomer–Pascadi

Valentin Blomer, Alexandru Pascadi,
*Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1 (2026).

Primary TeX was read from

```text
literature/blomer_pascadi_2607.24311/main.tex
```

SHA-256:

```text
77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400
```

Checked the balanced theorem, general unequal-length theorem, and Pólya–Vinogradov-style complement. The balanced square-root headline saves `q^(-1/32+o(1))` for every modulus.

### Related modulus-average result

Blomer–Risager–Shparlinski (2025),
*Triple sums of Kloosterman sums and the discrepancy of modular inverses*.

Its modulus average keeps fixed integer Kloosterman arguments as the modulus varies, which is distinct from the moving `inv(r) mod q` second argument produced here.

## T03 — exact one-factor completion

The task asks to preserve two physical factors and complete only the third. The natural choice is the bounded/smooth k-factor.

For fixed q,d,ell put

```text
A = K inv(d ell) mod q.
```

Completion gives

```text
sum_k W(k/T)e_q(A inv(k))
 = (T/q) sum_h W_hat(hT/q) S(h,A;q).
```

Thus

```text
T_q(K)
 = (T/q) sum_h eta_h
   sum_{d,ell} mu(d)Lambda(ell) S(h,K inv(d ell);q).
```

The material dual length is

```text
H=q/T.
```

Writing `T=q^theta`,

```text
theta=2 beta/3,
3/8<theta<7/18,
H=q^(1-theta)>q^(1/2).
```

This transformation is exact up to the standard smooth-completion tail, which is arbitrary-power small by repeated integration by parts.

## T04 — completion zero frequency

For squarefree q and primitive A,

```text
S(0,A;q)=mu(q).
```

The h=0 piece per q is therefore bounded absolutely by

```text
(T/q) T^2 = T^3/q.
```

Restoring q~Q gives `T^3=P=N^beta`, which is power-saving because beta<1.

So the completion introduces no new principal-term obstruction.

## T05 — signed physical convolution and reciprocal image

For nonzero h define

```text
r=d ell,
alpha_r=sum_{d ell=r} mu(d)Lambda(ell)[weights].
```

Divisor bounds give

```text
||alpha||_2 <= T^(1+o(1)).
```

The physical support length is `R=T^2`. Since beta<7/12,

```text
R=T^2=q^(4 beta/3)<q.
```

Hence inversion modulo q is injective on reduced r-support. Fill the inverse images into the full additive interval `[1,q]`:

```text
gamma_n^(q)=alpha_r if n=inv(r) mod q, else 0.
```

Then exactly

```text
||gamma^(q)||_2=||alpha||_2.
```

The array depends on q and is additively dispersed over a full modulus interval. This is not fatal for a fixed-q theorem that explicitly permits arbitrary arrays up to length q.

## T06 — full Kloosterman-transform operator baseline

For the unnormalized matrix `S(h,n;q)`, the complete transform is Fourier -> inversion on units -> Fourier. Therefore its L2 operator norm is at most q.

The smooth h-array has

```text
||eta||_2 <= H^(1/2) N^o(1).
```

Consequently the fixed-q packet satisfies

```text
|T_q(K)| <= T^2 sqrt(H) N^o(1).
```

Restoring `q~Q` absolutely gives

```text
Q T^2 sqrt(H)=N^(3/4+beta/2).
```

This is the critical G473 normalization fact.

To beat N using a fixed-q theorem after this completion requires

```text
q^(-sigma), sigma>beta-1/2.
```

Equivalently in T units,

```text
delta_complete>3/2-3/(4 beta).
```

At the two open-strip limiting endpoints:

```text
beta->9/16: q^(-1/16)=T^(-1/6),
beta->7/12: q^(-1/12)=T^(-3/14).
```

At the hostile top the baseline is exactly `N^(25/24)`.

This proves that a theorem that merely exceeds the old `T^(-1/14)` target may still fail after this completion because the completion changes the normalization ledger.

## T07 — MQW audit

Using the literal full reciprocal-image array forces one additive interval length to be q and the other to be H. Then

```text
M N=q^(2-theta)>q^(5/4),
```

so MQW Theorem 1.1 fails its product-length hypothesis on every target cell.

Even replacing the full inverse support fictionally by physical length R does not repair the hostile top: `R H=q^(25/18)>q^(5/4)`.

Verdict: source-interface failure before quantitative optimization.

## T08 — Blomer–Pascadi audit

The balanced theorem's `q^(-1/32)` headline is strong enough to exceed Route200's old hostile `T^(-1/14)` deficit, since at `beta=7/12`

```text
q^(-1/32)=T^(-9/112),
9/112>1/14.
```

But the actual postcompletion requirement is `T^(-3/14)`, and `9/112<3/14`.

More importantly, the general unequal-length theorem on the legal full array `M=q,N=H` contains the term

```text
M^(1/15)/q^(1/15)=1,
```

so it gives no power saving at all over the full-transform scale.

Square-root localization does not recover the headline theorem. Restoring h/additive blocks costs at least `q^((1-theta)/2)`, which dominates `q^(-1/32)`.

Verdict: coefficient-legal full array, but wrong length/normalization for a saving.

## T09 — Pascadi audit and correction of a false preliminary objection

A preliminary idea that Pascadi 7.8 was unusable solely because the reciprocal-image array depends on q was rejected. For each fixed q, the theorem allows arbitrary interval arrays and uses L2 norms, so filling the sparse inverse image over `[1,q]` is formally legal.

The theorem is instead compared to the exact operator baseline.

For `M=q,N=H`, the displayed Theorem 7.8 prefactor is Weil-normalized at

```text
||alpha||||beta|| q sqrt(H),
```

whereas the full transform already has baseline

```text
||alpha||||beta|| q.
```

Optimizing its allowed parameter cannot recoup the full `sqrt(H)` discrepancy. The finalized exact checker verifies this on the whole rational grid.

For the bounded-coefficient form, placing the bounded h-array in the bounded slot is also insufficient after translating to the operator normalization.

For the favorable comparable-semiprime factorable-modulus theorem, even an optimistic direct-interval `T x H` specialization gives only `q^(-5/108)` at the hostile top; this is below the required `q^(-1/12)` after completion. The famous `q^(-1/12)` saving belongs to the balanced square-root geometry, not the present one.

Square-root block decomposition loses the favorable headline saving on restoration because `(1-theta)/2-1/12>0`.

Verdict: legal coefficient interface, insufficient normalization/geometry.

## T10 — modulus-average interfaces

The completion algebraically preserves the original signed q-weight. All fixed-q estimates above would discard this structure by absolute summation.

Pascadi's modulus-average corollary allows modulus-dependent coefficient arrays under domination by fixed arrays and with a fixed divisor in the modulus family. For the unrestricted squarefree q-family, fixed divisor 1 gives no favorable factorization leverage, while a nontrivial fixed divisor treats only a selected subfamily. The inverse-image support also moves with q.

Blomer–Risager–Shparlinski averages complete Kloosterman sums over the modulus with fixed integer arguments. The G473 second argument `K inv(r) mod q` moves with q and is not a literal instance.

Thus a future signed q x h theorem remains logically open. G473 does not prove an impossibility theorem for such a reorganization.

## T11 — nonprimitive h layers

If `g=(h,q)>1`, squarefree CRT/gcd decomposition produces exact smaller-modulus layers. Their number is subpower/divisor-bounded. G473 does not need to prove these layers hard: the primitive h-layer already exhibits the full reciprocal-array/operator-normalization obstruction to the tested fixed-q black-box scheme.

No lower bound or impossibility claim for the total packet is inferred.

## T12 — exact checker

Created `outputs/G473/checker.py` using exact `Fraction` arithmetic. Final checker SHA at write time:

```text
1601459bcac24dd91b74d85162417178768a7acbb6a703c8732b82d8c52f0538
```

The final run checked 3999 rational interior beta cells and exact endpoint limits. Output:

```text
beta-grid cells: 3999
hostile geometry: q=T^(18/7), H=q^(11/18)=T^(11/7)
operator q-sum baseline: N^(25/24)
required post-completion saving: q^(-1/12) = T^(-3/14)
BP square-root headline: q^(-1/32) = T^(-9/112)
Pascadi favorable-semiprime T x H theorem factor: q^(-5/108)
ALL ASSERTIONS PASSED
```

Finite/exact exponent checks are bookkeeping validation, not evidence for Goldbach.

## T13 — provenance hashes

Local project/source hashes:

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
4C96B67D6B3ECED8186C27A9964AABF4914BC11242A78FA7C326ADFCBE412FE3  tasks/G473.md
1FBD0769CA06719C90BB2ECE11DF13BF22E79A8CFCD215D562AFC766C4EE929C  Route200
C5E748E191828435D8E70D61E56468A68885537AE42202A074CE57307943B5F3  Route202
B9DD9A4A3425B63C44B41B30AED387B5885751B51B22DCFC089E394C10407E13  Route024
938F63E8B7B5A3BFCF82A2F6850128DA4414B5FEB2A5F4F45062A7D82324DEE4  G451 RESULT
77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400  Blomer-Pascadi 2026 primary TeX
```

MQW and Pascadi theorem statements were checked against the current arXiv versions identified above; no local source copy was created outside the owned output tree.

## T14 — final mathematical classification before freeze

- One-factor smooth completion: **proved exact transformation**.
- Completion h=0 term: **proved power-saving absolute bound**.
- Sparse inverse-image L2 norm: **proved exact preservation**.
- Full Kloosterman transform L2 baseline: **proved operator lemma**.
- Postcompletion target `q^(-(beta-1/2))`: **proved exponent ledger**.
- MQW 2025: **literal hypotheses fail**.
- Blomer–Pascadi 2026 full-array general theorem: **literal but no power saving**.
- Pascadi 2026 Theorem 7.8: **literal coefficient interface; normalization insufficient**.
- Existing modulus-average theorems: **no literal whole-q match found**.
- New joint signed q x h reciprocal-image theorem: **open target**.
- Post-9/16 interval from G473: **none certified**.
- Goldbach: **OPEN**.

## T-final — freeze / validation

Final protocol validation before durable completion:

- exact checker: PASS (3999 beta-grid cells);
- strict UTF-8 decode and unexpected ASCII-control scan: PASS;
- `git diff --check -- outputs/G473`: PASS;
- scoped Git status: only `outputs/G473/` untracked;
- secret scan: no findings;
- reparse points under owned tree: 0;
- `RESULT.md` frozen read-only;
- frozen RESULT SHA-256: `95FB0049BD849BA6565EA4CCA14A64525910E0EDD5635FB9BE4082D0439B1766`.

No Lean/lake. No push.

## T-complete — durable completion

Official LWS completion succeeded:

```text
child_task_id: goldbach-g473-260830
durable_task_status: completed
legacy_task_state: COMPLETED
completion_ref: outputs/G473/RESULT.md#sha256=95FB0049BD849BA6565EA4CCA14A64525910E0EDD5635FB9BE4082D0439B1766
```

The frozen RESULT was not modified after hashing.
