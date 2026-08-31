# G665 RESULT — I30 moving-level Hadamard two-spectrum large-sieve attack

Date: 2026-08-31  
Durable child: `goldbach-g665-260831`

## Verdict

**PASS WITH LOCAL-CONDUCTOR PRECISION REPAIR on Route309; the required Hadamard two-spectrum estimate remains OPEN.**

G665 independently verified the moving-spectrum mechanism before reading Route309, but a final hostile source check prevents one over-strong simplification: the DFI additive phase has an exact reduced conductor, while the corresponding automorphic level is source-legal as `s q_s` directly only after the ABL coprimality normalization. Overlapping prime-power cells require a separate local conductor/cusp calculation.

The main I30 wall is unchanged. A successful theorem must gain slightly more than `P^(1/2)` on the raw positive energy while retaining the two balanced arrays and the common `q,r,d,k`.

Goldbach remains OPEN.

---

## 1. Hostile-certified input

Route305 gives the coefficient-preserving DFI packet

\[
a=s_+c_+,\qquad b=s_-c_-,\qquad
s_\pm,c_\pm=P^{1/2+o(1)},
\]

\[
s_+c_+-s_-c_-=d,
\]

with auxiliary

\[
q\ll P^{1/2+o(1)}
\]

and paired blocks carrying

\[
e_q(+rs_+c_+),\qquad e_q(-rs_-c_-).
\]

Both sides retain the same

\[
\boxed{q,r,d,k.}
\]

The hostile-certified energy ledger is

\[
\boxed{\mathcal E_{raw}=P^{6+o(1)}},
\qquad
\boxed{\mathcal E_{target}=P^{11/2-2\delta+o(1)}},
\]

so a successful argument needs

\[
\boxed{P^{1/2+2\delta}}
\]
of off-diagonal covariance saving.

The same-b diagonal is only

\[
\boxed{P^{5+o(1)}},
\]
subcritical for fixed `delta<1/4`.

---

## 2. Exact DFI phase conductor

For one side, freeze `q,r,s`:

\[
\mathcal K_{q,r,s}(d,k)
=\sum_c\beta_cV(c)e_q(rsc)S(A\bar d,k;sc).
\tag{2.1}
\]

The phase in `c` has exact conductor

\[
\boxed{q_s=\frac{q}{(q,rs)}}.
\tag{2.2}
\]

This is elementary and exact: `e_q(rsc)` depends only on `c mod q_s`, and no smaller modulus works in general.

For the usual primitive DFI residue `(r,q)=1`,

\[
q_s=\frac{q}{(q,s)}.
\tag{2.3}
\]

**Classification:** `proved_lemma`.

---

## 3. Automorphic level: what is actually source-certified

In the Assing--Blomer--Li primary proof, the spectral normalization is

\[
Q=qrs,
\qquad (s,rq)=1,
\]

and the Kuznetsov spectra are literally at level `qrs`, with moving cusp `1/s`.

Therefore, once a G665 cell has been reduced to the ABL coprime form with residue conductor `q_s`, the one-side spectral level is

\[
\boxed{L_s=sq_s\qquad ((s,q_s)=1).}
\tag{3.1}
\]

On the hard top-conductor sector

\[
s=P^{1/2+o(1)},\qquad q_s=P^{1/2+o(1)},
\]

this gives

\[
\boxed{L_s=P^{1+o(1)}}.
\tag{3.2}
\]

Thus Route309's central picture — two independently moving near-`P` spectra on the top critical cells — is independently confirmed.

### Prime-power overlap guardrail

If `s` and `q_s` retain a common prime power, ABL's displayed hypothesis `(s,rq)=1` does not permit a literal substitution. A local common-prime conductor/cusp reduction is required first.

G665 therefore does **not** certify a unique exact minimal automorphic level for every overlapping p-adic cell. Those cells should be recorded as

\[
\boxed{\text{local spectral-conductor normalization pending}.}
\tag{3.3}
\]

This is the precision repair to Route309's word “morally”.

**Classification:** (3.1) `literature-dependent proved interface`; (3.3) `open local-interface detail`.

---

## 4. Hadamard two-spectrum structure

The local-conductor guardrail does not change the global structural object. Any legal one-side factorable-modulus Kuznetsov transform produces two independently moving spectral families attached to `s_+` and `s_-`, while the plus and minus transforms remain tied by the common `q,r,d,k`.

Schematically,

\[
\begin{aligned}
\mathscr B(d,k)=
&\sum_{q,r,s_+,s_-}
\sum_{f_+\in\mathcal B(L_+)}
\sum_{f_-\in\mathcal B(L_-)}
\Omega_{q,r,d}(f_+,s_+;f_-,s_-)\\
&\qquad\times
\rho_{f_+,1/s_+}(k)
\overline{\rho_{f_-,1/s_-}(k)}.
\end{aligned}
\tag{4.1}
\]

`Omega` is inherited from the two balanced coefficient arrays and all physical restrictions; it is not an arbitrary spectral coefficient.

The same material frequency `k` appears in both Fourier sequences. This is a **Hadamard-product / product-spectrum** covariance, not two independent one-spectrum sums.

---

## 5. Exact missing norm

The implementation-independent sufficient theorem remains

\[
\boxed{
\sum_{d,k}
\left|
\sum_b\Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b)
\right|^2
\ll P^{11/2-2\delta+o(1)}.
}
\tag{5.1}
\]

A spectral realization would require

\[
\boxed{
\sum_{d,k}|\mathscr B_{off}(d,k)|^2
\ll P^{11/2-2\delta+o(1)}.
}
\tag{5.2}
\]

Opening the k-square gives the characteristic four-Fourier-coefficient Gram

\[
\boxed{
\sum_k
\rho_{f_+}(k)\overline{\rho_{f_-}(k)}
\overline{\rho_{g_+}(k)}\rho_{g_-}(k).
}
\tag{5.3}
\]

The coefficient-blind/separate-spectrum scale is `P^(6+o(1))`. Hence the missing theorem must produce an extra

\[
\boxed{P^{1/2+2\delta}}
\]

of covariance saving.

**Classification:** `open theorem target`.

---

## 6. Current theorem-direction audit

### PBK / relative trace
The source-audited generalized PBK/relative-trace interfaces are one-PGL2 spectral families with prescribed local data. They do not directly control two independently moving global spectra under the same-k product (4.1). Applying two one-spectrum formulas separately and then Cauchy loses the needed covariance.

**Verdict:** theorem-shape mismatch.

### Rankin--Selberg
For one fixed pair `(f_+,f_-)`, the product of Fourier coefficients in `k` is Rankin--Selberg flavored. But form-by-form estimates followed by positive summation over the full moving pair family do not give the required pair-family power saving. A useful theorem would have to be a moving-level product-family large sieve for Rankin--Selberg coefficients, or an equivalent product-GL2 relative trace formula.

**Verdict:** pair-family interface missing.

### Amplification
Separate amplification again treats one spectrum at a time. A genuine product amplifier would essentially be the missing product-spectrum architecture. The late source-audited G649 comparison also shows that current fixed-modulus non-abelian amplification is numerically below the divisor-sparse selector benchmark before moving-level restoration.

**Verdict:** shape mismatch first, numerical weakness second.

### Composite-level exceptional spectrum
Improved exceptional-Maass large sieves can help individual composite levels, but even deleting the exceptional spectrum for free leaves the ordinary Maass, holomorphic and Eisenstein Hadamard covariance unresolved.

**Verdict:** not the base bottleneck.

No theorem in these directions closes (5.2).

---

## 7. Same-b diagonal and sign discipline

The certified same-b diagonal satisfies

\[
P^{5+o(1)}=o(P^{11/2-2\delta})
\]
for fixed `delta<1/4`. Therefore the missing gain is genuinely off-diagonal.

No physical Möbius/kappa/root-number sign is reused after the positive energy step.

---

## 8. Route309 decision

Route309 survives at the conceptual level:

- two moving spectra;
- common `q,r,d,k`;
- near-`P` levels on the top critical coprime cells;
- missing Hadamard/product-spectrum large sieve;
- target `P^(11/2-2delta)`.

The maintained repair should say:

1. reduce the DFI phase to `q_s=q/(q,rs)` exactly;
2. use level `s q_s` on ABL-coprime normalized cells;
3. treat overlapping prime-power cells by a separate local conductor/cusp analysis rather than assigning a blanket exact level.

This repair changes no exponent target and supplies no whole-I30 deletion.

---

## 9. Source ledger

- Assing, Blomer, Li, *Uniform Titchmarsh divisor problems*, primary TeX `literature/assing_blomer_li_2005.13915.tex`, SHA-256 `5805686cb7bf581ff50dc8ba02893f41d91de3876df944aa01827421c3b53a7f`; Theorem `thm-dr`, spectral quantities, level/cusp hypotheses inspected directly.
- Route305 hostile-certified interface, SHA-256 `4693ea31b7afc84bc9d223139b4e6fb984a00c969221bd011067c44a30454b42`.
- Route309 candidate, SHA-256 `d6f9ae91e3c5fd3560049b95485a95ed759dbeb232c2cec295747df869177af6`, opened only after the independent phase/level derivation.
- G643 hostile source audit, SHA-256 `9d2e353e6b3cd7a56977dd086d843ae7a0b4f24ffbec0980afcd8b872ec80fc2`.
- G649 late cross-check, SHA-256 `01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493`.

No withdrawn/corrected source is used positively.

---

## 10. Classification table

| Claim | Classification |
|---|---|
| reduced DFI phase conductor `q/(q,rs)` | **proved_lemma** |
| ABL-coprime one-side level `s q_s` | **literature-dependent proved interface** |
| top critical coprime levels `P^(1+o(1))` | **proved scale consequence** |
| unique exact level on overlapping p-adic cells | **OPEN local-interface detail** |
| Route309 qualitative moving-level Hadamard picture | **PASS WITH PRECISION REPAIR** |
| raw energy `P^6`, target `P^(11/2-2delta)` | **hostile-certified input** |
| same-b diagonal `P^5` | **hostile-certified / subcritical** |
| PBK closes pair covariance | **NO / shape mismatch** |
| ordinary Rankin--Selberg closes moving pair family | **NO / shape mismatch** |
| separate amplification closes | **NO** |
| exceptional-spectrum cleanup closes | **NO** |
| product-spectrum four-Hecke Gram saving | **OPEN** |
| I30 | **OPEN** |
| Goldbach | **OPEN** |

No Lean/lake command was run. No push was performed. All G665-created files are under `outputs/G665/`.

### Provisional-record note

`MOVING_LEVEL_CHECK.md` is preserved verbatim as the independent pre-Route309 record. Its blanket general-cell formula `L_s=s q_s` is **not** the final G665 claim: the later primary-source hostile check restricts the source-certified statement to ABL-coprime normalized cells and leaves overlapping p-adic cells pending local conductor/cusp analysis. This file is retained for provenance rather than silently rewritten.
