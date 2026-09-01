# G860 TRACE

Date: 2026-09-01

## Task

`G860 — Unrestricted squarefree Omega(r)=7 after legal Irving repair`.

Objective: assuming a genuinely certified G815-type hard-modulus interface, rerun the G818/G775 unrestricted squarefree seven-prime scale partition, including subpower factors and `O(log^6 N)` entropy; determine the certified interior beta range and whether a full unrestricted endpoint survives without prescribed-window density.

Fixed adversarial even `N` throughout. No target averaging. No Lean/lake. No push. Writes restricted to `outputs/G860`.

---

## 1. Dependency chronology

1. Read `tasks/G860.md` and `00_RESEARCH_PROTOCOL.md`.
2. Verified frozen/hash-valid status of:
   - G775: `4cccbb22bc7ab27fb5b7932af30e2865084793de836b971b8602ebba32d5c329`;
   - G815: `1f1eefde0135d60fc54cc808a6537a4d8d8335046310532979dcaa3cb2b80099`;
   - G818: `2ae7f5193d800badd6132d4a39e58b899e73d06c9f0031e0d19a399215e1c709`;
   - G817: `ef6da458cb8833a00fd5019f82699d3804a4ad25bbf486cd67b390dda513883a`;
   - G816: `2d82c0ac2a75b93abf491e56df239f7e915c9fa065d7eaf02e0c32c2f91cfb06`;
   - G747: `aeb72105248476edf0e7797958b521a4145756a0c97fca6692184ef8b71fa371`;
   - G721: `921b216b9b0b68bca7a15799c535db3a338041b9f7cdac729deb9d73d75d80f4`.
3. Dispatch guardrail for G824/G830:
   - G824 was unfinished at dispatch but had become frozen/hash-valid before G860's dependency gate; hash `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`. It concerns M2 and was not used.
   - G830 still lacked a final `RESULT.sha256`; it was not used positively.
4. G859 was checked only after G860's endpoint ledger had already been independently derived; no `outputs/G859` result existed at that time, so it supplied no evidence.
5. Actual G815 is frozen/hash-valid, but its own result explicitly recommends a fresh hostile integration replay before global route promotion. Therefore G860 treats the task phrase “assuming a genuinely certified G815-type hard-modulus interface” as an explicit conditional assumption rather than silently upgrading G815's project status.

---

## 2. Primary source audit

Primary source read directly:

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372.

Cached primary TeX:

`outputs/G483/sources/irving-src/kloost_paper2.tex`

SHA-256:

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Direct checks:

- Section 3 starts with bounded `alpha_l,beta_m` independent of running modulus `q`.
- Lemma 3.2 uses Cauchy in `q`, then expands the `m` square; the fixed pair coefficient remains outside the reciprocal `q` sum. This confirms the G747 hard-modulus guardrail.
- The Type-I lemma assumes the long coefficient `beta_m=1`.
- Irving's Vaughan reduction takes `U=V<=x^(1/3)`, absorbs divisor-function coefficient growth in the source epsilon, and reduces to Type I with short factor `<=U` and Type II with both factors `>=U`.

A current arXiv status check on 2026-09-01 found the record live; no withdrawal or correction affecting these statements surfaced.

No other external theorem is used positively. The seven-prime shell mass estimate is proved elementarily in G860.

---

## 3. Reconstructed unrestricted one-count

Set

`P=N^beta`, `H=N^(beta-1/2)`, `R=N^lambda`, `lambda=2beta-1`, `G=N^nu`, `nu=3/2-2beta`, so `lambda+nu=1/2`.

For every squarefree `r~R` with `Omega(r)=7`, order the prime factors uniquely:

`r=pi_1...pi_7`, `pi_1<...<pi_7`.

Assign `k_j=floor(log_2 pi_j)`. The cell decomposition is exact and disjoint. For `R<=r<2R`,

`log_2 R-7 < sum k_j < log_2 R+1`.

Thus the sum has only `O(1)` values; fixing six `k_j` and the sum fixes the seventh. Number of cells: `O((log N)^6)`.

This includes `pi_j=N^{o(1)}` and bounded/polylogarithmic prime scales. There is no `7!` multiplicity because the physical prime tuple is canonically ordered.

On squarefree `Omega=7`, `mu(r)=-1`. This sign remains in the physical coefficient until the positive Irving/Cauchy step and is never reused after positivity.

---

## 4. Compatibility with the assumed G815-type interface

The canonical cell selector depends only on `r`, not on hard modulus `n`.

Under the assumed legal hard-`n` separation, after giant-prime Vaughan and Type-II grouping `ell=rs`, multiplying by the cell selector merely changes the modulus-independent arithmetic array `D_h(r,s,m)` to `D_{h,k}(r,s,m)`.

After Stieltjes rectangle truncation and grouping, the theorem-facing pair coefficient

`gamma_{ell,m}^{(k)} = sum_{rs=ell} D_{h,k}(r,s,m)`

is still independent of `n`; fixed-depth representation growth is divisor-bounded. In Type I the selector stays on the grouped short side `ell=rd`, so the long variable remains source-compatible after Abel summation.

Therefore subpower internal prime scales do not alter Irving lengths or its exponent geometry. Only aggregate `r~R` matters.

---

## 5. Interior exponent derivation

For Type II choose `U=N^eta` and smaller synthetic factor `s=N^delta`, with

`eta<=delta<=nu/2`, `theta=lambda+delta`, `L_1=N^theta`, `M_1=N^(1/2-theta)`.

Irving restored powers:

`E1=beta+1/4+theta/2`,
`E2=beta/2+3/4-theta/4`.

Exact margins:

`1-E1=(nu-theta)/2`,
`1-E2=(theta-lambda)/4=delta/4`.

For compact `K subset (9/16,4/7)`, define

`mu_K=min_K(nu/2-lambda)=min_K(7/4-3beta)>0`.

Then

`1-E1>=mu_K/2`, `1-E2>=eta/4`.

Type I with `d<=U=N^eta` has

`E_I<=3beta/2+lambda+eta=7beta/2-1+eta`.

Define

`Delta_K=min_K(2-7beta/2)>0`.

Choose fixed

`0<eta<min(nu_min/3,Delta_K/2)`.

Then `1-E_I>=Delta_K/2`.

Every cell therefore has fixed power saving. Summing `O(L^6)` cells and all fixed-polylog G815/restoration costs leaves a fixed power saving.

Conclusion under the task's certified-interface assumption:

`K compactly contained in (9/16,4/7)` is the certified unrestricted squarefree `Omega(r)=7` range.

At `beta>4/7`, the formal `eta=0` Type-I excess is `(7beta-4)/2>0`, so the architecture is fixed-power supercritical.

At `beta=9/16`, no claim: inherited strict lower boundary.

---

## 6. Endpoint density derivation

At `beta=4/7`, `R=N^(1/7)`.

G817 prescribed windows use residual mass `R L^{-7+o(1)}`. This cannot be transferred to the unrestricted union.

Proved elementary shell bound:

`A_7(R)=#{R<=r<2R: mu^2(r)=1, Omega(r)=7}`

satisfies

`A_7(R) << R (log log R)^6 / log R`.

Proof route:

- Let `p=P^+(r)` and `m=r/p`.
- Then `Omega(m)=6`, squarefree, and `m<=2R^(6/7)`.
- For fixed `m`, `p` lies in `[R/m,2R/m)`, whose lower endpoint is `>>R^(1/7)`.
- Elementary Chebyshev upper bound gives `#p << R/(m log R)`.
- Sum over squarefree six-prime `m`.
- Bound `sum_{Omega(m)=6}1/m <= (1/6!)(sum_{q<=2R}1/q)^6`.
- From Chebyshev `pi(x)<<x/log x` plus partial summation, `sum_{q<=x}1/q<<log log x`.

Thus at endpoint the full residual family supplies only `L^{-1+o(1)}` in the available positive density ledger.

Interpretation: six scale degrees consume six of the seven prescribed-window logarithms. The `O(L^6)` entropy is harmless only while a fixed power saving exists.

---

## 7. Endpoint Type-I/II replay

Give the hard-modulus separation the optimistic G817 fixed-log cost `L^0`.

Set `U=V=L^u`.

Type I source-normalized ledger:

- unrestricted residual: `-1`;
- hard `Lambda(n)` completion: `+1`;
- equality linear restoration: `+3`;
- short-factor first moment: `+u`.

Hence

`e_I(u)=u+3`.

Worst Type-II `W4` ledger:

- unrestricted residual: `-1`;
- equality restoration: `+3`;
- divisor/completion amplitude: `+7/2`;
- hard-`Lambda(n)` Cauchy: `+1/2`;
- giant-prime projector: `-1`;
- critical `S^{-1/4}` at `S=U`: `-u/4`.

Hence

`e_II(u)=5-u/4`.

Balance:

`u+3=5-u/4` -> `u=8/5`.

Best common exponent:

`23/5`.

This equals G817's prescribed endpoint optimum `-7/5` plus the six lost scale/density logs.

Therefore the present positive architecture does not certify `o(N/log N)` for the full unrestricted endpoint. This is a no-promotion statement, not a proof that a future coherent cross-scale method cannot work.

---

## 8. Cleanup and diagnostics

Proper giant-prime powers have exponent

`2beta-1/4`.

Exact-rational diagnostic values:

- beta `9/16`: proper-power exponent `7/8`; Type-I eta room `1/32`;
- beta `17/30`: proper-power exponent `53/60`; Type-I eta room `1/60`;
- beta `4/7`: proper-power exponent `25/28`; Type-I eta room `0`.

At beta `4/7`, `nu/2-lambda=1/28`, so Type II still has a positive first-branch power margin; the endpoint is specifically Type-I/logarithmic.

The principal `1/(n-1)` centering term remains fixed-power negligible. Hard primes `n~P>N^(1/2)` dividing fixed `N` form at most one exceptional modulus in the box. None of these cleanup terms is affected materially by the `L^6` scale entropy.

A private exact-rational checker verified the displayed exponent identities and endpoint optimization; finite computation is diagnostic only.

---

## 9. Final classification

- Canonical ordered factorization / one-count: `proved_lemma`.
- `O(log^6 N)` entropy: `proved_lemma`.
- Subpower prime-factor inclusion: `proved_lemma`.
- Compatibility with a genuinely legal G815-type hard-modulus separation: `proved reduction`, conditional on the task assumption.
- Full unrestricted interior `K subset (9/16,4/7)`: `conditional component theorem` under that certified interface.
- Full unrestricted `beta=4/7`: `open / not certified by current endpoint ledger`.
- Fixed `beta>4/7`: current Type-I architecture fixed-power supercritical.
- Goldbach: OPEN.
