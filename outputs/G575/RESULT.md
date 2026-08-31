# G575 RESULT — blind hostile audit of G562 equality weighted h×p rigidity / centered incidence

Date: 2026-08-31  
Durable child: `goldbach-g575-260831`  
Logical session: `s_59ea2edd8d2dcea99b675e13`

## Verdict

**PASS.**

G575 independently reconstructs the exact equality geometry and the complete `(h,r,p)` character incidence before reading G562. The blind derivation initially froze a conservative `REPAIR` contingency because a fixed-`r` `h×p` diagonal lemma would be insufficient if the full three-variable zero shift had been treated as literal diagonal only. After the required provisional freeze, G562 was opened and found to have already handled the subtle point correctly.

The audited statements are:

1. At exact equality
   \[
   R=H^2,\qquad RG=Q_0,\qquad HRG=P,
   \]
   the congruence
   \[
   h_1\overline{p_1}\equiv h_2\overline{p_2}\pmod n,
   \qquad n\asymp P\text{ prime},
   \]
   forces
   \[
   \boxed{(h_1,p_1)=(h_2,p_2)}
   \]
   throughout the legal material range, with a fixed-power margin uniform on compact strict `9/16<beta<7/12` cells.
2. The full character second moment is the bounded-shift incidence
   \[
   h_1r_2p_2-h_2r_1p_1=k n.
   \]
   On the actual fixed material support `|h|\ll H`, `k=O(1)`; if a future localizer enlarges the actual support to `H(\log N)^B`, the safe statement is `|k|\ll(\log N)^B`.
3. The zero shift is **not** literal diagonal. It is exactly the proportional family
   \[
   \boxed{
   p_1=p_2,\qquad
   h_1=\sigma a d,\quad h_2=\sigma b d,\qquad
   r_1=a s,\quad r_2=b s,\qquad (a,b)=1.
   }
   \]
4. On squarefree residual support,
   \[
   \boxed{
   \mu(r_1)\mu(r_2)=\mu(a)\mu(b)\mu(s)^2=\mu(a)\mu(b).
   }
   \]
   The Möbius sign of the common cofactor `s` is therefore squared out in the Gram/second moment. No Mertens cancellation in that common factor remains after positivity.
5. Principal-character centering alone does not remove this proportional floor. The correct successor theorem must center past the **entire proportional zero-shift Gram** and then control the bounded nonzero shifts.
6. The scope-correct open successor remains
   \[
   \boxed{
   \mathcal E_h^{\rm cent}
   \ll
   Q_0P(\log N)^{-2-2\eta}
   }
   \]
   for some fixed `eta>0`, after every fixed Route125/transition restoration logarithm is charged, uniformly for one fixed adversarial even `N`.

G562 states all six points correctly. Hence its rigidity/zero-shift structure and centered theorem interface survive the blind replay.

No whole U1 equality deletion is obtained here. Goldbach remains **OPEN**.

---

## 1. Equality geometry and uniform margins

Work on a compact strict cell

\[
\frac9{16}<\beta<\frac7{12},
\qquad
Q_0=N^{1/2},
\qquad
P=N^\beta,
\qquad
H=\frac{P}{Q_0}=N^{\beta-1/2}.
\]

At exact transition equality `Z=1`, Route242/G550 give

\[
R=H^2=N^{2\beta-1},
\qquad
G=\frac{Q_0}{R}=N^{3/2-2\beta}.
\]

Therefore

\[
\boxed{R=H^2},
\qquad
\boxed{RG=Q_0},
\qquad
\boxed{HRG=P}.
\tag{1.1}
\]

The exact endpoint power margins are

\[
\frac{HG}{P}=N^{1-2\beta}\le N^{-1/8},
\tag{1.2}
\]

\[
\frac GH=N^{2-3\beta}\ge N^{1/4},
\tag{1.3}
\]

\[
\frac GR=N^{5/2-4\beta}\ge N^{1/6},
\tag{1.4}
\]

and

\[
\frac G{HR}=N^{3-5\beta}\ge N^{1/12}.
\tag{1.5}
\]

All inequalities improve on compact strict subcells. Consequently every fixed polylogarithmic material enlargement is absorbed by a fixed power.

Classification: **proved algebraic ledger**.

---

## 2. Weighted h×p rigidity

Let `n~P` be prime, `p_i~G` primes, and

\[
0<|h_i|\ll H(\log N)^B
\]

for fixed `B`. Suppose

\[
h_1\overline{p_1}\equiv h_2\overline{p_2}\pmod n.
\tag{2.1}
\]

Then

\[
n\mid h_1p_2-h_2p_1.
\]

By (1.2),

\[
|h_1p_2-h_2p_1|
\ll HG(\log N)^B
=o(P)\asymp o(n),
\]

so (2.1) forces the integer equality

\[
h_1p_2=h_2p_1.
\tag{2.2}
\]

By (1.3), each giant prime exceeds every legal nonzero `|h_i|` by a fixed power. If `p_1\ne p_2`, primality would force one giant prime to divide a smaller nonzero `h_i`, impossible. Thus

\[
\boxed{p_1=p_2,\qquad h_1=h_2.}
\tag{2.3}
\]

This independently verifies G562's equality-specific rigidity lemma, including the polylog material guardrail.

Classification: **proved lemma / PASS**.

---

## 3. Exact joint character incidence

On the certified pre-triangle packet, retain all inherited one-count/smooth/gcd couplings in a joint coefficient

\[
a_n(h,r,p)=c_h\mu(r)w_n(h,r,p).
\]

No factorization of `w_n` is assumed. For a character modulo prime `n`, define

\[
T_n(\chi)
=
\sum_{h,r,p}
 a_n(h,r,p)
 \chi(h)\overline{\chi(rp)}.
\tag{3.1}
\]

Elementary character orthogonality gives

\[
\boxed{
\frac1{n-1}\sum_{\chi\bmod n}|T_n(\chi)|^2
=
\sum_{1,2}
 a_{n,1}\overline{a_{n,2}}
 1_{h_1r_2p_2\equiv h_2r_1p_1\ (n)}.
}
\tag{3.2}
\]

Removing the principal character gives

\[
\boxed{
\frac1{n-1}\sum_{\chi\ne\chi_0}|T_n(\chi)|^2
=
\sum_{1,2}a_{n,1}\overline{a_{n,2}}
\left(
1_{h_1r_2p_2\equiv h_2r_1p_1\ (n)}
-\frac1{n-1}
\right).
}
\tag{3.3}
\]

This is the hostile-safe version of G562's schematic factorized character display: it preserves the actual joint inherited weight and proves the same incidence without assuming independent coefficient arrays.

### Nonunit / prime-power guardrails

The critical reciprocal variables satisfy `h,r,p<n` by fixed powers, so they are units modulo prime `n` for sufficiently large `N`. The exceptional target-forced layer `n|N` contains at most one prime `n>N^{1/2}` and is fixed-power small by a trivial estimate after the physical `H^{-1}` normalization. Prime powers arising in a temporary `Lambda` reassembly are likewise fixed-power sparse (`O(P^{1/2}\log P)` in the dyadic interval) and do not affect the prime-incidence theorem.

Classification: **proved algebraic identity / elementary cleanup**.

---

## 4. Bounded integer shifts

Every congruent pair in (3.2) satisfies

\[
h_1r_2p_2-h_2r_1p_1=k n
\tag{4.1}
\]

for an integer `k`.

For the actual G550 packet, `|h|\ll H` and `r~R`, `p~G`; hence (1.1) gives

\[
\boxed{k=O(1)}.
\tag{4.2}
\]

This confirms G562's fixed-dyadic-support wording.

If a future concrete localizer truly enlarges the support to

\[
|h|\ll H(\log N)^B,
\]
then the correct replacement is

\[
\boxed{|k|\ll(\log N)^B.}
\tag{4.3}
\]

That is still only a fixed polylogarithmic shift family and must be charged to the fixed logarithmic normalization. The distinction is a scope guardrail, not a repair of G562's actual packet.

Classification: **PASS with explicit support guardrail**.

---

## 5. Exact zero-shift classification

Set `k=0` in (4.1):

\[
h_1r_2p_2=h_2r_1p_1.
\tag{5.1}
\]

By (1.5), `p_i> |h_j|r_k` by a fixed power on the legal range. If `p_1\ne p_2`, then `p_1` divides `h_1r_2p_2`; being different from `p_2`, it must divide `h_1r_2`, impossible by size. Thus

\[
p_1=p_2=:p.
\tag{5.2}
\]

Equation (5.1) reduces to

\[
h_1r_2=h_2r_1.
\tag{5.3}
\]

The two nonzero `h_i` have the same sign. Write

\[
h_1=\sigma a d,
\qquad
h_2=\sigma b d,
\qquad
\sigma\in\{\pm1\},
\qquad
(a,b)=1.
\]

Then

\[
a r_2=b r_1.
\]

Coprimality gives

\[
\boxed{r_1=a s,\qquad r_2=b s}
\tag{5.4}
\]

for an integer `s>0`. Conversely every legal tuple of this form is a zero-shift solution.

Thus the complete zero shift is a **proportional Gram family**, not only the literal diagonal `a=b=1`.

Classification: **proved lemma / PASS**.

---

## 6. Möbius sign audit

The physical residuals are squarefree. On a legal proportional solution, the relevant factors are squarefree with the inherited coprimalities, so

\[
\mu(r_1)\mu(r_2)
=
\mu(as)\mu(bs)
=
\mu(a)\mu(b)\mu(s)^2.
\]

Therefore

\[
\boxed{
\mu(r_1)\mu(r_2)=\mu(a)\mu(b).
}
\tag{6.1}
\]

The common cofactor `s` carries **no surviving Möbius sign** in the second moment. Any argument that takes the positive Gram/character energy and then invokes ordinary Möbius cancellation in `s` is invalid.

There may still be signs in the scale variables `a,b`, but no theorem in the allowed inputs gives the required uniform logarithm from them, and G562 does not claim one.

Classification: **proved identity / PASS**.

---

## 7. Why principal centering alone is insufficient

Equation (3.3) shows that a zero-shift pair contributes the factor

\[
1-\frac1{n-1},
\]

not zero. Hence removing only the principal character/uniform residue mean leaves essentially the entire proportional Gram intact.

A coefficient-blind count of the zero-shift family is diagonal-sized. Parameterizing by coprime comparable `a,b`, the legal `d` and `s` ranges have lengths

\[
\ll \frac{H(\log N)^{O(1)}}{\max(a,b)},
\qquad
\ll \frac{R}{\max(a,b)},
\]

and dyadically summing `a,b` costs only a logarithm. Even without prime density,

\[
\#\{k=0\text{ pairs for fixed }n\}
\ll
HRG(\log N)^{O(1)}
=
P(\log N)^{O(1)}.
\tag{7.1}
\]

Thus the proportional block is a genuine deterministic critical floor in the positive energy architecture; it must be isolated before asking for a subdiagonal bound.

G562 explicitly recognizes this and asks to center past (5.4).

Classification: **proved structural warning / PASS**.

---

## 8. Correct centered successor theorem

Two distinct deterministic pieces must be separated:

1. **principal/character centering** — remove the uniform residue mode `chi_0`;
2. **geometric centering** — remove the complete `k=0` proportional Gram (5.4), including all `a\ne b` pairs, not just literal diagonal.

Only after both steps is the live pair family supported on bounded nonzero shifts

\[
h_1r_2p_2-h_2r_1p_1=k n,
\qquad k\ne0.
\]

The G550 equality normalization says that a sufficient theorem is:

### G575 hostile-certified centered equality target

For some fixed `eta>0`, uniformly on every compact strict `9/16<beta<7/12` cell, every certified Route125/transition smooth-gcd/one-count packet at `Z=1`, and every fixed adversarial even `N`, prove

\[
\boxed{
\mathcal E_{h}^{\mathrm{cent}}
\ll
Q_0P(\log N)^{-2-2\eta}
}
\tag{8.1}
\]

where `E_h^cent` is normalized **after**:

- the principal character/uniform residue mode is separated;
- the entire proportional zero-shift Gram is separated;
- every fixed source/restoration logarithm and any fixed polylog shift-family cost is charged.

Equivalently, estimate the signed correlations on

\[
h_1r_2p_2-h_2r_1p_1=k n,
\qquad 0<|k|\ll 1
\]

for the actual `|h|\ll H` packet (or `0<|k|\ll L^B` under an explicitly enlarged material support), without averaging the Goldbach target `N`.

By the inherited G550 energy ledger, (8.1) supplies the required logarithmic subdiagonal gain before the destructive Irving triangle/positive norm.

Status: **OPEN theorem target**. G575 certifies the formulation, not the estimate.

---

## 9. Blindness comparison

Before reading G562, G575 froze

`outputs/G575/PROVISIONAL.md`

read-only with SHA-256

`afcb7c8a1c359648908426dfc3cdda014743654cc5e4ede44c9066de9cd226e0`.

That provisional assigned `REPAIR` as a deliberately conservative contingency: the independently found proportional family would require repair **if** G562 had centered only the literal diagonal or incorrectly retained `mu(s)`.

After the freeze, G575 read G562 and found that the contingency does not apply. G562 RESULT explicitly contains:

- the proportional family `r_1=a s`, `r_2=b s`;
- the identity `mu(r_1)mu(r_2)=mu(a)mu(b)mu(s)^2`;
- the warning that common-cofactor Möbius cancellation is unavailable;
- the instruction to center past the proportional family;
- the target `E_h^cent << Q_0P L^{-2-2eta}`.

Therefore the final hostile classification is **PASS**.

The derived parent Route246 summary is consistent with this reading and does not over-promote G562 beyond a candidate theorem interface awaiting replay.

---

## 10. Reproducible diagnostics

`outputs/G575/checker.py` verifies:

- exact rational endpoint margins (1.2)–(1.5);
- a finite prime-modulus `h/p` injection;
- exhaustive toy zero-shift proportional classification under the size hypothesis;
- the common-`s` Möbius identity (6.1).

The first checker run completed all assertions and failed only while printing the Unicode `ö` in `Möbius` to the Windows GBK console. The print string was changed to ASCII `Mobius`; the rerun passed. This is an environment-encoding issue, not a mathematical failure.

Finite checks are diagnostic only.

---

## 11. Source / provenance ledger

Blind inputs:

- `tasks/G575.md` — SHA-256 `ac14497a4473802f172fc95f8e77eaf243e0f7944d11f078cdeb942de01f69d0`;
- `00_RESEARCH_PROTOCOL.md` — `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- Route242 — `c2063d5eed69fd6595eead5ac313016dd6c14d42186bf8ca9682569e00f220dd`;
- G550 RESULT — `f30c153f3f415b25da5eae0d28d3d073a5004c6164664f7fb74dc2c80585549e`;
- G464 RESULT — `e7686c0080fb87e4320e8a694daf777c740ed6daee7a6202b441277ed3ddfc6b`.

Post-provisional comparison:

- G562 RESULT — `eb0855136ad881c54c71aa38f0ae4196523d912f14328a26c37e96c38496dfee`;
- G562 TRACE — `ab1ad49ed2b31b71ad890e0799adc378c291742757bea22735252a8d96c3eedb`;
- Route246 — `ea43c694a2ad827b64ecf9e072eb228870f9394e07b60bae9c93247ccb0526ba`.

No external theorem is used positively in the new G575 certification: the new rigidity proof, character orthogonality identity, bounded-shift reduction, proportional classification, and Möbius sign audit are elementary and proved directly. The task's primary-source requirement is therefore not triggered by a newly imported positive theorem.

---

## 12. Final classification table

| Item | G575 verdict |
|---|---|
| equality `R=H^2`, `RG=Q0`, `HRG=P` | **proved / PASS** |
| weighted `h x p` congruence rigidity | **proved / PASS** |
| legal polylog rigidity margin | **proved / PASS** |
| full `(h,r,p)` character incidence | **proved algebraic identity / PASS** |
| fixed-support bounded shift `k=O(1)` | **PASS** |
| enlarged support shift `k<<L^B` guardrail | **proved scope clarification** |
| zero shift = literal diagonal only | **NO** |
| exact proportional zero shift | **proved / PASS** |
| common `mu(s)` survives the Gram | **NO; it squares out** |
| G562 handles the proportional family correctly | **YES / PASS** |
| principal centering alone is enough | **NO** |
| center past full proportional Gram | **required; G562 does so** |
| centered energy target `Q0 P L^(-2-2eta)` | **OPEN but correctly formulated / PASS** |
| equality whole U1 closure | **OPEN** |
| Goldbach | **OPEN** |

## Goldbach status

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
