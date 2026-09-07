# G1012 TRACE

Date: 2026-09-01  
Task: `G1012 - I30 cross-conductor relative-trace theorem`  
Durable logical session: `s_d502b3c54b79d77622468dec`

## 0. Scope and protocol

Child-owned write scope: `outputs/G1012` only.  
No Lean/lake. No push. Fixed adversarial even target `N`; no target averaging.

Task packet read directly:

```text
3b3e0d203676618848d25d954e434b197daa2ff4abd52e2f7b503c734fc18a2d  tasks/G1012.md
```

Research protocol read directly:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
```

G1012 is not marked STRICT BLIND, so frozen prior results were read as allowed project inputs. No current unfinished sibling result was silently promoted.

A new durable Local Shell logical session was started for this child:

```text
s_d502b3c54b79d77622468dec
```

The Goal-plan direct MCP endpoint had a schema/backend mismatch in this deployment (backend requested a `session_id` field not exposed by the direct `plan_manage` schema). Work therefore proceeded under the durable session with semantic `session_manage report` checkpoints rather than abandoning the durable session.

---

## 1. Frontier gate

Read the maintained frontier and I30 quantitative repair:

```text
ca9720964d352261c43b4ecef102335c3f722da9e1abb38dd8645389d249611b  CURRENT_FRONTIER.md
1f8448c4e9c4adf87ed4bc3c3ea5621b8366a003ab848023097b33432fd48640  synthesis/PARENT_ROUTE_423_I30_wave36_quantitative_repair.md
63c06e6a5718c11852a1aed2e3cc7d362a3eb57728e51e1205f3bf034984bcce  synthesis/PARENT_ROUTE_425_wave36_maintained_frontier.md
```

Binding frontier correction extracted before any new exponent bookkeeping:

1. G837/G887 structurally allow the common DFI residue/product-character transform to be taken while retaining the downstream common-`k`/discriminant vector.
2. G949 supersedes the old inference that this already gives an **absolute physical** `Q^-1` saving from the hostile `P^6` baseline.
3. The q theorem is a no-blind-Cauchy theorem relative to its own diagonal q-Hilbert mass. A separate calibration
   \[
   M\mathcal D_Q\ll Q^{-1+o(1)}P^6
   \]
   is still required if one wants to credit a physical `Q^-1`.
4. G950 removes the arbitrary h-vector/coherence obstruction.
5. Fixed-d discriminant support is only critical; genuine cross-conductor/two-spectrum transversality is still open.

This correction governed all G1012 normalization statements.

---

## 2. Frozen project dependencies read

Hash-stable returned results used positively:

```text
ed5bbd9017c45e8f923481d44a94f1885e3f33bc3bc5cabf0d817ae6077607d1  outputs/G837/RESULT.md
09d93ed8515933cb9826eae8d1a12c4f946a781b5318b032c121e8d9f888f181  outputs/G887/RESULT.md
350ee22211aebc0590471b10d0017291595dc75cb6720d8b7c1a17a94066401a  outputs/G888/RESULT.md
52260c100685ea22b766cb418e9358292fe2281f64f958f83fd7b45e96d92040  outputs/G949/RESULT.md
9bd48bee632b1ad35bacb2fc77de6b00a7dde1f70c4ca0aa31d72db88d27d305  outputs/G950/RESULT.md
c2506e6645501819f123bfe910927d5d2716b08f3862b28d4e40b87daec26439  outputs/G951/RESULT.md
d6f2e8e389c44fce7c34c8ecefe12257b873ad09a920b16510b710493d65d7f5  outputs/G952/RESULT.md
213240ebf4f9665805cbc98f717f073b3c60f90f5c626841c249b09fe74fd89b  outputs/G953/RESULT.md
```

Relevant extracted facts:

### G837

Exact normalized common-residue transform

\[
R_q(d;\psi)=q^{-1}\sum_{r\bmod q}^{*}\overline\psi(r)e_q(-rd),
\]

with pointwise/Hilbert-valued Bessel control while downstream `d,k` vectors remain intact.

### G887 + G949

Structural pre-positive factorization is valid; repaired orbital discriminant does not move with the DFI residue after fixing repaired labels. G949 quantitatively repairs G887: avoid a blind q-Cauchy tax, but do not credit an absolute physical `Q^-1` without baseline calibration.

### G888

Prime complete-discriminant correlation and balanced-semiprime complete-discriminant Bessel theorem. The exact local identity

\[
\sum_{\Delta\bmod p}
\left(\frac{x-\Delta}{p}\right)
\left(\frac{y-\Delta}{p}\right)
=
\begin{cases}p-1,&x=y,\\-1,&x\ne y\end{cases}
\]

was used as the local seed for the new arbitrary-squarefree product-modulus theorem.

### G950

Actual physical h-vector is a compact smooth convolution family and admits, to arbitrary power accuracy, a common `P^epsilon`-dimensional approximation. This allowed the cross-pair product weights to be placed in a common `P^epsilon`-dimensional product space.

### G951

Exact coprime cross-conductor CRT identity already identified:

\[
\chi_{C_1}(h^2-D_1)\chi_{C_2}(h^2-D_2)
=\chi_{C_1C_2}(h^2-\widetilde D).
\]

Also identified the top product scale `L~P^4`, `H~P=L^(1/4)` and the failure of a fixed-integer-discriminant moving-conductor theorem to attach to arbitrary moving cellwise discriminants.

### G952

Pointwise quadratic trace is Fourier-dual to a square-argument Kloosterman trace; at the relevant short lengths ordinary completion is critical. Used as frontier interpretation, not as an external theorem.

### G953

Weighted effective discriminant support is the correct quantity once positivity is taken. Its older `Q^-1` physical credit was not reused; Route423/G949 is binding.

---

## 3. Sibling task-packet orientation

Read task packets `G1009.md`, `G1010.md`, `G1011.md` only to understand the current I30 split:

- G1009: common integer discriminant extraction;
- G1010: two-spectrum effective transverse support;
- G1011: quarter-conductor composite quadratic trace.

No result from those current siblings was read or used.

Read `G1013`--`G1016` task packets only for scheduling/orientation; no mathematical claim from them was used.

---

## 4. Construction of the genuine cross-conductor trace

Starting point: one clean top repaired full-conductor row has theorem-facing form

\[
F_z(h)=b_z(h)\chi_{C_z}(h^2-\Delta_z),
\]

with the exact q/product-character output included in a scalar `a_z`.

Key chronology decision: `d` remains the same physical outer coordinate. Do not manufacture `d_1,d_2` when opening the final norm.

Defined the coherent synthesis operator

\[
(\mathcal T_d a)(h)
=\sum_{z\in\mathcal Z_d}a_zb_z(h)\chi_{C_z}(h^2-\Delta_z).
\]

Only then form

\[
\mathcal E_X=\sum_d\|\mathcal T_da\|_2^2.
\]

Opening this one final norm gives the exact cross-conductor Gram kernel

\[
\mathcal K_d(z_1,z_2)
=\sum_h b_{z_1}(h)\overline{b_{z_2}(h)}
\chi_{C_1}(h^2-\Delta_1)
\chi_{C_2}(h^2-\Delta_2).
\]

This construction directly meets the task's “combine moving conductors, discriminants and common h before positive norms” requirement on the clean theorem-facing block.

No q saving was factored out from `a_z`.

---

## 5. Coprime CRT reduction without a common integer discriminant

For `(C_1,C_2)=1`, set `L=C_1C_2` and define `Delta_tilde mod L` as the CRT class with residues `Delta_i mod C_i`.

Then exactly

\[
\chi_{C_1}(h^2-\Delta_1)\chi_{C_2}(h^2-\Delta_2)
=\chi_L(h^2-\widetilde\Delta).
\]

Important interpretive decision:

- this uses the **ordered residue pair** as the invariant;
- it does not assert equality of integer representatives across cells;
- it therefore bypasses the common-integer-discriminant hypothesis of G951-A for the *pair Gram identity*, although not for a moving-conductor quadratic-large-sieve theorem.

At top scale `L=P^(4+o(1))`, `H=P^(1+o(1))=L^(1/4+o(1))`.

---

## 6. New pair-weight coherence corollary

G950: choose one-row common approximation dimension `R<=P^(epsilon/2)` with power-small error.

For pair weights

\[
c_{12}=b_1\overline b_2,
\]

the main term lies in

\[
\operatorname{span}\{e_i\overline e_j\}_{i,j\le R},
\]

of dimension at most `R^2<=P^epsilon`.

Power-small one-row errors remain power-small after multiplication because the physical main profiles have uniform `P^o(1)` sup bounds from the compact smooth convolution class.

Conclusion: physical cross-pair h weights remain low-complexity. Arbitrary state-dependent h coding is not the G1012 obstruction.

---

## 7. New arbitrary-squarefree product-modulus Bessel proof

For odd squarefree `L`, define

\[
S_c(\Delta)=\sum_{h\in I}c_h\chi_L(h^2-\Delta).
\]

From the prime correlation and CRT,

\[
K_L(h_1,h_2)
=\sum_{\Delta\bmod L}
\chi_L(h_1^2-\Delta)\chi_L(h_2^2-\Delta)
=\prod_{p\mid L}(p1_{h_1^2=h_2^2\ (p)}-1).
\]

Expanded exactly:

\[
K_L(h_1,h_2)
=\sum_{d\mid L}(-1)^{\omega(L/d)}d\,1_{h_1^2=h_2^2\ (d)}.
\]

For each squarefree `d`, fixed `h_1` has at most `2^omega(d)` square-root classes modulo `d`; in an interval of length `H` this gives row degree

\[
\le2^{\omega(d)}(H/d+1).
\]

Schur test then yields

\[
\sum_{\Delta\bmod L}|S_c(\Delta)|^2
\le
\left(H3^{\omega(L)}+\prod_{p\mid L}(1+2p)\right)\|c\|_2^2.
\]

After division by `L`:

\[
\frac1L\sum_\Delta|S_c(\Delta)|^2
\le
\left(3^{\omega(L)}H/L+\prod_{p\mid L}(2+1/p)\right)\|c\|_2^2.
\]

For the four-prime top product this is power-scale `O(1)`; for `omega(L)=P^o(1)` it is `P^o(1)`.

No condition `(Delta,L)=1` is needed.

---

## 8. Weighted sampled fixed-L fallback and exponent ledger

For pair states at one fixed product `L`, define weighted mass `U_L`, maximal CRT-discriminant fiber mass `Omega_L`, and

\[
D_{pair,eff}(L)=U_L/\Omega_L.
\]

Using the common pair-weight space of rank `R` and the complete product-modulus Bessel operator gives

\[
\sum_{\pi}u_\pi|S_{c_\pi}(\widetilde\Delta_\pi)|^2
\ll
\Omega_L L R P^{o(1)}B^2.
\]

Pointwise Cauchy gives `H U_L B^2`, so the fallback relative factor is

\[
\frac{LR}{H D_{pair,eff}(L)}P^{o(1)}.
\]

At `L=P^4`, `H=P`, `R=P^epsilon`, the critical support is `P^(3+epsilon)`.

For a relative `P^-rho`, need

\[
D_{pair,eff}(L)\ge P^{3+rho+epsilon+o(1)}.
\]

For the desired residual `rho=2delta`, essentially `P^(3+2delta+)`.

Scope decision: this is a theorem about the **positive fallback after freezing L**. It is not promoted as a no-go for a direct moving-L operator estimate of the original Gram.

---

## 9. Fixed-L factorization and physical-d obstruction

Clean coprime balanced-semiprime sector:

\[
L=p_1p_2p_3p_4.
\]

Number of ordered decompositions `L=C_1C_2` with each `C_i` a product of two distinct prime factors is at most

\[
\binom42=6.
\]

Thus conductor movement gives only constant multiplicity after fixing `L`. In bounded-factor-count squarefree sectors the corresponding bound is `tau(L)=P^o(1)`.

One-count chronology gives only one physical `d` family of cardinality `P^(1+o(1))` in the final norm.

For robustness, also checked the deliberately over-generous model with two independent d copies: `P^2`, still below the critical `P^3` threshold.

Conclusion: known conductor factorization plus known physical shift entropy cannot attach the fixed-L Bessel theorem with any fixed saving.

No claim was made that every remaining repaired orbital/spectral label has subcritical cardinality. Rather, no frozen theorem currently proves `P^(3+)` **weighted CRT-discriminant effective support at fixed L** from those labels.

---

## 10. Moving-L obstruction and successor theorem

The complete-Delta theorem is modulus-specific. Different `L` have different residue groups and different characters. Arbitrary integer lifts cannot be used to pretend the discriminants are common across `L` without reintroducing exactly the missing G951 attachment hypothesis.

Therefore global conductor motion helps only if a theorem acts while `L` itself is moving inside the same operator, before positive `L` separation.

Minimal modular successor identified:

1. physical q calibration
   \[
   M\mathcal D_Q\ll Q^{-1+o(1)}P^6;
   \]
2. a direct moving-`(L,Delta_tilde)` two-spectrum relative-trace estimate, on the exact G950 weight class and post-DFI weights, strong enough to give an additional `P^(-2delta-)` relative factor without freezing `L`.

Stronger one-shot successor:

\[
\mathcal E_X\ll P^{11/2-2\delta+o(1)}
\]

for the actual top repaired packet with q, conductor, discriminant, and common h all in one pre-positive operator.

This one-shot theorem would automatically avoid q double spending.

---

## 11. Overlap sector

Recorded exact local common-prime algebra:

\[
\left(\frac{h^2-\Delta_1}{p}\right)
\left(\frac{h^2-\Delta_2}{p}\right)
=
\left(\frac{(h^2-\Delta_1)(h^2-\Delta_2)}p\right).
\]

Generic common-prime overlap is quartic; if `Delta_1=Delta_2 mod p` it becomes a resonant square selector away from roots. Therefore overlap does not supply a uniform quadratic CRT theorem for free.

The hostile coprime sector is sufficient to retain the quarter-product obstruction.

---

## 12. Finite diagnostic

Created:

```text
outputs/G1012/CHECKER.py
```

Initial SHA-256 after write:

```text
8341d8c215477e6c1dd3dd80da203d68e14a21c268d68f7978dd930d9adf221f
```

Ran with the local standard Python interpreter; no Lean/lake and no external package.

Output:

```text
G1012 CHECKER PASS
prime correlation identity: PASS
coprime cross-conductor CRT identity: PASS
squarefree product-modulus complete Gram identity: PASS
sample direct energy = 15802
sample Schur bound >= direct energy: True
fixed four-prime L ordered semiprime decompositions = 6
top fallback Bessel threshold: D_pair,eff >= P^(3+rho); for rho=2delta, >= P^(3+2delta)
known d1*d2 support exponent 2 is subcritical by at least one full P-power
```

Diagnostics verify finite algebra and exponent bookkeeping only. Infinite statements were proved symbolically in RESULT Section 6 onward.

---

## 13. External theorem audit

No new external theorem was used positively in G1012.

The new mathematics is elementary finite character correlation, CRT, divisor expansion, Schur test, finite-dimensional product-space approximation, and factorization counting, together with frozen project inputs.

G951's Liu theorem and G952's comparison literature were not imported as new proof inputs here. Therefore no new primary-source correction/withdrawal audit was necessary.

---

## 14. Result write

Wrote self-contained:

```text
outputs/G1012/RESULT.md
```

Initial SHA-256 returned by the file write:

```text
95cc65ae605d25b32ad38b78e65382c3890c28abae37dedbb43c5ea0ebe518cf
```

Final hash, scope validation, secret scan, and durable child completion are recorded after the validation stage below.

---

## 15. Mathematical status

G1012 does **not** claim a fixed-power I30 endpoint.

Promoted inside this child:

- exact nonseparable cross-conductor synthesis/Gram construction;
- coprime CRT pair-discriminant invariant with no common-integer lift assumption;
- low-rank pair-weight coherence;
- arbitrary odd-squarefree product-modulus complete-discriminant Bessel theorem;
- fixed-L effective-support threshold and conductor factorization obstruction.

Still open:

- a direct moving-product-modulus relative-trace theorem before positive L separation;
- physical q-baseline calibration;
- the complete I30 top endpoint;
- binary Goldbach.

---

## 16. Final validation and durable completion

Final validation after RESULT/TRACE/CHECKER write:

```text
G1012 CHECKER PASS
secret_scan findings: 0
git status --short -- outputs/G1012: ?? outputs/G1012/
```

The scope status is exactly the new child-owned directory; no write outside `outputs/G1012` was made by this child.

Final RESULT SHA-256:

```text
95cc65ae605d25b32ad38b78e65382c3890c28abae37dedbb43c5ea0ebe518cf  outputs/G1012/RESULT.md
```

Checker SHA-256:

```text
8341d8c215477e6c1dd3dd80da203d68e14a21c268d68f7978dd930d9adf221f  outputs/G1012/CHECKER.py
```

Durable child binding succeeded:

```text
goldbach-g1012-260901 session=s_d502b3c54b79d77622468dec
```

Durable child completion succeeded with completion reference:

```text
sha256:95cc65ae605d25b32ad38b78e65382c3890c28abae37dedbb43c5ea0ebe518cf
```

LWS returned `durable_task_status=completed` and legacy state `COMPLETED`.

After this completion record, the child artifacts are frozen read-only. Binary Goldbach remains OPEN.
