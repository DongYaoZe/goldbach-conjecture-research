# G1007 RESULT — canonical hostile repair of the I30 q-channel ledger

Date: 2026-09-01  
Durable child: `goldbach-g1007-260901`  
Logical session: `s_9a5ecd3dfbd38d104e34a836`

## Verdict

\[
\boxed{\textbf{G949 QUANTITATIVE REPAIR IS CORRECT: q-COHERENCE REMOVES A BLIND }Q\textbf{ TAX, BUT GIVES NO UNCONDITIONAL PHYSICAL }Q^{-1}\textbf{ SAVING FROM }P^6.}
\]

Starting again from the hostile physical energy

\[
\mathfrak E_{\rm phys}
=\sum_{d,k}|\mathcal C_{d,k}|^2
\ll P^{6+o(1)},
\tag{0.1}
\]

G1007 re-audits G837/G887/G949 and writes the q-Hilbert ledger in a form where the comparison baselines cannot be confused.

The exact repaired q-channel after the still-live DFI residue has been transformed may be written, on one dyadic block `q\asymp Q`, as

\[
F_Q(d,k)
=
\sum_{q\asymp Q}\sum_{a\in A_q}
\lambda_{q,a}R_q(d;\psi_{q,a})X_{q,a}(d,k),
\tag{0.2}
\]

where

\[
R_q(d;\psi)
=\frac1q\sum_{r\bmod q}^{*}\overline{\psi(r)}e_q(-rd).
\tag{0.3}
\]

Here `a` is the actual repaired character/cusp/orbit channel used immediately before the G837 Cauchy step, while `X` retains the downstream repaired levels, source normalizations, both moving spectra, and the G792 one-count common base `k`. Define the **exact channel-square mass**

\[
m_q:=\sum_{a\in A_q}|\lambda_{q,a}|^2,
\tag{0.4}
\]

the downstream direct-sum mass

\[
D_q:=\sum_{a\in A_q}\sum_{d\ne0,k}\|X_{q,a}(d,k)\|^2,
\tag{0.5}
\]

and the calibrated diagonal Hilbert mass

\[
\boxed{
\mathcal H_Q:=\sum_{q\asymp Q}m_qD_q.
}
\tag{0.6}
\]

Then the sharpened q-dependent version of G837 is

\[
\boxed{
\mathcal E_Q
:=\sum_{d\ne0,k}\|F_Q(d,k)\|^2
\ll P^{o(1)}\mathcal H_Q.
}
\tag{0.7}
\]

By contrast, if the q-family is positively split before using the twisted-Ramanujan coefficient, the same direct-sum mass only gives

\[
\boxed{
\mathcal E_Q\ll Q^{1+o(1)}\mathcal H_Q.
}
\tag{0.8}
\]

Thus G837/G887 genuinely save a factor `Q` **relative to the artificial blind-q majorant (0.8)**. They do not by themselves compare `\mathcal H_Q` with the physical raw energy (0.1).

That missing comparison is decisive. The hostile `P^6` theorem is a bound for a coherent physical output norm. `\mathcal H_Q` is a diagonal/direct-sum input norm after the q-channel has been lifted. In Hilbert space, a bound for the norm of a sum does not upper-bound the sum of the component norms. G837 is sharp on a one-active-q principal channel, so no uniform theorem of the form

\[
\mathcal E_Q\ll Q^{-1}\mathcal H_Q
\tag{0.9}
\]

is possible from q/r arithmetic alone.

Therefore the strongest unconditional **uniform physical** conclusion on the worst top coprime cell is

\[
\boxed{
\mathcal E_{\rm top}\ll P^{6+o(1)}
\quad\text{with no additional blind }Q\text{ loss, but with no proved fixed negative }Q\text{-power either.}
}
\tag{0.10}
\]

Equivalently, q coherence is presently a **loss-prevention theorem**, not a physical-saving theorem.

Within the G837 Hilbert route, the exact additional baseline theorem needed before one may credit a physical `Q^{-1}` is

\[
\boxed{
\mathcal H_Q
\ll Q^{-1+o(1)}P^{6+o(1)}
}
\tag{0.11}
\]

for the actual hostile-certified repaired packet at one fixed adversarial target `N`, with all DFI weights, localizers, repaired character/cusp/source factors, and the common `k` included exactly once. Equation (0.11), or an equivalent direct calibrated theorem, would combine with (0.7) to give

\[
\mathcal E_Q\ll Q^{-1+o(1)}P^{6+o(1)}.
\tag{0.12}
\]

No finalized input positively audited in G1007 establishes (0.11).

At the worst locally coprime top cell the repaired packet-square envelope from G837/G743 is

\[
m_q\le P^{o(1)}q^2,
\qquad q\asymp Q.
\tag{0.13}
\]

Hence, if one replaces the exact `m_q` by the uniform top envelope `Q^{2+o(1)}` and writes

\[
\mathcal D_Q:=\sum_{q,a,d,k}\|X_{q,a}(d,k)\|^2,
\tag{0.14}
\]

a sufficient explicit form of (0.11) is

\[
\boxed{
\mathcal D_Q\ll P^{6+o(1)}Q^{-3}.
}
\tag{0.15}
\]

The weaker scale `\mathcal D_Q\ll P^6Q^{-2}` would at best calibrate (0.7) back to the original `P^6` physical scale; it would not create a new `Q^{-1}` credit.

At `Q=P^{1/2+o(1)}`, (0.12) would give `P^{11/2+o(1)}`. The hostile target remains

\[
P^{11/2-2\delta+o(1)},
\]

so even after a genuine calibrated `Q^{-1}` theorem one still needs the separate orbital/common-k power `P^{-2\delta}`, equivalently `C^{-\delta}` at `C=P^{2+o(1)}`. Therefore G887's algebraic identity

\[
Q^{-1}C^{-\delta}=P^{-1/2-2\delta+o(1)}
\]

remains a correct **sufficient target factorization**, but it is not a product of two currently proved physical savings.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]

---

## 1. Fixed-target physical starting point and chronology

The target is one fixed adversarial sufficiently large even integer `N`. No average over Goldbach targets is introduced anywhere in G1007.

G649's hostile-certified physical packet is

\[
\mathcal C_{d,k}
=
\sum_b
\Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b),
\tag{1.1}
\]

with `a=b+d`, `a,b\asymp P`, balanced factor arrays, primitive/far/localizer restrictions, and the exterior physical normalization already accounted for in the ancestry. Its positive energy is (0.1). The literal same-`b` diagonal is only `P^{5+o(1)}` and the raw-to-target deficit is `P^{1/2+2\delta}`.

This object is already downstream of the inherited physical positive second moment. Consequently:

1. physical Mobius signs are gone;
2. inherited `\kappa` signs are gone;
3. root-number signs erased by that positivity are gone;
4. none of them may be reintroduced as oscillation in G1007.

The DFI residue phase/product-character coefficient is different. It is still present in the exact q-channel before the new Hilbert norm and may be used once to form (0.3). After that transform and the positive estimate (0.7), it is spent. G886/G887's repaired discriminant is fixed in `r,r'` on a fixed repaired cell, so there is no legal second use through a fictional `r\mapsto\Delta` oscillation.

G792's skew projector restores the source pair `(w_+k,w_-k)` from the same physical base `k` with one count and operator norm one. It is therefore neither a multiplicity cost nor a saving. G1007 keeps that one-count chronology intact in `X_{q,a}(d,k)`.

**Classification:** inherited exact/proved project input plus exact chronology.

---

## 2. The three masses that must not be conflated

The central repair is to distinguish three quantities.

### 2.1 Coherent physical/output energy

For the dyadic q-block after exact algebraic reparametrization define

\[
\mathcal E_Q
=\sum_{d\ne0,k}\|F_Q(d,k)\|^2.
\tag{2.1}
\]

This is an output norm. The hostile physical theorem controls the unsplit physical object at scale `P^{6+o(1)}`; dyadic localization costs only `P^{o(1)}` when performed by the maintained smooth partition.

### 2.2 Calibrated diagonal Hilbert mass

For the exact channelization used before G837 Cauchy, set

\[
m_q=\sum_a|\lambda_{q,a}|^2,
\qquad
D_q=\sum_{a,d,k}\|X_{q,a}(d,k)\|^2,
\]

and

\[
\mathcal H_Q=\sum_{q\asymp Q}m_qD_q.
\tag{2.2}
\]

This is a direct-sum input norm. It is positive and has forgotten all cancellation between distinct q-channels after they have been placed in separate Hilbert coordinates.

### 2.3 Blind-q positive majorant

If q is first Cauchy-separated, the same input mass appears with an additional q-family cardinality:

\[
\mathcal B_Q:=Q^{1+o(1)}\mathcal H_Q.
\tag{2.3}
\]

G837's actual achievement is the replacement

\[
\boxed{\mathcal B_Q\rightsquigarrow \mathcal H_Q.}
\tag{2.4}
\]

Nothing in this replacement identifies `\mathcal H_Q` with `P^6/Q`.

This is the exact point at which G887's phrase “full `Q^{-1}` channel restoration” is ambiguous. It is correct if the baseline is `\mathcal B_Q`; it is not proved if the baseline is the hostile physical `P^6` energy.

---

## 3. Sharpened q-dependent Hilbert lemma

G837 states its vector theorem with a uniform channel mass `M`. The actual ledger is cleaner with the q-dependent exact mass (0.4).

Assume `m_q>0`; zero-mass q's may be omitted. At fixed `(d,k)`, weighted Cauchy gives

\[
\begin{aligned}
\left\|
\sum_{q,a}\lambda_{q,a}R_q(d;\psi_{q,a})X_{q,a}(d,k)
\right\|^2
&\le
\left(
\sum_{q,a}
\frac{|\lambda_{q,a}|^2}{m_q}
|R_q(d;\psi_{q,a})|^2
\right)
\left(
\sum_{q,a}m_q\|X_{q,a}(d,k)\|^2
\right).
\end{aligned}
\tag{3.1}
\]

G837 proves pointwise for every `d\ne0`

\[
|R_q(d;\psi)|^2\le\frac{(q,d)}q.
\tag{3.2}
\]

Therefore

\[
\sum_a
\frac{|\lambda_{q,a}|^2}{m_q}
|R_q(d;\psi_{q,a})|^2
\le\frac{(q,d)}q,
\tag{3.3}
\]

and G837's elementary divisor estimate gives

\[
\sum_{q\asymp Q}\frac{(q,d)}q
\ll\tau(|d|)=P^{o(1)}.
\tag{3.4}
\]

Summing (3.1) over the physical `(d,k)` proves

\[
\boxed{
\mathcal E_Q\ll P^{o(1)}\mathcal H_Q.
}
\tag{3.5}
\]

No target average, spectral independence, or regularity in `d,k` is used. The downstream vectors may depend arbitrarily on `q,d,k` and contain the entire common-k orbital packet.

**Classification:** `proved_lemma`, obtained by a q-dependent weighted-Cauchy sharpening of frozen G837.

---

## 4. Exact blind-q comparison

Suppose instead one ignores the special `R_q` arithmetic before splitting q. Since `|R_q|\le1`, channel Cauchy at fixed q gives

\[
\left\|
\sum_a\lambda_{q,a}R_qX_{q,a}
\right\|^2
\le
m_q\sum_a\|X_{q,a}\|^2.
\tag{4.1}
\]

A second Cauchy over the `Q^{1+o(1)}` moduli in the dyadic block yields

\[
\mathcal E_Q
\ll
Q^{1+o(1)}
\sum_{q\asymp Q}m_qD_q
=
Q^{1+o(1)}\mathcal H_Q.
\tag{4.2}
\]

Thus the q-coherent theorem wins exactly one formal factor `Q` against this particular positive architecture.

This gain is real and should be kept in future theorem design. But (4.2) is a *larger auxiliary majorant*, not the hostile physical starting energy. Removing an artificial loss is not the same mathematical assertion as gaining below the original physical bound.

**Classification:** exact Hilbert-space algebra.

---

## 5. Why `P^6` does not calibrate `\mathcal H_Q`

The logical gap can be stated without any analytic-number-theory input.

Let `U` denote the exact coherent map from q-direct-sum data to the physical output. The physical theorem bounds

\[
\|UX\|^2.
\]

The diagonal mass `\mathcal H_Q` is a positive norm on the input direct sum. There is no general reverse inequality

\[
\|X\|_{\rm diag}^2\ll\|UX\|^2
\]

because distinct q-channels may cancel after applying `U`.

Two hostile models make the obstruction exact.

### 5.1 One-active-q sharpness

Take one `q_0\asymp Q`, one channel, the principal character, and a nonzero physical `d` divisible by `q_0`. Then

\[
R_{q_0}(d;1)=\frac{\varphi(q_0)}{q_0}\asymp1.
\tag{5.1}
\]

Support `X` only on this channel. Then

\[
\mathcal E_Q\asymp\mathcal H_Q.
\tag{5.2}
\]

Hence no uniform theorem

\[
\mathcal E_Q\ll Q^{-1}\mathcal H_Q
\]

can follow from G837's q/r transform. This is the same sharpness mechanism already identified in G837/G949, now expressed in the calibrated mass notation.

### 5.2 Cancellation destroys any reverse calibration

Even abstractly, two nonzero direct-sum vectors can map to opposite physical outputs. Then the coherent output energy can be zero while the direct-sum mass is positive. Therefore an upper bound

\[
\mathcal E_Q\le P^{6+o(1)}
\]

cannot imply any upper bound at all for `\mathcal H_Q` without additional structural information on the actual I30 q-packet.

This is why the baseline theorem (0.11) is genuinely new analytic content, not a bookkeeping identity hidden in G649/G743/G837.

**Classification:** proved no-go / exact Hilbert-space countermodel.

---

## 6. Where the old local q-density was already spent

Frozen G743/G748 re-certified the repaired Route344 normalization. On a p-adic cell `p^e||q`, with

\[
r_\pm=(e-v_p(S_\pm))_+,
\]

the positively separated repaired plus/minus character-cusp coefficient mass is

\[
p^{r_++r_-+o(1)}.
\tag{6.1}
\]

The still-coherent common-r transform together with the physical d-layer contributes `p^{-e+o(1)}`, while the density of the q valuation cell contributes another `p^{-e+o(1)}`. Their proved local ledger is

\[
p^{r_++r_--2e+o(1)}
=
 p^{-\min(e,M_+)-\min(e,M_-)+o(1)}
\le P^{o(1)}.
\tag{6.2}
\]

Thus the locally coprime sector is the worst normalization cell and overlap can only help at this stage.

G749 correctly warned that the second density cannot be inserted after q has already been positively split. G837 supplies the missing q-coherent/Bessel architecture needed to avoid that extra q-Cauchy debt. The correct promoted physical statement is therefore:

\[
\boxed{\text{the repaired interface can stay at the hostile }P^{6+o(1)}\text{ scale without an additional q-family loss}.}
\tag{6.3}
\]

The q-cell density in (6.2) has already participated in obtaining the neutral repaired normalization. Crediting a new `Q^{-1}` below `P^6` from the same q-family merely because G837 avoids q-Cauchy would spend that normalization resource twice unless (0.11) is proved independently.

This is the canonical reconciliation of G743/G749/G837/G887/G949.

**Classification:** proved project input plus new bookkeeping consequence.

---

## 7. Actual repaired channel mass and top-coprime calibration

G837 records the repaired pair packet-square envelope

\[
m_q
\le
P^{o(1)}
\frac{q^2}{(q,S_+)(q,S_-)}.
\tag{7.1}
\]

This is an envelope for the exact channel mass (0.4); the exact `m_q` may be smaller because of the actual channel support and grouping.

On the hostile worst locally coprime top cell,

\[
(q,S_+)=(q,S_-)=1,
\qquad q\asymp Q,
\]

so

\[
m_q\le Q^{2+o(1)}.
\tag{7.2}
\]

Let

\[
\mathcal D_Q
:=
\sum_{q\asymp Q}\sum_{a,d,k}\|X_{q,a}(d,k)\|^2.
\tag{7.3}
\]

Then

\[
\mathcal H_Q\le Q^{2+o(1)}\mathcal D_Q.
\tag{7.4}
\]

Consequently:

- to use (3.5) merely to recover the hostile scale `P^{6+o(1)}`, it is sufficient to prove
  \[
  \mathcal D_Q\ll P^{6+o(1)}Q^{-2};
  \tag{7.5}
  \]
- to obtain a genuine physical `Q^{-1}` below that scale, it is sufficient to prove the stronger
  \[
  \boxed{
  \mathcal D_Q\ll P^{6+o(1)}Q^{-3}.
  }
  \tag{7.6}
  \]

Equation (7.6) is only the uniform-envelope version. The canonical minimal theorem is (0.11), because it uses the exact `m_q` rather than replacing every q by its worst-case `Q^2` packet mass.

No frozen input proves (7.5) or (7.6) for the arbitrary G837 direct-sum payload. The exact physical representation may still be bounded by `P^6` without such a positive direct-sum estimate because it keeps cancellations that `\mathcal H_Q` has discarded.

---

## 8. Strongest unconditional saving, including overlap sectors

There are two different statements.

### Uniform worst-cell statement

The worst repaired normalization sector is locally coprime. On that sector, G837's one-active principal-channel example survives and there is no fixed negative q-power in the Bessel constant. Therefore the strongest currently proved uniform physical exponent improvement below `P^6` attributable solely to keeping q coherent is

\[
\boxed{Q^0=P^{o(1)}\text{ only; no fixed-power saving}.}
\tag{8.1}
\]

The useful content is the avoidance of a possible *positive* factor `Q`.

### Easier overlap sectors

G837 also proves positive-safe support savings on powerful overlap sectors. If the forced support divisor satisfies `h(q,\psi)\ge H`, the active q multiplicity is

\[
\ll P^{o(1)}(Q/H+1).
\]

Thus sectors with `H=P^{\eta}` can have a genuine `P^\eta` incidence improvement relative to blind q-Cauchy. G743/G748 also give deterministic overlap normalization credit `\mathfrak D_{\rm cell}^{-1}`.

These are real cellwise improvements, but they do not alter the uniform I30 frontier because the locally coprime top sector is nonempty and has no such fixed-power reserve.

---

## 9. Minimal successor theorem and the endpoint after it

For the G837/G887 route, the minimal baseline statement that licenses the phrase “physical `Q^{-1}` q-channel saving” is:

> **Calibrated I30 q-direct-sum theorem.** On each hostile-certified top repaired dyadic q-cell for one fixed adversarial target `N`, with the exact Route344 character/cusp/source weights, DFI normalizations, localizers, both moving spectra, and G792 common-k one-count retained, the diagonal Hilbert mass (0.6) satisfies
> \[
> \mathcal H_Q\ll Q^{-1+o(1)}P^{6+o(1)}.
> \tag{9.1}
> \]

Then the proved q-dependent G837 lemma (3.5) gives the desired physical q-block estimate

\[
\mathcal E_Q\ll P^{6+o(1)}Q^{-1}.
\tag{9.2}
\]

A direct theorem proving (9.2) without passing through `\mathcal H_Q` is of course also sufficient, but then the `Q^{-1}` is supplied by that direct pair theorem, not by G837 alone.

At the top scale

\[
Q=P^{1/2+o(1)},
\]

(9.2) becomes

\[
P^{11/2+o(1)}.
\]

The required endpoint is

\[
P^{11/2-2\delta+o(1)}.
\]

Hence a further independent common-k/orbital saving `P^{-2\delta}` is still necessary. In G887's clean top orbital notation with `C=P^{2+o(1)}`, this is `C^{-\delta}` (safely `C^{-\eta}` with `\eta>\delta` after restoration losses).

Thus the exact live program is two genuinely separate theorems:

1. calibrated q-direct-sum mass `\mathcal H_Q\ll P^6/Q` if one wants physical q credit;
2. full-conductor common-k/orbital power `C^{-\eta}`.

The existing G837 theorem proves neither baseline theorem 1 nor orbital theorem 2; it proves the transfer `\mathcal E_Q\ll P^{o(1)}\mathcal H_Q` once theorem 1 is supplied.

---

## 10. No new external theorem is used positively

G1007's new claims are Hilbert-space algebra, the elementary weighted-Cauchy sharpening of G837, and logical calibration/no-go statements. The arithmetic estimate

\[
|R_q(d;\psi)|^2\le(q,d)/q,
\qquad
\sum_{q\asymp Q}(q,d)/q\ll\tau(|d|)
\]

is used as a frozen proved project input from G837, where it was proved directly rather than imported from literature.

The physical `P^6` ledger, one-count/common-k geometry, repaired packet masses, and local compensation chronology are used as finalized project inputs from G649/G743/G748/G749/G792. G887/G949 are the explicitly requested objects under audit.

Therefore G1007 invokes no new external theorem positively, and no new correction/withdrawal status audit is required for the new result.

No target averaging. No Lean/lake. No push.

---

## 11. Finite diagnostics

`outputs/G1007/CHECKER.py` checks only diagnostics, not proofs:

1. on prime principal channels, choosing `d` divisible by `q` gives `|R_q(d;1)|\asymp1`, numerically violating any hypothetical universal `E\le H/Q`;
2. a two-channel cancellation model has zero coherent output with positive direct-sum mass, illustrating why `P^6` output control cannot reverse-calibrate `\mathcal H_Q`;
3. the top exponent identities
   \[
   P^6/Q=P^{11/2},\qquad C^{-\delta}=P^{-2\delta}
   \]
   at `Q=P^{1/2}`, `C=P^2`;
4. the distinction between a no-loss direct-sum calibration `D_Q\sim P^6Q^{-2}` and a genuine-q-saving calibration `D_Q\sim P^6Q^{-3}` under the worst `m_q\sim Q^2` envelope.

Diagnostics are subordinate to the exact arguments in Sections 3--5.

---

## 12. Provenance

Finalized/read-only project inputs inspected directly:

```text
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a  outputs/G743/RESULT.md
86d98e99cc8f8620eb24fc1501af0fcd9c21a8b9b408f8788747c6621ea2d35c  outputs/G748/RESULT.md
1a150aabd4804fffdc9ffd9afce9293651c549837efb04d79c263c23da75ba1c  outputs/G749/RESULT.md
de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1  outputs/G792/RESULT.md
ed5bbd9017c45e8f923481d44a94f1885e3f33bc3bc5cabf0d817ae6077607d1  outputs/G837/RESULT.md
09d93ed8515933cb9826eae8d1a12c4f946a781b5318b032c121e8d9f888f181  outputs/G887/RESULT.md
52260c100685ea22b766cb418e9358292fe2281f64f958f83fd7b45e96d92040  outputs/G949/RESULT.md
```

Protocol/task hashes:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
b1edc0fa28947049450f2916e72c753cc0ef38208339ab7c0d60bfb793d4f573  tasks/G1007.md
```

No unfinished sibling is used positively.

---

## 13. Classification table

| Claim | G1007 status |
|---|---|
| hostile physical raw energy is `P^(6+o(1))` | **finalized project input / G649** |
| physical signs erased before I30 may be reused | **NO / forbidden** |
| G792 common base `k` has exact one-count, norm-one projector | **finalized project input** |
| repaired q-residue factors as product-character `R_q` before new positivity | **PASS / G837-G887 project input** |
| q-dependent calibrated mass `H_Q=sum_q m_q D_q` | **defined canonically here** |
| `E_Q << P^o H_Q` | **PROVED here from G837 by weighted Cauchy** |
| blind q-split gives `E_Q << Q^(1+o) H_Q` | **PROVED exact** |
| G837 therefore removes an artificial q-family factor `Q` | **YES** |
| removal of that artificial factor proves `P^6 -> P^6/Q` | **NO** |
| `P^6` output bound controls `H_Q` from above | **NO / exact Hilbert no-go** |
| one-active principal q rules out uniform `E_Q << H_Q/Q` | **YES / sharp countermodel** |
| strongest uniform physical q saving below `P^6` currently proved | **NONE at fixed-power scale** |
| keeping q coherent prevents an extra `Q` loss | **YES** |
| powerful overlap sectors can be easier | **YES / G837-G743 input** |
| exact extra baseline needed for physical `Q^-1` in G837 route | **`H_Q << P^6/Q`** |
| worst-coprime uniform-envelope sufficient form | **`D_Q << P^6/Q^3`** |
| G887 `Q^-1 C^-delta` algebra is a valid sufficient target | **YES** |
| both factors in that target are currently proved physical savings | **NO** |
| I30 | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## Bottom line

The q-ledger now has one unambiguous baseline.

The hostile physical theorem starts at `P^{6+o(1)}`. After the exact product-character residue transform, G837 proves a strong q-coherent operator bound. Written with the actual q-dependent channel-square masses, it says

\[
\mathcal E_Q\ll P^{o(1)}\mathcal H_Q,
\qquad
\mathcal H_Q=\sum_{q\asymp Q}m_qD_q.
\]

A blind q split would instead cost `Q\mathcal H_Q`, so q coherence really does eliminate one artificial factor `Q`. But the physical `P^6` estimate controls the coherent output, not `\mathcal H_Q`. No reverse calibration is available, and a one-active principal-q channel shows that G837 itself cannot contribute an extra uniform negative q-power.

Accordingly the canonical physical statement is

\[
\boxed{P^{6+o(1)}\ \text{is preserved without a q-Cauchy debt; it is not yet improved to }P^{6+o(1)}/Q.}
\]

To claim the latter inside the G837 route one must first prove the genuinely new baseline theorem

\[
\boxed{\mathcal H_Q\ll P^{6+o(1)}/Q.}
\]

Only after that calibration may G837 transfer the `Q^{-1}` to the coherent output. At top scale an additional independent `P^{-2\delta}` orbital/common-k theorem is still required. I30 and Goldbach remain open.
