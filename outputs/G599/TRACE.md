# G599 TRACE — M1 near-full cross-modulus root-number covariance attack

Date: 2026-08-31 local (+08:00)  
Durable child: `goldbach-g599-260831`  
Logical session: `s_ac7a1993d052d48b09a8c306`

## 0. Protocol and scope

Task: attack the hostile-certified Route248/254 near-full M1 survivor

\[
R=QK^{-o(1)},\qquad S=e=K^{o(1)}
\]

using genuinely cross-modulus structure after G585 proved that near-full conductors do not repeat across `j` and primitive characters are constant along `k`.

Constraints obeyed:

- fixed adversarial even target `N` throughout;
- no target averaging used positively;
- physical Möbius/kappa signs preserved until a selected component was isolated;
- no cancellation claimed after a global positive norm erased a sign;
- no Lean/lake;
- no push;
- writes confined to `outputs/G599`.

Unlike G522, G599 has no blind sibling fence and requires no provisional freeze.

## 1. Durable session and binding

Started new Local Shell logical session

` s_ac7a1993d052d48b09a8c306 `

in Goal mode with steps bind/read/analyze/write/verify.

Bound the exact durable child by the repository-local LWS entry point:

```text
goldbach-g599-260831 session=s_ac7a1993d052d48b09a8c306
```

The task packet is `tasks/G599.md`.

## 2. Project-source provenance

Exact SHA-256 values read before finalization:

```text
00_RESEARCH_PROTOCOL.md
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3

tasks/G599.md
0D306214B3FE628E60FAD1339ED6BD54EC387D9A1DE1592FEBC14990A233E12A

synthesis/PARENT_ROUTE_248_hostile_certified_M1_joint_conductor_determinant_top_face.md
FD55E48003AAF71CF09E69DB3B1A6BF1E1FCA1CF076762647FA4A9B7274D6989

synthesis/PARENT_ROUTE_254_hostile_certified_M1_factor_size_nonunit_overlap.md
44161D08DB262093E39BDC27FBDD59910ABF0903A92FA84E224977EB3447E6C4

outputs/G585/RESULT.md
D5665D91B1D41A0E74A533B1B2AD445D16563226F4E64F02F97FC08C02256E09

outputs/G585/TRACE.md
D9A1BC374A2280C1BBD304ED9F2C54E7A3E40195B61C0D43BD15D89FC364077E

outputs/G563/RESULT.md
584A9B3E454E69F7D3DEFA759B10C93EE956BCBA56C5F4DC1D016CA558A6BD36

outputs/G576/RESULT.md
AB2546013A3B4FA0A6A23F3A67309AA2AD9BF42E67F0877B5590ED47F5CB4764

outputs/G514/RESULT.md
3AAE7CB86F0C85BCD28249205529C1BDAA50A2BABACDADE41E0D89230D279BB6

outputs/G531/RESULT.md
9BD24833172934F394E5147C90F504B86B517BAEC71332EA3088E487EEE21497
```

The main inherited facts used in the new proof are:

1. determinant-top affine grid
   \[
   q_j=q_0+a_0j,\qquad b_{j,k}=B_j+q_jk;
   \]
2. top-face unit relation `(a0,q_j)=1`;
3. `J_e~Ke` and fixed-`e` outer-state count `AR/e^2`;
4. near-full conductors `d|q`, `q/d=K^o(1)`;
5. exact positive conductor partition
   \[
   w_q(d)=d\phi^*(d)/\phi(q)^2,\quad \sum_{d|q}w_q(d)=1;
   \]
6. G585 no-repeat of one near-full conductor across distinct `j`;
7. G585 exact `k`-constancy of characters modulo `d|q_j`;
8. true semiprime coefficient is divisor/log bounded pointwise;
9. determinant difference
   \[
   q_{j_1}b_{j_2,k}-q_{j_2}b_{j_1,k}=(N/e)(j_1-j_2).
   \]

## 3. First mechanism tests

### 3.1 Same-character orthogonality

Immediately rejected as already empty by G585: one near-full conductor occurs at at most one `j`, while characters are constant in `k`.

### 3.2 Pair root-number orthogonality

The full primitive family at each physical modulus exactly reassembles to the scalar top-face conductor coefficient. Therefore a double character sum at fixed `(q1,q2)` factorizes into the product of the two one-modulus exact reassemblies. No free second orthogonality appears merely by pairing root numbers.

This does not rule out a new theorem that couples root numbers with the semiprime/determinant coefficient before reassembly; it only rules out treating the two primitive families independently.

### 3.3 CRT pair conductors

For distinct near-full conductors `d1,d2`, a naive CRT merger has modulus `[d1,d2]`. This prompted an exact audit of `(d1,d2)` rather than assuming the merged modulus is generic.

That audit produced the positive G599 result.

## 4. New exact affine gcd identity

For `j2=j1+Delta`,

\[
q_{j_2}-q_{j_1}=a_0\Delta.
\]

Since `(a0,q_{j1})=1`,

\[
(q_{j_1},q_{j_2})=(q_{j_1},a_0\Delta)=(q_{j_1},\Delta).
\]

Thus

\[
\boxed{(q_{j_1},q_{j_2})=(q_{j_1},j_2-j_1).}
\]

This is algebraic and exact. It immediately implies that every off-diagonal common modulus/conductor divisor is at most `Ke=K^(1+o(1))`.

## 5. Sparse high-gcd conductor graph

For threshold `D`, expand the two nonnegative near-full conductor partitions and keep only states with `(d1,d2)>=D`.

Because `di|qi`, such a state can occur only if `(q1,q2)>=D`.

Fix `j1`. If `(q_j1,q_j2)>=D`, set `g=(q_j1,j2-j1)`. Then `g|q_j1`, `g>=D`, and `g|(j2-j1)`. Therefore

\[
\#j_2
\le
\sum_{\substack{g|q_{j_1}\\D\le g\ll J_e}}O(J_e/g)
\ll J_eD^{-1}\tau(q_{j_1}).
\]

Since `tau(q)=N^o(1)`, the graph degree is

\[
\deg_D(j)\ll J_eD^{-1}N^{o(1)}.
\]

Fixed-`e` restoration uses

\[
\#\text{outer states}\ll AR/e^2,
\qquad J_e\asymp Ke.
\]

Hence the off-diagonal selected component is

\[
\ll (AR/e^2)J_e(J_e/D)N^{o(1)}
=ARK^2D^{-1}N^{o(1)}.
\]

The diagonal is at most `ARK/e*N^o(1)`.

For `D=K^gamma`, `0<gamma<1`, this yields

\[
\boxed{
\mathcal M_{share\ge K^\gamma}
\ll ARK^{2-\gamma+o(1)}.
}
\]

This is the new positive component theorem.

## 6. Why the positive bound is sign-safe

The high-gcd selection is made after expanding the exact positive conductor partition on each physical modulus but before bounding the selected quadratic-form sub-sum.

The physical factor `mu(q1)mu(q2)` remains present through the selection. The eventual absolute estimate does not claim sign cancellation; it pays the number of allowed selected physical pair states. Thus no cancellation is manufactured after a positive norm has erased the sign.

The same estimate also applies to the uncentered true semiprime coefficient. For the natural scalar/profile centering used in G563/G585, both `beta_K` and its chosen scalar mean are `N^o(1)` pointwise, so the centered coefficient is also `N^o(1)`. No smallness of the centered fluctuation is assumed.

## 7. Low-gcd complement

If `(d1,d2)<K^gamma` and `d_i=q_i/S_i`, `S_i=K^o(1)`, then the natural simultaneous CRT modulus satisfies

\[
[d_1,d_2]\gg Q^2K^{-\gamma-o(1)}.
\]

Hostile pre-freeze check: I initially considered calling this the conductor of a product character. That wording is not appropriate for the physical covariance, because the two primitive characters are evaluated at **different affine forms**. The final RESULT therefore uses only the exact statement that `[d1,d2]` is the common modulus for the pair of residue systems and makes no auxiliary product-character conductor claim.

Each physical character is exactly constant in `k`, so simultaneous CRT encoding does not produce a character sum of length `K`.

As a calibration for naive simultaneous completion, the square root of the CRT modulus is

\[
\gg QK^{-\gamma/2-o(1)}.
\]

With `K<=N^(1/12+o(1))`, this exceeds `K` by a fixed `N` power for every fixed `0<gamma<1`.

Conclusion: naive CRT completion cannot use the short `j,k` geometry. The remaining theorem must average different moduli together with the determinant/semiprime coefficients.

## 8. Finite diagnostics

Created `checker.py` under `outputs/G599`.

The first run attempted to import `sympy` only for a convenience divisor-count function and failed because that package is not installed in the Local Shell worker environment. No project file was affected by that failed diagnostic.

The checker was rewritten using elementary trial division only. Final output preserved in `checker.out`:

```text
PASS affine gcd/degree: q0=101, a0=210, J=80, D=5, max_ratio=0.0469
PASS affine gcd/degree: q0=211, a0=330, J=100, D=10, max_ratio=0.1000
PASS affine gcd/degree: q0=1009, a0=2310, J=120, D=12, max_ratio=0.1125
PASS BM progression-scale ledger: 3/16 vs 5/6
PASS CRT square-root gap gamma= 1/10 N-exponent >= 33/80
PASS CRT square-root gap gamma= 1/2 N-exponent >= 19/48
PASS CRT square-root gap gamma= 9/10 N-exponent >= 91/240
ALL G599 DIAGNOSTIC CHECKS PASS
```

Finite checks are diagnostics only.

## 9. Primary literature audit

No external theorem is used positively in the new graph lemma. All positive mathematics is algebraic/project-internal plus the standard divisor bound.

Two primary papers were nevertheless read directly and then preserved locally under `outputs/G599/sources/`.

### Blomer--Milićević 2015

V. Blomer and D. Milićević, *Kloosterman sums in residue classes*, JEMS 17 (2015), DOI `10.4171/JEMS/498`.

Local file:

`outputs/G599/sources/blomer_milicevic_kloosterman_residue_classes.pdf`

SHA-256:

`4BF4FD5B1AD7BACE5E168B67CFA34689F621AE2FFE9EE0FBE8CF5369F7D44F27`

Directly checked Theorem 1 and Corollary 2. With current `theta=7/64`, their progression-modulus nontriviality condition is

\[
\mathfrak q\ll X^{3/16-\varepsilon}.
\]

For the G599 affine modulus row, `X~Q` but

\[
\mathfrak q=a_0\asymp Q/(Ke)\gg Q^{5/6-o(1)}.
\]

Even `theta=0` would give only the `X^(1/3)` range. The scale is therefore grossly mismatched. In addition, the literal theorem does not accept the complete linked `mu(q_j)`/centered-semiprime coefficient array.

### Baier 2006

S. Baier, *On the large sieve with sparse sets of moduli*, J. Ramanujan Math. Soc. 21 (2006), arXiv:math/0512228.

Local file:

`outputs/G599/sources/baier_sparse_large_sieve.pdf`

SHA-256:

`DFAF18B5ED2C57F5EE1F0CCEBF35C44CFF67A54B24848C670CEB1E1FF7F6FB2B`

Directly checked the general `A_t(u,k,l)` concentration theorem and its simplified well-distributed-set corollary. It is not a theorem that gains solely because the set has `K` elements. The G599 row is itself a highly structured arithmetic progression and carries linked modulus-dependent coefficients; no source-legal `K^-delta` insertion was found.

### Other current comparisons

The project already contains direct source audits of Bettin--Chandee, Blomer--Risager--Shparlinski, Blomer--Pascadi/Pascadi, ABL/Kuznetsov and related 2025--26 complete-Kloosterman interfaces in G514/G533/G548/G549. G599 checked their conclusions against the new low-gcd split. None becomes a literal low-gcd/high-lcm theorem after the split.

No withdrawn/corrected source is used positively.

## 10. Literature-search note

A current web search through 2026 was also made for:

- root-number/Gauss-sum correlations across varying Dirichlet conductors;
- sparse-modulus character/large-sieve theorems;
- Kloosterman sums in residue classes;
- modern varying-modulus complete-Kloosterman estimates.

The directly relevant root-number equidistribution results found average characters inside one conductor, not a no-repeat chain of different near-full conductors. This is the wrong orthogonality direction for G599.

No current printed theorem was found that simultaneously accepts:

1. the `Ke`-long affine chain of distinct near-full conductors;
2. the physical `mu(q_j)` sign;
3. the centered true two-prime coefficient;
4. the exact fixed determinant relation;
5. and returns a fixed `K` power on the low-gcd/high-lcm graph.

This is a literature/interface observation, not an impossibility theorem.

## 11. Final mathematical classification

- affine modulus gcd identity: **proved_lemma**;
- high-gcd conductor graph degree: **proved_lemma**;
- `K^-gamma` high-shared-conductor pair deletion: **proved component bound**;
- low-gcd lcm lower bound: **proved_lemma**;
- ordinary same-character orthogonality: **empty by hostile-certified G585**;
- root-number pairing after independent primitive reassembly: **no free gain**;
- CRT pair completion: **scale/interface no-go, not a universal impossibility theorem**;
- full low-gcd cross-modulus centered covariance: **OPEN**;
- M1: **OPEN**;
- Goldbach: **OPEN**.

## 12. Output files before freeze

Task-owned files:

- `outputs/G599/RESULT.md`
- `outputs/G599/TRACE.md`
- `outputs/G599/checker.py`
- `outputs/G599/checker.out`
- `outputs/G599/sources/baier_sparse_large_sieve.pdf`
- `outputs/G599/sources/blomer_milicevic_kloosterman_residue_classes.pdf`

Final completion record:

- `RESULT.md` frozen read-only.
- Frozen RESULT SHA-256: `C82BCDD43CCFFDFE3D6B2F8A0611E375BEDA7614E66A5AFD582CF4C0F849F061`.
- `RESULT.sha256` matches the frozen file.
- `git diff --check -- outputs/G599`: clean.
- secret scan: no findings.
- durable child `goldbach-g599-260831`: `completed` with completion ref `sha256:C82BCDD43CCFFDFE3D6B2F8A0611E375BEDA7614E66A5AFD582CF4C0F849F061`.
- no Lean/lake; no push.
