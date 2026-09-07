# G949 RESULT — hostile audit of G887 full-Q I30 factorization

Date: 2026-09-01  
Durable child: `goldbach-g949-260901`  
Logical session: `s_8b8eeb0611f8424e77fd7034`

## Verdict

\[
\boxed{\textbf{STRUCTURAL PASS / QUANTITATIVE REPAIR: G887 removes a blind }Q\textbf{-Cauchy tax, but does not yet prove an absolute physical }Q^{-1}\textbf{ saving from the hostile }P^6\textbf{ baseline.}}
\]

G949 hostile-audits the full chain used by G887: the repaired Gauss/product-character factorization, the Hilbert-valued weighted-`q` step of G837, coherent cusp recombination, width cancellation, and the chronology of the DFI phase.

The exact structural part survives.

On a fixed repaired label `Lambda`, the Route344/G684 expansion puts the common DFI residue entirely in normalized Gauss/Dirichlet-character coefficients. Schematically, one one-side coefficient is

\[
A_v(\chi;\eta r)
=\frac{\overline\chi(\eta r)\tau_v(\chi)}{\varphi(v)},
\tag{0.1}
\]

and the character-wise generalized-cusp/Kuznetsov packet after this coefficient is extracted is independent of `r`. Multiplying the plus/minus repaired coefficients at the same primitive DFI residue gives one product character `psi_Lambda` in `r`. Thus before the new positive norm one may write exactly

\[
\boxed{
\frac1q\sum_{r\bmod q}^{*}
 e_q(-rd)\Gamma_\Lambda(r)Y_{q,d,\Lambda}
=\lambda_\Lambda R_q(d;\psi_\Lambda)Y_{q,d,\Lambda},
}
\tag{0.2}
\]

where

\[
R_q(d;\psi)=\frac1q\sum_{r\bmod q}^{*}\overline\psi(r)e_q(-rd),
\tag{0.3}
\]

and `Y` retains the repaired character/cusp/width/spectral/common-`k` data. No erased physical Möbius, `kappa`, or root-number sign is revived.

G837 then proves, for `d != 0`,

\[
|R_q(d;\psi)|^2\le \frac{(q,d)}q,
\qquad
\sum_{q\asymp Q}|R_q(d;\psi_q)|^2\ll \tau(|d|)=P^{o(1)},
\tag{0.4}
\]

and consequently the Hilbert-valued estimate

\[
\boxed{
\mathcal E_Q
:=\sum_{d\ne0,k}
\left\|
\sum_{q\asymp Q}\sum_a
\lambda_{q,a}R_q(d;\psi_{q,a})X_{q,a}(d,k)
\right\|^2
\ll P^{o(1)}M\mathcal D_Q,
}
\tag{0.5}
\]

where

\[
\mathcal D_Q:=\sum_{q,a,d,k}\|X_{q,a}(d,k)\|^2,
\qquad
\sum_a|\lambda_{q,a}|^2\le M.
\tag{0.6}
\]

This theorem is fully compatible with leaving the common-`k`/discriminant transform inside `X`. In particular, it repairs the G749 warning: one need not first split the common `q` and pay the blind positive inequality

\[
\left\|\sum_{q\asymp Q}Z_q\right\|^2
\le Q^{1+o(1)}\sum_q\|Z_q\|^2.
\tag{0.7}
\]

Thus the precise promoted statement is

\[
\boxed{\text{G837/G887 remove a possible artificial }Q\text{ factor relative to the same diagonal }q\text{-Hilbert mass }M\mathcal D_Q.}
\tag{0.8}
\]

The hostile repair concerns the next inference. G887 subsequently counts (0.8) as an available relative factor `Q^{-1}` from the already hostile-certified physical raw scale

\[
\mathcal E_{\rm phys,raw}\ll P^{6+o(1)}.
\tag{0.9}
\]

That implication is not contained in G837 and is not supplied by the frozen ancestry. Equation (0.5) gives `E_Q <= P^{o(1)} M D_Q`. To deduce an actual top-scale physical saving

\[
\mathcal E_Q\ll Q^{-1+o(1)}P^6,
\tag{0.10}
\]

one still needs the calibration

\[
\boxed{
M\mathcal D_Q\ll Q^{-1+o(1)}P^6,
}
\tag{0.11}
\]

or an equivalent direct comparison between the exact weighted-`q` object and an independently defined physical/separated baseline. No such comparison is proved in G837 or G887.

This distinction is not cosmetic. G837 itself contains the sharp principal-channel model: choose one `q_0\asymp Q`, the principal character, a nonzero `d` divisible by `q_0`, and support the Hilbert payload only at `q_0`. Then

\[
R_{q_0}(d;1)=\frac{\varphi(q_0)}{q_0}\asymp1,
\tag{0.12}
\]

so (0.5) can be saturated up to constants. There is no uniform theorem of the form

\[
\mathcal E_Q\ll Q^{-1}M\mathcal D_Q
\tag{0.13}
\]

for arbitrary downstream vectors. Therefore any genuine `Q^{-1}` relative to (0.9) must use an additional distribution/calibration property of the actual I30 `q`-packet, not the G837 Bessel theorem alone.

There is a second bookkeeping reason for this repair. G743/G748 already use the same common-`r` product-character transform, together with physical `d` valuation density and the density of the `p^e||q` cell, to re-certify that the repaired character/cusp/width interface does not worsen the physical `P^6` raw ledger. G749 then explicitly qualified that global promotion: common `q` must stay coherent, or an equivalent weighted-`q` theorem must be proved before positive separation. G837 supplies exactly that missing **no-extra-`Q`** coherence theorem. What has not been shown is that, after this repaired `P^6` baseline is re-certified, the same resource may be credited a second time as a new absolute `Q^{-1}` physical gain. Without (0.11), doing so risks double-counting the DFI resource.

Accordingly the top exponent statement in G887 must be weakened. It remains algebraically true that at

\[
Q=P^{1/2+o(1)},\qquad C=P^{2+o(1)},
\]

one has

\[
Q^{-1}C^{-\delta}=P^{-1/2-2\delta+o(1)}.
\tag{0.14}
\]

But (0.14) is presently a **sufficient factorization target**, not a proved product of two available savings. The `C^{-delta}` full-conductor trace saving is still open, and the physical interpretation of the `Q^{-1}` factor is also conditional on the calibration (0.11).

The repaired cusp/discriminant part of G887 passes. Direct inspection of Drappeau's primary same-cusp formula confirms that for a singular cusp `u/S` at character-wise level `L=S d_chi`, with

\[
g=(S,d_\chi),\qquad w=d_\chi/g,
\]

the same-cusp source moduli are

\[
c=\gamma S w.
\tag{0.15}
\]

With material indices `wk,wk`, the source phase denominator seen by the common physical base `k` is exactly

\[
\boxed{M=\gamma S=c/w.}
\tag{0.16}
\]

Thus `w` does not inflate the material discriminant conductor. This does **not** mean the width is analytically free: the source-normalized Kuznetsov identity still carries its exact `sqrt(w)` normalization and moving Fourier index. Those factors remain in the coherent packet and must not be dropped.

Likewise, a fixed cusp numerator is a congruence-restricted ordinary root orbit. The unrestricted quadratic-discriminant character is a theorem-facing object only after the complete cusp numerator packet is recombined coherently. Positive separation of cusp labels before that recombination is not licensed.

G886's correction also survives: on a fixed clean repaired `O x O` cell,

\[
\boxed{
\Delta_{r,r',d;\Lambda,\Lambda'}
=\Delta_{d;\Lambda,\Lambda'}=4A_{d;\Lambda,\Lambda'}B_{d;\Lambda,\Lambda'}
\pmod{C_{d;\Lambda,\Lambda'}},
}
\tag{0.17}
\]

so the discriminant does not move with the DFI residues merely because of the Route344 repair. Consequently the DFI phase cannot later be spent again through a fictional `r,r' -> Delta` oscillation.

The strongest safe successor theorem is now a **calibrated weighted-`q` plus orbital theorem**. One sufficient formulation is:

> On every hostile-certified top repaired I30 dyadic cell, identify the exact Hilbert payload in (0.5) with all DFI weights, repaired packet coefficients, source normalizations, common `k`, and physical masks included, and prove
> \[
> M\mathcal D_Q\ll Q^{-1+o(1)}P^6.
> \tag{0.18}
> \]
> Then G837 transfers that calibrated `Q^{-1}` to the coherent weighted-`q` amplitude without a blind Cauchy loss. In addition, prove a full-conductor orbital trace gain `C^{-eta}` with fixed `eta>delta` while preserving coherent cusp recombination. Together these give the desired `Q^{-1}C^{-eta}` top gain.

An equivalent direct pair theorem proving

\[
\mathcal E_Q\ll P^{11/2-2\delta+o(1)}
\tag{0.19}
\]

without separately naming (0.18) is of course sufficient.

Hence the final G949 classification is

\[
\boxed{
\begin{array}{l}
\text{repaired Gauss/product-character factorization: PASS},\\
\text{r-independent repaired orbital vector at fixed labels: PASS},\\
\text{G837 Hilbert-valued weighted-q theorem: PASS},\\
\text{blind q-Cauchy factor Q is avoidable at that interface: PASS},\\
\text{cusp packet must be coherently recombined: PASS},\\
\text{width inflation of material discriminant conductor: NO},\\
\text{DFI phase reused after positivity or through r-dependent Delta: NO / forbidden},\\
\text{absolute physical Q^{-1} from the hostile P^6 baseline: NOT YET PROVED},\\
\text{full-conductor C^{-delta} saving: OPEN},\\
\text{full }Q^{-1}C^{-\delta}\text{ I30 top endpoint: OPEN},\\
\text{I30: OPEN},\\
\text{Goldbach conjecture: OPEN}.
\end{array}
}
\tag{0.20}
\]

---

## 1. Fixed-target and sign chronology

The target is one fixed adversarial sufficiently large even integer `N`. G949 introduces no Goldbach-target average.

The inherited I30 object is already downstream of the physical positive second moment. No Möbius, `kappa`, root-number, or other sign erased there is used in this audit.

The only oscillatory DFI resource considered is the still-live common residue phase/product-character coefficient. Its legal chronology is:

1. retain the same common `q,r,d,k` on both repaired sides;
2. expand the residual one-side additive phases into normalized Gauss/character packets;
3. multiply plus/minus character coefficients at the same `r` to obtain one product character;
4. perform the exact normalized `r` transform `R_q(d;psi)`;
5. apply the weighted-`q` Hilbert estimate while the downstream common-`k` vector is intact;
6. after that, never claim a second saving from the same DFI phase.

This chronology passes. The repair is solely in how much **physical exponent credit** step 5 has proved.

---

## 2. Why G837 is a no-tax theorem, not by itself a physical Q-saving theorem

At fixed `(d,k)`, G837 proves (0.5) by Cauchy in the coherent `(q,a)` index and the coefficient bound

\[
\sum_{q,a}|\lambda_{q,a}|^2|R_q(d;\psi_{q,a})|^2
\ll P^{o(1)}M.
\tag{2.1}
\]

This is an operator norm statement from the diagonal direct-sum Hilbert space over `q,a` into the output Hilbert space. It is strong because the trivial operator norm obtained by forgetting `R_q` can contain `Q^{1/2}` at amplitude level, hence `Q` at energy level.

But an operator norm estimate does not identify the size of the input vector. Let

\[
\mathcal D_Q=\sum_{q,a,d,k}\|X_{q,a}(d,k)\|^2.
\]

Then G837 says

\[
\mathcal E_Q\ll P^{o(1)}M\mathcal D_Q.
\tag{2.2}
\]

The hostile physical estimate `P^6` controls a different already-recombined physical object. Nothing in (2.2) alone yields

\[
M\mathcal D_Q\ll P^6/Q.
\]

A one-active-`q` vector makes this failure exact. Therefore the phrase “recover the full `Q^{-1}` channel” is safe only when the comparison baseline is the **blind q-Cauchy majorant built from the same `M D_Q`**. It is not yet safe when the comparison baseline is the independently hostile-certified physical `P^6` energy.

---

## 3. Relation to G743/G748/G749 and no double credit

G743/G748 show prime by prime that the repaired character/cusp coefficient mass can be compensated when the common DFI residue, the physical `d` valuation density, and the density of the corresponding `q` valuation cell are retained. This re-certifies the repaired raw physical power `P^6` rather than producing a new covariance theorem.

G749 then finds exactly the global gap: if `q` is first split positively, its dyadic family may cost `Q`; therefore a future proof must keep common `q,r,d` coherent or prove an equivalent weighted-`q` estimate before positive separation.

G837 fills that qualification. Its correct effect on the normalization chain is therefore:

\[
\boxed{\text{the repaired interface may remain at the physical }P^6\text{ scale without an additional blind }Q\text{ debt}.}
\tag{3.1}
\]

To turn the same step into

\[
P^6\longmapsto P^6/Q
\tag{3.2}
\]

requires the new calibration (0.11)/(0.18). This is the exact point at which G887 overpromotes the available theorem.

---

## 4. Primary-source cusp/width audit

G949 directly read the local primary TeX

`outputs/G56/drappeau_src/divtm-siegel.tex`

SHA-256

`871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763`.

The same-cusp lemma around source labels `eq:expr-Saa`, `eq:Saa-cond-delta`, `eq:Saa-cond-alpha` states the source modulus family and the exact congruence conditions used by G684/G887. Under the repaired substitution `q=L=S d_chi`, cusp denominator `S`, and `g=(S,d_chi)`, its modulus is `gamma S w` with `w=d_chi/g`. Therefore the material-frequency cancellation (0.16) is literal.

Current publication-status check on 2026-09-01 found the arXiv record `1504.05549` at v4, last revised 11 December 2016, with journal reference *Proc. London Math. Soc.* 114 (2017), 684--732 and DOI `10.1112/plms.12022`. The current publisher page identifies it as the version of record. An exact-title correction/erratum search found no correction or withdrawal for this paper. A similarly titled IMRN corrigendum returned by broad search concerns a different paper and was not used.

No external theorem is used positively for the G949 quantitative repair: the distinction between (0.5) and (0.11) is elementary Hilbert-space logic, and the sharpness model is explicit.

---

## 5. Finite hostile diagnostic

`outputs/G949/CHECKER.py` checks:

1. one-active-principal-`q` sharpness: `|R_q(d;1)|` can be `asymp 1`, so G837 alone cannot imply an absolute `Q^{-1}` relative to its diagonal input mass;
2. blind q-Cauchy versus Bessel: G837 can remove a formal factor `Q` from that specific larger majorant;
3. coherent cusp numerators form a one-count partition of ordinary unit roots;
4. source width cancels from the material-frequency denominator;
5. the logical implication `E<=D_Q` plus an external raw bound does not imply `E<=raw/Q` without a calibration of `D_Q`.

Final output:

```text
PASS one-active-q sharpness: no unconditional absolute Q^-1 follows from G837
PASS distinction: Bessel removes blind q-Cauchy factor but needs baseline calibration
PASS coherent cusp recombination is one-count and restores unrestricted unit roots
PASS repaired width does not inflate the material discriminant conductor
PASS logical guardrail: Q^-1 physical calibration is an additional theorem
G949 HOSTILE CHECKER PASS
```

These computations are diagnostics only; Sections 2--3 contain the logical proof of the repair.

---

## 6. Provenance

Frozen/project inputs used positively:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
ed4915810ceae29102094ba03aaf13e41aad43380c81ef20660c91225a850ab4  tasks/G949.md
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
c4a669e680c4f5c2a0c391a7adfe65b69a70259a4f7d2805d2925d3f85a3050a  outputs/G684/RESULT.md
95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a  outputs/G743/RESULT.md
86d98e99cc8f8620eb24fc1501af0fcd9c21a8b9b408f8788747c6621ea2d35c  outputs/G748/RESULT.md
1a150aabd4804fffdc9ffd9afce9293651c549837efb04d79c263c23da75ba1c  outputs/G749/RESULT.md
de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1  outputs/G792/RESULT.md
ed5bbd9017c45e8f923481d44a94f1885e3f33bc3bc5cabf0d817ae6077607d1  outputs/G837/RESULT.md
8031405dbbefa700a07f460d5320c2698e28ef0d7dfd8dfe114365a7205e09f1  outputs/G838/RESULT.md
b871ee884723054d42eee77839d03057051dd39e31b5e76154f3a50246b629c6  outputs/G886/RESULT.md
09d93ed8515933cb9826eae8d1a12c4f946a781b5318b032c121e8d9f888f181  outputs/G887/RESULT.md
```

Primary source directly inspected positively:

```text
871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763  outputs/G56/drappeau_src/divtm-siegel.tex
```

G949 does not use target averaging. No Lean/lake. No push. All writes are under `outputs/G949`.

---

## Bottom line

G887 found the correct ordering, but its exponent interpretation needs one repair.

The product-character DFI transform can indeed be taken before the new positive norm; the full repaired cusp/common-`k` vector can remain inside the Hilbert payload; a blind `Q`-sized Cauchy penalty is therefore unnecessary; the cusp packet must be recombined coherently; source width does not inflate the material discriminant conductor; and the DFI phase is not available again through the discriminant.

What is not yet proved is that this no-tax theorem turns the already hostile-certified physical raw energy `P^6` into `P^6/Q`. That requires an additional calibrated comparison of the diagonal `q`-Hilbert mass with the physical baseline. Until such a theorem is supplied, `Q^{-1}C^{-delta}` remains a sufficient top target rather than a proved combination of two available savings.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
