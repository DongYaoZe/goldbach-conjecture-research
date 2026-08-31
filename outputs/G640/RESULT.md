# G640 RESULT — blind hostile PASS for the M1 determinant-fibre common-k selector

Date: 2026-08-31
Durable child: `goldbach-g640-260831`

## Verdict

**PASS — structural lemma only. No M1 closure.**

G640 independently reconstructs the final M1 determinant-fibre geometry before reading G631/Route296 and confirms the exact gcd-dependent selector needed to recover the physical common-`k` packet from the enlarged integer determinant fibre.

After the determinant-gcd descent, write

\[
q_j=q_0+a_0j,
\qquad
B_j=B_0+c_0j,
\qquad
b_{j,k}=B_j+q_jk,
\]

with

\[
a_0B_0-q_0c_0=N_0.
\]

For two distinct rows `j_1,j_2`, let

\[
q_i=q_{j_i},\qquad B_i=B_{j_i},\qquad \Delta=j_2-j_1.
\]

Then the physical pair satisfies

\[
\boxed{
q_2b_{1,k}-q_1b_{2,k}=N_0\Delta.
}
\tag{1}
\]

Put

\[
g=(q_1,q_2),
\qquad
q_i=gq_i',
\qquad
(q_1',q_2')=1.
\]

On the hostile-certified primitive affine face,

\[
\boxed{
g=(q_1,q_2)=(q_1,\Delta)=(q_2,\Delta).}
\tag{2}
\]

If one now forgets the original common `k` and solves (1) over all integers `(b_1,b_2)`, every solution is uniquely

\[
\boxed{
 b_1=B_1+q_1'u,
 \qquad
 b_2=B_2+q_2'u,
 \qquad u\in\mathbb Z.
}
\tag{3}
\]

The original physical pair is recovered **if and only if**

\[
\boxed{
u\equiv0\pmod g,
\qquad
u=gk.
}
\tag{4}
\]

More invariantly, if a different particular determinant solution is chosen, the selector becomes one unique residue class

\[
\boxed{
u\equiv u_*\pmod g,
\qquad
k=(u-u_*)/g.
}
\tag{5}
\]

Therefore a generic determinant equation enlarges the physical common-`k` line by exactly a `g`-fold lattice thickening. The common-`k` condition is not lost: it is one explicit congruence selector.

The selector has the exact normalized Fourier expansion

\[
\boxed{
1_{u\equiv u_*\ (g)}
=\frac1g\sum_{s\bmod g}e_g(s(u-u_*)).
}
\tag{6}
\]

Its coefficient `l^1` mass is exactly one. Hence a future determinant/spectral theorem that is uniform under this small additive twist can preserve the physical one-count condition without an intrinsic fixed-power loss.

Goldbach remains **OPEN**.

---

## 1. Blind-fence status

Before freezing its own provisional derivation, G640 did not read:

- `outputs/G631/*`;
- Route296;
- Route298;
- any synthesis derived from G631.

The blind proof base was only hostile-certified Routes248/277/289 plus their upstream affine-grid definition Route244.

The independent provisional was frozen read-only before comparison:

`outputs/G640/PROVISIONAL.md`

SHA-256:

`7719B915E8C2DB219735EEC2C8D63511F0751916BDF901BEFB640C4CE083104E`.

After that freeze, G631 and Routes296/298 were opened. They agree with the independent G640 selector derivation. No repair to Route296's structural lemma was found.

---

## 2. Exact integer fibre

At `k=0`,

\[
q_2B_1-q_1B_2=N_0\Delta.
\]

Let `(b_1,b_2)` be any other integer solution of the same determinant equation. Subtraction gives

\[
q_2(b_1-B_1)=q_1(b_2-B_2).
\]

After writing `q_i=gq_i'`, this becomes

\[
q_2'(b_1-B_1)=q_1'(b_2-B_2).
\]

Since `(q_1',q_2')=1`, there is a unique integer `u` satisfying (3). Thus the determinant fibre is an exact rank-one primitive lattice with direction

\[
\boxed{(q_1/g,q_2/g).}
\]

This is the first normalization that must be retained by any determinant theorem.

---

## 3. Exact physical selector and spacing

The physical grid has

\[
b_{i,k}=B_i+q_ik
=B_i+q_i'(gk).
\]

Hence (4) follows immediately.

The unrestricted determinant fibre advances by

\[
\Delta b_i=q_i/g
\]

for one step in `u`, whereas the physical common-`k` line advances by

\[
\Delta b_i=q_i.
\]

So forgetting the selector reduces the spacing by the exact factor `g`. A physical `k` interval of length `K_R` corresponds to a determinant `u` interval of length `gK_R`; the unrestricted fibre contains roughly `g` times as many points.

This factor is a deterministic thickening and cannot be advertised as analytic cancellation.

Route277 deletes every fixed high-shared-gcd layer `g>=K^gamma` for a chosen fixed `gamma>0`. Thus the genuinely fixed-power-critical survivor is low-gcd in the usual `K^{o(1)}` sense. More importantly, the normalized twist projector (6) has coefficient mass one, so a future theorem uniform in the twist need not pay a factor `g` at all.

If a theorem instead sums the whole thickened fibre first, its fixed saving must absorb that possible `g` enlargement.

---

## 4. Exact determinant-frequency reduced denominator

The blind provisional already identified the reduced lattice directions `q_i/g`. After unblinding, G640 also algebraically reconstructed and finite-checked the sharper additive-frequency denominator used in G631.

From

\[
\frac{B_1}{q_1}-\frac{B_2}{q_2}
=
\frac{N_0\Delta}{q_1q_2},
\]

write

\[
\Delta=g\delta.
\]

On the maintained unit root,

\[
(N_0,q_1q_2)=1,
\qquad
(\delta,q_1/g)=(\delta,q_2/g)=1.
\]

Therefore the exact reduced denominator is

\[
\boxed{
D_{12}
=\frac{q_1q_2}{g(\delta,g)}.
}
\tag{7}
\]

Consequently

\[
\boxed{
\frac{q_1q_2}{g^2}
\le D_{12}
\le \frac{q_1q_2}{g}=[q_1,q_2].
}
\tag{8}
\]

The hard survivor includes `g=1`, so ordinary reduced-fraction spacing can still be only

\[
Q^{-2+o(1)}.
\]

Thus huge lcm and large row separation do **not** by themselves make a generic spacing-only large sieve close M1. This is only a no-go for that generic mechanism, not for a new determinant theorem using the true arithmetic structure.

---

## 5. What the selector does and does not solve

The physical covariance still has the schematic form

\[
\sum_{u\asymp gK_R}
1_{u\equiv u_*\ (g)}
\beta_K^\circ(B_1+q_1'u)
\overline{\beta_K^\circ(B_2+q_2'u)},
\]

with the outer physical row-pair sign

\[
\mu(q_1)\mu(q_2)
\]

still present in the `j`-pair sum.

G640 proves only that the common-`k` one-count geometry can be retained exactly as a small progression/twist. It does **not** prove the required cancellation of this covariance.

A useful future theorem must still preserve, simultaneously:

- both Möbius factors;
- both true centered semiprime coefficients, or their legal prime-product openings;
- the progression/twist (6);
- fixed adversarial target `N`;
- the hostile-certified positive partitions and component counts;
- a fixed `K^{-delta}` gain over the inherited M1 mean-square scale.

No such theorem is proved here.

---

## 6. Finite guardrail

`outputs/G640/checker.py` ran successfully and reported:

```text
affine_checks=1939566
gcd_graph_checks=1939566
parameterization_checks=26110194
selector_checks=26110194
shifted_selector_checks=12881142
reduced_denominator_checks=1077506
common_k_selector=PASS
determinant_frequency_denominator=PASS
all checks: OK
```

The checker is diagnostic only. It verifies exact finite algebra, not infinite analytic cancellation.

---

## Classification

- determinant-top affine packet: **hostile-certified imported project input**;
- exact one-parameter determinant fibre: **proved_lemma**;
- gcd-dependent common-`k` selector: **proved_lemma / blind hostile duplicate**;
- arbitrary-base residue selector `u=u_* mod g`: **proved_lemma**;
- `g`-fold thickening / reduced row spacing: **proved_lemma**;
- normalized additive projector: **proved_lemma**;
- exact rational reduced denominator (7): **proved_lemma / finite_verified**;
- selector retainable at no fixed-power cost under a twist-uniform future theorem: **conditional theorem-interface conclusion**;
- generic spacing-only large sieve closes M1: **NO for that mechanism**;
- fixed-power final M1 covariance saving: **OPEN**;
- whole M1: **OPEN**;
- binary Goldbach: **OPEN**.

## Parent-facing promotion judgment

G640 supplies the requested independent blind hostile replay of the G631/Route296 common-`k` selector. The structural candidate

\[
\boxed{
\text{generic determinant fibre} + \text{one residue class mod }g
=\text{physical common-}k\text{ line}
}
\]

survives without repair.

Therefore Route296 may be promoted by the parent from a one-child structural candidate to **hostile-certified structural lemma**. This promotion is strictly component-level and does not imply any M1 or Goldbach closure.

**M1 remains OPEN. Goldbach remains OPEN.**
