# G1071 RESULT — joint physical I30 restriction-relative-trace theorem

Date: 2026-09-02
Task: `tasks/G1071.md`
Logical session: `s_044f9e5401aacbf03035b342`
Target: one fixed adversarial sufficiently large even integer `N`; no target averaging.
Goldbach status: **OPEN**.

## Executive verdict

\[
\boxed{
\begin{array}{c}
\textbf{THE REQUESTED JOINT I30 POWER-SAVING THEOREM IS NOT PROVED.}\\[1mm]
\textbf{G1071 DOES, HOWEVER, SHARPEN ITS NECESSARY INTERFACE IN TWO DIRECTIONS:}\\
\textbf{(i) THE PHYSICAL }F=0\textbf{ DFI IDENTITY FORCES NON-NEGLIGIBLE MASS AT THE TOP }q\textbf{ SCALE,}\\
\textbf{SO MERELY KEEPING }F=0\textbf{ COHERENT CANNOT ITSELF CREATE }Q^{-1};\\
\textbf{(ii) THE SMOOTH MOVING }h\textbf{-WEIGHT CAN BE REDUCED TO }P^{\varepsilon}\textbf{ FIXED BASIS TESTS,}\\
\textbf{SO THE REMAINING UNKNOWN IS A PURELY ARITHMETIC ACTUAL-IMAGE }q\textbf{/CONDUCTOR/ORBIT RESTRICTION.}
\end{array}}
\]

The strongest honest classification is therefore:

- **new exact obstruction:** the DFI reproducing identity is top-`q` supported at power scale;
- **new exact reduction:** the G950/G1013 moving smooth `h` family costs only `P^\varepsilon` fixed basis tests;
- **retained exact obstruction:** arbitrary-vector q-Hilbert estimates admit atomic saturation and therefore cannot yield the missing physical `Q^{-1}`;
- **minimal live theorem:** an actual-I30-image restricted relative-trace norm bound, before defect/cusp/conductor positivity, with total saving strictly stronger than `P^{-1/2-2\delta}`;
- **I30 remains OPEN; binary Goldbach remains OPEN.**

This is a theorem-interface result, not an impossibility theorem for the arithmetic I30 packet.

---

## 1. Certified starting ledger

The repaired hostile physical top-cell energy is

\[
\boxed{\mathcal E_{\rm phys}\ll P^{6+o(1)}}
\tag{1.1}
\]

and the sufficient I30 target is

\[
\boxed{\mathcal E_{\rm target}\ll P^{11/2-2\delta+o(1)}}.
\tag{1.2}
\]

Thus the missing relative saving from the physical baseline is

\[
\boxed{P^{-1/2-2\delta+o(1)}}.
\tag{1.3}
\]

At the repaired top DFI scale,

\[
Q=P^{1/2+o(1)},\qquad C=P^{2+o(1)},\qquad H=P^{1+o(1)}.
\tag{1.4}
\]

Frozen G949/G1008/G1069 establish the exact q-Hilbert normalization. With

\[
R_q(d;\psi)=\frac1q\sum_{r\bmod q}^{*}\overline{\psi(r)}e_q(-rd),
\tag{1.5}
\]

one has

\[
\sum_{d\bmod q}|R_q(d;\psi)|^2=\frac{\varphi(q)}q,
\tag{1.6}
\]

hence

\[
\sum_{Q\le q<2Q}\frac{\varphi(q)}{q^2}
=\frac{\log 2}{\zeta(2)}+o(1).
\tag{1.7}
\]

Consequently the complete coherent q-frame is constant-scale in positive energy. G837 removes a blind positive factor `Q`; it does not automatically map `P^6` to `P^6/Q`.

The exact canonical q-dependent diagonal theorem that would earn the physical q calibration is

\[
\mathcal H_Q\ll P^{6+o(1)}Q^{-1}.
\tag{1.8}
\]

G1014 then shows that separate fixed-`d` transverse estimates are dimensionally critical, so independently multiplying nominal q and transverse savings is not licensed. A new estimate must see their actual covariance in one pre-positive quadratic form.

---

## 2. New exact lemma: the physical DFI reproducing identity lives at top q

The primary DFI formula used in the repaired I30 route is, with `T\asymp P`,

\[
\delta_{n=0}
=
\sum_{q\ll P^{1/2}}
\frac1q\sum_{r\bmod q}^{*}e_q(rn)\Delta_q(n),
\tag{2.1}
\]

with

\[
|\Delta_q(n)|\ll P^{-1/2}
\qquad (|n|\ll P)
\tag{2.2}
\]

from the `j=0` case of the printed derivative bound.

On the exact physical hypersurface `F=0`, substitute `n=0`. The additive phase is then 1, so

\[
\boxed{
1=
\sum_{q\ll P^{1/2}}
\frac{\varphi(q)}q\Delta_q(0).
}
\tag{2.3}
\]

Let

\[
L=\log P,
\qquad
Q_0=P^{1/2}L^{-B}
\tag{2.4}
\]

for any fixed `B>0`. Since `\varphi(q)/q\le1`, (2.2) gives

\[
\begin{aligned}
\left|
\sum_{q\le Q_0}
\frac{\varphi(q)}q\Delta_q(0)
\right|
&\ll
P^{-1/2}\sum_{q\le Q_0}1\\
&\ll L^{-B}.
\end{aligned}
\tag{2.5}
\]

Therefore

\[
\boxed{
\sum_{P^{1/2}L^{-B}<q\ll P^{1/2}}
\frac{\varphi(q)}q\Delta_q(0)
=1+O(L^{-B}).
}
\tag{2.6}
\]

This is an exact structural statement about the physical slice, not a heuristic density argument.

### 2.1 Dyadic consequence

The interval

\[
P^{1/2}L^{-B}<q\ll P^{1/2}
\tag{2.7}
\]

contains only `O_B(log L)` ordinary dyadic blocks. Write their signed contributions as `S_j`. From (2.6),

\[
\sum_j S_j=1+O(L^{-B}).
\tag{2.8}
\]

Hence

\[
\sum_j|S_j|\ge1-O(L^{-B}),
\tag{2.9}
\]

so at least one block `q\asymp Q`, with

\[
Q=P^{1/2}L^{-O(1)}=P^{1/2+o(1)},
\tag{2.10}
\]

satisfies

\[
\boxed{|S_j|\gg_B(\log L)^{-1}.}
\tag{2.11}
\]

Thus the delta-symbol itself does **not** represent the physical one-count by a power-sparse collection of small-q channels. At least one top-q block is only sublogarithmically small even before any I30 payload is attached.

### 2.2 What this proves — and what it does not

It proves:

> retaining the exact `F=0` one-count through the DFI identity does not, by itself, supply a physical `Q^{-1}` factor. The top DFI family is needed to reproduce the identity at power scale.

It does **not** prove:

- a lower bound for the actual I30 quadratic energy;
- that a special arithmetic I30 payload cannot cancel across top q;
- that a joint restriction theorem is impossible.

The signed scalar identity (2.3) must not be promoted to a positive-energy lower bound. Its role is a chronology/normalization guardrail: a proposed `Q^{-1}` gain must come from arithmetic correlation of the payload with q/conductor/orbit data, not from pretending that the physical slice has only `1/Q` of the DFI representation mass.

This sharpens G1008. G1008 proved that opening `F=0` into `P` positive defect layers consumes the pointwise square `P^{-1}` of the DFI weight. G1071 now shows that even if one never opens those defect layers, the exact scalar DFI resolution is itself concentrated at the top `q=P^{1/2+o(1)}` scale and therefore contains no automatic top-q scarcity.

**Classification:** new exact lemma from the primary DFI identity and its printed `j=0` bound.

---

## 3. New exact reduction: the smooth moving h-profile is only P^epsilon-dimensional

G950, hostilely audited and corrected by frozen G1013, proves the following packet-level statement.

After:

1. auxiliary smooth DFI separation is recombined to the physical material weight;
2. certified sparse `k` exceptions are paid as separate errors;
3. the complete repaired cusp packet is kept coherent so that cusp-dependent arithmetic root selectors remain inside the discriminant kernel;

then, for every fixed `\varepsilon,A>0`, all physical repaired smooth `h`-profiles satisfy

\[
b_z=b_z^{\parallel}+b_z^{\perp},
\tag{3.1}
\]

where

\[
\boxed{
b_z^{\parallel}\in V_{\varepsilon,A},
\qquad
\dim V_{\varepsilon,A}=R\ll P^\varepsilon,
\qquad
\|b_z^{\perp}\|_2\ll P^{-A}.
}
\tag{3.2}
\]

Choose an orthonormal basis

\[
e_1,\ldots,e_R
\tag{3.3}
\]

of `V_{\varepsilon,A}` and write

\[
b_z^{\parallel}=\sum_{j=1}^R c_{z,j}e_j,
\qquad
\sum_j|c_{z,j}|^2=\|b_z^{\parallel}\|_2^2.
\tag{3.4}
\]

Let `K_{q,z}(h)` denote the **entire coherent arithmetic h-kernel** after the repaired cusp packet has been recombined; it includes the quadratic discriminant/conductor data and is not assumed smooth. For fixed `z`, the h-dependent scalar entering the joint trace is

\[
\langle b_z^{\parallel},K_{q,z}\rangle
=
\sum_{j=1}^R c_{z,j}\langle e_j,K_{q,z}\rangle.
\tag{3.5}
\]

Consequently every candidate joint quadratic form may be reduced to the `R` fixed tests `e_j`. Pointwise Cauchy in the basis index gives at worst an `R\ll P^\varepsilon` loss after the basis tests are summed. The `b_z^{\perp}` remainder is power-small once `A` is chosen beyond the fixed restoration budget.

Therefore:

\[
\boxed{
\text{the unknown G1071 theorem need not solve an arbitrary moving Archimedean-weight problem.}
}
\tag{3.6}
\]

It is enough, at arbitrary `P^\varepsilon` cost, to prove the arithmetic restriction theorem for finitely many fixed smooth basis tests.

### 3.1 Important scope restriction

This does **not** permit individual cusp numerators, character labels, or arithmetic root masks to be absorbed into `b_z`. G1013 proved that such labels can create genuine arithmetic `h` dependence. They must remain coherent inside `K_{q,z}` until the discriminant/conductor trace is formed.

Thus the valid scalarization is

\[
\boxed{
\text{smooth Archimedean }h\text{-profile} \longrightarrow P^\varepsilon\text{ fixed basis tests},
\qquad
\text{arithmetic cusp/discriminant kernel remains intact}.
}
\tag{3.7}
\]

**Classification:** exact finite-dimensional Hilbert-space consequence of frozen G1013/G950.

---

## 4. Retained exact no-go: coefficient-uniform q estimates cannot earn the physical Q^{-1}

The actual-image qualifier cannot be dropped.

For the principal product character,

\[
R_q(d;1)=\frac{c_q(d)}q.
\tag{4.1}
\]

If `d` is a nonzero multiple of `q`, then

\[
R_q(d;1)=\frac{\varphi(q)}q=q^{o(1)},
\tag{4.2}
\]

which is constant at power scale. The physical `d` range has length `P^{1+o(1)}` while `q\le P^{1/2+o(1)}`, so such nonzero d-values are available abstractly.

Therefore an arbitrary-vector theorem of the form

\[
\sum_{d,k}
\left|
\sum_{q\asymp Q}R_q(d;\psi_q)X_q(d,k)
\right|^2
\stackrel{?}{\ll}
Q^{-1+o(1)}
\sum_{q,d,k}|X_q(d,k)|^2
\tag{4.3}
\]

is false: activate one admissible principal q-channel and one such d. This is the G949/G1069 atomic saturation model.

The conclusion is exact:

\[
\boxed{
\text{any successful }Q^{-1}\text{ theorem must restrict to the actual arithmetic image of the I30 physical coefficient map.}
}
\tag{4.4}
\]

This is not a claim that the physical I30 image contains the extremizer. It is a theorem-interface obstruction: coefficient-blind q-Hilbert technology is already sharp.

---

## 5. The reduced joint operator after G1071

Let `\mathscr H_{\rm phys}` denote the physical pre-positive I30 coefficient space on one hostile-certified top cell, normalized so that its inherited energy obeys (1.1).

Let

\[
\Pi_{\rm I30}:\mathscr H_{\rm phys}\to\mathscr H_{\rm joint}
\tag{5.1}
\]

be the **actual** coefficient map which retains simultaneously:

- the exact one-count `F=0`;
- the coherent top DFI modulus `q\asymp Q` and common unit residue until its legal transform;
- both repaired balanced arrays;
- common material frequency/base `k`;
- coherent character/cusp packet;
- moving quadratic conductor/discriminant/orbital data;
- all physical localizers and source normalizations exactly once.

Let

\[
\mathcal R
\tag{5.2}
\]

be the joint relative-trace/restriction operator after the legal common-r and coherent cusp recombinations, but **before** an ambient positive defect/conductor split destroys the physical covariance.

G1071's reductions imply that the true missing estimate is a restricted norm

\[
\|\mathcal R\Pi_{\rm I30}v\|_2^2
\ll
\text{(power saving)}\,\|v\|_{\rm phys}^2,
\tag{5.3}
\]

not a uniform norm bound for `\mathcal R` on all of `\mathscr H_{\rm joint}`.

The smooth h-coordinate of (5.3) may be replaced by the `P^\varepsilon` fixed basis tests from Section 3; the hard content is therefore the arithmetic image geometry of the q/conductor/discriminant coordinates.

---

## 6. Weakest sufficient successor theorem

The task requests one pre-positive theorem that simultaneously earns the q calibration and the residual moving-conductor/orbital power. The cleanest statement does **not** artificially factor those two gains.

### G1071 minimal actual-image restriction theorem

There exists a fixed `\eta>0` such that, uniformly on every hostile-certified top I30 cell and for the one fixed adversarial target `N`,

\[
\boxed{
\|\mathcal R\Pi_{\rm I30}v\|_2^2
\ll
P^{-1/2-2\delta-\eta+o(1)}
\|v\|_{\rm phys}^2.
}
\tag{6.1}
\]

Because `Q=P^{1/2+o(1)}`, this may equivalently be displayed as

\[
\boxed{
\|\mathcal R\Pi_{\rm I30}v\|_2^2
\ll
Q^{-1}P^{-\rho+o(1)}
\|v\|_{\rm phys}^2,
\qquad
\rho>2\delta.
}
\tag{6.2}
\]

Equation (6.1), rather than the factorized typography (6.2), is the logically minimal formulation: it asks for one total power saving from one actual-image quadratic form. It does not assume that a `Q^{-1}` and a `P^{-\rho}` saving exist separately.

Applied to (1.1), (6.1) gives

\[
P^{6+o(1)}P^{-1/2-2\delta-\eta}
=
P^{11/2-2\delta-\eta+o(1)},
\tag{6.3}
\]

which is stronger than the sufficient target (1.2).

### 6.1 Basis-reduced sufficient form

By Section 3, it is enough to prove a fixed-basis arithmetic version of (6.1) with some margin `\eta>0`. Choose

\[
0<\varepsilon<\eta/3.
\tag{6.4}
\]

The common smooth basis has `R\ll P^\varepsilon` elements. Paying this basis sum leaves

\[
P^{-1/2-2\delta-\eta+\varepsilon+o(1)},
\tag{6.5}
\]

which still beats `P^{-1/2-2\delta}`. Thus the successor theorem may legitimately focus on the pure arithmetic q/conductor/orbit kernel for fixed `h` test vectors.

This is strictly weaker and more targeted than asking for an arbitrary moving-weight joint theorem.

---

## 7. Why the obvious substitutes still fail

The following do not prove (6.1):

1. **DFI pointwise decay alone.** If the defect coordinate is opened positively, its `P` layers consume the pointwise square `P^{-1}`. If it is not opened, Section 2 shows the physical reproducing identity itself requires top q.

2. **G837 q coherence alone.** It removes a blind factor `Q` relative to the q-Hilbert diagonal input but is constant-scale on the complete q frame.

3. **A separate quadratic large sieve.** Fixed-conductor/moving-character large-sieve control begins after a coefficient sequence has been formed and does not calibrate the physical q/defect image.

4. **Fixed-d discriminant cardinality.** The surviving family is critical at `D_{\rm eff}\asymp C/H=P^{1+o(1)}`; no fixed transverse power follows merely from that count.

5. **Multiplying two nominal gains.** If neither is proved on the same post-transform physical image, multiplication is double-credit rather than a theorem.

6. **Absorbing cusp arithmetic into the smooth h-vector.** G1013 forbids this; individual cusp numerators create arithmetic h selectors which must remain in the coherent discriminant kernel.

---

## 8. Current primary-literature interface audit

No external theorem beyond the DFI formula is used positively in the new G1071 lemmas. The literature items below were checked only to test whether the missing joint theorem is already available.

### 8.1 Positive primary source: Assing--Blomer--Li / DFI delta symbol

Primary cached TeX:

`outputs/G616/sources/assing_blomer_li_2005.13915.tex`

SHA-256:

`d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be`

The printed Lemma `lem4` states support `q\ll T^{1/2}`, coefficient `1/q`, a primitive residue sum, and

\[
\Delta_q^{(j)}(n)\ll_jT^{-1/2}|n|^{-j}
\tag{8.1}
\]

for `|n|\ll T`. G1071 uses only the exact identity and the `j=0` bound.

Current arXiv record checked 2026-09-02:

- Edgar Assing, Valentin Blomer, Junxian Li, *Uniform Titchmarsh divisor problems*, arXiv:2005.13915;
- published in *Advances in Mathematics* 393 (2021), Paper 108076, as already audited by frozen G1008;
- targeted current search surfaced no separate correction/withdrawal record for this article.

### 8.2 Nearby current trace/large-sieve work — interface only

The following current primary records were inspected as nearby methods, not invoked as black boxes:

- Yueke Hu, Ian Petrow, Matthew P. Young, *A generalized PGL(2) Petersson/Bruggeman/Kuznetsov formula for analytic applications*, arXiv:2411.05672. The current record develops PBK formulas for specified non-archimedean local components and an optimal large sieve for families in that framework. Its theorem interface does not directly contain the I30 physical DFI one-count plus the moving quadratic-discriminant family.

- Alexandru Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman sums*, arXiv:2511.08445. The current record treats Type-II Kloosterman sums with composite moduli and gives power savings in square-root-length regimes. Its input is a Kloosterman bilinear problem, not the actual I30 joint q/defect + moving-conductor restriction operator.

- Valentin Blomer, Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311. The current record gives a `c^{-1/32}` saving in the critical square-root-length range for fixed modulus `c`. It does not directly supply (6.1), where q and the moving conductor/orbit family must remain in one physical image.

- Zihao Liu, *Explicit quadratic large sieve inequality*, arXiv:2505.09637. This is a genuine quadratic-character large sieve, but it starts after the quadratic-character coefficient family has been formed and does not encode the I30 DFI physical restriction.

No current source inspected here states (6.1) or an immediately substitutable theorem with the same simultaneous q/one-count/moving-conductor interface.

**Classification:** literature-interface gap, not an impossibility theorem.

---

## 9. Positivity and sign chronology firewall

G1071 uses no target averaging.

No Möbius, Buchstab, `\kappa`, root-number, or orientation sign already erased by an inherited positive moment is revived.

The legal chronology is:

1. begin with the hostile-certified physical one-count packet;
2. retain `F=0` exactly while forming the DFI representation;
3. retain common q and common primitive residue until the legal product-character transform;
4. keep repaired cusp arithmetic coherent until the full discriminant/root kernel is restored;
5. recombine auxiliary smooth separation before invoking the low-rank h theorem;
6. apply any new restriction/relative-trace estimate to the **actual image** before ambient defect/conductor positivity;
7. only then take the final positive norm required by the theorem.

Forbidden moves include:

- opening `F=0` to all defect layers, taking positivity, then reclaiming `|\Delta_q(0)|^2`;
- separating q positively, then counting G837's no-tax effect as a new `Q^{-1}`;
- separating cusp numerators and later invoking the packet-level smooth h-rank theorem;
- applying a coefficient-uniform q theorem and calling its false `Q^{-1}` strengthening an actual-image result.

---

## 10. Dependency/provenance ledger

Pinned inputs at G1071 analysis time:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
ea663c31ac04ec7745c1174832fb06655418c1ac3859bd28cfe5b47beb649cef  tasks/G1071.md
f3d0aabe1e5dc1c2349daa76c489a8667439581ff82da50e98022b32b6662aff  outputs/G1069/RESULT.md
5c32300450796858ce3d7a63f600dea305cb5f7db7109fbe9bc2068c2229d811  outputs/G1014/RESULT.md
1d9ded5be9bbb74e7431df810c94beb5f1f1270322832b86657d86cbb2f8f04a  outputs/G1013/RESULT.md
9bd48bee632b1ad35bacb2fc77de6b00a7dde1f70c4ca0aa31d72db88d27d305  outputs/G950/RESULT.md
f271ae18cd0928ec260b183caea1485100677542ba6c7ea9cb8ff39501a66875  outputs/G1008/RESULT.md
52260c100685ea22b766cb418e9358292fe2281f64f958f83fd7b45e96d92040  outputs/G949/RESULT.md
ed5bbd9017c45e8f923481d44a94f1885e3f33bc3bc5cabf0d817ae6077607d1  outputs/G837/RESULT.md
86d98e99cc8f8620eb24fc1501af0fcd9c21a8b9b408f8788747c6621ea2d35c  outputs/G748/RESULT.md
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be  outputs/G616/sources/assing_blomer_li_2005.13915.tex
```

Status note: G1069, G1013, G1008, G949, G837, G748, and G649 were read-only frozen at the dependency gate. G1014 and G950 were readable project inputs but not read-only at that instant; claims taken from them were either independently re-certified by frozen descendants (especially G1013/G1069) or used only as theorem-target context rather than as an unaudited positive theorem.

---

## 11. Deterministic diagnostic

`outputs/G1071/CHECKER.py` checks only finite/algebraic consequences of the proof:

1. the small-q DFI bound `P^{-1/2}Q_0=L^{-B}`;
2. the dyadic pigeonhole count in the top logarithmic window;
3. the top exponent identity `Q=P^{1/2}`;
4. the closure ledger `P^6 * P^{-1/2-2delta-eta}=P^{11/2-2delta-eta}`;
5. a finite low-rank Cauchy inequality illustrating the legal `R`-basis reduction;
6. principal Ramanujan atomic saturation for nonzero `d` divisible by `q`.

Diagnostics are subordinate to the exact arguments above.

---

## 12. Final classification

| Claim | G1071 status |
|---|---|
| fixed adversarial target; no target average | **preserved** |
| hostile physical baseline `P^(6+o(1))` | **frozen input** |
| sufficient target `P^(11/2-2delta+o(1))` | **frozen input** |
| q-frame itself has physical `Q^-1` | **NO / refuted by frozen calibration** |
| DFI `F=0` identity has power-sparse small-q representation | **NO / NEW exact top-q lemma** |
| at least one `q=P^(1/2+o(1))` dyadic block has only sublogarithmically small scalar reproducing contribution | **YES / NEW proved lemma** |
| this scalar DFI lemma is itself an energy lower bound | **NO / explicitly not claimed** |
| actual smooth moving h-family is arbitrary | **NO / frozen G1013 low-rank theorem** |
| smooth h-family reduces to `P^epsilon` fixed basis tests | **YES / NEW interface reduction** |
| individual cusp arithmetic may be absorbed into smooth h-vector | **NO** |
| coefficient-uniform q theorem can yield `Q^-1` | **NO / atomic saturation** |
| successful theorem must restrict to actual I30 coefficient image | **YES / necessary interface** |
| current audited literature directly supplies the joint actual-image theorem | **NO FOUND** |
| one actual-image norm saving `P^(-1/2-2delta-eta)` is sufficient | **YES / minimal successor target** |
| G1071 proves that saving | **NO / OPEN** |
| I30 | **OPEN** |
| binary Goldbach conjecture | **OPEN** |

## Bottom line

G1071 does not close I30, but it removes two ambiguities from G1014's wildcard theorem.

First, preserving the exact physical `F=0` slice is necessary but not itself a source of `Q^{-1}`. The primary DFI identity forces essentially all of its scalar reproducing mass into `q>P^{1/2}(\log P)^{-B}` for every fixed `B`; some top dyadic block contributes at least a reciprocal polylogarithm. Thus a genuine q saving must be arithmetic restriction of the actual payload, not delta-symbol sparsity.

Second, the moving smooth h-profile need not be carried as an uncontrolled variable in the new theorem. Frozen G1013 reduces it, at arbitrary power accuracy, to a common `P^\varepsilon`-dimensional space while keeping cusp arithmetic in the coherent discriminant kernel. The remaining live problem is therefore sharply arithmetic:

\[
\boxed{
\text{prove a pre-positive actual-I30-image restriction/relative-trace bound coupling top }q
\text{ with moving conductor/discriminant/orbit data.}
}
\]

A single norm gain

\[
P^{-1/2-2\delta-\eta}
\qquad(\eta>0)
\]

would close the repaired I30 top cell after the frozen restoration budgets. No existing frozen theorem or currently audited primary source proves it here.

\[
\boxed{\textbf{I30 remains OPEN. Binary Goldbach remains OPEN.}}
\]
