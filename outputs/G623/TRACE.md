# G623 TRACE — hostile algebra/source audit of G615 M1 cross-unit cleanup

Date: 2026-08-31 (+08:00)
Durable child: `goldbach-g623-260831`
Logical session: `s_3b972f08f53fd0c45fd9d535`
Write scope: `outputs/G623/` only
Final mathematical verdict: **PASS WITH ONE PROVENANCE/STRUCTURAL REPAIR**

## 0. Protocol and setup

Read:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G623.md`, SHA-256 `68684d72446d359262632f6e6c0491c440e6cf5c96c2488e8e0194d8a86429c5`.

A fresh Local Shell durable logical session was started in Goal mode and bound successfully:

`goldbach-g623-260831 session=s_3b972f08f53fd0c45fd9d535`.

Hard constraints retained throughout:

- fixed adversarial even `N`; no target average;
- preserve physical `mu(q)` signs and exact `beta_K` factorization until a selected component is isolated;
- do not reuse a sign after a positive norm/absolute value has erased it;
- only positive external theorem claims may rely on directly read primary sources;
- no Lean/lake; no push;
- all writes confined to `outputs/G623`.

No installed mathematical Agent Skill was available; the only listed skill was unrelated Chinese writing guidance, so it was not loaded.

## 1. Project inputs independently read

Required G615:

- `outputs/G615/RESULT.md`, current file SHA-256 `3f8106896989a3d32e21865ca7ecc2013993a89c60b2a226811da57959a7f823`;
- `outputs/G615/TRACE.md`, SHA-256 `6f98de9716c159af2354d7586384fda1ab447aed24e70f73e6dfd8fbe98ce7ef`.

Certified ancestry:

- Route244 `PARENT_ROUTE_244_hostile_certified_M1_high_R_affine_grid_reduction.md`, SHA `02bccfc0d6d082e06c55a4e7ad0debe6159d787e2c27cc91bc4f44001c4fe6d1`;
- Route248 `PARENT_ROUTE_248_hostile_certified_M1_joint_conductor_determinant_top_face.md`, SHA `fd55e48003aaf71cf09e69db3b1a6bf1e1fca1cf076762647fa4a9b7274d6989`;
- Route254 `PARENT_ROUTE_254_hostile_certified_M1_factor_size_nonunit_overlap.md`, SHA `44161d08db262093e39bdc27fbdd59910abf0903a92fa84e224977eb3447e6c4`;
- Route277 `PARENT_ROUTE_277_hostile_certified_M1_high_shared_conductor_graph.md`, SHA `414786ea68f74155bcb7e24ec88a52181aa80c62cf22a4fdf6df5146d669dc44`.

Supporting hostile/project evidence independently re-read:

- G563 RESULT, SHA `584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36`;
- G576 RESULT, SHA `ab2546013a3b4fa0a6a23f3a67309aa2ad9bf42e67f0877b5590ed47f5cb4764`;
- G599 RESULT, SHA `c82bcdd43ccffdfe3d6b2f8a0611e375beda7614e66a5afd582cf4c0f849f061`.

An important status update relative to the wording inside G615 is that Route277 is now hostile-certified after G599/G606/G607. Therefore the low-shared-conductor split used as only a candidate premise by G615 is a certified parent input for G623.

## 2. Reconstructed exact packet

Put

\[
Q=N^{1/2},\qquad A=Q/K.
\]

On a determinant gcd fiber

\[
e=(a,r),\quad a=ea_0,\quad r=er_0,\quad N=eN_0,
\]

the affine rectangle is

\[
q_j=q_0+a_0j,
\qquad
b_{j,k}=B_j+q_jk.
\tag{2.1}
\]

Certified lengths/counts are

\[
J_e\asymp Ke,
\qquad
K_R\asymp RK/Q,
\tag{2.2}
\]

\[
\#\{(a_0,c_0,k)\}_e\ll AR/e^2\,N^{o(1)},
\tag{2.3}
\]

and hence

\[
\#\{(a_0,c_0)\}_e\ll A^2/e^2\,N^{o(1)},
\tag{2.4}
\]

using `A^2 K_R=AR`.

The fixed-power-critical collar is

\[
R=QK^{-o(1)},\qquad e=K^{o(1)},\qquad K_R=K^{1-o(1)}.
\tag{2.5}
\]

The critical trivial centered mean-square is

\[
ARK^2N^{o(1)}.
\tag{2.6}
\]

For two physical row indices,

\[
q_{j_2}b_{j_1,k}-q_{j_1}b_{j_2,k}=N_0(j_2-j_1).
\tag{2.7}
\]

Route248/G585 supplies `(a_0,q_j)=1` on the maintained top unit packet. Route277 therefore gives the exact off-diagonal modulus gcd identity

\[
(q_{j_1},q_{j_2})=(q_{j_1},j_2-j_1).
\tag{2.8}
\]

The near-full primitive conductor states are

\[
d_i|q_i,\qquad S_i=q_i/d_i=K^{o(1)},
\]

with positive partition

\[
w_q(d)=d\phi^*(d)/\phi(q)^2,\qquad \sum_{d|q}w_q(d)=1.
\tag{2.9}
\]

After Route277, for fixed `0<gamma<1` the live low-shared complement may impose

\[
(d_1,d_2)<K^\gamma,
\qquad
(q_1,q_2)<K^{\gamma+o(1)},
\]

and

\[
[d_1,d_2],[q_1,q_2]\gg Q^2K^{-\gamma-o(1)}.
\tag{2.10}
\]

## 3. Hostile factor-size check

The true coefficient is

\[
\beta_K(b)=\sum_{pt=b}\omega_P(p)\omega_{T_1}(t).
\tag{3.1}
\]

G576 repairs G563's initial one-face calculation to the full strict M1 polytope and hostile-certifies

\[
P/K^2\ge N^{1/6+\eta_P},
\qquad
T_1/K^2\ge N^{1/12+\eta_T}
\tag{3.2}
\]

on every compact strict cell. Thus each physical prime factor `ell` satisfies

\[
ell>K^2N^\eta.
\tag{3.3}
\]

All factor-size comparisons used in G615 therefore pass:

- `ell>K_R` on the top collar;
- `ell>Ke` for hard `e=K^o`;
- `ell>S_i`;
- `ell>K^gamma S_1S_2` after shrinking fixed margins if needed.

A fixed integer `d<=Q` contains only `O(1)` divisors in either physical prime window: each such prime is at least `N^c` for a cell-dependent fixed `c>0`. The internal semiprime factorization multiplicity is at worst divisor-bounded `N^{o(1)}`.

Classification: **hostile-certified input / PASS**.

## 4. Short-Delta count

Let `Delta=j_2-j_1`. Restrict to

\[
0<|\Delta|\le K^{1-\eta}
\]

for fixed `eta>0`. A fixed `e` layer has:

- `AR/e^2` outer `(a_0,c_0,k)` states;
- `Ke` choices for `j_1`;
- at most `K^(1-eta)` choices for `Delta`.

Pointwise coefficient/smooth/conductor weights cost `N^{o(1)}`. Therefore

\[
\mathcal M_{short,e}
\ll
\frac{AR}{e^2}(Ke)K^{1-\eta}N^{o(1)}
=
\frac{ARK^{2-\eta}}{e}N^{o(1)}.
\tag{4.1}
\]

Hard `e` restoration is subpower, so

\[
\mathcal M_{short}\ll ARK^{2-\eta}N^{o(1)}.
\tag{4.2}
\]

No theorem or sign is used.

Guardrail: the exact row length is `Ke`. Thus `|Delta|=K^(1-o(1))` should be read on the hard `e=K^o` family; if the full row length is the normalization, use `(Ke)^(1-o(1))`. This is a wording precision, not a mathematical failure.

Classification: **PASS / proved component count**.

## 5. Cross-conductor incidence

Suppose a physical prime `ell` from `b_1` divides the opposite near-full conductor `d_2`.

On the own-unit packet `(q_1,b_1)=1`, immediately `(q_1,ell)=1`.

There is also a Route277-only proof: `ell>K^gamma`, so low shared conductor excludes `ell|d_1`; and `ell>S_1`, so `ell` cannot divide `S_1`. Hence again `(q_1,ell)=1`.

Thus

\[
B_{j_1}+q_{j_1}k\equiv0\pmod\ell
\]

selects one residue class modulo `ell`. Since `ell>K_R`, there is at most one physical `k`.

Likewise, if a physical `ell` divides `q_2=d_2S_2`, then `ell>S_2` forces `ell|d_2`; it is genuinely a conductor hit.

Classification: **PASS / proved lemma**.

## 6. Exact centered coefficient audit

Write

\[
\beta_i=\beta_i^\perp+\beta_i^\times,
\]

where `beta_i^times` retains precisely physical factorizations whose product hits the opposite conductor. Then

\[
\beta_i^\circ=\beta_i-\lambda_K
=(\beta_i^\perp-\lambda_K)+\beta_i^\times.
\tag{6.1}
\]

Put `A_i=beta_i^perp-lambda_K`, `X_i=beta_i^times`. The exact product is

\[
(A_1+X_1)(\overline{A_2}+\overline{X_2})
=A_1\overline{A_2}+X_1\overline{A_2}+A_1\overline{X_2}+X_1\overline{X_2}.
\tag{6.2}
\]

Every term containing an `X_i` is supported where that physical cross event occurs. Hence the one-`k` incidence applies before absolute bounding. The other factor is pointwise `N^{o(1)}`; `lambda_K` is merely a scalar factor and cannot change the support.

The `A_1 overline{A_2}` term remains untouched. No pointwise smallness of the centered coefficient is assumed.

This directly checks the central G623 task question.

Classification: **PASS / exact algebra**.

## 7. Restoration count

Instead of the `(a_0,c_0,k)` count, use the exact rectangle without `k`:

\[
\#(a_0,c_0)_e\ll A^2/e^2.
\]

Then pay the full ordered pair of physical row indices `(Ke)^2`. The selected cross prime contributes only `N^{o(1)}` possibilities, and one-k support supplies no `K_R` factor. Hence

\[
\frac{A^2}{e^2}(Ke)^2N^{o(1)}=A^2K^2N^{o(1)}.
\tag{7.1}
\]

Conductor states do not multiply this by a polynomial factor because their positive weights form pointwise partitions. `e`, inducing cofactor, dyadic and smooth restorations remain `N^{o(1)}` on the certified hard packet.

Compare to critical scale:

\[
\frac{A^2K^2}{ARK^2}=A/R=Q/(RK)=K_R^{-1}.
\tag{7.2}
\]

Therefore

\[
\mathcal M_{cross}\ll ARK^2K_R^{-1}N^{o(1)}
=ARK^{1+o(1)}N^{o(1)}.
\tag{7.3}
\]

No missing `#d`, `#ell`, `#factorization`, `#j`, or `#k` polynomial restoration was found.

Classification: **PASS**.

## 8. Sign discipline

The cross-conductor selector is imposed while the physical pair sign `mu(q_1)mu(q_2)` and positive conductor state expansion are explicit. Only after selecting the cross event is that component bounded by absolute incidence count. No physical sign is subsequently reused for cancellation.

The short-Delta deletion is likewise a direct absolute component count and claims no Möbius cancellation.

Classification: **PASS**.

## 9. Provenance failure found: shared b1-b2 prime

G615 invokes an “already-certified removal/target-forcing of shared semiprime-prime diagonals” and later says G576 shows that a shared physical prime between `b_1,b_2` is target-forced and sparse.

A direct search/read of G576 RESULT and TRACE found no such lemma. G576 proves:

- `q_j`--`b_j` common primes are target-forced;
- the unqualified fixed-`k` one-`j` statement needs an exceptional `ell|r_k,N` column split.

These are not a proof that `b_1,b_2` sharing a physical prime is target-forced.

Thus the G615 attribution is unsupported.

Classification: **FAIL AS ATTRIBUTION / REPAIR REQUIRED**.

## 10. Direct repair of the shared b1-b2 prime sector

Suppose `j_1!=j_2` and a physical prime `ell` divides both actual semiprime values:

\[
ell|b_1,\qquad ell|b_2.
\]

The determinant (2.7) gives

\[
ell|N_0\Delta.
\tag{10.1}
\]

But on hard cells

\[
|\Delta|\ll Ke=K^{1+o(1)},
\]

whereas

\[
ell>K^2N^\eta.
\]

So `ell>|Delta|` for large `N`; since `Delta!=0`, a prime `ell` cannot divide `Delta`. Therefore

\[
\boxed{ell|N_0.}
\tag{10.2}
\]

There are only `O(1)` target prime choices in a fixed positive-power physical prime window.

For fixed `(a_0,c_0,j_1,j_2,ell)`, own unit gives `(q_1,ell)=1`; then `ell|b_{j_1,k}` selects one `k mod ell`, and `ell>K_R` gives at most one physical `k`.

Restoration is identical to Section 7:

\[
\mathcal M_{shared-prime}\ll A^2K^2N^{o(1)}
=ARK^2K_R^{-1}N^{o(1)}.
\tag{10.3}
\]

Therefore the sector really is subcritical, but the valid proof is the new direct G623 lemma rather than an inherited G576 statement.

Classification: **proved component repair**.

## 11. Cross-unit upgrade

After Route254 own-unit deletion and G615 cross-conductor deletion, each physical factor of `b_1` is coprime to `d_2`, and each factor of `b_2` is coprime to `d_1`.

Every physical factor exceeds `S_i`, so no such prime can divide the opposite inducing cofactor. Therefore on actual semiprime terms the residual packet satisfies

\[
(b_1,q_1)=(b_2,q_2)=(b_1,q_2)=(b_2,q_1)=1.
\tag{11.1}
\]

After Section 10 the two semiprime values may also be assumed to have no shared physical prime.

Classification: **PASS after repair**.

## 12. Coefficient gcd identity

Open one selected physical prime on each side:

\[
b_i=p_it_i.
\]

On the repaired residual packet,

\[
(p_1,q_1q_2)=(p_2,q_1q_2)=1,
\qquad p_1\ne p_2.
\tag{12.1}
\]

Then prime valuations show exactly

\[
\boxed{(q_2p_1,q_1p_2)=(q_1,q_2).}
\tag{12.2}
\]

Indeed any additional common prime would force `p_1|q_1p_2` or `p_2|q_2p_1`, contradicting (12.1).

Using `q_i=d_iS_i`,

\[
(q_1,q_2)\le(d_1,d_2)S_1S_2\le K^{\gamma+o(1)}.
\tag{12.3}
\]

Thus the G615 coefficient-gcd conclusion is valid once the unsupported shared-prime premise is repaired.

For

\[
q_2p_1t_1-q_1p_2t_2=N_0\Delta,
\]

fixed `(p_1,p_2)` solutions have steps

\[
q_1p_2/g,\qquad q_2p_1/g,\qquad g=(q_1,q_2),
\]

which are `>>QP K^{-gamma-o(1)}`. By `PT_1=QK` and the factor-size bounds, these exceed the full `T_1` window by a fixed power. Hence fixed prime pairs support at most one complementary pair. This remains structural only; summing all prime pairs does not automatically give a K-saving.

Classification: **PASS after repair**.

## 13. Primary-source audit: Blomer--Milicevic

Direct primary PDF:

V. Blomer and D. Milicevic, *Kloosterman sums in residue classes*, JEMS 17 (2015), 51--69.

Local inherited PDF SHA-256:

`4BF4FD5B1AD7BACE5E168B67CFA34689F621AE2FFE9EE0FBE8CF5369F7D44F27`.

A child-owned text extraction is `sources/blomer_milicevic.txt`, SHA `741bf90fd23de08798e4dc0f3d442ed285cc2330cd72b4df18eea759c6b8500a`.

Theorem 1 treats complete Kloosterman sums against an arithmetic weight on the modulus. Corollary 2 specializes to moduli `c` in one primitive residue class modulo a progression modulus `q`. With admissible Ramanujan exponent `theta=7/64`, the source states nontriviality for fixed `m,n` only for

\[
q\ll X^{(1-4\theta)/3-\varepsilon}=X^{3/16-\varepsilon}.
\]

The M1 affine family has `X~Q` and step

\[
a_0\asymp Q/(Ke)\gg Q^{5/6-o(1)}.
\]

The exact exponent mismatch is

\[
5/6-3/16=31/48.
\]

Even `theta=0` only reaches exponent `1/3`.

Moreover the theorem controls complete Kloosterman sums, not the full linked centered semiprime/Möbius covariance.

Classification: **primary-source NO MATCH; G615 calibration passes**.

## 14. Current 2025--26 fixed-modulus Kloosterman technology

To ensure the negative theorem-interface statement was not stale, three current primary preprints/papers were downloaded and read directly.

### 14.1 Pascadi

A. Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman sums*, arXiv:2511.08445.

Cached PDF: `sources/pascadi_2511.08445.pdf`, SHA
`88F94994462840E2B03BD9CEA38776FA3B65D1023DC6DFE00475BB1FCEB47E8E`.

Theorem 1.1 gives a general bilinear bound for a fixed modulus `c`, with arbitrary sequences in intervals up to `c^(1/2+o(1))`. Theorem 1.2 exploits a factorization of that fixed `c`. Corollary 1.4/7.9 averages moduli `c` under the divisibility condition `q|c`, not a sparse affine residue progression `c=q_0+a_0j`.

No literal M1 attachment found.

### 14.2 Milicevic--Qin--Wu

D. Milicevic, X. Qin, X. Wu, *Bilinear forms with Kloosterman sums*, arXiv:2511.07550.

Cached PDF: `sources/mqw_2511.07550.pdf`, SHA
`F53A2EF9040B1C6573A2290B372A0FE9C4FEFDA61882281CA6CE4EE90FC163C6`.

Theorem 1.1 gives power-saving bilinear estimates uniformly for all arithmetic types of a fixed modulus `q`, under explicit length conditions. It is not an affine varying-modulus theorem and does not accept the linked `mu(q_1)mu(q_2)` centered semiprime determinant packet as stated.

No literal M1 attachment found.

### 14.3 Blomer--Pascadi July 2026

V. Blomer and A. Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311.

Cached PDF: `sources/blomer_pascadi_2607.24311.pdf`, SHA
`D2E5B377F427390E55B8B24917BC9712C220F037BFEC295CCAE882D1A6C76F5A`.

Theorem 1.1 is again a fixed-modulus theorem with arbitrary bilinear sequences; at the critical square-root-length scale it saves `c^(-1/32+o(1))`. This materially improves fixed-modulus technology but does not average the sparse affine modulus chain.

Thus the modern literature picture is sharper than G615's single Blomer--Milicevic comparison, but the conclusion is unchanged: the missing input is genuinely cross-modulus / sparse-affine, not merely a stronger fixed-modulus bilinear Kloosterman estimate.

Classification: **NO LITERAL MATCH**.

## 15. Diagnostic checker

`outputs/G623/CHECKER.py` is diagnostic only. It checks:

- BM exponent `(1-4*(7/64))/3=3/16` and physical gap `31/48`;
- one-k support for an invertible affine congruence in an interval shorter than the physical prime;
- shared-prime target-forcing algebra;
- coefficient gcd identity on representative exact coprime states;
- restoration identity and ratio `K_R^-1`.

Output:

```text
BM_progression_exponent=3/16 affine_step_min=5/6 gap=31/48
cross_conductor_one_k=PASS
shared_prime_target_forcing_algebra=PASS
coefficient_gcd_identity=PASS
restoration_ratio=K_R^-1 PASS
checks=PASS (diagnostic only)
```

Finite checks are not proof of any infinite analytic estimate.

## 16. Final survivor theorem

After the G623 repair, a safe successor may impose, for fixed `0<gamma<1`:

1. large affine separation: for every fixed `eta>0`,
   `|j_1-j_2|>K^(1-eta)`;
2. low shared conductor and huge lcm:
   `(d_1,d_2)<K^gamma`, `[d_1,d_2]>>Q^2K^(-gamma-o(1))`;
3. own and opposite unit conditions:
   `(b_i,q_i)=1` and `(b_1,q_2)=(b_2,q_1)=1`;
4. no shared physical semiprime prime;
5. after opening one prime per side,
   `(q_2p_1,q_1p_2)=(q_1,q_2)<=K^(gamma+o(1))`.

The fixed adversarial target, physical Möbius signs, exact determinant, true centered semiprime coefficient, and positive conductor weights remain.

A clean sufficient theorem remains

\[
\mathcal M_{core}\ll ARK^{2-\delta}N^{o(1)}
\]

for any fixed `delta>0`.

The theorem must genuinely see the sparse affine family of varying moduli and the determinant-linked semiprime/Mobius coefficient together. Current checked fixed-modulus bilinear Kloosterman bounds do not state this.

## 17. Final classification checkpoint

- G615 short-Delta deletion: **PASS**.
- G615 cross-conductor semiprime one-k deletion: **PASS**.
- exact centered-product support claim: **PASS**.
- full cross incidence restoration: **PASS**.
- factor-size lower bounds: **PASS, hostile-certified ancestry**.
- physical modulus/conductor coprimality needed for cross hit: **PASS**, with both own-unit and Route277 low-share proofs.
- attribution “G576 deletes shared b1,b2 prime”: **FAIL / provenance repair required**.
- actual shared b1,b2 prime deletion: **PROVED in G623**.
- coefficient gcd identity after repair: **PASS**.
- fixed-pair uniqueness: **PASS / structural only**.
- BM progression Kuznetsov: **NO MATCH**.
- Pascadi/MQW/Blomer-Pascadi current fixed-modulus bilinear results: **NO LITERAL CROSS-MODULUS MATCH**.
- whole M1: **OPEN**.
- Goldbach: **OPEN**.

No Lean/lake. No push.
