# G684 TRACE — hostile primary-source audit of Route339 overlap cusp normalization

Date: 2026-08-31  
Durable child: `goldbach-g684-260831`  
Logical session: `s_c97b7b9a9b0bcc1896ff498c`

## 1. Task / protocol

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G684.md`. The task requires an independent hostile audit of G680/Route339, with special attention to:

- every p-adic valuation cell `e=v_p(q)`, `a=v_p(s)`, `f=v_p(c)`;
- exact residual additive conductor;
- the `c=h c0`, `S=sh` absorption;
- the claimed level `L=Sv`;
- cusp width/dilation and singularity;
- generalized-cusp Kloosterman packet;
- source legality for overlapping prime powers;
- any omitted local scalar or family count.

No analytic two-spectrum saving is to be claimed. Fixed adversarial target discipline is retained. No Lean/lake; no push; only `outputs/G684` is writable.

Started a new durable logical session and bound it to `goldbach-g684-260831` before substantive audit work.

## 2. Controlling project inputs

Read independently:

- `outputs/G680/RESULT.md` and `TRACE.md`;
- `synthesis/PARENT_ROUTE_339_candidate_I30_padic_product_spectrum_interface.md`;
- `synthesis/PARENT_ROUTE_319_hostile_certified_I30_moving_level_Hadamard_interface.md`;
- `synthesis/PARENT_ROUTE_305_hostile_certified_I30_split_two_spectrum_interface.md`;
- `outputs/G665/RESULT.md`;
- `outputs/G649/RESULT.md` for the exact DFI/ABL mismatch context.

G680 claims an exact generalized-cusp packet at uniform level `L=Sv` and leaves the two-moving-spectrum covariance open. Route339 promotes only the local interface as a candidate and explicitly requests independent source audit.

## 3. Primary-source audit

### Drappeau source

Read `outputs/G56/drappeau_src/divtm-siegel.tex` directly.

Key literal source formulas checked:

- lines around 358--370: `Gamma_0(q)`, cusp representatives `u/w`, displayed scaling matrix using `[q,w^2]`, and singular-cusp conductor criterion `q/(w,q/w)`;
- lines around 373--383: generalized Kloosterman moduli/double cosets and scaling-matrix translation freedom;
- lines around 420--426: coprime `infinity -> 1/s` identity with outside character;
- lines around 480--490: general-cusp Kuznetsov formula, geometric `1/c` normalization and spectral `sqrt(mn)` normalization;
- lines around 540--548: general-cusp large sieve with `q0^(1/2) mu(a) N` and `mu(a)=(w,q/w)/q`.

### Assing--Blomer--Li source

Read `literature/assing_blomer_li_2005.13915.tex` directly.

Checked the literal coprime spectral setup: in the generalized Kloosterman step, `(s,rq)=1` is imposed and the Kloosterman sums are at level `qrs`. Thus ABL does not itself authorize an overlapping-prime-power substitution; Drappeau's general-cusp framework is the correct source for the G680 repair.

## 4. Independent p-adic derivation

For one prime set

`e=v_p(q)`, `a=v_p(s)`, `f=v_p(c)`, `m=a+f`.

Direct reduction of `e_q(varrho s c)` gives residual exponent

`r=(e-m)_+`.

On `r>0`, absorb `p^f` from `c` into `S`, so `v_p(S)=m` and `c0` is a p-unit. On `r=0`, no absorption is required and `v_p(S)=a`.

Therefore the uniform level `L=Sv` has local exponent `e` on live cells and `a` on dead cells. The formulas for `g=(S,v)` and `w=v/g` follow immediately.

A fresh checker under `outputs/G684/checker.py` verified all `2197` cells `0<=e,a,f<=12` and the character-refined exponent formulas.

## 5. Scaling-matrix source match

Drappeau's standard scaling matrix at cusp `u/S`, level `L=Sv`, becomes

`[[u sqrt(w),0],[S sqrt(w),1/(u sqrt(w))]]`

because `[L,S^2]=S^2w`.

G680's matrix

`[[u sqrt(w),b/sqrt(w)],[S sqrt(w),d/sqrt(w)]]`, `ud-Sb=1`,

is exactly the standard matrix right-multiplied by the upper-unipotent translation with parameter `b/(u w)`. Therefore it is literally source-legal, not merely analogous.

The singularity criterion also passes: characters modulo `v` define multipliers because `v|L`, and their conductors divide `v|S w`.

## 6. Hostile check of packet term count

A potential failure mode was found and then ruled out.

The generalized lower-right coordinate is `Y/sqrt(w)` while the generalized modulus is `S sqrt(w)c0`, so the true integral period for `Y` is `S w c0`, not `S c0`. At first sight this could create a hidden `w`-fold multiplicity missing from G680.

It does not.

The matrix equation gives `Y=c0 d_u-v tau`, hence `Y==c0 d_u (mod v)`. An ordinary Kloosterman variable `y mod S c0` belongs to the cusp `u` exactly when `y==c0 u^{-1} (mod g)`. These two congruences have a unique lift modulo

`lcm(S c0,v)=S w c0`.

Thus the packet remains a genuine term-by-term partition, with no hidden factor `w` in the Kloosterman term count. The new checker verifies this on deep overlap cases.

## 7. First repair: Gauss/character packet

G680 proves the fixed-character identity but the physical DFI phase is additive. Multiplicative Fourier inversion on `(Z/vZ)^*` gives

`e_v(alpha c0) = sum_chi A_v(chi;alpha) bar(chi)(c0)`

with

`A_v(chi;alpha)=bar(chi)(alpha) tau_v(chi)/phi(v)`.

Orthogonality gives exact `sum_chi |A_v|^2=1`. Hence the character family is L2-normalized but cannot be omitted. Naive triangle costs at most `sqrt(phi(v))` per side.

This family must remain coherent with common `q,r,d,k` and with the cusp packet.

## 8. Second repair: source-normalized `sqrt(w)`

The bare Kloosterman identity has no scalar. The source Kuznetsov kernel does.

Set `M=S c0`, `C=M sqrt(w)`. Then

`4pi sqrt(m*w*k)/C = 4pi sqrt(m*k)/M`

but

`1/M = sqrt(w)/C`.

Therefore the literal normalized geometric identity has an outside `sqrt(w)`. On the spectral side the source also has `sqrt(mn)`, with `n=wk`. These normalizations must be retained in the physical coefficient before any global energy exponent is re-used.

This is not a proof of a net `w` loss because the original physical smooth/archimedean weights may compensate it; G680 did not demonstrate such compensation. Thus G684 records a required normalization repair and leaves the global energy re-audit open.

## 9. Stronger character-wise conductor realization

For each `chi mod v`, let `d_chi=cond(chi)` and use its primitive parent `chi*`. Since `c0` is coprime to `v`, the outside factor is unchanged.

The same packet proof works at

`L_chi=S d_chi`, `g_chi=(S,d_chi)`, `w_chi=d_chi/g_chi`.

On a live p-cell with residual exponent `r=e-a-f` and `t=v_p(d_chi)<=r`, the refined level exponent is `a+f+t`, not necessarily `e`; the uniform G680 level is the endpoint `t=r`.

This is the strongest source-legal local interface found in the audit. It also avoids needlessly treating an imprimitive character as having full multiplier modulus `v` in source theorems, though no analytic saving is claimed.

## 10. Diagnostic result

`python outputs/G684/checker.py` returned:

```text
valuation cells 2197
(4, 8, 3, 4, 2, 2, 4)
(8, 4, 3, 4, 1, 2, 8)
(6, 12, 5, 6, 2, 2, 8)
(12, 18, 5, 6, 3, 2, 16)
(9, 27, 4, 9, 3, 6, 12)
(25, 125, 3, 25, 5, 20, 40)
(18, 24, 5, 6, 4, 2, 24)
G684 LOCAL SOURCE-NORMALIZATION DIAGNOSTIC PASS
```

Finite checks are diagnostic only.

## 11. Final mathematical verdict before freeze

- residual conductor: PASS;
- absorption: PASS;
- uniform `Gamma_0(Sv)` legality: PASS;
- width/dilation: PASS;
- singular-cusp condition: PASS;
- packet term partition: PASS;
- hidden `w` term multiplicity: absent;
- full additive-to-character packet: missing from the displayed Route339 interface and must be restored;
- normalized Kuznetsov `sqrt(w)` factor: must be restored;
- character-wise primitive level `S cond(chi)` is stronger than the uniform envelope;
- no analytic two-spectrum covariance saving proved;
- I30 OPEN;
- Goldbach OPEN.

Overall: **REPAIR**.

## 12. Provenance hashes

- protocol: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- task G684: `FF5B8A63350F972D95B028FDA4B55F86E90F97A2A67E82B44C0AC2D4B5AB0F88`
- G680 RESULT: `6D0344836F9804EE795E68D6E0A5B0EB2838B7719C4C67DB9F109D13FEE58721`
- Route339: `53CA00426978BF581138244DBC822264A7C14C66F448CD8F345B9BD586779B3F`
- Route319: `1D292D84EFE357DDAA6F7C65AFA79B6887C26B9E17F2E7256FF02B160436629F`
- ABL primary TeX: `5805686CB7BF581FF50DC8BA02893F41D91DE3876DF944AA01827421C3B53A7F`
- Drappeau primary TeX: `871F1F293D2A72D940E8660804FF000B2A64DE87D0098BA2AAFCB5ECCF69B763`

No Lean/lake command. No push. All created artifacts are under `outputs/G684`.

Final hash/freeze/durable-completion record is appended only after verification.

## 13. Final freeze / verification record

Final verification on 2026-08-31:

- `python outputs/G684/checker.py`: PASS (`2197` p-adic valuation cells plus deep overlap/CRT diagnostics).
- strict UTF-8 decode/control-byte scan: PASS for `RESULT.md`, `TRACE.md`, `checker.py`.
- `git diff --check -- outputs/G684`: PASS.
- scoped Git status: only owned `outputs/G684/` tree is untracked/modified by this child.
- secret scan on `outputs/G684/**`: no findings.
- no Lean/lake; no push.

`RESULT.md` was then frozen read-only. Final SHA-256:

`C4A669E680C4F5C2A0C391A7ADFE65B69A70259A4F7D2805D2925D3F85A3050A`

`RESULT.sha256` contains the same digest, and the digest was rechecked after the read-only transition.

No mathematical content in `RESULT.md` was modified after the hash was taken.

## 14. Durable completion record

Durable completion succeeded without ambiguous replay:

- child task: `goldbach-g684-260831`
- durable task status: `completed`
- legacy task state: `COMPLETED`
- generation: `0`
- protocol revision: `1`
- completion ref: `outputs/G684/RESULT.md#sha256=C4A669E680C4F5C2A0C391A7ADFE65B69A70259A4F7D2805D2925D3F85A3050A`

Final mathematical verdict remains unchanged: Route339 requires the explicit Gauss/character packet and source-normalized `sqrt(w_chi)` factor; the local generalized-cusp geometry itself survives; no analytic two-spectrum saving is proved; I30 and Goldbach remain OPEN.
