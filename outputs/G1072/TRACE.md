# G1072 TRACE

Date: 2026-09-02
Task: `G1072 - Moving-product-modulus I30 relative trace`
Durable child: `goldbach-g1072-260901`
Logical session: `s_008cb0dcaf12d64e8223d55e`

## 0. Protocol and scope

Fixed one adversarial sufficiently large even Goldbach target `N`; no averaging over targets. No Lean/lake. No push. Child write scope is `outputs/G1072` only.

Task packet read directly:

```text
62d578eaa4286766c2cf682ad62545575b112bb399e07fc72b093829c2ee30db  tasks/G1072.md
```

Research protocol read directly:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
```

G1072 is not STRICT BLIND. The durable prompt was read and the child was bound to the new logical session before substantive work.

The I30 packet is already downstream of inherited positivity. No physical Mobius/kappa/root-number/Buchstab sign erased before this stage is reused. The exact q/product-character scalar from G1012 remains attached to the state coefficient throughout the derivation below; no automatic physical `Q^-1` is credited.

## 1. Dependency gate

The task explicitly starts from G1012. Directly read:

```text
95cc65ae605d25b32ad38b78e65382c3890c28abae37dedbb43c5ea0ebe518cf  outputs/G1012/RESULT.md
b1484bd8282d137e0e4f19e09c0749c4c9f14b66430fc0091553c31198f9e364  outputs/G1012/TRACE.md
```

Current gate status: G1012 is LWS `COMPLETED` and RESULT is read-only. The current directory does not contain a `RESULT.sha256` sidecar, so this exact status/provenance fact is recorded rather than silently claiming a sidecar that is absent.

For the h-weight coherence used in theorem design, G950 itself is currently writable and is therefore not used as the certification layer. Instead G1072 read the completed hostile audit:

```text
1d9ded5be9bbb74e7431df810c94beb5f1f1270322832b86657d86cbb2f8f04a  outputs/G1013/RESULT.md
```

G1013 hostilely certifies the packet-level statement: after coherent cusp recombination, the actual physical h-profile is a compact smooth family admitting a common `P^epsilon`-rank approximation to arbitrary power accuracy. Individual cusp arithmetic remains in the discriminant kernel and must not be positively separated first.

For the common-integer-discriminant quadratic-large-sieve benchmark, read frozen/hash-valid:

```text
c2506e6645501819f123bfe910927d5d2716b08f3862b28d4e40b87daec26439  outputs/G951/RESULT.md
```

Maintained parent orientation read:

```text
8a37fec8ee8bfca3bb4e0f25a1bca1e42b39ce65018c8218aed5ac0dfbaf936f  synthesis/PARENT_ROUTE_431_I30_wave37_joint_calibration_frontier.md
1cafbec8ebfed389930d784aa7e5a3082505848018ebfb24d2eb980bb8b0d910  synthesis/PARENT_ROUTE_433_wave37_maintained_frontier.md
```

Route431 says the missing theorem should jointly exploit the physical restriction/q calibration and moving product-modulus/orbital transversality before positivity. G1072 isolates the moving-product component and does not claim the q calibration.

## 2. Exact G1012 starting operator

On one clean repaired top block, after coherent cusp recombination, write the exact state row as

\[
f_z(h)=b_z(h)\chi_{C_z}(h^2-\Delta_z),
\]

with exact scalar coefficient `a_z` containing the post-DFI q/product-character data. The pre-positive synthesis energy is

\[
\mathcal E_X
=\sum_h\left|\sum_z a_z f_z(h)\right|^2.
\tag{T2.1}
\]

Opening this one final norm gives, on the clean coprime pair sector `pi=(z_1,z_2)`,

\[
A_\pi=a_{z_1}\overline{a_{z_2}},
\qquad
c_\pi(h)=b_{z_1}(h)\overline{b_{z_2}(h)},
\]

and G1012's exact CRT product data

\[
L_\pi=C_{z_1}C_{z_2},
\qquad
\widetilde\Delta_\pi\pmod{L_\pi},
\]

so that

\[
S_\pi
:=\sum_h c_\pi(h)
\chi_{L_\pi}(h^2-\widetilde\Delta_\pi),
\tag{T2.2}
\]

and exactly

\[
\boxed{\mathcal E_{X,\mathrm{copr}}=\sum_{\pi}A_\pi S_\pi.}
\tag{T2.3}
\]

At the hostile top scale

\[
C_z=P^{2+o(1)},\qquad
L_\pi=P^{4+o(1)},\qquad
H=P^{1+o(1)}=L_\pi^{1/4+o(1)}.
\tag{T2.4}
\]

This is the object on which moving `L` must be used before any blockwise positive separation by `L`.

## 3. New exact pair-Cauchy ledger

A single Cauchy inequality applied only after the entire moving pair family is assembled gives

\[
|\mathcal E_{X,\mathrm{copr}}|
\le
\left(\sum_\pi |A_\pi|^2\right)^{1/2}
\left(\sum_\pi |S_\pi|^2\right)^{1/2}.
\tag{T3.1}
\]

Because `pi` is an ordered pair `(z_1,z_2)`, every selected clean pair sector satisfies

\[
\sum_{\pi\in\Pi}|A_\pi|^2
\le\sum_{z_1,z_2}|a_{z_1}|^2|a_{z_2}|^2
=\left(\sum_z|a_z|^2\right)^2,
\tag{T3.2}
\]

with equality only for the full ordered Cartesian pair set. Hence

\[
\boxed{
|\mathcal E_{X,\mathrm{copr}}|
\le
\|a\|_2^2
\left(\sum_\pi |S_\pi|^2\right)^{1/2}.
}
\tag{T3.3}
\]

This identity is useful because it quantifies exactly how much of a pair-trace mean-square saving survives back in the original Gram: the exponent is halved.

If `||c_pi||_2<=B`, then pointwise Cauchy gives `|S_pi|^2<=H B^2`. For `U=#Pi`,

\[
\sum_\pi|S_\pi|^2\le UHB^2.
\tag{T3.4}
\]

When the physical profiles are O(1) on H points, `B^2=H P^{o(1)}` and `U=#Z^2`; (T3.3)-(T3.4) recover the ordinary coefficient-blind scale `#Z * H * ||a||_2^2` up to subpowers. Therefore pair Cauchy creates no gain by itself, but it gives an exact conversion rule for any future moving-product mean-square theorem.

## 4. Ideal Liu-strength moving-(L,Delta) resource envelope

Consider a norm-dyadic pair family `Pi` with `U` states. Let `Omega` denote the maximal multiplicity of one theorem-facing moving pair state after the genuine `(L,Delta)` data have been fixed, and let

\[
D_{\mathrm{mov,eff}}:=U/\Omega.
\tag{T4.1}
\]

G1013 allows the pair h-weights, to arbitrary power accuracy, to be placed in a common `R<=P^epsilon` dimensional space.

The natural optimistic benchmark is a still-unproved row-dependent moving-discriminant analogue of the common-D quadratic large sieve with product-modulus scale `M_L=P^{4+o(1)}`, in the best-case regime where the square-class defect is nondegenerate. Any actual theorem must carry a defect factor when square-class collisions occur:

\[
\boxed{
\sum_{\pi\in\Pi}|S_\pi|^2
\ll
\Omega\,M_L\,R\,P^{o(1)}B^2.
}
\tag{T4.2}
\]

This is NOT claimed as a theorem of G1072. It is the normalization a successful joint moving-(L,Delta) theorem would need to match. Relative to the trivial pair mean square (T3.4), (T4.2) would give

\[
G_{\rm ms}
\ll
P^{o(1)}\frac{M_LR}{H D_{\rm mov,eff}}
=
P^{o(1)}\frac{P^{3+\epsilon}}{D_{\rm mov,eff}}.
\tag{T4.3}
\]

After the exact pair-Cauchy conversion (T3.3), the original cross trace gains only the square root:

\[
G_X
\ll
P^{o(1)}
\left(\frac{P^{3+\epsilon}}{D_{\rm mov,eff}}\right)^{1/2}.
\tag{T4.4}
\]

Therefore a residual `P^{-2delta-eta}` requires

\[
\boxed{
D_{\rm mov,eff}
\ge
P^{3+4\delta+\epsilon+2\eta+o(1)}.
}
\tag{T4.5}
\]

This is the key new exponent ledger of G1072.

The ambient clean four-prime product-modulus universe has at most a formal `P^{4+o(1)}` pair capacity. This is not a lower bound for the actual weighted I30 support. If the actual moving `(L,Delta)` map achieved essentially full `P^4` effective support and a theorem of strength (T4.2), then

\[
G_X\le P^{-1/2+\epsilon/2+o(1)}.
\tag{T4.6}
\]

This beats `P^{-2delta}` exactly for every maintained `delta<1/4` after choosing `epsilon<1-4delta`. At `delta=1/4`, the capacity is exactly critical. Thus the moving-product idea has enough *formal global dimension* to close the residual exponent, but only if a real joint theorem and near-full effective support exist.

No current frozen result proves the actual weighted support in (T4.5); later tasks such as G1075 are aimed precisely at the physical fiber question.

## 5. New covariance-to-Bessel lemma

The preceding capacity calculation can be expressed by a concrete nonresonance condition.

Let a moving family of odd squarefree pairs `(L_pi,Delta_pi)` have nonnegative weights `u_pi`, total `W=sum u_pi`, and rows

\[
v_\pi(h)=\chi_{L_\pi}(h^2-\Delta_\pi)
\]

on an interval of H integers. Define the sampled covariance

\[
K(h_1,h_2)
=\sum_\pi u_\pi
v_\pi(h_1)\overline{v_\pi(h_2)}.
\tag{T5.1}
\]

Assume that for all `h_1^2 != h_2^2`,

\[
|K(h_1,h_2)|\le W P^{-\rho}.
\tag{T5.2}
\]

On the square diagonal `h_1^2=h_2^2`, trivially `|K|<=W`. For fixed `h_1`, an integer interval contains at most two `h_2` with `h_2^2=h_1^2`. Hence every absolute row sum is at most

\[
W(2+H P^{-\rho}).
\]

Schur's test proves

\[
\boxed{
\sum_\pi u_\pi
\left|\sum_h b_hv_\pi(h)\right|^2
\le
W(2+HP^{-\rho})\|b\|_2^2.
}
\tag{T5.3}
\]

This is a new proved abstract lemma.

If the physical pair coefficients `c_pi` lie in a common R-dimensional subspace and `||c_pi||_2<=B`, projection onto an orthonormal basis gives

\[
\boxed{
\sum_\pi u_\pi|S_\pi|^2
\le
B^2 R W(2+HP^{-\rho}).
}
\tag{T5.4}
\]

Relative to trivial `WHB^2`, the pair mean-square factor is

\[
R\left(\frac2H+P^{-\rho}\right).
\tag{T5.5}
\]

After pair Cauchy, the original G1012 cross trace therefore gains the square root. With `H=P`, `R=P^epsilon`, a sufficient covariance exponent is

\[
\boxed{\rho>4\delta+\epsilon}
\tag{T5.6}
\]

plus the diagonal condition `delta<1/4` (choose `epsilon<1-4delta`). This corrects the tempting but insufficient `rho>2delta` bookkeeping: because the moving-product theorem is inserted through the pair mean square, its power is halved on returning to the original Gram.

## 6. Exact universal saturation obstruction

Moving `L` alone cannot imply (T4.2) or (T5.2).

Take any H and any family of odd squarefree moduli `L_pi` whose prime divisors all exceed H. Set

\[
\Delta_\pi=0.
\]

Then for every `1<=h<=H`, `h` is coprime to every `L_pi` and

\[
\chi_{L_\pi}(h^2)=1.
\tag{T6.1}
\]

Thus every moving-modulus row is exactly the same all-one vector. For `b_h=1`,

\[
S_\pi=H
\quad\text{for every }\pi,
\tag{T6.2}
\]

so

\[
\sum_\pi|S_\pi|^2=UH^2,
\tag{T6.3}
\]

which is the full pointwise-Cauchy scale. The covariance (T5.1) is identically W, including every off-square-diagonal entry. Therefore no uniform fixed-power moving-L theorem can be deduced from squarefreeness, conductor motion and short length alone.

This is an abstract theorem-class obstruction, not a claim that the actual I30 packet contains a large `Delta=0` physical subfamily.

The example also explains the relation to the ordinary quadratic large sieve: when `D=0`, every polynomial value `h^2-D=h^2` has squarefree kernel 1, so the square-kernel multiplicity is exactly H. Liu/Heath-Brown's nonsquarefree energy therefore loses precisely the H factor needed to prevent a false saving. Any joint moving-(L,Delta) successor must contain an analogous square-class/nonresonance defect parameter; varying discriminants cannot be treated as automatically transverse.

## 7. Fixed-L versus moving-L dimension

G1012 proves that if one first freezes one product modulus `L~P^4`, complete-discriminant Bessel needs `P^3` effective discriminants merely to reach criticality. Fixed L has only O(1) clean balanced 2+2 conductor decompositions (six on four distinct primes), and the known physical d entropy is subcritical.

G1072 shows why global motion is nevertheless numerically interesting. Across the full pair universe there can be `P^4` product states before L is frozen. A hypothetical global theorem of common-D strength then has one full P power of pair-mean-square room, which becomes a P^(1/2) gain after pair Cauchy. This exactly matches the maintained `delta<1/4` endpoint.

Therefore the strategy is neither refuted nor proved. It is capacity-feasible but theorem- and attachment-limited.

## 8. Primary/current literature audit

One external theorem is used positively only as the normalization benchmark already imported by frozen G951, so it was independently read from the current primary source.

Zihao Liu, *Explicit quadratic large sieve inequality*, arXiv:2505.09637v2, current arXiv page checked 2026-09-02. The record says v1 2025-05-05, v2 2026-01-27, journal reference *Acta Arith.* 223(3), 227-252 (2026). Theorem 1 is the explicit squarefree-odd quadratic large sieve with one common coefficient sequence `a_n` and `(M+N)` normalization. The introduction also explicitly records the square-pair energy obstruction for nonsquarefree coefficients.

This theorem does not directly attach to G1072's moving discriminant. Replacing `n` by `h^2-Delta_pi` makes the coefficient sequence row-dependent when `Delta_pi` changes with `pi`; exactly the universal saturation example above shows why this is not a cosmetic mismatch.

Current comparison source also checked directly:

Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1, submitted 2026-07-27. Its current abstract states a `c^{-1/32}` saving at square-root summation length for bilinear forms in complete Kloosterman sums, for all fixed moduli `c`. This is methodologically relevant but not a direct theorem for the length `L^{1/4}` moving-modulus, moving-discriminant quadratic-character rows (T2.2). It is used only as an interface comparison.

No withdrawal/correction marker affecting these current arXiv records was found at the audit time.

## 9. Finite diagnostics

Created and ran:

```text
outputs/G1072/CHECKER.py
```

The checker verifies:

1. the exact `Delta=0` all-one-row saturation for several squarefree moduli whose prime factors exceed H;
2. the corresponding squarefree-kernel multiplicity H;
3. six ordered 2+2 decompositions of a four-prime fixed product modulus;
4. the threshold `3+4delta<4` iff `delta<1/4`;
5. the exact capacity-critical endpoint at `delta=1/4`;
6. the covariance criterion `rho>4delta+epsilon` after the pair-Cauchy square root.

Final output:

```text
PASS moving-L saturation witness: Delta=0 gives identical all-one rows
PASS Delta=0 square-kernel multiplicity = H
PASS fixed four-prime L ordered 2+2 decompositions = 6
PASS delta<1/4 iff full P^4 moving-pair support has power room
PASS endpoint delta=1/4 is exactly capacity-critical
PASS covariance criterion rho>4delta+eps and diagonal H^-1 term
G1072 CHECKER PASS
```

Diagnostics are finite checks only. The pair-Cauchy identity, covariance lemma, saturation construction and exponent ledger are proved symbolically above.

## 10. Final mathematical status before freeze

Promoted inside G1072:

- exact pair-Cauchy conversion from the G1012 moving-product Gram to a global pair-trace mean square;
- exponent-halving guardrail: a `P^{-sigma}` pair-mean-square factor gives only `P^{-sigma/2}` on the original cross trace;
- capacity threshold `D_mov,eff >= P^(3+4delta+)` for a Liu-strength moving-(L,Delta) theorem;
- exact endpoint fact that full P^4 support is enough precisely for `delta<1/4`;
- covariance-to-Bessel lemma and sufficient condition `rho>4delta+epsilon`;
- universal moving-L saturation obstruction with `Delta=0`;
- requirement that a future theorem contain an actual discriminant/square-class nonresonance defect parameter.

Not promoted:

- a theorem of the form (T4.2) for row-dependent moving discriminants;
- actual I30 effective support meeting (T4.5);
- the physical q/defect baseline calibration;
- a complete I30 endpoint.

Accordingly I30 remains OPEN and binary Goldbach remains OPEN.

## 11. Final validation and durable completion

Final frozen RESULT SHA-256:

```text
e1bd3bc40c877be92a6732a91e8f23a98002fd2ae639106d151fa4c65efb6a87  RESULT.md
```

Final checks after freeze:

```text
G1072 CHECKER PASS
TEXT_INTEGRITY_PASS
secret_scan findings: 0
git status --short -- outputs/G1072: ?? outputs/G1072/
RESULT read-only: True
```

The scoped git status is exactly the new child-owned directory. No G1072 write was made outside `outputs/G1072`.

Durable completion succeeded:

```text
child_task_id: goldbach-g1072-260901
durable_task_status: completed
legacy_task_state: COMPLETED
completion_ref: sha256:e1bd3bc40c877be92a6732a91e8f23a98002fd2ae639106d151fa4c65efb6a87
generation: 0
protocol_revision: 1
```

No Lean/lake and no push were used.
