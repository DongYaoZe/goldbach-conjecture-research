# G460 RESULT — blind hostile duplicate certifies the M1 resonance reduction and the `sqrt(K)` ledger

Date: 2026-08-30
Durable child: `goldbach-g460-260830`
Classification: **proved lemmas / hostile-certified duplicate of the Route197 subcomponent reduction / sharpened open theorem target**.
Goldbach remains **OPEN**.

## Verdict

**G460 independently confirms the core G454/Route197 mechanism.**

On the hostile primitive-squarefree M1 fiber

\[
u=p\,t_1t_2,
\qquad
\kappa(u)=(\mu*\mu)(u)=-8,
\]

preserving the actual short Route125 Poisson frequency produces an exact resonance/nonresonance decomposition that is genuinely stronger than completing the frequency variable first.

The conclusions are:

1. the map
   \[
   (h,t_2)\mapsto h\overline{t_2}\pmod q
   \]
   is injective off the exact resonance `t_2|h`;
2. on `t_2|h`, writing `h=k t_2` removes `t_2` from the reciprocal phase exactly, and the complete resonant family is power-saving by the already-certified Route153 second direct-Fouvry--Shparlinski branch;
3. on the nonresonant packet, the best coefficient-uniform positive bilinear/residue-energy estimate gives
   \[
   \boxed{
   |\mathcal T_{\rm nr}|
   \ll N\sqrt{1+K}\,N^{o(1)},
   \qquad
   K=\frac{H}{T_2}=\frac{PT_1}{Q};
   }
   \]
4. on the hostile face
   \[
   \boxed{
   \log_NK=\tau-m_- -\varepsilon,
   }
   \]
   hence the remaining amplitude defect is exactly `sqrt(K)` and
   \[
   \boxed{
   \sqrt K<N^{1/24}
   }
   \]
   throughout every strict hostile M1 cell;
5. the `K` factor is an unavoidable occupancy scale for a coefficient-uniform **positive** second-moment theorem, so the missing gain must use oscillation/centering before the `(p,t_1)` multiplicities are squared;
6. no whole fixed-power M1 region is deleted. The result deletes the full resonant subpacket and sharply reduces the remaining nonresonant theorem target.

The blind G460 derivation was frozen before any G454 or Route197 content was read. Post-blind comparison found agreement on all requested formulas and structural conclusions.

---

## 1. Blind protocol

The G460 task required a blind hostile duplicate of G454. Before reading either

- `outputs/G454/RESULT.md` / `TRACE.md`, or
- `synthesis/PARENT_ROUTE_197_M1_short_frequency_resonance_candidate.md`,

G460 independently read the research protocol, Routes153/162, the earlier M1 hostile anatomy, G419, and the primary Fouvry--Shparlinski source, derived the full resonance reduction, wrote `PROVISIONAL.md`, and froze it read-only.

Frozen provisional SHA-256:

`36c7f0cad56031188e7c3cbeb537cd1cf58e34646459bd195362857f7ffaf3db`.

Only after this freeze were G454 and Route197 read.

---

## 2. Hostile M1 geometry

Put

\[
Q=N^{1/2},
\qquad
M=N^\beta,
\qquad
H=M/Q=N^{\beta-1/2},
\]

with

\[
\frac47<\beta<\frac7{12}.
\]

Use

\[
a=3\beta-\frac32,
\qquad
m_-=2-3\beta,
\qquad
m_+=4\beta-2,
\qquad
b=\frac32-2\beta.
\]

The hostile three-prime face is

\[
P=N^\tau,
\qquad
T_i=N^{\sigma_i},
\]

\[
m_-<\tau<m_+,
\]

\[
\boxed{
\sigma_1=a-\varepsilon,
\qquad
\sigma_2=b-\tau+\varepsilon,
}
\tag{1}
\]

with `epsilon>0` chosen smaller than the fixed strict-cell margins. Then

\[
\sigma_1+\sigma_2=\beta-\tau.
\]

Define

\[
K:=\frac{H}{T_2},
\qquad
X:=PT_1.
\]

The exact identities are

\[
\boxed{
K=N^{\tau-m_- -\varepsilon},
}
\tag{2}
\]

and

\[
\boxed{X=QK.}
\tag{3}
\]

Indeed `a+m_-=1/2`, so

\[
\log_NX=\tau+a-\varepsilon
=\frac12+\tau-m_- -\varepsilon.
\]

On a strict hostile interior cell choose `epsilon<tau-m_-`, so `K` is a positive power.

---

## 3. Exact short-frequency collision rigidity

The primitive nonzero Route125 phase is schematically

\[
e_q\!\left(A_qh\,\overline{pt_1t_2}\right),
\qquad q\asymp Q,
\]

where `A_q` is a unit on the primitive layer and the fixed Goldbach target `N` is absorbed into it.

For prime `t,t'\asymp T_2`, suppose

\[
h\bar t\equiv h'\bar t'\pmod q.
\]

Then

\[
q\mid ht'-h't.
\]

In the complete M1 range every tiny factor exponent is at most `a+o(1)`, hence

\[
\log_N(HT_2)
\le \beta-\frac12+a+o(1)
=4\beta-2+o(1)
=m_++o(1)
<\frac13+o(1).
\]

Since `q\asymp N^{1/2}`, fixed-margin cells satisfy

\[
4HT_2<q
\]

for large `N`. Therefore the congruence rigidifies to

\[
\boxed{ht'=h't}
\tag{4}
\]

as an integer equality.

If `t!=t'`, primality forces

\[
t\mid h,
\qquad
t'\mid h'.
\]

Consequently

\[
\boxed{
(h,t_2)\mapsto h\bar t_2\pmod q
\text{ is injective on }t_2\nmid h.
}
\tag{5}
\]

All cross-`t_2` collisions are contained in the explicit resonance

\[
\boxed{t_2\mid h.}
\tag{6}
\]

This is exactly the short-frequency information destroyed by completing `h` modulo `q` at the outset.

---

## 4. Resonance collapses to the certified Route153 FS branch

On the resonance write

\[
h=k t_2,
\qquad
|k|\ll K=H/T_2.
\]

Then

\[
\boxed{
 e_q\!\left(A_qh\overline{pt_1t_2}\right)
 =e_q\!\left(A_qk\overline{pt_1}\right).
}
\tag{7}
\]

Thus `t_2` disappears from the reciprocal phase **exactly**.

The total number of `(t_2,k)` states is

\[
T_2K=H
\]

up to logarithmic/dyadic factors, so restoring the whole resonant family exactly matches the original Poisson prefactor `H^{-1}`. Equivalently, after fixing `t_2`, the remaining effective Route125 packet has product

\[
X=PT_1
\]

and frequency length

\[
K=X/Q.
\]

Set

\[
\xi:=\log_NX=\tau+\sigma_1.
\]

Route153's certified second FS window is

\[
4\xi-2<\tau<\frac32-2\xi.
\tag{8}
\]

On (1), the two gaps are

\[
2-3\tau-4a+4\varepsilon,
\]

and

\[
\frac32-3\tau-2a+2\varepsilon.
\]

They decrease with `tau`. At the hostile worst value `tau=m_+`, they become

\[
24\left(\frac7{12}-\beta\right)+4\varepsilon>0,
\]

and

\[
18\left(\frac7{12}-\beta\right)+2\varepsilon>0.
\]

Therefore every fixed-margin strict hostile M1 cell lies inside (8). Also

\[
\xi=\frac12+\log_NK<\frac7{12}
\]

and the two literal source lengths `P,T_1` are below `Q`.

Hence

\[
\boxed{
\mathcal T_{\rm res}\ll N^{1-\delta_{\rm res}}
}
\tag{9}
\]

for some cell-dependent fixed `delta_res>0`.

**This is a genuine certified subcomponent deletion.**

---

## 5. Nonresonant joint Cayley / residue-energy bound

For fixed `q`, define the nonresonant frequency-block coefficient

\[
A_q(u)
=
\sum_{\substack{h,t_2\\t_2\nmid h\\h\bar t_2\equiv u\;(q)}}
\alpha_h\gamma_{t_2}.
\]

By injectivity (5),

\[
\boxed{
\sum_u|A_q(u)|^2
\ll HT_2N^{o(1)}.
}
\tag{10}
\]

For the product block put

\[
B_q(v)
=
\sum_{\substack{p,t_1\\\overline{pt_1}\equiv v\;(q)}}
\beta_p\delta_{t_1}.
\]

The integer product lies in an interval of scale

\[
X=PT_1=QK.
\]

For `q\asymp Q`, each residue class contains at most

\[
O(1+X/q)=O(1+K)
\]

possible integer products; divisor representation multiplicity is `N^{o(1)}`. Hence

\[
\boxed{
\sum_v|B_q(v)|^2
\ll X(1+K)N^{o(1)}.
}
\tag{11}
\]

G460 independently checked the primary source

Igor E. Shparlinski, *On short products of primes in arithmetic progressions*, arXiv:1705.06087, Lemma 5.2,

which is the classical Vinogradov bilinear inequality

\[
\left|\sum_{u,v}\phi_u\psi_v e_q(cuv)\right|
\le q^{1/2}
\left(\sum|\phi_u|^2\right)^{1/2}
\left(\sum|\psi_v|^2\right)^{1/2}
\]

for primitive `c`.

Applying it to (10)--(11) gives

\[
|S_q^{\rm nr}|
\ll
\bigl(qHT_2X(1+K)\bigr)^{1/2}N^{o(1)}.
\]

Using

\[
H=XT_2/Q,
\qquad
M=XT_2,
\qquad
q\asymp Q,
\]

this simplifies exactly to

\[
\boxed{
|S_q^{\rm nr}|
\ll M\sqrt{1+K}\,N^{o(1)}.
}
\tag{12}
\]

Summing the complete `q\asymp Q` family and restoring the original `H^{-1}` Poisson normalization yields

\[
\boxed{
|\mathcal T_{\rm nr}|
\ll
N\sqrt{1+K}\,N^{o(1)}.
}
\tag{13}
\]

On the strict hostile face `K` is a positive power, so the surviving power defect is exactly

\[
\boxed{\sqrt K.}
\tag{14}
\]

This is equivalent to the blind G460 complete-frequency L2 residue-energy derivation

\[
\mathcal E_{\rm nr}
\ll Q^2XK\,N^{o(1)},
\]

followed by global Cauchy.

---

## 6. Exact `1/24` endpoint

From (2),

\[
\log_N K
=\tau-m_- -\varepsilon.
\]

Since `tau<m_+`,

\[
\log_NK
<m_+-m_-
=7\beta-4.
\]

For

\[
\beta<\frac7{12},
\]

\[
7\beta-4<\frac1{12}.
\]

Therefore

\[
\boxed{
\sqrt K
=N^{(\tau-m_- -\varepsilon)/2}
<N^{1/24}.
}
\tag{15}
\]

This is pointwise valid across the open strict M1 hostile geometry. On every fixed cell, or every compact family with fixed endpoint margins, it holds with a fixed positive exponent margin.

**Uniformity guardrail:** the supremum tends to `1/24` as

\[
\beta\to7/12,
\qquad
\tau\to m_+,
\qquad
\varepsilon\to0.
\]

Thus there is no universal `delta>0` such that `sqrt(K)<=N^(1/24-delta)` over the entire open strip. The literal `<N^(1/24)` statement is nevertheless correct on every strict cell.

---

## 7. Why positive energy cannot remove the last `K`

Let `n_v` count `(p,t_1)` pairs producing one product residue. Cauchy alone gives

\[
\sum_v n_v^2
\ge
\frac{(\sum_v n_v)^2}{\varphi(q)}.
\]

On the prime dyadic box,

\[
\sum_vn_v
=\frac{X}{(\log N)^{O(1)}}.
\]

Since `X=QK` and `q\asymp Q`, the unavoidable positive-energy scale is

\[
\boxed{
\frac{X^2}{q(\log N)^{O(1)}}
=\frac{XK}{(\log N)^{O(1)}}.
}
\tag{16}
\]

So the `K` occupancy in (11) is not an artefact that can be removed by a coefficient-uniform improvement of the same positive second moment.

This does **not** prove the actual exponential sum has size `N\sqrt K`. It proves only that the missing `sqrt(K)` cancellation must occur **before** the product multiplicities are squared -- for example through a centered/signed modulus average, a short reciprocal incidence theorem, or a genuinely multilinear short-frequency estimate.

The constant hostile coefficient

\[
\kappa(pt_1t_2)=-8
\]

means there is no hidden physical `kappa` sign cancellation on this fiber.

---

## 8. Weakest remaining theorem target

Let `\mathcal S_{nr}` denote the unnormalized q-summed nonresonant material-frequency packet. The certified classical benchmark is

\[
\boxed{
\mathcal S_{nr}
\ll QM\sqrt K\,N^{o(1)}.
}
\tag{17}
\]

A sufficient new theorem is merely

\[
\boxed{
\mathcal S_{nr}
\ll_A QM(\log N)^{-A}
}
\tag{18}
\]

for the exact Route125 smooth/tensorized coefficient class and sufficiently large fixed `A`.

Relative to (17), this asks for only the remaining factor

\[
\boxed{
\sqrt K
=N^{(\tau-m_- -\varepsilon)/2}
<N^{1/24}
}
\]

plus logarithms.

After the original Poisson factor `H^{-1}`,

\[
\frac{QM}{H}=Q^2=N,
\]

so (18) is enough for `o(N/log N)` with a sufficiently large logarithmic budget.

---

## 9. Blind comparison with G454 / Route197

After `PROVISIONAL.md` was frozen, G460 read G454 and Route197.

Result: **agreement, no refutation.**

The independent G460 derivation recovered the same:

- collision rigidity;
- exact resonance `t_2|h`;
- Route153 resonant branch;
- `K=H/T_2=PT_1/Q`;
- normalized nonresonant benchmark `N sqrt(1+K)`;
- hostile exponent `tau-m_- -epsilon`;
- `sqrt(K)<N^(1/24)` endpoint;
- positive-energy occupancy obstruction;
- no whole-M1 deletion.

The only substantive post-blind strengthening was to rewrite the G460 L2 argument using the source-standard Shparlinski Lemma 5.2 bilinear inequality and to state explicitly the Cauchy occupancy lower scale (16). Neither changes the frozen provisional formulas.

Therefore the Route197 resonance reduction survives an independent blind hostile duplicate.

---

## 10. Provenance / checker

Project inputs independently read before the blind freeze include Routes153/162, live M1 maps, and frozen G419. Primary Fouvry--Shparlinski 2011 Lemmas 2.3--2.4 were independently rechecked.

Post-blind, the primary Shparlinski 2017 Lemma 5.2 was independently checked from cached PDF:

SHA-256
`ead3a77cc6080c811b1845f10b0520b06df559788b463161f695db95ff421336`.

`outputs/G460/checker.py` verifies:

- all exact hostile exponent identities;
- `X=QK`;
- `0<log_NK<1/12`;
- resonant Route153 inequalities;
- nonresonant Shparlinski-bilinear exponent simplification;
- final `sqrt(K)` defect;
- the positive occupancy identity `X^2/Q=XK`;
- a finite collision-rigidity model;
- `kappa(p_1p_2p_3)=-8`.

Final pre-freeze checker SHA-256:

`8340bbf17bc6f296d71349a05f709d84f1258d485cb4d02bcb7193c0b71b67e9`.

No Lean/lake command was run. No push was performed.

## Final classification

| Claim | G460 verdict |
|---|---|
| blind independence before provisional freeze | **PASS** |
| short-frequency collision rigidity | **PROVED** |
| nonresonant `(h,t2)` injectivity | **PROVED** |
| exact resonance is `t2|h` | **PROVED** |
| resonant `t2` phase cancellation | **PROVED** |
| resonant packet lies in Route153 second FS branch | **HOSTILE-CONFIRMED on every strict M1 hostile cell** |
| resonant subpacket deletion | **CERTIFIED COMPONENT** |
| best classical nonresonant positive-energy benchmark | **`N sqrt(1+K) N^o(1)`** |
| hostile `K` exponent | **`tau-m_- -epsilon`** |
| remaining defect | **`sqrt(K)`** |
| `sqrt(K)<N^(1/24)` | **YES cellwise; fixed-margin uniformly, but no universal gap below 1/24 across the whole open strip** |
| positive coefficient-uniform energy can erase the `K` occupancy | **NO, not within that architecture** |
| whole M1 deleted | **NO** |
| Route197 core reduction survives blind duplicate | **YES** |
| binary Goldbach | **OPEN** |
