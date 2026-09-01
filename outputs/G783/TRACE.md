# G783 TRACE — H4 short exceptional primitive-g functional attack

Date: 2026-09-01  
Durable child: `goldbach-g783-260901`  
Local Shell logical session: `s_c480eee9d8a7ed2d4aa9d1e8`

## 0. Protocol / session / isolation

Read first:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G783.md`, SHA-256 `2025b737d942d3f227c669eea3bbd1ae2ec22ee7b5bb8fa28c14dc30a9ff35cb`;
- `tasks/BATCH_24_G746_G793_MANIFEST.md`, SHA-256 `2a576586a90f3da456ba15963d7c71d412d96a017f1e97bf2872d45fe1dfa06a`.

A new durable Local Shell logical session was created and bound to

`goldbach-g783-260901`.

Goal mode was enabled with four steps: reconstruct certified state; attack the functional; write result/trace; final freeze/validation.

No Lean/lake. No push. All Goldbach-workspace writes are confined to `outputs/G783`.

G783 is not STRICT BLIND.

## 1. Certified inputs read

The principal starting inputs were:

- hostile-certified Route361, SHA `a213eebb51c3f8f21ab97b31351d894ab70f2dda245b73b07402d3908334b4b9`;
- frozen G733, SHA `67005348cdbfec684419e2852448a1071288b439deafac23eb6d52d1c80ba1a6`;
- strict-blind G705, SHA `336de54b4d7e5fa60b36a7977096a34e2740c675100290698f8e9fbd1a1149a0`;
- G677, SHA `a344f8271477abfb95e24c90709f5a4f8665db312e4592f2ad017f2057cda871`.

While G783 was in progress, sibling G755 completed its hostile audit of G733. Before using it, G783 independently checked:

- `outputs/G755/RESULT.md` SHA-256 = `19a64f8a4b280e4c168f80b3e8eec3574c65cbf27ecbc9f989133d2c4bcd338e`;
- `RESULT.sha256` contains the same hash;
- `RESULT.md` has the read-only attribute.

Therefore G755 was used only as frozen/hash-validated evidence, not provisional evidence.

No unfinished sibling result was used positively.

No new external literature theorem was needed. Every new G783 statement is elementary arithmetic/finite Fourier algebra on the certified project coordinate.

## 2. Starting primitive-g functional

G733 gives, with

\[
d=(B,C),
\qquad
P_\perp=\prod_{p\mid C,p\nmid B}p,
\qquad
S=\prod_{p\mid d,v_p(C)=1}p,
\]

the exact parametrization

\[
h=ea,
\qquad g_h=de,
\qquad t_h=d/a.
\]

The shared-prime `a` cube is aggregated into the literal zero-extended physical coefficient

\[
\mathcal B^{sh}_{e,\lambda,\tau}(z).
\]

The fixed-z coefficient is

\[
\mathcal C^{sh}_{\lambda,\tau}(z)
=
\lambda(z)
\sum_{e\in\mathcal E(z)}
\sigma(r_{de})\mu(de)(de)^{1-\beta_0}
\chi(-Bz/(de))
\mathcal B^{sh}_{e,\lambda,\tau}(z).
\]

G755 factorizes the arithmetic support further. With

\[
e_q(z)=(z,P_\perp,\operatorname{rad}q_0),
\]

\[
P_{free}=\prod_{p\mid C,p\nmid Bq_0}p,
\]

and

\[
K(z)=\prod_{p\mid(z,P_{free}),v_p(C-Bz)=1}p,
\]

one has on base-admissible z

\[
\mathcal E(z)=\{e_q(z)f:f\mid K(z)\}.
\]

G755 also exposes the whole-cell gates

\[
q_0/(q_0,C/d)\in\{1,2\},
\qquad
(B/d,q_0)=1.
\]

## 3. First new observation: restore the physical squarefree split

The key point not used in the G755 arithmetic support factorization is the original physical factorization

\[
u=hv,
\qquad z=un=hvn,
\]

with `u` squarefree from the outer Möbius support and `n` squarefree from the long Möbius support.

Therefore every physical z is cubefree:

\[
v_p(z)\le2.
\]

This immediately deletes every fixed-z state with a cube divisor.

More importantly, for `p|P_perp`, the prime cannot divide `v` because `(v,C)=1`, and it cannot divide the shared-prime factor `a`. Hence

\[
v_p(z)=1_{p|e}+1_{p|n}.
\]

This produces a rigid local bit rule:

- exponent 0: p absent from e;
- exponent 2: p forced into e;
- exponent 1: e-bit may be optional.

The corresponding shared-prime rule for `p|S` is

\[
v_p(z)=1_{p|a}+1_{p|n}.
\]

## 4. New primitive-g support reduction beyond G755

Split G755's K(z) by the physical exponent in z:

\[
K_2(z)=\prod_{p|K(z),v_p(z)=2}p,
\qquad
K_1(z)=\prod_{p|K(z),v_p(z)=1}p.
\]

Because physical z is cubefree, K=K1 K2.

If G755 writes a candidate state as

\[
e=e_q f,
\qquad f|K,
\]

then every p|K2 is doubled in z and therefore must divide e. Since p is outside q0, it is not in e_q, so p must divide f.

Thus every physical state satisfies

\[
K_2|f,
\]

or equivalently

\[
e=e_q K_2 f_1,
\qquad f_1|K_1.
\]

This is an exact physical zero statement for every G755 arithmetic state omitting a K2 factor.

A fixed-z whole-component consequence follows. If

\[
D_\perp(z)=\prod_{p|P_\perp,v_p(z)=2}p
\]

contains a prime not in K(z), physical support forces that prime into e while G755 arithmetic support forbids it. Therefore the whole fixed-z coefficient is zero.

This is the principal positive deletion of G783.

## 5. Shared-prime a support reduction

Define

\[
S_2(z)=\prod_{p|S,v_p(z)=2}p,
\qquad
S_1(z)=\prod_{p|S,v_p(z)=1}p.
\]

The same squarefree decomposition argument gives

\[
a=S_2(z)b,
\qquad b|S_1(z)
\]

on every physical row. Hence the exact G733 aggregate may be restricted to

\[
\mathcal B_e(z)
=
\sum_{b|S_1(z)}
\widetilde{\mathcal A}_{eS_2(z)b}(z/(eS_2(z)b)),
\]

with all inherited physical/coherent/one-count selectors retained by zero extension.

## 6. New smallest physical primitive-g cube

Put

\[
\varepsilon=1-\beta_0,
\qquad
 e_0=e_qK_2.
\]

G755's remaining divisor sum reduces exactly to

\[
\sum_{f|K_1}
\mu(f)\chi(f)f^\varepsilon
\mathcal B_{e_0f}(z)
\]

up to the forced scalar from K2.

Thus only target primes satisfying all four conditions can remain optional:

1. p|C;
2. p∤Bq0;
3. p||z;
4. v_p(C-Bz)=1.

The pointwise primitive-g state count is at most τ(K1(z)).

Expanding τ(K1) by divisors gives the deterministic fixed-target average

\[
\sum_{z\le Z}\tau(K_1(z))
\le
Z\sum_{f|P_{free},f\le Z}\frac1f
\le
Z\min\left(1+\log Z,\prod_{p|P_{free}}(1+1/p)\right).
\]

This improves the branching ledger but is not by itself a weighted arbitrary-log estimate.

## 7. Optional nonconductor singleton p-transfer

For p|K1 and a physical state with p∤e, the unique p in z must lie in n. The natural transfer is

\[
(h,v,n)\mapsto(ph,v,n/p).
\]

Prime p lies outside Bq0 and has v_p(R)=1. Therefore the arithmetic skeleton transforms as

\[
g\mapsto pg,
\quad
 t\mapsto t,
\quad
 C/g\mapsto (C/g)/p,
\quad
 R/g\mapsto (R/g)/p.
\]

The character arguments differ by a factor p and the primitive gcd sign flips. Consequently the full phase-restored bare ratio is

\[
-\chi(p)p^{1-\beta_0}.
\]

This is a potentially useful signed finite-difference structure.

However the transfer changes u=hv to pu, n to n/p and g to pg. The exact physical tensor/localizer/factor/product/ratio/one-count coefficient is not known to be invariant. Therefore this is not an exact cancellation involution on the full physical packet.

## 8. Finite Fourier/Walsh attack

Index the optional K1 cube by subsets F and write

\[
B(F)=\mathcal B_{e_0\prod_{p\in F}p}(z).
\]

Then the remaining divisor functional is

\[
\sum_F \left(\prod_{p\in F}-\chi(p)p^\varepsilon\right)B(F).
\]

Walsh inversion gives multipliers

\[
M_S
=
\prod_{p\notin S}(1-\chi(p)p^\varepsilon)
\prod_{p\in S}(1+\chi(p)p^\varepsilon).
\]

This is the exact finite Fourier normal form requested by the task.

It reveals both a possible future mechanism and a present no-go:

- favorable zero-mode factors occur at χ(p)=+1 and very small epsilon log p;
- χ(p)=-1 reinforces the zero mode;
- nonzero Walsh modes swap the two factors;
- without a theorem controlling the Walsh spectrum of the actual physical B(F), there is no uniform contraction.

The exact multiplier energy is

\[
2^{-k}\sum_S|M_S|^2
=
\prod_{p|K_1}(1+p^{2\varepsilon}),
\]

so some modes are necessarily large. Fourier diagonalization alone cannot delete an arbitrary physical coefficient.

## 9. Other requested mechanisms

### Target-factor averaging

Not used. G733's exact z=ey switch already proves there is no free global e-Möbius/character oscillation after reindexing.

### Exceptional-character orthogonality

G755 shows the conductor-supported e bits are forced by z rather than forming an orthogonal family. G783's remaining optional K1 primes are all outside q0, so there is again no family of exceptional characters indexed by the state.

### Mellin transform

Route361/G705 already consumed g^{-iτ} into the real factor g^{1-β0}. G783 introduces no new g-dependent oscillatory frequency.

### Direct signed divisor estimate

The remaining exact signs are retained in the K1 Boolean functional. Taking an absolute norm loses them; without transfer-regularity or Fourier-spectrum control on the literal physical localizer, no arbitrary-log bound follows.

## 10. Diagnostics

Created `outputs/G783/check_g783.py` and `check_g783.txt`.

The diagnostic enumerates small B,C,q0,z and squarefree h,v,n skeletons, checking:

- physical E is a subset of G755 arithmetic E;
- cubefree z;
- conductor locking;
- doubled P_perp primes forced into e;
- G755 E states missing K2 are physically impossible;
- doubled S primes forced into a;
- optional p-transfer identities for g,c,M,μ and the character argument.

Final output:

```text
physical skeleton rows checked: 18648
conductor lock prime checks: 18648
forced doubled primitive-g checks: 10018
forced shared-a checks: 18648
optional p-transfer checks: 1560
fixed-z arithmetic/physical comparisons: 67890
new exact G755-E states deleted by doubled-prime forcing: 269
noncubefree fixed-z zero cases seen: 6996
G783 CHECK PASS
```

Finite checks are diagnostic only.

## 11. Final mathematical classification before freeze

Positive results:

- exact cubefree fixed-z support gate;
- exact deletion of G755 arithmetic primitive-g states omitting forced doubled target primes;
- exact whole-z deletion if a doubled P_perp prime is not in K(z);
- exact reduction of optional primitive-g cube from K(z) to K1(z);
- analogous reduction of the shared-prime a cube;
- exact optional p-transfer bare ratio;
- exact Walsh normal form and multiplier-energy identity.

No-go / open:

- no certified equality of paired physical localizers;
- no uniform Fourier contraction;
- no free target-factor character orthogonality;
- no revived independent g-Mellin phase;
- no arbitrary-log bound for the remaining singleton-prime cube;
- H4 open;
- Goldbach open.

Final verdict before validation:

`NEW EXACT PHYSICAL SUPPORT DELETION + SMALLER PRIMITIVE-g CUBE + EXACT WALSH NORMAL FORM; NO UNIFORM DELETION OF THE REMAINING SINGLETON-PRIME CUBE`.

## 12. Final freeze / validation

Authoritative final validation:

- `RESULT.md` frozen read-only;
- final RESULT SHA-256: `0a0718de2f05077ff85e43e54620b6cf780ed633c83172ccf01b74ebdb4407f8`;
- `RESULT.sha256` matches exactly;
- final checker rerun: `G783 CHECK PASS`;
- `git diff --check -- outputs/G783` clean;
- scoped Git status shows only the child-owned `outputs/G783/` directory for G783; other concurrent untracked output directories belong to sibling workers and were not touched;
- Local Shell secret scan on `outputs/G783/**`: zero findings before freeze, to be rerun after this trace append;
- expected ordinary-file set: `check_g783.py`, `check_g783.txt`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`;
- no Lean/lake; no push; no reset/clean/rebase/commit.

Final classification remains:

`NEW EXACT PHYSICAL SUPPORT DELETION + SMALLER PRIMITIVE-g CUBE + EXACT WALSH NORMAL FORM; NO UNIFORM DELETION OF THE REMAINING SINGLETON-PRIME CUBE`.

H4 remains OPEN. Goldbach remains OPEN.
