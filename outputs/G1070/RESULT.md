# G1070 RESULT — direct I30 defect-restriction calibration attack

Date: 2026-09-02  
Durable child: `goldbach-g1070-260901`  
Logical session: `s_f5ee6cb184db92ec96ab549f`

## Verdict

\[
\boxed{
\begin{array}{c}
\textbf{NEW EXACT PRE-POSITIVE DFI DEFECT}\to\textbf{RESIDUE }L^2\textbf{ LEMMA},\\[1mm]
\textbf{BUT }M_Q\mathcal D_Q^{\rm I30}\ll P^6/Q\textbf{ IS NOT PROVED}.\\[1mm]
\textbf{THE SHARP REMAINING OBJECT IS THE AMBIENT DEFECT ENERGY BEFORE q-HILBERT POSITIVITY.}
\end{array}}
\]

G1070 attacks exactly the calibration problem isolated by G949/G1007/G1008 and Route431. The attempted shortcut does **not** close it, but it yields a useful exact theorem and a sharper no-double-credit obstruction.

Let

\[
F=s_+c_+-s_-c_--d
\tag{0.1}
\]

be the coefficient-preserving DFI defect. Before inserting the delta symbol, write the opened I30 coefficient at fixed physical `(d,k)` as `H(a,b;d,k)`, with

\[
a=s_+c_+,
\qquad b=s_-c_-,
\]

and all inherited balanced-factor, gcd, far-frequency and physical masks retained. Group the opened packet by defect:

\[
\boxed{
\mathcal A_F(d,k)
:=
\sum_{a-b-d=F} H(a,b;d,k).
}
\tag{0.2}
\]

Then the physical one-count slice is exactly

\[
\boxed{\mathcal A_0(d,k)=\mathcal C_{d,k}}
\tag{0.3}
\]

with frozen hostile bound

\[
\sum_{d,k}|\mathcal A_0(d,k)|^2
\ll P^{6+o(1)}.
\tag{0.4}
\]

For one DFI modulus `q`, define the still-pre-positive defect/residue transform

\[
\boxed{
\mathcal T_{q,r}(d,k)
:=
\frac1q
\sum_F
\Delta_q(F)\mathcal A_F(d,k)e_q(rF).
}
\tag{0.5}
\]

The new exact lemma is

\[
\boxed{
\sum_{r\bmod q}^{*}
\sum_{d,k}|\mathcal T_{q,r}(d,k)|^2
\ll
q^{-2}P^{o(1)}
\sum_F\sum_{d,k}|\mathcal A_F(d,k)|^2
}
\tag{0.6}
\]

uniformly for `q\ll P^{1/2+o(1)}`. The proof is only residue-class Parseval, class occupancy and the primary DFI bound `|Delta_q(F)|\ll P^{-1/2}`; no spectral theorem and no target averaging are used.

However (0.6) does **not** prove the requested calibration. There are two independent reasons.

1. The right side is the **ambient defect square function**
   \[
   \boxed{
   \mathfrak D_{\rm def}
   :=
   \sum_F\sum_{d,k}|\mathcal A_F(d,k)|^2,
   }
   \tag{0.7}
   \]
   not the physical slice norm (0.4). Current frozen inputs give no restriction theorem comparing (0.7) to (0.4). Coefficient-blind counting permits only
   \[
   \boxed{
   \mathfrak D_{\rm def}\ll P^{7+o(1)}
   }
   \tag{0.8}
   \]
   because there are `P^{1+o(1)}` defect layers and each fixed layer has the same `P^{6+o(1)}` coefficient-blind scale.

2. The `r`-Fourier resource used in (0.6) is the **same live DFI residue resource** that becomes the normalized product-character transform `R_q(d;psi)` in G743/G748/G837. Once one has stripped that transform off and defined the positive G837 input mass `M_Q D_Q`, the `q^{-2}` in (0.6) cannot be credited again to `M_Q D_Q`. Doing so would be precisely the double spending forbidden by G949/G1008.

A classical Farey large sieve gives a useful optimistic benchmark. Baier's primary paper records

\[
\sum_{q\le Q}\sum_{(r,q)=1}
\left|\sum_{n\le L}a_ne(nr/q)\right|^2
\ll (L+Q^2)\sum_n|a_n|^2.
\tag{0.9}
\]

At the I30 critical scale `L\asymp P`, `Q^2\asymp P`. Even **granting** a source-legal smooth separation of the q-dependent DFI weight with only `P^{o(1)}` transform cost, the normalized `1/q` and `|Delta_q|\asymp P^{-1/2}` factors turn the strongest coefficient-blind joint `q/F/r` positive-energy benchmark into only

\[
\boxed{
Q^{-2+o(1)}\mathfrak D_{\rm def}.
}
\tag{0.10}
\]

With the current ambient bound (0.8), the top block gives

\[
Q^{-2}P^7
=P^{6+o(1)},
\qquad Q=P^{1/2+o(1)}.
\tag{0.11}
\]

Thus the full classical Farey geometry is **critical/neutral**: it can at best recover the hostile physical `P^6` scale from the opened `P^7` defect square, not improve it to

\[
P^6/Q=P^{11/2+o(1)}.
\tag{0.12}
\]

This is exactly the physical meaning of the G1008 obstruction, now expressed before q-Hilbert positivity.

At the top block, a sufficient new ambient restriction is

\[
\boxed{
\mathfrak D_{\rm def}^{\rm I30}
\ll Q\,P^{6+o(1)}
=P^{13/2+o(1)}.
}
\tag{0.13}
\]

Indeed, combining (0.13) with an ideal source-legal `Q^{-2}` joint Farey/defect transfer would give

\[
Q^{-2}\mathfrak D_{\rm def}^{\rm I30}
\ll P^6/Q.
\tag{0.14}
\]

Since the coefficient-blind ambient scale is `P\cdot P^6`, (0.13) means reducing the effective defect-energy thickness from `P` layers to only

\[
\boxed{Q=P^{1/2+o(1)}}
\tag{0.15}
\]

at the critical top block. This is the same square-root restriction demanded in G1008's `P/Q` effective-support language, because `P/Q=Q` when `Q^2=P`.

No frozen result or audited current theorem proves (0.13) for the actual I30 packet.

Therefore

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]

---

## 1. Certified starting point and chronology

Work at one fixed adversarial sufficiently large even target `N`; there is no target average.

Frozen G649 gives the physical shifted-level correlation

\[
\mathcal C_{d,k}
=
\sum_b
\Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b),
\tag{1.1}
\]

with both balanced arrays retained. Its hostile coefficient-blind energy scale is

\[
\boxed{
\mathcal E_{\rm phys}
:=\sum_{d,k}|\mathcal C_{d,k}|^2
\ll P^{6+o(1)}.
}
\tag{1.2}
\]

The sufficient final I30 target is

\[
P^{11/2-2\delta+o(1)}.
\tag{1.3}
\]

The exact balanced-factor shift equation is (0.1). The primary DFI formula used by G649 is

\[
\delta_{F=0}
=
\sum_{q\ll P^{1/2+o(1)}}\frac1q
\sum_{r\bmod q}^{*}e_q(rF)\Delta_q(F),
\tag{1.4}
\]

with

\[
\Delta_q^{(j)}(F)
\ll_j P^{-1/2}|F|^{-j}
\tag{1.5}
\]

on the relevant range.

The chronology constraint is essential:

- physical Möbius, `kappa`, orientation and root-number signs erased before the inherited I30 positive energy are unavailable;
- the common DFI `r` phase is still live before the product-character transform and may be used once;
- after it has become `R_q(d;psi)` and the G837 positive Hilbert input is formed, the same `r` Fourier saving may not be reused to calibrate that input mass.

G1070 obeys this chronology throughout.

---

## 2. Exact opened-defect grouping

The coefficient-preserving DFI split already treats the four balanced factors and the physical `d` as independent variables before `F=0` is imposed. Therefore define `H(a,b;d,k)` to be the exact coefficient multiplying `delta_{F=0}` at that stage, including the Kloosterman kernel and all inherited masks.

For each integer defect `F`, define (0.2). Then

\[
\sum_F1_{F=0}\mathcal A_F(d,k)=\mathcal A_0(d,k)=\mathcal C_{d,k}.
\tag{2.1}
\]

Inserting (1.4) and grouping by `F` gives exactly

\[
\mathcal C_{d,k}
=
\sum_q\sum_{r\bmod q}^{*}
\mathcal T_{q,r}(d,k),
\tag{2.2}
\]

before any later plus/minus Fourier separation or character/cusp positivity.

This is the correct point at which a genuine DFI-defect restriction theorem would have to act.

**Classification:** exact algebraic regrouping.

---

## 3. New proved lemma: one-q defect-to-residue restriction

Fix `(d,k,q)` and abbreviate

\[
b_F:=\Delta_q(F)\mathcal A_F(d,k).
\]

If the full residue set `r mod q` is used, finite Fourier orthogonality gives

\[
\begin{aligned}
\sum_{r\bmod q}|\mathcal T_{q,r}(d,k)|^2
&=
\frac1{q^2}
\sum_{F,G}b_F\overline{b_G}
\sum_{r\bmod q}e_q(r(F-G))\\
&=
\frac1q
\sum_{c\bmod q}
\left|
\sum_{F\equiv c\;(q)}b_F
\right|^2.
\end{aligned}
\tag{3.1}
\]

The primitive-residue sum is a subset, so the same upper bound applies to `sum_r^*`.

The relevant defect interval has length `P^{1+o(1)}`. Hence every residue class contains at most

\[
\ll P/q+1
\tag{3.2}
\]

allowed defect values. Cauchy inside each residue class and (1.5) with `j=0` give

\[
\begin{aligned}
\sum_{r\bmod q}^{*}|\mathcal T_{q,r}(d,k)|^2
&\le
\frac{P/q+1}{q}
\sum_F|\Delta_q(F)|^2|\mathcal A_F(d,k)|^2\\
&\ll
\frac{P/q+1}{qP}
\sum_F|\mathcal A_F(d,k)|^2\\
&\ll
q^{-2}P^{o(1)}
\sum_F|\mathcal A_F(d,k)|^2
\end{aligned}
\tag{3.3}
\]

for `q\ll P^{1/2+o(1)}`.

Summing over physical `(d,k)` proves (0.6).

No character theory, spectral theorem, target average, or cancellation hypothesis is used.

**Classification:** `proved_lemma`.

### What (3.3) does not say

Equation (3.3) is an operator estimate **before** the normalized `r` Fourier resource is converted into G837's product-character coefficient. It does not imply a new negative q-power for the already-defined G837 diagonal input mass. The `r` resource can be placed either in this direct defect-to-residue estimate or in the later exact `R_q(d;psi)` transform, but it cannot be counted twice.

---

## 4. Ambient defect energy and the P^7 wall

Define

\[
\mathfrak D_{\rm def}
=
\sum_{|F|\ll P}
\sum_{d,k}|\mathcal A_F(d,k)|^2.
\tag{4.1}
\]

For a **fixed** `F`, the relation

\[
a-b=d+F
\tag{4.2}
\]

still leaves only `P^{1+o(1)}` shifted-level choices for fixed `(d,k)`. The same coefficient-blind Cauchy/Weil count used for the hostile physical raw scale therefore gives uniformly

\[
\boxed{
\sum_{d,k}|\mathcal A_F(d,k)|^2
\ll P^{6+o(1)}.
}
\tag{4.3}
\]

This is only a coefficient-blind upper bound; no claim is made that every defect slice actually saturates it.

There are `P^{1+o(1)}` relevant defect values, so the currently certified ambient bound is merely

\[
\boxed{
\mathfrak D_{\rm def}\ll P^{7+o(1)}.
}
\tag{4.4}
\]

The physical theorem (1.2) controls only the coherent `F=0` slice. It does not give a reverse/restriction inequality from (1.2) to (4.1). Abstractly this is unavoidable: an ambient sequence may be large away from `F=0` while its `F=0` slice is small or zero. The actual I30 arithmetic could still be much more restrictive, but that would be a new theorem.

This is the precise pre-positive version of G1008's “opened defect dimension” obstruction.

---

## 5. Why standard q/F/r orthogonality is still critical

### 5.1 Single-q Parseval is not the missing physical calibration

Summing (0.6) over `q\asymp Q` as a diagonal q/r norm gives only

\[
\sum_{q\asymp Q}
\sum_{r}^{*}
\sum_{d,k}|\mathcal T_{q,r}(d,k)|^2
\ll
Q^{-1+o(1)}\mathfrak D_{\rm def},
\tag{5.1}
\]

because there are `Q^{1+o(1)}` moduli and each contributes `Q^{-2}`.

With (4.4), this diagonal pre-positive norm can therefore be as large as

\[
P^{7+o(1)}/Q.
\tag{5.2}
\]

At the top scale this is `P^{13/2+o(1)}`. It is not the desired calibrated G837 input and is not itself a final output bound; it is the honest diagonal mass before additional q/r recombination.

### 5.2 Optimistic full Farey large-sieve benchmark

The classical additive large sieve for reduced fractions says

\[
\sum_{q\le Q}\sum_{(r,q)=1}
\left|
\sum_{n\le L}a_ne(nr/q)
\right|^2
\ll (L+Q^2)\sum_n|a_n|^2.
\tag{5.3}
\]

For I30, `L\asymp P` and `Q^2\le P^{1+o(1)}`. If one **optimistically grants** that the smooth q-dependent DFI weight can be Fourier/Mellin separated with only `P^{o(1)}` total norm so that (5.3) applies without a new power loss, then the factors

\[
q^{-2}\asymp Q^{-2},
\qquad
|\Delta_q|^2\ll P^{-1}
\]

give the best coefficient-blind joint positive-energy scale

\[
\boxed{
Q^{-2+o(1)}\mathfrak D_{\rm def}.
}
\tag{5.4}
\]

Using (4.4) and `Q^2=P^{1+o(1)}` gives only

\[
P^{6+o(1)}.
\tag{5.5}
\]

So even the full Farey spacing resource, granted at its ideal classical scale, merely pays for the `P` defect layers that were introduced. There is no extra `Q^{-1}` below the physical raw baseline.

This is a deliberately optimistic no-go benchmark. G1070 does not claim that ABL Lemma `lem4` alone supplies all q-uniform transform seminorms needed to apply (5.3) literally to the exact repaired packet. Since even the optimistic attachment is neutral, resolving that technical attachment cannot by itself close the calibration target.

---

## 6. Relation to G837/G949/G1007/G1008

The results are consistent and must not be stacked as independent savings.

### G837

After repaired plus/minus character packets are multiplied, the same live DFI residue produces

\[
R_q(d;\psi)
=
\frac1q\sum_{r\bmod q}^{*}
\overline\psi(r)e_q(-rd).
\tag{6.1}
\]

G837 proves a q-coherent Bessel theorem relative to the diagonal Hilbert mass. That theorem already spends the normalized common-`r` Fourier resource.

### G949/G1007

They correctly reinterpret G837 as removal of a **blind q-Cauchy tax** relative to the same diagonal input mass, not as an automatic physical `P^6\mapsto P^6/Q` improvement.

### G1008

G1008 identifies the missing comparison as a physical one-count / defect restriction theorem. G1070 now gives a pre-positive formulation of exactly where such a theorem must enter: it must reduce the ambient defect energy (4.1), or else prove a direct coherent output theorem that never pays the full ambient defect square.

Therefore it would be illegal to argue

\[
\text{G1070 residue Parseval }q^{-2}
\times
\text{G837 }R_q\text{ Bessel}
\]

as two independent q gains. They are two uses of the same DFI residue Fourier resource at different representations of the packet.

**Classification:** exact chronology/no-double-credit consequence.

---

## 7. Sharp successor theorem

At the critical top block

\[
Q=P^{1/2+o(1)},
\tag{7.1}
\]

a sufficient new pre-positive theorem is

> **I30 ambient defect restriction theorem.** With the exact opened coefficient (0.2), all balanced arrays, physical masks, material `k`, source normalizations and one fixed adversarial target retained, prove
> \[
> \boxed{
> \mathfrak D_{\rm def}^{\rm I30}
> =
> \sum_F\sum_{d,k}|\mathcal A_F(d,k)|^2
> \ll
> QP^{6+o(1)}.
> }
> \tag{7.2}
> \]

Compared with the coefficient-blind `P^{7+o(1)}`, this is a genuine gain

\[
\boxed{P/Q=P^{1/2+o(1)}}.
\tag{7.3}
\]

Equivalently, the defect energy must behave as though only `Q=P^{1/2}` of the `P` ambient layers were active at full slice scale.

Then an ideal source-legal joint Farey/DFI transfer at scale (5.4) would give

\[
Q^{-2}\mathfrak D_{\rm def}^{\rm I30}
\ll P^6/Q.
\tag{7.4}
\]

A theorem proving the same physical output directly while keeping `F=0` coherent is equally sufficient and may be structurally more natural.

For the full I30 endpoint one still needs the separate transverse/common-k/orbital gain required by Route431/G1014; G1070 addresses only q-baseline calibration.

---

## 8. ABL-coprime versus repaired overlap cells

G717 supplies an important guardrail. On globally ABL-coprime residual cells, reopening the direct source normalization through the more expensive general-cusp character packet and paying a residual-conductor family mass is artificial. On overlap cells, the repaired character/cusp packet must remain coherent with common `q,r,d` until its local compensation is realized.

G1070's defect formulation is deliberately **before** that positive packet split. Therefore (7.2) is the correct common theorem target for both regimes: it asks for a restriction property of the physical opened defect family itself, not for an arbitrary post-character Hilbert vector.

This also explains why the one-active-q sharpness example in G837 does not refute (7.2): (7.2) is a special structural statement about the actual I30 defect image, not a theorem for arbitrary Hilbert vectors.

---

## 9. What is proved, what is only an optimistic benchmark, and what remains open

### Proved here

1. exact opened-defect grouping (0.2)--(0.5);
2. full-residue Parseval identity (3.1);
3. one-q defect-to-residue bound (0.6);
4. coefficient-blind fixed-F scale `P^{6+o(1)}` and ambient `P^{7+o(1)}` upper ledger;
5. exact no-double-credit relation between the new residue lemma and G837's product-character residue transform;
6. top-scale sufficient ambient restriction (7.2).

### Literature input / benchmark

The classical additive large sieve (5.3) is read from Stephan Baier's primary TeX. Its use in §5.2 is deliberately **optimistic**: G1070 grants a power-free smooth separation of the exact q-dependent DFI weight to show that even the best classical Farey scale is only neutral with the current `P^7` ambient defect norm.

### Not proved

- `M_Q D_Q^I30 << P^6/Q`;
- `D_def^I30 << Q P^6`;
- any fixed negative power below `P^6` from standard DFI/Farey geometry alone;
- the remaining common-k/transverse I30 theorem;
- Goldbach.

---

## 10. Primary-source status

### DFI delta symbol

Directly read:

`outputs/G616/sources/assing_blomer_li_2005.13915.tex`

SHA-256:

```text
d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be
```

The relevant statement is Assing--Blomer--Li Lemma `lem4`: `q\ll T^{1/2}`, coefficient `1/q`, primitive residue sum, and `Delta_q^{(j)}(n)\ll_jT^{-1/2}|n|^{-j}` on the relevant range. The local source notes a correction to a different earlier estimate elsewhere in the paper; it does not alter this delta lemma. The publication remains *Advances in Mathematics* 393 (2021), 108076.

### Classical additive large sieve

Directly read:

`literature/baier_sparse_large_sieve_0508417/sparse1.tex`

SHA-256:

```text
ba99bc4457271d44286d4455e83b4a3a770efd7039a6e0a7f0bec08379ccbfcb
```

Lines 51--59 of the primary TeX record the classical reduced-fraction inequality `(N+Q^2)Z`. The current arXiv record `math/0508417` was checked on 2026-09-02 and carries no withdrawal marker.

No other external theorem is used positively by G1070.

---

## 11. Finite diagnostics

`outputs/G1070/CHECKER.py` is dependency-free. It verifies:

1. exact full-residue Parseval for the transform in (3.1) on 52 finite random trials;
2. the residue-class occupancy/Cauchy inequality underlying (3.3);
3. the top exponent ledger
   \[
   P^7/Q=P^{13/2},\qquad
   P^7/Q^2=P^6,\qquad
   P^6/Q=P^{11/2};
   \]
4. the successor identity that an ideal `Q^{-2}` transfer needs effective defect thickness `<=Q` to reach `P^6/Q`;
5. reduced Farey spacing on 940 adjacent finite pairs.

Output:

```text
PASS exact full-r residue Parseval / occupancy diagnostics: 52 trials
PASS top exponent ledger: P^7/Q -> P^6.5; ideal no-q-tax P^7/Q^2 -> P^6; target P^5.5
PASS successor ledger: ideal Q^-2 transfer needs effective defect layers <= Q for a P^6/Q output
PASS Farey reduced-fraction spacing diagnostics: 940 adjacent pairs
G1070 CHECKER PASS
```

These checks are diagnostics only; Sections 2--7 contain the mathematical argument.

---

## 12. Provenance

Frozen/project inputs inspected directly:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
cab04b05e56b3c8a1aa0d02cdb847ac9495d58e4f3ecbeacd7a62b1eb552c75c  tasks/G1070.md
8a37fec8ee8bfca3bb4e0f25a1bca1e42b39ce65018c8218aed5ac0dfbaf936f  synthesis/PARENT_ROUTE_431_I30_wave37_joint_calibration_frontier.md
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
59e8e40138b90c1b9a774b758c19a41dafedbe6d0ca2fda1b02a86bc6b37fb34  outputs/G665/RESULT.md
7455f96ad4031eb6bc51883c4ece70b828a16895a93219a585969c245d489063  outputs/G717/RESULT.md
95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a  outputs/G743/RESULT.md
86d98e99cc8f8620eb24fc1501af0fcd9c21a8b9b408f8788747c6621ea2d35c  outputs/G748/RESULT.md
1a150aabd4804fffdc9ffd9afce9293651c549837efb04d79c263c23da75ba1c  outputs/G749/RESULT.md
ed5bbd9017c45e8f923481d44a94f1885e3f33bc3bc5cabf0d817ae6077607d1  outputs/G837/RESULT.md
52260c100685ea22b766cb418e9358292fe2281f64f958f83fd7b45e96d92040  outputs/G949/RESULT.md
0828c3b9b9dad5574d57668527c16849e94507e9b2aedc7266e203f2953524d9  outputs/G1007/RESULT.md
f271ae18cd0928ec260b183caea1485100677542ba6c7ea9cb8ff39501a66875  outputs/G1008/RESULT.md
5c32300450796858ce3d7a63f600dea305cb5f7db7109fbe9bc2068c2229d811  outputs/G1014/RESULT.md
```

Primary-source hashes are in §10.

No unfinished sibling result is used positively. No target averaging. No Lean/lake. No push. Writes are restricted to `outputs/G1070`.

---

## 13. Classification table

| Statement | G1070 status |
|---|---|
| fixed adversarial target / no target average | **preserved** |
| exact opened defect `F=s_+c_+-s_-c_--d` | **frozen + exact** |
| `A_0(d,k)=C_{d,k}` | **proved exact** |
| one-q full-r Parseval identity | **proved_lemma** |
| one-q defect-to-residue `q^-2` L2 bound | **proved_lemma** |
| physical `P^6` controls all ambient F layers | **NO** |
| coefficient-blind ambient defect upper scale | **`P^(7+o(1))`** |
| standard Farey `(P+Q^2)` geometry is subcritical at `Q^2=P` | **NO — critical/neutral** |
| optimistic full q/F/r positive-energy benchmark from `P^7` | **`P^6` at top, not `P^6/Q`** |
| new residue Parseval and G837 residue Bessel are independent savings | **NO / same DFI residue resource** |
| direct `M_Q D_Q^I30 << P^6/Q` | **OPEN** |
| sufficient top ambient restriction | **`D_def^I30 << Q P^6`** |
| effective top defect thickness required | **`<=Q=P^(1/2)` instead of `P`** |
| q-baseline calibration | **OPEN** |
| I30 | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## Bottom line

G1070 does not find the missing `Q^{-1}` calibration, but it identifies its exact pre-positive location.

Before q-Hilbert positivity, the DFI defect variable admits a clean residue-class `L^2` estimate. Yet that estimate is measured against the **ambient opened defect square function**, not the physical `F=0` energy. The ambient coefficient-blind scale is one full factor `P` larger. At the critical DFI scale `Q^2=P`, even the classical full Farey large sieve is exactly capable of paying for that extra defect dimension and no more.

So the repaired statement is:

\[
\boxed{
\textbf{standard DFI/Farey orthogonality can restore the physical }P^6\textbf{ scale, but cannot by itself create }P^6/Q.
}
\]

The next genuine theorem must show that the **actual I30 opened defect image is thinner than the ambient coefficient-blind family**—at the top block, by a square-root factor—or prove a direct physical restriction/relative-trace estimate that never enlarges the one-count to full ambient defect energy.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
