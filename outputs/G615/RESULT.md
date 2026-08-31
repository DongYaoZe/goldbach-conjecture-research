# G615 RESULT — direct M1 low-shared-conductor cross-modulus covariance attack

Date: 2026-08-31
Status: **TWO NEW POSITIVE COMPONENT REDUCTIONS + SHARPENED CROSS-COPRIME CORE. Whole M1 remains OPEN. Goldbach OPEN.**

## Verdict

G615 attacks the formal low-shared-conductor complement of candidate Route267 without promoting Route267 itself.

On the fixed-power-critical M1 determinant-top collar

\[
R=QK^{-o(1)},
\qquad S_i=q_i/d_i=K^{o(1)},
\qquad e=(a,r)=K^{o(1)},
\]

with

\[
Q=N^{1/2},
\qquad A_0=Q/K,
\]

the centered affine covariance has critical scale

\[
\boxed{A_0RK^2N^{o(1)}}.
\]

G615 proves two fixed-`K` component gains inside the low-shared-conductor attack.

### New reduction 1 — short affine differences

For every fixed `eta>0`, the off-diagonal component

\[
0<|j_1-j_2|\le K^{1-\eta}
\]

satisfies purely by exact state counting

\[
\boxed{
\mathcal M_{|\Delta|\le K^{1-\eta}}
\ll A_0R K^{2-\eta}N^{o(1)}.
}
\tag{615.1}
\]

Hence the hard core may impose

\[
\boxed{|j_1-j_2|=K^{1-o(1)}.}
\tag{615.2}
\]

### New reduction 2 — cross-conductor semiprime overlap

Keep the true prime-window coefficient

\[
\beta_K(b)
=\sum_{pt=b}\omega_P(p)\omega_{T_1}(t),
\qquad
\beta_K^\circ=\beta_K-\lambda_K.
\]

On every compact strict M1 cell, each physical semiprime prime factor satisfies the hostile-certified bound

\[
\ell\gg K^2N^\eta.
\]

For distinct conductor states `d_i|q_i`, define the cross event

\[
(p_1t_1,d_2)>1
\quad\text{or}\quad
(p_2t_2,d_1)>1.
\]

On the already-certified own unit packet `(q_i,b_i)=1`, fixing a cross prime `ell|d_2` and the pair `(j_1,j_2)` leaves at most one physical `k`, because

\[
B_{j_1}+q_{j_1}k\equiv0\pmod\ell,
\qquad
(q_{j_1},\ell)=1,
\qquad
\ell\gg K^2\gg K_R.
\]

After restoring the full affine rectangle and the positive near-full conductor partition,

\[
\boxed{
\mathcal M_{\rm cross}
\ll
A_0RK^2K_R^{-1}N^{o(1)}
=
A_0RK^{1+o(1)}N^{o(1)}.
}
\tag{615.3}
\]

Thus this cross-modulus component gains a full

\[
\boxed{K^{-1+o(1)}}
\]

relative to the critical mean square.

The centered subtraction is not lost: writing the actual semiprime coefficient pairwise as

\[
\beta_K=\beta_K^\perp+\beta_K^\times,
\]

where `beta_K^times` consists of physical factorizations hitting the opposite conductor, every term in the exact product of centered coefficients that contains `beta_K^times` has the one-`k` support above. Scalar `lambda_K` factors cost only `N^{o(1)}` and do not destroy the gain.

Therefore the genuinely semiprime-dependent remaining core may impose

\[
\boxed{
(b_1,d_2)=(b_2,d_1)=1.
}
\tag{615.4}
\]

This is a new cross-modulus cleanup, distinct from Route254's deletion of the own overlap `(q_i,b_i)>1`.

---

## 1. Starting packet and exact geometry

Route244/248/254 and the hostile G576/G585 audits give the exact hard top packet. After the gcd descent `a=e a_0`, one has

\[
q_j=q_0+a_0j,
\qquad
b_{j,k}=B_j+q_jk,
\]

with

\[
J_e\asymp Ke,
\qquad
K_R\asymp RK/Q=K^{1-o(1)}.
\]

The fixed-`e` physical outer state count is

\[
\#\{(a_0,c_0,k)\}_e
\ll A_0R e^{-2}N^{o(1)}.
\]

Because the packet is an exact rectangle, the underlying `(a_0,c_0)` count is

\[
\boxed{
\#\{(a_0,c_0)\}_e
\ll A_0^2e^{-2}N^{o(1)}.
}
\tag{615.5}
\]

The determinant identities are

\[
q_{j_2}b_{j_1,k}-q_{j_1}b_{j_2,k}
=(N/e)(j_2-j_1),
\tag{615.6}
\]

and, after opening the true semiprime factors,

\[
q_2p_1t_1-q_1p_2t_2=(N/e)\Delta.
\tag{615.7}
\]

No target averaging is introduced.

The physical Möbius signs `mu(q_j)` and the centered semiprime coefficient remain in the packet. G615 only takes absolute values **after** the relevant positive component has been selected.

---

## 2. Proof of the short-difference deletion

On a fixed `e` layer, use the complete physical outer state count, one `j_1`, and at most `K^(1-eta)` allowed nonzero differences. Bounding the true centered coefficient and all smooth/conductor weights by `N^o(1)` gives

\[
\begin{aligned}
\mathcal M_{\Delta, e}
&\ll
\frac{A_0R}{e^2}
(Ke)
K^{1-\eta}N^{o(1)}\\
&\ll
A_0R K^{2-\eta}e^{-1}N^{o(1)}.
\end{aligned}
\]

The hard `e` family is subpower, so its restoration is `N^o(1)`. This proves (615.1).

The point is modest but exact: no analytic theorem is needed for a fixed-width submaximal `Delta` sector. A future M1 covariance theorem need only spend effort on differences of essentially full `K` size.

---

## 3. Proof of the cross-conductor semiprime deletion

Assume one physical prime factor `ell` of `b_1=p_1t_1` divides the opposite near-full conductor `d_2`.

Because the hard packet has already removed `(q_1,b_1)>1`,

\[
(q_1,\ell)=1.
\]

Hence

\[
\ell\mid b_1=B_{j_1}+q_1k
\]

selects one residue class of `k mod ell`.

Route254/G576 gives, uniformly on each compact strict M1 cell,

\[
\ell\gg K^2N^{\eta_0}.
\]

Since

\[
K_R=K^{1-o(1)},
\]

the physical `k` interval contains at most one representative of that residue class.

For fixed `q_2`, the number of possible physical prime factors in the two prescribed windows is `N^o(1)`. The same argument holds with indices reversed.

Now count states using (615.5):

\[
\frac{A_0^2}{e^2}
\cdot (Ke)^2
\cdot N^{o(1)}
=
A_0^2K^2N^{o(1)}.
\]

The top-face conductor weights are nonnegative pointwise partitions, so summing the selected conductor states introduces no polynomial multiplicity. The `e,S` restorations are subpower.

Finally

\[
A_0^2K^2
=Q^2
=A_0RK^2\frac{Q}{RK}
=A_0RK^2K_R^{-1}.
\]

This proves (615.3).

### Why the hit is genuinely a conductor hit

On the hard near-full packet

\[
q_2=d_2S_2,
\qquad S_2=K^{o(1)}.
\]

A physical semiprime prime satisfies `ell>>K^2 N^eta`, so for large `N` it cannot divide the inducing cofactor `S_2`. Thus any physical cross hit `ell|q_2` lies in `d_2`. The component is genuinely cross-conductor, not an artifact of the tiny inducing cofactor.

---

## 4. Exact centered decomposition

For a fixed pair `(q_1,q_2)`, define

\[
\beta_K^\times(b_1;q_2)
=
\sum_{p_1t_1=b_1}
\omega_P(p_1)\omega_{T_1}(t_1)
\mathbf 1_{(p_1t_1,q_2)>1},
\]

and let `beta_K^perp` be the complementary physical factorization sum. Then

\[
\beta_K^\circ(b_1)
=
\bigl(\beta_K^\perp(b_1;q_2)-\lambda_K\bigr)
+
\beta_K^\times(b_1;q_2),
\]

with the analogous decomposition on side 2.

Expanding the centered product, every term containing at least one cross piece is bounded by (615.3). This includes terms of the form

\[
\beta_1^\times\overline{\beta_2^\times},
\quad
\beta_1^\times\overline{\beta_2^\perp},
\quad
\lambda_K\beta_1^\times,
\]

and their reversals. No assumption is made that `beta_K^circ` itself is small.

The remaining semiprime-dependent term therefore has the exact cross-unit condition (615.4). The purely scalar pieces remain part of the already-known scalar Möbius covariance obstruction and are not falsely claimed to be deleted by semiprime incidence.

---

## 5. What low shared conductor gives after the new cleanup

Now impose the formal Route267 complement

\[
(d_1,d_2)<K^\gamma,
\qquad
[d_1,d_2]\gg Q^2K^{-\gamma-o(1)},
\qquad0<\gamma<1.
\]

Since

\[
q_i=d_iS_i,
\qquad S_i=K^{o(1)},
\]

one has

\[
(q_1,q_2)\le K^{\gamma+o(1)}.
\tag{615.8}
\]

Combine:

- own unit `(q_i,b_i)=1`;
- cross unit `(b_1,d_2)=(b_2,d_1)=1`;
- the already-certified removal/target-forcing of shared semiprime-prime diagonals.

On the resulting physical disjoint-prime core,

\[
\boxed{
(q_2p_1,q_1p_2)=(q_1,q_2)\le K^{\gamma+o(1)}.
}
\tag{615.9}
\]

Thus the determinant (615.7) has no hidden large coefficient gcd.

For fixed `(p_1,p_2)`, the integer `(t_1,t_2)` solutions have step sizes

\[
\frac{q_1p_2}{(q_1,q_2)},
\qquad
\frac{q_2p_1}{(q_1,q_2)}
\gg QP K^{-\gamma-o(1)}.
\]

Since

\[
PT_1=QK,
\qquad
P\gg K^2N^{\eta_0},
\]

these steps exceed the complete `T_1` window by a fixed power. Hence one fixed prime pair supports at most one physical `(t_1,t_2)` pair. The same uniqueness holds in the reverse orientation.

This is a useful exact matching property but not a whole covariance bound: the family of possible prime pairs is vastly larger than the physical `K`-length incidence family, so uniqueness alone cannot be summed as a new power saving.

---

## 6. Spectral reciprocity / CRT audit

### Primitive root numbers do not create a k-variable

For every near-full conductor `d_i|q_i`,

\[
b_{j_i,k}\equiv B_{j_i}\pmod{d_i}.
\]

Therefore every primitive-character factor is exactly constant in `k`:

\[
\psi_i(b_{j_i,k})=\psi_i(B_{j_i}).
\]

This remains true after the low-gcd split and after the new cross-unit cleanup. A product character modulo `[d_1,d_2]` is not being evaluated on one common moving variable; it merely packages two fixed residues.

Consequently ordinary root-number orthogonality, Burgess on a product character, or a character large sieve in a common `k` variable does not attach. Summing the primitive families separately simply reassembles the top-face scalar already identified by G585.

### Naive simultaneous CRT completion is enormously too long

Put

\[
L=[d_1,d_2].
\]

Then

\[
L^{1/2}\gg QK^{-\gamma/2-o(1)}.
\]

Against the physical length

\[
K_R=K^{1-o(1)},
\]

this gives

\[
\frac{L^{1/2}}{K_R}
\gg QK^{-1-\gamma/2-o(1)}.
\]

The strict M1 range has

\[
K\le Q^{1/6+o(1)},
\]

so

\[
\boxed{
\frac{L^{1/2}}{K_R}
\gg K^{5-\gamma/2-o(1)}.
}
\tag{615.10}
\]

For every fixed `gamma<1`, the individual square-root completion scale is more than `K^(9/2-o(1))` larger than the physical interval. This is a no-go for naive pairwise completion only, not a theorem against all possible spectral averages.

### Blomer--Milićević arithmetic-progression Kuznetsov does not reach the affine modulus step

A natural genuine varying-modulus source is Blomer--Milićević, *Kloosterman sums in residue classes*, Theorem 1 and Corollary 2.

Their progression result is nontrivial for progression modulus

\[
\mathfrak q\ll X^{(1-4\theta)/3-\varepsilon}.
\]

With the paper's quoted admissible `theta=7/64`, this is

\[
X^{3/16-\varepsilon}.
\]

The physical affine row instead has

\[
q_j=q_0+a_0j,
\qquad
 a_0\asymp Q/(Ke)
\gg Q^{5/6-o(1)}.
\]

Thus the exact exponent mismatch is

\[
\boxed{
\frac56-\frac{3}{16}=\frac{31}{48}.
}
\tag{615.11}
\]

Even Ramanujan (`theta=0`) would only permit exponent `1/3`, still missing by `1/2`. Moreover the theorem is for complete Kloosterman sums with an admissible arithmetic weight, not directly for the centered Möbius-semiprime packet.

So the closest clean spectral modulus-in-progression interface checked here is far outside the physical progression range.

---

## 7. Sharpened remaining M1 low-shared-conductor core

After G615, a successor theorem on the Route267 complement may be restricted to the following substantially cleaner component:

\[
\boxed{
|j_1-j_2|=K^{1-o(1)},
}
\]

\[
\boxed{
(d_1,d_2)<K^\gamma,
\qquad
[d_1,d_2]\gg Q^2K^{-\gamma-o(1)},
}
\]

\[
\boxed{
(b_i,q_i)=1,
\qquad
(b_1,d_2)=(b_2,d_1)=1,
}
\]

with no non-target-forced shared semiprime prime and

\[
\boxed{
(q_2p_1,q_1p_2)\le K^{\gamma+o(1)}.
}
\]

The physical `mu(q_1)mu(q_2)` signs, fixed target `N`, exact determinant, and true centered `beta_K` coefficient all remain.

No current theorem checked in G615 gives a fixed `K`-power saving on this final cross-coprime core. The clean theorem target is still

\[
\boxed{
\mathcal M_{\rm core}
\ll
A_0R K^{2-\delta}N^{o(1)}
}
\tag{615.12}
\]

for some fixed `delta>0`.

The remaining obstruction is no longer a shared-conductor graph, a small-`Delta` sector, a semiprime/conductor collision, a hidden coefficient gcd, or an individual CRT-completion issue. It is a genuine **large-separation, almost-coprime-conductor, cross-unit centered semiprime/Möbius covariance** problem.

---

## 8. Exact checker

`outputs/G615/CHECKER.py` verifies exact finite algebra and exponent bookkeeping. Final output before freeze:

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

---

## 9. Claim classification

| Claim | G615 status |
|---|---|
| Route267 high-shared-conductor `K^-gamma` deletion | **candidate only / not promoted** |
| short `Delta<=K^(1-eta)` component | **proved component lemma** |
| cross-conductor semiprime overlap | **proved component lemma, `K^(-1+o(1))` gain** |
| centered restoration of cross-overlap split | **proved algebraic decomposition** |
| remaining cross-unit condition | **proved structural reduction** |
| coefficient gcd `(q2 p1,q1 p2)=(q1,q2)` on disjoint-prime core | **proved lemma** |
| coefficient gcd `<=K^(gamma+o(1))` | **proved from formal low-shared-conductor component** |
| pairwise CRT square-root completion | **quantitative no-go for that mechanism** |
| Blomer--Milićević progression-Kuznetsov attachment | **primary-source no-match** |
| whole Route267 low-shared-conductor complement | **OPEN** |
| M1 | **OPEN** |
| binary Goldbach | **OPEN** |

## Parent-facing statement

G615 does not close M1, but it removes two additional pieces of the candidate Route267 complement without using a new analytic theorem. Short affine separations already cost their own cardinality, and any physical semiprime factor that lands in the opposite near-full conductor forces a one-`k` incidence because both semiprime factors are much larger than the whole `K`-box. The latter gives a full `K^{-1+o(1)}` mean-square gain.

The remaining semiprime-dependent packet is cross-unit with respect to both near-full conductors, has only small coefficient gcd, and may be restricted to near-maximal `j` separation. Naive CRT/spectral completion remains vastly too long, and the primary Blomer--Milićević progression-Kuznetsov theorem misses the actual affine progression step by exponent `31/48` in `Q`.

\[
\boxed{\textbf{M1 remains OPEN. Goldbach remains OPEN.}}
\]
