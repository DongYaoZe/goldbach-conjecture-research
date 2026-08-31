# G640 TRACE — blind duplicate of the M1 determinant-fibre common-k selector

Date: 2026-08-31
Durable child: `goldbach-g640-260831`
Logical session: `s_f5113bc2d6f3a314c9725217`

## T00 — protocol, bind, and blind fence

Task packet: `tasks/G640.md`, SHA-256

`027a74c4bd92a09df60d0c6fbf33cb8fd8cdd4d9b655144f8e699ba437fb6750`.

Research protocol SHA-256:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Durable dispatch `goldbach-g640-260831` bound successfully to the logical session before substantive mathematical work.

The task imposed a strict blind fence before freezing `PROVISIONAL.md`. Before that freeze G640 did **not** read:

- `outputs/G631/*`;
- Route296;
- Route298;
- any synthesis derived from G631.

The blind proof base was limited to hostile-certified:

- Route248, SHA-256 `fd55e48003aaf71cf09e69db3b1a6bf1e1fca1cf076762647fa4a9b7274d6989`;
- Route277, SHA-256 `414786ea68f74155bcb7e24ec88a52181aa80c62cf22a4fdf6df5146d669dc44`;
- Route289, SHA-256 `683f001cf79be543ff2f04912c63247ab7587741451c252f67404718f71ea7e0`;
- their upstream certified affine-grid definition Route244, SHA-256 `02bccfc0d6d082e06c55a4e7ad0debe6159d787e2c27cc91bc4f44001c4fe6d1`.

The independent derivation was written and frozen read-only as

`outputs/G640/PROVISIONAL.md`

with SHA-256

`7719B915E8C2DB219735EEC2C8D63511F0751916BDF901BEFB640C4CE083104E`.

Only after this freeze were G631 and Routes296/298 opened.

No Lean/lake. No push. Fixed adversarial even target `N`; no target average.

## T01 — reconstructed determinant-top affine packet

Route244 gives the determinant surface

\[
ab-qr=N
\]

and its high-`R` affine grid. Route248 additionally says that the only fixed-power-critical determinant-gcd fibre has

\[
e=(a,r)=K^{o(1)}
\]

in the maintained fixed-power sense. After the exact gcd descent write

\[
a=e a_0,\qquad r=e r_0,\qquad N=eN_0,
\]

so the primitive determinant equation is

\[
a_0b-qr_0=N_0.
\]

On one affine packet choose bases satisfying

\[
a_0B_0-q_0c_0=N_0,
\]

and write

\[
q_j=q_0+a_0j,
\qquad
B_j=B_0+c_0j,
\qquad
b_{j,k}=B_j+q_jk.
\tag{T1.1}
\]

This is the exact descended version of Route244's `b_{j,k}=B_j+q_jk` geometry. The physical variable `k` is common to every row of a fixed affine packet.

Fix distinct rows `j_1,j_2` and put

\[
q_i=q_{j_i},\qquad B_i=B_{j_i},\qquad \Delta=j_2-j_1.
\]

Direct expansion gives

\[
\boxed{
q_2B_1-q_1B_2=N_0\Delta.
}
\tag{T1.2}
\]

Since the common-`k` terms cancel,

\[
\boxed{
q_2b_{1,k}-q_1b_{2,k}=N_0\Delta.
}
\tag{T1.3}
\]

This is the two-row determinant equation to be solved after temporarily forgetting the physical common `k`.

The exterior physical coefficient signs, including `mu(q_1)mu(q_2)`, are not used in deriving this identity and remain attached to the row pair in any future covariance theorem. Likewise the centered semiprime weights remain evaluated at the true `b_i`; no positive envelope is substituted here.

## T02 — exact one-parameter integer lattice fibre

Set

\[
g=(q_1,q_2),
\qquad
q_i=gq_i',
\qquad
(q_1',q_2')=1.
\tag{T2.1}
\]

Route277 supplies on the maintained primitive affine/unit face the exact shared-gcd identity

\[
\boxed{
g=(q_1,q_2)=(q_1,\Delta)=(q_2,\Delta).}
\tag{T2.2}
\]

Hence `g|Delta`; write

\[
\Delta=g\delta.
\]

Now let `(b_1,b_2)` be **any** integer solution of the same two-row determinant equation

\[
q_2b_1-q_1b_2=N_0\Delta.
\tag{T2.3}
\]

Subtract the physical `k=0` solution `(B_1,B_2)`:

\[
q_2(b_1-B_1)=q_1(b_2-B_2).
\]

After division by `g`,

\[
q_2'(b_1-B_1)=q_1'(b_2-B_2).
\]

Coprimality of `q_1',q_2'` implies a unique integer parameter `u` with

\[
\boxed{
 b_1=B_1+q_1'u,
 \qquad
 b_2=B_2+q_2'u.
}
\tag{T2.4}
\]

Thus the determinant equation over integers is exactly one primitive rank-one lattice fibre. Its primitive direction is

\[
(q_1/g,q_2/g),
\]

not `(q_1,q_2)`.

This was independently obtained before unblinding and is the central G640 lemma.

## T03 — exact recovery of the physical common-k packet

The physical pair has

\[
b_{i,k}=B_i+q_ik
=B_i+q_i'(gk).
\]

Comparison with (T2.4) gives the exact equivalence

\[
\boxed{
\text{physical common-}k
\iff
u\equiv0\pmod g,
\qquad
u=gk.
}
\tag{T3.1}
\]

Here `u` denotes the determinant-fibre parameter. Therefore the generic determinant equation thickens the original physical line by exactly a `g`-fold congruence lattice.

The coordinate-free version is also useful. If `(b_1^{(0)},b_2^{(0)})` is an arbitrary particular determinant solution rather than the physical `k=0` base, there is a unique integer `u_*` with

\[
B_i=b_i^{(0)}+q_i'u_*.
\]

Then the physical selector is

\[
\boxed{
u\equiv u_*\pmod g,
\qquad
k=(u-u_*)/g.
}
\tag{T3.2}
\]

So `u=0 mod g` is a convenient basepoint normalization, while the invariant object is one residue class modulo the row-pair gcd.

The exact additive projector is

\[
\boxed{
1_{u\equiv u_*\ (g)}
=\frac1g\sum_{s\bmod g}e_g(s(u-u_*)).
}
\tag{T3.3}
\]

Its Fourier coefficient `l^1` mass is exactly one.

## T04 — reduced fibre spacing and the thickening factor

Consecutive unrestricted determinant solutions in (T2.4) differ by

\[
\Delta b_i=q_i/g.
\tag{T4.1}
\]

Consecutive physical common-`k` points differ by

\[
\Delta b_i=q_i.
\tag{T4.2}
\]

Thus forgetting the selector reduces the row spacing by the exact factor `g`.

If the physical `k` box has length `K_R`, the corresponding determinant `u` interval has length `gK_R`. Summing all integer `u` in that interval instead of the progression `u=u_* mod g` therefore introduces approximately `g` times as many points.

This is a deterministic enlargement, not analytic cancellation. A determinant theorem that uses the full fibre must either:

1. retain (T3.2) directly;
2. be uniform under the additive twists (T3.3); or
3. provide enough saving to absorb the `g`-fold thickening.

On Route277's fixed high-gcd split, `g>=K^gamma` is already power-small for any chosen fixed `gamma>0`. Consequently the only fixed-power-critical shared-gcd collar can be treated as `g=K^{o(1)}` in the standard survivor sense. More precisely, if a future theorem gives fixed saving `K^{-delta}`, any polynomial `g`-dependence can be absorbed by choosing the Route277 split exponent `gamma` sufficiently small relative to `delta`; a theorem uniform in the normalized twists (T3.3) pays no intrinsic `g` factor at all.

Hence the common-`k` selector is **not** a structural obstruction to a future determinant theorem. It is an explicit small progression/twist that can be preserved at no fixed-power cost under the natural uniformity hypothesis.

## T05 — exact determinant-frequency reduced denominator

The blind provisional already audited the reduced **lattice** denominator pair `q_i/g` and the generic fibre spacing. After unblinding, G640 additionally reconstructed and finite-checked the sharper determinant-relative additive-frequency denominator used by G631. This stronger spacing formula is therefore algebraically verified here, but the strict blind claim of G640 is attached to T02--T04 rather than to novelty of this post-freeze refinement.

At `k=0`, (T1.2) gives

\[
\frac{B_1}{q_1}-\frac{B_2}{q_2}
=
\frac{N_0\Delta}{q_1q_2}.
\tag{T5.1}
\]

On the maintained unit root,

\[
(N_0,q_1q_2)=1.
\tag{T5.2}
\]

Write `q_i=gq_i'` and `Delta=g delta`. From (T2.2),

\[
(\delta,q_1')=(\delta,q_2')=1.
\]

Thus

\[
\frac{N_0\Delta}{q_1q_2}
=
\frac{N_0\delta}{gq_1'q_2'}
\]

can cancel against the denominator only through `(delta,g)`. Therefore the exact reduced denominator is

\[
\boxed{
D_{12}
=\frac{q_1q_2}{g(\delta,g)}.
}
\tag{T5.3}
\]

In particular,

\[
\boxed{
\frac{q_1q_2}{g^2}
\le D_{12}
\le \frac{q_1q_2}{g}=[q_1,q_2].
}
\tag{T5.4}
\]

Because `q_i~Q`, the hard `g=1` layer still permits

\[
D_{12}\asymp Q^2.
\]

Hence generic reduced-fraction/Farey reasoning guarantees only spacing at the `Q^{-2+o(1)}` scale. Large row separation changes the numerator but does not, by itself, improve this universal spacing wall. This is a no-go for a **spacing-only** large-sieve mechanism, not for a determinant theorem that uses the full arithmetic factorization.

## T06 — post-freeze comparison with G631 / Route296 / Route298

After freezing `PROVISIONAL.md`, G640 opened:

- G631 RESULT, SHA-256 `aac1cb1abb4d58dbf5aab216aff26fb44ef7a6cb7b3ed8388b99c4abb47b807d`;
- G631 TRACE, SHA-256 `a06c77d2cfdcde8fa13d524ec0f9735da231d27f53d201d803ad454d7da8597f`;
- Route296, SHA-256 `a00eac260519ae18867fe8a35dd010bb80d72461892edf464b3e7ea7f1bb4732`;
- Route298, SHA-256 `00bfaee41534993391a987de2e337f9eddceab4a7f924d3075cd263d8ae3b2f0`.

The independent blind derivation agrees with G631/Route296 on every selector-critical point:

1. the generic determinant fibre direction is `(q_1/g,q_2/g)`;
2. the physical line is the single congruence `u=0 mod g` after choosing the physical basepoint;
3. the original common parameter is `k=u/g`;
4. the unrestricted determinant fibre is a `g`-fold thickening;
5. the normalized additive projector has coefficient mass one;
6. a future theorem should preserve the progression/twist rather than silently sum the thickened fibre.

G640 additionally records explicitly the arbitrary-particular-solution form `u=u_* mod g`, which makes the selector invariant under a change of basepoint.

No counterexample or repair to Route296's structural lemma was found.

G640 does **not** adopt G631's broader primary-source no-match audit as an independently repeated result; that literature work is outside the G640 task. No external theorem is used positively in the G640 proof, so the task's primary-source requirement is vacuous for the proved selector lemma.

## T07 — finite diagnostics

`outputs/G640/checker.py` is diagnostic only. It ran successfully and reported:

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

The checker verifies:

- the exact two-row affine determinant identity;
- `g=(q_1,q_2)=(q_i,Delta)` under the primitive affine coprimality;
- the complete one-parameter lattice fibre;
- physical iff the fibre parameter lies in the selected residue class;
- equality of the recovered two rowwise `k` values;
- selector behavior under an arbitrary particular solution;
- the exact reduced denominator formula (T5.3).

These finite tests are not evidence for the infinite covariance estimate or for Goldbach.

## T08 — classification and parent-facing verdict

### Proved / hostile-replayed here

- exact one-parameter determinant fibre: **proved_lemma**;
- primitive direction `(q_1/g,q_2/g)`: **proved_lemma**;
- common-`k` selector `u=u_* mod g`: **proved_lemma / blind hostile replay**;
- relation `k=(u-u_*)/g`: **proved_lemma**;
- `g`-fold thickening and reduced physical spacing: **proved_lemma**;
- additive projector with normalized coefficient mass one: **proved_lemma**;
- exact determinant-frequency denominator (T5.3): **proved_lemma / finite_verified post-freeze refinement**.

### Theorem-interface conclusions

- selector can be retained at no fixed-power cost by a theorem uniform under the small additive twist/progression: **conditional but exact interface conclusion**;
- simply dropping the selector can enlarge a fibre by `g` and must be charged: **proved structural warning**;
- spacing-only generic additive large sieve obtains no guaranteed fixed `K` power from huge lcm/large separation: **no-go for that mechanism**.

### Still open

- any fixed `K^{-delta}` covariance saving on the final M1 core;
- a determinant/spectral theorem retaining both physical Möbius signs and both true centered semiprime factorizations;
- whole M1 deletion;
- binary Goldbach.

**G640 verdict on Route296:** PASS as an independent blind hostile duplicate of the common-`k` selector structural lemma. Parent may promote that component from one-child candidate to hostile-certified structural status. This promotion does not promote any whole-M1 cancellation claim.

Goldbach remains OPEN.
