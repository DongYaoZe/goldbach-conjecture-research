# G1047 RESULT — the exact M2 “vector Korolev” is a signed cross-level covariance theorem, not a formal Hilbert extension

Date: 2026-09-03 (+08:00)

Durable child: `goldbach-g1047-260901`

Logical session: `s_92201a17477f41f9e37bb2f7`

## Verdict

\[
\boxed{\textbf{NO ROUTINE VECTOR-VALUED KOROLEV EXTENSION; THE SHARP STRUCTURED VECTOR TARGET REMAINS OPEN.}}
\]

G1047 audits the scalar semiprime/composite-modulus logarithmic saving proved in frozen G988 and asks whether it can be upgraded to the exact M2 Hilbert packet while retaining the physical variables \(h,p_1,p_2\), all legal masks, and the outer signed level variable before positivity.

The answer has three parts.

1. **Korolev 2018 Theorem 1 remains a genuine scalar fixed-modulus input.** On each fixed legal \((s,h,p_1,p_2)\) cell it gives the G988 saving
   \[
   \sum_{r\asymp X}\mu(r)V(r)e_{s p_1p_2}(-Nh\bar r)
   \ll X\frac{\log\log N}{\log N},
   \qquad X=Q/s,
   \]
   with ample M2 range margin. The current MathNet/Izvestiya record is live; no correction or withdrawal was found in the targeted current audit.

2. **That theorem does not admit the required M2 upgrade by a formal Hilbert-space replacement.** In Korolev's primary proof, after the multiplicative decomposition and Cauchy, the decisive off-diagonal object is a scalar incomplete Kloosterman sum at one fixed modulus \(q\):
   \[
   \sum_{m\le M}^{\prime} e_q(a_1m^*+b_1m),
   \]
   to which a Weil/Estermann bound is applied. In the M2 packet the physical modulus after reciprocity is \(q=s p_1p_2\), so keeping the physical prime variables coherent makes that modulus vary with the vector coordinate. Squaring the needed Hilbert norm produces pairs of *different* physical levels/moduli. Those cross terms are not covered by Korolev's fixed-\(q\) scalar estimate.

3. **The exact structured Hilbert target can be identified.** Before reciprocity, on the primitive \(v=1\) top shell, define the physical \(p_2\)-vector \(F_r\) below. Expanding
   \[
   \left\|\sum_r\mu(r)F_r\right\|_{\ell^2(p_2)}^2
   \]
   gives exactly the signed \((r_1,r_2)\) kernel isolated by frozen G991. After an exact common-lcm pullback, complete cross-Parseval has no distinct-level resonance; diagonal levels and the small-lcm cross family are already fixed-power small. The sole logarithmic survivor is therefore the centered inverse-prime sampling covariance
   \[
   r_1\ne r_2,
   \qquad [r_1,r_2]>P^2L^C.
   \]
   Thus the right “vector Korolev theorem” is, up to already-deleted power-small pieces, **the G991 signed centered cross-level covariance theorem in reciprocal coordinates**.

A further sharp guardrail is proved here: a negative-log Korolev statement for **arbitrary bounded Hilbert-valued coefficients depending on \(r\)** is false. Such a coefficient may absorb both \(\mu(r)\) and the reciprocal phase, turning the sum into squarefree-unit mass. Hence any successful theorem must exploit the literal M2 coefficient structure; it cannot be a dimension-free black box for arbitrary vector coefficients.

The weakest sufficient successor theorem is consequently much narrower than G988's first full-packet formulation: it only needs an \(L^{-2A}\) saving on the **hard signed centered cross-level covariance**. Its square root yields the required \(L^{-A}\) gain in the linear M2 packet while preserving the G825/G868 full-\(H\) Parseval strength.

No audited current theorem proves this covariance estimate.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence gate and frozen inputs

G1047 has no STRICT BLIND fence. The following project results were checked read-only and SHA-256-valid before positive use:

```text
71ee1613382e21f6ed8d342ea3d8e34402b3bea0b084286adc79a6fbed18c537  outputs/G988/RESULT.md
65d2bc0322b2183c2f1270d1f8ef530160fb28a55b24a57277213c174505df87  outputs/G991/RESULT.md
215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a  outputs/G868/RESULT.md
b72d161ab844a16c0d30c5838055d181b6ffc6b73acbba1b974926d2b5a24876  outputs/G872/RESULT.md
a25ffc0d1a14c0b7fc6f1fde9b1b1ad6478fdcded7b4d0eae7f0790112fa2775  outputs/G825/RESULT.md
5083b371379eb495c50f812d4589d5f67a5e1673adb84d090c9aa593aa438c6c  outputs/G795/RESULT.md
```

Task/protocol hashes:

```text
205eeeef213d42531764031eafc3359f884ce0c926d3f7ece8f97c8194d845dd  tasks/G1047.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
```

The fixed target \(N\) is one adversarial sufficiently large even integer throughout. No target average is introduced. No sign erased by a positive norm is later reused.

---

## 2. Scalar G988 input and its exact range

The M2 scales are

\[
P=Q^\beta,
\qquad
H=Q^{2\beta-1},
\qquad
P^2=QH,
\qquad
\frac47<\beta<\frac7{12},
\tag{2.1}
\]

so

\[
Q^{1/7}<H<Q^{1/6}
\tag{2.2}
\]

up to endpoint conventions.

On the clean primitive top shell \(v=1\), G988 uses exact additive reciprocity

\[
 e_r(Nh\bar u)
 =e\!\left(\frac{Nh}{ru}\right)e_u(-Nh\bar r),
 \qquad u=s p_1p_2,
\tag{2.3}
\]

with

\[
X=Q/s,
\qquad
u=u\asymp sP^2.
\tag{2.4}
\]

The Archimedean factor in (2.3) remains inside the legal smooth weight.

Frozen G988 reads Korolev's primary Theorem 1 with fixed \(\varepsilon=1/4\). For arbitrary sufficiently large integer modulus \(q\), multiplicative \(|f|\le1\), \((a,q)=1\), and

\[
q^{1/2+\varepsilon}\ll x\le q,
\]

Korolev proves

\[
|S_q(x;f)|
\le
562x\frac{\log\log q}{\varepsilon\log q}.
\tag{2.5}
\]

For M2,

\[
\frac{X}{u^{3/4}}
\asymp
Q^{1-3\beta/2}s^{-7/4},
\tag{2.6}
\]

whose hostile endpoint exponent is

\[
1-\frac32\cdot\frac7{12}=\frac18.
\tag{2.7}
\]

Thus the scalar theorem has a fixed power of length margin and gives

\[
\boxed{
R_{s,h,p_1,p_2}
\ll
\frac Qs\frac{\log\log N}{\log N}
}
\tag{2.8}
\]

for each fixed legal generic \((s,h,p_1,p_2)\) cell.

This positive scalar input remains valid. G1047 does not weaken it.

---

## 3. Why Korolev's proof is not already Hilbert-valued in the required sense

The distinction is visible in the primary proof, not merely in the theorem statement.

Korolev's Lemma 5 decomposes the multiplicative variable by a prime factor \(p\) and introduces, on a dyadic prime block,

\[
S_r(Q)
=
\sum_{m\in A_{r-1}}f(m)
\sum_{Q<p\le Q_1}^{\prime}
 f(p)e_q(ap^*m^*+bpm).
\tag{3.1}
\]

He first takes absolute values in the outer \(m\)-sum and then Cauchy. The square contains

\[
\sum_{Q<p_1,p_2\le Q_1}
 f(p_1)\overline{f(p_2)}
 \sum_{m\le M}^{\prime}
 e_q\!\left(a(p_1^*-p_2^*)m^*+b(p_1-p_2)m\right).
\tag{3.2}
\]

For \(p_1\ne p_2\), the inner sum is exactly a scalar incomplete Kloosterman sum at the **same fixed modulus \(q\)**. Korolev invokes his Lemma 3, ultimately a Weil/Estermann estimate, to bound it.

This proves a precise interface statement:

\[
\boxed{
\text{Korolev's logarithm is produced after a scalar same-modulus quadratic correlation.}
}
\tag{3.3}
\]

The M2 upgrade asks for something different. After reciprocity the modulus is

\[
q=s p_1p_2,
\tag{3.4}
\]

and therefore changes with the physical vector coordinate. If \(p_1,p_2\) are retained in one Hilbert packet, the quadratic norm necessarily couples two distinct physical moduli. The resulting correlation is not of the form (3.2) at one \(q\).

So there is no source-legal step of the form

> “replace complex scalars by Hilbert vectors in Korolev's proof and keep the same bound.”

A new cross-modulus theorem would be required exactly at the first quadratic stage that creates the saving.

**Classification:** primary-source proof-interface audit.

---

## 4. A generic arbitrary-coefficient Hilbert Korolev theorem is false

This section gives a sharp guardrail on what “vector-valued Korolev” is allowed to mean.

Fix one legal scalar modulus \(q\) and one unit vector \(e\) in a Hilbert space \(\mathcal H\). Consider a hypothetical theorem uniform for all bounded \(r\)-dependent vectors \(g_r\in\mathcal H\) with \(\|g_r\|\le1\):

\[
\left\|
\sum_{r\asymp X}^{\prime}
\mu(r)g_r e_q(a\bar r)
\right\|_{\mathcal H}
\ll X L^{-\delta}
\tag{4.1}
\]

for some fixed \(\delta>0\).

Choose

\[
g_r:=\mu(r)e_q(-a\bar r)e.
\tag{4.2}
\]

Then \(\|g_r\|\le1\), and the summand becomes exactly

\[
\mu(r)g_r e_q(a\bar r)=\mu(r)^2e.
\tag{4.3}
\]

Hence

\[
\left\|
\sum_{r\asymp X}^{\prime}
\mu(r)g_r e_q(a\bar r)
\right\|
=
\#\{r\asymp X:\mu(r)^2=1,(r,q)=1\}.
\tag{4.4}
\]

On the legal \(s=1\), \(q=p_1p_2\) semiprime cell, the two large prime exclusions do not destroy the positive density of squarefree integers in a dyadic interval; the right side is \(\asymp X\). Thus (4.1) is impossible.

The same construction absorbs the extra smooth reciprocity phase if it is included in the coefficient class.

Therefore:

\[
\boxed{
\textbf{no arbitrary bounded Hilbert-coefficient extension can carry a fixed negative logarithm.}
}
\tag{4.5}
\]

This does **not** refute the structured M2 theorem. The physical vectors are highly constrained by one-count, lift masks, the reciprocal phase, prime support, and the common target. It instead shows that those structures must appear explicitly in the statement and proof.

**Classification:** proved elementary obstruction.

---

## 5. Exact physical vector before positivity

The cleanest common Hilbert space is the physical second-prime space, not the full coordinate direct sum.

Fix one legal \(s\) and the primitive \(v=1\) top shell. Put

\[
X\asymp Q/s,
\qquad r\asymp X,
\tag{5.1}
\]

and write the exact pre-reciprocity level phase as

\[
 e_r\!\left(C_rh\overline{p_1p_2}\right),
 \qquad
 C_r\equiv N\bar s\pmod r.
\tag{5.2}
\]

All populated terms retain the inherited unit masks; in particular the relevant \(h,p_1,p_2\) variables are units modulo their own level \(r\).

For a fixed legal tensor/mask cell define

\[
A_r(x)
:=
\sum_{h\asymp H}a_r(h)
\sum_{p_1\asymp P}b_{1,r}(p_1)
 e_r(C_rh\bar p_1 x),
\tag{5.3}
\]

and the physical vector indexed by \(p_2\):

\[
\boxed{
F_r(p_2)
:=
\rho_r b_{2,r}(p_2)A_r(\bar p_2).
}
\tag{5.4}
\]

Here \(\rho_r\) contains only legal coefficients still linear at this stage; it does not reinsert any sign or phase already spent by positivity.

The signed top packet is

\[
\boxed{
\mathcal T_s
=
\sum_{p_2}
\sum_{r\asymp X}^{sf}\mu(r)F_r(p_2).
}
\tag{5.5}
\]

Exact additive reciprocity (2.3) rewrites every scalar component of (5.4) without changing the numerical vector. Thus (5.5) is simultaneously the pre-reciprocity Hilbert realization and the exact vector form of the G988 reciprocal packet.

Now apply **one global Cauchy only in the physical \(p_2\) family**:

\[
|\mathcal T_s|^2
\le
n_2
\left\|
\sum_{r\asymp X}^{sf}\mu(r)F_r
\right\|_{\ell^2(p_2)}^2,
\qquad
n_2\ll \frac P{\log P}.
\tag{5.6}
\]

No level sign has been erased in (5.6). This is the correct Parseval-compatible location for a vector theorem.

---

## 6. The vector norm expands exactly to the G991 cross-level kernel

Expanding the energy in (5.6) gives

\[
\boxed{
\left\|
\sum_r\mu(r)F_r
\right\|_2^2
=
\sum_{r_1,r_2}
\mu(r_1)\mu(r_2)
\rho_{r_1}\overline{\rho_{r_2}}
\mathcal K(r_1,r_2),
}
\tag{6.1}
\]

where

\[
\mathcal K(r_1,r_2)
:=
\sum_{p_2}
 b_{2,r_1}(p_2)\overline{b_{2,r_2}(p_2)}
 A_{r_1}(\bar p_2)
 \overline{A_{r_2}(\bar p_2)}.
\tag{6.2}
\]

This is exactly the G991 non-diagonal level kernel with \(D=r\) on the \(v=1\) face.

Thus the phrase “vector-valued Korolev” is not merely analogous to G991. At the norm level needed by M2 it **is the same quadratic object**, written before or after the exact reciprocity coordinate change.

**Classification:** proved exact identity.

---

## 7. Repair of the common-lcm pullback notation

G1047 independently rechecks the key G991 orthogonality and records a small but important notation repair.

Let

\[
g=(r_1,r_2),
\qquad
r_1=ga,
\qquad
r_2=gb,
\qquad
M=[r_1,r_2]=gab.
\tag{7.1}
\]

Squarefree support gives pairwise coprimality of \(a,b,g\).

When pulling the two additive characters to modulus \(M\), one must **not** assume that a prime variable from level \(r_1\) is automatically a unit modulo the other level \(r_2\). Accordingly, let

\[
u_1p_1\equiv1\pmod{r_1},
\qquad
u_2p_1'\equiv1\pmod{r_2}.
\tag{7.2}
\]

The lifted phases are

\[
 e_M(bc h u_1x),
\qquad
 e_M(ac h'u_2x),
\tag{7.3}
\]

where \(c\equiv N\overline{s}\pmod M\) on the common legal target/lift cell. Complete \(x\)-orthogonality therefore requires

\[
\boxed{
bhu_1\equiv ah'u_2\pmod M.}
\tag{7.4}
\]

Reduce (7.4) modulo \(a\). Since \((b,a)=1\), \((h,a)=1\), and \(u_1\) is a unit modulo \(a\subset r_1\), the left side is a unit modulo \(a\), while the right side is \(0\). Therefore \(a=1\). Similarly, reduction modulo \(b\) gives \(b=1\).

Hence

\[
\boxed{
r_1=r_2.}
\tag{7.5}
\]

So frozen G991's conclusion is correct, but the fully literal common-lcm formula should use **own-level inverses lifted by \(M/r_i\)**, rather than silently writing every physical inverse modulo \(M\).

On the diagonal, the frozen large-level injectivity then gives the ordinary \((h,p_1)=(h',p_1')\) collision.

**Classification:** new exact notation/interface repair + independent proof of the level-diagonal complete Parseval statement.

---

## 8. Density/discrepancy split and the sole hard vector family

For each pair \((r_1,r_2)\), let \(M=[r_1,r_2]\) and define the weighted inverse-prime sampling measure

\[
\nu_{12}(x)
=
\sum_{p_2}
 b_{2,r_1}(p_2)\overline{b_{2,r_2}(p_2)}
 1_{x\equiv\bar p_2\,(M)}
\tag{8.1}
\]

on the kernel support. Because the same physical \(p_2\) contributes to both factors in (6.2), that support already imposes \((p_2,r_1r_2)=1\), so \(ar p_2mod M\) is literal. Decompose

\[
\nu_{12}=\bar\nu_{12}+\nu_{12}^{\circ}.
\tag{8.2}
\]

The complete mean term is zero for \(r_1\ne r_2\) by Section 7. Therefore every distinct-level kernel is a centered restricted-sampling covariance

\[
\boxed{
\mathcal K(r_1,r_2)=\mathcal D(r_1,r_2)
\quad (r_1\ne r_2),
}
\tag{8.3}
\]

where schematically

\[
\mathcal D(r_1,r_2)
=
\sum_{x\bmod M}
\nu_{12}^{\circ}(x)
A_{r_1}^{\uparrow M}(x)
\overline{A_{r_2}^{\uparrow M}(x)}.
\tag{8.4}
\]

Frozen G991 then supplies two unconditional deletions at the global signed-level scale:

- the diagonal \(r_1=r_2\) is smaller than the coefficient-blind critical energy by \(X^{-1}\);
- every cross pair with
  \[
  [r_1,r_2]\le P^2L^C
  \tag{8.5}
  \]
  is fixed-power small, with relative factor
  \[
  \frac{P^2}{X^2}L^{O(1)}
  =Q^{2\beta-2+o(1)},
  \tag{8.6}
  \]
  between \(Q^{-6/7+o(1)}\) and \(Q^{-5/6+o(1)}\).

Consequently the exact hard vector survivor is

\[
\boxed{
r_1\ne r_2,
\qquad
[r_1,r_2]>P^2L^C,
\qquad
\text{centered inverse-prime sampling only}.}
\tag{8.7}
\]

This substantially sharpens the first G988 successor formulation: a new theorem need not control the diagonal or the large-gcd/small-lcm cross family at logarithmic strength.

---

## 9. Exact critical Hilbert normalization

Define the level input energy

\[
E_r
:=
\sum_{h,p_1}|a_r(h)b_{1,r}(p_1)|^2.
\tag{9.1}
\]

On a clean normalized prime-indicator cell,

\[
E_r\ll \frac{HP}{\log P}L^{O(1)}.
\tag{9.2}
\]

The positive fixed-level Parseval estimate gives

\[
\|F_r\|_2^2\ll |\rho_r|^2 rE_r
\tag{9.3}
\]

up to the fixed legal cell seminorms. Coefficient-blind Cauchy in the \(X\) levels therefore yields the critical vector energy

\[
\boxed{
\mathcal E_{\rm crit}
:=
X\sum_{r\asymp X}|\rho_r|^2rE_r.
}
\tag{9.4}
\]

For unit-scale \(\rho_r\), (9.2) gives

\[
\mathcal E_{\rm crit}
\asymp
X^3\frac{HP}{\log P}
\tag{9.5}
\]

at the clean ledger level.

If one could improve (9.4) by \(L^{-2A}\), then (5.6) gives

\[
\begin{aligned}
|\mathcal T_s|
&\ll
\left(\frac P{\log P}\right)^{1/2}
\left(
X^3\frac{HP}{\log P}
\right)^{1/2}L^{-A}\\
&=
\boxed{
\frac{P\sqrt H}{\log P}X^{3/2}L^{-A}
}
\\
&=
\boxed{
X\frac{P\sqrt{HX}}{\log P}L^{-A}.
}
\end{aligned}
\tag{9.6}
\]

This is exactly the G988 desired Parseval baseline with a fixed negative logarithm.

Thus the logarithm required in the linear packet is the square root of an energy-level logarithm:

\[
\boxed{L^{-2A}\text{ in signed covariance }\Longrightarrow L^{-A}\text{ in the M2 packet}.}
\tag{9.7}
\]

---

## 10. Weakest sufficient successor theorem

The full generic vector theorem is unnecessarily strong and, with arbitrary coefficients, false. The diagonal and small-lcm pieces also require no new theorem.

The weakest sufficient statement isolated by G1047 is therefore the following.

### G1047-SCV — structured centered vector covariance theorem

Fix one legal M2 compact cell, one fixed adversarial sufficiently large even \(N\), and a legal polylogarithmic lift/projector state (with \(v=1\) giving the G988 top face). Let \(X\asymp Q/(sv)\), and retain exactly the physical \(h,p_1,p_2\) one-count, all inherited unit/coprimality masks, the legal tensor/localizer coefficients, and the outer squarefree Möbius sign through the level sum.

For some fixed \(A>0\) and enough fixed margin \(C_0\) to pay the declared restoration budget, prove

\[
\boxed{
\left|
\sum_{\substack{r_1\ne r_2\\
[r_1,r_2]>P^2L^C}}
\mu(r_1)\mu(r_2)
\rho_{r_1}\overline{\rho_{r_2}}
\mathcal D(r_1,r_2)
\right|
\ll
X\left(
\sum_{r\asymp X}|\rho_r|^2rE_r
\right)L^{-2A-C_0}.
}
\tag{10.1}
\]

The theorem must act **before** any positive direct-sum norm in \(r\) erases \(\mu(r)\).

Frozen G991's diagonal and small-lcm deletions then add only fixed-power errors. Taking the square root of the resulting vector energy and using the single physical \(p_2\)-Cauchy gives (9.6) with a surviving negative logarithm after the fixed restoration budget.

Equation (10.1), rather than an arbitrary vector-valued version of Korolev 2018, is the sharp M2 successor theorem.

Equivalent descriptions are:

1. a structured semiprime-modulus vector Korolev theorem at the G825/G868 Parseval norm;
2. a signed cross-level reciprocal covariance theorem after exact additive reciprocity;
3. a centered restricted inverse-prime sampling theorem on distinct low-gcd levels above the prime-square lcm threshold.

No audited current theorem proves (10.1).

---

## 11. Why the scalar theorem and the vector theorem cannot be concatenated

The old G988 dichotomy can now be stated more sharply.

### Korolev first

Fixing \((h,p_1,p_2)\) gives the scalar \(L^{-1+o(1)}\) saving, but it separates the variables whose joint Parseval geometry recovers \(H\). Absolute restoration leaves the polynomial factor

\[
H\frac{\log\log Q}{L^2}
\tag{11.1}
\]

relative to the critical \(Q^2\) scale after the physical macroscopic logarithm. Since \(H\ge Q^{1/7+o(1)}\), no fixed logarithm pays it.

### Parseval first, level by level

G825/G868 recover the full \(H\) power and land at the critical scale, but frozen G872 proves that after the level family is placed in a positive Hilbert direct sum, multiplication by \(\mu(r)\) is unitary. The signed level information is then gone.

### Vector Cauchy before level positivity

The only legal combination is (5.6): one physical-prime Cauchy while the level sum is still signed. That creates the cross-level covariance (6.1). Hence the missing theorem is not a clever order swap of two existing black boxes; it is exactly a new estimate for the new non-diagonal quadratic object.

---

## 12. Current literature status

Primary/current source used positively for the scalar statement:

- M. A. Korolev, *Kloosterman sums with multiplicative coefficients*, Izvestiya: Mathematics **82** (2018), no. 4, 647–661, DOI `10.1070/IM8633`, arXiv:1610.09171.
- Primary TeX already vendored by frozen G988:
  `outputs/G988/sources/korolev_1610.09171.tex`, SHA-256
  `7fec569881822e0efc731e2875301e2553e3bf1d7e426c04beb841d78f17a9e5`.
- Current record checked 2026-09-03:
  `https://www.mathnet.ru/php/archive.phtml?jrnid=im&option_lang=eng&paperid=8633&wshow=paper`.

The live record still gives the published 2018 article, the same theorem family, and no correction/withdrawal notice was surfaced by the targeted audit.

A targeted current search for Hilbert/vector-valued multiplicative Kloosterman estimates, varying/composite-modulus vector large sieves, and reciprocal-sum theorems did not locate a primary theorem whose printed hypotheses imply (10.1). This is a search result, not an impossibility theorem about all literature.

No external theorem beyond the already-audited Korolev scalar input is used positively in the new G1047 reductions.

---

## 13. Sign, mask, and one-count chronology

1. \(N\) is fixed and adversarial; no target averaging occurs.
2. Both physical primes \(p_1,p_2\) occur exactly once.
3. The material variable \(h\) occurs exactly once.
4. The essential lift mask \((h,s)=1\) and inherited level-unit masks are retained.
5. Additive reciprocity is exact; its Archimedean factor remains in the legal smooth weight.
6. \(\mu(r)\) remains linear through (5.6) and the expansion (6.1).
7. No levelwise positive norm is taken before the signed cross-level kernel is formed.
8. The G825/G868 \(h,p_1\) Parseval structure is not claimed after a scalar Korolev estimate has already separated those coordinates.
9. The G872 sign-gauge obstruction is respected: once a positive direct sum in \(r\) is taken, no Möbius saving is reused.
10. The common-lcm pullback uses each prime inverse modulo its **own** level and lifts the additive character by \(M/r_i\); it does not assume cross-level prime coprimality that is absent from the physical masks.
11. Diagonal and small-lcm cross pairs are removed by already-proved positive incidence/Parseval estimates, not by crediting extra Möbius cancellation.
12. Post-Poisson descendants are not multiplied on top of the pre-Poisson packet.

---

## 14. Diagnostics

`outputs/G1047/CHECKER.py` is stdlib-only and checks:

- exact M2 exponents \(2\beta-1\in[1/7,1/6]\);
- the Korolev \(\varepsilon=1/4\) hostile length margin exponent \(1/8\);
- finite distinct-level common-lcm collisions using the corrected own-level inverse lift;
- exact identity between the signed physical vector norm and its expanded cross-level Gram;
- a finite adversarial bounded coefficient that cancels both the Möbius sign and reciprocal phase.

Recorded output:

```text
M2 H exponent range: 1/7 to 1/6
Korolev epsilon=1/4 worst length margin exponent: 1/8
Distinct-level complete cross-Parseval collisions absent in 12 level pairs
Signed vector norm = expanded cross-level Gram, error 0.0
Adversarial bounded Hilbert/scalar coefficient removes all phase: mass 12124 out of 20000
G1047 CHECK PASS
```

The finite checks are diagnostics only. The promoted vector-Gram identity, common-lcm orthogonality, and arbitrary-coefficient obstruction have the exact arguments given above.

---

## 15. Claim ledger

| Claim | G1047 status |
|---|---|
| G988 scalar arbitrary-composite Korolev log saving | **FROZEN / RETAINED** |
| Korolev Theorem 1 is a fixed-modulus scalar theorem | **PRIMARY SOURCE YES** |
| Korolev proof's decisive quadratic correlation stays at one fixed modulus | **PRIMARY SOURCE VERIFIED** |
| formal dimension-free extension to arbitrary bounded Hilbert coefficients | **FALSE — explicit coefficient cancellation obstruction** |
| exact physical \(p_2\)-Hilbert packet can be formed before level positivity | **YES — PROVED REDUCTION** |
| its squared norm expands to the G991 \((r_1,r_2)\) kernel | **YES — EXACT IDENTITY** |
| common-lcm pullback may require \(p_1\) invertible modulo the other level | **NO — notation repaired; own-level inverses suffice** |
| complete cross-Parseval has a distinct-level main term | **NO — level diagonal** |
| diagonal levels need a new logarithmic theorem | **NO — fixed-power small globally** |
| \([r_1,r_2]\le P^2L^C\) cross pairs need a new log theorem | **NO — fixed-power small** |
| unique hard vector family | **distinct levels, lcm \(>P^2L^C\), centered restricted sampling** |
| scalar Korolev automatically controls that hard family | **NO** |
| weakest sufficient theorem | **G1047-SCV signed centered cross-level covariance (10.1)** |
| current audited theorem proves G1047-SCV | **NO LOCATED MATCH** |
| requested full vector negative logarithm proved | **NO** |
| M2 closed | **NO** |
| binary Goldbach | **OPEN** |

---

## Parent-facing bottom line

G1047 sharpens G988 rather than overturning it.

The scalar semiprime/composite-modulus problem is solved at logarithmic strength by Korolev 2018 for every fixed physical \((s,h,p_1,p_2)\) cell. But the needed M2 upgrade is not a routine Hilbert-valued version of that theorem. Korolev's saving is created after Cauchy by scalar Kloosterman correlations at one fixed modulus. In the physical M2 vector packet the modulus varies with the retained prime coordinates, and the required Hilbert square creates genuine cross-level/common-lcm correlations.

There is also an exact reason one must not formulate the successor with arbitrary Hilbert coefficients: an arbitrary bounded vector coefficient can simply conjugate the Möbius sign and reciprocal phase, leaving positive squarefree mass and destroying every negative logarithm.

For the literal M2 structure, however, the vector problem admits a precise reduction. Keep the signed level sum inside one physical \(p_2\)-Hilbert space and take the single G825-type \(p_2\) Cauchy before level positivity. The squared norm is exactly the G991 \((r_1,r_2)\) covariance. With the common-lcm pullback written correctly using own-level inverses, complete cross-Parseval is level-diagonal. The diagonal and all small-lcm cross pairs are already power-small. What remains is only the signed centered inverse-prime sampling covariance for

\[
r_1\ne r_2,
\qquad
[r_1,r_2]>P^2L^C.
\]

A fixed \(L^{-2A}\) saving for this energy gives the desired \(L^{-A}\) in the linear packet and preserves the full \(H\) recovery. That is the weakest sufficient successor theorem now identified.

It is not presently proved.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]
