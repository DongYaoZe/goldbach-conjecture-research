# G862 RESULT — hostile obstruction/countermodel for Stage-B moving discrete masks

Date: 2026-09-01
Logical session: `s_69f3eae276bf0cfd196aa01e`

## Verdict

\[
\boxed{\textbf{GENERIC MOVING SUPPORT MASKS ADMIT STRONG FINITE COUNTERMODELS.}}
\]

For the exact maintained Stage-B notation

\[
\alpha_n(h,r,p)=c_h\mu(r)w_n(h,r,p),
\]

one cannot infer either **uniform bounded/polylogarithmic projective rank** or **uniform low discrete variation in the hard prime** merely from boundedness, one-count language, support language, or the fact that each fixed-\(n\) Gram matrix has rank one.

G862 proves three elementary hostile facts.

1. **Low rowwise variation does not force low projective rank.** There are 0–1 moving-support families with exact projective rank equal to the number \(M\) of hard-prime states while every fixed physical coordinate has BV at most 3.
2. **Low projective rank does not force low variation.** There are rank-one 0–1 families whose hard-prime BV is exactly \(M\).
3. **Generic arithmetic support masks can encode arbitrary finite hard-prime frequencies.** For any finite distinct prime list \(n_1,\dots,n_M\) and any subset \(S\), the single divisibility predicate
   \[
   1_{n_j\mid T},\qquad T=\prod_{j\in S}n_j,
   \]
   realizes exactly the binary pattern \(1_S(j)\). Hence an unrestricted target/divisibility mask can be chosen to correlate at order \(M\) with a prescribed finite oscillatory prime phase.

However,

\[
\boxed{\textbf{THESE GENERIC COUNTERMODELS DO NOT REFUTE THE ACTUAL PHYSICAL }w_n\textbf{ FAMILY.}}
\]

The fixed-target Stage-B geometry has strong restrictions absent from the generic models. In particular, on the maintained hard-prime scale \(n\asymp P>N^{1/2}\), a fixed target \(N\) has at most one hard prime divisor. On the nonzero material range \(|h|<n\), the condition \(n\mid Nh\) therefore reduces to the same at-most-one target-divisor layer. Prime hard \(n\) is also automatically coprime to physical factors strictly smaller than \(n\). Thus the obvious target/gcd layers cannot encode arbitrary hard-prime frequency patterns.

Frozen G815, which became available before the G862 evidence gate, gives further **related-packet** evidence that on the one-copy J=7 Irving packet the deterministic one-count layer is actually \(n\)-independent, the target layer has at most one hard prime, and the remaining nonkernel dependence is smooth/Abel-separable. But G815 is not a literal extraction of the G724 Stage-B pair/Gram packet, and the direct successor G861 (exact moving-mask extraction) has no frozen output at G862 freeze; the intended hostile integration audit G858 is also unavailable. Therefore G862 does **not** promote the full maintained G724 weight to low rank or low BV.

The sharp conclusion is:

\[
\boxed{
\begin{array}{l}
\text{generic bounded/projective-mask closure: refuted;}\\
\text{generic low-BV closure: refuted;}\\
\text{bounded projective rank is not a necessary target;}\\
\text{rowwise BV can remain tiny even when projective rank is maximal;}\\
\text{actual physical Stage-B mask family: no counterexample found, but still not fully certified;}\\
\text{next legal target: exact physical extraction + direct BV/projective-mass audit,}\\
\text{or a source theorem accepting the structured moving mask directly.}
\end{array}}
\]

**Physical Stage B remains OPEN in the hostile-maintained ledger. Binary Goldbach remains OPEN.**

---

## 1. Evidence chronology and dependency gate

G862 was dispatched with an explicit warning that G824 and G830 were unfinished and could not be used positively unless they became frozen/hash-valid before dependency use.

At the G862 gate:

- **G824:** `RESULT.md` was read-only and its `RESULT.sha256` recomputed correctly. It had therefore become eligible as frozen evidence. G862 does not need any substantive G824 theorem for the countermodels below; its later-valid status is recorded only to satisfy chronology.
- **G830:** `RESULT.md` was not read-only and had no `RESULT.sha256`. It remains ineligible for positive use and is not used.

The directly relevant frozen/hash-valid maintained inputs are G724, G747, G752, G813, G814, G815 and G816.

The immediate extraction task **G861** has no output directory at G862 freeze. Hence G862 cannot pretend that the complete discrete \(w_n\) anatomy has already been written explicitly by that successor.

No external analytic theorem is newly imported positively by G862. The new mathematical content is finite linear algebra, discrete BV, and a finite arithmetic divisibility construction.

---

## 2. Maintained target and what is actually open

Frozen G724 records the Stage-B pair coefficient

\[
W_{12}(n)
=c_{h_1}\overline{c_{h_2}}\mu(r_1)\mu(r_2)
 w_n(h_1,r_1,p_1)\overline{w_n(h_2,r_2,p_2)}.
\tag{862.1}
\]

For fixed \(n\), this is a rank-one Gram coefficient across the two physical sides. G724 correctly warns that this does not imply a low-rank three-variable tensor across \(n\).

Frozen G813 sharpens the unresolved part: after already-understood reciprocal phase, residual sign, gcd and smooth layers are removed where legally justified, the uncertified object is the remaining hard-prime-dependent **one-count/support/target-conditioned family** and any joint localizer dependence not explicitly separated.

Frozen G816 proves that literal modulus independence is stronger than necessary for the Irving-style route: rowwise discrete bounded variation in the running modulus is sufficient, with linear cost. But G816 also warns that arbitrary bounded sequences may have variation of the full hard-family size and may encode the oscillatory phase itself.

G862 tests exactly how severe that warning is.

---

## 3. Definitions for the finite hostile test

Let

\[
\mathcal N=\{n_1,\ldots,n_M\}
\]

be any finite ordered list of distinct prime labels, and let

\[
\mathcal X=\{x_1,\ldots,x_M\}
\]

be finite physical-state labels. A moving support family is a 0–1 matrix

\[
\mathsf W=(w_{n_j}(x_i))_{1\le j,i\le M}.
\]

### 3.1 Exact projective rank

Any exact separation

\[
w_n(x)=\sum_{\rho=1}^R t_\rho(n)v_\rho(x)
\tag{862.2}
\]

makes the matrix \(\mathsf W\) have rank at most \(R\). Thus ordinary matrix rank is an immediate lower bound for projective rank.

For a Gram family

\[
G_n(x,y)=U_n(x)\overline{U_n(y)},
\tag{862.3}
\]

any scalar projective expansion in \(n\) versus \((x,y)\) similarly requires at least the dimension of the span of the flattened matrices \(G_n\).

### 3.2 Two BV notions must not be conflated

For an ordered finite prime list \(\mathcal N=(n_1,\ldots,n_M)\), define the **prime-order diagnostic BV**

\[
\|z\|_{BV,\mathcal N}
:=\max_j|z_{n_j}|+\sum_{j=1}^{M-1}|z_{n_{j+1}}-z_{n_j}|.
\tag{862.4}
\]

This directly measures movement from one hard-prime state to the next and is the natural finite diagnostic for G862's frequency question.

It is **not literally G816's norm**. Frozen G816 defines BV on consecutive integer moduli \(q,q+1\) in a full interval. Therefore any positive attachment to G816 must first separate the prime support/\(\Lambda(n)\) coordinate and produce a theorem-facing extension to all integer moduli with controlled integer BV. G815 does this for its related pre-Irving packet; G862 does not assume it for the full G724 pair packet.

The rank/BV independence below holds in either indexing convention: for the exact G816 convention simply replace the prime labels \(n_j\) in Countermodels A/B by \(M\) consecutive integer modulus labels.

---

## 4. Countermodel A: maximal projective rank with uniformly tiny BV

Define

\[
\boxed{w_{n_j}(x_i)=1_{i=j}.}
\tag{862.6}
\]

Then \(\mathsf W=I_M\), so

\[
\boxed{\operatorname{rank}(\mathsf W)=M.}
\tag{862.7}
\]

Consequently every exact decomposition (862.2) requires \(R\ge M\).

This remains hostile even for approximation at the natural \(\ell^2\) scale. If \(B\) has rank at most \(R\), then \(\dim\ker B\ge M-R\). For every unit vector \(v\in\ker B\),

\[
(I_M-B)v=v.
\]

Taking an orthonormal basis of \(\ker B\) gives the elementary Frobenius lower bound

\[
\boxed{\|I_M-B\|_F^2\ge M-R.}
\tag{862.8}
\]

Thus any approximation with relative Frobenius error at most \(\varepsilon<1\) requires

\[
R\ge (1-\varepsilon^2)M.
\tag{862.9}
\]

Yet for every fixed state \(x_i\), the sequence across the ordered labels has only one isolated spike. Therefore

\[
\boxed{
\sup_i\|n\mapsto w_n(x_i)\|_{BV,\mathcal N}\le3.
}
\tag{862.10}
\]

If the labels are instead \(M\) consecutive integer moduli, the **literal G816 integer-BV norm** is also at most 3. Thus the abstract statement “small BV does not force small projective rank” is valid for G816's exact norm; the prime-labelled version is only a hard-prime diagnostic until prime support has been separated.

The same example reproduces the fixed-\(n\) Gram warning. Put \(U_{n_j}=e_j\) in \(\mathbb C^M\). Each

\[
G_{n_j}=e_je_j^*
\]

has matrix rank one, but the \(M\) diagonal matrix units are linearly independent. Hence the \(n\)-family of rank-one Gram matrices has scalar projective span dimension exactly \(M\).

### Consequence

\[
\boxed{
\text{Low rowwise BV can coexist with maximal projective rank.}
}
\tag{862.11}
\]

Therefore a bounded/polylog projective-rank theorem is **not necessary** if a direct BV-weighted theorem such as the G816 interface is available.

---

## 5. Countermodel B: projective rank one with maximal variation

Fix one state \(x_1\) and define

\[
w_{n_j}(x_1)=1_{j\equiv1\pmod2},
\qquad
w_{n_j}(x_i)=0\quad(i>1).
\tag{862.12}
\]

This factors as one scalar hard-prime sequence times one fixed state vector. Hence

\[
\boxed{\operatorname{rank}(\mathsf W)=1.}
\tag{862.13}
\]

But consecutive values switch at every step. For even \(M\), with the convention (862.12),

\[
\boxed{
\|j\mapsto w_{n_j}(x_1)\|_{BV}=M.
}
\tag{862.14}
\]

More robustly, if a sequence \(z_j\) uniformly approximates this alternating mask with error \(<1/4\), then every adjacent jump has size at least \(1/2\), so

\[
\|z\|_{BV}\ge\frac{M-1}{2}.
\tag{862.15}
\]

### Consequence

\[
\boxed{
\text{Low projective rank does not imply low hard-prime BV.}
}
\tag{862.16}
\]

This also explains why frozen G816 correctly replaces “rank” by **projective BV mass** as the theorem-relevant quantity.

---

## 6. Countermodel C: a finite arithmetic mask can encode any binary prime pattern

Let \(S\subseteq\{1,\ldots,M\}\) be arbitrary and define the integer

\[
\boxed{T_S:=\prod_{j\in S}n_j.}
\tag{862.17}
\]

Since the \(n_j\) are distinct primes,

\[
\boxed{
1_{n_j\mid T_S}=1_S(j)
\qquad(1\le j\le M).
}
\tag{862.18}
\]

Thus a single target/divisibility-style arithmetic predicate realizes **every** finite binary support pattern when the target integer is unrestricted.

This yields a direct frequency-encoding obstruction. Let \(z_j\) be any unit complex phases. Partition the unit circle into eight sectors of angular width \(\pi/4\). One sector contains at least \(M/8\) of the \(z_j\). Let \(S\) be those indices. After rotation to the sector center,

\[
\Re\sum_{j\in S}z_j
\ge \cos(\pi/8)|S|
\ge \frac{\cos(\pi/8)}8 M.
\tag{862.19}
\]

By (862.18), this \(S\) is realized by the arithmetic mask \(1_{n_j\mid T_S}\). Therefore

\[
\boxed{
\left|\sum_{j=1}^M1_{n_j\mid T_S}z_j\right|
\gg M.
}
\tag{862.20}
\]

So there cannot be a nontrivial exponential/minor-arc cancellation theorem uniform over **generic unrestricted arithmetic support masks** of this kind. The support can simply select a coherent phase sector.

This is a finite arithmetic countermodel, not a statement about the actual Goldbach target.

---

## 7. Why the generic arithmetic countermodel does not transfer to fixed physical \(N\)

The generic construction chooses \(T_S\) after seeing the desired hard-prime pattern, and \(T_S\) grows as the product of all selected hard primes. The physical problem does not have that freedom: the target \(N\) is fixed in advance and the hard prime scale is above the square root.

On the maintained equality strip,

\[
n\asymp P>N^{1/2}.
\tag{862.21}
\]

If two distinct hard primes \(n_1,n_2\) both divided \(N\), then

\[
n_1n_2>N,
\]

impossible. Hence

\[
\boxed{\#\{n\asymp P:n\text{ prime},\ n\mid N\}\le1.}
\tag{862.22}
\]

For the nonzero Poisson/material modes the maintained scales give \(|h|\ll HL^{O(1)}=o(P)\). Thus for large \(N\), \(|h|<n\). If prime \(n\mid Nh\), then \(n\nmid h\), so

\[
n\mid N,
\]

again producing at most one exceptional hard prime.

Likewise, when a physical factor \(u\) satisfies \(0<u<n\) and \(n\) is prime,

\[
(n,u)=1
\]

automatically. Such gcd masks cannot encode an arbitrary pattern across hard primes.

Therefore the strongest generic “target mask can imitate any frequency” obstruction is **structurally excluded** for these obvious physical target/gcd layers.

---

## 8. What can and cannot presently be said about the actual physical moving family

### 8.1 Evidence in favor of low complexity

Frozen G815 became hash-valid before the G862 gate. On the related one-copy J=7 equality/Irving packet it performs an explicit inventory and concludes:

- deterministic prescribed-window one-count is independent of hard \(n\);
- coprimality with smaller physical factors is automatic;
- target-forced hard-\(n\) dependence is at most one prime;
- root-number data have already been reassembled into the reciprocal kernel;
- hard-prime Vaughan reassembly produces the explicit \(\Lambda(n)\) coordinate;
- the remaining nonkernel dependence is smooth/local and admits exact Abel/Stieltjes separation.

These facts are highly relevant **plausibility evidence**: the physical packet is much more rigid than Countermodel C.

Frozen G816 also shows why raw projective rank may be the wrong target. Countermodel A demonstrates abstractly—using consecutive integer modulus labels for the literal G816 norm—that singleton movement can have uniformly bounded rowwise BV despite maximal projective rank. For the physical prime-labelled family this becomes relevant only after the prime/\(\Lambda(n)\) support is legally separated and the remaining amplitude is extended to integer moduli; G862 does not assume that step for G724.

### 8.2 Why G862 does not promote G724 Stage B

There are still two scope barriers.

First, G815 is an equality-specific one-copy pre-Irving decomposition. The G724 Stage-B theorem acts on the two-copy affine Gram/circle packet (862.1), and frozen G813/G814 insist that exact theorem-facing support and main-compatible off-shell behavior must be checked for that packet, not inferred from a related earlier route.

Second, the direct extraction task G861 has not returned a frozen result. G862 therefore does not possess the promised complete list of every remaining G724 hard-prime-dependent discrete selector. Without that list, it would be circular to assert that all selectors fall into the benign classes above.

The intended hostile audit G858 of the G815 repair is likewise not available at G862 freeze. G815 may be used as frozen positive evidence for its own stated packet, but not as a substitute for the missing G724-specific extraction/audit.

Hence:

\[
\boxed{
\text{No physical countermodel is certified, but no full physical low-BV/projective theorem is certified either.}
}
\tag{862.23}
\]

---

## 9. The correct invariant to target next

The finite models give a useful design decision.

### 9.1 Do not require bounded projective rank as a necessary condition

Countermodel A has projective rank \(M\) but rowwise BV at most 3; this is true even with consecutive integer modulus labels, so it matches the literal G816 BV convention. If the analytic theorem only pays rowwise variation, insisting on polylog rank would reject a family that can be admissible for the stronger weighted theorem. For the physical prime packet, one must still separate prime support before invoking that conclusion.

Thus the next physical extraction should not ask first:

\[
\text{“is }w_n\text{ polylog rank?”}
\]

It should ask the weaker quantitative question:

\[
\boxed{
\sup_{h,r,p}
\|n\mapsto w_n(h,r,p)\|_{BV(n\asymp P)}
\quad\text{or the corresponding projective BV mass.}
}
\tag{862.24}
\]

### 9.2 But boundedness alone is useless

Countermodel B and Countermodel C show that a bounded or even rank-one mask can oscillate at full hard-prime frequency. Therefore every discrete selector must still be anatomically classified. “Bounded deterministic support” is not a theorem hypothesis.

### 9.3 A structured moving-mask theorem is logically viable

The generic countermodels rule out coefficient-blind theorems, not the task envisioned by G863. A theorem may legitimately exploit restrictions such as:

- at most \(O(1)\) target-divisor exceptions;
- interval/step support in the ordered hard variable;
- bounded number of threshold changes;
- low total BV;
- exact projectors whose projective **BV mass**, not raw rank, is controlled;
- source-admissible smooth prime coordinates.

That is the safe analytic successor.

---

## 10. Diagnostic finite check

`outputs/G862/countermodel_check.py` uses exact rational Gaussian elimination and verifies on 16 explicit prime labels:

- moving-singleton support matrix rank = 16;
- every fixed-state BV in that model is at most 3;
- alternating one-state support matrix rank = 1;
- its active-state BV = 16;
- a product-of-selected-primes divisibility mask realizes a prescribed arbitrary subset exactly;
- the 16 fixed-\(n\) rank-one Gram matrix units have span dimension 16.

The computation is diagnostic only. The general statements are the elementary proofs above.

---

## 11. Claim ledger

| Claim | G862 status |
|---|---|
| fixed-\(n\) rank one implies low global projective rank | **REFUTED** |
| generic moving 0–1 support has uniformly bounded/polylog projective rank | **REFUTED** |
| generic moving 0–1 support has uniformly low hard-prime BV | **REFUTED** |
| low rowwise BV implies low projective rank | **REFUTED** |
| low projective rank implies low rowwise BV | **REFUTED** |
| generic divisibility/target mask can encode arbitrary finite hard-prime support | **PROVED finite arithmetic lemma** |
| generic support can select a coherent sector of any finite phase sequence | **PROVED finite lemma** |
| physical fixed-\(N\) target-divisor mask can encode arbitrary hard-prime subset | **NO; at most one hard prime on \(P>N^{1/2}\)** |
| obvious physical gcd masks with smaller variables encode hard-prime frequency | **NO on the prime hard scale** |
| G815 gives evidence of benign discrete anatomy on its one-copy J=7 packet | **YES / frozen related-packet evidence** |
| G815 alone proves the complete G724 Stage-B pair mask admissible | **NO / scope mismatch** |
| exact G724 moving-mask family has certified bounded projective rank | **OPEN** |
| exact G724 moving-mask family has certified low BV/projective BV mass | **OPEN** |
| generic coefficient-blind Stage-B moving-mask theorem is viable | **NO / countermodels** |
| structured physical-mask theorem exploiting restricted anatomy is viable | **NOT REFUTED; plausible successor** |
| physical Stage B | **OPEN in hostile-maintained ledger** |
| binary Goldbach | **OPEN** |

---

## 12. Provenance hashes

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
767ac3e5475b6037952421c0ef3edb0fd0f63dc04c41c560f0ac36e944d800a0  tasks/G862.md
60a4365c6053b3e00e0acfcfecb803a2e1da6f929a7214a7024fc228c189e728  outputs/G724/RESULT.md
aeb72105248476edf0e7797958b521a4145756a0c97fca6692184ef8b71fa371  outputs/G747/RESULT.md
6fcc04bfbb6cde1f702ceb64d1f1e988125306ee74b9403135ea5e547201795b  outputs/G752/RESULT.md
d2672bddf56e7ceb2eb3830899939c18080182d1fc3a1bf1f917c044d73d77d8  outputs/G813/RESULT.md
7c1e8419c993d7dc83414b101f52ce86a6390102e08ed99116bbcec33c467e11  outputs/G814/RESULT.md
1f1eefde0135d60fc54cc808a6537a4d8d8335046310532979dcaa3cb2b80099  outputs/G815/RESULT.md
2d82c0ac2a75b93abf491e56df239f7e915c9fa065d7eaf02e0c32c2f91cfb06  outputs/G816/RESULT.md
728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045  outputs/G824/RESULT.md
```

G830 was explicitly gated out and is not listed as positive provenance.

---

## Parent-facing conclusion

G862 supplies the hostile theorem that the project needed before spending more effort on “low rank.” Arbitrary moving support is fully capable of carrying the hard-prime frequency: it can have maximal global rank, maximal variation, or exact finite arithmetic phase-selection behavior. No generic bounded-mask theorem can close Stage B.

But the physical Goldbach packet is not generic. Its fixed-target scale already kills the most dangerous target-divisibility encoder, and related frozen equality work suggests that many apparently moving arithmetic layers are actually static, sparse, or smooth. The remaining job is therefore **anatomical**, not abstract: extract every actual G724 moving selector and prove its BV/projective-BV budget, or prove a prime minor-arc theorem for precisely that restricted class.

\[
\boxed{\textbf{Stage B remains OPEN. Goldbach remains OPEN.}}
\]
