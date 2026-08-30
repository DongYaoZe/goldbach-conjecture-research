# G433 RESULT — H4 residual-n end-to-end integrator

Date: 2026-08-30
Durable child: `goldbach-g433-260830`
Logical session: `s_699c7023d01e1b5ee9d6555d`

## Verdict

**INTEGRATION PASS WITH CONDITIONAL FRONTIER. Goldbach remains OPEN.**

G433 builds a disjoint final H4 map from the hostile-certified Route159/171 infrastructure, G421, and only the frozen candidate conclusions actually available from G420/G422. At the final freeze gate, the blind hostile duplicates G431/G432 were still active and had not produced frozen hostile verdicts. Therefore:

- Route159 and Route171 are promoted unconditionally;
- G421 is used as an accepted physical-completion obstruction/reduction;
- G420 and G422 remain **conditional candidate deletions**, not certified parent facts;
- no conclusion from unfinished G431/G432 is imported.

The central bookkeeping result is that there are two legitimate but non-combinable orientations:

1. an exact **reduced-`E` map** in normalized variables `e,V,E,X,Y,g`;
2. the **physical `e=1` ultra-short complete packet** of G421.

The second is a transversal alternative representation, not an extra disjoint `E`-cell. Because `E` depends on `(d,m)`, one must not intersect the G421 physical packet with a moving `E`-sector and then complete that sector into `Lambda` unless a separate stability identity is proved.

---

## 1. Exact coordinate dictionary

Put
\[
L:=\log N,
\qquad
R:=\exp((\log\log(3N))^3).
\]

In the Route127 pivotal representation write
\[
q=p^e v h,
\qquad
A:=p^e h,
\qquad
v\asymp V.
\]
For a nonzero Möbius tuple write
\[
g=(d,m),
\qquad d=gD,
\qquad m=gn.
\]
Use the hostile-certified Route171 normalization:
\[
F=(D,A),
\qquad D=FD_1,
\qquad A=FA_0,
\]
\[
H=\gcd\!\left(D_1,\frac{N}{gF}\right),
\qquad D_1=HE,
\qquad v=Hw,
\]
and after the second gcd normalization write
\[
w=Ju.
\]
There is a forced gcd factor `G` such that
\[
\boxed{\frac d{(d,q)}=GE.}
\tag{1.1}
\]
The exact normalized additive equation is of the form
\[
\boxed{Ek+A_0nJu=C,}
\tag{1.2}
\]
with the structural sign preserved.

On a dyadic `v\asymp V` block the two theorem-facing free lengths are
\[
\boxed{X\asymp\frac{V}{HJ},}
\tag{1.3}
\]
for the normalized `u` variable, and
\[
\boxed{Y\asymp\frac{N}{gAV},}
\tag{1.4}
\]
for the residual Möbius variable `n`. Hence
\[
\boxed{XY\asymp\frac{N}{gAHJ}.}
\tag{1.5}
\]

The exact residual-`n` block may be kept schematically as
\[
\sum_{\mathcal O}(\log p)\mu(F)\mu(J)
\sum_{u\asymp X}\mu(u)
\sum_{E\in\mathscr E_u}\mu(E)
\sum_{\substack{n\in I_{E,u}\\
n\equiv b_{E,u}\pmod E\\
(n,gFH)=1}}
\mu(n)W_{E,u}(n),
\tag{1.6}
\]
where `\mathscr E_u` retains the exact gcd identities, the physical slope condition, the Route127 Type-II gate, and all other legal `E` restrictions. This is the object that must remain intact when an `E`-average theorem is invoked.

---

## 2. Disjoint H4 map

Fix a final saving exponent `S>0`, a fixed local-modulus exponent `K>0`, and a fixed `delta>0`. Define
\[
V_{\rm loc}(S,K)
:=\exp(C_{S,K}(\log\log N)^2)
\]
from Route171.

The following hierarchical partition is disjoint by construction: every later cell is understood after removing all earlier cells.

### H4-A — higher pivotal prime-power body

\[
\boxed{e\ge2,\qquad V\le R^{1-\delta}.}
\]

**Status: CERTIFIED DEAD.** Route159 gives
\[
O_{A,\delta}(N\log^{-A}N)
\]
for every fixed `A`.

In particular the literal short collar `V<\sqrt R` contains no `e\ge2` survivor. Thus there
\[
\boxed{e=1,\qquad p>\sqrt R,\qquad R/p<v<\sqrt R.}
\tag{2.1}
\]

For arbitrary fixed `delta`, any remaining higher-`e` contribution is confined to the top transition `V>R^{1-\delta}` and is then classified by the same `E` map below.

### H4-B — local reduced-complementary-modulus collar

After H4-A, take
\[
\boxed{
V\ge V_{\rm loc}(S,K),
\qquad
E\le(\log V)^K.
}
\]

**Status: CERTIFIED DEAD.** Hostile-certified Route171 gives
\[
O_{S,K}(N\log^{-S}N)
\]
pointwise for fixed adversarial `N` in every gcd layer.

The theorem-facing modulus here is the reduced `E`, not the raw `D` outside the coprime sector.

### H4-C — populated reduced-`E` sector

After H4-A/B, take
\[
\boxed{E\le X.}
\]

**Status at G433 freeze: CONDITIONAL G420 CANDIDATE.**

G420's frozen candidate states that keeping the whole selected `E` family and switching to the long residual sign `\mu(n)` gives
\[
O_S(NL^{-S})
\]
for all populated states `E\le X`. The candidate uses all-residue maximal Möbius Bombieri--Vinogradov at ambient scale `Y` and the product ledger (1.5).

G420 RESULT SHA-256:

`b209e3af2cd77df041e8bc0bd1e3ecaa38cc98795b4d6f45b473263d4773e6d6`.

This deletion is **not promoted** by G433 because G431 had not returned a frozen hostile verdict.

### H4-D — compressed but residual-square-root accessible

After H4-A/B/C, take
\[
\boxed{
X<E\le Y^{1/2}L^{-C_S}.
}
\tag{2.2}
\]

**Status at G433 freeze: CONDITIONAL G422 CANDIDATE.**

Here the normalized `u` progression is empty or singleton because `E>X`, but fixing `u` still leaves the other Möbius variable `n` in a reduced class modulo `E` of ambient length `Y`. G422's frozen candidate deletes (2.2) using the residual-`n` orientation and joint radical/reciprocal family accounting.

Frozen G422 RESULT SHA-256:

`5f55cf760bb94b13227981d975e10f238ffdd8d78652b8ecec9ac6a289358c11`.

This deletion is **not promoted** by G433 because G432 had not returned a frozen hostile verdict.

### H4-E — genuinely beyond the residual square-root scale

If H4-C and H4-D are eventually hostile-certified, the first genuinely sparse survivor is
\[
\boxed{
E>\max\left\{
X,
Y^{1/2}L^{-C_S}
\right\}.
}
\tag{2.3}
\]

This is the sector sparse in both available one-dimensional Möbius orientations:

- `E>X`: the old `u` progression has no useful length;
- `E>Y^{1/2}L^{-C_S}`: ordinary residual-`n` Möbius BV is past its square-root level.

A generic positive Cauchy/large-sieve step would destroy the signed two-Möbius structure. An `E`-selected divisor completion is also illegal unless selection stability is proved.

**Status: OPEN.**

Without hostile promotion of G420/G422, H4-C and H4-D themselves remain live candidate-deletion cells, so (2.3) is only the **conditional sharpened frontier**.

---

## 3. Physical `e=1` ultra-short complete packet

Fix `epsilon>0` and put
\[
V_U:=\exp((\log\log N)^{2+\epsilon}),
\qquad V_U<\sqrt R
\]
for large `N`.

G421 treats the raw physical sector
\[
\boxed{
U:=\{e=1,\ p>\sqrt R,\ R/p<v<V_U\}.
}
\tag{3.1}
\]
This selection depends only on raw pivotal variables, so completing the entire `(d,k)` convolution is legal. After exact grouping by physical `q`, G421 obtains
\[
\sum_q\omega_U(q)
\sum_{m<N/q}\mu(m)\Lambda(N-qm).
\tag{3.2}
\]

G421 proves the following real deletions inside the **whole completed packet**:

- high-`q` completion tail: arbitrary-log negligible;
- Route127 Type-I part: arbitrary-log negligible;
- all completed slopes `(q,N)>1`: arbitrary-log negligible;
- proper prime powers: `N^{1/2+o(1)}`.

It then proves the exact rank-one collapse
\[
\omega_U*\mu=a_U*(h_R*\mu),
\qquad
h_R*\mu=\mu\,1_{P^->R},
\]
so the remaining coprime genuine-prime packet is equivalently
\[
\boxed{
-\sum_{y<N}\mu(y)\Lambda(N-y)W_U(y),
}
\tag{3.3}
\]
with an explicit unique-pivot boundary selector `W_U`.

Thus the apparent signed `q` family contains no second independent averaging direction after exact divisor completion. The weakest G421 theorem interface is
\[
\boxed{
\sum_{\substack{q\le Q_\partial\\(q,N)=1}}
\omega_U(q)
\sum_{m<N/q}\mu(m)\Lambda(N-qm)=o(N),
}
\tag{3.4}
\]
or equivalently (3.3) `=o(N)`.

G421 RESULT SHA-256:

`3aa64c6631da4f4ada4e954716dab1186dfc5efdecf841949e9915a9524658c1`.

### Critical non-splicing guardrail

The physical sector `U` is **not an additional disjoint cell** to add to H4-A--E. It cuts across the `E` map.

The reason is structural: `E` depends on `(d,m)`. Therefore an intersection such as
\[
U\cap\{E\le X\}
\]
or
\[
U\cap\{E>Y^{1/2}L^{-C}\}
\]
is a `d,m`-dependent selected packet. G421's completion identity applies to the whole physical `U` packet, not automatically to such moving `E` slices.

Hence one must choose one of two honest accounting conventions:

1. **E-oriented accounting:** use H4-A--E as the disjoint map and cite G421 only as a transversal no-go/alternative theorem interface;
2. **physical-U accounting:** carve the whole raw `U` sector first, use G421 on it, and apply the `E` map only to its complement.

The second convention is disjoint but deliberately forfeits any `E`-dependent deletion inside `U` unless an additional stability lemma is proved.

This is exactly why G433 does **not** complete a `d,m`-dependent `E` sector into `Lambda`.

---

## 4. Old-route subsumption

### Route144 is fully subsumed

Route144 assumes `d|m`. Then
\[
g=(d,m)=d,
\qquad
D=d/g=1.
\]
Therefore in the first Route171 normalization
\[
F=H=E=1.
\]
Route144 also has
\[
V\ge\sqrt R
=\exp\!\left(\tfrac12(\log\log N)^3+o(1)\right),
\]
which eventually dominates every Route171 threshold
\[
\exp(C(\log\log N)^2).
\]
Hence Route144 is contained in Route171's `E=1` local collar.

\[
\boxed{\text{Route144 is provenance only; it is not a separate live H4 atom.}}
\]

### Route163 is fully subsumed

In the coprime sector `(d,q)=1`, the Route171 reduced complementary modulus specializes to the raw complementary modulus: solvability gives the extra gcd reduction trivial, so
\[
E=D.
\]
Thus Route163's small-`D` collar is precisely a specialization of Route171.

\[
\boxed{\text{Route163 is fully subsumed by Route171.}}
\]

### Route171 is not honestly obsolete

At G433 freeze, Route171 remains the certified all-gcd local-`E` theorem.

Even conditional promotion of G420/G422 should not be described as making Route171 globally obsolete without an explicit all-short-`Y` coverage statement. The candidate union certainly sharpens the macroscopic residual map, but G433 retains Route171 as the unconditional local-modulus fallback.

---

## 5. Smallest honest new theorem

There are two statuses to distinguish.

### 5.1 Unconditional theorem target at G433 freeze

Only Route159/171 and G421 are currently accepted in this integration. To use **all valid deletions without an illegal splice**, carve the whole physical `U` packet first. The certified survivor is then the sum of:

1. G421's live coprime genuine-prime ultra packet `\mathcal U_{\rm live}(N)`;
2. the exact Route171-normalized signed H4 remainder outside `U`, after H4-A/B are removed.

The weakest honest scalar theorem is therefore
\[
\boxed{
\mathcal H_{4,\rm cert}^{\rm rem}(N)
:=
\mathcal U_{\rm live}(N)
+
\mathcal E_{\rm norm,outside\,U}^{\rm rem}(N)
=o(N).
}
\tag{5.1}
\]

This is one fixed-target signed aggregate theorem. It does **not** demand pointwise cancellation in `E`, `q`, or any individual pivotal representation, and it does not complete a moving `E` sector into `Lambda`.

### 5.2 Conditional sharpened theorem after both hostile duplicates pass

If G431 certifies G420 and G432 certifies G422, then the E-oriented map can remove all populated and residual-square-root-accessible cells. The natural first new theorem becomes the single exact signed normalized aggregate (1.6) restricted to
\[
\boxed{
E>\max\left\{X,Y^{1/2}L^{-C_S}\right\}.
}
\tag{5.2}
\]

A sufficient theorem is
\[
\boxed{
\mathcal H_{4,\rm bsr}(N)=o(N)
}
\tag{5.3}
\]
for this one complete exact fixed-`N` family, retaining all outer `p,e,h,g,F,H,J,u,E` signs and restrictions.

This is weaker and more honest than:

- pointwise bounds for every `E`;
- pointwise prime--Möbius Chowla for every `q`;
- a positive BDH/Cauchy estimate after discarding signs;
- completing a selected `E` divisor range to `Lambda`.

The first genuinely new analytic object generated by dispersion beyond (5.2) is a signed two-Möbius product-congruence correlation, not another ordinary one-dimensional progression theorem.

---

## 6. Final classification

- Route159 higher-`e` body `e>=2, V<=R^(1-delta)`: **hostile-certified deleted**.
- Route171 `V>=exp(C(loglog N)^2), E<=(log V)^K`: **hostile-certified deleted**.
- Route144: **fully subsumed by Route171**.
- Route163: **fully subsumed by Route171**.
- G421 physical ultra-short packet: **exact positive reductions + exact rank-one no-go; residual aggregate open**.
- G420 `E<=X`: **frozen candidate only; not promoted at G433 freeze**.
- G422 `X<E<=sqrt(Y)L^-C`: **frozen candidate only; not promoted at G433 freeze**.
- G431/G432: **still active / no frozen hostile verdict available at G433 freeze**.
- `E>max{X,sqrt(Y)L^-C}`: **conditional first genuinely beyond-square-root H4 frontier**.
- completing a `d,m`-dependent `E` sector into `Lambda`: **forbidden absent a new stability proof**.
- Goldbach conjecture: **OPEN**.
