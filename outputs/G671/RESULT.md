# G671 RESULT — hostile physical-sign/symmetry audit of the U1 affine-E2 arithmetic main

Date: 2026-08-31  
Durable child: `goldbach-g671-260831`  
Logical session: `s_256e34bb422b31469b659c1c`

## Verdict

**PASS WITH TWO PRECISION REPAIRS / NO FREE PHYSICAL CANCELLATION / TWO-STAGE AFFINE-E2 TARGET REMAINS OPEN.**

G671 independently replayed the hostile-certified Route316/G657 physical-sign and symmetry ledger at one fixed adversarial even target `N`. The central conclusion survives:

\[
\boxed{
\text{no already-retained Möbius, kappa, root-number, swap, }n\text{-average, principal, or }k=0
\text{ term cancels the nonzero-}k\text{ singular-series main for free.}
}
\]

Two wording/chronology repairs are necessary:

1. **Root number:** the Gauss/root-number phase must be retained at the **linear character-expansion stage**, where it reassembles the physical reciprocal phase. It becomes harmless only after the same-character quadratic Gram is opened, because the normalized phase then multiplies its conjugate and equals `1`.
2. **`k<->-k`:** the exact safe physical symmetry is the **swap-induced Hermitian involution** `1<->2`, which simultaneously sends `k->-k` and conjugates the Gram coefficient. Ramanujan/singular-series factors are even in the shift, but there is no separately certified physical oddness law that would make the `+k` and `-k` terms cancel.

These repairs strengthen, rather than weaken, the no-free-cancellation conclusion.

No whole-U1 deletion is proved. **U1 equality remains OPEN. Goldbach remains OPEN.**

---

## 1. Fixed hostile-certified geometry

At exact U1 equality,

\[
Q_0=N^{1/2},\qquad P=N^\beta,\qquad H=N^{\beta-1/2},
\]
\[
R=H^2=N^{2\beta-1},\qquad G=N^{3/2-2\beta},
\qquad RG=Q_0,\qquad HRG=P,
\]
with compact strict

\[
\frac9{16}<\beta<\frac7{12}.
\]

On the physical prime-residual component

\[
q_i=r_ip_i,\qquad r_i\asymp R\text{ prime},\qquad p_i\asymp G\text{ prime}.
\]

For bounded nonzero determinant shift, put

\[
e=(h_1,h_2)\mid k,\qquad h_i=e a_i,\qquad (a_1,a_2)=1.
\]

Then

\[
a_2q_1-a_1q_2=(k/e)n.
\]

After fixing `r_1,r_2`, define

\[
A=a_2r_1,\qquad B=a_1r_2,\qquad C=(k/e)n.
\]

The live prime pair satisfies

\[
Ap_1-Bp_2=C,\qquad (A,B)=1,\qquad (AB,C)=1.
\]

Route316 hostile-certifies the natural affine singular series

\[
\boxed{
\mathfrak S(A,B,C)
=2C_2
\prod_{\substack{\ell\mid ABC\\ \ell>2}}
\frac{\ell-1}{\ell-2}
}
\tag{1}
\]

and the uniform gap

\[
\boxed{\mathfrak S(A,B,C)>33/32>1.}
\tag{2}
\]

G671 does **not** assume or import a Hardy--Littlewood asymptotic for the exact weighted fixed-target affine packet. Formula (1) is used to identify the arithmetic main which a future theorem must carry.

---

## 2. Exact Möbius / kappa sign ledger

A hostile audit must distinguish two different residual variables in the ancestry.

### 2.1 The original U1 `kappa=mu*mu` coordinate

The Route125 logarithmic-lift coefficient is

\[
\kappa=\mu*\mu.
\]

On the residual-free U1 atom feeding this transition anatomy its argument is `1`, hence

\[
\boxed{\kappa(1)=1.}
\tag{3}
\]

There is no latent `kappa` oscillation left to recover in the later affine prime-residual packet.

### 2.2 The later physical transition cofactor

The one-count modulus is

\[
q=pr,
\]

where `p` is the unique giant prime and `r` is the later physical residual. Exactly

\[
\mu(q)=\mu(p)\mu(r)=-\mu(r).
\tag{4}
\]

On the prime-residual component `r` is prime, so

\[
\mu(r)=-1,
\qquad
\boxed{\mu(q)=+1.}
\tag{5}
\]

The centered character interface absorbs the fixed giant-prime minus sign and writes the joint coefficient as

\[
a_n(h,r,p)=c_h\mu(r)w_n(h,r,p),
\tag{6}
\]

where `w_n` retains all one-count, smooth, gcd and reciprocity couplings. Opening the Gram gives

\[
\boxed{
\mu(r_1)\mu(r_2)=(-1)(-1)=+1.
}
\tag{7}
\]

Thus both equivalent sign conventions—using `mu(q_i)` or the factored `mu(r_i)`—give a constant positive pair. The one-count selector does not create an alternative signed factorization sum.

**Classification:** exact/proved. There is no Möbius or `kappa` sign available for a free affine-main cancellation.

---

## 3. Root-number chronology: retain linearly, cancel only quadratically

This is the principal precision repair to G657's shorthand.

Let `n` be the prime character modulus and

\[
\tau(\chi)=\sum_{x\bmod n}\chi(x)e(x/n).
\]

### 3.1 Linear character expansion

The Gauss/root-number factor is an actual phase at this stage and must be retained. For units `U,V mod n`, the exact prime-conductor identity has the form

\[
\boxed{
-\frac1{n-1}
\sum_{\chi\ne\chi_0}
\tau(\chi)\overline{\chi(U)}\chi(V)
=
-e(U\overline V/n)-\frac1{n-1}
}
\tag{8}
\]

with the corresponding fixed Fourier-sign convention of the physical packet.

Thus summing the root numbers linearly **reassembles the physical reciprocal phase**; it does not annihilate it.

### 3.2 Same-character quadratic Gram

Every nonprincipal character modulo prime `n` is primitive, and

\[
|\tau(\chi)|^2=n.
\]

For

\[
\epsilon_n(\chi)=\tau(\chi)/\sqrt n,
\]

one has

\[
\boxed{
\epsilon_n(\chi)\overline{\epsilon_n(\chi)}=1.
}
\tag{9}
\]

Therefore the normalized root-number multiplier is unitary in the positive same-character `L^2` energy. Only at this quadratic stage does the phase disappear.

After (9), it is illegal to reuse the root number as an additional signed resource: positivity has already erased it.

### 3.3 Principal mode

The principal character is exceptional and is not assigned the primitive `sqrt n` normalization. It is separated explicitly as the uniform principal projector.

**Classification:** exact finite-character algebra. G671 independently checked both (8) and (9). The existing no-root-number-gain conclusion is correct, but its chronology must be stated this way.

---

## 4. Exact principal-centered incidence Gram

For the joint coefficient (6), define the corresponding character polynomial `T_n(chi)`. Exact nonprincipal orthogonality gives

\[
\boxed{
\frac1{n-1}
\sum_{\chi\ne\chi_0}|T_n(\chi)|^2
=
\sum_{1,2}a_1\overline{a_2}
\left(
1_{h_1r_2p_2\equiv h_2r_1p_1\ (n)}
-\frac1{n-1}
\right).
}
\tag{10}
\]

The second term is exactly the uniform principal prediction.

Write the bounded congruence incidence as

\[
h_2r_1p_1-h_1r_2p_2=kn.
\tag{11}
\]

Equation (10) is the correct stage at which the normalized root-number phase has already been resolved by (9).

---

## 5. Principal centering is not `k=0` compensation

On the prime-residual component the full proportional `k=0` family collapses to the literal diagonal:

\[
\boxed{
 h_1=h_2,\qquad r_1=r_2,\qquad p_1=p_2.
}
\tag{12}
\]

But the principal projector does not delete that diagonal: on a diagonal unit pair, (10) has weight

\[
1-\frac1{n-1}\ne0.
\]

Hence exact physical/geometric `k=0` diagonal compensation remains a distinct prerequisite.

Conversely, after that diagonal is compensated, it is supported only on `k=0`. The arithmetic main studied here is supported on bounded `k\ne0`. No certified cross-shift identity identifies the two with opposite sign.

At arithmetic-main level the distinction is equally exact. The Ramanujan/divisor expansion of the singular series is

\[
\mathfrak S(A,B,C)
=
\sum_{s\mid m}
\frac{\mu^2(s)}{\phi(s)}
\sum_{\substack{d\ge1\\(d,m)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2},
\qquad m=\operatorname{rad}(|AB|).
\tag{13}
\]

The term `(s,d)=(1,1)` is exactly `1`, namely the uniform mode already removed by principal centering. Therefore

\[
\boxed{
\mathfrak S-1
=
\sum_{\substack{s\mid m,\ d\ge1,\ (d,m)=1\\(s,d)\ne(1,1)}}
\frac{\mu^2(s)}{\phi(s)}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
}
\tag{14}
\]

The principal term is already spent; the `k=0` term has disjoint support. Neither may be counted again as a cancellation of (14).

---

## 6. A coherent positive parity arithmetic mode survives

Because the affine pair is admissible,

\[
2\mid ABC,\qquad (AB,C)=1.
\]

Exactly one of the following holds.

- If `2|AB`, then the `(s,d)=(2,1)` term in (14) contributes
  \[
  \frac1{\phi(2)}=+1.
  \]
- If `2\nmid AB`, then `2|C`, and the `(s,d)=(1,2)` term contributes
  \[
  c_2(C)=+1.
  \]

Thus every admissible affine cell contains an exact same-scale positive parity mode after uniform centering.

This does **not** prove that the full signed physical sum is positive or large: the material coefficient is complex/signed and may admit a future cancellation theorem. What it proves is that the small-prime arithmetic main is not automatically removed by the existing principal projection or by coefficient-blind positivity.

**Classification:** exact/proved local arithmetic obstruction.

---

## 7. Prime-`n` averaging does not oscillate the low Ramanujan modes

Write

\[
C=cn,\qquad c=k/e\ne0,
\]

with bounded `c` and prime `n\asymp P`.

For every `d<n`, one has `(d,n)=1`, hence

\[
(cn,d)=(c,d).
\]

Since a Ramanujan sum depends only on this gcd data,

\[
\boxed{
c_d(cn)=c_d(c)\qquad(d<n).
}
\tag{15}
\]

Therefore all low Ramanujan modes are coherent as `n` varies through the prime box. In particular the parity mode from §6 does not oscillate with `n`.

G671 deliberately limits (15) to the low modes. Terms whose modulus contains the macroscopic prime `n` are not asserted to be literally independent of `n`; their corresponding Euler factor is only a power-small perturbation `1+O(1/n)`. No overstatement about the entire infinite Ramanujan expansion is needed.

**Classification:** exact/proved.

---

## 8. `1<->2` and `k<->-k`: Hermitian, not antisymmetric

For an oriented nonzero cell let

\[
(A,B,C)=
(a_2r_1,a_1r_2,(k/e)n).
\]

Swapping the two Gram copies gives

\[
\boxed{
(1,2)\leftrightarrow(2,1),\qquad
(A,B,C)\mapsto(B,A,-C),\qquad
k\mapsto-k.
}
\tag{16}
\]

The physical Gram coefficient is conjugated:

\[
\boxed{W_{21}=\overline{W_{12}}.}
\tag{17}
\]

Meanwhile

\[
\mathfrak S(B,A,-C)=\mathfrak S(A,B,C),
\tag{18}
\]

and termwise

\[
\boxed{c_d(-C)=c_d(C).}
\tag{19}
\]

Thus a nonzero swap orbit contributes

\[
W F+\overline W F
=2\operatorname{Re}(W)F,
\qquad F\in\mathbb R,
\tag{20}
\]

rather than cancelling identically.

There is no fixed point in a `k\ne0` swap orbit, since swap changes the sign of `k`; fixed points belong to the separately treated `k=0` geometry.

### Precision repair

Equation (19) is an arithmetic evenness identity. By itself it does **not** imply an independent physical rule such as

\[
W(-k)=-W(k).
\]

The exact certified physical relation is the swap-induced conjugation (16)--(17). No certified identity forces every real part in (20) to vanish.

So the safe statement is:

\[
\boxed{
\text{the }(+k,-k)\text{ physical pairing is Hermitian under swap, not an odd cancellation.}
}
\tag{21}
\]

A future theorem may still prove cancellation in the real-part orbit sum; that would be new analytic information, not a free symmetry.

---

## 9. The exact signed arithmetic-main functional

Let `Omega_*` be the exact legal set of **oriented nonzero-shift prime-residual cells** after all Route293/316 one-count, gcd, smooth/material, principal and `k=0` bookkeeping.

For `omega in Omega_*`, put

\[
A_\omega=a_{2,\omega}r_{1,\omega},
\qquad
B_\omega=a_{1,\omega}r_{2,\omega},
\qquad
C_\omega=(k_\omega/e_\omega)n_\omega.
\]

Parameterize the affine prime pair by

\[
L_{1,\omega}(t)=u_\omega+B_\omega t,
\qquad
L_{2,\omega}(t)=v_\omega+A_\omega t.
\]

Let `Psi_omega(t)` be the exact joint physical weight, retaining the actual material `c_h` factors, one-count/gcd masks, smooth/reciprocity factors and the root-number chronology in its legally reassembled form. No tensor factorization of `Psi` is assumed.

Define the matching weighted archimedean volume

\[
\mathcal V_{\Psi_\omega}
=
\int_{I_\omega}
\frac{\Psi_\omega(t)}{
\log L_{1,\omega}(t)\log L_{2,\omega}(t)}\,dt.
\tag{22}
\]

Then the arithmetic-main functional left after uniform principal centering is

\[
\boxed{
\mathcal M_{\rm arith}
:=
\sum_{\omega\in\Omega_*}
\bigl(\mathfrak S(A_\omega,B_\omega,C_\omega)-1\bigr)
\mathcal V_{\Psi_\omega}.
}
\tag{23}
\]

Equation (23) is the exact signed main that a successor theorem must **carry, cancel, or explicitly compensate**. It is a model/main functional, not an assertion that the exact affine prime-pair sum already has an asymptotic.

If `Omega_+` contains one representative from each nonzero swap orbit, (16)--(20) give the sharpened Hermitian form

\[
\boxed{
\mathcal M_{\rm arith}
=
2\sum_{\omega\in\Omega_+}
(\mathfrak S_\omega-1)
\operatorname{Re}\mathcal V_{\Psi_\omega}.
}
\tag{24}
\]

Formula (24) is the cleanest physical-sign ledger: no retained identity makes its terms vanish automatically.

---

## 10. Exact centered decomposition and the two required successor bounds

Let `mathcal I_{Psi_omega}` denote the exact weighted affine prime-pair incidence on cell `omega`, with exactly the same physical weight as in (22). Algebraically,

\[
\mathcal I_{\Psi_\omega}-\mathcal V_{\Psi_\omega}
=
(\mathfrak S_\omega-1)\mathcal V_{\Psi_\omega}
+
\left(
\mathcal I_{\Psi_\omega}
-
\mathfrak S_\omega\mathcal V_{\Psi_\omega}
\right).
\tag{25}
\]

Thus the nonzero packet after uniform principal centering and exact `k=0` compensation has **two logically distinct deficits**.

### Stage A — signed arithmetic-main cancellation / compensation

For some fixed `delta>0`, uniformly on every fixed normalized compact U1 equality cell,

\[
\boxed{
|\mathcal M_{\rm arith}|
\ll
Q_0P(\log N)^{-4-\delta}.
}
\tag{26}
\]

A legal alternative to proving (26) directly would be to identify an exact opposite physical component or introduce an explicit arithmetic projector and restore its main separately. No such already-retained component is currently certified.

### Stage B — singular-series-centered affine-E2 covariance

Prove

\[
\boxed{
\left|
\sum_{\omega\in\Omega_*}
\left(
\mathcal I_{\Psi_\omega}
-
\mathfrak S_\omega\mathcal V_{\Psi_\omega}
\right)
\right|
\ll
Q_0P(\log N)^{-4-\delta}.
}
\tag{27}
\]

The theorem must retain:

- one fixed adversarial even `N`;
- prime `n\asymp P`;
- bounded nonzero `k` and exact `e|k` descent;
- both prime residuals `r_i` and both giant primes `p_i`;
- exact one-count/gcd masks;
- the true smooth/material `c_h` coefficient;
- reciprocal/Gauss/root-number phases until the exact stage at which they reassemble or unitary-cancel;
- no re-use of a sign after a positive norm;
- no target averaging hidden inside the estimate.

Equations (26)--(27) are the precise fixed-cell successor targets. Global Route125 restoration still has to satisfy the hostile G605 normalization ledger; G671 does not promote a whole-U1 theorem.

---

## 11. Free-cancellation audit table

| proposed retained mechanism | hostile G671 verdict |
|---|---|
| original U1 `kappa=mu*mu` | **NO:** its live argument here is `1`, so `kappa(1)=1` |
| physical residual Möbius | **NO:** `mu(r_i)=-1`, pair `+1`; equivalently `mu(q_i)=+1` |
| root-number sum before positivity | **NO:** it reassembles the physical reciprocal phase |
| root number after same-character Gram | **NO:** normalized phase times conjugate is exactly `1`; sign is erased |
| `1<->2` | **NO:** conjugates the coefficient and sends `k->-k`; gives a real-part orbit |
| standalone `k<->-k` oddness | **NOT CERTIFIED:** arithmetic factor is even; no physical antisymmetry identity is known |
| prime-`n` averaging of low Ramanujan modes | **NO:** `c_d(cn)=c_d(c)` for `d<n` |
| principal-character term | **NO:** already spent removing only the uniform `(1,1)` mode |
| `k=0` diagonal compensation | **NO:** separate projector, disjoint from `k\ne0` arithmetic-main support |
| coefficient-blind positive Selberg/HL refinement | **NO:** retains the deterministic `mathfrak S-1` bias |
| genuinely new signed material/root covariance | **OPEN:** this is Stage A, not a free identity |
| singular-series-centered fixed-target covariance | **OPEN:** Stage B |

---

## 12. Independent exact diagnostics

`outputs/G671/check_g671.py` gives:

```text
sign ledger cases: 182; kappa(1)=1
parity-mode admissible triples: 3552
Ramanujan C->-C checks: 106560
prime-n low-mode coherence checks: 9100
Gauss unit-modulus checks: 28
linear root-number reassembly checks: 296
Hermitian swap-orbit checks: 12
G671 exact diagnostic checks: PASS
```

These finite checks are diagnostic only. The positive claims above are exact algebra/finite-character/Ramanujan identities or hostile-certified project interfaces.

---

## 13. Claim classification

- Route316 affine singular-series obstruction and `S>33/32`: **hostile-certified project input**.
- `kappa(1)=1`; prime-residual Möbius pair `+1`: **exact/proved**.
- linear Gauss/root-number reassembly chronology: **exact/proved finite-character identity**.
- normalized root-number cancellation in same-character Gram: **exact/proved**.
- swap-induced `(1<->2,k<->-k)` Hermitian pairing: **exact/proved**.
- standalone physical oddness under `k->-k`: **not proved; must not be assumed**.
- low-mode prime-`n` Ramanujan coherence: **exact/proved**.
- principal-centering / `k=0` separation: **exact support/bookkeeping identity**.
- existence of an already-retained free compensating term for (23): **NO certified identity**.
- Stage-A estimate (26): **OPEN / theorem target**.
- Stage-B estimate (27): **OPEN / theorem target**.
- U1 equality: **OPEN**.
- binary Goldbach: **OPEN**.

---

## 14. Parent-safe reusable statement

> **G671 hostile physical-sign certificate.** On hostile-certified Route316's U1 prime-residual nonzero affine-E2 packet, the original `kappa=mu*mu` coordinate contributes `kappa(1)=1`, while the later physical prime residual has `mu(r)=-1` and the two Gram copies give `mu(r_1)mu(r_2)=+1` (equivalently `mu(q_i)=+1`). Gauss/root-number phases must be retained in the linear character expansion, where they reassemble the reciprocal phase; only in the same-character quadratic Gram does the normalized phase cancel with its conjugate. The exact physical `1<->2` involution sends `(A,B,C,k)` to `(B,A,-C,-k)` and conjugates the coefficient, while the singular series/Ramanujan spectrum is even in `C`; hence nonzero swap orbits give `2 Re`, not antisymmetric cancellation. Low Ramanujan modes are coherent across the prime `n` because `c_d(cn)=c_d(c)` for `d<n`. Principal centering has already removed only the uniform `(s,d)=(1,1)` mode, and the separately required prime-residual `k=0` diagonal compensation has disjoint shift support. Therefore no already-retained physical term cancels the nonzero singular-series arithmetic main for free. The exact main to carry is (23)/(24), and closure of this component requires both the signed Stage-A bound (26) and the singular-series-centered Stage-B covariance bound (27), with all physical weights and fixed-target constraints retained.

**Goldbach remains OPEN.**

## Provenance

Detailed trace: `outputs/G671/TRACE.md`  
Exact diagnostic: `outputs/G671/check_g671.py`  
Diagnostic output: `outputs/G671/check_g671.txt`

No external analytic theorem is used positively in this child. No Lean/lake command was run. No push was performed. All workspace writes made by G671 are under `outputs/G671/`.