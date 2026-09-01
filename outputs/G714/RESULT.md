# G714 RESULT — strict-blind audit of the H4 quadratic/common-discriminant factor-switch

Date: 2026-08-31  
Durable child: `goldbach-g714-260831`  
Logical session: `s_dfe43680e6e22e2dd0c9d36b`

## Verdict

\[
\boxed{\textbf{STRICT-BLIND INDEPENDENT PASS OF ROUTE362 + MULTIPLICITY/SELECTOR SHARPENING}}
\]

G714 was run under the required blind fence. Before `PROVISIONAL.md` was frozen read-only, G714 did **not** read `outputs/G708`, Route362, Route367, or derivatives. The blind provisional was frozen at

```text
14cce24a49f2631e8c50ae5da7c69420d6de38de6e940d669015860789b4171b  PROVISIONAL.md
```

Starting only from hostile-certified Route345 and earlier certified ancestry, G714 independently found the same quadratic/common-discriminant factor-switch later seen in G708/Route362.

The exact blind reduction is:

\[
\boxed{
kgX^2+(akghs-c_2)X+ahM=0,
}
\tag{714.1}
\]

with

\[
\boxed{
M=XY'=\frac{En'}{gh},
\qquad
P:=akgh,
}
\]

and square discriminant

\[
\boxed{
(c_2-Ps)^2-4PM=z^2.
}
\tag{714.2}
\]

G714 sharpens the one-count statement by retaining the **signed** discriminant root

\[
\boxed{
z:=kg(X+X')-c_2=kgX-ahY'.}
\tag{714.3}
\]

With signed `z`, the change of variables is exactly one-to-one. If only `z^2` is retained, multiplicity is at most two.

All four primitive endpoints are recovered linearly:

\[
\boxed{
X=\frac{c_2-Ps+z}{2kg},
\qquad
X'=\frac{c_2+Ps+z}{2kg},
}
\tag{714.4}
\]

\[
\boxed{
Y'=\frac{c_2-Ps-z}{2ah},
\qquad
Y=\frac{c_2+Ps-z}{2ah}.
}
\tag{714.5}
\]

Consequently

\[
\boxed{
M=\frac{(c_2-Ps)^2-z^2}{4P},
}
\tag{714.6}
\]

and

\[
\boxed{
M+c_2s=\frac{(c_2+Ps)^2-z^2}{4P}.
}
\tag{714.7}
\]

Complete multiplicativity of Liouville then gives the exact fixed-slope representation

\[
\boxed{
\lambda(M)\lambda(M+c_2s)
=
\prod_{\varepsilon=\pm1}
\lambda(c_2-Ps+\varepsilon z)
\lambda(c_2+Ps+\varepsilon z).
}
\tag{714.8}
\]

The four displayed Liouville factors have slopes `+1/-1` in `z`; the old Route345 product progression modulus `EE'/g=gXX'` no longer appears as a Liouville slope. The cross-pairs satisfy the fixed-target reflections

\[
(c_2-Ps-z)+(c_2+Ps+z)=2c_2,
\]

\[
(c_2-Ps+z)+(c_2+Ps-z)=2c_2.
\]

However, this is **not** a counting gain. The signed switch is a bijection on the exact physical selector domain, so the square condition is not a rare-event deletion. It merely moves the arithmetic complexity into the square-discriminant relation, CRT/integrality selectors, moving shifts `Ps`, and the inherited physical kernel.

Post-freeze comparison with G708/Route362 found agreement on every principal structural point. No contradiction was found. Route362 therefore receives an independent strict-blind structural PASS.

No fixed negative logarithmic saving for the resulting H4 family is proved. H4 remains open. Goldbach remains open.

---

## 1. Exact starting packet

Route345 writes the primitive ordinary-H4 packet after same-side gcd peeling as

\[
E=gX,\qquad E'=gX',\qquad n=hY,\qquad n'=hY',
\]

with

\[
(g,h)=1,
\qquad
r=ghs,
\qquad s\neq0,
\]

and

\[
X'-X=ahs,
\qquad
Y'-Y=-kgs.
\tag{714.9}
\]

The descended target equation is

\[
\boxed{kgX+ahY=c_2,}
\tag{714.10}
\]

and the shifted endpoint satisfies the same target equation. The primitive determinant is

\[
\boxed{XY'-X'Y=-c_2s.}
\tag{714.11}
\]

The exact four-endpoint Möbius sign has already been compressed to

\[
\boxed{
\mu(E)\mu(E')\mu(n)\mu(n')
=
\lambda(M)\lambda(M+c_2s),
\qquad M=XY'.
}
\tag{714.12}
\]

All inherited physical selectors remain active: squarefree support, target sieve, target coprimality, dyadic support, exact one-count data, same-side and retained cross-gcd constraints, and the actual punctured-tau Fourier/localizer/root-number/kappa coefficient.

Nothing below drops or replaces those selectors with an arbitrary bounded weight.

---

## 2. Independent derivation of the quadratic

Using

\[
X'=X+ahs
\]

and

\[
Y'=\frac{M}{X},
\]

the shifted endpoint equation gives

\[
kg(X+ahs)+ah\frac{M}{X}=c_2.
\]

Multiplication by `X` yields

\[
kgX^2+(akghs-c_2)X+ahM=0,
\]

which is (714.1).

Set

\[
P=akgh.
\]

The discriminant is then

\[
\Delta=(c_2-Ps)^2-4PM.
\]

But from the endpoint relations

\[
kgX+ahY'=c_2-Ps,
\]

so

\[
\Delta
=(kgX+ahY')^2-4kgX\,ahY'
=(kgX-ahY')^2.
\]

Thus the physical discriminant is exactly a square.

**Classification:** `proved_lemma`, strict-blind independent derivation.

---

## 3. Signed discriminant and exact inverse

Define

\[
z=kgX-ahY'.
\]

Since

\[
kgX+ahY'=c_2-Ps,
\]

one gets

\[
kgX=\frac{c_2-Ps+z}{2},
\qquad
ahY'=\frac{c_2-Ps-z}{2}.
\]

Using

\[
X'=X+ahs,
\qquad Y=Y'+kgs,
\]

gives the full inverse (714.4)--(714.5).

A symmetric identity is

\[
\boxed{
z=kg(X+X')-c_2=c_2-ah(Y+Y').}
\tag{714.13}
\]

Multiplying the reconstructed endpoint pairs gives (714.6)--(714.7).

### Multiplicity

For one physical tuple, signed `z` is uniquely defined by (714.3). Conversely, fixing `(g,h,s,k,z)` and imposing the exact divisibility, positivity, support and gcd selectors on (714.4)--(714.5) uniquely reconstructs the physical endpoint tuple. Therefore

\[
\boxed{\text{signed-}z\text{ multiplicity}=1.}
\tag{714.14}
\]

If one stores only the square `Delta=z^2`, there are only the two algebraic signs `z` and `-z`, and either may fail the physical selectors. Hence

\[
\boxed{\text{unsigned square-discriminant multiplicity}\le2.}
\tag{714.15}
\]

This is slightly sharper bookkeeping than the candidate Route362 formulation, which only needs the `O(1)` root bound.

**Classification:** `proved_lemma`.

---

## 4. Exact selector pullback

The factor-switch is not legal unless the physical packet is recovered exactly. The signed coordinate must retain at least the following literal conditions.

### Integrality

The four quantities in (714.4)--(714.5) must be integers:

\[
2kg\mid c_2-Ps+z,
\qquad
2kg\mid c_2+Ps+z,
\]

\[
2ah\mid c_2-Ps-z,
\qquad
2ah\mid c_2+Ps-z.
\tag{714.16}
\]

Because `2Ps` is divisible by both `2kg` and `2ah`, one congruence from each pair is formally redundant, but keeping all four makes the inverse transparent.

### Positivity and support

The four reconstructed values `X,X',Y,Y'` must be positive and must put

\[
E=gX,\ E'=gX',\ n=hY,\ n'=hY'
\]

back in the exact inherited dyadic/smooth physical ranges.

### Arithmetic selectors

Retain exactly:

- squarefree support of the four physical endpoints;
- `(E,E')=g`, `(n,n')=h` and the inherited reduced coprimalities;
- every maintained cross-gcd restriction from Route345;
- target-coprimality and target-sieve masks;
- the one-count selector;
- every inherited kappa/root-number condition.

### Kernel

The original Fourier/localizer coefficient is pulled back by substituting (714.4)--(714.5). It is not replaced by a generic sequence.

With these selectors, the change of variables is exact.

---

## 5. Fixed-slope Liouville factorization

Put

\[
C_-=c_2-Ps,
\qquad C_+=c_2+Ps.
\]

Then

\[
C_-+z=2kgX,
\qquad C_--z=2ahY',
\]

\[
C_++z=2kgX',
\qquad C_+-z=2ahY.
\tag{714.17}
\]

Therefore

\[
\prod_{\varepsilon=\pm1}
\lambda(C_-+\varepsilon z)
\lambda(C_++\varepsilon z)
\]

is the product of the Liouville values of

\[
2kgX,\ 2ahY',\ 2kgX',\ 2ahY.
\]

The constant factors `2kg` and `2ah` each occur twice, so their Liouville signs square to `+1`. This proves (714.8).

Two pairings are visible.

### Moving-shift pairing

\[
(C_--z,\ C_+-z),
\qquad
(C_-+z,\ C_++z)
\]

both have difference

\[
\boxed{2Ps.}
\tag{714.18}
\]

### Fixed-target reflection pairing

\[
(C_--z)+(C_++z)=2c_2,
\]

\[
(C_-+z)+(C_+-z)=2c_2.
\tag{714.19}
\]

Thus the common-discriminant packet may be viewed either as two linked moving-shift pairs or as two linked reflections about the fixed adversarial target `2c_2`.

**Classification:** `proved_lemma`.

---

## 6. Root-lattice geometry

There are two useful exact directions.

### Fixed `(g,h,k,s,c_2)` primitive fibre

Keeping `k,s` fixed and moving one primitive step

\[
X\mapsto X+ah,
\qquad
Y\mapsto Y-kg
\]

preserves the target equation and moves the signed root by

\[
\boxed{z\mapsto z+2P.}
\tag{714.20}
\]

This is the root-lattice statement emphasized in G708.

### Route345 same-side `h` layer

If instead `X,X'` are fixed and one uses Route345's physical `k` coordinate

\[
k=k_0+ah\ell,
\]

then

\[
\boxed{
z_{\ell+1}-z_\ell=agh(X+X').}
\tag{714.21}
\]

Both identities are exact and correspond to different summation orders.

The important point is that the old product modulus

\[
gXX'=EE'/g
\]

is absent from the four displayed Liouville slopes in (714.8). Arithmetic sparsity survives instead through the root lattice and selector system.

---

## 7. Why this gives no counting gain

The signed map

\[
(E,E',n,n')
\longleftrightarrow
(g,h,s,k,z)
\]

with the exact inverse selectors is a bijection on the physical packet.

Consequently the condition

\[
(c_2-Ps)^2-4PM=\square
\]

cannot be treated as a new rare-event saving on that packet: every original physical tuple was built so that the discriminant is square.

Therefore:

1. trivial counting after the switch reproduces the original state count;
2. there is no legitimate `sqrt-density` or divisor-density saving from the square condition alone;
3. dropping the exact endpoint selectors creates a larger ambient problem and cannot be used to claim a saving relative to the H4 natural scale without a new analytic estimate.

The coordinate is thus

\[
\boxed{\textbf{theorem-facing, not counting-facing.}}
\tag{714.22}
\]

This independently agrees with Route362's central caution.

---

## 8. Post-freeze comparison with G708 / Route362 / Route367

Only after the blind provisional had been frozen were the forbidden comparison sources opened.

Hashes:

```text
d76b1e6d9966d6664f689048d2e0ff0d8448c9305d2b0b7df06528b2c2419994  outputs/G708/RESULT.md
c1c87b4dc72786440e3db5f558420db233a733dc6aa95517c09864151ac69342  Route362
479aeeefd0d4617cfa02cd473ade18264f1d3dcfed48ac42046ae72efcfce0ba  Route367
```

Comparison result:

- G708 independently derives exactly (714.1)--(714.2).
- Its root `kgX-ahY'` is algebraically identical to G714's signed coordinate (714.3).
- G708 independently obtains the same four common-discriminant Liouville factors and the same fixed-target reflection pairing.
- G708 explicitly identifies the fixed-fibre root step `2P`, agreeing with (714.20).
- Route362 states that the switch has at most two roots, does not reduce state count, and is theorem-facing only. G714 independently confirms all three points.
- Route367 lists Route362/G708 as the strongest new ordinary-H4 coordinate and marks independent audit as needed. G714 supplies that audit.

No contradiction was found.

### G714 sharpening

G714's main incremental sharpening is exact one-count bookkeeping:

- use **signed** `z`, not merely `z^2`;
- then multiplicity is exactly one;
- equations (714.4)--(714.5) give a complete selector pullback, so no hidden divisor restoration remains.

This does not improve the analytic bound, but it makes the candidate coordinate cleaner for later theorem attachment.

---

## 9. Exact theorem target after certification

Let `Omega_disc(d,e)` denote the exact hostile-certified H4 physical family after all inherited deletions and with the signed-discriminant selector imposed via (714.4)--(714.5).

A sufficient successor theorem would prove, for some fixed `delta>0`,

\[
\boxed{
\sum_{\Omega_{\rm disc}(d,e)}
\prod_{\varepsilon=\pm1}
\lambda(c_2-Ps+\varepsilon z)
\lambda(c_2+Ps+\varepsilon z)
W_{\rm phys}(g,h,s,k,z)
\ll
\frac{Y^2}{d^2eK}(\log N)^{-\delta}.
}
\tag{714.23}
\]

Equivalent formulations may retain the primitive two-Liouville pair

\[
\lambda(M)\lambda(M+c_2s)
\]

and use the square-discriminant selector (714.2).

The theorem is allowed to exploit cancellation over the complete physical determinant family. A pointwise result for every individual sparse progression is unnecessary.

No such analytic estimate is proved here.

---

## 10. Exact diagnostic

`outputs/G714/check_g714.py` checks the independent algebra on thousands of small populated configurations.

Current output:

```text
PASS G714 quadratic discriminant / signed inverse: 6730 populated cases
PASS exact four unit-slope Liouville factorization
PASS unsigned square coordinate multiplicity <= 2; signed coordinate multiplicity = 1
```

It additionally checks the fixed-fibre root step `z -> z+2P` when the neighboring point remains positive.

The finite computation is diagnostic only. The displayed identities have direct proofs above.

Current checker SHA-256:

```text
44ed747a5251702400607cb124b28ccafbd6813ac7dc804c9048eb61a74b7ce2  check_g714.py
```

---

## 11. Claim classification

| Claim | G714 status |
|---|---|
| Route345 primitive two-Liouville packet | **hostile-certified input** |
| quadratic equation (714.1) | **proved_lemma / strict-blind replay** |
| square discriminant (714.2) | **proved_lemma / strict-blind replay** |
| signed-root identity (714.3) | **proved_lemma** |
| full endpoint inverse (714.4)--(714.5) | **proved_lemma / sharpening** |
| signed multiplicity exactly 1 | **proved_lemma / sharpening** |
| unsigned multiplicity at most 2 | **proved_lemma / independent PASS of Route362** |
| four fixed-slope Liouville factors (714.8) | **proved_lemma / strict-blind replay** |
| fixed-target reflection pairing | **proved_lemma** |
| fixed-fibre root step `2P` | **proved_lemma** |
| discriminant condition gives a counting saving | **NO / exact bijective no-go** |
| Route362 structural candidate | **STRICT-BLIND INDEPENDENT PASS** |
| fixed-log H4 cancellation after switch | **OPEN** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 12. Provenance

Blind inputs:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
430ec4fd659457980fc60de9e01b205d733e2e38f16da66e8961871e4cdcdb19  tasks/G714.md
49c2f29c4a63a59a6e6c536c019226a400730e0078c98f7e3a7eac686cda04ef  Route345
32e90abbd4508c430e4cb5ca6de556ed30f26d4e4e7fc44362c8bc4b5549e3ae  Route331
b8e386ca3ad1c1644e97aa4ce9c7d4a1ef0b451792cbee59b96f83b38b271963  G685 RESULT
2403bf398d40d3713ae31e738cc6ab6f55ab36795d1a603735b65c7c58c44a4d  G681 RESULT
14cce24a49f2631e8c50ae5da7c69420d6de38de6e940d669015860789b4171b  PROVISIONAL.md at blind freeze
```

Post-freeze comparison:

```text
d76b1e6d9966d6664f689048d2e0ff0d8448c9305d2b0b7df06528b2c2419994  G708 RESULT
c1c87b4dc72786440e3db5f558420db233a733dc6aa95517c09864151ac69342  Route362
479aeeefd0d4617cfa02cd473ade18264f1d3dcfed48ac42046ae72efcfce0ba  Route367
```

No external theorem is used positively in the G714 proof, so no new literature theorem is promoted. No Lean/lake was run. No push was performed. All writes are under `outputs/G714`.

## Bottom line

G714 supplies the missing independent hostile check of Route362.

The macroscopic Route345 progression is exactly equivalent to a common square-discriminant packet:

\[
\boxed{
(c_2-akghs)^2-4akghM=z^2,
}
\]

with exact signed one-count reconstruction of every primitive endpoint and the physical sign

\[
\boxed{
\prod_{\varepsilon=\pm1}
\lambda(c_2-akghs+\varepsilon z)
\lambda(c_2+akghs+\varepsilon z).
}
\]

The factor-switch is real and useful, but it is a **coordinate breakthrough only**. It does not reduce the physical state count and does not yet supply the needed logarithmic cancellation.

\[
\boxed{\textbf{H4 remains OPEN. Goldbach remains OPEN.}}
\]
