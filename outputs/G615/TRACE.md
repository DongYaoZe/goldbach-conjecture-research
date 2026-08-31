# G615 TRACE — direct M1 low-shared-conductor cross-modulus covariance attack

Date: 2026-08-31 (+08:00)
Durable child: `goldbach-g615-260831`
Logical session: `s_357c051ab0a216068adbad45`
Write scope: `outputs/G615/` only

## 0. Protocol and durable setup

Task packet `tasks/G615.md`, SHA-256
`3c3f8fc407488da710248d8e6b5ff78ec6ffb05286ee8b6718a34c2a99c58b47`.

Research protocol `00_RESEARCH_PROTOCOL.md`, SHA-256
`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

A fresh native Local Shell Goal session was started and then bound successfully to

`goldbach-g615-260831 session=s_357c051ab0a216068adbad45`.

Hard constraints retained throughout:

- fixed adversarial even target `N`; no target averaging;
- physical `mu(q)` and the true `beta_K` coefficient retained until a selected component is isolated;
- no sign is reused after a positive norm/absolute value erases it;
- Route267/G599 is assumed only as a **candidate** input, exactly as required by G615;
- no G606/G607 hostile-duplicate conclusion is imported to upgrade Route267;
- no Lean/lake; no push;
- all writes confined to `outputs/G615`.

## 1. Project geometry reconstructed

Read the maintained/certified M1 ancestry:

- Route236, SHA `323a04585bef8bf9891e0c295c712b2242c2bdf425124d9e5831aa6ab2c3de65`;
- Route238, SHA `f3115e779eb6b582dbe49cf7d201c880fa4447b4c8beacc4a2e2d487d10c9fda`;
- Route244, SHA `02bccfc0d6d082e06c55a4e7ad0debe6159d787e2c27cc91bc4f44001c4fe6d1`;
- Route248, SHA `fd55e48003aaf71cf09e69db3b1a6bf1e1fca1cf076762647fa4a9b7274d6989`;
- Route254, SHA `44161d08db262093e39bdc27fbdd59910abf0903a92fa84e224977eb3447e6c4`;
- Route274, SHA `e3af2b4e85b44af08e161d70c5473b6041d1981b812741eb5aba79f58a01f4a5`;
- G563 RESULT, SHA `584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36`;
- G576 RESULT, SHA `ab2546013a3b4fa0a6a23f3a67309aa2ad9bf42e67f0877b5590ed47f5cb4764`;
- G585 RESULT, SHA `d5665d91b1d41a0e74a533b1b2ad445d16563226f4e64f02f97fc08c02256e09`;
- candidate Route267, SHA `cbbce67b15bf80c032eb0ecf49fc499cc24546cfeebf42119b40feee90841be6`;
- candidate G599 RESULT, SHA `c82bcdd43ccffdfe3d6b2f8a0611e375beda7614e66a5afd582cf4c0f849f061`;
- G599 TRACE, SHA `3068359aac39f5e1e0ac5ed1459b81a8b888a14c7cd776006e86e912806d5e3e`.

The hostile-certified top-collar affine geometry is as follows. Put

\[
Q=N^{1/2},\qquad A=Q/K,
\]

and on a determinant gcd layer `e=(a,r)` write

\[
a=e a_0,\qquad r=e r_0,\qquad N=eN_0.
\]

The reduced affine rectangle is

\[
q_j=q_0+a_0j,
\qquad
b_{j,k}=B_j+q_jk,
\tag{1.1}
\]

with

\[
J_e\asymp Ke,
\qquad
K_R\asymp \frac{RK}{Q}.
\tag{1.2}
\]

The number of fixed-`e` outer `(a_0,c_0,k)` states is

\[
\ll \frac{AR}{e^2}N^{o(1)}.
\tag{1.3}
\]

Because the rectangle has `K_R` physical `k` values per `(a_0,c_0)` state, (1.3) is equivalent to

\[
\#\{(a_0,c_0)\}_e
\ll \frac{A^2}{e^2}N^{o(1)},
\tag{1.4}
\]

using the exact identity

\[
A^2K_R=AR.
\tag{1.5}
\]

On the only fixed-power-critical collar,

\[
R=QK^{-o(1)},
\qquad
K_R=K^{1-o(1)},
\tag{1.6}
\]

while `e=K^{o(1)}` and the inducing cofactors below are also subpower.

The fixed-`e` trivial centered mean-square scale is

\[
\mathcal M_e^{triv}\ll ARK^2N^{o(1)}.
\tag{1.7}
\]

The required theorem is any fixed saving from that scale.

## 2. Candidate Route267 split retained only as a hypothesis

For each physical affine modulus `q_j`, the near-full primitive conductor states are

\[
d_j\mid q_j,
\qquad
S_j=q_j/d_j=K^{o(1)},
\tag{2.1}
\]

with the exact nonnegative conductor weights

\[
w_q(d)=\frac{d\phi^*(d)}{\phi(q)^2},
\qquad
\sum_{d\mid q}w_q(d)=1.
\tag{2.2}
\]

G615 assumes only the candidate Route267 complement: for fixed `0<gamma<1`, the pair states under attack satisfy

\[
(d_1,d_2)<K^\gamma,
\qquad
[d_1,d_2]\gg Q^2K^{-\gamma-o(1)}.
\tag{2.3}
\]

Nothing in G615 promotes the candidate high-shared-conductor deletion itself.

## 3. True semiprime coefficient and factor-size input

The real coefficient is not compressed:

\[
\beta_K(b)=\sum_{pt=b}\omega_P(p)\omega_{T_1}(t).
\tag{3.1}
\]

G576 hostile-certifies on every compact strict M1 cell

\[
\frac{P}{K^2}\ge N^{1/6+\eta_P},
\qquad
\frac{T_1}{K^2}\ge N^{1/12+\eta_T}
\tag{3.2}
\]

for fixed positive cell-dependent margins. Hence every physical prime factor `ell` appearing in (3.1) satisfies

\[
\boxed{\ell>K^2N^{\eta}}
\tag{3.3}
\]

for some fixed `eta>0` on the compact cell. In particular

\[
\ell\gg K_R,
\qquad
\ell\gg K^\gamma S_1S_2.
\tag{3.4}
\]

A fixed conductor `d\ll Q` contains only `O(1)` prime divisors in either physical prime window, because every such divisor is at least a fixed positive power of `N`.

## 3A. Additional proved component: short affine differences are already subcritical

Before using any conductor or semiprime structure, one may localize the off-diagonal by

\[
\Delta=j_2-j_1.
\]

For any fixed `eta>0`, restrict to

\[
0<|\Delta|\le K^{1-\eta}.
\]

On a fixed `e` layer, retain the full physical outer `(a_0,c_0,k)` count `AR/e^2`, choose one `j_1` among `J_e\asymp Ke`, and then only `K^{1-eta}` allowed differences. Bounding the true centered semiprime coefficient, smooth weights, and conductor weights pointwise by `N^{o(1)}` gives

\[
\mathcal M_{|\Delta|\le K^{1-\eta},e}
\ll
\frac{AR}{e^2}(Ke)K^{1-\eta}N^{o(1)}
=
\frac{ARK^{2-\eta}}eN^{o(1)}.
\]

The hard `e` family is subpower and `e|N`, so restoring it costs only `N^{o(1)}`. Hence

\[
\boxed{
\mathcal M_{|\Delta|\le K^{1-\eta}}
\ll ARK^{2-\eta}N^{o(1)}.
}
\]

Thus a genuinely critical successor may impose

\[
\boxed{|j_1-j_2|=K^{1-o(1)}.}
\]

This is a separate elementary component deletion from the cross-conductor semiprime incidence lemma below.

## 4. New G615 positive lemma: opposite-conductor/semiprime incidences are `K_R^{-1}`-sparse

Fix an off-diagonal pair `j_1\ne j_2`, a pair of near-full conductor states `(d_1,d_2)` satisfying (2.3), and consider one physical prime factor `ell` of a term in `beta_K(b_{j_1,k})` with

\[
ell\mid d_2.
\tag{4.1}
\]

Because `ell>K^\gamma` by (3.3), the low-shared condition `(d_1,d_2)<K^gamma` forces

\[
ell\nmid d_1.
\tag{4.2}
\]

Also `S_1=K^{o(1)}\ll ell`, so `ell\nmid S_1`. Thus

\[
\boxed{(q_{j_1},\ell)=1.}
\tag{4.3}
\]

Now

\[
b_{j_1,k}=B_{j_1}+q_{j_1}k.
\]

Modulo `ell`, (4.3) makes this a single invertible progression. Therefore `ell|b_{j_1,k}` selects one residue class of `k mod ell`. By `ell>K_R`, there is at most one physical `k`.

For fixed `(d_1,d_2)`, only `O(1)` relevant physical-window prime divisors `ell|d_2` exist. Consequently

\[
\boxed{
\#\{k:\ \text{a physical prime factor of }b_{j_1,k}\text{ divides }d_2\}
\ll N^{o(1)}.
}
\tag{4.4}
\]

The same statement holds with `1,2` exchanged.

### Exact restoration

Use (1.4), the pair length `J_e^2=(Ke)^2`, and (4.4). The fixed-`e` opposite-conductor incidence contribution is bounded absolutely by

\[
\frac{A^2}{e^2}\,(Ke)^2N^{o(1)}
=
\boxed{A^2K^2N^{o(1)}}.
\tag{4.5}
\]

The `e` dependence cancels exactly. The near-full conductor-state sums add no polynomial multiplicity because (2.2) is a positive partition; the number of subpower `e,S_i` dyads/divisors is absorbed in `N^{o(1)}`.

Compare (4.5) with the critical scale (1.7):

\[
\frac{A^2K^2}{ARK^2}
=
\frac AR
=
\frac{Q}{RK}
=
\boxed{K_R^{-1}}.
\tag{4.6}
\]

Thus on the maintained top collar

\[
\boxed{
\mathcal M_{cross-inc}
\ll ARK^2K_R^{-1}N^{o(1)}
=
ARK^{1+o(1)}N^{o(1)}.
}
\tag{4.7}
\]

At the hostile top `R=Q`, this is exactly

\[
\boxed{\mathcal M_{cross-inc}\ll ARK N^{o(1)}},
\tag{4.8}
\]

a full factor `K^{-1}` below the trivial mean-square scale.

Since `K_R=K^{1-o(1)}`, (4.7) yields a genuine fixed `K^{-delta}` gain for every fixed `delta<1` once `N` is large enough on the top collar.

### Why this is sign-safe

The conductor states and the physical semiprime factorization are expanded while the physical pair sign

\[
\mu(q_{j_1})\mu(q_{j_2})
\]

is still present. The opposite-conductor incidence component is selected at that stage. Only then is that selected component bounded absolutely by its physical incidence count. No Möbius sign is reused afterward.

No external analytic theorem is used positively in this lemma.

## 5. Relation to centering

G563 writes

\[
\beta_K=\lambda_K+\beta_K^\circ.
\tag{5.1}
\]

G615 does **not** claim that (4.7) bounds the whole centered covariance, because the pure scalar `lambda_K^2` term contains no physical semiprime factor to which the selector (4.1) can be applied.

Instead expand

\[
\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)}
=
\beta_K(b_1)\overline{\beta_K(b_2)}
-\lambda_K\overline{\beta_K(b_2)}
-\overline{\lambda_K}\beta_K(b_1)
+|\lambda_K|^2.
\tag{5.2}
\]

The G615 incidence deletion applies to every term of (5.2) which contains an actual `beta_K` factor. The pure scalar term remains part of the separate scalar Möbius-variance gate already isolated by G563.

Therefore the positive result is correctly classified as a **semiprime-dependent centered-covariance component deletion**, not a whole-M1 covariance theorem.

## 6. Stronger residual unit structure on the doubly-semiprime term

On an actual doubly-semiprime term

\[
b_i=p_it_i,
\tag{6.1}
\]

Route254 already removes the self-nonunit states `(q_i,b_i)>1`. After G615 also removes the opposite-conductor incidences, every physical prime factor of `b_1` is coprime to `d_2`, and every physical prime factor of `b_2` is coprime to `d_1`.

Because the inducing cofactors `S_i=K^{o(1)}` are much smaller than every physical semiprime prime factor, this upgrades on the residual doubly-semiprime packet to

\[
\boxed{
(b_1,q_2)=(b_2,q_1)=1.
}
\tag{6.2}
\]

Together with Route254,

\[
(q_1,b_1)=(q_2,b_2)=1.
\tag{6.3}
\]

G576 additionally shows that a shared physical prime between `b_1,b_2` on one `k` column is target-forced and separately sparse. After that inherited deletion, the determinant pair is genuinely cross-unit/disjoint-prime apart from the small modulus gcd.

The exact determinant identity remains

\[
\boxed{
q_{j_2}b_{j_1,k}-q_{j_1}b_{j_2,k}
=N_0(j_2-j_1).
}
\tag{6.4}
\]

If `g=(q_1,q_2)`, then candidate low shared conductor plus `S_i=K^o(1)` gives

\[
g<K^{\gamma+o(1)}.
\tag{6.5}
\]

After the self/cross-unit and shared-semiprime deletions, the common divisor of the two determinant products is exactly the small modulus gcd:

\[
\boxed{
(q_2b_1,q_1b_2)=g.
}
\tag{6.6}
\]

This is a useful primitive normalization for any future delta/Kuznetsov/spectral treatment, but G615 does not claim that it itself gives additional cancellation.

## 7. Why the requested analytic mechanisms still stop on the residual core

### 7.1 Primitive/root-number pairing

G585 proves that on the top face the complete primitive family at one physical modulus reassembles to the scalar positive conductor partition, while each primitive character is exactly constant along the `k` progression. Different near-full conductors do not recur off-diagonal in `j`.

G615's new cross-unit deletion does not change either fact. Therefore a second independent primitive-character orthogonality still cannot manufacture `k`-oscillation. Any root-number theorem would have to couple **different** moduli and the semiprime/determinant data before exact reassembly.

### 7.2 Naive CRT / sparse CRT incidence

The candidate low-shared pair has

\[
[d_1,d_2]\gg Q^2K^{-\gamma-o(1)}.
\]

Its square root exceeds the physical `k` length by a huge fixed power. Using `K<=Q^{1/6+o(1)}`,

\[
\frac{[d_1,d_2]^{1/2}}{K_R}
\gg K^{5-\gamma/2-o(1)}.
\tag{7.1}
\]

Thus individual completion modulo the simultaneous CRT scale is grossly too long. More fundamentally, the primitive-character factors are already `k`-constant, so CRT does not create an oscillating length-`K_R` character sum.

### 7.3 Spectral reciprocity / Kloosterman sums in a progression

Primary source directly inspected during G615:

V. Blomer and D. Milićević, *Kloosterman sums in residue classes*, JEMS 17 (2015), 51--69. Local primary PDF inherited read-only from G599:

`outputs/G599/sources/blomer_milicevic_kloosterman_residue_classes.pdf`.

Theorem 1 gives the arithmetic-weighted Kuznetsov bound, and Corollary 2 specializes to one primitive residue class of moduli. With the current admissible `theta=7/64`, the corollary is nontrivial only for progression modulus

\[
\mathfrak q\ll X^{(1-4\theta)/3-\varepsilon}
=X^{3/16-\varepsilon}.
\tag{7.2}
\]

In the M1 affine row the modulus scale is `X~Q`, while

\[
a_0\asymp Q/(Ke)\gg Q^{5/6-o(1)}.
\tag{7.3}
\]

The exponent mismatch is exactly

\[
\frac56-\frac{3}{16}=\frac{31}{48}.
\tag{7.4}
\]

Even Ramanujan `theta=0` would only reach `X^(1/3)`. In addition, the printed theorem does not accept the linked `mu(q_j)`/true centered semiprime coefficient as the required arbitrary cross-modulus covariance. Hence this spectral-progression route does not close the residual packet.

This literature comparison is negative only; no external theorem is used in the positive G615 component lemma.

### 7.4 Semiprime factor opening after the new deletion

Opening

\[
b_i=p_it_i
\]

leaves the exact equation

\[
q_2p_1t_1-q_1p_2t_2=N_0\Delta.
\tag{7.5}
\]

G576's factor-size theorem says each individual prime exceeds the entire `K^2` short-box scale by a fixed `N` power. G615 removes the cases where one opened prime lands in the opposite near-full conductor. What remains is a genuinely cross-unit modular-hyperbola problem with the two large prime factors varying independently. No current project/primary theorem checked supplies a fixed `K` power for that exact linked family without first compressing away the factorization or losing the physical signs.

## 8. Exact successor target after G615

Assuming the candidate Route267 high-shared split survives its own hostile certification, the semiprime-dependent low-shared successor may be restricted to pair states satisfying:

\[
(d_1,d_2)<K^\gamma,
\qquad
[d_1,d_2]\gg Q^2K^{-\gamma-o(1)},
\tag{8.1}
\]

plus, on every actual semiprime-bearing term,

\[
\boxed{
(q_1,b_1)=(q_2,b_2)=(q_1,b_2)=(q_2,b_1)=1.
}
\tag{8.2}
\]

After the inherited target-forced shared-semiprime deletion, one may also impose that `b_1,b_2` share no physical prime.

A sufficient remaining theorem is still any fixed `delta>0` bound

\[
\boxed{
\mathcal M_{low\text{-}share}^{cross\text{-}unit}
\ll
ARK^{2-\delta}N^{o(1)},
}
\tag{8.3}
\]

for the fixed adversarial target, with the physical Möbius signs, exact centered semiprime coefficient, determinant relation, and positive near-full conductor weights retained at the stage where they actually occur.

G615 has removed a full-`K` incidence face from this target but does not close (8.3).

## 9. Diagnostic checker

`outputs/G615/CHECKER.py` verifies only finite algebra/exponent bookkeeping:

- affine determinant identity;
- one-`k` cross-conductor incidence on an invertible prime modulus;
- primitive cross-unit product gcd identity in a sample;
- Blomer--Milićević progression exponent `3/16` versus actual `>=5/6`;
- CRT square-root gap;
- exact `K^-1` restoration at `R=Q`.

Final diagnostic output before freeze:

```text
affine_determinant=PASS
cross_conductor_one_k=PASS
cross_unit_coefficient_gcd=PASS
BM_progression_exponent=3/16 actual_step>=5/6 gap=31/48
CRT_gap_K_exponent=5-gamma/2 (>9/2 for gamma<1)
cross_incidence_gain=K^-1 at R=Q; K^(-1+o(1)) on top collar
checks=PASS
```

Finite checks are diagnostic only.

## 10. Classification checkpoint

- Route267 high-shared-conductor deletion: **candidate input only**.
- opposite-conductor/semiprime one-`k` lemma: **proved_lemma**.
- restored `K_R^-1=K^-1+o(1)` cross-incidence mean-square gain: **proved component bound**, conditional only on selecting the candidate Route267 low-shared complement.
- residual cross-unit condition on actual doubly-semiprime terms: **proved structural consequence**.
- primitive determinant normalization (6.6): **proved after inherited target-forced shared-prime deletion**.
- whole low-shared-conductor covariance: **OPEN**.
- whole M1: **OPEN**.
- binary Goldbach: **OPEN**.

No whole-route closure is claimed.

## 11. Final freeze / durable-registry reconciliation

After continuation, a hostile text-integrity check found three form-feed control characters created by an earlier TeX escaping mistake in `RESULT.md`/`TRACE.md`; all were purely typographic instances of `\frac` and were repaired without changing any mathematical statement. The final checker still reports `checks=PASS`.

Final frozen `RESULT.md` SHA-256:

`857722c3c1fd01b5d8d37a9cebe64140724e657ddc98a2bb2db45ab9595e4352`.

`RESULT.sha256` matches this final file, which is `ReadOnly, Archive`. Secret scan is clean and `git diff --check -- outputs/G615` is clean.

The durable LWS child had already been marked `COMPLETED` before the typographic correction, with the then-frozen completion ref

`outputs/G615/RESULT.md#sha256=3f8106896989a3d32e21865ca7ecc2013993a89c60b2a226811da57959a7f823`.

An idempotent `child-complete` call with that prior ref confirms `durable_task_status=completed`, generation 0, protocol revision 1. LWS correctly refuses replacing an already-completed child with a different completion ref. Therefore registry completion is genuine but points to the pre-typographic-correction hash; the authoritative final artifact hash is the new SHA above. This discrepancy is explicitly recorded rather than hidden.

No Lean/lake. No push. Goldbach remains OPEN.


## 11. Continuation/freeze reconciliation

The user requested `continue` after an earlier G615 work segment had already produced and frozen `RESULT.md`. During continuation, the frozen file was found to have SHA-256

`3f8106896989a3d32e21865ca7ecc2013993a89c60b2a226811da57959a7f823`

with a matching `RESULT.sha256` sidecar.

A restoration reread found two control-character renderings in one displayed `\\frac` formula and temporarily normalized them, which changed the RESULT hash. A subsequent `child-complete` call correctly refused the changed completion reference with the registry message that the child was **already completed with a different completion_ref**. No registry mutation was forced.

The RESULT bytes were then restored exactly to the previously frozen artifact. The restored file again hashes to

`3f8106896989a3d32e21865ca7ecc2013993a89c60b2a226811da57959a7f823`,

matching the original sidecar and the pre-existing durable completion fence, and was returned to read-only state.

The continuation-stage mathematical audit did not change the frozen verdict. It independently rechecked the exact `K_R^{-1}` cross-incidence restoration and restored to TRACE the already-present RESULT component that short affine differences `|Delta|<=K^(1-eta)` are `K^{-eta}`-subcritical.

Final diagnostic checker status after continuation: `PASS`. Native secret scan over `outputs/G615` found no findings. The failed atomic temporary file was removed. The owned output directory contains only `CHECKER.py`, `RESULT.md`, `RESULT.sha256`, and `TRACE.md`.

Durable child `goldbach-g615-260831` was already in completed state before the final continuation reconciliation. No push and no Lean/lake command were used.
