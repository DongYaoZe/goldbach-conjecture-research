# G671 TRACE — hostile audit of the U1 affine-E2 physical-sign / symmetry ledger

Date: 2026-08-31
Durable child: `goldbach-g671-260831`
Logical session: `s_256e34bb422b31469b659c1c`

## 0. Protocol and scope

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G671.md` first. Work is at one fixed adversarial even Goldbach target `N`; no target averaging is introduced. The child is a hostile audit of Route316/G657, not a closure attempt.

Writes are restricted to `outputs/G671/`. No Lean/lake command is used and no push is performed.

The task asks whether any already-retained physical sign or symmetry cancels, for free, the nonzero-shift affine-E2 arithmetic main left after principal/uniform centering. The answer after independent replay is **no**, with two precision repairs to the wording of the existing ledger:

1. Gauss/root-number phases are not `+1` at the linear character-expansion stage. They must be retained there and reassemble the physical reciprocal phase. Only after opening the same-character quadratic Gram do normalized root numbers cancel against their conjugates.
2. The safe `k<->-k` statement is the exact swap-induced Hermitian orbit `(1<->2, k<->-k)`. Arithmetic Ramanujan factors are even in `C`, but an independent physical odd/even law for the material coefficient must not be assumed beyond that swap identity.

Neither repair changes Route316's no-free-cancellation verdict.

## 1. Sources read and provenance

Required hostile-certified inputs:

- Route316: `synthesis/PARENT_ROUTE_316_hostile_certified_U1_affine_E2_singular_series_obstruction.md`
- G657 RESULT/TRACE.

To audit physical chronology independently, also read the certified ancestry / exact algebra:

- Route253 (centered joint-character incidence), Route262 (nonzero-shift gcd collapse), Route293 (prime-residual affine-E2 target);
- G550 (physical one-count `q=pr`, `mu(q)=-mu(r)` convention);
- G575 (exact joint character Gram coefficient);
- G579 (prime full-conductor root-number reassembly identity);
- G583 (distinguishes original U1 `kappa=mu*mu` residual from later physical cofactor);
- G597/G605 (prime-residual zero-shift literal diagonal and normalization repair);
- G628 (no-free-lunch affine-E2 theorem target);
- G646 (singular-series arithmetic-main obstruction).

No external analytic theorem is used positively in G671. Therefore the protocol's primary-source gate is vacuous for the new claims: the positive statements below are finite character identities, Möbius identities, Ramanujan identities, or certified project interfaces.

Hashes recorded before writing:

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- G671 task: `ca03360b80b063fbde2721e5a47c34f0868b25fa767806de33b89cebfec1c0b9`;
- Route316: `fc0a299bf9b65fe507226d72f6446e5e131c2f8ed27d7bd5a531ef3db5cbbbcc`;
- G657 RESULT: `7b5ad5210b4d9c8cc8e47c76fdf445d574d9cd75e7e39a1ac26e2c2071ed2892`;
- G579 RESULT: `3a9b6d8269e89c5eede5ae8142194fdffb1503e1424446af5ab71099277ddc00`;
- G575 RESULT: `9b6fdc073149784138ba6c4bd7b173e239b06dba3daa07d27285d1ddbc524b43`;
- G550 RESULT: `f30c153f3f415b25da5eae0d28d3d073a5004c6164664f7fb74dc2c80585549e`;
- G605 RESULT: `840f54149a65fbdf4064b6088cfe3ed57f58aee4168fa3312c88bec74440b1a7`;
- G628 RESULT: `ce135378d3e58026e3fbc154896fce87ae906166b6c1cf237b00bfdfb19b2773`.

## 2. Certified live geometry

At exact U1 equality,

\[
Q_0=N^{1/2},\quad P=N^\beta,\quad H=N^{\beta-1/2},
\]
\[
R=H^2=N^{2\beta-1},\quad G=N^{3/2-2\beta},
\qquad RG=Q_0,\quad HRG=P,
\]
with compact strict `9/16<beta<7/12`.

On the physical prime-residual component

\[
q_i=r_ip_i,\qquad r_i\asymp R\text{ prime},\qquad p_i\asymp G\text{ prime}.
\]

For nonzero bounded shift, write

\[
e=(h_1,h_2)\mid k,\quad h_i=e a_i,\quad (a_1,a_2)=1,
\]
so the affine relation is

\[
a_2q_1-a_1q_2=(k/e)n.
\]

Fixing residual primes gives

\[
A=a_2r_1,\qquad B=a_1r_2,\qquad C=(k/e)n,
\]
\[
Ap_1-Bp_2=C,\qquad (A,B)=1,\qquad (AB,C)=1.
\]

Route316 hostile-certifies the natural singular series

\[
\mathfrak S(A,B,C)
=2C_2\prod_{\substack{\ell\mid ABC\\\ell>2}}
\frac{\ell-1}{\ell-2},
\]
with uniform `mathfrak S>33/32>1` on admissible cells.

G671 does not import an affine Hardy--Littlewood asymptotic. The singular series is used only to define the deterministic arithmetic-main functional that a future theorem must compensate/estimate.

## 3. Physical Möbius / kappa sign audit

There are two different residual coordinates in the ancestry and they must not be conflated.

### 3.1 Original U1 kappa coordinate

The Route125 logarithmic-lift coefficient is `kappa=mu*mu`. On the residual-free U1 atom feeding the later transition anatomy its argument is

\[
r_{U1}=1,
\]
so exactly

\[
\boxed{\kappa(1)=1.}
\]

There is no hidden kappa oscillation to recover at the later affine prime-residual stage.

### 3.2 Later physical cofactor

The one-count transition modulus is

\[
q=pr,
\]
with giant `p` prime and physical residual `r` squarefree. G550 records

\[
\mu(q)=\mu(p)\mu(r)=-\mu(r).
\]

On the prime-residual component `r` itself is prime, so

\[
\mu(r)=-1,
\qquad
\mu(q)=+1.
\]

The centered character interface factors the fixed giant-prime minus sign into the normalization and writes the joint coefficient schematically as

\[
a_n(h,r,p)=c_h\mu(r)w_n(h,r,p).
\]

After opening the Gram, the two residual copies contribute

\[
\boxed{\mu(r_1)\mu(r_2)=(-1)(-1)=+1.}
\]

Thus either convention (`mu(q_i)` or factored `mu(r_i)`) gives a constant positive pair. The one-count selector prevents an artificial multiplicity/sign sum over alternative `q=pr` representations.

**Conclusion:** no Möbius/kappa sign remains to average on this component. Any later use of such a sign after the positive Gram would be double counting a sign already fixed/erased.

## 4. Gauss/root-number chronology — precision repair

This is the main chronology point of G671.

### 4.1 Linear stage: the phase must be retained

For prime modulus `n`, every nonprincipal character is primitive. Let

\[
\tau(\chi)=\sum_{x\bmod n}\chi(x)e(x/n).
\]

The root-number/Gauss factor participates linearly in the character expansion. It is not legitimate at this stage to replace it by its modulus.

The exact prime-conductor reassembly identity audited in G579 has the form, for units `A,B mod n`,

\[
-\frac1{n-1}\sum_{\chi\ne\chi_0}
\tau(\chi)\overline{\chi(A)}\chi(B)
=
-e(A\overline B/n)-\frac1{n-1}
\]
(up to the fixed Fourier sign convention used by the physical packet).

So the Gauss phases reconstruct the physical reciprocal phase plus the explicit principal correction. They do **not** provide a mysterious extra cancellation when summed linearly.

### 4.2 Quadratic same-character stage: the normalized phase is unitary

For nonprincipal primitive `chi mod n`,

\[
|\tau(\chi)|^2=n.
\]

Hence

\[
\epsilon_n(\chi)=\tau(\chi)/\sqrt n
\]
has unit modulus. When the same character mode is paired with its conjugate in the positive Gram,

\[
\boxed{\epsilon_n(\chi)\overline{\epsilon_n(\chi)}=1.}
\]

Only **here** may the normalized phase disappear. The resulting exact character orthogonality is the physical incidence Gram; after this positive step the root number cannot be re-used as a sign to cancel the affine arithmetic main.

### 4.3 Principal character is separate

The principal character is not a primitive nonprincipal mode and must not be assigned the `sqrt n` normalization. Its contribution is the explicit uniform projector and is handled by principal centering.

**Repair:** G657's final conclusion is correct, but the safe chronology is “retain root number linearly; unitary-cancel it only in the same-character quadratic Gram.”

## 5. Exact principal-centered Gram

G575/Route253 gives, for the joint coefficient `a_n(h,r,p)`, the nonprincipal character identity

\[
\frac1{n-1}\sum_{\chi\ne\chi_0}|T_n(\chi)|^2
=
\sum_{1,2}a_1\overline{a_2}
\left(
1_{h_1r_2p_2\equiv h_2r_1p_1\ (n)}
-\frac1{n-1}
\right).
\]

The `-1/(n-1)` term is the uniform principal prediction. This identity is already quadratic; the normalized root-number phase has been legally resolved by the chronology above.

Writing the bounded incidence as

\[
h_2r_1p_1-h_1r_2p_2=kn,
\]
separates the literal `k=0` geometric Gram from `k!=0` affine correlations.

## 6. Principal centering and k=0 compensation are different projectors

On the prime-residual component the complete proportional `k=0` family collapses to the literal diagonal:

\[
h_1=h_2,\qquad r_1=r_2,\qquad p_1=p_2.
\]

But principal centering does not remove that diagonal. On a diagonal unit pair the nonprincipal projector has weight

\[
1-\frac1{n-1},
\]
not zero. Hence exact geometric/physical diagonal compensation is still separately required.

Conversely, once the `k=0` diagonal is compensated, that compensating term has support only on `k=0`; it has no exact support overlap with the nonzero-shift arithmetic main. It cannot be borrowed a second time to remove a `k!=0` singular-series bias.

The uniform principal mode has likewise already been spent: in the Ramanujan/divisor expansion of `mathfrak S`, it is exactly the `(s,d)=(1,1)` term equal to `1`. Principal centering removes that `1`, not the remaining `mathfrak S-1` modes.

## 7. Ramanujan decomposition and low-mode prime-n coherence

Put

\[
m=\operatorname{rad}(|AB|).
\]

Route316/G657 uses the exact expansion

\[
\mathfrak S(A,B,C)
=
\sum_{s\mid m}\frac{\mu^2(s)}{\phi(s)}
\sum_{\substack{d\ge1\\(d,m)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
\]

The `(s,d)=(1,1)` term is exactly `1`; therefore

\[
\mathfrak S-1
=
\sum_{\substack{s\mid m,\ d\ge1,\ (d,m)=1\\(s,d)\ne(1,1)}}
\frac{\mu^2(s)}{\phi(s)}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
\]

### Parity mode

Since `2|ABC` and `(AB,C)=1`, exactly one of `2|AB` or `2|C` holds.

- If `2|AB`, the divisor mode `(s,d)=(2,1)` contributes `+1`.
- If `2\nmid AB`, then `2|C`, and `(s,d)=(1,2)` contributes `c_2(C)=+1`.

Thus a same-scale positive parity arithmetic mode survives uniform centering on every admissible cell. This is an obstruction to a **free coefficient-blind** cancellation, not a positive lower bound for the complete signed physical sum.

### Prime-n coherence

Write `C=cn`, where `c=k/e` is bounded nonzero and `n~P` prime. For every `d<n`, automatically `(d,n)=1`, hence

\[
(cn,d)=(c,d),
\]
and therefore exactly

\[
\boxed{c_d(cn)=c_d(c).}
\]

So all low Ramanujan modes `d<n` are coherent as `n` runs through the prime box. In particular the parity mode does not oscillate with `n`.

Scope repair: this statement is about the low modes. Modes containing the large prime `n` are not claimed to be literally independent of `n`; their Euler effect is `1+O(1/n)` and is not the source of the fixed parity obstruction.

## 8. Swap and k-sign symmetry — exact safe formulation

For an oriented nonzero-shift cell, set

\[
A=a_2r_1,\qquad B=a_1r_2,\qquad C=(k/e)n.
\]

Exchanging the two copies sends

\[
(1,2)\leftrightarrow(2,1),
\qquad
(A,B,C)\mapsto(B,A,-C),
\qquad k\mapsto-k.
\]

The Gram coefficient transforms by Hermitian conjugation:

\[
W_{21}=\overline{W_{12}}.
\]

The arithmetic factor is real and invariant:

\[
\mathfrak S(B,A,-C)=\mathfrak S(A,B,C),
\]
because it depends on the prime divisors/local root data of `ABC`, and Ramanujan sums satisfy

\[
c_d(-C)=c_d(C).
\]

Therefore every nonzero swap orbit contributes, at arithmetic-main level,

\[
W F+\overline W F=2\operatorname{Re}(W)F,
\qquad F=(\mathfrak S-1)\mathcal V,
\]
not zero identically.

There is no fixed point in a nonzero orbit because swap changes `k` to `-k`; fixed points belong to `k=0` and were separately compensated.

### Precision repair concerning `k->-k`

Arithmetic evenness `c_d(-C)=c_d(C)` does **not**, by itself, prove a standalone physical law `W(-k)=-W(k)` or `W(-k)=W(k)`. The exact physical symmetry certified here is the swap-induced map, which gives conjugation. No certified property of the material coefficient says that all resulting real parts vanish. Thus no odd-sign cancellation is available for free.

A future theorem could still prove cancellation of the real-part orbit sum. That would be a genuinely new signed covariance theorem, not an existing symmetry identity.

## 9. Exact arithmetic-main functional to carry

Let `Omega_*` denote the exact legal oriented nonzero-shift prime-residual cells after all one-count, gcd, smooth/material and principal/zero-shift bookkeeping.

For `omega in Omega_*`, let

\[
A_\omega=a_{2,\omega}r_{1,\omega},\quad
B_\omega=a_{1,\omega}r_{2,\omega},\quad
C_\omega=(k_\omega/e_\omega)n_\omega.
\]

Let `Psi_omega(t)` denote the exact joint physical weight along the affine parameter `t`, including the material `c_h` factors, smooth/one-count/gcd masks and reciprocal/root-number chronology in its legally reassembled form. Do not tensor-factor `Psi` unless an exact factorization is proved.

For the affine prime forms

\[
L_{1,\omega}(t)=u_\omega+B_\omega t,
\qquad
L_{2,\omega}(t)=v_\omega+A_\omega t,
\]
define the matching weighted archimedean volume

\[
\mathcal V_{\Psi_\omega}
=
\int_{I_\omega}
\frac{\Psi_\omega(t)}{
\log L_{1,\omega}(t)\log L_{2,\omega}(t)}\,dt.
\]

Then the deterministic arithmetic-main functional left by uniform principal centering is

\[
\boxed{
\mathcal M_{\rm arith}
:=
\sum_{\omega\in\Omega_*}
\bigl(\mathfrak S_\omega-1\bigr)
\mathcal V_{\Psi_\omega}.
}
\]

This is the exact object a future proof must carry/cancel/compensate. It is **not** asserted here that the actual affine prime-pair incidence equals `mathfrak S V`; such an asymptotic remains open for the exact fixed-target weighted packet.

Choosing one representative `Omega_+` from each swap orbit gives the equivalent Hermitian form

\[
\boxed{
\mathcal M_{\rm arith}
=
2\sum_{\omega\in\Omega_+}
(\mathfrak S_\omega-1)
\operatorname{Re}\mathcal V_{\Psi_\omega}.
}
\]

This displays precisely why swap symmetry is not a cancellation identity.

## 10. Exact centered-covariance decomposition and successor targets

Let `mathcal I_{Psi_omega}` be the exact weighted affine prime-pair incidence on cell `omega` with the same physical weight and prime restrictions. Add and subtract the singular-series model:

\[
\mathcal I_{\Psi_\omega}-\mathcal V_{\Psi_\omega}
=
(\mathfrak S_\omega-1)\mathcal V_{\Psi_\omega}
+
\bigl(\mathcal I_{\Psi_\omega}-\mathfrak S_\omega\mathcal V_{\Psi_\omega}\bigr).
\]

Thus after principal centering and exact k=0 compensation the nonzero packet splits into two logically distinct tasks.

### Stage A — signed arithmetic-main cancellation/compensation

For some fixed `delta>0`, prove on every fixed normalized compact equality cell

\[
\boxed{
|\mathcal M_{\rm arith}|
\ll Q_0P(\log N)^{-4-\delta}.
}
\]

A future exact opposite physical component or an arithmetic projector with separately restored main could replace direct cancellation, but one of these mechanisms must be proved.

### Stage B — singular-series-centered covariance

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
\ll Q_0P(\log N)^{-4-\delta}.
}
\]

Both targets retain fixed adversarial `N`, prime `n~P`, bounded nonzero shifts, the physical prime residuals and giant primes, exact one-count/gcd masks, material/smooth weights, and the correct root-number chronology.

These are raw fixed-cell targets. Global Route125 restoration must still obey the hostile G605 normalization ledger; G671 makes no whole-U1 deletion claim.

## 11. Audit of all proposed free cancellation mechanisms

1. **Original kappa sign:** `kappa(1)=1`; no oscillation.
2. **Physical prime-residual Möbius:** `mu(r_i)=-1`, pair `+1`; equivalently `mu(q_i)=+1`.
3. **Root number:** linearly reconstructs the reciprocal phase; quadratically becomes unitary `1`; no spare sign after positivity.
4. **Swap / k sign:** exact Hermitian conjugation + arithmetic evenness; orbit is `2 Re`, not zero.
5. **Prime-n average:** low Ramanujan modes satisfy `c_d(cn)=c_d(c)`; parity mode is coherent.
6. **Principal term:** already subtracts only the uniform `(1,1)` mode.
7. **k=0 compensation:** disjoint shift support from the nonzero arithmetic main.
8. **Positive Selberg/asymptotic refinement:** cannot remove a deterministic `mathfrak S-1` main without signed arithmetic centering.

No already-retained physical term supplies an exact opposite copy. The only unresolved possibility is genuinely new cancellation in the actual material/root-number weighted orbit sum (Stage A) or a newly identified compensating physical projector/component.

## 12. Exact diagnostic checker

`outputs/G671/check_g671.py` independently checks:

- original `kappa(1)=1`, physical prime residual signs and `mu(q)=+1` samples;
- parity-mode anatomy on admissible `(A,B,C)` triples;
- `c_d(-C)=c_d(C)`;
- `c_d(cn)=c_d(c)` for prime `n` and every `d<n` in the sample range;
- `|tau(chi)|^2=n` and normalized unit modulus for nonprincipal characters modulo sample primes;
- the **linear** G579 root-number reassembly identity, not just the quadratic modulus-one identity;
- Hermitian swap-orbit algebra.

Current output:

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

Finite checks are diagnostic only; the exact claims in the RESULT are proved algebraically.

## 13. Claim classification

- Route316 singular-series obstruction: hostile-certified project input.
- `kappa(1)=1`, prime-residual Möbius pair `+1`: exact/proved identities.
- linear Gauss reassembly chronology: exact finite-character identity, independently replayed.
- normalized same-character root-number cancellation: exact/proved identity.
- swap-induced `(1<->2,k<->-k)` Hermitian pairing: exact Gram symmetry.
- standalone odd physical `k->-k` cancellation: **not proved / must not be assumed**.
- low Ramanujan prime-n coherence: exact/proved identity.
- principal versus k=0 projector separation: exact support/bookkeeping identity.
- free cancellation of nonzero arithmetic main by retained terms: **NO certified identity**.
- Stage-A signed arithmetic-main bound: OPEN.
- Stage-B singular-series-centered covariance bound: OPEN.
- U1 equality: OPEN.
- binary Goldbach: OPEN.
## 14. Final verification / freeze ledger

- Re-ran `check_g671.py`: PASS on all exact diagnostic families.
- UTF-8 reads succeed for all task artifacts and there is no U+FFFD replacement character.
- An intermediate validation assertion falsely treated Markdown variable syntax `` `n` `` as a PowerShell newline token; localization showed this was a validator bug, not file corruption. The validator was corrected to use encoding-safe ASCII coverage anchors.
- Task-coverage check passes for the sign ledger, root-number chronology, principal/k=0 split, prime-n Ramanujan coherence, swap/k-sign audit, arithmetic-main functional, Stage A, Stage B, and explicit OPEN status.
- `git diff --check -- outputs/G671` passes (files are task-owned untracked artifacts).
- A task-local secret-pattern scan found no private-key/API-token patterns.
- Workspace operations in this logical session that created/modified research artifacts target only `outputs/G671/`; LWS registry/session operations occur in the supervisor repository as required by the durable protocol.
- `RESULT.md` was frozen read-only.
- Frozen `RESULT.md` SHA-256:
  `d5b99e33021fb619e1bd0d9c734793fbccf8ee471cc3afb2e74d548ed3600aaa`.
- The same hash is stored in `outputs/G671/RESULT.sha256` and was verified against the frozen file.
- No Lean/lake command was run. No push was performed.

## 15. Durable completion receipt

LWS `child-complete` succeeded without spawn/reconciliation repair:

- child: `goldbach-g671-260831`;
- durable task status: `completed`;
- legacy task state: `COMPLETED`;
- generation: `0`;
- protocol revision: `1`;
- completion reference:
  `sha256:d5b99e33021fb619e1bd0d9c734793fbccf8ee471cc3afb2e74d548ed3600aaa`.

The frozen `RESULT.md` was not modified after hashing/completion.
