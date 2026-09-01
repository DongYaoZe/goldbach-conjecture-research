# G876 RESULT — cross-block/cross-modulus centered-Kloosterman operator after G844

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g876-260901`  
Logical session: `s_5092c0cdd0ffdf4b63945ba2`

## Verdict

\[
\boxed{\textbf{EXACT CROSS-MODULUS COMMON-SPACE COMPRESSION FOUND}}
\]

but

\[
\boxed{\textbf{PURE OPERATOR/SPECTRAL VECTORIZATION DOES NOT CREATE THE MISSING LOG.}}
\]

G876 starts from frozen G844's exact centered complete-Kloosterman transform and asks whether the full prime Fourier vectors and the physical cross-modulus Möbius sign can be kept in one theorem, avoiding the fixed-power loss caused by positive frequency-block restoration.

The answer is two-sided.

First, there is an exact way to avoid the artificial block-restoration loss altogether. For each active modulus `d`, pull the centered Kloosterman block back from additive-frequency space to the **same physical prime coordinate space** before any norm is taken. The full cross-modulus family then becomes one matrix

\[
\boxed{
\mathscr A_{N,j}(p_1,p_2)
=
\sum_{d\asymp Q}^{sf}
\mu(d)W_d
\left(
1_{d\mid N-jp_1p_2}-\frac1{\phi(d)}
\right),
}
\tag{876.1}
\]

on the physical `(p_1,p_2)` coordinates, with every legal G789/G791 descendant weight carried outside or inserted in `W_d`. No additive Fourier block is restored. No modulus is normed separately. The cross-`d` Möbius sign remains literally inside the same matrix entry.

This is the correct cross-block/cross-modulus operator object after G844.

Second, the exact compression proves a sharp structural limitation. If the moduli are instead kept as orthogonal Hilbert-space blocks, then multiplication of the `d`-block by `mu(d)` is only a unitary sign gauge. The normalized centered Kloosterman block has singular values `1` on `phi(d)-1` directions and `0` otherwise; therefore

\[
\boxed{
\left\|\bigoplus_d \mu(d)W_d\,d^{-1}K^\circ_{d,C_d}\right\|_{op}
=\max_d |W_d|.
}
\tag{876.2}
\]

The same invariance holds for every Schatten norm. Thus **no direct-sum operator theorem that treats the level spaces independently can exploit `mu(d)` at all**. The sign is removable by a block-diagonal unitary.

The only place where cross-modulus Möbius interference can become real is after the level spaces are identified through the common physical variables. But after that identification, the Kloosterman transform collapses exactly to (876.1), i.e. back to the centered fixed-target Möbius divisor covariance already isolated by G711/G791. Its Hilbert--Schmidt Gram is

\[
\boxed{
\|\mathscr A_{N,j}\|_{HS}^{2}
=
\sum_{p_1,p_2}
\left|
\sum_d \mu(d)W_d\Delta_d(N-jp_1p_2)
\right|^2,
}
\tag{876.3}
\]

where

\[
\Delta_d(M):=1_{d\mid M}-\frac1{\phi(d)}.
\]

Equivalently,

\[
\|\mathscr A_{N,j}\|_{HS}^{2}
=
\sum_{d,e}
\mu(d)\mu(e)W_d\overline{W_e}
\sum_{p_1,p_2}
\Delta_d(N-jp_1p_2)\Delta_e(N-jp_1p_2).
\tag{876.4}
\]

So a global Hilbert norm does not supply cancellation for free. It asks for a **second moment of the same signed divisor shell**. The Möbius phases remain inside that square, but bounding the square is already a new fixed-target arithmetic covariance theorem.

There is a useful deterministic overlap formula behind (876.4). For two unit moduli `d,e`, simultaneous uncentered incidences are exactly incidence modulo

\[
\ell=[d,e].
\]

For prime boxes `p_i\asymp P`, the number of possible integer products in one residue class modulo `ell` is

\[
\ll 1+\frac{P^2}{\ell},
\]

and each product has only `N^{o(1)}` ordered prime factorizations. Hence

\[
\boxed{
\#\{(p_1,p_2): d,e\mid N-jp_1p_2\}
\ll
\left(1+\frac{P^2}{[d,e]}\right)N^{o(1)}.
}
\tag{876.5}
\]

On the hard scale `d,e\asymp Q`, `P^2=QH`, this is

\[
\ll
\left(1+\frac{H(d,e)}Q\right)N^{o(1)}.
\tag{876.6}
\]

This proves genuine geometric near-orthogonality when `[d,e]` is large, but the literal `1` in (876.5) cannot be summed positively over all modulus pairs: doing so recreates a `Q^2` Gram cost. To beat the logarithmic wall one must exploit the signed/arithmetic structure of which overlap pairs actually occur, not merely their deterministic cardinality.

G876 also compares the exact common-space operator with the already frozen positive vector-large-sieve route. In multiplicative-character coordinates, (876.1) is just the same nonprincipal same-character covariance treated in G679/G711. Keeping `j,p_1,p_2` jointly gives the conductor-square identity

\[
JP^2=Q^2.
\]

The normalized two-prime coefficient has one genuine prime-density gain after the relevant square root,

\[
\|c_{p_1p_2}\|_2^2
\ll \frac{P^2}{(\log P)^2},
\]

but the full squarefree composite conductor family has no prime-modulus `1/log Q` sparsity. Frozen G711/G679 already certify the consequence: a positive global character/vector large sieve reaches the fixed-power critical scale, and the inherited macroscopic Route125 factor `\asymp L` consumes the available prime-density logarithm. It does **not** leave the extra `L^{-\delta}` needed for M2.

Therefore G876 improves the architectural picture but does not prove a new Goldbach-saving estimate:

1. G844's `d^{5/12}` positive Fourier-block restoration loss is **not fundamental**; the full blocks can be compressed exactly into one physical cross-modulus matrix before positivity.
2. The cross-modulus Möbius sign is **invisible to any orthogonal direct-sum operator norm**; it is a removable block sign.
3. Once moduli are coupled in the only source-faithful way, the resulting operator is exactly the old centered Möbius divisor covariance. Generic positive character/spectral vectorization is already known to be logarithmically critical.
4. A successful successor must therefore prove a non-positive estimate for (876.1)/(876.4), or an equivalent relative-trace theorem whose off-diagonal level correlations are controlled before the cross-level sign is squared away.

No unrestricted `L^{-\delta}` estimate is proved here.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence chronology and dependency gate

Task G876 explicitly records that G824 and G830 were unfinished at dispatch time.

At G876's dependency gate on 2026-09-01:

- G824 had become read-only and hash-valid with SHA-256
  `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`;
- G830 was still writable/non-hash-valid and therefore remained provisional/non-evidence.

G824 was read only as a frozen comparison concerning the joint `h,p_1,p_2` Bettin--Chandee route. No G824 theorem is needed for the proofs in G876. G830 was not used positively.

The controlling frozen evidence actually used is:

```text
1cdc60f71bf29d5738e612eb835fc4e650d6fc8597fd3c936c143f633eec4f94  G844 RESULT
28299184bf3433bd08ef1ca9f6caacf7791670a7adff25ee997928a14a0b1d76  G711 RESULT
db61c69482a754fbf5b57434be75a56b50973a11f6d571d60d8ab848e7ef20d3  G679 RESULT
f4efb7787116f53e3b554da7ce8398e488db8e23c85025280867d1cb649e982a  G821 RESULT
b0d6fe8a3d7028510e50b5d7b4147b1ea2d889d74777ba45e14bcc0328d6dba9  G828 RESULT
```

G821/G828 are used only to compare coordinates and the maintained critical logarithmic scale. The exact G876 lemmas below require only G844's algebra plus elementary finite Fourier/linear algebra.

No new external theorem is used positively in G876. Literature-dependent large-sieve statements enter only through already frozen/hash-valid G679/G711 evidence.

---

## 2. G844 block as a normalized partial unitary

For a modulus `d`, write

\[
U_d=(\mathbb Z/d\mathbb Z)^\times,
\qquad \varphi=\phi(d),
\]

and fix a unit `C`. Define the centered multiplicative-incidence matrix on `U_d` by

\[
A_{d,C}(x,y)
:=1_{xy\equiv C\ (d)}-\frac1\varphi.
\tag{876.7}
\]

Let `P_C` be the permutation

\[
(P_Cf)(x)=f(C\bar x),
\]

and let `\Pi_0` be orthogonal projection onto constants. Then

\[
\boxed{A_{d,C}=P_C-\Pi_0=P_C(I-\Pi_0).}
\tag{876.8}
\]

Since `P_C` is unitary and fixes constants, `P_C` commutes with `Pi_0`. Therefore

\[
A_{d,C}^*A_{d,C}=I-\Pi_0.
\tag{876.9}
\]

Hence the singular spectrum of `A_{d,C}` is exactly

- `1`, multiplicity `phi(d)-1`;
- `0`, multiplicity `1`.

G844's additive Fourier isometries conjugate this operator to

\[
\frac1d K^\circ_{d,C}.
\]

Thus G844's flat singular spectrum `d` for `K^circ` is the Fourier image of the much simpler statement (876.9).

**Classification:** `proved_lemma`, exact finite linear algebra.

---

## 3. Cross-modulus Möbius is a direct-sum gauge sign

Let `\mathcal D` be any squarefree modulus family and let `W_d` be arbitrary scalar shell weights. Form the orthogonal direct sum

\[
\mathcal K_{\rm dir}
:=\bigoplus_{d\in\mathcal D}
\mu(d)W_d\,d^{-1}K^\circ_{d,C_d}.
\tag{876.10}
\]

Let

\[
D_\mu:=\bigoplus_{d\in\mathcal D}\mu(d)I_d.
\]

Because every squarefree `mu(d)` has modulus one,

\[
D_\mu
\]

is unitary, and

\[
\mathcal K_{\rm dir}
=D_\mu
\left(
\bigoplus_d W_d d^{-1}K^\circ_{d,C_d}
\right).
\tag{876.11}
\]

Therefore the Möbius signs change **no singular value whatsoever**. In particular

\[
\|\mathcal K_{\rm dir}\|_{op}=\max_d |W_d|.
\]

For every `1<=p<=infinity`, the Schatten-`p` norm is also unchanged by inserting `mu(d)`.

This formalizes G711's older warning in the exact G844 coordinate: if the moduli are still orthogonal direct-sum components when the norm is taken, `mu(d)` has not generated arithmetic cancellation. It has only changed the phase convention of each block.

**Classification:** new exact `proved_lemma` / direct-sum no-go.

---

## 4. Why this differs from G844's positive block-restoration no-go

G844 partitions the **frequency coordinates inside one modulus** into short blocks, applies a fixed-modulus Blomer--Pascadi estimate, and restores those blocks positively. That incurs the fixed-power `>=d^{5/12}` deficit.

Equation (876.10) does not partition the frequency vector at all. The whole centered matrix block is retained, so the artificial `d^{5/12}` restoration cost disappears.

However the normalized block operator has norm exactly one. Thus the whole-block direct-sum estimate has no internal spectral reserve either. For fixed physical `j`, Parseval gives schematically

\[
\left|
\sum_{d\asymp Q}
\mu(d)d^{-2}
\langle U_d,K^\circ_{d,C_d}V_d\rangle
\right|
\le
\left(\sum_d\frac{\|U_d\|_2^2}{d}\right)^{1/2}
\left(\sum_d\frac{\|V_d\|_2^2}{d}\right)^{1/2}.
\tag{876.12}
\]

For the same physical prime vectors repeated through `d`, additive Parseval makes each quotient `||U_d||^2/d` the physical prime `l2` norm. Consequently the direct-sum whole-block bound still pays the number of moduli at positive square-root level. It avoids G844's **extra** short-block loss, but does not create the needed M2 saving.

The route therefore has to identify the same physical coordinates across distinct moduli before norming.

---

## 5. Exact common-physical-space pullback

Let `\mathcal P_1,\mathcal P_2` be the two physical prime coordinate sets. For every hard modulus `d`, define the reduction maps

\[
R_{i,d}:\ell^2(\mathcal P_i)\to\ell^2(U_d)
\]

by collecting the coefficient of each prime into its residue class modulo `d`, with illegal nonunit primes set to zero. On the hard M2 scale `P<d`, the dyadic prime interval has diameter `<d`, so this reduction is actually injective on one standard prime box; injectivity is not needed for the exact formula.

Fix `j` and put

\[
C_d\equiv N\bar j\pmod d
\]

on the inherited unit face. Define one cross-modulus physical operator

\[
\boxed{
\mathscr A_{N,j}
:=
\sum_{d\in\mathcal D}
\mu(d)W_d\,
R_{1,d}^*A_{d,C_d}R_{2,d}.
}
\tag{876.13}
\]

Its `(p_1,p_2)` entry is

\[
\begin{aligned}
\mathscr A_{N,j}(p_1,p_2)
&=
\sum_d\mu(d)W_d
\left(
1_{p_1p_2\equiv N\bar j\ (d)}-\frac1{\phi(d)}
\right)\\
&=
\boxed{
\sum_d\mu(d)W_d
\left(
1_{d\mid N-jp_1p_2}-\frac1{\phi(d)}
\right).
}
\end{aligned}
\tag{876.14}
\]

This proves (876.1).

Every additive Fourier variable has disappeared only because the **entire** G844 Fourier vector was contracted first. There is no block restoration and no moduluswise absolute value.

The physical `mu(d)` is now a genuine sum inside each matrix entry; it cannot be removed by a block gauge because all moduli have been pulled into the same physical coordinates.

**Classification:** new exact `proved_lemma` / canonical cross-modulus compression.

---

## 6. Descendant compatibility

On a repaired G789/G791 state, the active modulus and target are modified by exact descendant factors, but the same construction applies statewise.

Schematically one has

\[
D\mid N_A-vg\ell p_1p_2,
\]

or, after the relevant corrected cross-conductor slicing, a modulus shell with external coefficient

\[
C(A,t,c,v,g,w,\ldots)\,\mu(d).
\]

Fix every legal descendant coordinate except the active modulus and the two primes. Replace

\[
N\mapsto N_A,
\qquad
j\mapsto vg\ell,
\]

and insert the exact external scalar into `W_d`. Formula (876.14) remains literal.

No Ramanujan-mask sign, physical Möbius sign, `kappa` sign or root-number phase is duplicated. The G844 Fourier transform is used once and then exactly inverted to the common physical matrix.

**Classification:** exact statewise attachment; no new analytic estimate.

---

## 7. Exact cross-level Gram and why global Cauchy is not a free gain

Taking the Hilbert--Schmidt norm of the common physical operator gives

\[
\begin{aligned}
\|\mathscr A_{N,j}\|_{HS}^2
&=
\sum_{p_1,p_2}
|\mathscr A_{N,j}(p_1,p_2)|^2\\
&=
\sum_{p_1,p_2}
\left|
\sum_d\mu(d)W_d\Delta_d(N-jp_1p_2)
\right|^2,
\end{aligned}
\tag{876.15}
\]

which is (876.3). Expanding the square gives (876.4).

This identity is important for sign chronology.

- The `mu(d)` signs do survive inside the cross-level Gram **until the square is expanded**.
- But the final norm is positive. Any estimate of it must control the arithmetic covariance of the truncated Möbius divisor sums.
- A generic Hilbert-space basis change cannot reduce this quantity, because (876.15) is already basis-free.

Thus a proposal of the form “take one Cauchy over all levels instead of one Cauchy per level” is not by itself the missing theorem. It merely changes the required input from a linear signed covariance to its positive second moment.

This is the exact G844 analogue of G711's statement that a positive vector large sieve spends the cross-conductor interference.

**Classification:** new exact Gram identity / no-free-lunch lemma.

---

## 8. Deterministic overlap geometry across two moduli

The off-diagonal Gram kernel has a useful exact arithmetic description.

Let `d,e` be legal unit moduli and let

\[
\ell=[d,e].
\]

Then

\[
d\mid N-jp_1p_2,
\qquad
e\mid N-jp_1p_2
\]

if and only if

\[
\ell\mid N-jp_1p_2.
\tag{876.16}
\]

Since `(j,ell)=1`, this is one product residue class

\[
p_1p_2\equiv N\bar j\pmod\ell.
\tag{876.17}
\]

Suppose both prime boxes lie in fixed dyadic intervals of scale `P`. The integer product `p_1p_2` ranges over an interval of length `O(P^2)`. Hence (876.17) permits at most

\[
O\left(1+\frac{P^2}{\ell}\right)
\]

possible integer product values. For each fixed nonzero product, unique factorization gives at most a divisor-bounded number `N^{o(1)}` of ordered legal prime-pair representations. Therefore (876.5) holds.

For `d,e\asymp Q`,

\[
[d,e]=\frac{de}{(d,e)}\asymp\frac{Q^2}{(d,e)},
\]

and `P^2=QH`, giving (876.6).

The estimate shows real pairwise geometric decorrelation when `(d,e)` is small. But its first term is `1`, not `Q^{-c}` or `L^{-c}`. Summing it absolutely over `Q^2` level pairs is therefore too expensive. A successful cross-level theorem must use cancellation or arithmetic sparsity in the actual signed overlap graph.

**Classification:** new deterministic `proved_lemma`; finite checker confirms the product-value count.

---

## 9. Multiplicative-character diagonalization returns to G679/G711

The matrix `A_{d,C}` has an equally exact multiplicative-character expansion. On the unit face,

\[
1_{xy=C}-\frac1{\phi(d)}
=
\frac1{\phi(d)}
\sum_{\chi\bmod d\atop\chi\ne\chi_0}
\chi(xy\bar C).
\tag{876.18}
\]

Thus the common physical matrix (876.13) is the additive-Kloosterman representation of the same-character covariance already present in the older M2 character route.

For the actual hard packet the material common-frequency variable has length

\[
J=Q/H
\]

and the two prime product has length

\[
P^2=QH,
\]

so

\[
\boxed{JP^2=Q^2.}
\tag{876.19}
\]

If one keeps `j,p_1,p_2` jointly and applies a **positive** global character/vector large sieve over the full squarefree composite conductor family, the conductor term and the physical sequence length are both at this critical square scale.

Frozen G679/G711 already audit the logarithmic ledger of that architecture:

- the normalized two-prime coefficient has
  \[
  \sum_u|c_u|^2\ll P^2/(\log P)^2;
  \]
- after the relevant square root this gives one true `1/log P` prime-density factor;
- the full squarefree composite conductor family is not `Q/log Q` sparse, so there is no generic second `1/log Q` from the modulus count;
- the macroscopic Route125 physical coefficient contributes a positive factor `\asymp L`.

Consequently a positive vector-large-sieve treatment is fixed-power sound but logarithmically critical. The one available prime-density logarithm is spent by the physical Route125 logarithm. This is exactly the conclusion frozen in G711.

Therefore changing from multiplicative characters to the exact G844 Kloosterman matrix does not evade the G711 wall. The two are unitary coordinates of the same centered operator.

**Classification:** exact equivalence plus frozen logarithmic benchmark; no new literature theorem imported.

---

## 10. Relation to G821/G828

G821 proves independently that keeping the material variable `h` jointly with both primes pays the whole fixed power `H` and lands at the critical scale. G828 gives a level-`d` Kuznetsov coordinate and reduces the remaining issue to centered semiprime variance or a signed cross-level substitute.

G876 is compatible with both.

- Equation (876.13) is the post-`h`-Poisson/common-frequency version of “do not restore levels positively.”
- Equation (876.15) explains exactly what a cross-level spectral Cauchy would have to bound: a second moment of the signed centered divisor shell.
- The G828 fixed-level variance is one positive diagonalization of this structure. A cross-level theorem could be weaker per level, but it must control the genuine off-diagonal `d,e` covariance rather than replacing it by the direct-sum norm.

Thus the three maintained coordinates agree:

\[
\boxed{
\text{centered divisor covariance}
\longleftrightarrow
\text{centered Kloosterman common-space operator}
\longleftrightarrow
\text{same-character / level spectral covariance}.
}
\tag{876.20}
\]

No coordinate alone creates a logarithm.

---

## 11. What would now suffice

A sufficient G876-successor theorem can be stated directly on the common-space matrix.

For some fixed `delta>0`, uniformly for fixed adversarial even `N`, all legal M2 descendant cells, and the corrected hard active/cross-conductor family, prove before any separate level norm that

\[
\boxed{
\left|
\sum_{j\asymp J}
\sum_{p_1,p_2\asymp P}
A_{j,p_1,p_2}
\sum_{d\asymp Q}^{sf}
\mu(d)W_{d,j}
\left(
1_{d\mid N-jp_1p_2}-\frac1{\phi(d)}
\right)
\right|
\ll
Q^2L^{-2-\delta},
}
\tag{876.21}
\]

with the exact physical normalization/restoration ledger attached as in G711.

Equivalent formulations are:

1. an operator estimate for the common physical matrix (876.13) on the actual prime/common-frequency coefficient class;
2. an off-diagonal cross-level Gram estimate improving (876.15) by a fixed logarithm after the diagonal/principal pieces are separated;
3. a relative-trace/Kuznetsov theorem in which the level spaces are coupled by the common physical variables **before** spectral Cauchy;
4. a same-character cross-conductor covariance estimate retaining the physical `mu(d)` linearly until the final saving is obtained.

What is insufficient:

- any direct-sum Schatten/operator norm on independent modulus spaces;
- another per-modulus fixed-block Kloosterman theorem followed by positive restoration;
- a global Cauchy that merely replaces (876.21) by the positive square (876.15) without a new arithmetic estimate;
- generic positive vector large sieve at conductor-square geometry;
- using `mu(d)` after a norm has already converted the level family to absolute squares.

---

## 12. Diagnostic checker

`outputs/G876/CHECKER.py` verifies diagnostically:

```text
PASS centered Fourier/Kloosterman reconstruction cases=22 maxerr<5e-15
PASS common-space pullback + exact cross-modulus Gram identity
PASS block-sign gauge: centered block norms invariant under squarefree mu(d)
PASS lcm-overlap product-value bound
ALL G876 EXACT DIAGNOSTICS PASS
```

The computation is finite diagnostic evidence only. The exact identities are proved above.

---

## 13. Claim ledger

| Claim | G876 status |
|---|---|
| G844 exact centered Kloosterman transform | **frozen input** |
| normalized centered block is partial unitary | **PROVED** |
| direct-sum `mu(d)` changes operator/Schatten norms | **NO; exact unitary gauge** |
| whole-block treatment avoids G844 short-block restoration loss | **YES algebraically** |
| whole-block direct-sum norm itself gives missing M2 log | **NO** |
| exact common physical cross-modulus operator (876.13) | **NEW PROVED LEMMA** |
| its entries equal centered Möbius divisor covariance | **NEW PROVED LEMMA** |
| cross-level Hilbert--Schmidt Gram identity (876.15) | **NEW PROVED LEMMA** |
| pairwise modulus overlap controlled by `1+P^2/[d,e]` times divisor multiplicity | **NEW PROVED LEMMA** |
| pairwise overlap bound sums positively with a fixed-log gain | **NO; constant term is too costly** |
| generic positive vector large sieve gains extra log on full composite family | **NO / frozen G711 criticality** |
| G824 usable at dependency gate | **YES, frozen then; comparison only** |
| G830 usable as evidence | **NO, still unfinished/nonfrozen** |
| unrestricted cross-block/cross-modulus `L^-delta` theorem | **OPEN** |
| M2 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 14. Parent-facing bottom line

G876 resolves a structural ambiguity left by G844.

The `d^{5/12}` Fourier-block restoration loss is not an unavoidable property of the physical problem. One can contract the **entire** centered Kloosterman block for every modulus and pull all levels back to the same physical prime coordinates before any norm. The exact result is the single cross-level matrix

\[
\mathscr A_{N,j}(p_1,p_2)
=
\sum_d\mu(d)W_d
\left(1_{d\mid N-jp_1p_2}-1/\phi(d)\right).
\]

So the correct cross-block object exists.

But this also proves why a generic operator trick cannot finish the problem. While levels remain orthogonal, `mu(d)` is merely a removable unitary block sign and supplies zero operator-norm cancellation. After the levels are coupled through common physical variables, the operator is exactly the already-known centered Möbius divisor covariance. Its Hilbert--Schmidt norm is the positive second moment of that same signed shell, and the audited positive character/vector large sieve is exactly logarithmically critical after the physical Route125 log is restored.

The live theorem is therefore sharper than “improve Blomer--Pascadi”:

> **control the off-diagonal cross-level covariance of the common physical centered operator before a positive level norm, gaining one fixed negative logarithm beyond the conductor-square vector-large-sieve boundary.**

No such theorem is proved in G876.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
