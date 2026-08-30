# G498 TRACE — blind hostile duplicate of exact H4 Route195 integration

Date: 2026-08-30  
Durable child: `goldbach-g498-260830`  
Logical session: `s_60def8612c9ed236139baea4`

## Protocol and blindness

Task packet SHA-256:
`ef7ee67e4ba4f76646cdc8156856a1a6c41f43febbf4af74fa1bffaf287113a6`.

`tasks/G498.md` is stored in a non-UTF-8 encoding; it was decoded locally without modification. The blindness requirement was obeyed literally:

- before freezing `outputs/G498/PROVISIONAL.md`, G480 and Route208 were not read;
- the blind provisional was frozen read-only with SHA-256
  `6c3490f0c57613f37fa953eb3606ae0e8ae1fecfacfd344efe0eff375d20b754`;
- only after that freeze were `outputs/G480/RESULT.md` and `PARENT_ROUTE_208_exact_H4_Route195_integration.md` opened.

No Lean/lake command was run. No push was performed. All writes are confined to `outputs/G498`.

Goldbach remains OPEN throughout.

## Blind sources read before provisional freeze

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- Route127, SHA-256 `82f91b3cd33bb7124ffc5dd26d953fa45b71b61fce7af0d5e12d474db5c8ac0f`.
- Route159, SHA-256 `d8901397d32dea5ffdba4382b872fe63ed442905cf11f51ec712ec36343516e9`.
- Route163, SHA-256 `43218c3a03318ccef05663dcb135144d3d05df875f06e7e32d56fa709b7d02e6`.
- Route171, SHA-256 `2bf22971fe80ed61bdd31caecd7dc89fb80f4ec83327c1be651b8c1bc1eaaaef`.
- Route178, SHA-256 `7d9b7dcef762ff04cbad43d67bafe49aa6543b5b8f54d23b4a73e3609b5badec`.
- Route182, SHA-256 `944ca7a3ce46bf565845143f637f13043642890d213bb859a5fab18ba14f96da`.
- Route183, SHA-256 `c0529e5cd7ef25c8665ed83a5c8578dd957f0c3cdb22083e50dea7a714c3b679`.
- Route192, SHA-256 `dd90cca620247615716036c3e2ff572704e76c3590b77b9cc31a9800192705d0`.
- Route194, SHA-256 `e7565d430c0b32ffcaec57a0212ba554d604c8e875ac080107af9b6567b54a58`.
- Route195, SHA-256 `d2623b94585a157b8ec39409cd170d5144ddc7d1e511e2e0b3cc64bd1ec07fcd`.
- G408 hostile normalization result, SHA-256 `b8a79a54a48cdae4f14ccc912ab6090d83ed59f719346d9ee74e7c7c2afa6710`.
- G456 hostile Route195 result, SHA-256 `437660eb4f9c9dfa9d0755ec59ded8ee072a9e6504d4ed226a4a2314a47b043e`.
- G457 source/ledger repair, SHA-256 `a696996abfb0cc482c2f9c3066c414c42cfdeb506c57831c641d7238ba9e4834`.

No new external theorem was introduced by G498. Route195 is treated as hostile-certified input; G498 audits only its literal H4 integration and ancestry compatibility.

## Blind reconstruction

### 1. Exact H4 ancestry forces X subpower

The pivotal H4 representation has
\[
q=Av,
\qquad v\le R,
\qquad R=\exp((\log\log(3N))^3)=N^{o(1)}.
\]
Route171 normalizes
\[
v=HJu,
\qquad q=AHJu,
\]
and on a dyadic `v~V` packet Route183 uses
\[
X\asymp\frac{V}{HJ}\asymp u.
\]
Because `H,J>=1`,
\[
\boxed{X\le V\le R=N^{o(1)}}.
\]
Hence every literal Route171/183 H4 state has fixed-power exponent `x=0`. This is universal, not merely frequent.

### 2. Route171 actual modulus and target-gcd factor

G408 independently proves
\[
Ek+A_0nJu=C,
\qquad
\frac d{(d,q)}=GE.
\]
Its final gcd split is
\[
T=(g,A),\qquad g=Tg_1,
\qquad J=(g_1,w),\qquad G=g_1/J,
\]
so
\[
\boxed{g=TJG}.
\]
Since `g` is coprime to the forced factor removed from `A`, this is the same target-divisor relation later denoted `g=Gamma JG` in G480.

Route183 scales are
\[
X\asymp V/(HJ),
\qquad
Y\asymp N/(gAV),
\qquad
XY\asymp N/(gAHJ).
\]
Also `q=AHJu~AV` on the dyadic packet, so
\[
N/q\asymp gY.
\]

### 3. Restore the missing Route127 gate

Route127's surviving Type-II selector is
\[
\frac d{(d,q)}>
\sqrt{N/q}(\log(N/q))^{-B_\partial}.
\]
Using `d/(d,q)=GE`, the inherited lower edge for E is exactly
\[
\boxed{
E>
\frac1G\sqrt{\frac Nq}
(\log(N/q))^{-B_\partial}.
}
\]
At normalized scale,
\[
\frac1G\sqrt{N/q}
\asymp
\sqrt Y\,\frac{\sqrt g}{G}
=
\sqrt Y\left(\frac{TJ}{G}\right)^{1/2}.
\]
Therefore any integration omitting this gate is incomplete.

### 4. Exact universal integrated interval

The repaired hostile-safe Route195 lower guards are
\[
E>X,
\quad
E>\sqrt YL^{-C_0},
\quad
E>L^D e^{(\log L)^2},
\]
with
\[
X,Y\ge L^{2D},
\]
and upper edge
\[
E\le\sqrt{XY}L^{-D}.
\]
Intersecting the inherited actual-modulus gate gives
\[
\boxed{
E_-<E\le E_+
}
\]
where
\[
\boxed{
E_-=
\max\left\{
X,
\sqrt YL^{-C_0},
L^D e^{(\log L)^2},
G^{-1}\sqrt{N/q}(\log(N/q))^{-B_\partial}
\right\},
}
\]
\[
\boxed{E_+=\sqrt{XY}L^{-D}.}
\]

The interval is nonempty iff `E_+>E_-`. Dividing by the four lower barriers yields the exact multiplicative width
\[
W=\min\left\{
\sqrt{Y/X}L^{-D},
\sqrt X L^{C_0-D},
\sqrt{XY}L^{-2D}e^{-(\log L)^2},
G\sqrt{XY}L^{-D}\sqrt{q/N}(\log(N/q))^{B_\partial}
\right\}.
\]
The last factor is, using `N/q~gY`,
\[
\asymp
G\sqrt{X/g}\,L^{-D}(\log(N/q))^{B_\partial}
=
\sqrt{GX/(TJ)}\,L^{-D}(\log(N/q))^{B_\partial}.
\]

Equivalently, universal nonemptiness requires
\[
Y>XL^{2D},
\]
\[
X>L^{2(D-C_0)},
\]
\[
XY>L^{4D}e^{2(\log L)^2},
\]
\[
\boxed{
\frac{G^2X}{g}>
L^{2D}(\log(N/q))^{-2B_\partial}.
}
\]
The second is automatic from Route195's `X>=L^{2D}` when `C_0>0`.

A 20,000-state random positive-scale checker verified equivalence of the direct max-interval criterion with these four inequalities and verified
\[
\sqrt{TJ/G}=\sqrt g/G.
\]
Checker output: `G498 algebra checks: PASS (20000 states)`.

### 5. Macroscopic-Y simplification

Route182/183 already make short residual length power-negligible through the large fixed-target divisor `g|N`. Thus genuinely new Route195 states may be restricted to `Y>=N^delta` for fixed `delta>0`.

Then
\[
\sqrt YL^{-C_0}\gg X,
\qquad
\sqrt YL^{-C_0}\gg L^D e^{(\log L)^2},
\]
because `X<=R=N^{o(1)}`. The exact live interval becomes
\[
\boxed{
\sqrt Y
\max\left\{
L^{-C_0},
\frac{\sqrt g}{G}(\log(N/q))^{-B_\partial}
\right\}
<E
\le
\sqrt Y\sqrt X L^{-D},
}
\]
subject to `X>=L^{2D}` and exact structural E occupancy.

Its effective multiplicative width is
\[
\boxed{
W_{H4}=
\frac{\sqrt X L^{-D}}
{\max\{L^{-C_0},(\sqrt g/G)(\log(N/q))^{-B_\partial}\}}.
}
\]
Thus:
- `W_H4>1`: continuously nonempty;
- `W_H4>=L^eta`: robust logarithmic-width deletion;
- `W_H4=L^{omega(1)}=N^{o(1)}`: genuine subpower-width deletion;
- `W_H4<=1`: no Route195 gain.

### 6. No fixed-power H4 polygon

Route195's abstract fixed-power calibration is
\[
\max\{x,y/2\}<\rho<(x+y)/2,
\]
nonempty iff `0<x<y`.

Literal H4 has `x=0`, so the two power boundaries both equal `y/2`. No fixed positive-width interval in `rho` exists.

Directly,
\[
\frac{E_+}{E_-}
\le
\frac{\sqrt{XY}L^{-D}}{\sqrt YL^{-C_0}}
=
\sqrt X L^{C_0-D}
\le
R^{1/2}L^{O(1)}=N^{o(1)}.
\]
Hence
\[
\frac{\log(E_+/E_-)}{\log N}=o(1)
\]
universally. The actual-modulus gate only raises the lower edge and cannot create fixed-power thickness.

## Unblind comparison

After provisional freeze, the blinded references were opened:

- G480 RESULT SHA-256 `87b4d97ad07ebbc0249f49d132f61de2a5302d6838582d31e5bc066f0534fd69`;
- Route208 SHA-256 `ff822f35ed53fbd2f84633e0323b4bad77718b0c3f89539e6db8d9edf7d61303`.

Comparison result: **substantive agreement / PASS**.

The frozen blind provisional independently reproduced:

1. `X<=V<=R=N^{o(1)}` and therefore `x=0` for every actual H4 state;
2. the universal integrated interval with all four lower barriers;
3. the inherited Route127 actual-modulus gate;
4. the exact nonempty gate condition `G^2X/g > L^{2D}(log(N/q))^{-2B_partial}`;
5. the conclusion that Route195 yields only logarithmic/subpower width, never a fixed-power H4 polygon.

The only post-unblind refinement is notation and presentation: G480 writes `g=Gamma JG` and presents the macroscopic-Y width directly as `W_480`; these are algebraically identical to the blind `T,J,G` formulation because `T=Gamma` on the exact normalized support.

No mathematical repair to the blind derivation was required.

## Final classification

- Blind hostile duplicate of Route208 integration: **PASS**.
- Route195 normalized conductor-lift theorem: **remains certified**.
- Naked Route195 H4 fixed-power-polygon interpretation: **false / corrected**.
- Actual H4 gain: **guarded logarithmic/subpower corridor only**.
- Route127 actual-modulus gate: **mandatory and restored**.
- Goldbach: **OPEN**.
