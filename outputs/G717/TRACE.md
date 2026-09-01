# G717 TRACE

Date: 2026-08-31  
Durable child: `goldbach-g717-260831`  
Logical session: `s_42a499bec8102ff74dd92f2d`

## Task

Hostile audit G713/Route366. Verify:

- Schur/Khatri--Rao Gram identity;
- `p^2` rank obstruction;
- failure of one-standard-RS / natural tensor domination;
- `sqrt(w_chi)` weighted character mass;
- as much of the repaired physical/spectral energy ledger as can be reconstructed without inheriting `P^6` blindly;
- exact cells where normalization is power-neutral versus still unpaid.

Only `outputs/G717` was written. No Lean/lake. No push.

## 1. Protocol / binding

Read:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
45bca6d602058b429a333910963f0913fc62dfbbf1e05c3620c201a45e73043a  tasks/G717.md
```

Started durable Goal-mode logical session `s_42a499bec8102ff74dd92f2d` and bound:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g717-260831 --session-id s_42a499bec8102ff74dd92f2d
```

Binding succeeded.

## 2. Frozen/project sources read

G713 was checked as frozen/hash-valid, not treated as provisional:

```text
721b65e86d28c971678a49fa76334901e983c80bb377e1e4eab6ebc745e36098  outputs/G713/RESULT.md
de60b9f415c5b500d6523fcc2d2c3e61edd58fd0c2392e1ad8feab0d00a47a8b  synthesis/PARENT_ROUTE_366_repaired_candidate_I30_Schur_product_Gram.md
```

Ancestry/repaired normalization read:

```text
1d292d84efe357ddaa6f7c65afa79b6887c26b9e17f2e7256ff02b160436629f  synthesis/PARENT_ROUTE_319_hostile_certified_I30_moving_level_Hadamard_interface.md
21fcd83f9a03b0f0bced2ee8bb893504014feb43a276eda10521c2ac6e997941  synthesis/PARENT_ROUTE_344_repaired_candidate_I30_padic_spectral_interface.md
c4a669e680c4f5c2a0c391a7adfe65b69a70259a4f7d2805d2925d3f85a3050a  outputs/G684/RESULT.md
bc970df2f38144a7632f39a87acdca837dcfc96c39d0e6a447759ff8fc276166  outputs/G697/RESULT.md
98a4649086e2b9c0e39d7d5fd6066ab798738d0a9af753445308a73108c4424f  outputs/G702/RESULT.md
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
59e8e40138b90c1b9a774b758c19a41dafedbe6d0ca2fda1b02a86bc6b37fb34  outputs/G665/RESULT.md
4693ea31b7afc84bc9d223139b4e6fb984a00c969221bd011067c44a30454b42  synthesis/PARENT_ROUTE_305_hostile_certified_I30_split_two_spectrum_interface.md
```

Key inherited physical object reconstructed from G649/Route305:

\[
\mathcal C_{d,k}
=\sum_b\Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b),
\]

\[
\mathcal E_{\rm phys}=\sum_{d,k}|\mathcal C_{d,k}|^2.
\]

Physical hostile-certified coordinates:

```text
raw coefficient-blind energy:  P^(6+o(1))
sufficient target:              P^(11/2-2delta+o(1))
same-b diagonal:                P^(5+o(1))
physical missing gain:          P^(1/2+2delta)
```

Important distinction recorded during audit: Route344 repairs the theorem-facing spectral normalization. It does not alter the exact physical geometric energy itself. Thus `P^6` remains a physical coefficient-blind bound, but is not automatically a valid repaired spectral positive-majorant normalization after character/cusp separation.

## 3. Primary Pascadi--Thorner source audit

Direct primary TeX:

```text
4998504f027df388cb17e132caeaee0b86d6f5b534306edd7b2f23fa1f35baeb  outputs/G713/sources/V4_PascadiThorner_LargeSieve.tex
```

Directly inspected:

- `prop:inequality-RS-covers`, lines around 987--1008: two finite moving sets `S1,S2` are genuinely allowed in the PSD pair inequality;
- `thm:large_sieve2`, around 289--298: power-saving large sieve is for one moving family, optional fixed `pi0`;
- `thm:large-sieve-general`, around 1044ff: same one-moving-family/fixed-partner architecture.

Conclusion:

```text
PT two-moving PSD algebra: PASS.
PT product-Gram power-saving theorem for the G717 pair family: NOT PRESENT.
```

## 4. Pair-Gram typing audit

Detected a wording/type issue in G713/Route366.

If `G+` lives on `I` and `G-` on `J`, then `G+ o G-` is not directly defined unless `I=J` and an identification is fixed.

Correct pair-family kernel on `I x J`:

\[
H((i,j),(i',j'))=G_+(i,i')G_-(j,j')=G_+\otimes G_-.
\]

Equivalently lift both kernels to `I x J` and then take their Schur product. Feature rows are `f_i tensor g_j`.

This is the object actually used by G713's rank calculation. Therefore:

```text
substantive Gram statement: PASS
typing/terminology: REPAIR REQUIRED
```

## 5. Exact p^2 obstruction re-derived

At unramified `p^2`, standard RS has only the two partition features `(2)` and `(1,1)`, hence any one standard-RS Gram has rank at most 2.

Explicit one-side feature vectors:

```text
u=(-1,1)
v=(2,1)
```

One-side Gram:

```text
K=[[2,-1],[-1,5]], det(K)=9, rank(K)=2.
```

Pair Gram:

```text
K tensor K, rank=4.
```

PSD order rank lemma rechecked:
if `0<=A<=B`, then `ker(B) subset ker(A)` and hence `rank(A)<=rank(B)`.

Thus one rank-<=2 standard RS Gram cannot dominate this rank-4 pair Gram.

Natural tensor lift also rechecked exactly:

```text
product self p^2 coefficient = 10
tensor-lift self p^2 coefficient = 2
```

So coefficientwise tensor domination fails.

## 6. Route344/G684 local normalization reconstructed

For one repaired side:

\[
v=q/(q,sc),\quad c=hc_0,\quad S=sh,\quad(c_0,v)=1.
\]

For character `chi mod v` with primitive parent conductor `d_chi`:

\[
L_\chi=S d_\chi,
\quad g_\chi=(S,d_\chi),
\quad w_\chi=d_\chi/g_\chi.
\]

Source-normalized geometric packet contains:

\[
A_v(\chi;\alpha)\sqrt{w_\chi}
\sum_{u\bmod g_\chi}^{*}(\text{generalized Kloosterman kernel}),
\]

with Fourier index `k -> w_chi k`.

## 7. Exact weighted Gauss mass derived

Defined:

\[
\mathfrak M(v,S)=\sum_{\chi\bmod v}|A_v(\chi;\alpha)|^2w_\chi.
\]

Prime-power derivation:

- for `p^r`, `r>=2`, imprimitive modulus-level Gauss sums vanish; only primitive conductor `p^r` survives;
- normalized primitive Gauss-square masses sum to 1;
- hence local mass is `p^((r-a)_+)`, `a=v_p(S)`;
- for odd `r=1`, principal character contributes separately and gives
  `(1+p^2(p-2))/(p-1)^2` when `p not| S`, otherwise 1;
- for modulus 2, only the principal character remains, mass 1;
- for `2^r`, `r>=2`, the primitive formula is again `2^((r-a)_+)`.

CRT gives exact global formula from RESULT §5 and therefore

\[
\mathfrak M(v,S)\asymp v/(S,v).
\]

This generalizes G713's prime example.

## 8. Local width cell split

Use `e=v_p(q)`, `M=v_p(S)`, live residual `r=e-M>0`.

On primitive Gauss support:

\[
v_p(w_\chi)=\max(e-2M,0).
\]

Classification:

```text
M=0:            zero-overlap / local ABL-coprime
0<M<e/2:        shallow-overlap WIDTH GAP, w>1
M>=e/2, M<e:   width-one overlap, sqrt(w) neutral
```

This repairs loose “deep overlap polynomial width” wording: true polynomial width is shallow/zero overlap; deep overlap has width one.

## 9. Cusp multiplicity restores the power

Defined the coefficient-square mass after a blind positive separation of both characters and source-cusp labels:

\[
\mathfrak J(v,S)
=\sum_\chi |A_v(\chi;\alpha)|^2w_\chi\varphi(g_\chi).
\]

Prime-power computation:

```text
r>=2, a=0: J_p=p^r
r>=2, a>0: J_p=phi(p^r)
odd r=1: explicit principal correction, still ~p
2-adic r=1: J_2=1
```

Therefore globally

\[
\mathfrak J(v,S)=v^{1+o(1)}.
\]

Interpretation:

```text
shallow overlap: loss visible as width and cusp family;
deep overlap: width becomes 1 but power migrates to moving cusp labels;
ABL-coprime: special source normalization should be used instead of reopening the expensive general-cusp packet.
```

## 10. Primary Drappeau source check

Direct primary TeX:

```text
871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763  outputs/G56/drappeau_src/divtm-siegel.tex
```

Directly inspected `prop:grand-crible`:

\[
(T^2+q_0^{1/2}\mu(\mathfrak a)N^{1+eps})\|a_N\|_2^2,
\qquad
\mu(\mathfrak a)=(W,q/W)/q.
\]

For level `q=S d_chi`, source cusp denominator `W=S`:

\[
\mu(\mathfrak a)=g_\chi/(S d_\chi)=1/(S w_\chi).
\]

With source Fourier length `N~w_chi K`, the N-dependent coefficient becomes

\[
d_\chi^{1/2}\mu(\mathfrak a)N=K\sqrt{d_\chi}/S,
\]

so width cancels from this printed coefficient. This is a real partial source compensation.

It does NOT remove the outside `sqrt(w_chi)` coefficient norm nor provide a large sieve simultaneously over the moving source cusps. Hence it does not close the full normalization ledger.

## 11. Repaired energy conclusion

Certified:

```text
physical E <= P^(6+o(1)) remains true;
physical target remains P^(11/2-2delta+o(1));
physical diagonal remains P^(5+o(1));
physical missing gain remains P^(1/2+2delta).
```

Not certified:

```text
a universal repaired spectral positive majorant with raw norm P^(6+o(1)) on every overlap cell.
```

If one blindly Cauchy-separates both repaired `(chi,u)` packets, each side can pay `v^(1+o(1))`; since `v_+,v_-|q` and `q<=P^(1/2+o(1))`, normalization-only loss can be as large as `P^(1+o(1))`. This was recorded only as a warning envelope, not promoted to an actual `P^7` physical-energy theorem.

Safe at fixed-power level:

```text
v=1;
globally (S,v)=1 ABL-coprime cells already certified by Route319/G665;
v=P^o(1) cells.
```

Width-only safe but not fully source-norm-certified:

```text
M>=e/2 at every live prime (w=1), because cusp-family multiplicity can still be polynomial.
```

Unresolved:

```text
genuine positive-power overlap with (S,v)>1 and v=P^Omega(1), especially shallow 0<M<e/2.
```

## 12. Diagnostics

Created only under `outputs/G717`:

- `checker.py`
- `checker.txt`

Latest checker run:

```text
G717 CHECKER PASS
K= [[2, -1], [-1, 5]] det= 9 pair-rank= 4
tensor comparison product/tensor= 10 2
prime weighted masses: {3: '5/2', 5: '19/4', 7: '41/6', 11: '109/10'}
cell counts: {'abl_zero_overlap': 12, 'width_one_overlap': 36, 'shallow_gap': 30}
```

These are diagnostic checks only; RESULT contains the proofs.

## 13. Final classification

```text
PT two-moving PSD inequality:                  PASS
pair Gram as unqualified G+ Schur G-:          TYPING REPAIR
pair Gram as Cartesian Kronecker/lifted Schur: PASS
p^2 rank obstruction:                          PASS
natural tensor domination:                     FAILS (10>2)
prime sqrt(w) mass:                            PASS and generalized
M(v,S) ~ v/(S,v):                              PROVED
J(v,S)=v^(1+o(1)) after chi+cusp separation:   PROVED GUARDRAIL
physical P^6 energy:                           STILL CERTIFIED
repaired spectral P^6 positive majorant:       NOT GLOBALLY CERTIFIED
overlap joint compensation theorem:            OPEN
I30:                                           OPEN
Goldbach:                                      OPEN
```

No target averaging. No sign reuse after positive norm. No Lean/lake. No push.

## 14. Final freeze / completion

Validation before completion:

```text
checker.py: PASS
git diff --check -- outputs/G717: PASS
secret scan: clean
scoped git status: only outputs/G717 files
RESULT attribute: ReadOnly, Archive
```

Frozen result:

```text
7455f96ad4031eb6bc51883c4ece70b828a16895a93219a585969c245d489063  outputs/G717/RESULT.md
```

Durable completion command succeeded with:

```text
child_task_id: goldbach-g717-260831
durable_task_status: completed
completion_ref: sha256:7455f96ad4031eb6bc51883c4ece70b828a16895a93219a585969c245d489063
protocol_revision: 1
legacy_task_state: COMPLETED
```
