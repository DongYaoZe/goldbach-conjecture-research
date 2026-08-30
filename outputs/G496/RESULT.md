# G496 RESULT — hostile duplicate of the M1 centered-covariance reduction

Date: 2026-08-30
Durable child: `goldbach-g496-260830`
Logical session: `s_a3a95c8e19b8efe65c3cf592`

## Verdict

\[
\boxed{\textbf{REPAIR}}
\]

The G461/Route207 centered-covariance idea contains a valid and useful structural reduction, but its claimed **unconditional recovery of the entire `sqrt(K)` occupancy loss** is not established by the cited large-sieve argument.

The exact failure is in the product-residue variance. Principal centering removes only the principal character modulo `q`; it does not remove nonprincipal characters induced from smaller primitive conductors `d|q`. The standard primitive-character large sieve controls the conductor range

\[
d\ge K:=X/Q,
\]

at the desired scale, but leaves the low-conductor spectrum `d<K`. Without a new theorem/projection for that spectrum, the separate positive-energy argument can fall back to the original Route197 `sqrt(K)` defect.

Thus Route207 should be repaired from

\[
V_A\ll QX N^{o(1)}
\]

to

\[
\boxed{
V_A\ll QX N^{o(1)}+\mathcal E_{<K},
}
\tag{R1}
\]

where

\[
\boxed{
\mathcal E_{<K}
:=
\sum_{d<K}\frac{N^{o(1)}}d
\sum_{\chi\bmod d}^{*}
\left|\sum_{p,t_1}a_{p,t_1}\chi(pt_1)\right|^2.
}
\tag{R2}
\]

The G461 covariance object remains a good theorem-facing object. What is not certified is the claim that ordinary centering + Montgomery--Vaughan large sieve alone already proves `E_<K << QX`.

Goldbach remains **OPEN**.

---

## 1. Blindness gate

Before reading either G461 or Route207, G496 independently reconstructed the M1 covariance ledger from Route197 and froze `PROVISIONAL.md` read-only.

Frozen blind provisional SHA-256:

`d649eb97980e09610125fcd6ff1180a5a4e202da411d7fd7d5a6fcd14b25df75`.

The blind verdict was already **REPAIR**. Only after that freeze were G461 and Route207 read.

---

## 2. Exact scales

Use the Route197/Route125 scales

\[
Q=N^{1/2},\qquad M=PT_1T_2,
\qquad H=M/Q,
\]

and define

\[
X:=PT_1,\qquad K:=X/Q=H/T_2,\qquad Y:=HT_2.
\]

Hence

\[
X=QK,\qquad H=KT_2,\qquad M=QH.
\tag{2.1}
\]

Route197 hostile-certifies, on every strict nonresonant M1 cell,

\[
Y=HT_2<q\asymp Q
\]

with fixed-power margin, and the map

\[
(h,t_2)\mapsto h\bar t_2\pmod q
\]

is injective after the exact resonance `t_2|h` is removed.

At the hostile limiting top,

\[
\log_NK<1/12,
\qquad
\sqrt K<N^{1/24}.
\]

---

## 3. Centering and the principal packet: PASS

For one tensor-separated smooth packet define

\[
A_q(a)
=
\sum_{pt_1\equiv a(q)}a_{p,t_1},
\]

on reduced residues and

\[
\overline A_q
=
\frac1{\phi(q)}
\sum_{(pt_1,q)=1}a_{p,t_1},
\qquad
\Delta_q(a)=A_q(a)-\overline A_q.
\]

Let

\[
B_q(a)
=
\sum_{(h,t_2)\in NR}
 b_{h,t_2}
 e_q(A_q^{\rm phase}h\bar t_2\bar a).
\]

Then the residue packet splits exactly as

\[
\sum_{a(q)}^*A_q(a)B_q(a)
=
\sum_a^*\Delta_q(a)B_q(a)
+
\overline A_q\sum_a^*B_q(a).
\tag{3.1}
\]

The principal term is not zero, but it is harmless. Using the Ramanujan bound

\[
|c_q(A_q^{\rm phase}h\bar t_2)|\le(q,h)
\]

and summing squarefree `q~Q`,

\[
\boxed{
\mathcal P_{nr}\ll QH^2N^{o(1)}.
}
\tag{3.2}
\]

Relative to the critical pre-Poisson scale `Q^2H`, this saves the fixed power `H/Q`. After the original `H^{-1}` prefactor it is only `QH=M=N^{\beta+o(1)}`.

So the principal/Ramanujan packet is not the obstruction.

---

## 4. Frequency-side energy: PASS

The nonresonant injection implies that the frequencies

\[
r_{h,t_2}=A_q^{\rm phase}h\bar t_2\pmod q
\]

are distinct for fixed `q`.

Since inversion sends reduced residues into a subset of all residues,

\[
\sum_{a(q)}^*|B_q(a)|^2
\le
\sum_{z(q)}
\left|
\sum_{h,t_2}^{NR}b_{h,t_2}e_q(r_{h,t_2}z)
\right|^2.
\]

Full additive orthogonality gives

\[
\sum_{a(q)}^*|B_q(a)|^2
\ll qY N^{o(1)}.
\]

Summing `q~Q`,

\[
\boxed{
V_B:=\sum_{q\sim Q}\sum_a^*|B_q(a)|^2
\ll Q^2Y N^{o(1)}
=Q^2HT_2N^{o(1)}.
}
\tag{4.1}
\]

This part of G461/Route207 is correct.

---

## 5. Product-side centered variance: where the proof breaks

Character orthogonality gives the exact formula

\[
V_A
:=
\sum_{q\sim Q}\sum_{a(q)}^*|\Delta_q(a)|^2
=
\sum_{q\sim Q}\frac{|\mu(q)|}{\phi(q)}
\sum_{\substack{\chi\pmod q\\\chi\ne\chi_0}}
\left|\sum_{p,t_1}a_{p,t_1}\chi(pt_1)\right|^2.
\tag{5.1}
\]

Because the prime scales are separated, the compressed product coefficient

\[
c_n=\sum_{pt_1=n}a_{p,t_1}
\]

has divisor-bounded multiplicity and

\[
\sum_n|c_n|^2\ll XN^{o(1)}.
\tag{5.2}
\]

G461 then claims

\[
V_A
\ll
\left(Q+\frac XQ\right)
\sum_n|c_n|^2N^{o(1)}
\ll QX N^{o(1)},
\tag{5.3}
\]

citing the standard multiplicative large sieve “after conductor decomposition.”

That last step is not valid for the full set of nonprincipal characters in (5.1).

---

## 6. Exact conductor ledger

Write a nonprincipal character modulo squarefree `q` as induced from a primitive character of conductor `d|q`.

For fixed `d`, the dyadic `q~Q` multiples contribute total weight

\[
\sum_{q\sim Q\atop d\mid q}\frac1{\phi(q)}
\ll \frac{N^{o(1)}}d.
\tag{6.1}
\]

On a primitive-conductor block `d~D`, Montgomery--Vaughan's primitive large sieve gives

\[
\sum_{d\sim D}\sum_{\chi\bmod d}^{*}
\left|\sum_n c_n\chi(n)\right|^2
\ll (D^2+X)XN^{o(1)}.
\]

After the weight (6.1), the block is

\[
\boxed{
\ll (D+X/D)X N^{o(1)}.
}
\tag{6.2}
\]

This is `O(QX)` precisely once

\[
D\ge X/Q=K.
\]

Therefore

\[
\boxed{
V_A^{d\ge K}\ll QX N^{o(1)}.
}
\tag{6.3}
\]

But `d<K` remains. Principal centering removes only `chi_0 mod q`; it does not remove a nonprincipal primitive character of conductor `d` when that character is induced to many moduli `q` divisible by `d`.

This produces exactly the correction term (R2).

---

## 7. Why this is a genuine hostile issue

A coefficient-uniform `QX` conclusion cannot follow from centering + primitive large sieve alone.

For example, take a bounded coefficient sequence aligned with a fixed nonprincipal primitive character of a small conductor `d_0<K`. Every squarefree `q~Q` divisible by `d_0` contains the corresponding induced character. Its total contribution to (5.1) can be of order

\[
X^2/d_0,
\]

whereas

\[
QX=X^2/K.
\]

The ratio is `K/d_0`.

A finite stress test with `a_n=chi_3(n)` and squarefree `q` divisible by `3` explicitly exhibits this induced-character growth and eventually exceeds the claimed coefficient-uniform benchmark as `K` increases.

This toy sequence is **not** the actual prime-product sequence. Therefore G496 does not claim a counterexample to the physical M1 coefficients. The point is narrower and decisive:

> the cited large sieve does not prove G461 (5.3) for the actual all-character variance; an additional low-conductor prime/semiprime theorem, exceptional-character treatment, or exact low-spectrum projection is required.

The cached Montgomery--Vaughan primary source was independently rechecked after the blind freeze:

H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), 119--134.

Cached primary PDF SHA-256:

`720058876b871e8d1fef22acb285550a227ae9e3b1bedaa042f6d62f3299e8b9`.

Its large-sieve machinery controls primitive families; induced-character repetitions have to be grouped and paid for, not erased by the principal centering.

---

## 8. Corrected Cauchy bound

Combining (R1) with the valid frequency energy (4.1),

\[
\boxed{
|\mathcal D_{nr}|
\ll
\big(QX+\mathcal E_{<K}\big)^{1/2}
\big(Q^2HT_2\big)^{1/2}N^{o(1)}.
}
\tag{8.1}
\]

If one can prove

\[
\mathcal E_{<K}\ll QX N^{o(1)},
\tag{8.2}
\]

then G461's desired raw scale follows:

\[
(QX)^{1/2}(Q^2HT_2)^{1/2}
=Q^2H.
\tag{8.3}
\]

But with only the generic positive bound

\[
\mathcal E_{<K}\ll X^2N^{o(1)},
\]

one gets

\[
X(Q^2HT_2)^{1/2}
=Q^2H\sqrt K,
\tag{8.4}
\]

using `X=QK` and `H=KT_2`.

That is exactly the Route197 benchmark defect.

So centering has **localized** the `sqrt(K)` problem to low induced character conductors; it has not yet eliminated it unconditionally.

---

## 9. Logarithmic-lift budget

Route125 carries the physical logarithmic weight

\[
\frac{\log b\,\log f}{\log(mf)}.
\]

On the central cells,

\[
\frac{\log f}{\log(mf)}=O(1),
\qquad
\log b=O(\log N),
\]

so the literal lift already costs one macroscopic logarithm. Smooth tensor separation, dyadic cells and partial summation add only a finite further polylogarithmic budget.

Consequently, even **if** the critical raw estimate

\[
\mathcal D_{nr}\ll Q^2H L^{C_0}
\]

were available, after the original `H^{-1}` Poisson factor it becomes

\[
N L^{C_0},
\]

not `o(N/L)`.

The eventual covariance theorem still needs either:

- arbitrary logarithmic saving `L^{-A}` with `A` larger than the complete fixed lift/tensor budget plus one; or
- on fixed-power `K`, any genuine `K^{-eta}` saving, which dominates every fixed polylogarithm.

Thus G461 was correct that a critical `Q^2H` power bound would only be an intermediate reduction; G496's correction is that even this critical bound has not yet been proved for the complete centered product variance.

---

## 10. What survives from Route207

The following parts are independently confirmed:

| Item | G496 verdict |
|---|---|
| M1 `Q,H,X,Y,K` scale algebra | **PASS** |
| exact nonresonant `(h,t_2)` injection | **PASS** |
| principal/covariance decomposition | **PASS** |
| principal packet `O(QH^2N^o)` | **PASS** |
| frequency energy `V_B << Q^2HT_2N^o` | **PASS** |
| formal implication `V_A<<QX => D_nr<<Q^2H` | **PASS** |
| high-conductor `d>=K` part of `V_A` | **PASS** |
| all-character `V_A<<QX` from ordinary large sieve | **FAILS AS STATED** |
| full `sqrt(K)` recovery from separate positive moments | **NOT CERTIFIED** |
| repaired low-conductor target (R2) | **PROVED REDUCTION / OPEN THEOREM TARGET** |
| logarithmic criticality warning | **PASS** |
| Goldbach conjecture | **OPEN** |

---

## 11. Reusable repaired statement

> **G496 low-conductor repair lemma.** In the Route197 strict nonresonant M1 packet, after reduced-residue centering of the `pt_1` distribution, the principal packet is `O(QH^2N^o)` and the nonresonant frequency energy is `O(Q^2HT_2N^o)`. The centered product variance decomposes as
> \[
> V_A\ll QX N^{o(1)}+\mathcal E_{<K},
> \]
> where the first term contains every induced primitive conductor `d>=K=X/Q`, while
> \[
> \mathcal E_{<K}
> =\sum_{d<K}\frac{N^{o(1)}}d
> \sum_{\chi\bmod d}^{*}
> \left|\sum_{p,t_1}a_{p,t_1}\chi(pt_1)\right|^2
> \]
> is the exact low-conductor obstruction. Hence
> \[
> |\mathcal D_{nr}|
> \ll
> (QX+\mathcal E_{<K})^{1/2}(Q^2HT_2)^{1/2}N^{o(1)}.
> \]
> A theorem `E_<K << QX` recovers the critical `Q^2H`; generic positive control recovers only `Q^2H sqrt(K)`.

This is a theorem-interface repair, not a Goldbach proof.

---

## 12. Source / comparison ledger

- Route197 SHA-256: `e081608c12408e1585da2cb3747a5a00d2a938ce5ed324effda0317b2fb971d1`.
- Route207 SHA-256: `286450f0a990335c3619918b4a381062315bf74180612d60df69c137c95fc2be`.
- G461 frozen RESULT SHA-256: `ee9eb02945c0b8d10572b4890ff6ec0cf2fd51e6a52158c5b4ff3a6346b89e56`.
- G461 TRACE SHA-256: `aebeba468c2a76edfe51154a9a3d7fcc452f2bf5f9b4c32c8383d6136bd22c2e`.
- Montgomery--Vaughan primary PDF SHA-256: `720058876b871e8d1fef22acb285550a227ae9e3b1bedaa042f6d62f3299e8b9`.
- Blind G496 PROVISIONAL SHA-256: `d649eb97980e09610125fcd6ff1180a5a4e202da411d7fd7d5a6fcd14b25df75`.

No Lean/lake was run. No push was performed.

## Goldbach status

**OPEN.**
