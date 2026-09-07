# G1072 RESULT — moving-product-modulus I30 relative trace

Date: 2026-09-02
Task: `G1072 - Moving-product-modulus I30 relative trace`
Durable child: `goldbach-g1072-260901`
Logical session: `s_008cb0dcaf12d64e8223d55e`

## Verdict

\[
\boxed{
\begin{array}{l}
\textbf{STRUCTURAL PASS / QUANTITATIVE OPEN.}\\[1mm]
\text{G1012's moving product modulus can in principle supply the missing fixed power,}\\
\text{but only through a genuine joint moving-}(L,\widetilde\Delta)\text{ theorem before freezing }L.\\
\text{G1072 proves the exact pair-Cauchy exponent ledger, a covariance-to-Bessel lemma,}\\
\text{and a universal saturation obstruction showing that motion of }L\text{ alone is insufficient.}
\end{array}}
\]

The main quantitative conclusion is new and sharp at the maintained endpoint. On the clean coprime top sector,

\[
L=C_1C_2=P^{4+o(1)},
\qquad
H=P^{1+o(1)}=L^{1/4+o(1)}.
\]

If a future joint moving-`(L,Delta)` mean-square theorem has the same power-scale normalization as the fixed-discriminant quadratic large sieve, then after converting that mean square back to the original G1012 Gram by one global pair Cauchy, a residual `P^{-2delta}` requires effective moving pair support

\[
\boxed{
D_{\rm mov,eff}
\ge
P^{3+4\delta+o(1)}
}
\tag{0.1}
\]

before the arbitrarily small G1013 rank loss and any desired safety margin are inserted. More precisely, with rank `R<=P^epsilon` and safety `eta>0`, the sufficient threshold is

\[
\boxed{
D_{\rm mov,eff}
\ge
P^{3+4\delta+\epsilon+2\eta+o(1)}.
}
\tag{0.2}
\]

The clean pair universe has formal capacity `P^{4+o(1)}`. Thus full effective moving-product support would give an original-trace gain

\[
\boxed{P^{-1/2+o(1)}},
\tag{0.3}
\]

which is enough exactly throughout the maintained range

\[
\boxed{\delta<1/4.}
\tag{0.4}
\]

At `delta=1/4`, the full `P^4` capacity is exactly critical. This is the strongest positive conclusion of G1072: **the moving-product direction is dimensionally capable of closing the residual I30 exponent; unlike the fixed-L Bessel route, it is not ruled out by power counting.**

However, no current theorem supplies the required row-dependent moving-discriminant large sieve for the actual I30 pair family, and the actual weighted effective support in (0.2) is not presently certified.

There is also a new exact obstruction. For any H, take arbitrarily many odd squarefree moduli `L` all of whose prime factors exceed H and set `Delta=0`. Then for `1<=h<=H`,

\[
\chi_L(h^2)=1.
\]

All moving-L rows are identical, so for `b_h=1`

\[
\sum_L\left|\sum_{h\le H}b_h\chi_L(h^2)\right|^2
=\#\{L\}\,H^2,
\tag{0.5}
\]

exactly the pointwise-Cauchy scale. Therefore:

\[
\boxed{
\textbf{there is no uniform fixed-power theorem based only on moving squarefree }L;
\textbf{ actual discriminant/square-class nonresonance is indispensable.}
}
\tag{0.6}
\]

This obstruction is theorem-class level only; G1072 does not assert that the actual I30 packet contains a large `Delta=0` subfamily.

The sharp successor theorem can be stated either as a moving-pair mean square of common-D large-sieve strength or as an explicit covariance condition. Let

\[
v_\pi(h)=\chi_{L_\pi}(h^2-\Delta_\pi)
\]

and let `u_pi>=0`, `W=sum u_pi`. If for every `h_1^2 != h_2^2`,

\[
\left|
\sum_\pi u_\pi
v_\pi(h_1)\overline{v_\pi(h_2)}
\right|
\le WP^{-\rho},
\tag{0.7}
\]

then G1072 proves by Schur's test

\[
\sum_\pi u_\pi
\left|\sum_h b_hv_\pi(h)\right|^2
\le
W(2+HP^{-\rho})\|b\|_2^2.
\tag{0.8}
\]

For the actual low-rank physical pair weights certified at packet level by hostile G1013, the pair mean-square factor is

\[
R\left(\frac2H+P^{-\rho}\right),
\tag{0.9}
\]

and the original G1012 cross trace receives its square root. Consequently a sufficient covariance exponent is

\[
\boxed{\rho>4\delta+\epsilon,}
\tag{0.10}
\]

with `epsilon<1-4delta` so that the unavoidable square diagonal is also harmless. The often-tempting threshold `rho>2delta` is not enough in this architecture because the pair mean-square saving is square-rooted when returned to the original Gram.

Accordingly:

\[
\boxed{
\begin{array}{l}
\text{moving }L\text{ before positive separation: NECESSARY for this route},\\
\text{formal moving-product dimension: SUFFICIENT IN CAPACITY for }\delta<1/4,\\
\text{universal moving-L fixed power without discriminant nonresonance: FALSE},\\
\text{actual joint moving-}(L,\Delta)\text{ theorem: OPEN},\\
\text{actual effective support }P^{3+4\delta+}: OPEN,\\
\text{q/defect physical calibration: OPEN},\\
\text{I30: OPEN},\\
\text{binary Goldbach: OPEN}.
\end{array}}
\tag{0.11}
\]

---

## 1. Fixed target, provenance and chronology

Throughout, `N` is one fixed adversarial sufficiently large even target. No target averaging is introduced.

G1072 starts from the exact G1012 pre-positive cross-conductor synthesis operator. G1012 is LWS-completed and its current RESULT is read-only with SHA-256

```text
95cc65ae605d25b32ad38b78e65382c3890c28abae37dedbb43c5ea0ebe518cf  outputs/G1012/RESULT.md
```

The current G1012 directory does not contain a `RESULT.sha256` sidecar; that provenance fact is recorded explicitly.

The h-weight input is taken from the completed hostile audit G1013 rather than the currently writable G950 target:

```text
1d9ded5be9bbb74e7431df810c94beb5f1f1270322832b86657d86cbb2f8f04a  outputs/G1013/RESULT.md
```

G1013 certifies the packet-level statement needed here: after auxiliary smooth separation is recombined and the complete repaired cusp packet remains coherent, the physical h-profile lies to arbitrary power accuracy in a common `P^epsilon`-dimensional smooth space. Individual cusp arithmetic belongs to the discriminant kernel, not to the smooth coefficient vector.

The common-integer-discriminant large-sieve benchmark is frozen G951:

```text
c2506e6645501819f123bfe910927d5d2716b08f3862b28d4e40b87daec26439  outputs/G951/RESULT.md
```

G1072 never credits an automatic physical `Q^-1`. The exact post-DFI q/product-character scalar remains inside the state coefficient exactly as required by G1012 and Route431. Thus none of the power gains below are double-counted with q calibration.

No physical Möbius, kappa, root-number, orientation or Buchstab sign erased by inherited positivity is reused.

---

## 2. Exact G1012 cross-pair normal form

On one clean repaired block write

\[
f_z(h)=b_z(h)\chi_{C_z}(h^2-\Delta_z)
\tag{2.1}
\]

and let `a_z` contain all scalar state data, including the exact q/product-character output.

The synthesis energy is

\[
\mathcal E_X
=\sum_h\left|\sum_z a_z f_z(h)\right|^2.
\tag{2.2}
\]

Open only this final norm. On the clean coprime sector, for `pi=(z_1,z_2)` define

\[
A_\pi=a_{z_1}\overline{a_{z_2}},
\qquad
c_\pi(h)=b_{z_1}(h)\overline{b_{z_2}(h)},
\tag{2.3}
\]

\[
L_\pi=C_{z_1}C_{z_2},
\tag{2.4}
\]

and let `Delta_tilde_pi mod L_pi` be the exact CRT class satisfying

\[
\widetilde\Delta_\pi\equiv\Delta_{z_i}\pmod{C_{z_i}}
\quad(i=1,2).
\tag{2.5}
\]

Then G1012 gives

\[
\chi_{C_{z_1}}(h^2-\Delta_{z_1})
\chi_{C_{z_2}}(h^2-\Delta_{z_2})
=
\chi_{L_\pi}(h^2-\widetilde\Delta_\pi),
\tag{2.6}
\]

hence

\[
\boxed{
\mathcal E_{X,\mathrm{copr}}
=\sum_\pi A_\pi S_\pi,
\qquad
S_\pi:=\sum_hc_\pi(h)\chi_{L_\pi}(h^2-\widetilde\Delta_\pi).
}
\tag{2.7}
\]

At the top,

\[
C_z=P^{2+o(1)},
\qquad
L_\pi=P^{4+o(1)},
\qquad
H=P^{1+o(1)}.
\tag{2.8}
\]

The product trace is therefore at quarter-conductor length.

---

## 3. G1072-A — exact pair-Cauchy conversion theorem

Apply Cauchy only after all moving product states `pi` have been retained in (2.7):

\[
|\mathcal E_{X,\mathrm{copr}}|
\le
\left(\sum_\pi|A_\pi|^2\right)^{1/2}
\left(\sum_\pi|S_\pi|^2\right)^{1/2}.
\tag{3.1}
\]

Since `pi=(z_1,z_2)`, for any selected clean pair sector

\[
\sum_{\pi\in\Pi}|A_\pi|^2
\le
\left(\sum_z|a_z|^2\right)^2,
\tag{3.2}
\]

with equality only when `Pi` is the full ordered Cartesian pair set. Therefore

\[
\boxed{
|\mathcal E_{X,\mathrm{copr}}|
\le
\|a\|_2^2
\left(\sum_\pi|S_\pi|^2\right)^{1/2}.
}
\tag{3.3}
\]

**Classification:** new exact lemma.

The crucial guardrail is immediate:

> A power saving obtained only in the pair-trace mean square is halved when transferred back to the original cross-conductor Gram.

Suppose a theorem proves

\[
\sum_\pi|S_\pi|^2
\le
P^{-\sigma+o(1)}
\times
\left(\text{pointwise-Cauchy pair mean square}\right).
\tag{3.4}
\]

Then (3.3) supplies only

\[
P^{-\sigma/2+o(1)}
\tag{3.5}
\]

on the original energy.

This exponent-halving is load-bearing for every threshold below.

---

## 4. Moving-product capacity theorem design

Fix one norm-dyadic pair family `Pi`, with

\[
U=|\Pi|.
\]

Let `Omega` be its maximal multiplicity after fixing the genuinely theorem-facing moving product state `(L,Delta_tilde)` and define

\[
D_{\rm mov,eff}=U/\Omega.
\tag{4.1}
\]

Let `R<=P^epsilon` be the common pair-weight rank inherited from the hostile-certified G1013 packet theorem, and suppose

\[
\|c_\pi\|_2\le B.
\tag{4.2}
\]

The trivial pair mean square is

\[
\sum_\pi|S_\pi|^2
\le
UHB^2.
\tag{4.3}
\]

The natural optimistic target for a joint row-dependent moving-discriminant theorem is the same scale that the quadratic large sieve gives when the integer discriminant is common and the square-class defect is nondegenerate. This is a best-case normalization benchmark; any actual theorem must carry an additional defect parameter when square-class collisions occur:

\[
\boxed{
\sum_\pi|S_\pi|^2
\ll
\Omega M_LR P^{o(1)}B^2,
\qquad M_L=P^{4+o(1)}.
}
\tag{4.4}
\]

Equation (4.4) is a **successor theorem specification**, not a proved theorem of G1072.

Relative to (4.3), it would give

\[
\frac{M_LR}{H D_{\rm mov,eff}}P^{o(1)}
=
\frac{P^{3+\epsilon+o(1)}}{D_{\rm mov,eff}}.
\tag{4.5}
\]

By G1072-A, the original Gram then gains

\[
\boxed{
\left(
\frac{P^{3+\epsilon}}{D_{\rm mov,eff}}
\right)^{1/2}P^{o(1)}.
}
\tag{4.6}
\]

To beat `P^{-2delta-eta}`, it is enough that

\[
D_{\rm mov,eff}
\ge
P^{3+4\delta+\epsilon+2\eta+o(1)}.
\tag{4.7}
\]

This proves (0.1)-(0.2).

### Capacity at the endpoint

The ambient clean coprime product universe of two `P^{2+o(1)}` conductor dimensions has at most a formal `P^{4+o(1)}` pair scale before L is frozen. This is a capacity ceiling, not a proved lower bound for the actual weighted I30 family. Thus

\[
D_{\rm mov,eff}\le P^{4+o(1)}.
\tag{4.8}
\]

If the actual weighted pair map is nearly injective/equidistributed at that scale and (4.4) is proved, then (4.6) is

\[
P^{-1/2+\epsilon/2+o(1)}.
\tag{4.9}
\]

This pays the residual `P^{-2delta}` exactly when

\[
2\delta<1/2,
\]

i.e.

\[
\boxed{\delta<1/4.}
\tag{4.10}
\]

At `delta=1/4`, (4.7) asks for all `P^4` states with no fixed margin left. For `delta>1/4`, even perfect `P^4` effective support cannot close this architecture.

**Classification:** new exact exponent/capacity ledger conditional only on the successor theorem normalization (4.4).

---

## 5. G1072-B — covariance-to-Bessel lemma

The moving-discriminant theorem can be reduced to a concrete covariance target.

Let `(L_pi,Delta_pi)` be any family of odd squarefree data, `u_pi>=0`, and

\[
W=\sum_\pi u_\pi.
\]

Put

\[
v_\pi(h)=\chi_{L_\pi}(h^2-\Delta_\pi)
\tag{5.1}
\]

on an interval of H integers, and define

\[
K(h_1,h_2)
=
\sum_\pi u_\pi
v_\pi(h_1)\overline{v_\pi(h_2)}.
\tag{5.2}
\]

Assume that for all `h_1^2 != h_2^2`,

\[
|K(h_1,h_2)|\le WP^{-\rho}.
\tag{5.3}
\]

For a fixed `h_1`, at most two integers in the interval satisfy `h_2^2=h_1^2`. On those entries, `|K|<=W` trivially. Hence every row sum of `|K|` is at most

\[
W(2+HP^{-\rho}).
\tag{5.4}
\]

The matrix is Hermitian, so Schur's test gives

\[
\boxed{
\sum_\pi u_\pi
\left|
\sum_hb_hv_\pi(h)
\right|^2
\le
W(2+HP^{-\rho})\|b\|_2^2.
}
\tag{5.5}
\]

**Classification:** new proved lemma.

If the state-dependent physical pair vectors `c_pi` lie in a common R-dimensional subspace and satisfy `||c_pi||_2<=B`, let `e_1,...,e_R` be an orthonormal basis. Then

\[
|\langle c_\pi,v_\pi\rangle|^2
\le
B^2\|P_Vv_\pi\|_2^2
=
B^2\sum_{j\le R}|\langle e_j,v_\pi\rangle|^2.
\]

Summing and applying (5.5) basiswise yields

\[
\boxed{
\sum_\pi u_\pi|S_\pi|^2
\le
B^2RW(2+HP^{-\rho}).
}
\tag{5.6}
\]

Against the trivial scale `WHB^2`, the pair mean-square factor is

\[
R\left(\frac2H+P^{-\rho}\right).
\tag{5.7}
\]

After G1072-A, the cross-Gram factor is its square root. At `H=P` and `R=P^epsilon`, the square-diagonal term is harmless if

\[
\epsilon<1-4\delta,
\tag{5.8}
\]

and the off-diagonal covariance is sufficient if

\[
\boxed{\rho>4\delta+\epsilon.}
\tag{5.9}
\]

This is a concrete, non-tautological theorem target for the moving `(L,Delta)` route.

---

## 6. G1072-C — universal moving-L saturation obstruction

The covariance condition cannot follow from conductor motion alone.

Fix H. Let `L_pi` run through any family of odd squarefree integers all of whose prime divisors exceed H, and set

\[
\Delta_\pi=0.
\tag{6.1}
\]

For every `1<=h<=H`, `(h,L_pi)=1`, so for each prime `p|L_pi`, `h^2` is a nonzero square modulo p. Hence

\[
\left(\frac{h^2}{p}\right)=1
\]

and therefore

\[
\boxed{\chi_{L_\pi}(h^2)=1.}
\tag{6.2}
\]

All rows are identical. With `b_h=1`,

\[
S_\pi=H,
\]

so

\[
\boxed{
\sum_\pi|S_\pi|^2=UH^2,
}
\tag{6.3}
\]

which is exactly the trivial pair mean square. Likewise the covariance (5.2) equals W for every pair `(h_1,h_2)` and has no off-diagonal decay.

Therefore:

\[
\boxed{
\text{No coefficient-uniform fixed-power moving-product theorem can depend only on}
\ L\text{ being squarefree and moving.}
}
\tag{6.4}
\]

A successful theorem must exploit genuine structure of the actual map

\[
\pi\mapsto(L_\pi,\widetilde\Delta_\pi)
\tag{6.5}
\]

or an equivalent square-class/nonresonance invariant.

This is not asserted to be a physical I30 counterexample; it is an exact obstruction to an overbroad theorem class.

### Relation to the square-kernel defect

For `D=0`, all values `h^2-D=h^2` have squarefree kernel 1. Thus the square-kernel multiplicity in the Heath-Brown/Liu nonsquarefree quadratic-large-sieve energy is H. The standard theorem therefore correctly gives no false gain on this example.

This identifies the minimum qualitative feature a moving-discriminant successor must retain: it needs a row-dependent analogue of the square-class collision penalty. Declaring different discriminants automatically transverse is invalid.

---

## 7. Why fixed L fails but moving L still has room

Frozen G1012 proves an arbitrary odd-squarefree complete-discriminant Bessel theorem. Once one freezes `L~P^4`, its sampled positive fallback has relative factor

\[
\frac{L}{H D_{\rm pair,eff}(L)}
=P^{3+o(1)}/D_{\rm pair,eff}(L).
\tag{7.1}
\]

Thus even criticality requires `P^3` effective discriminants at the same L. But a clean four-prime L has only six ordered two-prime/two-prime conductor decompositions, and the legal common physical d coordinate is only P-scale. Hence the known fixed-L sources are far below the threshold.

G1072 does not contradict that result. It exploits the different global count before L is fixed. There can formally be `P^4` pair states across moving products. If one can prove a genuine joint theorem before L-separation, that extra global dimension leaves one P-power in the pair mean square and hence one square-root P-power in the original Gram.

So the two statements are compatible:

\[
\boxed{
\begin{array}{l}
\text{freeze }L\text{ first: dimensionally subcritical;}\\
\text{keep }L\text{ moving: dimensionally feasible for }\delta<1/4,\text{ but analytically unproved.}
\end{array}}
\tag{7.2}
\]

---

## 8. Primary/current source audit

### Zihao Liu — positive benchmark

G1072 independently checked the current primary arXiv source for Zihao Liu, *Explicit quadratic large sieve inequality*, arXiv:2505.09637v2. The current record lists v1 on 5 May 2025, v2 on 27 January 2026, and journal reference *Acta Arith.* 223(3), 227-252 (2026).

Theorem 1 is an explicit version of the squarefree-odd quadratic large sieve

\[
\sum_{m\sim M}^{*}
\left|\sum_{n\sim N}^{*}a_n\left(\frac nm\right)\right|^2
\ll (MN)^{o(1)}(M+N)\|a\|_2^2,
\tag{8.1}
\]

with one coefficient sequence `a_n` shared across the moving moduli. Its introduction also records the square-pair energy needed for nonsquarefree coefficients and explicitly notes that an arbitrary sequence cannot generally be handled by replacing that energy with its ordinary l2 norm.

G951 legitimately specializes this theorem when one ordinary integer discriminant D is common. G1072 does **not** extend Liu's theorem to row-dependent `Delta_pi`: the substitution `n=h^2-Delta_pi` changes the coefficient sequence with the row. The saturation example in Section 6 proves that this interface failure is genuine.

No withdrawal marker is present on the current arXiv record checked 2026-09-02.

### Blomer-Pascadi — comparison only

G1072 also checked the current primary arXiv record for Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1, submitted 27 July 2026. The current abstract states that their bilinear complete-Kloosterman theorem is valid for all fixed moduli and saves `c^{-1/32}` in the critical square-root-length regime.

This is not the G1072 input category: (2.7) is a one-dimensional quadratic-character trace of length `L^{1/4}` with both modulus and discriminant moving across the pair family. No direct coefficient-preserving substitution into the Blomer-Pascadi theorem was found. It is not used positively.

No withdrawal/correction marker was present on the current arXiv record at the audit time.

---

## 9. Finite diagnostic

`outputs/G1072/CHECKER.py` uses only the Python standard library. It verifies:

1. the exact `Delta=0` all-one-row saturation on several squarefree moduli with prime divisors above H;
2. squarefree-kernel multiplicity H in that example;
3. exactly six ordered two-prime/two-prime decompositions for a sample four-prime product L;
4. `3+4delta<4` for representative maintained `delta<1/4`;
5. exact criticality at `delta=1/4` and impossibility beyond it for a P^4-capacity theorem of this normalization;
6. the covariance exponent ledger `rho>4delta+epsilon` after the pair-Cauchy square root.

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

These computations are diagnostics only. Sections 3-6 contain the proofs.

---

## 10. Claim ledger

| Claim | G1072 status |
|---|---|
| fixed adversarial even N; no target averaging | **preserved** |
| erased physical signs reused | **NO** |
| exact q/product-character coefficient kept attached | **YES** |
| automatic physical Q^-1 credited | **NO** |
| G1012 pre-positive cross-C1,C2 trace | **completed project input** |
| coprime pair becomes one quadratic trace modulo L=C1C2 | **exact G1012 input** |
| h-weight low-complexity packet theorem | **hostile-certified by G1013** |
| pair-Cauchy identity (3.3) | **NEW PROVED LEMMA** |
| pair mean-square exponent is halved on original Gram | **NEW EXACT GUARDRAIL** |
| Liu-strength moving-(L,Delta) theorem (4.4) exists now | **NO / OPEN** |
| effective support threshold for original P^-2delta gain | **P^(3+4delta+) / NEW EXACT LEDGER** |
| formal full P^4 support is enough for delta<1/4 | **YES / CAPACITY STATEMENT** |
| endpoint delta=1/4 has fixed margin | **NO / EXACTLY CRITICAL** |
| covariance-to-Bessel lemma (5.5) | **NEW PROVED LEMMA** |
| sufficient off-square covariance exponent | **rho>4delta+epsilon** |
| moving L alone guarantees fixed power | **NO / REFUTED AS UNIVERSAL THEOREM CLASS** |
| Delta=0 all-one saturation witness | **NEW EXACT OBSTRUCTION** |
| actual I30 has large Delta=0 family | **NOT CLAIMED** |
| actual weighted moving (L,Delta) support meets threshold | **OPEN** |
| common-D Liu theorem directly handles moving Delta | **NO** |
| Blomer-Pascadi fixed-modulus complete-Kloosterman theorem directly attaches | **NO** |
| q/defect physical calibration | **OPEN** |
| I30 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 11. Weakest sufficient successor theorem

G1072 leaves a substantially sharper theorem target than G1012's generic phrase “moving-L relative trace.” A sufficient successor can take either of the following equivalent practical forms on each clean top norm block.

### Mean-square form

Prove, for the actual pair states and their G1013 low-rank physical h-weights,

\[
\sum_{\pi\in\Pi}|S_\pi|^2
\ll
P^{-4\delta-\eta}
\sum_{\pi\in\Pi}HB_\pi^2
\tag{11.1}
\]

for some fixed `eta>0`, without first positively separating by L. By G1072-A this supplies more than `P^{-2delta}` on the original cross Gram.

A source-normalized version of (11.1) is the common-D-strength bound (4.4) together with

\[
D_{\rm mov,eff}
\ge
P^{3+4\delta+\epsilon+\eta}.
\tag{11.2}
\]

The theorem must include an explicit moving square-class/nonresonance defect which degenerates on the Section 6 saturation example.

### Covariance form

Prove for the actual moving pair family

\[
\sup_{h_1^2\ne h_2^2}
\frac{
\left|
\sum_\pi u_\pi
\chi_{L_\pi}\big((h_1^2-\Delta_\pi)(h_2^2-\Delta_\pi)\big)
\right|}
{\sum_\pi u_\pi}
\ll
P^{-\rho}
\tag{11.3}
\]

with

\[
\boxed{\rho>4\delta+\epsilon.}
\tag{11.4}
\]

Together with the hostile-certified low-rank packet theorem and `delta<1/4`, G1072-B converts this to the needed pair mean-square saving.

For the complete I30 endpoint this transverse theorem must still be calibrated against the exact q/defect physical mass, or fused with it in the one-energy theorem advocated by Route431. G1072 does not multiply an unproved q saving by its transverse capacity calculation.

---

## Bottom line

G1012 showed that product-modulus variation is lost if L is frozen before positivity. G1072 quantifies what is available if that variation is retained.

The result is unexpectedly balanced. The global clean pair family has exactly enough formal dimension: a quadratic-large-sieve-strength moving-product theorem with nearly full `P^4` effective support would give a `P^{-1}` pair mean-square saving, hence `P^{-1/2}` after returning through the exact pair Cauchy. This pays the entire maintained residual `P^{-2delta}` for every `delta<1/4` and becomes exactly critical at `delta=1/4`.

But the theorem cannot be coefficient-uniform in arbitrary moving discriminants. The exact `Delta=0` construction makes every moving squarefree-modulus row identical and saturates pointwise Cauchy. Thus the live problem is no longer “can moving L have enough cardinality?” It can. The live problem is:

\[
\boxed{
\textbf{prove actual physical }(L,\widetilde\Delta)\textbf{ square-class nonresonance/covariance at strength }P^{-4\delta-}
\textbf{ in the pair mean square, before }L\textbf{-positivity.}
}
\]

The q/defect calibration remains a logically separate open gate unless a one-shot physical theorem fuses it with this transverse estimate.

\[
\boxed{\textbf{I30 remains OPEN. Binary Goldbach remains OPEN.}}
\]
