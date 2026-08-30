# G480 TRACE — actual H4 subpower-width integration of Route195

Date: 2026-08-30
Durable child: `goldbach-g480-260830`
Logical session: `s_e26d57f14998707cebf30023`

## 0. Task and source discipline

Task: independently integrate the hostile-certified Route195/G453 conductor-lift corridor with the literal H4 ancestry, where the normalized short variable is not generally a fixed power of `N`.

Read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G480.md` (decoded as UTF-8-sig because the shell file reader classified its embedded NULs as binary);
- Route159, Route163, Route164, Route171, Route178, Route182, Route183, Route192, Route195, Route203;
- G409, G420, G431, G432, G443, G453, G457;
- paired task G479 only to check scope separation (G479 attacks beyond the joint root; G480 is only the corridor integrator).

No sibling-output exclusion was imposed by G480.

No Lean/lake and no push.

## 1. Literal H4 ancestry forces X=N^{o(1)}

The pivotal derivative ancestry has global cutoff

\[
\mathscr R:=\exp((\log\log(3N))^3)=N^{o(1)}.
\]

A raw pivotal representation has

\[
q=p^e v h,
\qquad
R/p<v\le R,
\]

and after the Route171 normalization one has

\[
q=AHJu=Av,
\qquad
A=p^e h,
\]

with

\[
X\asymp\frac{V}{HJ}\asymp u,
\qquad
Y\asymp\frac{N}{gAV}=\frac{N}{gq},
\qquad
XY\asymp\frac{N}{gAHJ}.
\]

Because `HJu=v` and `v<=mathscr R`, every literal normalized H4 state satisfies

\[
\boxed{1\ll X\le V\le\mathscr R=N^{o(1)}.}
\]

Thus the fixed-power calibration `X=N^x` always has

\[
\boxed{x=0}
\]

at the H4 exponent level. The Route195 fixed-power condition `0<x<y` is therefore a calibration of the abstract theorem, not a physical H4 polygon that actually occurs in this ancestry.

This is the first main integration correction.

## 2. Exact normalized outer variables and target-gcd split

Use the Route431/432 normalization. Write

\[
F=(D,A),\qquad A=FA_0,
\]

and after the forced target-gcd split write

\[
\Gamma=(g,A_0),
\qquad
 g=\Gamma JG.
\]

Here `J` is also a divisor of the normalized pivotal variable `w=v/H`. Consequently

\[
\Gamma\le A_0\le A=N^{o(1)},
\qquad
J\le v/H\le\mathscr R=N^{o(1)},
\]

so

\[
\boxed{g/G=\Gamma J=N^{o(1)}.}
\]

In particular, on any fixed-power target-gcd cell `g=N^{gamma+o(1)}` with `gamma>0`, the factor `G` has the same fixed-power exponent `gamma`; only subpower factors separate them.

The exact normalized equation is

\[
Ek+A_0Jun=C,
\qquad
C=\frac{N}{gFH},
\]

and the Route127 actual-modulus gate is

\[
\boxed{
GE>\sqrt{N/q}\,(\log(N/q))^{-B_\partial}.
}
\]

The reduced-residue and squarefree conditions on `E` remain part of the exact selected H4 family.

## 3. Route183 and Route195 interfaces before simplification

Put

\[
L:=\log N,
\qquad
\ell:=\log L.
\]

Route183 leaves only

\[
E>\max\{X,\sqrt YL^{-C_0}\}.
\]

The repaired hostile-certified Route195 theorem adds the side conditions

\[
X,Y\ge L^{2D},
\]

and

\[
E>Z_D:=L^D\exp(\{\ell^2\}),
\]

and proves deletion up to

\[
E\le U:=\sqrt{XY}L^{-D}.
\]

The inherited actual-modulus gate gives an additional lower edge

\[
T_{\rm act}
:=
\frac1G\sqrt{\frac Nq}\,(\log(N/q))^{-B_\partial}.
\]

Since `Y=N/(gq)`, exactly at the scale level

\[
\boxed{
T_{\rm act}
=\sqrt Y\,\frac{\sqrt g}{G}
(\log(N/q))^{-B_\partial}.
}
\]

Therefore the **exact analytic Route195 intersection** for one populated normalized outer state is

\[
\boxed{
I_{480}=
\left(
\max\{X,\sqrt YL^{-C_0},Z_D,T_{\rm act}\},
\sqrt{XY}L^{-D}
\right].
}
\]

The actual deleted set is `I_480` intersected with the exact structural `E` support (squarefree, reduced residue, gcd and Type-II selectors). Route195 does not manufacture an `E` value if that exact support is empty.

## 4. Universal nonemptiness criterion

Ignoring only harmless dyadic constants, `I_480` is nonempty if and only if the Route195 side conditions hold and the upper endpoint exceeds every lower barrier. These are exactly:

\[
\boxed{X,Y\ge L^{2D},}
\]

\[
\boxed{Y>XL^{2D},}
\]

\[
\boxed{X>L^{2(D-C_0)},}
\]

\[
\boxed{XY>L^{4D}\exp(2\ell^2),}
\]

and

\[
\boxed{
\frac{G^2X}{g}
>
L^{2D}(\log(N/q))^{-2B_\partial}.
}
\]

The final inequality is the inherited actual-modulus gate tested against the joint-root upper edge.

`check_g480.py` verifies the exact equivalence of these inequalities with `U>max(lower barriers)` on 50,000 random positive scale states.

Because `X>=L^{2D}`, the third inequality is automatically true for every positive `C_0`; it is retained above only to show the exact algebra.

## 5. Macroscopic-Y simplification forced by target-divisor ancestry

Route182/G432 certify that short-`Y` states are already power-negligible: if `Y<N^delta` for a fixed `delta>0`, then `q=N^{o(1)}` forces a target divisor

\[
g>N^{1-\delta-o(1)},
\]

and the reciprocal `g|N` tail is power-saving.

Hence a genuinely new Route195 contribution only needs to be tested on the complementary **macroscopic-Y** states

\[
Y\ge N^\delta
\]

for some fixed positive `delta` on the cell under consideration.

On those states:

- `X<=mathscr R=N^{o(1)}`;
- `Z_D=exp((log L)^2+O(log L))=N^{o(1)}`;
- therefore
  \[
  \sqrt YL^{-C_0}\gg X,Z_D;
  \]
- `Y>=L^{2D}` is automatic;
- `Y>XL^{2D}` is automatic;
- `XY>L^{4D}e^{2ell^2}` is automatic.

Thus the only genuinely active Route195 theorem-side length condition is

\[
\boxed{X\ge L^{2D}.}
\]

The exact live band simplifies to

\[
\boxed{
\sqrt Y\,
\max\left\{L^{-C_0},
\frac{\sqrt g}{G}(\log(N/q))^{-B_\partial}
\right\}
<E
\le
\sqrt Y\sqrt X\,L^{-D}.
}
\]

This is the central G480 formula.

## 6. Multiplicative width and three gate regimes

Define the effective multiplicative width

\[
\boxed{
W_{480}:=
\frac{\sqrt X\,L^{-D}}
{\max\left\{L^{-C_0},
(\sqrt g/G)(\log(N/q))^{-B_\partial}\right\}}.
}
\]

Then, on macroscopic-Y states with `X>=L^{2D}`:

- continuous scale nonemptiness is exactly `W_480>1`;
- a hostile-safe logarithmic-width deletion requires `W_480>=L^eta` for some fixed `eta>0` (otherwise one is in a transition/dyadic collar);
- superpolylogarithmic `W_480=L^{omega(1)}` gives a genuine subpower-width deletion.

There are three exact gate regimes.

### G1 — actual-modulus gate below the Route183 residual root

If

\[
\frac{\sqrt g}{G}(\log(N/q))^{-B_\partial}
\le L^{-C_0},
\]

then the entire Route183-to-joint-root band is available and

\[
\boxed{
W_{480}=\sqrt X\,L^{C_0-D}.
}
\]

Since `X>=L^{2D}`,

\[
W_{480}\ge L^{C_0}.
\]

So every such state receives at least a genuine logarithmic-width deletion.

### G2 — gate truncates the bottom, but not the whole band

If

\[
L^{-C_0}<
\frac{\sqrt g}{G}(\log(N/q))^{-B_\partial}
<\sqrt X L^{-D},
\]

then Route195 deletes only the top part of the abstract corridor, beginning at `T_act`. Its width is

\[
\boxed{
W_{480}
=
G\sqrt{\frac Xg}
(\log(N/q))^{B_\partial}L^{-D}.
}
\]

This is still a genuine logarithmic/subpower deletion if that factor tends to infinity with the required margin.

### G3 — gate reaches the joint root

If

\[
\boxed{
G\sqrt{\frac Xg}
(\log(N/q))^{B_\partial}L^{-D}\le1,
}
\]

equivalently

\[
\boxed{
\frac{G^2X}{g}
\le L^{2D}(\log(N/q))^{-2B_\partial},
}
\]

then the inherited Type-II gate already lies at or above the Route195 joint-root upper edge. **Route195 gains nothing on that exact normalized state.**

Using `g=Gamma JG`, the gate condition may also be written

\[
\boxed{
\frac{GX}{\Gamma J}
>
L^{2D}(\log(N/q))^{-2B_\partial}
}
\]

for nonemptiness.

Because `X=V/(HJ)`, this is

\[
\boxed{
\frac{GV}{\Gamma HJ^2}
>
L^{2D}(\log(N/q))^{-2B_\partial}.
}
\]

This is the exact target-divisor/outer-variable compatibility that a naked Route195 corridor suppresses.

## 7. Fixed-power target gcd versus subpower target gcd

Since

\[
g/G=\Gamma J=N^{o(1)},
\]

if

\[
g=N^{\gamma+o(1)},\qquad\gamma>0,
\]

then `G=N^{gamma+o(1)}` and

\[
\frac{\sqrt g}{G}=N^{-\gamma/2+o(1)}.
\]

Thus the actual-modulus gate is then a fixed power **below** the Route183 residual-root lower edge. Every Route195-eligible fixed-power-`g` state is automatically in regime G1.

However `X=N^{o(1)}` remains true, so both lower and upper `E` endpoints have the same power exponent

\[
\frac{1-\gamma}{2}.
\]

The gain is still only logarithmic/subpower in multiplicative width; no new fixed-power H4 exponent region appears.

The gate can genuinely pinch Route195 only on the subpower target-gcd layers `g=N^{o(1)}`, where the ratio `sqrt(g)/G` competes on the same log/subpower scale as `sqrt X`.

## 8. Polylogarithmic taxonomy

For a clean calibration write

\[
X=L^{\kappa+o(1)},
\qquad
\frac g{G^2}=L^{\eta+o(1)},
\qquad
\log(N/q)\sim L.
\]

Then

\[
\boxed{
\log_L W_{480}
=
\min\left\{
\frac\kappa2+C_0-D,
\frac\kappa2-\frac\eta2+B_\partial-D
\right\}+o(1).
}
\]

Route195 requires `kappa>=2D`.

Therefore:

1. **full logarithmic band** if
   \[
   \eta\le2(B_\partial-C_0);
   \]
   then the gate is below the Route183 root and the width exponent is `kappa/2+C_0-D>=C_0`;
2. **truncated but genuine logarithmic band** if
   \[
   2(B_\partial-C_0)<\eta
   <\kappa+2(B_\partial-D);
   \]
3. **no Route195 gain** if
   \[
   \eta\ge\kappa+2(B_\partial-D),
   \]
   modulo the usual fixed-margin interpretation of equality lines.

`check_g480.py` checks 60 exact rational versions of this taxonomy.

## 9. Superpolylogarithmic normalized X gives genuine subpower width

If

\[
\frac{\log X}{\log L}\to\infty
\]

and the target-gate ratio `g/G^2` does not consume that growth, then

\[
W_{480}=L^{\omega(1)}=N^{o(1)}.
\]

This is a genuine **subpower-width** deletion.

At the largest possible H4 normalized scale

\[
X\le\mathscr R=\exp(\{\ell^3\}),
\]

the ideal gate-clear width is at most

\[
\sqrt{\mathscr R}\,L^{O(1)}
=\exp\left(\frac12\ell^3+O(\ell)\right),
\]

still `N^{o(1)}`.

Hence Route195 can never produce a fixed positive power of `N` in the actual H4 ancestry.

## 10. Physical V/HJ classification

Because

\[
X\asymp V/(HJ),
\]

Route195's active length condition is exactly

\[
\boxed{HJ\le V L^{-2D}.}
\]

Consequences:

1. **Every physical block `V<L^{2D}` gains nothing.** It cannot satisfy the repaired conductor theorem's `X>=L^{2D}` hypothesis.
2. **Large V is not sufficient.** A heavily compressed state with `HJ>VL^{-2D}` also gains nothing.
3. **Literal short collar after Route159:** here `e=1`, `p>sqrt(mathscr R)`, and `mathscr R/p<V<sqrt(mathscr R)`. Route195 genuinely deletes part of its large-`E` sector precisely on normalized subblocks satisfying `HJ<=VL^{-2D}` and the gate condition above.
4. **Long collar:** the same normalized criterion applies. Route159's separate restrictions on higher prime powers remain inherited; Route195 neither needs nor removes them.
5. The previous Route171 physical threshold `V=exp(C(loglog N)^2)` is not the Route195 threshold. Route195 can penetrate much farther into physically ultra-short `V` states because its true requirement is only the normalized `X>=L^{2D}`; conversely, even a long V state can fail if `HJ` consumes nearly all of V.

Thus the correct state variable for Route195 integration is **normalized occupancy X**, not the raw pivotal length V.

## 11. Occupancy audit

Put

\[
B:=A_0J.
\]

The normalized scales satisfy the exact identity

\[
\boxed{BXY=C.}
\]

Positive `k` gives the actual endpoint

\[
Z_{E,u}=\frac{C-E}{Bu}.
\]

On a macroscopic-Y Route195 state,

\[
E\le\sqrt{XY}L^{-D},
\]

so

\[
\frac EC
\le
\frac1{B\sqrt{XY}L^D}
=N^{-\delta/2+o(1)}
\]

for some fixed `delta>0` on the cell.

Therefore

\[
\boxed{
Z_{E,u}=\frac{C}{Bu}(1+o(1)).
}
\]

The Route195 band does **not** create a new macroscopic occupancy compression: its `E` values are tiny compared with the normalized target `C`. Exact dyadic cells that were already empty remain empty and gain nothing; populated cells retain essentially their ambient `n` length. This is why Route195's maximal/weighted character treatment is compatible with the inherited occupancy endpoint.

## 12. Principal conductor, lift gate, and zero/principal bookkeeping

The repaired small-conductor proof includes `r=1`, i.e. the principal primitive conductor. It is not discarded as a separate mean term. Its lift quotient is controlled by the retained `mu(s)` sum.

On macroscopic-Y H4 states the Route183 lower edge itself satisfies

\[
E>\sqrt YL^{-C_0}=N^{\delta/2-o(1)},
\]

so

\[
E\gg L^D e^{\ell^2}.
\]

Hence the repaired small-conductor lift-length guard is automatically satisfied in every genuinely new H4 state considered here. No principal-conductor exception remains.

No Poisson/spectral zero mode is created by the Route195 character decomposition. The `k=1` complementary slice has `log 1=0`, but that belongs to the separate beyond-joint-root complementary-switch analysis (G443/G479), not to the conductor corridor proved here.

## 13. Outer-family restoration and component-vs-whole scope

Route195 gives an arbitrary-log normalized bound at scale

\[
XY=\frac{N}{gAHJ}.
\]

The exact selected restrictions `X>=L^{2D}`, gate-clear `E` interval, squarefree/reduced support and occupancy cuts may be kept before applying the theorem and then enlarged only inside the theorem's positive large-sieve majorant. No extra `#E`, `#g`, `#H`, or `#J` factor is introduced.

The already hostile-certified Route183 reciprocal Euler/harmonic restoration then sums the outer state family at only fixed logarithmic/poly-loglog cost. Restricting to the G480 eligible subfamily can only decrease that cost.

Thus Route195 is a **whole normalized-H4-state deletion on the exact intersection** described above, not merely a primitive-character component estimate. It is not a whole-H4 closure because normalized ultra-short/gate-pinched/structurally absent states remain.

## 14. Exact checker

`outputs/G480/check_g480.py` performs:

- 50,000 random exact normalization identity checks, including `XY=N/(gAHJ)`, `BXY=C`, and the target-gate ratio;
- 50,000 random exact logarithmic comparisons verifying that `U>max(lower barriers)` is equivalent to the five derived nonemptiness inequalities;
- 60 polylogarithmic taxonomy checks;
- numerical calibration that `log_N mathscr R ->0`.

Output after repairing an initial floating-point overflow by switching to logarithmic comparisons:

```text
normalization identities checked: 50000
universal nonempty equivalences checked: 50000
polylog taxonomy cases checked: 60
log_N R0 samples: 0.0781317, 0.00263694, 6.25053e-05, 1.22081e-06
G480 algebra/exponent checks: PASS
```

The checker is only a finite algebra guardrail. The Route183/195 analytic estimates remain literature/project-dependent inputs.

## 15. Final integration classification

### Genuine logarithmic/subpower Route195 gain

A populated exact H4 state gains a new Route195 deletion when:

1. it is not already in the short-Y target-divisor tail;
2. `X>=L^{2D}`;
3. its structural E-support intersects the exact interval;
4. the actual-modulus gate clears the joint root with a fixed margin:
   \[
   G\sqrt{X/g}(\log(N/q))^{B_\partial}L^{-D}>1
   \]
   (or `>=L^eta` for a robust logarithmic-width band).

The gain is logarithmic if `X` and `g/G^2` are polylogarithmic, and subpower if the effective width is superpolylogarithmic.

### No new Route195 gain

Route195 adds nothing on:

1. normalized ultra-short states `X<L^{2D}`;
2. gate-pinched states with
   \[
   G^2X/g\le L^{2D}(\log(N/q))^{-2B_\partial};
   \]
3. exact structural/occupancy states having no E in the eligible band;
4. short-Y / huge-target-divisor states already power-negligible by the Route182/183 ancestry.

### Global interpretation

The abstract fixed-power statement `0<x<y` is correct for Route195 as a theorem calibration, but **no literal H4 state has x>0**. The correct parent-facing promotion is therefore:

> Route195 supplies a guarded logarithmic/subpower extension from the residual root to the joint root on normalized H4 states with sufficiently long `u`-length and a compatible actual-modulus gate. It supplies no new fixed-power H4 polygon.

Goldbach remains OPEN.

## 16. Final freeze / scope metadata

- Final RESULT SHA-256: `87b4d97ad07ebbc0249f49d132f61de2a5302d6838582d31e5bc066f0534fd69`, read-only.
- Exact G480-owned file set: `check_g480.py`, `RESULT.md`, `TRACE.md`.
- Checker: PASS after 50,000 normalization identities, 50,000 nonemptiness equivalences and 60 polylog taxonomy cases.
- Secret scan: no findings.
- No Lean/lake; no push.
