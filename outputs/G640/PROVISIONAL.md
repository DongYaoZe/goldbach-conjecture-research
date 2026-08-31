# G640 PROVISIONAL — blind determinant-fibre common-k selector reconstruction

Date: 2026-08-31
Durable child: `goldbach-g640-260831`
Blind status: frozen before reading G631, Route296, Route298, or any synthesis derived from them.

## Provisional verdict

Starting only from hostile-certified Routes248/277/289 (and their upstream certified affine-grid definition Route244), the determinant-top two-row equation has an exact one-parameter integer lattice fibre. The unrestricted determinant equation is larger than the physical common-`k` packet by a gcd-dependent congruence selector.

Let

\[
q_j=q_0+ja,
\qquad
b_{j,k}=B_0+q_0k+cj+ajk=B_j+q_jk,
\qquad B_j:=B_0+cj,
\]

on the maintained determinant-top affine packet. For two distinct rows `j_1,j_2`, put

\[
q_i=q_{j_i},\qquad B_i=B_{j_i},\qquad h=j_1-j_2.
\]

Route244 gives the exact physical identity

\[
q_1b_{2,k}-q_2b_{1,k}=Nh.
\tag{P1}
\]

Now temporarily forget that the same physical `k` generated both `b_i` and solve (P1) over all integers `(b_1,b_2)`.

## 1. Primitive direction of the full determinant fibre

Put

\[
d=(q_1,q_2),\qquad u_i=q_i/d,\qquad (u_1,u_2)=1.
\]

On the maintained unit packet Route277 supplies

\[
d=(q_1,q_2)=(q_1,j_2-j_1),
\]

so in particular `d|h`; hence the determinant equation is compatible after division by `d`:

\[
u_1b_2-u_2b_1=Nh/d.
\tag{P2}
\]

The physical base pair `(B_1,B_2)` is one solution of (P2), because it is the `k=0` point of (P1). The homogeneous equation is

\[
u_1\Delta b_2-u_2\Delta b_1=0.
\]

Since `(u_1,u_2)=1`, every homogeneous solution is

\[
(\Delta b_1,\Delta b_2)=(u_1t,u_2t),\qquad t\in\mathbb Z.
\]

Therefore the **complete integer determinant fibre** through the physical base is

\[
\boxed{
 b_1=B_1+\frac{q_1}{d}t,
 \qquad
 b_2=B_2+\frac{q_2}{d}t,
 \qquad t\in\mathbb Z.
}
\tag{P3}
\]

This is the exact one-parameter lattice fibre. Its primitive direction is `(q_1/d,q_2/d)`, not `(q_1,q_2)`.

## 2. Exact relation to the original common k

The physical affine grid has

\[
b_{i,k}=B_i+q_ik
=B_i+\frac{q_i}{d}(dk).
\]

Comparing with (P3), physical points are exactly

\[
\boxed{t=dk.}
\tag{P4}
\]

Thus, with the physical base chosen as particular solution, the forgotten-common-`k` determinant fibre must be cut by

\[
\boxed{1_{d\mid t}}
\tag{P5}
\]

and the original physical range/localizer in `k` becomes the range/localizer in `t/d`.

For an arbitrary particular determinant solution `(b_1^{(0)},b_2^{(0)})`, there is a unique integer `t_*` with

\[
B_i=b_i^{(0)}+u_it_*.
\]

Then the invariant statement is

\[
\boxed{
t\equiv t_*\pmod d,
\qquad
k=(t-t_*)/d.
}
\tag{P6}
\]

Hence the selector is one gcd-dependent residue class modulo `d`; the special residue `0` is only a choice of physical basepoint.

## 3. Reduced denominators and generic spacing

The unrestricted determinant fibre moves by

\[
\Delta b_i=q_i/d
\]

per unit `t`, whereas the physical common-`k` fibre moves by

\[
\Delta b_i=q_i
\]

per unit `k`. Thus forgetting (P5) reduces each row spacing by the exact factor `d`.

On a physical `k`-box of length `K_R` (with `K_R\asymp K` at the top collar), the corresponding unrestricted determinant interval in `t` has length `\asymp dK_R`. It therefore contains about `d` times as many lattice points as the original common-`k` packet. This factor is not cancellation and must not be hidden in a determinant theorem.

Equivalently, a theorem that works directly on the unrestricted fibre should regard the theorem-facing coprime denominator pair as

\[
\boxed{u_1=q_1/d,\qquad u_2=q_2/d,}
\]

and then retain the congruence selector (P6). Using the unreduced `q_i` while summing every integer `t` is an inconsistent normalization.

Route277's hard complementary packet has low shared gcd, while Route289 further imposes large row separation and cross-unit cleanup. In the fixed-power-critical survivor, any genuinely fixed-power `d=K^\gamma` sector can be deleted by Route277; hence only a subpower shared-gcd collar can remain critical in the usual fixed-power sense.

## 4. Selector cost for a future determinant theorem

The exact selector has the normalized finite Fourier expansion

\[
1_{t\equiv t_*\ (d)}
=\frac1d\sum_{s\bmod d}e_d(s(t-t_*)).
\tag{P7}
\]

The `l^1` mass of the Fourier coefficients in (P7) is exactly `1`. Therefore the selector itself does **not** inherently require a factor `d`: a future determinant theorem that is uniform under an additive twist in the fibre parameter can retain the physical one-count selector without any power loss from the Fourier decomposition.

If the future theorem has polynomial dependence on the auxiliary modulus `d`, Route277's low-shared-gcd localization makes that dependence subpower on the maintained fixed-power-critical survivor (or, at fixed positive theorem saving, one may choose the Route277 fixed `gamma` sufficiently small and absorb the resulting `K^{O(gamma)}` cost). Thus the selector is compatible with a future power-saving determinant theorem; it should be kept rather than dropped.

An even more literal formulation is to reparameterize immediately by `t=t_*+dk`; this restores the original `q_i` spacing and exactly the physical common `k`, with no multiplicity enlargement at all. A theorem stated in `k` therefore preserves one-count structure automatically.

## 5. Scope / classification

- affine packet and two-row determinant identity: hostile-certified imported project input (Routes244/248/277/289);
- full integer fibre (P3): **proved_lemma**;
- physical selector and `t`/`k` relation (P4)--(P6): **proved_lemma**;
- reduced spacing by exact factor `d`: **proved_lemma**;
- normalized Fourier encoding (P7): **proved_lemma**;
- claim that a future theorem uniform in these twists can retain the selector at subpower/no fixed-power cost: **conditional theorem-interface conclusion**;
- actual cross-modulus semiprime determinant cancellation required to close M1: **OPEN**;
- whole M1 / Goldbach: **OPEN**.

No primary external theorem is used positively in this provisional derivation; only hostile-certified project geometry and elementary integer/Fourier algebra are used.

**Goldbach remains OPEN.**
