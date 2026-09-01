# G736 RESULT — simultaneous two-delta M1 transform reaches a dual resonance surface, but no fixed `K^{-delta}` gain

Date: 2026-09-01
Durable child: `goldbach-g736-260831`
Logical session: `s_43f1c095b9ac363ca721187c`

## Verdict

**EXACT TWO-DELTA TRANSFORM + COMMON-QUOTIENT POISSON RESONANCE + SPECTRAL NO-MATCH / CRITICALITY CERTIFICATE. NO COMPLETE FIXED `K^{-delta}` GAIN.**

Starting from hostile-certified Route343 and candidate Route364, G736 keeps both physical equations uncollapsed and retains simultaneously

\[
\mu(q_1),\qquad \mu(q_2),\qquad
\beta_K^\circ(b_1),\qquad
\overline{\beta_K^\circ(b_2)},
\]

together with the exact common physical quotient/common-`u` one-count structure.

The first positive output is an exact arithmetic realization of the Route364 two-circle idea using **two copies of Heath-Brown's one-dimensional delta symbol before either physical equation is imposed**. Poisson summation in the common quotient then produces a genuine pre-determinant dual resonance surface

\[
\boxed{
\nu=h_1q_1c_2-h_2q_2c_1+m c_1c_2,
\qquad
|\nu|\ll \frac{c_1c_2}{R}(\log N)^B,
}
\]

where `c_1,c_2` are the two circle moduli, `h_i` their primitive numerator variables, and `R` is the common physical quotient length. On the natural M1 scales `c_1,c_2,R\asymp Q=N^{1/2+o(1)}`, this forces `|nu|<=Q(log N)^B` although the unreduced numerator expressions have size `Q^2`. Thus the simultaneous delta transform exposes a real codimension-one dual structure **before determinant flatness**.

On the favorable coprime circle sector, `nu` determines both circle numerators:

\[
 h_1\equiv \nu\overline{q_1c_2}\pmod{c_1},
\qquad
 h_2\equiv-\nu\overline{q_2c_1}\pmod{c_2}.
\]

The surviving off-shell phase is the cross-coupled reciprocal kernel

\[
\boxed{
 e_{c_1}\!\left(\nu X_1\overline{q_1c_2}\right)
 e_{c_2}\!\left(\nu X_2\overline{q_2c_1}\right),
\qquad X_i:=a_0b_i-N_0.
}
\]

This is the sharp new analytic coordinate. It is not the already-flat determinant detector: `q_1,q_2` remain inside inverses in two **independent moving circle moduli**, while the two Möbius and two centered-semiprime coefficients remain live.

However G736 does **not** obtain the requested fixed `K` power. Put `B_0:=QK` for the physical semiprime-value length. Strict M1 has `PT_1=B_0`, `R\asymp Q`, and `B_0\asymp RK`. Even granting separate square-root cancellation in both centered-semiprime slots, separate square-root cancellation in both `q`-row Möbius slots, and the full codimension-one saving from common-quotient Poisson, the relative gains multiply to

\[
B_0^{-1}\,K^{-1}\,R^{-1}=B_0^{-2}.
\]

That is exactly the density needed merely to recover the two physical delta constraints from the independently unfolded `b_1,b_2` volume. It reaches the maintained trivial physical scale `AR K^2N^{o(1)}`, but supplies no extra `K^{-delta}`. This is a **proved critical scaling identity for separable square-root/L2 architectures**, not a lower bound on the true signed sum and not a proof that every possible spectral method must fail. A successful theorem must gain beyond the product of independent square-root estimates, or exploit a further support/resonance deletion while all four arithmetic structures remain coupled.

Direct primary-source checks do not provide that missing joint theorem. Bettin--Chandee's determinant corollary is already post-determinant and has only two arbitrary arithmetic coefficient slots. Duke--Friedlander--Iwaniec's Hermitian Kloosterman-fraction theorem has two coefficient arrays and a single two-variable reciprocal kernel; the G736 off-shell kernel has two moving circle moduli, two different physical numerators, and the physical `q_i` inside the inverses. Blomer--Pascadi's current bilinear Kloosterman theorem likewise treats one fixed modulus and two arbitrary arrays, not this two-modulus four-structure family. Opening `beta_K^circ` into its two prime factors gives no source-legal Voronoi transform for the literal prime-times-prime coefficient or for Möbius.

Therefore the strongest G736 conclusion is a sharper successor theorem, not a new M1 deletion: prove a vector-valued/two-modulus spectral estimate for the complete `nu`-resonant dual kernel, before taking a positive norm in either Möbius or centered-semiprime family, which beats the above separable square-root critical scale by some fixed `K^{-delta}`.

Whole M1 remains **OPEN**. **Goldbach remains OPEN.**

---

## 1. Hostile-certified starting geometry

Use Routes289/304/343. On the critical strict-M1 packet,

\[
Q=N^{1/2},\qquad A=Q/K,
\qquad R=QK^{-o(1)},
\]

and after the standard determinant-gcd descent

\[
q_j=q_0+a_0j,\qquad
B_j=B_0+c_0j,\qquad
b_{j,k}=B_j+q_jk,
\]

with `a_0B_0-q_0c_0=N_0`. The top centered mean square has maintained trivial scale

\[
\boxed{AR K^2N^{o(1)}}.
\]

For two rows set `Delta=j_2-j_1`, `q_i=q_{j_i}`. The hard low-excess packet retains large separation, squarefree physical `q_i`, exterior signs `mu(q_1)mu(q_2)`, low common gcd/huge lcm, own/cross units, no shared physical semiprime prime, both true centered semiprime coefficients, the exact common physical `k`/Route304 common-`u` selector, and the hostile-certified low-excess condition

\[
g h_{q_1}(\Delta)\le K^{\eta+o(1)}
\]

for an arbitrarily prescribed fixed `eta>0`.

No target average is introduced.

Use the common physical quotient

\[
r_0=c_0+a_0k.
\]

The two original physical equations are

\[
\boxed{
E_i:=a_0b_i-q_i r_0-N_0=0,\qquad i=1,2.
}
\tag{1.1}
\]

They retain the same common one-count line as the Route304 `u` projector. Eliminating `r_0` gives `q_2b_1-q_1b_2=N_0\Delta`, but G736 does not perform that elimination before the transform.

**Status:** hostile-certified input plus exact change of coordinates.

---

## 2. Exact simultaneous product delta symbol

Heath-Brown's primary Theorem 1 gives, for integer `n` and parameter `C>1`,

\[
\delta(n)
=c_C C^{-2}
\sum_{c\ge1}\sum_{h\bmod c}^{*}
 e_c(hn)\,
H\!\left(\frac cC,\frac n{C^2}\right),
\tag{2.1}
\]

with a smooth kernel and `c_C=1+O_M(C^{-M})` for every fixed `M`. G736 uses this theorem only as an exact delta-symbol identity; no analytic saving from the source is imported.

Apply (2.1) independently to `E_1,E_2`, with the second exponential conjugated. At the natural parameter `C=N^{1/2+o(1)}\asymp Q`,

\[
\boxed{
\begin{aligned}
\delta(E_1)\delta(E_2)
={}&c_C^2C^{-4}
\sum_{c_1,c_2\ge1}
\sum_{h_1(c_1)}^*\sum_{h_2(c_2)}^* \\
& e_{c_1}(h_1E_1)e_{c_2}(-h_2E_2)
H_1H_2.
\end{aligned}}
\tag{2.2}
\]

Formula (2.2) is a product of two source-certified one-dimensional identities; G736 does **not** claim that Heath-Brown's paper contains a native two-dimensional delta theorem. The new step is to keep the two expansions coupled and transform the common physical variable jointly.

The phase is

\[
\boxed{
 a_0\left(\frac{h_1b_1}{c_1}-\frac{h_2b_2}{c_2}\right)
-r_0\left(\frac{h_1q_1}{c_1}-\frac{h_2q_2}{c_2}\right)
-N_0\left(\frac{h_1}{c_1}-\frac{h_2}{c_2}\right).
}
\tag{2.3}
\]

Before any positive norm, the full transformed packet still contains `mu(q_1)mu(q_2) beta_K^circ(b_1) conjugate(beta_K^circ(b_2))` and one common `r_0`.

**Status:** `proved_lemma` / exact; (2.1) is the literature-dependent identity.

---

## 3. Common-quotient Poisson: the dual resonance surface

For fixed remaining variables, absorb the smooth `r_0` localizer and the two delta kernels into a normalized smooth weight `W(r_0/R)`. Put

\[
\theta:=\frac{h_1q_1}{c_1}-\frac{h_2q_2}{c_2}.
\]

With `hat W(y)=int W(x)e(-xy)dx`, Poisson gives

\[
\boxed{
\sum_{r_0\in\mathbb Z}W(r_0/R)e(-r_0\theta)
=R\sum_{m\in\mathbb Z}
\widehat W\bigl(R(m+\theta)\bigr).
}
\tag{3.1}
\]

Repeated integration by parts makes modes with `|m+theta|>(log N)^B/R` arbitrarily logarithmically small after fixing the derivative/log budget. Define

\[
\boxed{
\nu:=h_1q_1c_2-h_2q_2c_1+m c_1c_2.
}
\tag{3.2}
\]

Then every material mode satisfies

\[
\boxed{
|\nu|\ll \frac{c_1c_2}{R}(\log N)^B.
}
\tag{3.3}
\]

On `c_1,c_2\asymp Q` and `R=QK^{-o(1)}` this is

\[
\boxed{|\nu|\ll QK^{o(1)}(\log N)^B.}
\tag{3.4}
\]

Thus the common physical quotient creates a genuine near-diagonal relation among the two circle fractions before the determinant is imposed.

**Status:** `proved_lemma` (Poisson + smooth Fourier decay).

---

## 4. Quantitative numerator-count lemma

On the favorable circle sector

\[
(q_1c_2,c_1)=(q_2c_1,c_2)=1,
\tag{4.1}
\]

let `Z(H)` count primitive numerator pairs and relevant nearest integers `m` satisfying

\[
\left|
\frac{h_1q_1}{c_1}-
\frac{h_2q_2}{c_2}+m
\right|\le \frac HR.
\]

Then

\[
\boxed{
Z(H)\ll
\frac{c_1c_2H}{R}+c_1+c_2.
}
\tag{4.2}
\]

Because multiplication by `q_2` permutes residue classes modulo `c_2`, after fixing `h_1` and one of the `O(1)` nearest integers `m`, the permitted `h_2` residues lie in an interval of length `O(c_2H/R+1)`. Sum over `O(c_1)` values of `h_1`, and symmetrize.

At `c_1,c_2,R\asymp Q`, this gives `O(QH)` material numerator pairs instead of raw `O(Q^2)`. The finite checker tested 10,000 small favorable-sector instances; this is diagnostic only.

**Status:** `proved_lemma`.

---

## 5. Exact off-shell reciprocal kernel

Under (4.1), (3.2) determines the numerators:

\[
\boxed{
 h_1\equiv
 \nu\overline{q_1c_2}\pmod{c_1},
\qquad
 h_2\equiv
 -\nu\overline{q_2c_1}\pmod{c_2}.
}
\tag{5.1}
\]

Set `X_i:=a_0b_i-N_0`. The non-`r_0` phase is `h_1X_1/c_1-h_2X_2/c_2`, hence its exponential is

\[
\boxed{
 e_{c_1}\!\left(\nu X_1\overline{q_1c_2}\right)
 e_{c_2}\!\left(\nu X_2\overline{q_2c_1}\right).
}
\tag{5.2}
\]

Equivalently,

\[
 e\!\left(
 \frac{\nu X_1\overline{q_1}\,\overline{c_2}}{c_1}
 +
 \frac{\nu X_2\overline{q_2}\,\overline{c_1}}{c_2}
 \right).
\tag{5.3}
\]

This is a cross-coupled two-modulus reciprocal phase. The physical moduli `q_1,q_2` remain inside the reciprocal numerators and cannot be moved into harmless smooth coefficients while retaining the exterior Möbius signs.

Formula (5.2) is off shell: neither `E_1=0` nor `E_2=0` has been substituted. If one first imposes a physical equation, Route364/G710 shows its own additive or multiplicative detector is termwise flat. Thus simplifications obtained by replacing `X_i` with its on-shell value are analytically too late to supply the missing cancellation.

**Status:** `proved_lemma` / exact kernel identification.

---

## 6. Why the obvious square-root/spectral ledger is exactly critical

The strict-M1 semiprime coefficient has

\[
\beta_K(b)=
\sum_{pt=b}\omega_P(p)\omega_{T_1}(t),
\]

with the exact G563 exponent identity

\[
\boxed{PT_1=QK.}
\tag{6.1}
\]

Write `B_0:=QK` for the scale of each independent `b_i` before its delta constraint. Also `R=QK^{-o(1)}`, so at fixed-power resolution

\[
\boxed{B_0=RK\,K^{o(1)}.}
\tag{6.2}
\]

Consider separable L2 architectures which obtain no more than:

1. square-root cancellation separately in each `b` arithmetic sum: combined relative `B_0^{-1}`;
2. square-root cancellation separately in each `q`/row sum of length `K`: combined relative `K^{-1}`;
3. the complete codimension-one numerator support saving from common-`r_0` Poisson: relative `R^{-1}`.

Then

\[
\boxed{
B_0^{-1}K^{-1}R^{-1}
=B_0^{-2}K^{o(1)}.
}
\tag{6.3}
\]

But `B_0^{-2}` is exactly the density of the two independent physical equations in the unfolded `(b_1,b_2)` box. Hence (6.3) merely reconstructs the original physical counting scale, leaving

\[
\boxed{AR K^2N^{o(1)}}.
\tag{6.4}
\]

No fixed `K^{-delta}` remains.

This claim is narrow: (6.3) is an exact scale identity under the listed separable-gain hypotheses. It is not a lower bound and does not rule out a genuinely joint four-structure spectral theorem. It explains why independent Cauchy/large-sieve/Kuznetsov square-root estimates are insufficient by themselves.

**Status:** `proved scale/no-go calculation` for the stated architecture class.

---

## 7. Direct primary-source interface audit

### 7.1 Heath-Brown delta method

D. R. Heath-Brown, *A New Form of the Circle Method, and its Application to Quadratic Forms*: Theorem 1 is used positively only for (2.1). G736 applies two independent copies and performs the joint common-variable Poisson step. The source does not supply power cancellation for this two-dimensional prime/Möbius packet.

**Attachment:** exact identity yes; M1 saving no.

### 7.2 Bettin--Chandee determinant theorem

Primary Corollary 1 treats `m_1n_2-m_2n_1=Delta` with arbitrary sequences in two variables and derivative-controlled smooth functions in the other two determinant slots. It is also already post-determinant. M1 has four indispensable arithmetic objects `mu(q_1),mu(q_2),beta_K^circ(b_1),conj beta_K^circ(b_2)`. Whichever two are assigned to arbitrary slots, two arithmetic structures remain where the theorem requires smoothness. Applying it literally also collapses back to Route343's flat coordinate.

**Attachment:** no.

### 7.3 Duke--Friedlander--Iwaniec Hermitian fractions

DFI 1997 Theorem H bounds a two-array reciprocal form of shape

\[
\sum_{m,n}\alpha_m\beta_n
 e\!\left(a\frac{\bar m}{n}-a\frac{\bar n}{m}\right).
\]

G736's off-shell kernel (5.3) has two different numerators `nu X_1 bar(q_1)` and `nu X_2 bar(q_2)` in cross-coupled moving circle moduli. There is no single common numerator and no two-array reduction preserving both Möbius and both centered-semiprime structures.

**Attachment:** no.

### 7.4 Blomer--Pascadi 2026 bilinear Kloosterman sums

The primary theorem treats one fixed modulus `c` and two arbitrary arrays in sums `sum alpha_m beta_n S(am,n;c)`; at square-root length it gives the advertised `c^{-1/32+o(1)}` saving. G736 instead has two moving circle moduli, a coupled short `nu`, `q_i` inside inverses, and four arithmetic structures. Setting `c` equal to either circle modulus does not retain the other modulus and all four families.

**Attachment:** no.

### 7.5 Voronoi after opening the semiprime coefficient

On compact strict M1 cells, G563 gives `P>K^2N^{eta_P}`, `T_1>K^2N^{eta_T}`, and `PT_1=QK`. The literal additive transform is a prime-times-prime polynomial

\[
\sum_{p\sim P}\sum_{t\sim T_1}
\omega_P(p)\omega_{T_1}(t)e_c(h a_0pt).
\]

There is no GL(2) Voronoi identity for this literal coefficient or for `mu(q)`. Vaughan/Heath--Brown decompositions can create Type-I/II arrays, but no source-legal argument was found that then takes a positive spectral norm without spending one of the four signs/covariances the target still needs.

**Attachment:** no positive theorem.

---

## 8. What the dual resonance does and does not buy

The relation (3.3) is a real structural sharpening of Route364: common-quotient Poisson confines the two-circle problem to a thin dual hypersurface.

The exact mode `nu=0` is not automatically a deletable diagonal. It is a circle-frequency resonance, not the already-removed physical row diagonal `j_1=j_2`. Poisson carries the prefactor `R`, and the lost numerator dimension is part of the critical ledger (6.3). A separate `nu=0` deletion therefore requires new arithmetic input.

Likewise, treating each nonzero `nu` separately and applying a two-array Kloosterman theorem after Cauchy in `q` or `b` spends the very physical covariance needed to beat (6.4). The theorem must preserve covariance across `nu`, the two circle moduli, and the four physical coefficient families.

---

## 9. Strongest exact successor theorem after G736

Let `X` denote the complete hostile-certified low-excess M1 state excluding only the two physical delta constraints, and retain

\[
a_X:=
\mu(q_1)\mu(q_2)
\beta_K^\circ(b_1)
\overline{\beta_K^\circ(b_2)}W_X.
\]

After inserting (2.2) and performing only common-quotient Poisson, the material favorable-coprime dual packet has schematic form

\[
\mathfrak D_{\rm dual}
=\sum_X a_X
\sum_{c_1,c_2\asymp Q}
\sum_{|\nu|\ll QK^{o(1)}}
\mathcal H_X(c_1,c_2,\nu)
 e_{c_1}\!\left(\nu X_1\overline{q_1c_2}\right)
 e_{c_2}\!\left(\nu X_2\overline{q_2c_1}\right),
\tag{9.1}
\]

where `mathcal H_X` contains the exact normalized delta weights, Poisson Fourier kernel, admissible gcd decompositions, and one-count data. Formula (9.1) is schematic only in suppressing smooth normalization factors; its reciprocal phases are exact on each favorable coprime subpacket.

A sufficient new theorem is: for some fixed `delta>0`, uniformly on each compact strict M1 low-excess packet and fixed adversarial target `N`, prove the complete aggregate corresponding to (9.1) is

\[
\boxed{\ll ARK^{2-\delta}N^{o(1)}}
\]

**before** taking a positive norm in either Möbius family or either true centered-semiprime family. In particular the theorem must beat the separable square-root ledger (6.3).

This is sharper than Route364's generic two-circle target because it records the new common-quotient resonance variable and the precise off-shell cross-reciprocal kernel a future spectral reciprocity theorem must accept.

**Status:** `open theorem target`.

---

## 10. Diagnostic checks

`outputs/G736/CHECKER.py` is stdlib-only and reports

```text
ALL G736 DIAGNOSTIC CHECKS PASSED
physical_two_delta_checks 4725
two_circle_phase_checks 5000
dual_congruence_checks 1706
near_resonance_count_cases 10000 max_ratio 0.946237
scale_exponent_checks 6
```

It checks finite instances of the two physical equations/determinant, simultaneous phase expansion, congruences (5.1), favorable resonance-count scale, and the identities `PT_1=QK` and (6.3). Finite checks are diagnostic only.

---

## 11. Claim classification

| Claim | G736 status |
|---|---|
| Route343 low-excess M1 survivor | **hostile-certified input** |
| Route364 generic two-circle interface | **candidate input, independently sharpened here** |
| product Heath-Brown two-delta identity (2.2) | **literature-dependent exact identity / proved application** |
| all four physical arithmetic structures survive before positivity | **proved exact** |
| common-`r_0` Poisson resonance (3.2)--(3.4) | **proved_lemma** |
| favorable coprime numerator count (4.2) | **proved_lemma** |
| dual congruences and cross-reciprocal kernel (5.1)--(5.3) | **proved_lemma** |
| independent square-root + `r_0`-Poisson architecture gives extra `K` power | **NO; exact critical scale (6.3)** |
| critical scale identity proves the true signed sum is large | **NO; no lower bound claimed** |
| Bettin--Chandee direct four-slot attachment | **primary-source no-match** |
| DFI Hermitian direct attachment | **primary-source no-match** |
| Blomer--Pascadi fixed-modulus direct attachment | **primary-source no-match** |
| source-legal Voronoi transform closes literal `beta_K^circ`/`mu(q)` packet | **no match found** |
| fixed `K^{-delta}` gain for complete low-excess M1 covariance | **OPEN** |
| whole M1 | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 12. Provenance

Project inputs directly read:

- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G736.md` — `888439e23fa1b7c4fb693049bbce7cb1d8ce4a286f76c32d770c2fee3cefe930`;
- Route343 — `ca9e5738d378b4a60dce2b242b983be0ed6d679cd74bf85a631e722d0381a4a6`;
- candidate Route364 — `d600da7dc1186122b1cf07bd56e724a4e79a3f5251860b044384c5ec5c8830da`;
- Route289 — `683f001cf79be543ff2f04912c63247ab7587741451c252f67404718f71ea7e0`;
- Route304 — `259ae83e07899314348ece0758307275c51669242186b0e4c7f0b03a61bf80c8`;
- frozen G710 RESULT — `9fda57dd2033d4921c86d3923e12d2255ce8932a94191eb2b17de00aaa895a4b`;
- frozen G678 RESULT — `54976b7e58c124baf65da0c4bb326d084aebfbeec4d75a7fb3c2040ea1157022`;
- frozen G694 RESULT — `7ed2d2b303ad3ae6b9f38795e457ec5f4198e1a9fa49f6dcb96b19c8c39f7457`;
- G563 RESULT — `584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36`.

No unfinished sibling RESULT/TRACE was used.

Primary sources preserved under `outputs/G736/sources/` and directly audited:

- Heath-Brown circle/delta primary PDF — `1183E4E349E80E8E3C7E0A99DC13D4C234AB609C9FCF1B85A00F4DA8519D6814`;
- Heath-Brown text extraction — `9B919E2D452BD3A4CD22DE57F5E630CF4A9BF139856DD57AB096A795A732DF38`;
- Bettin--Chandee primary TeX — `6DF1439B3E777A73D62134B432490B55BB6210CDFECC280FD6C07D09803C039E`;
- DFI 1997 primary PDF — `B56987587A54034EE441BB22FD95BE8EECEAADB6E67F299B2589447C5242EB32`;
- DFI text extraction — `48B907B639471169D6142A3CA84E90B82A9EB18A5C961AB4F73C768F6B228BCC`;
- Blomer--Pascadi 2026 primary TeX — `77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400`.

No withdrawn/corrected result is used positively. The only positive external theorem input is Heath-Brown's exact delta-symbol identity. All new cancellation statements are elementary Poisson/support statements or explicitly open targets.

No Lean/lake. No push.

\[
\boxed{\textbf{M1 remains OPEN. Goldbach remains OPEN.}}
\]
