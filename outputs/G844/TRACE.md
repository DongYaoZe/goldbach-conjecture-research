# G844 TRACE

## Assignment / scope

Task: `tasks/G844.md`

Task SHA-256 at assignment:
`30b02f16912f8a1a85b1ae9d39b67d71f450ea05c50279c820ce2ddb423c9521`

Durable task id:
`goldbach-g844-260901`

Logical session:
`s_6b130dfecae9ced34dba14dd`

User explicitly requested that G844 not occupy parent-line chat slots. No new browser/chat child was opened for this continuation; work was performed in the existing durable session and local workspace.

## Frozen controlling inputs

- G789 RESULT:
  `989979bd465d70243257d2192cb3ddeff76c00affc8aaf83bb5ec9eef071154c`
- G791 RESULT:
  `f122fe5ec4fa21cbfa57915a46a20974c6ef50e68126e166c63e656264c3e453`
- G795 RESULT:
  `5083b371379eb495c50f812d4589d5f67a5e1673adb84d090c9aa593aa438c6c`

## Primary source

Blomer--Pascadi, arXiv:2607.24311,
*Bilinear forms with Kloosterman sums via quadratic characters*.

Cached primary TeX:
`literature/blomer_pascadi_2607.24311/main.tex`

SHA-256:
`77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`

Primary TeX locations inspected:
- balanced theorem: lines 86--126;
- general theorem: lines 1561--1594;
- Pólya--Vinogradov-style theorem: lines 1910--1917.

Current arXiv record rechecked 2026-09-01: same title/authors; initial submission date 2026-07-27.

## Mathematical path

1. Started from G791 centered incidence on a clean unit face.
2. Derived the exact two-dimensional additive Fourier transform
   `K^o(a,b)=S(a,Cb;d)-c_d(a)c_d(b)/phi(d)`.
3. Derived exact bilinear reconstruction with full DFT vectors.
4. Factored the matrix as `F P0 G^*` and proved `F^*F=G^*G=dI`, yielding flat nonzero singular spectrum exactly equal to `d`.
5. Checked the G789 descendant dictionary: after fixing exact mask/descendant variables, the active modulus state has the same unit-centered kernel with `C=N_A*(vg ell)^(-1)`.
6. Audited one-prime completion: it gives an incomplete reciprocal sum; completing the remaining prime reproduces the full 2D DFT. Semiprime-only and j-only transforms do not yield a direct BP complete-S form.
7. Corrected a tentative thought that smooth dyadic support might localize the prime DFT to width `d/P`: prime support/arbitrary prime coefficients invalidate ordinary smooth Fourier decay. The full-vector warning in G791 is essential.
8. Quantified positive frequency-block restoration:
   - balanced BP, G791 block `L=P`: deficit `d^(11/18-beta/3)>=d^(5/12)`;
   - general unbalanced BP: any genuinely power-saving block restored positively gives net loss `>d^(5/12)` from the mandatory `M^(1/2)N^(1/6)+M^(1/6)N^(1/2)` term;
   - BP Pólya--Vinogradov alternative: the mandatory `(MN)^(1/2)/d^(3/4)` term plus positive restoration gives exactly `d^(1/4)` loss.
9. Recorded the independent cross-modulus obstruction: BP is fixed-modulus and a modulus-by-modulus absolute application spends the physical `mu(d)` sign.

## Diagnostic checker

`outputs/G844/CHECKER.py`

The first run failed only because the Local Shell Python did not have NumPy installed. The checker was immediately repaired to use the exact polynomial spectral certificate `K K^* K=d^2K` and Frobenius multiplicity instead of numerical SVD. No mathematical formula was changed by this repair.

Final diagnostic output before freeze is recorded during validation.

## Interpretation boundary

The no-go is scoped to direct use of the currently stated fixed-modulus Blomer--Pascadi bounds followed by positive restoration of the exact full Fourier vectors. It is not a lower bound for the true G791 packet and does not rule out a new cross-block/cross-modulus theorem exploiting the actual prime vectors and `mu(d)` before positivity.

M2 remains OPEN. Binary Goldbach remains OPEN.

## Final freeze / validation evidence

Pre-freeze checker: `ALL_G844_DIAGNOSTICS_PASSED`.
Text hygiene: PASS for RESULT/TRACE/CHECKER.
Scoped `git diff --check`: PASS.
Secret scan on `outputs/G844/**`: no findings.
Frozen RESULT SHA-256:
`1cdc60f71bf29d5738e612eb835fc4e650d6fc8597fd3c936c143f633eec4f94`.
Checker SHA-256 at freeze:
`082214a8073c831e32f6751b50cfe9ac4dff8fcc3a563951884644dbbc43815f`.
RESULT read-only flag verified true. No RESULT edit occurred after freeze.
