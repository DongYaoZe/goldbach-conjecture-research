# G1070 TRACE

Date: 2026-09-02  
Durable child: `goldbach-g1070-260901`  
Logical session: `s_f5ee6cb184db92ec96ab549f`

## 1. Task and durable state

Task read directly from `tasks/G1070.md`.

Objective: prove the structured I30 defect-restriction calibration

\[
M_Q\mathcal D_Q^{\rm I30}\ll P^6/Q
\]

or an equivalent direct `P^6/Q` physical theorem using DFI defect geometry before q-Hilbert positivity. If unsuccessful, return the sharpest exact obstruction and weakest sufficient successor theorem.

The existing durable child was initially pending. A new logical Goal session was started and bound exactly once:

```text
goldbach-g1070-260901 -> s_f5ee6cb184db92ec96ab549f
```

Goal plan id:

```text
1203d44a726e4f779a10429f62e9a9e7
```

No strict-blind fence occurs in the G1070 task.

## 2. Protocol

Read `00_RESEARCH_PROTOCOL.md`, SHA-256

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3
```

Hard constraints followed:

- one fixed adversarial sufficiently large even target;
- no target averaging;
- no physical sign reused after positivity;
- no Lean/lake;
- no push;
- writes only under `outputs/G1070`;
- external positive theorem statements read from primary/current sources;
- final claims classified as proved, literature-dependent, optimistic benchmark, or open.

## 3. Frozen/project sources inspected

Directly read or searched the following relevant finalized results:

```text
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

Important inherited facts:

1. physical I30 energy raw scale `P^(6+o(1))`;
2. coefficient-preserving DFI defect
   \[
   F=s_+c_+-s_-c_--d;
   \]
3. DFI modulus top scale `q<=P^(1/2+o(1))`;
4. common q,r,d,k must be retained through the repaired packet;
5. G837 removes a blind q-Cauchy tax relative to its diagonal Hilbert input, but G949/G1007/G1008 reject interpreting that alone as absolute physical `Q^-1`;
6. G1008 identifies the missing theorem as a physical one-count / DFI-defect restriction theorem;
7. G717 warns that ABL-coprime cells should not be reopened through an artificial general-cusp family mass;
8. G743/G748/G749 prove local common-r/physical-d compensation but require q coherence globally.

## 4. Primary DFI source

Directly inspected

`outputs/G616/sources/assing_blomer_li_2005.13915.tex`

SHA-256

```text
d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be
```

Relevant source lines 1060--1064 state Assing--Blomer--Li Lemma `lem4`:

- `Delta_t(n)=0` unless `t << T^(1/2)`;
- for `|n|<<T`, `Delta_t^(j)(n) <<_j T^(-1/2)|n|^(-j)`;
- exact DFI formula
  \[
  \delta_{n=0}
  =\sum_{c\ll T^{1/2}}\frac1c
  \sum_{a\bmod c}^{*}e(an/c)\Delta_c(n).
  \]

For I30, `T~P`.

The source itself mentions a correction to a different earlier estimate later in its proof; that correction does not modify Lemma `lem4`.

Current publication status had already been checked during this child: *Uniform Titchmarsh divisor problems* remains the published Adv. Math. 393 (2021), 108076 record; no correction/withdrawal affecting Lemma `lem4` was found.

## 5. Primary additive-large-sieve source

Project search located the cached primary TeX

`literature/baier_sparse_large_sieve_0508417/sparse1.tex`

SHA-256

```text
ba99bc4457271d44286d4455e83b4a3a770efd7039a6e0a7f0bec08379ccbfcb
```

Direct source lines 51--59 record the classical reduced-fraction large sieve

\[
\sum_{q\le Q}\sum_{(a,q)=1}
|S(a/q)|^2
\ll(N+Q^2)Z.
\]

The current arXiv record `math/0508417` was checked on 2026-09-02 and had no withdrawal marker.

This theorem is used only as an optimistic benchmark after explicitly granting a power-free smooth separation of the q-dependent DFI weight. It is not used to assert an attachment that the ABL lemma does not itself print.

## 6. First attempted shortcut and repair

Initial thought: the DFI pointwise size `|Delta_q(F)|^2<<P^-1`, residue-class occupancy `P/q`, and full-r Parseval appeared to yield a new q-power that might directly calibrate the G837 diagonal mass.

Hostile replay showed the conclusion was too strong.

Reason: the resulting q-power is produced by the same common DFI residue Fourier transform later represented by `R_q(d;psi)` in G743/G837. It cannot be credited once in a pre-positive defect-to-residue norm and then again after the product-character transform as a second independent q saving.

The exact lemma remains valid; only its interpretation was repaired.

## 7. Exact opened-defect grouping

At the stage where DFI is inserted, write the opened coefficient as `H(a,b;d,k)` with `a=s_+c_+`, `b=s_-c_-`. Define

\[
\mathcal A_F(d,k)
=\sum_{a-b-d=F}H(a,b;d,k).
\]

Then

\[
\mathcal A_0(d,k)=\mathcal C_{d,k}
\]

and insertion of DFI gives, before later character/cusp transforms,

\[
\mathcal T_{q,r}(d,k)
=\frac1q\sum_F\Delta_q(F)\mathcal A_F(d,k)e_q(rF).
\]

This is an exact regrouping of the coefficient-preserving DFI formula.

## 8. New exact lemma derivation

For fixed `(q,d,k)` set `b_F=Delta_q(F)A_F(d,k)`. Full additive Parseval gives

\[
\sum_{r\bmod q}|T_{q,r}|^2
=\frac1q\sum_{c\bmod q}
\left|\sum_{F\equiv c(q)}b_F\right|^2.
\]

Each residue class contains `O(P/q+1)` defect values. Cauchy within the class and the primary `j=0` DFI bound give

\[
\sum_{r\bmod q}^{*}|T_{q,r}|^2
\ll\frac{P/q+1}{qP}\sum_F|A_F|^2
\ll q^{-2}P^{o(1)}\sum_F|A_F|^2.
\]

Summing over `(d,k)` proves the RESULT lemma.

Classification: internally proved elementary lemma.

## 9. Ambient defect wall

Define

\[
D_def=\sum_F\sum_{d,k}|A_F(d,k)|^2.
\]

For each fixed F, the relation `a-b=d+F` still leaves one shifted-level b-family of size `P^(1+o(1))`. Replaying the same coefficient-blind Cauchy/Weil count as the hostile raw energy gives

\[
\sum_{d,k}|A_F(d,k)|^2\ll P^{6+o(1)}.
\]

There are `P^(1+o(1))` possible F, hence only

\[
D_def\ll P^{7+o(1)}
\]

is currently certified without a new restriction theorem.

This is not claimed to be a lower bound or an actual saturation theorem. It is the sharp coefficient-blind ambient envelope available from present inputs.

## 10. Farey benchmark and criticality

Single-q Parseval summed diagonally over `q~Q` gives only `Q^-1 D_def`.

For a stronger optimistic benchmark, grant a power-free smooth separation of `Delta_q(F)` and apply the classical additive large sieve across reduced fractions `r/q`. With defect length `P`, top `Q^2~P`, DFI square size `P^-1`, and outside `q^-2~Q^-2`, the best generic positive-energy scale becomes

\[
Q^{-2+o(1)}D_def.
\]

At `D_def=P^(7+o(1))`, `Q^2=P`, this is only `P^(6+o(1))`.

Thus ordinary DFI/Farey orthogonality is exactly critical: it pays for opening the defect dimension but produces no additional physical `Q^-1`.

## 11. Sharpened successor theorem

At top `Q=P^(1/2+o(1))`, sufficient new content is

\[
D_def^{I30}\ll QP^{6+o(1)}=P^{13/2+o(1)}.
\]

Relative to the coefficient-blind `P^7`, this is a required `P/Q=P^(1/2)` ambient-defect restriction gain. It is equivalent to effective defect-energy thickness `<=Q`, rather than all `P` layers, at the critical block.

With an ideal `Q^-2` joint DFI/Farey transfer this would produce

\[
P^6/Q.
\]

An equivalent direct physical theorem that never enlarges the exact one-count is also sufficient.

No current audited result proves this theorem.

## 12. Diagnostics

Created

`outputs/G1070/CHECKER.py`

Initial SHA-256

```text
77f92fd77cff094505ef132f29ebc211d750e92aa67f79b1ebab1102a12cc9bd
```

Ran dependency-free diagnostics. Output:

```text
PASS exact full-r residue Parseval / occupancy diagnostics: 52 trials
PASS top exponent ledger: P^7/Q -> P^6.5; ideal no-q-tax P^7/Q^2 -> P^6; target P^5.5
PASS successor ledger: ideal Q^-2 transfer needs effective defect layers <= Q for a P^6/Q output
PASS Farey reduced-fraction spacing diagnostics: 940 adjacent pairs
G1070 CHECKER PASS
```

Finite checks are diagnostic only.

## 13. Final claim classification

- exact pre-positive defect grouping: proved;
- single-q defect-to-residue L2 lemma: proved;
- ambient coefficient-blind P^7 upper ledger: proved at power-counting level from the same hostile raw count;
- full q/F/r Farey attachment to the exact repaired DFI weight: not claimed as proved; used only optimistically;
- standard Farey scale can alone give P^6/Q: no;
- direct `M_Q D_Q^I30 << P^6/Q`: open;
- sufficient ambient restriction `D_def<=Q P^6` at top: exact theorem target;
- I30: open;
- Goldbach: open.

## 14. Workspace discipline

No Lean/lake command was run. No push was performed. No shared synthesis file was edited. All G1070 writes are under `outputs/G1070`.
