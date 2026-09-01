# G738 RESULT — M1 determinant-local arithmetic main plus centered four-structure covariance

Date: 2026-09-01
Durable child: `goldbach-g738-260831`
Logical session: `s_9a3b09e9d9f3e72dc1e79868`

## Verdict

**PROVED NEW DETERMINANT-LOCAL NORMAL FORMS + FIXED-POWER RAMANUJAN-TAIL DELETION; TWO FIXED-POWER GATES REMAIN OPEN.**

G738 does **not** prove the final M1 covariance estimate, does not delete all of M1, and does not prove binary Goldbach.

The main new conclusions are:

1. On the hostile-certified low-excess, fully prime-separated M1 core, the determinant-local singular kernel depends only on the separated cofactor `D_*`; the already-isolated slope/excess primes contribute local factor `1`.
2. Scalar semiprime centering removes only the independent `r=1` Ramanujan mode. Any genuine prime-product major-arc theorem consistent with the certified local factors would leave the determinant-dependent candidate arithmetic main
   \[
   \lambda_1\overline{\lambda_2}\bigl(\mathfrak S(D;q_1q_2)-1\bigr).
   \]
   This is a **necessary/candidate major term**, not an asymptotic for the true physical centered semiprime covariance proved by G738.
3. The **entire** `r>1` determinant-local Ramanujan kernel has an exact Gram/positive-semidefinite representation on each full affine row square. The exterior physical Möbius signs therefore do not automatically cancel this arithmetic main; they enter short affine Möbius Fourier energies inside absolute squares.
4. For every fixed `0<theta<1`, the weighted absolute Ramanujan series is `N^{o(1)}`. Hence all modes `r>K^rho` are fixed-power negligible, with gain `K^{-rho theta+o(1)}`. Only small Ramanujan moduli remain in the arithmetic main.
5. The determinant-local counterterm has an exact **pre-determinant four-variable lift**
   \[
   c_r(q_2b_1-q_1b_2)
   =\sum_{h\bmod r}^{*}e_r(hq_2b_1)e_r(-hq_1b_2),
   \]
   so the local bias can be subtracted before post-determinant character flatness. The resulting remainder is a genuine four-arithmetic-structure covariance retaining both Möbius coefficients and both centered semiprime coefficients.

The final obstruction therefore splits cleanly into two new fixed-power theorem gates:

- a **small-modulus affine Möbius Fourier/BDH main estimate**;
- a **pre-determinant centered four-structure covariance estimate**.

Current audited determinant/Kuznetsov interfaces do not supply either gate.

**M1 remains OPEN. Binary Goldbach remains OPEN.**

---

## 1. Certified starting packet

Use the maintained hostile-certified M1 chain through Routes289/304/333/343/351 and the two-circle Route364/G710 interface. Put

\[
Q=N^{1/2},\qquad A=Q/K,
\]

and on the only fixed-power-critical top collar

\[
R=QK^{-o(1)},\qquad e=K^{o(1)}.
\]

After determinant-gcd descent,

\[
q_j=q_0+a_0j,\qquad B_j=B_0+c_0j,\qquad b_{j,k}=B_j+q_jk,
\]

with

\[
a_0B_0-q_0c_0=N_0=N/e.
\]

For two rows `j_1,j_2`, write

\[
\Delta=j_2-j_1,
\qquad q_i=q_{j_i},
\qquad b_i=b_{j_i,k}.
\]

The exact common-`k` determinant is

\[
\boxed{D=q_2b_1-q_1b_2=N_0\Delta.}\tag{1.1}
\]

The survivor retains large row separation, low common modulus gcd/high lcm, own/cross units, no shared physical semiprime prime, the exact common-`u`/common-`k` selector, both true centered semiprime coefficients, and the physical exterior factor `mu(q_1)mu(q_2)`.

No target average is introduced.

---

## 2. Fully separated determinant cofactor

On squarefree physical Möbius support, Route333 gives

\[
(D,b_1b_2)=1,
\qquad
(D,\operatorname{rad}(q_1q_2))=g,
\qquad g=(q_1,q_2).
\tag{2.1}
\]

Because a common slope prime can occur in `D` to excess valuation, one cannot replace (2.1) by `(D/g,q_1q_2)=1`.

The low-excess repair uses

\[
h_q(n)=\prod_{p\mid q,\ p\mid n}p^{\max(v_p(n)-1,0)}
\]

and

\[
\boxed{D_*:=\frac{D}{g\,h_{q_1}(\Delta)}}.
\tag{2.2}
\]

The certified conclusion is

\[
\boxed{(D_*,q_1q_2b_1b_2)=1.}\tag{2.3}
\]

The high-excess sector is already fixed-power negligible; on the survivor

\[
gh_{q_1}(\Delta)\le K^{\eta+o(1)}
\]

for arbitrarily small fixed `eta>0` chosen before the final theorem.

The quotient `D/D_*` is supported only on primes dividing `q_1q_2`. Since the exact unit-normalized local factor at every slope prime is `1`, G738 obtains the exact sharpening

\[
\boxed{
\mathfrak S(D;q_1q_2)=\mathfrak S(D_*;q_1q_2).
}\tag{2.4}
\]

Thus the determinant-local arithmetic kernel genuinely lives on the fully prime-separated cofactor.

---

## 3. Exact local kernel and Ramanujan expansion

For every prime `p`, the hostile-certified unit-normalized two-form local factor is

\[
\sigma_p(D;q_1,q_2)=
\begin{cases}
1,&p\mid q_1q_2,\\[1mm]
p/(p-1),&p\nmid q_1q_2,\ p\mid D,\\[1mm]
1-1/(p-1)^2,&p\nmid q_1q_2D.
\end{cases}
\tag{3.1}
\]

For `p\nmid q_1q_2`, using the prime Ramanujan sum `c_p`,

\[
\boxed{
\sigma_p(D;q_1,q_2)
=1+\frac{c_p(D)}{(p-1)^2}.
}\tag{3.2}
\]

Multiplicativity yields the absolutely convergent local-support identity

\[
\boxed{
\mathfrak S(D;q_1q_2)
=
\sum_{\substack{r\ge1\;\mathrm{squarefree}\\(r,q_1q_2)=1}}
\frac{c_r(D)}{\varphi(r)^2}.
}\tag{3.3}
\]

Equation (3.3) is an exact identity for the certified local-support product. It is **not** by itself an asymptotic formula for the true prime-window semiprime covariance.

---

## 4. Correct determinant-local candidate arithmetic main

Write the physical semiprime coefficient schematically as

\[
\beta_K(b)=\sum_{pt=b}\omega_P(p)\omega_T(t),
\qquad PT\asymp QK,
\]

with all inherited localizers, and use the exact scalar decomposition

\[
\beta_K(n)=\lambda_K+\beta_K^\circ(n).
\tag{4.1}
\]

No smallness of `beta_K^circ` is assumed.

If a future valid two-form prime-product major-arc theorem has one-point profiles `lambda_1,lambda_2` and the local factors (3.1), then its uncentered arithmetic main has the local form

\[
\lambda_1\overline{\lambda_2}\mathfrak S(D;q_1q_2).
\]

Subtracting the two scalar means removes exactly the independent `r=1` term. Therefore the determinant-local second-order main forced by this local model is

\[
\boxed{
M_{\rm det}(D;q_1,q_2)
=
\lambda_1\overline{\lambda_2}
\bigl(\mathfrak S(D;q_1q_2)-1\bigr).
}\tag{4.2}
\]

For a common scalar profile it becomes `|lambda_K|^2(S-1)`.

**Classification.** Equation (4.2) is a **necessary/candidate arithmetic main** for any semiprime asymptotic consistent with the exact certified local factors. G738 does **not** prove that

\[
\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)}
\]

has (4.2) as an asymptotic main term. Its role is to identify the local bias that scalar centering alone does not remove and to define a theorem-design counterterm.

---

## 5. New exact lemma: all-mode Ramanujan Gram/PSD normal form

Fix one primitive affine row family with

\[
(q_j,N_0)=1
\]

and arbitrary complex amplitudes `A_j`. Consider the full row-square local arithmetic kernel

\[
\mathcal G
:=
\sum_{j_1,j_2}
A_{j_1}\overline{A_{j_2}}
\bigl(
\mathfrak S(N_0(j_2-j_1);q_{j_1}q_{j_2})-1
\bigr).
\tag{5.1}
\]

For each squarefree `r>1`, put

\[
r_0=(r,N_0),\qquad r_1=r/r_0.
\]

Then `(r_0,r_1)=1`, every prime of `r_0` is automatically coprime to every `q_j`, and

\[
c_{r_0}(N_0(j_2-j_1))=\varphi(r_0),
\qquad
c_{r_1}(N_0(j_2-j_1))=c_{r_1}(j_2-j_1).
\]

Opening the Ramanujan sum gives the exact identity

\[
\boxed{
\mathcal G
=
\sum_{\substack{r>1\;\mathrm{squarefree}}}
\frac{1}{\varphi(r_0)\varphi(r_1)^2}
\sum_{h\bmod r_1}^{*}
\left|
\sum_j
A_j\,1_{(r_1,q_j)=1}\,e_{r_1}(-hj)
\right|^2
\ge0.
}\tag{5.2}
\]

When `r_1=1`, the corresponding mode is

\[
\frac1{\varphi(r_0)}\left|\sum_jA_j\right|^2.
\]

This extends the earlier fixed-prime Gram witness to the **entire squarefree Ramanujan spectrum**.

In particular, if `A_j` contains the physical factor `mu(q_j)`, the pair `mu(q_1)mu(q_2)` has already been absorbed into an absolute square in (5.2). It is therefore invalid to book a second independent saving from those signs at this stage.

Pairwise masks from already-deleted short-separation/gcd/excess/overlap sectors need not preserve positivity individually. G738 claims (5.2) for the full factorized row square; previously certified fixed-power deletions may then be restored separately with their own bounds.

---

## 6. New fixed-power component reduction: large Ramanujan modes

Fix `0<theta<1` and define

\[
T_\theta(D;q_1q_2)
:=
\sum_{\substack{r\ge1\;\mathrm{squarefree}\\(r,q_1q_2)=1}}
r^\theta\frac{|c_r(D)|}{\varphi(r)^2}.
\tag{6.1}
\]

By multiplicativity,

\[
T_\theta
\le
\prod_{p\mid D,\ p\nmid q_1q_2}
\left(1+\frac{p^\theta}{p-1}\right)
\prod_{p\nmid Dq_1q_2}
\left(1+\frac{p^\theta}{(p-1)^2}\right).
\tag{6.2}
\]

The generic-prime product converges because `theta<1`. For determinant primes, with `alpha=1-theta>0`,

\[
\log T_\theta
\ll_\theta
1+\sum_{p\mid D}p^{-\alpha}.
\]

For any `Y>=2`,

\[
\sum_{p\mid D}p^{-\alpha}
\le
Y+Y^{-\alpha}\frac{\log(3|D|)}{\log2}.
\]

Choosing

\[
Y=(\log(3|D|))^{1/(1+\alpha)}
\]

makes the right side `o(log(3|D|))`. Since the legal M1 determinants have polynomial size in `N`,

\[
\boxed{T_\theta(D;q_1q_2)\le N^{o(1)}}.
\tag{6.3}
\]

Therefore, for every `L>=2`,

\[
\boxed{
\sum_{\substack{r>L\;\mathrm{squarefree}\\(r,q_1q_2)=1}}
\frac{|c_r(D)|}{\varphi(r)^2}
\ll
L^{-\theta}N^{o(1)}.
}\tag{6.4}
\]

Taking `L=K^rho` gives

\[
K^{-\rho\theta+o(1)}.
\]

Hence the determinant-local arithmetic main can be reduced, with a genuine fixed-power gain, to **small Ramanujan modes `r<=K^rho`**.

---

## 7. Exact surviving arithmetic-main gate

Using (5.2), the small-mode signed arithmetic main reduces schematically to

\[
\sum_{\text{outer}}
\sum_{2\le r\le K^\rho}^{\rm sf}
\frac1{\varphi(r_0)\varphi(r_1)^2}
\sum_{h\bmod r_1}^{*}
\left|
\sum_{j\asymp K}
\mu(q_0+a_0j)\Lambda_j
1_{(r_1,q_0+a_0j)=1}
e_{r_1}(hj)
\right|^2,
\tag{7.1}
\]

where `Lambda_j` contains only one-point profile/smooth/conductor data, not the centered two-point fluctuation.

If `(a_0,r_1)=1`, fixing `j mod r_1` is equivalent by CRT to refining the affine progression for `q` from modulus `a_0` to modulus `a_0r_1`. Thus (7.1) is a twisted/refined version of the fixed-depth Möbius BDH variance already isolated in G563. If `(a_0,r_1)>1`, it remains a short periodic Fourier twist of the same affine Möbius row.

G563's direct source audit shows that the available unconditional Möbius BDH / almost-all-modulus inputs give logarithmic-strength savings at the present depth `A=Q/K`; they do not yield the fixed `K^{-delta}` required on a fixed-power M1 cell.

A sufficient new theorem is therefore

\[
\boxed{
\mathcal M_{\rm arith}^{\le K^\rho}
\ll
A R K^{2-\delta_M}N^{o(1)}
}
\tag{7.2}
\]

for some fixed `rho,delta_M>0`.

**G738 does not prove (7.2).**

---

## 8. New exact pre-determinant counterterm

Post-determinant multiplicative/additive detectors modulo `D_*` are certified flat: once

\[
D=q_2b_1-q_1b_2
\]

is imposed,

\[
b_1\overline{q_1}\equiv b_2\overline{q_2}\pmod{D_*}.
\]

Hence the centered remainder must be attacked before this collapse.

The maintained two-circle representation keeps the two physical support equations separate:

\[
E_i=a_0b_i-q_ir_0-N_0,
\qquad E_1=E_2=0,
\]

with

\[
1_{E_1=0}1_{E_2=0}
=
\int_0^1\int_0^1
 e(\alpha E_1-\beta E_2)\,d\alpha\,d\beta.
\tag{8.1}
\]

G738 obtains the exact pre-determinant Ramanujan factorization

\[
\boxed{
 c_r(q_2b_1-q_1b_2)
 =
 \sum_{h\bmod r}^{*}
 e_r(hq_2b_1)e_r(-hq_1b_2).
}\tag{8.2}
\]

This identity does **not** require the determinant equation. On the two-circle support it becomes `c_r(N_0 Delta)`.

For `L=K^rho`, define the small-mode counterterm

\[
C_L(q_1,q_2;b_1,b_2)
:=
\lambda_1\overline{\lambda_2}
\sum_{\substack{2\le r\le L\;\mathrm{sf}\\(r,q_1q_2)=1}}
\frac{c_r(q_2b_1-q_1b_2)}{\varphi(r)^2},
\tag{8.3}
\]

and define, by exact equality,

\[
\boxed{
\mathcal R_L
:=
\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)}
-C_L(q_1,q_2;b_1,b_2).
}\tag{8.4}
\]

The subtraction is now performed **before** determinant/character flatness.

The live remainder simultaneously retains

\[
\mu(q_1),\quad
\mu(q_2),\quad
\beta_K^\circ(b_1),\quad
\overline{\beta_K^\circ(b_2)},
\]

plus the exact common-`u`/common-`k` selector and both physical support equations.

A sufficient new theorem is

\[
\boxed{
\mathcal M_{\rm rem}(K^\rho)
\ll
A R K^{2-\delta_R}N^{o(1)}
}\tag{8.5}
\]

for some fixed `delta_R>0`.

**G738 does not prove (8.5).**

---

## 9. Primary-source interface audit

### Bettin--Chandee determinant corollary

Primary source checked directly. Corollary `c1` estimates

\[
m_1n_2-m_2n_1=\Delta
\]

with arbitrary arithmetic coefficients in two determinant slots, while the other two slots carry smooth derivative-controlled weights.

Exact M1 has four indispensable arithmetic structures: two Möbius slope coefficients and two centered prime-product coefficients, in addition to the common-`u` selector. Putting the semiprime coefficients in the two arbitrary slots forces Möbius factors into smooth slots; swapping roles forces semiprime coefficients into smooth slots. The small Ramanujan cross phase (8.2) does not repair this slot deficit.

**Verdict: no source-legal direct attachment to (8.5).**

### Ganguly--Guria determinant/Kuznetsov theorem

Primary source checked directly. Its main theorem gives a strong asymptotic for a **smoothly weighted unweighted** determinant surface `ad-bc=r`, with explicit main term and spectral error.

It does not accept simultaneously two physical Möbius arrays and two centered semiprime arrays. Its excellent smooth determinant error therefore cannot be quoted after inserting the four M1 arithmetic weights.

**Verdict: no source-legal direct attachment to (8.5).**

### Delta/two-circle, mixed characters, and Kloosterman fractions

The exact two-circle representation remains the correct place for a future theorem, because collapsing either physical equation too early destroys the corresponding detector oscillation, and collapsing both creates the certified post-determinant flatness.

Near-full primitive characters are constant along the physical `k` progression, and exact primitive-family reassembly returns the original reciprocal phase. A useful mixed-character/root-number theorem would therefore have to couple **different moduli/conductors and both centered semiprime coefficients before reassembly**.

Likewise, existing two-array Kloosterman-fraction estimates do not accept the full four-array arithmetic packet generated by (8.2) and the two-circle constraints.

No audited current theorem closes the centered remainder.

---

## 10. Exact G738 successor theorem packet

Choose fixed `0<theta<1` and small fixed `rho>0`.

G738 reduces the low-excess determinant core to three pieces:

### A. Small arithmetic modes — OPEN

\[
\boxed{
\mathcal M_{\rm arith}^{\le K^\rho}
\ll A R K^{2-\delta_M}N^{o(1)}.
}
\]

This is a small-modulus affine Möbius Fourier/BDH theorem for the Gram modes in (5.2).

### B. Pre-determinant centered remainder — OPEN

\[
\boxed{
\mathcal M_{\rm rem}(K^\rho)
\ll A R K^{2-\delta_R}N^{o(1)}.
}
\]

This is a genuine four-arithmetic-structure covariance theorem before two-delta collapse.

### C. Large Ramanujan tail — PROVED SUBCRITICAL

\[
\boxed{
\mathcal M_{\rm Ram.tail}
\ll A R K^{2-\rho\theta+o(1)}.
}
\]

The last estimate follows from (6.4), together with the inherited divisor/log one-point bounds.

If A and B were proved with fixed positive exponents, then after combining C with the already-certified upstream fixed-power deletions, the relevant low-excess M1 core would acquire a fixed `K`-power gain.

G738 proves C and the exact normal forms, but **not** A or B.

---

## 11. Exact finite diagnostics

`outputs/G738/checker.py` currently reports:

- all-squarefree truncated Ramanujan Gram/PSD identity: **40 randomized coefficient cases PASS**, maximum numerical discrepancy about `1.14e-13`;
- pre-determinant identity (8.2): **65,856 small-variable cases PASS**, maximum numerical discrepancy about `2.69e-13`;
- local factor/Ramanujan identity: **600 cases PASS**.

The computations are diagnostics only. The infinite statements above are supported by the algebraic proofs, not by finite testing.

---

## 12. Claim classification

| Claim | G738 status |
|---|---|
| maintained final M1 determinant-top/cross-unit/no-shared-prime packet | **hostile-certified input** |
| fully separated low-excess `D_*` | **frozen/certified input** |
| `mathfrak S(D;q_1q_2)=mathfrak S(D_*;q_1q_2)` | **PROVED LEMMA** |
| scalar centering removes only Ramanujan `r=1` local mode | **PROVED within exact local model** |
| `lambda_1 conjugate(lambda_2)(mathfrak S-1)` is the true physical covariance asymptotic | **NOT PROVED; necessary/candidate major term only** |
| all-squarefree Gram/PSD identity (5.2) | **PROVED LEMMA / new G738 sharpening** |
| exterior Möbius pair supplies automatic extra cancellation after Gram reorganization | **NO / invalid as a free mechanism** |
| weighted Ramanujan moment `T_theta<=N^{o(1)}` | **PROVED LEMMA** |
| `r>K^rho` arithmetic-main tail | **FIXED-POWER NEGLIGIBLE COMPONENT** |
| small Ramanujan main reduces to affine Möbius Fourier/BDH energy | **PROVED EXACT REDUCTION** |
| current audited Möbius BDH gives fixed `K` power | **NO; logarithmic-strength near miss** |
| pre-determinant Ramanujan factorization (8.2) | **PROVED LEMMA / exact interface** |
| Bettin--Chandee directly handles four M1 arithmetic structures | **PRIMARY-SOURCE NO-MATCH** |
| Ganguly--Guria directly handles four M1 arithmetic structures | **PRIMARY-SOURCE NO-MATCH** |
| post-determinant character/root-number method closes the remainder | **NO; certified flatness/reassembly obstruction** |
| small-mode main gate | **OPEN** |
| centered four-structure remainder gate | **OPEN** |
| whole M1 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 13. Provenance

`SOURCE_MANIFEST.txt` records SHA-256 hashes for the task/protocol, maintained M1 synthesis chain, frozen project children used, and primary sources.

Primary theorem-interface sources read directly:

- Bettin--Chandee source containing determinant Corollary `c1`: SHA-256 `6DF1439B3E777A73D62134B432490B55BB6210CDFECC280FD6C07D09803C039E`.
- Ganguly--Guria determinant-surface/Kuznetsov source: SHA-256 `F02F3F23A0C21C37866B2243673596EE816210522A7DAD3AC816E1F34AF08441`.

The new G738 positive results—(2.4), the Gram identity (5.2), the weighted-tail estimate (6.3)--(6.4), and the pre-determinant factorization (8.2)—do not rely positively on an external theorem beyond the already-certified project local factors and elementary Ramanujan-sum algebra.

Immediate siblings G736/G737 had no frozen `RESULT.md` when the independent G738 evidence audit was performed and were not used as evidence.

---

## Parent-facing conclusion

G738 sharpens the last M1 determinant-local obstruction in a concrete way.

The correct local arithmetic issue after scalar semiprime centering is not “no main term.” The exact local model retains every nontrivial Ramanujan mode. Their complete determinant kernel is an explicit positive Gram spectrum, so the physical Möbius pair does not supply a free second cancellation after the row square is formed. Fortunately, the high Ramanujan modes are uniformly fixed-power negligible, leaving only small additive Fourier modes of the short affine Möbius rows.

At the same time, the determinant-dependent bias can be lifted and subtracted **before** determinant collapse through

\[
c_r(q_2b_1-q_1b_2)
=\sum_{h\bmod r}^{*}e_r(hq_2b_1)e_r(-hq_1b_2).
\]

This exposes the genuinely new remainder as a pre-determinant covariance carrying two Möbius structures and two centered semiprime structures simultaneously. Existing audited determinant/Kuznetsov theorems do not have the four arithmetic slots needed for this packet.

Thus the last low-excess M1 core has been reduced to two explicit fixed-power gates rather than one vaguely centered covariance:

\[
\boxed{
\text{small-}r\ \text{affine Möbius Fourier/BDH main}
\quad+
\text{pre-determinant centered four-structure remainder}.
}
\]

Neither gate is proved here.

\[
\boxed{\textbf{M1 OPEN. Binary Goldbach OPEN.}}
\]
