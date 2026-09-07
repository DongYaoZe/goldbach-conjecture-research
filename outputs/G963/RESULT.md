# G963 RESULT — hostile duplicate of the G898 second correction

Date: 2026-09-01
Target: one fixed adversarial sufficiently large even integer `N` throughout.
Goldbach status: **OPEN**.

## Executive verdict

**G898 verdict: REPAIR -> PASS after one explicit global-consistency repair.**

G963 did not find a fatal sign defect, one-count defect, or source-range failure in G898's second Buchstab correction. The frozen G898 rectangle transfer is genuinely source-legal and its coefficient sign is correct. Its certified root

\[
1.7510557131<a_2<1.7510557132
\]

survives independent reconstruction.

However, G898's written proof omits one logically necessary lemma. It proves the old-level two-exposed-prime transfer only on its favorable rectangle `R`, then uses the linear-sieve differential-difference identity to interpret the rectangle improvement as a replacement inside the already assembled one-Buchstab lower-sieve coefficient. That replacement is legitimate only after the **complete second-Buchstab family** has first been shown controllable at the old level. G898 never states that global family lemma.

The omission is repairable from the frozen repaired geometry. On G898's first-prime box

\[
\frac{393}{2000}\le s\le\frac{79}{400},
\]

we are on the third anatomy branch

\[
\vartheta(s)=\frac{57}{64}-\frac{3s}{2}.
\]

For every physical second Buchstab prime exponent `0<t<s`, the old-level two-placement cover needs

\[
\vartheta(s)>s+2t.
\]

But

\[
\vartheta(s)-s-2t>\vartheta(s)-3s
\ge
\left(\frac{57}{64}-\frac{3}{2}\frac{79}{400}\right)
-3\frac{79}{400}
=\boxed{\frac3{1600}}>0.
\]

Thus the complete second-prime family is old-level transferable with a fixed principal margin. The no-medium branch remains inside the frozen Proposition-3.2/DoubleDivisor range, and the moving-cutoff elementary error remains power-saving because

\[
s+2t<3s\le\frac{237}{400}<1.
\]

After inserting this lemma, the differential-difference reassembly is legal and G898's local rectangle correction may be subtracted exactly once.

**Comparison with G901:** G901's general finite assignment-polytope framework structurally subsumes the G898 transfer: the G898 improved cell is the assignment with the smaller exposed prime `m` in `Q_2` and the larger `ell` placed in `Q_1` or `Q_3`. G901's actual numerical certificate, however, uses a different favorable triangle and a product block `Q_2=ell p`, so G898 remains an independent nonzero witness of second-Buchstab improvement rather than a duplicate numerical cell. At the time G963 read it, G901 had no `RESULT.sha256` and was not read-only, so it is used only as **provisional comparison evidence**, never as a premise.

Numerically, the provisional G901 construction is much stronger: it certifies its own candidate point `a=1.7510548`, while an independent diagnostic gives G898's repaired coefficient still above `1.9728` there by about `8.3364e-6`. Therefore, **if G901 later freezes and survives hostile audit, it should numerically supersede G898; G898 should still be retained as an independently legal correction architecture.**

The sharp classification is therefore:

- G898 as written: **REPAIR** (missing complete-old-family lemma);
- G898 after the explicit `3/1600` repair: **PASS as an internally audited second-correction lemma**;
- G898 root `1.7510557131<a_2<1.7510557132`: **survives**;
- G901: **provisional stronger/subsuming comparator at audit time**;
- binary Goldbach: **OPEN**.

---

## 1. Evidence boundary and provenance

G963 is not STRICT BLIND. Frozen/hash-valid project inputs read positively:

- G850 RESULT SHA-256 `ba9606f246a6fddb3dcbb7c2294fcf26db0c0c611f80196c2697caac76fae97c`;
- G851 RESULT SHA-256 `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`;
- G856 RESULT SHA-256 `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`;
- G894 RESULT SHA-256 `17015757237ebbbe30e90f1a5a2690aead25858371710b98f7805f33aac7ee0f`;
- G898 RESULT SHA-256 `546fbf0a2df6a923f5fe2b15730cb07b28fab182964ea2b38229c25f2d1d87d0`.

Each sidecar matched the current RESULT bytes and each RESULT was read-only when checked.

G901 was read only as provisional evidence. At the comparison checkpoint its RESULT SHA-256 was

`3226480e5412589ee2bb5623fed8d0f000991e19207ad97185e66d3dc5403264`,

but it had **no `RESULT.sha256` sidecar** and its RESULT was not frozen read-only. No mathematical assertion below depends on G901.

Primary source used positively:

Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522. Local primary TeX archive:

`literature/lichtman_2309.08522_source.tar`

SHA-256

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

G963 directly read Proposition 5.2 (`proposition:MainProp`) and the divisor-function progression proposition from this archive. A fresh arXiv status check on 2026-09-01 still shows only `v1`, submitted 2023-08-30; no later arXiv correction/withdrawal is listed.

Runbo Li's published fixed-target `1.9728` theorem is used only through the frozen G856 endgame. A fresh journal check confirms the 2026 Mathematical Reports article remains listed, and its published PDF states

\[
D_{1,2}(N)\ge1.9728\,C(N)\frac{N}{(\log N)^2}
\]

for sufficiently large even `N`.

No target averaging is used anywhere in G963.

---

## 2. Frozen G898 construction being audited

G898 uses

\[
\vartheta(x)=\min\left\{\frac{1+x}{2},\frac{32-34x}{39},\frac{57}{64}-\frac{3x}{2}\right\}
\]

and the rational rectangle

\[
\mathcal R:
\quad
\frac{393}{2000}\le s\le\frac{79}{400},
\qquad
\frac{389}{2000}\le t\le\frac{39}{200}.
\]

Here `t<s`, `t<25/128<s`, so

\[
\vartheta(t)=\frac{1+t}{2},
\qquad
\vartheta(s)=\frac{57}{64}-\frac{3s}{2}.
\]

The exact useful margins are

\[
\min_{\mathcal R}(\vartheta(t)-\vartheta(s))=\frac{11}{8000},
\]

\[
\min_{\mathcal R}(\vartheta(t)-2s-t)=\frac3{400},
\]

\[
\min_{\mathcal R}(\vartheta(s)-s-2t)=\frac{11}{1600}.
\]

G898 defines

\[
C_2=4\iint_{\mathcal R}
\left(
\frac1{\vartheta(s)-s-t}
-
\frac1{\vartheta(t)-s-t}
\right)
\frac{dt\,ds}{st}
\]

and replaces the G856 local coefficient by

\[
B_2(L)=\frac4L-\Delta(L)-C_2.
\]

Because `sigma(L)<=4/25<393/2000` for every `L<29/50`, the rectangle is physically present in every repaired local block.

---

## 3. The missing global-consistency lemma

This is the one defect found by G963.

The physical lower-bound identity for the first exposed prime `ell=x^s` is

\[
S(A_\ell,\ell)=S(A_\ell,y)-\sum_{y\le m<\ell}S(A_{\ell m},m).
\]

The original one-stage lower-sieve function `f` is recovered by evaluating the complete second-prime family at the old source level and using the linear-sieve differential-difference equation. Only after that exact reassembly may a favorable subfamily be replaced by a stronger upper bound and counted as an incremental saving.

G898 proves the old transfer with `Q_2=ell` on `R`, but its written Sections 6--9 do not prove it for every `m<ell`. That is a real proof-completeness omission: without a complete old-level family, a local replacement could otherwise double-count a term that was never legally present in the assembled baseline.

### Repair lemma

Fix `s` in the G898 box and any physical second exponent `0<t<s`. Use total old level

\[
\Theta_0=\vartheta(s).
\]

In the Type-II branch, keep `ell` as the distinguished `Q_2` block and place `m` into `Q_1` when the isolated Heath--Brown exponent `nu` is large enough, or into `Q_3` otherwise. The two placement ranges overlap whenever

\[
\Theta_0>s+2t.
\]

Since `t<s`, it is enough that `vartheta(s)>3s`. On the whole G898 `s` box,

\[
\vartheta(s)-3s
=\frac{57}{64}-\frac92s
\ge\frac3{1600}.
\]

Hence the overlap has a fixed positive principal margin. Choose all source epsilon / Heath--Brown / separation margins below this fixed rational reserve.

The remaining three source inequalities are exactly the already audited one-prime G851 inequalities with distinguished exponent `s`; assigning the extra explicit prime to `Q_1` or `Q_3` does not change their principal total exponents. Unit-factor atoms and coefficient-tail normalization are handled by the frozen G851 repairs.

If no medium Heath--Brown factor occurs, Lichtman's divisor-function progression proposition permits

\[
Q\le(x/M)^{2/3-3\varepsilon}.
\]

The old total level on this compact `s` box is strictly below `153/256<2/3`, and the frozen G851 small-factor product `M=x^{O(\varepsilon)}` leaves a fixed reserve. Thus the no-medium branch also covers every `0<t<s`.

Finally the elementary moving-`m` cutoff error remains uniformly harmless on the entire family because

\[
s+2t<3s\le\frac{237}{400}<1.
\]

This proves the complete-old-family lemma required by the differential reassembly.

**Status:** `proved_lemma` from frozen project inputs plus literal Lichtman source inequalities.

---

## 4. Independent source audit of the improved G898 cell

Lichtman Proposition 5.2 literally requires, with `NM~x`,

\[
Q_1<Nx^{-\varepsilon},
\]

\[
N^2Q_2Q_3^2<x^{1-8\varepsilon},
\]

\[
a^\theta NQ_1Q_2^5Q_3^2<x^{2-15\varepsilon},
\]

\[
(NQ_3/Q_2)^{2\theta}NQ_1Q_2^5Q_3^2<x^{2-15\varepsilon},
\]

and gives a supremum over `0<|a|<x^(1+epsilon)`. Thus the growing fixed Goldbach residue is legal.

For a medium factor exponent `nu`, write the source-block exponents as `A,B,C`, with total `A+B+C=Theta`. At principal-exponent level and `theta=7/32`, the source inequalities produce precisely the anatomy facets

\[
\Theta<\frac{1+B}{2},
\qquad
\Theta<\frac{32-34B}{39},
\qquad
\Theta<\frac{57}{64}-\frac{3B}{2}.
\]

For G898's improved transfer take

\[
B=t,\qquad Q_2\asymp m,\qquad \Theta_1=\vartheta(t).
\]

Place the already exposed larger prime `ell` into `Q_1` or `Q_3`. The two placement ranges overlap under

\[
\vartheta(t)>2s+t,
\]

whose exact minimum on `R` is `3/400`. Hence all strict source epsilons can be chosen afterward.

The source coefficient remains 1-bounded after grouping `ell` with a residual factor: every residual sieve prime is `<m<ell`, so the largest prime factor uniquely recovers `ell`; similarly, when `m` is grouped, its factorization is unique below the frozen cutoff. No restoration multiplicity is introduced.

**Verdict on improved source range:** PASS.

---

## 5. Sign chronology

No sign reversal was found.

The physical chronology is

\[
\text{bad upper bound}
=	ext{initial upper term}-\sum_{\ell}\text{positive first Buchstab layer}.
\]

For one first layer,

\[
S(A_\ell,\ell)=S(A_\ell,y)-\sum_m S(A_{\ell m},m).
\]

To lower-bound that positive first layer, the first term is lower-sieved and each positive second layer is upper-bounded before subtraction. Therefore the outer bad-count chronology contains the second-layer upper bounds with a **positive refill sign**. Improving such an upper bound makes the positive refill smaller, so the final bad upper coefficient decreases.

This is exactly the sign of `-C2`. No Heath--Brown/Mobius sign is recovered after an absolute discrepancy norm. The auxiliary second prime `m` is a sieve variable inside the lower-bound identity, not a second physical assignment of the bad semiprime.

**Verdict on signs/one-count:** PASS.

---

## 6. Normalization and factor `4`

Let

\[
\bar F(u)=F(u)/(2e^\gamma),
\qquad
\bar f(u)=f(u)/(2e^\gamma).
\]

For the relevant ranges,

\[
\bar F(u)=1/u\quad(1\le u\le3),
\]

and the standard differential equation is

\[
(u\bar f(u))'=\bar F(u-1).
\]

Put `D_s=vartheta(s)-s`. Direct differentiation gives

\[
\frac{d}{dt}\left(\frac{\bar f(D_s/t)}t\right)
=-\frac1{t^2}\bar F(D_s/t-1).
\]

On `R`, the old and improved upper-sieve arguments

\[
v_0=\frac{\vartheta(s)-s-t}{t},
\qquad
v_1=\frac{\vartheta(t)-s-t}{t}
\]

satisfy `1<v0<v1<3`. Hence replacing `bar F(v0)` by the smaller `bar F(v1)` gives exactly

\[
4\iint_R
\left(\frac1{\vartheta(s)-s-t}-\frac1{\vartheta(t)-s-t}\right)
\frac{dt\,ds}{st}.
\]

The factor `4` is inherited from the same outer density `4 ds/s` that produces G856's first correction; it is not an independently guessed multiplicity.

**Verdict on normalization:** PASS.

---

## 7. Independent numerical diagnostic and frozen root certificate

`outputs/G963/diagnostics.py` uses only Python standard-library `Decimal` and exact `Fraction` arithmetic. It is a diagnostic, not an interval proof. It independently gives

\[
C_2\approx2.8067109725980127213384069775\times10^{-6},
\]

and

\[
K_2(1.7510557131)-1.9728\approx+2.97175666\times10^{-10},
\]

\[
K_2(1.7510557132)-1.9728\approx-6.15771484\times10^{-10}.
\]

These reproduce the sign change of G898's frozen interval checker. G963 does not replace G898's persisted interval certificate by this floating/high-precision diagnostic; it uses the diagnostic only as an independent arithmetic consistency check.

Therefore the frozen certified bracket survives:

\[
\boxed{1.7510557131<a_2<1.7510557132.}
\]

---

## 8. Comparison with provisional G901

G901's general two-/multi-exposed-prime formulation partitions exposed primes among `Q_1,Q_2,Q_3` and checks Lichtman's literal finite set of source inequalities. In that abstract source polytope, the G898 improved cell is a special assignment:

- smaller auxiliary prime `m` is the distinguished `Q_2` block;
- larger `ell` belongs to `Q_1` or `Q_3`;
- residual well-factorable modulus fills the complementary source factors.

So **G901 structurally subsumes the G898 source-transfer geometry**.

But G901's displayed numerical gain is not the same cell. Its provisional certificate uses a triangle with `Q_2=ell p` and level `vartheta(s+v)`, and records a core saving above `9.7912592e-6`. Its persisted certificate claims `K_new(1.7510548)<1.9728` with margin above `6.5134e-7`.

By contrast, G963's independent G898 diagnostic gives

\[
K_{898}(1.7510548)-1.9728\approx8.336422188\times10^{-6}>0.
\]

Thus G901 is substantially stronger numerically if its current result is later frozen and hostile-certified.

Evidence firewall: G901 was not frozen/hash-sidecar-valid when G963 inspected it. Hence all statements in this section are **provisional comparison**, not positive premises.

---

## 9. PASS / REPAIR / FAIL ledger

| Item | G963 verdict |
|---|---|
| G898 rectangle anatomy branches and exact margins | PASS |
| improved `Q_2=m` Type-II transfer on `R` | PASS |
| no-medium fallback on `R` | PASS |
| moving `m` cutoff on `R` | PASS |
| old-level complete second-prime family stated in G898 | **MISSING / REPAIR** |
| complete-old-family theorem after G963 `3/1600` lemma | PASS |
| differential-difference reassembly after repair | PASS |
| physical Buchstab sign chronology | PASS |
| one-count / modulus restoration multiplicity | PASS |
| factor `4` and sieve-function normalization | PASS |
| frozen root `1.7510557131<a_2<1.7510557132` | SURVIVES |
| G901 structurally contains G898 assignment | YES, provisional comparator only |
| G901 numerical result stronger than G898 | YES, provisional at audit time |
| binary Goldbach | OPEN |

---

## 10. Sharp successor theorem

The minimal successor needed to make G898 self-contained is not a stronger distribution theorem. It is simply the explicit lemma proved in Section 3:

> **Complete old-level second-Buchstab transfer on the G898 first-prime box.** For each fixed `s in [393/2000,79/400]` and every physical second exponent `0<t<s`, all two-exposed-prime cells are controllable at total level `vartheta(s)` with fixed source margins, including the no-medium complement and moving-cutoff error.

Once this is inserted, G898's localized replacement argument is closed.

For further numerical progress, the sharper successor is G901's direction: optimize the full finite assignment polytope for two exposed primes, integrate every region where the legal level exceeds the old level, then extend the same nested sign-safe chronology to higher Buchstab layers.

---

## Final conclusion

G898 is **not refuted**. It contains a real completeness omission: the manuscript proves the baseline two-prime source transfer only on the favorable improvement rectangle, whereas the differential-difference replacement requires the complete second-prime family at the old level. The missing family is nevertheless source-legal, with the exact compact margin

\[
\boxed{\vartheta(s)-3s\ge3/1600}.
\]

After adding that lemma, G898 supplies an independent legal second Buchstab correction, has the correct physical sign, and retains its frozen certified root

\[
\boxed{1.7510557131<a_2<1.7510557132}.
\]

G901's provisional framework structurally subsumes this transfer and its separate certified cell is numerically stronger, reaching the provisional point `1.7510548`; but G901 was not frozen at the G963 comparison checkpoint and is not used as evidence for G898's validity.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
