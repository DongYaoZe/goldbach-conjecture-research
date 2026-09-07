# G1009 RESULT — common integer discriminant extraction across repaired I30 cells

Date: 2026-09-01
Durable child: `goldbach-g1009-260901`
Logical session: `s_380446462bfe25568496d2b0`

## Verdict

\[
\boxed{
\begin{array}{l}
\textbf{PARTIAL PASS / SHARP OBSTRUCTION.}\\[2mm]
\text{The repaired orbit has a canonical discriminant residue class }\Delta_z\in\mathbf Z/C_z\mathbf Z,\\
\text{but the frozen physical I30 ancestry does not furnish a canonical small ordinary-integer lift across moving cells.}\\
\text{A favorable equal-slope CRT corridor does admit the exact lift }D=4(M_1+M_2)^2,\\
\text{yet every fixed-}D\text{ block on that corridor has only }O(P)\text{ distinct conductors,}\\
\text{which is exactly G951-critical and yields no fixed conductor-transverse power.}
\end{array}}
\]

The main new point is that there are **two separate requirements** hidden in the phrase “common integer discriminant”:

1. **compatibility:** the cellwise congruences must glue to one ordinary integer;
2. **smallness:** the glued integer must remain small enough that G951's polynomial length
   \[
   N_D\ge \max_h|h^2-D|
   \]
   stays near the hostile top scale `P^2`.

The first requirement is an exact generalized-CRT condition. The second is a genuinely arithmetic source-level condition and cannot be obtained from residue classes alone.

For a general repaired clean `O x O` cell `z`, frozen G886 gives only

\[
\boxed{
\Delta_z\equiv 4A_zB_z\pmod{C_z},
}
\tag{0.1}
\]

with `C_z` the actual material conductor after coherent cusp recombination and width cancellation. Since a classical Kloosterman orbit depends on `A_z,B_z` only modulo `C_z`, the source-independent invariant is precisely

\[
\boxed{\delta_z=[4A_zB_z]_{C_z}\in\mathbf Z/C_z\mathbf Z,}
\tag{0.2}
\]

not a distinguished ordinary integer `4A_zB_z in Z`.

For a finite family `Z` of cells, a common integer `D` exists iff

\[
\boxed{
\delta_z\equiv\delta_w
\pmod{(C_z,C_w)}
\qquad(z,w\in Z).
}
\tag{0.3}
\]

When (0.3) holds, all common lifts form exactly one residue class modulo

\[
L_Z:=\operatorname{lcm}_{z\in Z}C_z.
\tag{0.4}
\]

Thus the canonical object produced by congruence data alone is a **CRT class** in `Z/L_Z Z` (or, over a compatible directed system, a profinite integer), not a canonical ordinary integer of controlled size. Choosing the least residue is not stable under enlargement of the block and is analytically dangerous.

This danger is quantitative. Suppose top conductors satisfy

\[
C_z\le M=P^{2+o(1)},
\qquad |h|\ll H=P^{1+o(1)},
\tag{0.5}
\]

and a common integer lift has

\[
|D|=P^{\rho+o(1)}.
\tag{0.6}
\]

Write `E_D` for the effective moving-conductor support of that fixed-`D` block, including G951's square-kernel multiplicity penalty:

\[
E_D:=\frac{W_D}{\Omega_D\mu_D}
\tag{0.7}
\]

in the one-`D` specialization of frozen G951. Then G951-A gives, relative to pointwise Cauchy,

\[
\boxed{
G_D
\ll
P^{o(1)}
\frac{P^{\max(2,\rho)-1}}{E_D}.
}
\tag{0.8}
\]

Consequently a desired conductor-transverse gain `P^{-2\eta}=C^{-\eta}` requires

\[
\boxed{
E_D\ge
P^{\max(2,\rho)-1+2\eta-o(1)}.
}
\tag{0.9}
\]

For a genuinely small top-scale lift `|D|\le P^{2+o(1)}`, this recovers G951's threshold

\[
E_D\ge P^{1+2\eta-o(1)}.
\tag{0.10}
\]

But if two coprime top conductors are glued only by CRT, their joint modulus is

\[
L=C_1C_2=P^{4+o(1)}.
\tag{0.11}
\]

Congruence data alone permit the least absolute common representative to be `\asymp L`, so `\rho=4` can occur. Then (0.9) requires

\[
E_D\ge P^{3+2\eta-o(1)}.
\tag{0.12}
\]

This is impossible because all conductors in G951 satisfy `C\le P^{2+o(1)}`, hence even the total number of available conductor values is at most `P^{2+o(1)}`. Therefore:

\[
\boxed{
\textbf{an arbitrary CRT lift of }4AB\bmod C\textbf{ is not a legal substitute for the small common integer }D\textbf{ required by G951.}
}
\tag{0.13}
\]

There is nevertheless one exact favorable corridor. G886's clean equal-slope CRT diagnostic takes coprime positive moduli `M_1,M_2` and combines

\[
S(k,k;M_1)S(k,k;M_2)
=
S(Uk,Uk;M_1M_2),
\tag{0.14}
\]

where

\[
U\equiv M_2\pmod{M_1},
\qquad
U\equiv M_1\pmod{M_2}.
\tag{0.15}
\]

But `M_1+M_2` satisfies both congruences. Therefore

\[
\boxed{U\equiv M_1+M_2\pmod{M_1M_2}.}
\tag{0.16}
\]

For balanced positive `M_i>2`, `M_1+M_2<M_1M_2`, so the least positive lift is literally

\[
\boxed{U=M_1+M_2.}
\tag{0.17}
\]

The G886 discriminant `4U^2` therefore has the exact ordinary-integer lift

\[
\boxed{
D=4(M_1+M_2)^2.
}
\tag{0.18}
\]

This lift is of the correct size: for `M_i\asymp P`,

\[
D\asymp P^2.
\tag{0.19}
\]

Its fibers can be quantified exactly. Set

\[
S=M_1+M_2,
\qquad C=M_1M_2.
\tag{0.20}
\]

Given `(C,D)`, positivity determines

\[
S=\frac{\sqrt D}{2},
\tag{0.21}
\]

and `M_1,M_2` are the two roots of

\[
X^2-SX+C=0.
\tag{0.22}
\]

Hence

\[
\boxed{
(M_1,M_2)\longmapsto
\bigl(M_1M_2,\ 4(M_1+M_2)^2\bigr)
\text{ has ordered fiber size at most }2.
}
\tag{0.23}
\]

However, the fixed-`D` conductor dimension is too small. Fixing `D` fixes `S=M_1+M_2`. If `M_i\asymp P`, then `M_1` ranges over only `O(P)` integers and

\[
C=M_1(S-M_1)
\tag{0.24}
\]

is two-to-one under `M_1\leftrightarrow M_2`. Thus

\[
\boxed{
\#\{C:\ D=4(M_1+M_2)^2\text{ fixed},\ M_i\asymp P\}
\ll P.
}
\tag{0.25}
\]

Even granting perfectly flat weights and the optimistic best case `\mu_D=1`, one has

\[
E_D\le P^{1+o(1)}.
\tag{0.26}
\]

Comparing (0.26) with (0.10), every fixed `\eta>0` is missed by the factor `P^{2\eta}`. Therefore the equal-slope common-integer lift, although exact and top-scale-small, is **dimensionally critical**:

\[
\boxed{
\textbf{it gives no fixed }C^{-\eta}\textbf{ gain through G951.}
}
\tag{0.27}
\]

This conclusion does not rely on prime density, a square-kernel estimate, or weight irregularity: it already holds in the unrealistically favorable case where every one of the `O(P)` candidate conductors survives with equal mass and `\mu_D=1`.

There is a second, more basic attachment limitation. The equal-slope corridor (0.14) is an exact algebraic/finite-diagnostic corridor in G886, but the frozen G792/G886 ancestry does **not** prove that it is a positive-mass actual I30 physical subfamily. G792 leaves the one-side test operators `f_r^\pm` abstract, and G886 explicitly refuses to manufacture a universal physical formula for `(A,B,C)` on every `O x O` convolution descendant. Thus G1009 may promote (0.16)--(0.27) as exact mathematics about that clean corridor, but not as a physical I30 attachment theorem.

The repaired label fibers also do not supply missing support:

- `r,r'` are exact fiber directions of `(C,\delta)` on a fixed orbital cell and occur only in the Gauss/product-character coefficient;
- a fixed cusp numerator is a restricted affine root selector, so cusp labels must be recombined coherently before a full quadratic character is present;
- the generalized cusp width cancels from the material-frequency denominator, so width labels cannot be counted as extra moving conductors;
- only genuine motion of the physical `d` / orbital / material-conductor data can enlarge G951's conductor support, and the frozen repaired map does not presently quantify a fixed-small-`D` family there.

Frozen G951 already shows that even the explicit external physical split selector

\[
(a,b)\mapsto\bigl(ab,(a-b)^2\bigr)
\tag{0.28}
\]

has excellent bounded fibers but only `P^{1+o(1)}` conductors for fixed signed `d`; moreover its discriminant `(a-b)^2` is not certified to equal the orbital discriminant `4AB`. G1009's equal-slope calculation shows the same critical one-dimensional phenomenon inside the most favorable explicit orbital CRT model.

Finally, G950 cannot be used to remove the remaining `h`-weight attachment gate in this child: at the G1009 dependency gate its `RESULT.md` is still writable and no `RESULT.sha256` exists. Its claimed low-rank physical `h`-family is therefore recorded only as unfinished sibling evidence. This does not affect the negative dimension conclusion (0.27), which was proved under the stronger ideal assumption of perfectly coherent weights.

Accordingly the sharp successor is not “choose a CRT representative.” It is the following source-level theorem.

### Minimal successor theorem: small-lift physical block extraction

Decompose the actual clean repaired top I30 `O x O` packet into `P^{o(1)}` admissible blocks `\mathcal Z_D` such that, for every state `z\in\mathcal Z_D`:

1. **source-level integer lift**
   \[
   D\equiv4A_zB_z\pmod{C_z}
   \tag{0.29}
   \]
   with `D` defined from physical/orbital data before arbitrary choice of residue representatives;
2. **smallness**: for some `\kappa\ge0`,
   \[
   |D|\le P^{2+\kappa+o(1)};
   \tag{0.30}
   \]
3. **clean material conductor**: `C_z` is the actual odd-squarefree material conductor after coherent cusp recombination and width cancellation;
4. **weight coherence**: the physical `h`-vectors meet G951's common-vector hypothesis or a separately frozen low-rank extension;
5. **effective conductor support**:
   \[
   \boxed{
   E_D\ge P^{1+\kappa+2\eta+\varepsilon}
   }
   \tag{0.31}
   \]
   for some fixed `\varepsilon>0` and desired `\eta>0`.

Then G951-A gives a conductor-transverse factor `P^{-2\eta-\varepsilon+o(1)}` on that block. For the optimal `\kappa=0`, the threshold is `P^{1+2\eta+\varepsilon}`. The equal-slope corridor proves that a small lift can exist, but it also proves that one ordinary one-dimensional modulus pair with fixed sum supplies only the critical `P` support; a successful successor must expose an additional genuine physical/orbital dimension that keeps the same small integer `D`, or else leave the fixed-`D` G951 mechanism and use the joint moving-`(C,D)` theorems delegated to the later I30 children.

Thus G1009's final classification is

\[
\boxed{
\begin{array}{l}
\text{canonical cellwise invariant }[4AB]_C: \textbf{PROVED / frozen G886 + exact representative invariance},\\
\text{general common-lift compatibility criterion: }\textbf{NEW EXACT CRT LEMMA},\\
\text{congruence-only canonical small integer lift across moving cells: }\textbf{NO},\\
\text{generic CRT lift usable in G951: }\textbf{NO / NEW SIZE OBSTRUCTION},\\
\text{equal-slope lift }D=4(M_1+M_2)^2: \textbf{NEW EXACT LEMMA},\\
\text{equal-slope }(C,D)\text{ ordered fiber}: \textbf{\le2 / NEW EXACT LEMMA},\\
\text{equal-slope fixed-}D\text{ conductor support}: \textbf{O(P) / CRITICAL},\\
\text{equal-slope corridor certified as large actual I30 physical family: }\textbf{NO},\\
\text{actual repaired physical fixed-small-}D\text{ block meeting G951 threshold: }\textbf{OPEN},\\
\text{I30: }\textbf{OPEN},\\
\text{Goldbach conjecture: }\textbf{OPEN}.
\end{array}}
\tag{0.32}
\]

---

## 1. Fixed-target chronology and dependency gate

The target is one fixed adversarial sufficiently large even integer `N`. No averaging over Goldbach targets is introduced.

The physical I30 packet is already downstream of the inherited positive second moment. G1009 does not reuse a Möbius sign, `\kappa` sign, root number, orientation sign, or any other sign erased before this stage. It also does not claim the formerly advertised absolute `Q^{-1}` q-channel saving: the current Route423 synthesis records that this calibration is separately open and assigned to G1007/G1008.

The following project inputs were checked read-only and hash-valid before positive use:

```text
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1  outputs/G792/RESULT.md
8031405dbbefa700a07f460d5320c2698e28ef0d7dfd8dfe114365a7205e09f1  outputs/G838/RESULT.md
b871ee884723054d42eee77839d03057051dd39e31b5e76154f3a50246b629c6  outputs/G886/RESULT.md
c2506e6645501819f123bfe910927d5d2716b08f3862b28d4e40b87daec26439  outputs/G951/RESULT.md
213240ebf4f9665805cbc98f717f073b3c60f90f5c626841c249b09fe74fd89b  outputs/G953/RESULT.md
```

`outputs/G950/RESULT.md` was read because G1009 is non-blind, but it is explicitly **unfinished sibling evidence**: current hash

```text
9bd48bee632b1ad35bacb2fc77de6b00a7dde1f70c4ca0aa31d72db88d27d305
```

and no read-only bit / no `RESULT.sha256` at the dependency gate. It is not used positively as a frozen theorem.

---

## 2. What is invariant on one repaired orbital cell

Frozen G886 gives the clean pair orbit

\[
k\longmapsto S(A_zk,B_zk;C_z)
\tag{2.1}
\]

and the theorem-facing discriminant

\[
\delta_z\equiv4A_zB_z\pmod{C_z}.
\tag{2.2}
\]

For any integers `t,u`,

\[
A_z'=A_z+tC_z,
\qquad
B_z'=B_z+uC_z
\tag{2.3}
\]

define the same Kloosterman orbit, because Kloosterman arguments are residue classes modulo `C_z`. But

\[
4A_z'B_z'-4A_zB_z
=4C_z(tB_z+uA_z+tuC_z),
\tag{2.4}
\]

which need not vanish as an integer. Therefore `4AB` as an ordinary integer is representation-dependent while its class modulo `C` is exact.

This is the basic obstruction to taking the notation `4AB` too literally across moving conductors.

**Classification:** new exact algebraic lemma.

---

## 3. Generalized CRT compatibility and the canonical object

Let a finite repaired cell family be indexed by `z`, with data `(C_z,\delta_z)` where `\delta_z\in\mathbf Z/C_z\mathbf Z`.

The generalized Chinese remainder theorem states that the simultaneous system

\[
D\equiv\delta_z\pmod{C_z}
\qquad(z\in Z)
\tag{3.1}
\]

is solvable iff for every pair

\[
\delta_z\equiv\delta_w\pmod{(C_z,C_w)}.
\tag{3.2}
\]

When solvable, the solution is unique modulo `L_Z=lcm_z C_z`.

Thus there are three logically distinct levels:

1. one cell: a residue `\delta_z mod C_z`;
2. one compatible finite family: a CRT class `\widetilde\delta_Z mod L_Z`;
3. an ordinary integer `D`: an extra choice of lift of that class.

Only (1) is frozen for the actual repaired I30 packet. Neither (2) across a large physical family nor a small source-canonical instance of (3) is presently certified.

For pairwise coprime conductors, compatibility is automatic, but smallness is not. The map

\[
D\pmod{C_1C_2}
\longleftrightarrow
(D\pmod{C_1},D\pmod{C_2})
\tag{3.3}
\]

is a bijection. Hence the two residues can encode a least absolute representative of size arbitrarily close to `C_1C_2/2`, even when both local residues are units. This proves that no sub-product lift bound follows from clean local congruence data alone.

**Classification:** new exact CRT lemma + exact information-theoretic obstruction.

---

## 4. Small-lift threshold for G951

Frozen G951-A states, for one common integer `D`,

\[
\sum_{C\in\mathcal C}
\left|
\sum_h b_h\chi_C(h^2-D)
\right|^2
\ll
(MN_D)^{o(1)}(M+N_D)\mu_D\|b\|_2^2,
\tag{4.1}
\]

where `C<=M` are odd squarefree conductors and

\[
N_D\ge\max_h|h^2-D|.
\tag{4.2}
\]

For a weighted fixed-`D` block, let

\[
W_D=\sum_CW_{D,C},
\qquad
\Omega_D=\max_CW_{D,C},
\qquad
E_D=\frac{W_D}{\Omega_D\mu_D}.
\tag{4.3}
\]

The pointwise Cauchy baseline is

\[
H W_D\|b\|_2^2.
\tag{4.4}
\]

Thus G951 gives the relative factor

\[
\frac{M+N_D}{H E_D}P^{o(1)}.
\tag{4.5}
\]

At top scale `M=P^(2+o(1))`, `H=P^(1+o(1))`, and if `|D|=P^(rho+o(1))`, one may choose

\[
N_D\ll P^{\max(2,\rho)+o(1)}.
\tag{4.6}
\]

If `rho>2`, one also necessarily has `N_D\gg P^{rho-o(1)}` because `h^2=P^{2+o(1)}` is much smaller than `|D|`. Therefore (0.8)--(0.9) follow.

It is useful to write `rho=2+kappa`. Then a G951-useful block with

\[
|D|\le P^{2+\kappa+o(1)}
\tag{4.7}
\]

needs

\[
\boxed{
E_D\ge P^{1+\kappa+2\eta-o(1)}
}
\tag{4.8}
\]

for a `P^{-2eta}` gain. A small lift with `kappa=0` is therefore not cosmetic: each extra lift-size exponent must be paid by an equal extra exponent of conductor support.

Because `E_D<=#\{C<=P^2\}<=P^{2+o(1)}`, a necessary condition for this G951 mechanism is

\[
\kappa\le1-2\eta+o(1).
\tag{4.9}
\]

The generic two-top-conductor CRT scale has `kappa=2`, so it lies beyond the absolute dimensional ceiling.

**Classification:** new exact corollary of frozen G951-A.

---

## 5. Exact equal-slope integer lift

G886's checker verifies a clean coprime CRT model in which

\[
S(k,k;M_1)S(k,k;M_2)=S(Uk,Uk;C),
\qquad C=M_1M_2,
\tag{5.1}
\]

with the CRT slope (0.15).

Since

\[
M_1+M_2\equiv M_2\pmod{M_1},
\qquad
M_1+M_2\equiv M_1\pmod{M_2},
\tag{5.2}
\]

uniqueness modulo `C` proves (0.16). For positive `M_i>2`,

\[
M_1+M_2<M_1M_2,
\tag{5.3}
\]

so there is no wraparound and (0.17) is the literal least positive representative.

The discriminant of the resulting equal-slope orbit is therefore

\[
\boxed{D=4(M_1+M_2)^2.}
\tag{5.4}
\]

This is the cleanest canonical integer extraction found in G1009.

**Classification:** new exact lemma on the G886 clean equal-slope corridor.

---

## 6. Fiber theorem and critical dimension

Let

\[
\Psi(M_1,M_2)
=
\left(M_1M_2,\ 4(M_1+M_2)^2\right).
\tag{6.1}
\]

### Lemma G1009-A

On positive integer pairs, every ordered fiber of `Psi` has size at most `2`.

### Proof

Suppose `Psi(M_1,M_2)=(C,D)`. Positivity gives

\[
S=M_1+M_2=\sqrt D/2.
\]

Then `M_1,M_2` are roots of `X^2-SX+C=0`. The unordered pair is unique, leaving only the two possible orders. \(\square\)

This excellent bounded fiber does not imply enough fixed-`D` support. If `D` is fixed, then `S` is fixed and

\[
M_2=S-M_1.
\tag{6.2}
\]

For `M_i\asymp P`, there are only `O(P)` possibilities for `M_1`; moreover the product `M_1(S-M_1)` identifies the pair up to order. Hence (0.25).

This remains true if additional primality, squarefreeness, or coprimality restrictions are imposed: they can only decrease the number of surviving conductors. Therefore no unproved lower-bound theorem about primes is needed for the negative conclusion.

At `D\asymp P^2`, G951 needs `E_D>=P^(1+2eta)`. But even the full integer model has `E_D<=P`. Thus the failure is a fixed power for every `eta>0`.

**Classification:** new exact fiber lemma + exact dimension obstruction.

---

## 7. Why repaired labels do not enlarge a fixed-D conductor block

Frozen G886's repair sharply separates theorem-facing geometry from representation labels.

### DFI residues

On a fixed repaired orbital cell,

\[
\Delta_{r,r',d;\Lambda,\Lambda'}
=
\Delta_{d;\Lambda,\Lambda'}.
\tag{7.1}
\]

Thus `r,r'` can produce a large coefficient family but not new discriminants or conductors for G951. Counting them in `E_D` would double-credit a resource that lives in another transform.

### Cusp numerators

A single fixed cusp numerator produces a congruence-restricted affine Ramanujan selector, not the full quadratic factor `chi_C(h^2-Delta)`. Only coherent summation over the complete cusp packet restores the quadratic discriminant. Hence cusp numerators are not separate G951 rows.

### Width / character labels

The generalized source width cancels from the material-frequency denominator. It changes source realization and scalar coefficients but does not create a width-inflated material conductor.

Therefore the only potentially useful fixed-`D` conductor multiplicity must come from **genuine physical/orbital cell motion after coherent repair**, not from the large formal cardinalities of `r,r'`, cusp numerators, or width labels.

**Classification:** frozen G886 consequence / bookkeeping guardrail.

---

## 8. Comparison with the explicit physical split selector

Frozen G649/G951 retain the physical variables

\[
a=b+d,
\qquad
c=ab=b(b+d),
\tag{8.1}
\]

with external split discriminant

\[
(a-b)^2=d^2.
\tag{8.2}
\]

Frozen G951 proves the map

\[
(a,b)\mapsto(ab,(a-b)^2)
\tag{8.3}
\]

has ordered fiber at most `2`, and for fixed signed `d` the map `b\mapsto b(b+d)` is injective. This looks formally very similar to Lemma G1009-A.

But the analogy cannot be promoted to an identification:

\[
d^2\stackrel{?}{=}4A_zB_z.
\tag{8.4}
\]

G886 explicitly states that the frozen pretrace ancestry does not determine `A_z,B_z,C_z` as universal functions of the original physical variables. The external split discriminant and the orbital common-`k` discriminant are different objects until a new source-level calculation proves otherwise.

Even the optimistic false identification would not solve the dimension problem: fixed `d` supplies only `P` conductors, again the critical `C/H` scale.

---

## 9. Physical attachment status of the equal-slope corridor

The formula (5.4) is exact on the G886 clean equal-slope CRT corridor. What is not proved is that this corridor represents a sufficiently large actual physical component of the post-G792 `O x O` packet.

G792 constructs the pair test abstractly as

\[
F_{q,d,\xi}
=\frac1q\sum_r^*e_q(-rd)
 f_{q,r,d,\xi}^+\boxtimes f_{q,r,d,\xi}^-
\tag{9.1}
\]

and its positive convolution. It intentionally does not specify a universal arithmetic map from every convolution orbit to `(A,B,C)`.

G886 therefore correctly limits its conclusion to: **once an orbit `(A,B,C)` is fixed**, the repair preserves the discriminant class and removes `r,r'` from it. Its checker then tests clean coprime equal-slope examples. Those examples are diagnostics of the algebra, not a theorem that the physical packet contains all such pairs with positive mass.

Accordingly:

\[
\boxed{
\text{equal-slope small-lift algebra: PROVED; actual large physical equal-slope I30 subfamily: NOT CERTIFIED.}
}
\tag{9.2}
\]

---

## 10. G951 placement attempt

There are three increasingly strong gates.

### Gate 1: integer compatibility

A candidate physical block must satisfy the generalized CRT conditions (0.3). No large actual repaired block with this property is currently frozen.

### Gate 2: smallness and support

If the common lift has `|D|<=P^(2+kappa)`, a `P^{-2eta}` gain requires (4.8). The equal-slope model passes smallness with `kappa=0` but fails support: it has at most `P` conductors.

### Gate 3: h-weight coherence

G951's printed block theorem requires one coherent `h`-vector per exact integer `D`, or a separately proved extension. G950 claims a low-complexity extension, but at the G1009 gate it is unfinished and cannot be promoted.

The equal-slope corridor fails already at Gate 2 even under ideal weight coherence, so G950's unfinished status is not the binding reason for the negative verdict.

---

## 11. Minimal successor theorem

A successor staying within G951 must prove a **physical small-lift block theorem**, not merely another congruence identity.

For every top clean repaired state `z`, it should provide a source-defined integer

\[
D(z)\in\mathbf Z,
\qquad
D(z)\equiv4A_zB_z\pmod{C_z},
\tag{11.1}
\]

and a decomposition into fixed-`D` blocks satisfying:

\[
|D|\le P^{2+\kappa+o(1)},
\tag{11.2}
\]

\[
E_D\ge P^{1+\kappa+2\eta+\varepsilon}
\tag{11.3}
\]

for fixed `epsilon>0`, together with a frozen admissible `h`-weight theorem.

For the desired optimal scale `kappa=0`, this means at least

\[
P^{1+2\eta+\varepsilon}
\tag{11.4}
\]

effective conductors sharing one source-level integer `D`.

Since every fixed-sum two-modulus construction has only one free `P`-length parameter, it cannot satisfy (11.4). The successor must therefore expose at least `P^(2eta+epsilon)` of **additional genuine coherent physical/orbital dimension at fixed small D**, or abandon fixed-`D` G951 and prove a joint moving-`(C,D)` / cross-conductor theorem.

This is the minimal theorem that G1009 leaves to G1010--G1012-style descendants.

---

## 12. Primary-source audit

G1009 invokes no new external theorem beyond frozen G951-A, but because G951-A is literature-dependent its primary source was independently current-checked.

**Zihao Liu, _Explicit quadratic large sieve inequality_.** Current arXiv record `2505.09637` is v2, last revised 27 January 2026, with journal reference *Acta Arithmetica* 223(3) (2026), 227--252 and DOI `10.4064/aa250722-27-1`. The current publisher page records online publication on 19 May 2026. The current arXiv HTML displays Heath-Brown's primitive quadratic-character inequality in Introduction equation (2), Liu's Theorem 1 for squarefree odd moduli, and Corollary 1 for primitive quadratic characters. No withdrawal or correction marker was found on the current arXiv or publisher records.

G1009 uses Liu only through the already-frozen project specialization G951-A. All new G1009 claims are elementary CRT, polynomial/fiber algebra, and exponent bookkeeping.

No Lean/lake. No push. No target averaging.

---

## 13. Finite diagnostics

`outputs/G1009/CHECKER.py` uses only the Python standard library. It checks:

1. representative invariance of `4AB mod C` in 37,696 samples;
2. `U=M_1+M_2` on 832 coprime equal-slope CRT samples;
3. ordered `(C,D)` fiber at most `2` on a finite box;
4. fixed-`D` dyadic conductor support is `O(P)`;
5. clean coprime congruence data can force a least-absolute CRT lift essentially equal to half the product modulus;
6. the generalized G951 lift-size exponent ledger.

Final output:

```text
PASS residue-class invariance cases= 37696
PASS equal-slope canonical lift cases= 832
PASS (C,D) ordered fiber max= 2
PASS fixed-D support: pairs= 52 distinct conductors= 26 <= O(P)
PASS CRT large-lift witness: L= 1022117 least_abs= 511058 ratio= 0.4999995108192115
PASS exponent ledger: rho=2 requires E exponent 1.06
PASS exponent ledger: rho=4 requires E exponent 3.06 > 2 impossible
G1009 CHECKER PASS
```

These are diagnostics only; Sections 2--6 contain the proofs.

---

## 14. Claim ledger

| Claim | G1009 status |
|---|---|
| fixed adversarial even `N`; no target averaging | **preserved** |
| repaired clean cell discriminant `Delta=4AB mod C` | **frozen G886** |
| `r,r'` move discriminant on a fixed repaired cell | **NO / frozen G886** |
| fixed cusp numerator is already a full quadratic-character row | **NO / frozen G886** |
| material conductor is width-inflated | **NO / frozen G886** |
| ordinary integer `4AB` is intrinsic to a general Kloosterman orbit | **NO / NEW exact representative-invariance obstruction** |
| canonical intrinsic cell datum | **`[4AB]_C in Z/CZ`** |
| common integer existence over a finite family | **iff generalized CRT compatibility (0.3)** |
| congruence-only family canonically gives a small ordinary integer | **NO** |
| generic two-top-conductor CRT lift can be `P^4`-scale | **YES / NEW exact obstruction** |
| G951 threshold for `|D|=P^(2+kappa)` | **`E_D >= P^(1+kappa+2eta)` / NEW exact corollary** |
| equal-slope CRT slope | **`U=M1+M2` / NEW exact lemma** |
| equal-slope ordinary discriminant lift | **`D=4(M1+M2)^2` / NEW exact lemma** |
| equal-slope `(C,D)` ordered fiber | **at most 2 / NEW exact lemma** |
| equal-slope fixed-`D` conductor support | **`O(P)` / critical** |
| equal-slope fixed-`D` block yields any fixed `C^-eta` via G951 | **NO** |
| G886 equal-slope checker corridor is certified as large actual I30 physical packet | **NO** |
| G950 low-rank h-weight theorem frozen at G1009 gate | **NO / unfinished sibling evidence** |
| actual repaired physical fixed-small-`D` blocks meet G951 | **OPEN** |
| G1009 closes I30 | **NO** |
| Goldbach conjecture | **OPEN** |

---

## Bottom line

G1009 finds the strongest ordinary-integer discriminant extraction currently justified by the repaired I30 data, but it also proves why that extraction does not close the moving-conductor wall.

For a general repaired orbital cell, the invariant is only

\[
\boxed{[4AB]_C\in\mathbf Z/C\mathbf Z.}
\]

Across cells, compatible residues define a CRT/profinite class. Without extra source structure, they do **not** define a stable small ordinary integer, and a generic two-top-conductor lift may already have size `P^4`, which is outside the dimensional range where G951 can save a fixed power.

On the clean equal-slope CRT corridor there is genuine extra structure:

\[
\boxed{D=4(M_1+M_2)^2.}
\]

This is a canonical top-scale-small integer lift, and the map to `(C,D)` has ordered fiber at most `2`. Yet fixing `D` fixes `M_1+M_2`, leaving only `O(P)` distinct products `C=M_1M_2`. That is exactly the critical `C/H=P` dimension, while G951 needs `P^(1+2eta)` for any fixed `C^{-eta}` gain.

So the missing theorem is now sharper: **extract a source-level small integer discriminant that remains fixed across more than one physical `P`-length conductor dimension, with at least `P^(2eta+)` additional effective support beyond the critical fixed-sum/fixed-shift family; otherwise a genuinely joint moving-`(C,D)` theorem is unavoidable.**

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
