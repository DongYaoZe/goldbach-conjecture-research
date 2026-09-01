# G892 RESULT — M1 signed cross-modulus coherent-scalar theorem

Date: 2026-09-01
Durable session: `s_f224a5f88e60ac0b05920053`

## Verdict

**PARTIAL POSITIVE THEOREM + SHARPER EXACT HARD-CORE REDUCTION.**

G892 uses the exact G843 coherent-line scalar coefficient `c_s` as the theorem-facing object and never replaces the fresh character fiber by a positive `L2` norm before the new reduction.

The strongest result proved is:

1. On the favorable-coprime relative-trace sector of frozen G842, the coherent scalar component carried by primitive divisor shells `d >= K^eta` satisfies, for every fixed `0 < eta < 1`,

   `|sum_s c_s^(d>=K^eta)| << A R K^(2-eta+o(1)).`

   This is a genuine fixed-K-power component deletion. The gain is obtained pointwise in the signed relative trace before any positive outer envelope is applied. Both physical Möbius signs, both centered semiprime coefficients, the common one-count selector, and every still-live kappa/root-number sign remain present until after that trace gain is secured.

2. The survivor `d < K^eta` admits a new exact physical-row simplification. On every compact common-quotient cell, for all sufficiently large fixed adversarial `N`, the entire geometric relative-trace shell has only its zero translate. Thus

   `T_C^(d<K^eta)(rho)`

   becomes exactly

   `C W(r0/R) * D_eta(C)`,

   where

   `D_eta(C) := sum_{d|C, d<K^eta} mu(d)/d`.

   There is no remaining Kloosterman/Poisson oscillation in the physical quotient variable on this small-shell core. The signed divisor coefficient `D_eta(C)` remains and is not replaced by an absolute value.

3. The exact affine row arithmetic then makes the surviving coherent scalar a four-structure shifted covariance. At fixed physical `(a,r)` one has

   `q_j = q0 + a j`,

   `b_j = (N0 + q_j r)/a`,

   and for `Delta = j2-j1`,

   `q_2 = q_1 + a Delta`,

   `b_2 = b_1 + r Delta`.

   Therefore the hard coefficient is literally of the form

   `mu(q) mu(q+a Delta) beta_K^o(b) conjugate(beta_K^o(b+r Delta))`

   times the exact one-count/localizer/sign factor and the small-shell scalar `D_eta(C)`.

4. G892 does **not** prove a fixed-K-power bound for this final small-shell four-structure covariance. In particular, the `d=1` identity orbit survives. Frozen G841 also shows that replacing the semiprime structures by a generic scalar profile and solving the resulting affine Möbius problem with a fixed power would already imply a fixed zero-free strip for zeta, so a generic scalar BDH shortcut is not a routine existing theorem. This is a reduction/obstruction, not an impossibility theorem for the true joint centered-semiprime packet.

5. The weakest sufficient M1 power is unchanged and exact: **any fixed positive power is enough**. If the remaining coherent small-shell core is bounded by

   `A R K^(2-delta+o(1))`

   for any fixed `delta>0`, then after combining the G842 high-shell deletion and the G843 fresh low-conductor collar, the hard M1 packet has exponent

   `delta_eff = min(delta, eta, rho) > 0`.

   Frozen G560 then converts this by the one outer Cauchy step into a physical M1 gain `K^(-delta_eff/2)`. The threshold is therefore `delta=0+`; there is no positive numerical minimum.

Current primary literature checked on 2026-09-01 does not supply the missing theorem. Blomer--Pascadi 2607.24311v1 is a fixed-modulus bilinear Kloosterman theorem. Wright I 2604.25177v2 and Wright II 2608.27732v1 average moduli only after an absolute value and deliver logarithmic distribution strength; Wright II additionally requires genuine inherited subdyadic support for its new gain. None estimates the signed moving-modulus four-structure scalar above.

**M1 remains OPEN. Binary Goldbach remains OPEN.**

---

## 1. Dependency gate and chronology

The task packet explicitly warned that G824 and G830 were unfinished at dispatch.

At the G892 dependency gate:

- G824 had subsequently become frozen/read-only and hash-valid. Its `RESULT.md` SHA-256 is
  `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`.
  G824 is an M2 theorem and is not used positively in the G892 M1 proof.
- G830 had a read-only/hash-valid blind freeze, SHA-256
  `4f87f517dcbc715953b68b7c5b3e45cbec03765432d3ae2360676bfda2fbe255`,
  but its later `RESULT.md` still had no `RESULT.sha256` at the dependency gate. No G830 final result is used positively. Its blind-freeze material concerns H4 and is also mathematically irrelevant to G892.

Positive frozen M1 inputs used here are:

- G560 RESULT — `0328c4ce3030c1b6d6717d94553ca39a7745d7c96142e6fef66da15bb93194e9`;
- G563 RESULT — `584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36`;
- G757 RESULT — `7a8a09179d8dc6272e8e522c18a0bcfd94f138a3cd06dcbe02067426c147fdd9`;
- G786 RESULT — `c529de082a7e59211c2e23a0102b2b4a67e414a1cd088d950083eb0f2e30faf3`;
- G788 RESULT — `618be1e499555859c1fa008c9742a888d9d47da533f8ed868ea31b6b23088da3`;
- G841 RESULT — `2474605b822623300e4341b6fe3b8171071609eebda950b36e024c49780f690b`;
- G842 RESULT — `549c5af666f99c70e2b2fba846031627a8e630924509f164c4a6bbd667da4bd8`;
- G843 RESULT — `85a8953960fafd19ec44d96a463196f9854ab0aeb70f914ae8d3374a731d15cd`.

Protocol SHA-256:
`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Task SHA-256:
`3f3e46e2e4fda0634f630adc20b920a578463431ce14e5d63bbef520f5e738df`.

No unfinished sibling is promoted positively.

---

## 2. G843 coherent scalar as the only theorem-facing character object

Fix one complete legal physical state `s` before any new positive norm in the fresh detector characters. G843 defines the high coherent unit vector `u_s` and the scalar

`c_s := <F_s,u_s>`.

If `M_s` is the normalized mass of the fresh high-product-conductor character pairs, then the exact high-character evaluation is

`T_s(F_s) = sqrt(M_s) c_s`.

On the exact physical locus all fresh detector characters evaluate at `1`, so if `a_s` is the complete physical signed coefficient,

`c_s = a_s sqrt(M_s)`.

The coefficient `a_s` still contains all live physical information: schematically

`mu(q1) mu(q2) * kappa_s * epsilon_s * beta_K^o(b1) * conjugate(beta_K^o(b2))`

multiplied by the exact common one-count selector, smooth weights, unit/gcd/separation masks, and any sign not already legally spent upstream.

G843 proves

`|C_hard-C_coh| << A R K^(2-rho+o(1))`

for every fixed fresh collar exponent `rho>0`, where

`C_coh = sum_s c_s`.

Thus the missing M1 theorem is a theorem for the scalar sequence `(c_s)`, not for an ambient character Hilbert space.

---

## 3. Insert the G842 nonseparable relative trace before positivity

On the favorable-coprime G842 sector, the two circle phases combine exactly into one primitive relative trace. Put

`C = c1 c2`

and let `rho mod C` be the CRT relative quotient coordinate. For a compact common-quotient cell with weight `W(r0/R)`, G842 proves the exact trace

`T_C(rho) = C * sum_{d|C} mu(d)/d * sum_{k in Z} W((rho-k C/d)/R).`

All four physical arithmetic structures remain outside this trace linearly before any positive norm.

Accordingly, after refining the state index if necessary, write

`a_s = A_s T_C(rho_s)`,

where `A_s` contains all signed physical arithmetic coefficients except the primitive-shell Möbius coefficient already displayed inside `T_C`. Then the G843 coherent scalar is

`c_s = sqrt(M_s) A_s T_C(rho_s)`.

This is an exact theorem-facing combination of G843 and G842 on their common favorable physical sector. No character-fiber `L2` norm has occurred.

---

## 4. Coherent high-shell cross-modulus component theorem

Fix `0<eta<1` and put `Y=K^eta`. Split

`T_C = T_C^(<Y) + T_C^(>=Y)`

according to the primitive divisor `d`.

Frozen G842 proves pointwise, before spending the outer arithmetic signs,

`|T_C^(>=Y)(rho)| << C K^(-eta+o(1))`

on the strict M1 favorable-coprime cell. Only after this pointwise factor is obtained does G842 invoke the inherited positive physical envelope, yielding

`|sum_s A_s T_C^(>=Y)(rho_s)| << A R K^(2-eta+o(1)).`

Since `0 <= sqrt(M_s) <= 1`, inserting the G843 coherent multiplier cannot increase that same pointwise-positive restoration. Therefore

**Theorem 4.1 — coherent high-shell component**

For every fixed `0<eta<1`,

`|sum_s c_s^(>=K^eta)| << A R K^(2-eta+o(1))`

on the favorable-coprime G842 sector.

This is a genuine fixed-power M1 component theorem for the exact G843 scalar coefficients.

The gain does not come from a second use of `mu(q1)mu(q2)` or of the centered semiprime signs. Those structures are simply retained intact until after the trace has already supplied `K^(-eta)`. Hence the sign chronology is legal.

This theorem does not restore the non-favorable circle sectors; it is not a full M1 theorem.

---

## 5. New exact small-shell flattening theorem

The useful new fact in G892 concerns the physical location of the survivor `d<Y`.

G560's exact affine grid can be written

`q_j = q0 + a j`,

`r_k = c + a k`,

`b_{j,k} = B0 + q0 k + c j + a j k`,

with

`a b_{j,k} - q_j r_k = N0`.

Fix one `k` and put `r0=r_k`. Then

`b_{j,k} = b_{0,k} + r0 j`.

On the exact physical support used by G842,

`rho == r0 (mod C)`.

Choose the representative `rho=r0`, which is legitimate because `r0~R` while `C/R~Q` and hence `r0<<C` on the strict cell.

Let the compact cell weight satisfy

`supp W subset [-B,B]`

and

`|r0|/R <= B0_cell`

for fixed constants `B,B0_cell` determined by the dyadic partition.

For a nonzero geometric translate `k_geo` and a divisor `d<Y`,

`|(r0-k_geo C/d)/R| >= C/(dR) - |r0|/R >= V/Y - B0_cell`,

where

`V := C/R`.

Frozen G842 has

`V = Q K^(o(1))`.

On strict M1,

`Q=N^(1/2)`,

`K=N^(kappa+o(1))`,

with `kappa<=1/12`. Therefore for any fixed `0<eta<1`,

`V/Y = N^(1/2-kappa eta+o(1)) >= N^(5/12+o(1)) -> infinity`.

Hence, for all sufficiently large `N`,

`V/Y > B+B0_cell`.

Every `k_geo != 0` term is then exactly outside the support of `W`.

**Theorem 5.1 — physical small-shell flattening**

For every fixed `0<eta<1`, on a compact common-quotient cell and for all sufficiently large fixed adversarial `N`,

`T_C^(d<K^eta)(rho)`

is exactly

`C W(r0/R) D_eta(C)`,

where

`D_eta(C) = sum_{d|C, d<K^eta} mu(d)/d`.

No estimate is used after the support separation. This is an exact finite identity on the physical locus.

For rapidly decaying noncompact `W`, the same argument gives arbitrary fixed-power/logarithmic tail suppression after a standard fixed-complexity truncation, but G892's proved exact statement is the compact-cell version.

### Meaning

The small-shell survivor has **no remaining geometric `rho` oscillation**. The relative trace has compressed to a signed scalar divisor coefficient. The `d=1` identity contribution is explicit inside `D_eta(C)` and cannot be declared negligible pointwise. Proper small divisors may still cancel it arithmetically, but no uniform fixed-K-power bound for that truncated divisor coefficient is proved here.

---

## 6. Restricted physical row arithmetic: exact four-structure covariance

Fix the physical `(a,r)` row. The determinant equation gives

`b_j = (N0+q_j r)/a`.

For `Delta=j2-j1`, exact subtraction yields

`q_2-q_1 = a Delta`,

`b_2-b_1 = r Delta`.

Equivalently,

`q_2 = q_1+a Delta`,

`b_2 = b_1+r Delta`.

The determinant identity is then

`q_2 b_1-q_1 b_2 = N0 Delta`.

After Theorem 5.1 the small-shell coherent scalar packet therefore has the exact schematic form

`sum Phi_X * sqrt(M_X) * D_eta(C_X)`

`    * mu(q) mu(q+a Delta)`

`    * beta_K^o(b) conjugate(beta_K^o(b+r Delta))`,

where `Phi_X` contains every other legal signed or positive factor: common one-count data, kappa/root-number factors still live at this chronology, smooth localizers, unit/gcd/separation masks, circle normalization, and the scalar `C_X W_X(r/R)`.

This is the sharp G892 theorem-facing hard core.

It couples **the same shift `Delta` simultaneously in the two physical arithmetic directions**:

- Möbius shift: `q -> q+a Delta`;
- centered semiprime shift: `b -> b+r Delta`.

The two are constrained by the fixed-target equation `a b-q r=N0`. No target average has been introduced.

This exact form is materially stronger than the generic phrase “restricted coefficients c_s”: it says precisely what the restricted coefficient subspace is after the relative-trace oscillation has been exhausted.

---

## 7. What can and cannot be gained from centering at this point

The factors `beta_K^o` are true centered semiprime coefficients, but frozen G563/G757 explicitly forbid assuming they are pointwise small or that scalar centering alone removes the determinant-local covariance.

Therefore G892 does **not** make either illegal step:

- it does not replace `beta_K^o(b1) conjugate(beta_K^o(b2))` by a generic positive `L2` norm and later reuse centering;
- it does not assert that the shifted semiprime covariance has mean zero on every physical affine row.

Frozen G841 gives a useful obstruction to a simpler escape. In the bounded Ramanujan/affine Möbius model, every fixed mode contains an untwisted coprime Mertens channel. A generic fixed-power affine Möbius BDH theorem strong enough for M1 would, with natural dyadic uniformity, imply a fixed zero-free strip for zeta. No unconditional theorem of that strength is known.

This does **not** rule out the exact joint four-structure covariance above. The centered semiprime factors could in principle cancel the Mertens channel before positivity. It only shows why throwing them away and solving a scalar Möbius problem is not a routine literature attachment.

---

## 8. Weakest K-power sufficient for M1

Frozen G560 proves that the trivial critical moment is

`M_R << A R K^2 N^(o(1))`.

One outer Cauchy step transfers a moment bound

`M_R << A R K^(2-delta) N^(o(1))`

to

`|D_R^(1)| << H Q R K^(-delta/2) N^(o(1))`.

Thus **any fixed `delta>0` is sufficient**.

For the present G892 decomposition, suppose a future theorem proves on the small-shell coherent core

`|C_coh^small| << A R K^(2-delta+o(1))`

for some fixed `delta>0`, and suppose the non-favorable circle sectors are separately restored with at least a fixed positive power. Combining:

- G892/G842 high primitive shells: exponent `eta`;
- G843 fresh low-product-conductor collar: exponent `rho`;
- future small-shell four-structure theorem: exponent `delta`;

produces

`delta_eff = min(delta,eta,rho)`

before the final G560 outer Cauchy transfer.

Choose fixed `eta,rho` larger than a desired tiny `delta` if necessary. Therefore the infimum of sufficient exponents is zero:

`delta_required = 0+`.

A theorem with `delta=10^(-6)` is structurally sufficient on a compact fixed-power strict-M1 cell. `delta=0` is not.

---

## 9. Current primary-literature interface audit

No external theorem is used positively in Sections 3--8. The proved new statements use frozen project theorems plus exact algebra/support separation. Current external sources were checked only for literal interface compatibility.

### 9.1 Blomer--Pascadi, 2026

Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1, submitted 27 July 2026. The arXiv record was current on 2026-09-01 and showed no later version or withdrawal.

The theorem is a bilinear Kloosterman bound for a fixed modulus `c`; in the square-root critical range its advertised saving is `c^(-1/32)`.

It does not attach to the G892 small core because Theorem 5.1 has already removed the Kloosterman kernel there. What remains is a moving-modulus affine covariance with two Möbius and two centered-semiprime arithmetic slots. Freezing the modulus and applying a fixed-modulus absolute bound would destroy precisely the cross-modulus signed structure G892 is required to retain.

### 9.2 Wright I, 2026

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2, revised 7 August 2026. The record was current on 2026-09-01.

Its distribution theorem has the structural form

`sum_{q~Q} |E_q| << X (log X)^(-A)`.

Two mismatches are decisive:

1. the absolute value is inside the modulus sum, so signed cross-modulus cancellation of the actual `c_s` cannot occur;
2. the conclusion is arbitrary logarithmic saving, not a fixed `K^(-delta)` on a fixed-power M1 cell.

### 9.3 Wright II, 2026

Thomas Wright, *Trilinear Kloosterman fractions II: subdyadic intervals and nearly balanced convolutions*, arXiv:2608.27732v1, submitted 27 August 2026. This was the newest directly relevant primary source found and was still v1 on 2026-09-01.

Its main distribution theorem again has

`sum_{q~Q} |E_q| << X (log X)^(-A)`.

The new trilinear input gains power when theorem-facing variables already live in genuine subdyadic intervals. The exact G892 small-shell row has full `j`/affine support unless some new arithmetic localization theorem is proved first. Artificially partitioning the whole family and then restoring it positively does not preserve the required cross-modulus signed scalar.

### Literature conclusion

No current source found has literal hypotheses that simultaneously retain:

- fixed adversarial target `N`;
- moving affine moduli `q` and `q+a Delta`;
- both physical Möbius signs;
- both true centered semiprime coefficients at `b` and `b+r Delta`;
- the exact common one-count selector;
- the small-shell scalar `D_eta(C)` without moduluswise positivity;
- a fixed `K^(-delta)` gain for any `delta>0`.

No claim is made that such a theorem is impossible.

---

## 10. Sharp successor theorem

After G892 the cleanest sufficient theorem is no longer a character theorem or a Kloosterman theorem.

Fix a compact strict-M1 cell, fixed adversarial even `N`, and fixed small `eta>0`. On every legal favorable small-shell state use

`q_2=q_1+a Delta`,

`b_2=b_1+r Delta`,

`a b_1-q_1 r=N0`,

and retain the exact coefficient

`sqrt(M_X) D_eta(C_X) Phi_X`

without moduluswise absolute values.

Prove for some fixed `delta>0`

`| sum_X sqrt(M_X) D_eta(C_X) Phi_X`

`    * mu(q_1) mu(q_2)`

`    * beta_K^o(b_1) conjugate(beta_K^o(b_2)) |`

`<< A R K^(2-delta+o(1)).`

Call this the **M1 small-shell coherent affine four-structure theorem**.

A complete successor must also restore the non-favorable circle sectors with a compatible fixed power.

Any proof must extract its gain before a positive norm separates the two Möbius factors or the two centered semiprime factors. It may use reciprocity, dispersion, relative trace, additive Fourier analysis, or a new semiprime correlation theorem, but if it first replaces these four arithmetic slots by arbitrary Hilbert coefficients then G843's coherent-line saturation obstruction applies.

---

## 11. Diagnostic checker

`outputs/G892/CHECKER.py` is diagnostic only. It verifies finite instances of:

- `a b_{j,k}-q_j r_k=N0`;
- `q_2-q_1=a Delta`;
- `b_2-b_1=r Delta`;
- `q_2 b_1-q_1 b_2=N0 Delta`;
- positivity of the exponent `1/2-kappa eta` for representative `eta<=1` under `kappa<=1/12`;
- the compact-support inequality proving all nonzero small-shell geometric translates are outside support when `V/Y>B+B0_cell`.

Recorded output:

```text
affine_identity_checks 5000
eta=1/10: worst V/Y exponent=59/120
eta=1/4: worst V/Y exponent=23/48
eta=1/2: worst V/Y exponent=11/24
eta=1: worst V/Y exponent=5/12
support_separation_checks 60000
G892_DIAGNOSTICS_PASS
```

Finite computation is not evidence for the infinite conjecture; the proofs are the exact algebra and asymptotic support inequalities displayed above.

---

## 12. Claim ledger

| Claim | G892 status |
|---|---|
| G843 `c_s` is the theorem-facing high coherent scalar | frozen exact input |
| `c_s=a_s sqrt(M_s)` on physical support | frozen G843 / exact |
| insertion of G842 relative trace before fresh-fiber positivity | **PASS / exact on common favorable sector** |
| coherent high shells `d>=K^eta` | **PROVED fixed-power component bound `A R K^(2-eta+o(1))`** |
| physical quotient equals affine row slope `r0=c+a k` | **PROVED exact** |
| small shells `d<K^eta` have only zero geometric translate | **PROVED on compact cells** |
| exact small-shell scalar `C W(r0/R) D_eta(C)` | **PROVED** |
| exact pair shifts `q2=q1+a Delta`, `b2=b1+r Delta` | **PROVED** |
| final hard core is a two-Möbius/two-centered-semiprime affine covariance | **PROVED exact reduction** |
| small-shell scalar itself has uniform fixed-K-power pointwise saving | **NOT PROVED** |
| full small-shell four-structure covariance has fixed `K^(-delta)` | **OPEN** |
| non-favorable circle sectors restored with fixed power | **OPEN** |
| BP 2607.24311 directly attaches | **NO / fixed modulus and wrong post-flattening object** |
| Wright I directly attaches | **NO / moduluswise absolute value + log strength** |
| Wright II directly attaches | **NO / same sign/strength mismatch plus subdyadic hypothesis** |
| weakest sufficient K exponent | **any fixed positive delta; infimum 0** |
| target averaging used | **NO** |
| sign reused after positivity | **NO** |
| M1 closed | **NO / OPEN** |
| Goldbach proved | **NO / OPEN** |

---

## Bottom line

G892 makes the G843 successor theorem more concrete and proves a nontrivial part of it.

The large primitive relative-trace shells already give a legal fixed `K` power for the exact coherent scalar while every physical arithmetic sign remains unspent. But the small shells behave in the opposite way: on the exact affine physical row, their geometric translates separate so strongly that the relative trace loses all quotient oscillation and collapses to one signed scalar divisor coefficient.

The remaining M1 obstruction is therefore not “find a stronger character large sieve” and not even “find a stronger Kloosterman bound.” It is the explicit fixed-target shifted covariance

`mu(q) mu(q+a Delta) beta_K^o(b) conjugate(beta_K^o(b+r Delta))`

under `a b-q r=N0`, with the one-count/masks and the small primitive-divisor scalar retained coherently across moving moduli.

Any fixed positive `K` power on that object would be enough for M1 bookkeeping. No current theorem checked here proves it.

**M1 remains OPEN. Goldbach remains OPEN.**
