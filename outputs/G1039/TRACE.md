# G1039 TRACE

Date: 2026-09-01
Durable child: `goldbach-g1039-260901`
Logical session: `s_08867efa25d2dd7169fa215f`

## 1. Protocol and task gate

Read `tasks/G1039.md` and `00_RESEARCH_PROTOCOL.md` first. G1039 is not marked STRICT BLIND, so targeted repository search was permitted. Fixed adversarial sufficiently large even `N` was retained throughout. No target averaging, Lean/lake, push, or writes outside `outputs/G1039` were used.

The durable LWS child was bound by

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g1039-260901 --session-id s_08867efa25d2dd7169fa215f
```

## 2. Dependency search and provenance

The task asks specifically about the pre-positivity `A0+B` aggregate after physical Stage B has become certified. The relevant ancestry located and read was:

- frozen G917: literal fixed-target theorem-facing `A0` scalar;
- frozen G919: joint pre-volume determinant/circle theorem; resonant divisor major arcs reconstruct `A0`;
- frozen G922: exact constant-gauge transposition and the `C=A0+B` remainder;
- frozen G913: end-to-end physical prime-residual Stage-B closure;
- frozen G920: short-prime normalization and major-main compatibility repair;
- frozen G921: independent physical minor-arc attachment;
- frozen G924: genuinely earlier pre-Cauchy bypass architecture, used only to classify what a truly earlier theorem would look like.

A current G984 RESULT exists and states the same Stage-B integration, but at the G1039 gate it is writable and has no `RESULT.sha256`; it was therefore treated as provisional comparison evidence and not used positively. Likewise current G975 is writable with no sidecar and is comparison-only.

Freeze/hash check at the dependency gate:

```text
G917  4e52a483670fe19f71d3daf0fd205dff35663a9dae828f9ff742f834ecd2c6d5  RO=True
G919  2fa0624219a34d52103900431b7a78c30800d42eb1822131bf06410bf377b7da  RO=True
G922  4f165b99394778ef672086fad3f33926b465f6b987e164f52c8193d04467e43f  RO=True
G924  acb3adfe2179229c8f45fcd5327e8ae8a42aff401cd8d57a6c6a49208561f3e8  RO=True
G913  57930428ff618cbce420d9ce1bc57fd5b9e584c3844f87810372aa90c5a5c287  RO=True
G920  427a7fcd6956684890487717f6c809999a0dc368e9356a5c7e8cf2f64b0a8682  RO=True
G921  a201233233b3b3e74683355d7f6aef90cf26a6842f4881db225f3a885f13ba68  RO=True
```

All seven frozen files above had matching sidecars at the G1039 gate.

## 3. Primary/current source audit inherited by Stage B

G913 positively invokes H. A. Helfgott's smooth von-Mangoldt major/minor arc source class. The current primary arXiv pages were independently checked on 2026-09-01:

- `arXiv:1205.5252v4`, *Minor arcs for Goldbach's problem*;
- `arXiv:1305.2897v4`, *Major arcs for Goldbach's problem*.

The current pages expose v4 as the latest versions and no withdrawal marker was present. The major-arc page records only a title-fix comment; the minor-arc page records explanatory additions. G1039 imports no new external theorem beyond the already-frozen G913 Stage-B theorem.

## 4. Exact algebra re-derived

On one fixed bounded quotient/gcd fibre `c`, with the exact physical pre-positivity coefficient `W_omega`, incidence `I_omega`, Archimedean model `V_omega`, singular series `S_omega`, and constant projection `A_E(c)`, frozen G922 gives

```text
A0_c = (A_E(c)-1) sum_{omega:c} W_omega V_omega,
B_c  = sum_{omega:c} W_omega (I_omega-S_omega V_omega),
C_c  = A0_c+B_c.
```

Equivalently

```text
C_c = sum W_omega [ I_omega - (1+S_omega-A_E(c)) V_omega ].
```

This equality is before the new positivity used in separate estimates. No sign is created by this rewrite.

Frozen G913, with G920/G921 support, proves after full physical restoration that for some fixed `delta_B>0`, on every compact strict prime-residual cell,

```text
|B| << Q0 P (log N)^(-4-delta_B).
```

Put `T=Q0 P (log N)^(-4)`. Then the reverse triangle inequality gives the new G1039 obstruction

```text
||C|-|A0|| <= |B| << T (log N)^(-delta_B).
```

Therefore, for any fixed `delta_C>0`,

```text
|C| << T (log N)^(-delta_C)
```

implies

```text
|A0| << T (log N)^(-min(delta_B,delta_C)),
```

and conversely any fixed-log `A0` theorem implies the same kind of theorem for `C`, again with exponent `min(delta_A,delta_B)`.

This is the decisive change from G922's closeout status. G922 correctly called `C=A0+B` potentially weaker while Stage B was still open. Once the frozen physical Stage-B theorem is inserted, the target-scale theorem classes become equivalent.

## 5. Exact-cancellation audit

An exact or fixed-log cancellation `B=-A0+small` does not contradict the certified Stage-B theorem. Instead, because `B` is already fixed-log small, it immediately proves `A0` fixed-log small. Thus such a theorem would be an `A0` breakthrough, not a bookkeeping loophole.

No forced algebraic/local-density cancellation survives:

- G922's exact gauge transposition merely moves `A0` into the Stage-B-looking remainder;
- the correct singular-series major main of that transposed remainder is exactly `A0`;
- G922's finite countermodel has `B=0`, `A1=0`, but `A0!=0`, ruling out a coefficient-uniform identity forcing `A0+B=0`;
- G919 independently shows that a genuinely earlier standard circle decomposition still reconstructs `A0` on resonant divisor states.

The Hermitian `c<->-c` orientation only produces twice a real part; it is not antisymmetric cancellation. No residual Möbius, kappa, or root-number sign is reused after positivity.

## 6. Successor classification

At the now-certified Stage-A/Stage-B split, the weakest sufficient theorem is simply the aggregate G917.A0 fixed-target covariance bound. A theorem for `A0+B` at the same deletion scale is no weaker.

G924 does identify a genuinely earlier pre-Cauchy theorem architecture which would bypass the split, but it asks for a fixed-power material gain (not merely the fixed logarithm needed for `A0`) and also addresses the post-`4/7` family. It is therefore a stronger/different bypass theorem, not a surviving weak `A0+B` cancellation theorem.

Goldbach remains OPEN.
