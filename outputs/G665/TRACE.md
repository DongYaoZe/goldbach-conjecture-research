# G665 TRACE

Date: 2026-08-31
Durable child: `goldbach-g665-260831`
Logical session: `s_8b6197a93b4d43c7ad49e5ca`

## 0. Source and independence ledger

G665 started from hostile-certified Route305 and did not open Route309 until after independently reconstructing the DFI phase conductor and the coprime-cell spectral-level map.

Hashes:
- protocol `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- task `08c1442b3e08bb90d0fac61ac12ca5666f0c531544aee396f2bdb02b245b9a20`;
- Route305 `4693ea31b7afc84bc9d223139b4e6fb984a00c969221bd011067c44a30454b42`;
- ABL primary TeX `5805686cb7bf581ff50dc8ba02893f41d91de3876df944aa01827421c3b53a7f`;
- independent pre-Route309 note `MOVING_LEVEL_CHECK.md` `dae3a06cc3e4c4c3085ae09452e173488ad666c5d2723bde2c77ec43bab6082d`;
- Route309 `d6f9ae91e3c5fd3560049b95485a95ed759dbeb232c2cec295747df869177af6`;
- late G649 comparison `01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493`;
- G643 hostile source audit `9d2e353e6b3cd7a56977dd086d843ae7a0b4f24ffbec0980afcd8b872ec80fc2`.

No new external theorem is used positively to prove the missing I30 energy estimate. Assing--Blomer--Li is the only external primary theorem used positively for the spectral normalization statement below. Later PBK/Rankin--Selberg/amplification/exceptional-spectrum remarks are no-attachment comparisons, cross-checked against the earlier source-audited G649/G643 records.

## 1. Hostile-certified baseline

Route305 supplies:

- balanced products `a=s_+c_+`, `b=s_-c_-`, with each factor `P^(1/2+o(1))`;
- relation `s_+c_+-s_-c_-=d`;
- DFI auxiliary `q<=P^(1/2+o(1))`;
- paired twists `e_q(+rs_+c_+)`, `e_q(-rs_-c_-)`;
- common `q,r,d,k` retained across both sides;
- raw positive energy `P^(6+o(1))`;
- target `P^(11/2-2delta+o(1))`;
- same-b diagonal `P^(5+o(1))`, hence subcritical for fixed `delta<1/4`.

These ledgers are not reopened by G665.

## 2. Exact phase conductor

For one side freeze `q,r,s`:

\[
\mathcal K_{q,r,s}(d,k)
=\sum_c\beta_cV(c)e_q(rsc)S(A\bar d,k;sc).
\]

The additive phase in `c` has exact conductor

\[
\boxed{q_s=\frac{q}{(q,rs)}}.
\tag{2.1}
\]

That is elementary: `e_q(rsc)` depends only on `c mod q_s`, and `q_s` is minimal.

For the DFI unit residue variable `(r,q)=1`, this simplifies to

\[
q_s=\frac{q}{(q,s)}.
\tag{2.2}
\]

Classification: `proved_lemma`.

## 3. What ABL certifies about the automorphic level

ABL's primary spectral section writes

\[
Q=qrs,
\qquad (s,rq)=1,
\]

and its Kuznetsov spectra are literally bases `B(qrs,chi)` at cusp `1/s`. Therefore, after one has reduced a G665 one-side cell to the ABL coprime normalization with residue conductor `q_s` and no extra `r` factor, the source-legal level is

\[
\boxed{L_s=sq_s\qquad\text{on }(s,q_s)=1.}
\tag{3.1}
\]

On the top DFI conductor with `s=P^(1/2+o(1))`, `q_s=P^(1/2+o(1))`, this gives

\[
L_s=P^{1+o(1)}.
\]

This independently validates Route309's top-level moving-spectrum picture on the coprime/small-overlap critical cells.

### Important p-adic guardrail

ABL's printed normalization assumes `(s,rq)=1`. If `s` and the reduced phase conductor `q_s` still share prime powers, the theorem cannot be attached by simply substituting `Q=sq_s` into the displayed ABL formulas. One first needs a local common-prime conductor/cusp reduction.

G665 initially considered promoting `sq_s` to an exact formula on every gcd cell, but a hostile re-read of the primary hypotheses blocks that promotion. The general overlapping-prime cell therefore remains:

\[
\boxed{\text{local conductor normalization required; unique minimal level not certified here}.}
\tag{3.2}
\]

This is the main precision repair to Route309. It is stronger and safer than merely replacing “morally `qs`” by a blanket exact formula.

Classification:
- (3.1) `literature-dependent proved interface` on coprime normalized cells;
- (3.2) `open local-interface detail` on overlapping p-adic cells.

## 4. Two-spectrum Hadamard structure survives the repair

The level uncertainty on overlapping prime powers does not change the structural fact: after a legal one-side factorable-modulus Kuznetsov transform, the plus and minus blocks live in two independently moving spectral families determined by `s_+` and `s_-`, while still sharing the same `q,r,d,k`.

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

The coefficient `Omega` inherits the two balanced coefficient arrays, localizers and gcd data; it is not free.

The same material `k` occurs in both Fourier sequences. Separate positivity/Cauchy spends exactly this Hadamard covariance and returns the coefficient-blind energy.

## 5. Exact missing norm

The safest theorem target remains the hostile-certified geometric energy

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

A product-spectral proof would need the corresponding Hadamard norm

\[
\boxed{
\mathcal H=\sum_{d,k}|\mathscr B_{off}(d,k)|^2
\ll P^{11/2-2\delta+o(1)}.
}
\tag{5.2}
\]

Opening the k-square yields the four-Fourier-coefficient Gram

\[
\boxed{
\sum_k
\rho_{f_+}(k)\overline{\rho_{f_-}(k)}
\overline{\rho_{g_+}(k)}\rho_{g_-}(k).
}
\tag{5.3}
\]

The raw/separate-spectrum scale is `P^(6+o(1))`, so the missing covariance gain is

\[
\boxed{P^{1/2+2\delta}}.
\]

This is the exact analytic wall isolated by G665.

## 6. Tested theorem directions

### Generalized PBK / relative-trace local tests
The source-audited current interfaces are one-PGL2 families with prescribed local data. They do not directly sum two independently moving global spectra under the common-k product (4.1). Tensoring two formulas and applying Cauchy is coefficient-blind.

Classification: `no-attachment / theorem-shape mismatch`.

### Rankin--Selberg
For a fixed pair `(f_+,f_-)`, the common-k product is Rankin--Selberg flavored. Form-by-form Rankin--Selberg followed by positive summation over the full moving pair family does not deliver the required pair covariance. What would be needed is a product-family large sieve for these Rankin--Selberg coefficients or an equivalent product-GL2 relative trace formula.

Classification: `no-attachment / pair-family interface missing`.

### Amplification
Separate amplification again selects/controls one side at a time and loses the pair covariance. A true product amplifier is essentially the missing product-spectrum architecture. The late G649 source audit also records that current fixed-modulus non-abelian amplification is numerically below the divisor-sparse selector benchmark before moving-level restoration.

Classification: `shape mismatch first; numerical weakness second`.

### Exceptional spectrum
Improved composite-level exceptional-Maass large sieves can help one spectrum/level. Even deleting every exceptional form leaves the ordinary Maass/holomorphic/Eisenstein two-spectrum Hadamard norm unresolved.

Classification: `not the base bottleneck`.

## 7. Same-b diagonal and signs

The same-b diagonal remains

\[
P^{5+o(1)}=o(P^{11/2-2\delta})
\]
for fixed `delta<1/4`.

Thus the desired theorem is allowed a natural diagonal; the missing gain is off-diagonal.

No physical Mobius/kappa/root-number sign is reused after the energy has become positive.

## 8. Route309 audit

Route309 is qualitatively right:

- the hard top conductor leads to two moving spectra of size about `P`;
- the common `q,r,d,k` must survive;
- the missing object is a Hadamard/product-spectrum large sieve;
- the target remains `P^(11/2-2delta)`.

G665 repairs the implementation wording:

1. first reduce the DFI phase to exact conductor `q_s=q/(q,rs)`;
2. on ABL-coprime normalized cells the level is `s q_s` and reaches `P^(1+o(1))` in the critical top sector;
3. overlapping prime-power cells need a separate local conductor/cusp calculation and must not be silently assigned the same exact level.

This repair does not change the I30 theorem wall.

## 9. Final verdict

**PASS WITH LOCAL-CONDUCTOR PRECISION REPAIR; NO CURRENT THEOREM CLOSES.**

The moving-level Hadamard diagnosis survives independently. What is still missing is a product-GL2 / two-spectrum theorem giving `P^(1/2+)` covariance over the raw positive energy while preserving both balanced arrays and common `q,r,d,k`.

The p-adic overlapping-conductor normalization is a secondary source-interface detail that a future spectral implementation must settle explicitly.

I30 remains OPEN. Goldbach remains OPEN.

No Lean/lake command was run. No push was performed. All G665-created files are under `outputs/G665/`.

## Provisional-record guardrail

`MOVING_LEVEL_CHECK.md` is intentionally preserved verbatim as the pre-Route309 independent record. Its blanket sentence assigning `L_s=s q_s` to every gcd cell is **superseded** by the later primary-source hostile check in Sections 3 and 8 above: ABL directly certifies that level only after its coprime normalization, while overlapping p-adic cells still require local conductor/cusp reduction. The provisional file is evidence of independence, not the final maintained theorem statement.

## Durable completion receipt

Frozen `RESULT.md` SHA-256:
`59e8e40138b90c1b9a774b758c19a41dafedbe6d0ca2fda1b02a86bc6b37fb34`.

LWS `child-complete goldbach-g665-260831` returned:
- `durable_task_status`: `completed`
- `completion_ref`: `sha256:59e8e40138b90c1b9a774b758c19a41dafedbe6d0ca2fda1b02a86bc6b37fb34`
- generation `0`
- protocol revision `1`
- legacy state `COMPLETED`.

`MOVING_LEVEL_CHECK.md` remains read-only at SHA-256 `dae3a06cc3e4c4c3085ae09452e173488ad666c5d2723bde2c77ec43bab6082d` and is explicitly provisional/superseded on the general p-adic level claim.

Secret scan: no findings. No Lean/lake command was run. No push was performed.
