# G840 TRACE — local p-adic pair amplifier beyond phase-blind PSD Schur covers

Date: 2026-09-01
Logical session: `s_d911ac39a95fae63ec04e2a2`

## 0. Task and durable execution

Executed `tasks/G840.md`:

> At one repaired p-adic cell, design a non-phase-blind pair amplifier/projector that retains the common DFI phase and unequal cusp widths. Determine its local operator rank/norm and whether overlap density can become a true global power when multiplied across many primes.

A durable Local Shell Goal-mode session was started before substantive research. Writes were restricted to `outputs/G840`.

No unfinished Wave34 sibling output was used. In particular, G837--G839 were not read as evidence.

## 1. Protocol and maintained frontier

Read directly:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
4ef3b66796a543c5a8c6dd593f42598a47ac7f7dec5e865a43b0c0d88c38302f  tasks/G840.md
f32d409eb43e16d9db5fe0f563e71d8cb61d9b23f3d03c512abe8fbb9c510c3d  synthesis/PARENT_ROUTE_391_hostile_certified_I30_local_normalization_frontier.md
```

Also inspected `CURRENT_FRONTIER.md`, the Wave34 batch manifest, and the repaired I30 ancestry routes 344, 366 and 377.

Maintained quantitative target:

```text
E_raw    = P^(6+o(1))
E_target = P^(11/2-2 delta+o(1))
missing  = P^(1/2+2 delta)
```

Route391's mandatory qualifier was retained: any global use of the repaired p-adic normalization density must preserve the common `q,r,d,k` packet, or establish an equivalent weighted-q estimate before positive separation.

## 2. Frozen ancestry read and hash validation

The following frozen results were inspected:

```text
95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a  outputs/G743/RESULT.md
86d98e99cc8f8620eb24fc1501af0fcd9c21a8b9b408f8788747c6621ea2d35c  outputs/G748/RESULT.md
1a150aabd4804fffdc9ffd9afce9293651c549837efb04d79c263c23da75ba1c  outputs/G749/RESULT.md
de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1  outputs/G792/RESULT.md
94ab87472c3fcfbfda5d30eb7b2bdb867d8b0f973a5462681a796bd73136f6ee  outputs/G793/RESULT.md
```

Also read frozen G649, G713 and G717 for the physical I30 energy, repaired character/cusp normalization and pair-Gram rank obstruction.

Key inherited facts used:

- G743/G748/G749: on `p^e||q`, the exact product-character/common-r scalar transform plus physical d-layer has local energy density `p^{-e+o(1)}`; the p-adic q-cell has another `p^{-e}` cardinality density, but the latter must not be credited after common-q separation.
- G792: the unequal-width skew transfer has an exact coherent projector `Pi_g`, `g=(w_+,w_-)`, of norm one selecting the physical common-base k once.
- G793: phase-blind PSD covers erase DFI phases that occur only in scalar cover coefficients; matrix/Schur packaging has no hidden norm reserve.

## 3. New local phase construction

Fix one repaired prime-power cell `p^e||q`, a coherent repaired pair label, and its product character `psi` on the local unit residue space

```text
H_e = ell^2((Z/p^e Z)^x).
```

For the common DFI phase, including the harmless CRT unit `c_p`, defined

```text
ell_{d,psi}(x)
  = p^(-e) sum_{r unit mod p^e}
      conjugate(psi(r)) e_{p^e}(-c_p d r) x(r).
```

Writing

```text
v_{d,psi}(r)
  = phi(p^e)^(-1/2) psi(r) e_{p^e}(c_p d r)
```

gives exactly

```text
ell_{d,psi}(x)
  = sqrt(phi(p^e))/p^e * <v_{d,psi},x>.
```

Therefore:

```text
rank(P_{d,psi}) = 1
||P_{d,psi}||   = 1

Q_{d,psi}=ell^* ell
rank(Q)=1
||Q||=phi(p^e)/p^(2e)=p^(-e)(1-1/p).
```

The kernel of the normalized projector is

```text
phi(p^e)^(-1)
psi(r) conjugate(psi(r')) e_{p^e}(c_p d (r-r')).
```

Thus the DFI relative phase survives after the adjoint square. This is positive but not phase-blind: the phase was geometrized in the vector before positivity.

## 4. Unequal width projector and combined amplifier

Let

```text
a_+ = v_p(w_+)
a_- = v_p(w_-)
m   = min(a_+,a_-).
```

After G792's exact skew transfer, the transverse proportionality frequency `t` must satisfy `p^m|t` to recover exactly

```text
A_{p^(a_+) k} conjugate(B_{p^(a_-) k}).
```

On the finite local transverse quotient `K_L=ell^2(Z/p^L Z)`, `L>=m`, used the exact Fourier projector

```text
Pi_{m,L} e_t = 1_{p^m|t} e_t.
```

Hence

```text
rank(Pi_{m,L}) = p^(L-m)
||Pi_{m,L}||   = 1.
```

Defined the pair map

```text
T = ell_{d,psi} tensor Pi_{m,L}.
```

Exact local data:

```text
rank(T)   = p^(L-m)
||T||     = sqrt(phi(p^e))/p^e

A=T^*T
rank(A)   = p^(L-m)
||A||     = phi(p^e)/p^(2e)

Ahat=P_{d,psi} tensor Pi_{m,L}
rank(Ahat)=p^(L-m)
||Ahat||  =1.
```

Finite ambient rank density:

```text
rank(Ahat) / dim(H_e tensor K_L)
  = 1/(phi(p^e) p^m).
```

## 5. Sharp rank-density no-go

A normalized phase vector tensored with any allowed transverse basis vector is fixed by `Ahat`:

```text
X = v_{d,psi} tensor e_t, p^m|t
Ahat X = X.
```

Thus the normalized operator norm is exactly one even if the local rank density is tiny.

This proves that the width-projector density `p^{-m}` is a state-space selector density, not an arithmetic operator saving. The physical common-base-k signal is supported on the selected subspace by construction.

## 6. Tight-frame calculation

For fixed `psi`, additive orthogonality gives

```text
sum_{d mod p^e} P_{d,psi}
  = p^e/phi(p^e) * I,
```

and therefore

```text
sum_d Q_{d,psi} = p^(-e) I.
```

This is useful only when the same r-vector is tested over the complete d-family. The actual I30 vector varies with d. Choosing `X_d=v_{d,psi}` saturates every local projector, so complete-d frame orthogonality cannot be applied to an arbitrary d-dependent family.

This gives an exact finite-dimensional explanation of the G744 warning against bare d-orthogonality.

## 7. Relation to G743 scalar product-character compensation

For the special payload `x(r)=1`, the new functional becomes the exact G743/G749 scalar transform

```text
R_{p^e}(d;psi)=p^(-e) sum_r^* conjugate(psi(r)) e_{p^e}(-dr).
```

Its conductor-dependent d-valuation support is genuine and supplies the certified local normalization compensation after physical d-layer counting.

For a general moving payload `x(r)`, that support can disappear. Thus the scalar valuation selector is not a uniform operator property of arbitrary r-dependent spectral vectors. No conflict with G743/G749 occurs.

## 8. Product over primes

CRT tensorization gives for fixed global q

```text
||T_q||^2 = product_{p^e||q} phi(p^e)/p^(2e)
          = phi(q)/q^2.
```

The normalized tensor projector still satisfies

```text
||Ahat_q||=1.
```

If

```text
g=product p^(m_p),
```

the finite product rank density is

```text
1/(phi(q) g).
```

This can be `P^{-Omega(1)}`, but a tensor product of local saturating vectors still has norm preserved exactly. Therefore multiplicative local rank density does not become multiplicative operator saving.

At top q scale `q=P^(1/2+o(1))`, the unnormalized DFI row contributes at most the familiar energy factor `q^-1=P^-1/2+o(1)`, leaving the worst cell short by `P^-2delta`.

## 9. Distinction from physical overlap density

G743/G749's physical local normalization credit is

```text
p^(-min(e,M_+) - min(e,M_-)+o(1)).
```

That density can multiply to a true global power on polynomial-overlap cells, if common q remains coherent. It is different from the new width-projector rank density and must not be multiplied by an additional `g^-1` operator factor.

For overlap exponent `theta_cell` and q scale `P^alpha`, a hypothetical full q-channel would still need

```text
P^(-max(0, 1/2 + 2delta - theta_cell - alpha)+o(1)).
```

At the top q scale, this becomes `P^(-max(0,2delta-theta_cell)+o(1))`. The worst coprime cell has `theta_cell=0` and still needs `P^-2delta`.

## 10. New successor target

Defined the arithmetic angle

```text
eta_{q,d}(X)=||Ahat_{q,d}X||^2/||X||^2.
```

Rank alone does not control eta; eta can equal one on an explicit saturating vector. The viable next theorem is therefore a weighted phase-width transversality / nonseparable pair-trace estimate for the actual arithmetic state, preserving common `q,r,d,k` and all repaired packet data. At top q in the worst cell it must provide an additional `P^-2delta` average angle gain beyond the full DFI channel.

## 11. Diagnostic

Created dependency-free:

- `outputs/G840/CHECKER.py`
- `outputs/G840/checker.txt`

Final output:

```text
G840 CHECKER PASS
phase projector cases= 70
tight-frame cases= 6
width-rank cases= 42
global tensor cases= 3
max numerical error= 3.2437306639770445e-15
```

The checker verifies local projector idempotence/saturation, DFI row norm, tight frame, width rank, and global tensor bookkeeping. Finite computation is diagnostic only.

## 12. Result before sealing

Main positive result:

```text
A non-phase-blind local p-adic pair amplifier exists exactly:
phase-coded rank-one DFI Fourier line tensor exact unequal-width projector.
```

Main no-go:

```text
Its rank density can be polynomially tiny while its normalized operator norm is exactly one.
Therefore local overlap/rank density alone cannot supply the missing I30 power.
```

Main surviving analytic target:

```text
prove arithmetic transversality/delocalization of the actual moving pair state
against the phase-width image, with q,r,d,k coherent.
```

I30 remains OPEN. Goldbach remains OPEN.

## 13. Protocol guardrails

- Fixed adversarial target retained; no target averaging.
- No physical Mobius/kappa/root-number sign reused after inherited positivity.
- No unfinished Wave34 sibling output used.
- No external theorem newly invoked positively; the new claims are exact finite harmonic/Hilbert algebra built on frozen project geometry.
- No Lean/lake.
- No push.
- Writes only under `outputs/G840`.

Final scope/hash/freeze/secret-scan and durable completion are recorded after sealing below.

## 14. Sealing and durable-child binding

Pre-freeze validation returned:

```text
git status --short -- outputs/G840  -> ?? outputs/G840/
git diff --check -- outputs/G840   -> clean
trailing-whitespace findings       -> 0
built-in Local Shell secret_scan   -> 0 findings
```

`RESULT.md` was then made read-only and hashed. Frozen digest:

```text
9efae875d4ccfa88115caee2858d2bdf25d56465189700bbd2bc49191bfdb0ef  outputs/G840/RESULT.md
```

The same digest was written to `outputs/G840/RESULT.sha256`.

The durable LWS child identifier was confirmed read-only from its persisted prompt as

```text
goldbach-g840-260901
```

and bound to the logical session used for this work:

```text
goldbach-g840-260901 session=s_d911ac39a95fae63ec04e2a2
```

The logical session itself was started before substantive research; this LWS child-binding bookkeeping was performed at sealing before durable child completion.

LWS durable completion then succeeded with the frozen RESULT digest:

```text
child_task_id       = goldbach-g840-260901
durable_task_status = completed
legacy_task_state    = COMPLETED
generation           = 0
protocol_revision    = 1
completion_ref       = sha256:9efae875d4ccfa88115caee2858d2bdf25d56465189700bbd2bc49191bfdb0ef
```

`RESULT.md` was not modified after hashing. Goldbach remains OPEN.
