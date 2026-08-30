# G430 TRACE — blind direct prefix CRT audit and post-freeze comparison

Date: 2026-08-30
Durable child: `goldbach-g430-260830`
Logical session: `s_bdd90f0613d6267a2f871a6a`
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`

## 0. Execution / scope

A fresh Local Shell Goal session was created and bound to `goldbach-g430-260830`. No Lean/lake command and no push were used. All Goldbach-workspace writes are confined to `outputs/G430`.

The task contained a mandatory blind fence. Before freezing `PROVISIONAL.md`, the forbidden sources G411, G413, Route176, G425/G426, and sibling/integrator material derived from them were not read.

## 1. Blind-stage sources

Read before provisional freeze:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G430.md`
- Route166
- Route167
- G410 RESULT/TRACE
- G412 RESULT/TRACE
- local primary ABL TeX: `literature/assing_blomer_li_2005.13915.tex`
- local primary Bettin--Chandee source archive
- Drappeau arXiv:1504.05549 / author PDF, Theorem 2.1

Blind-stage hashes:

- protocol — `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- G430 task — `4BBEE5EA9343DA3264AE2BDBD2158552D8FB9B5DD2BAEDFE25385154DDEDFD62`
- Route166 — `A80F4758C6315BE6C2CBFAD2C2EC60D64F3FB0275656C61FF6290330F995E778`
- Route167 — `820D3DD93E18838C68C57CA942469D0CFE58A5C74E3417C9BF82BF400595DBAC`
- G410 RESULT — `BFD4EA48FBA8A08663F5E66CE05B83E420E09BB79FDB8D16B6AB02ADCDA8C305`
- G410 TRACE — `586EFECDC4EADD2D96FC43C9AC79EB0D15281A2DBDDD42321C3320680F3F9F4B`
- G412 RESULT — `56A166BAFB0052B78D3067DF6315A0CD82825068967AC5B5AB7C31343E6B6756`
- G412 TRACE — `934335AE251F7675867B8F13B7D315BFB0CA81AA29911EFCE58486BA5701C1E7`
- ABL primary — `5805686CB7BF581FF50DC8BA02893F41D91DE3876DF944AA01827421C3B53A7F`
- Bettin--Chandee primary archive — `2755E3FDBF4F5E12E5EC1763FB3FCFFF2BFC5D5874657E8A105FCE8BC49CBB22`

## 2. Blind derivation milestones

The direct derivation proceeded in this order:

1. decomposed every low prime by its exact membership pattern in `(c,d_1,d_2)`;
2. extracted the pairwise-coprime factors `u,v_1,v_2,c_0,q,delta_1,delta_2`;
3. reduced the physical congruence system after `L=cm`;
4. identified the effective common modulus
   `q=(d1,d2)/(c,d1,d2)`;
5. derived exact compatibility `q|N_*(s1-s2)` with the two prefix target-divisor conditions;
6. derived the full lattice modulus `c*q*delta1*delta2*p1*p2`;
7. derived the exact CRT phase: flat + BC reciprocal determinant + `c0`-periodic term;
8. separated the periodic term by multiplicative characters modulo `c0`;
9. audited Bettin--Chandee theorem variables and derived the conservative `c0^2` fixed-prefix envelope;
10. restored the entire prefix family by explicit weighted prime sums rather than an unpriced `N^{o(1)}` statement;
11. checked principal, zero, diagonal, literal endpoint, and squarefree secondary.

A finite checker was created during the blind phase and run before the provisional freeze. The post-freeze version additionally checks the `s^2` secondary CRT. Current checker:

`outputs/G430/g430_crt_checker.py`

SHA-256:

`88657851EEC88FF6E99C049D88BE170D09F3F85C75A179803759C7B9AAFFD87B`

Current output:

```text
G430 CRT/phase checks PASS: 4000 cases
effective common modulus q=(d1,d2)/(c,d1,d2) verified
full lattice modulus c*q*delta1*delta2*p1*p2 verified
exact phase = flat + reciprocal(det Delta) + c0-periodic term verified
safe BC prefix envelope c0^2 verified from theorem exponents
```

These are algebraic diagnostics only, not finite evidence for Goldbach.

## 3. Mandatory provisional freeze

The blind result was written to

`outputs/G430/PROVISIONAL.md`

and made read-only before any forbidden source was accessed.

Frozen provisional SHA-256:

`4979ADAD96E138D24266AA5D78A18B50AA8AE6ED3144ECCACAF35032A0CC3E47`

No edit to `PROVISIONAL.md` was made after that hash.

## 4. Primary theorem audit

### Bettin--Chandee

Primary source Theorem 1 (`thm:boundTri`) was read directly. It accepts arbitrary dyadic complex coefficient sequences, reciprocal variables with `(m,n)=1`, and fixed nonzero phase parameter. Its following remark permits the smooth flat perturbation used by Route166.

The prefix changes one reciprocal variable and the Poisson-frequency/amplitude scale by at most the fixed factor `c0`. Direct substitution into the theorem gives the conservative `c0^2` envelope recorded in RESULT.

### ABL / Drappeau

ABL Theorem `thm-dr` was read directly. It treats a smooth Kloosterman-fraction family with two smooth variables restricted to fixed congruence classes modulo a common `q`, pays an explicit `q^(3/2)` outside its norm, and permits an unrestricted extra phase integer `a`. The source states that its `a=1` case recovers Drappeau Theorem 2.1 up to q-powers and a corrected last term.

More importantly for the task's literal `q0` language, ABL's spectral setup uses a Dirichlet character of conductor `q0|q`; its Type-II Poisson section has `W=q0 delta1 q1 delta2 q2`, a nonzero determinant divided by `q0`, and a flat + reciprocal + low periodic phase. The primitive conductor of every character in the G430 `c0`-Fourier expansion divides `c0`, giving the requested literal common-conductor normalization after the overlap factors have been removed.

## 5. Endpoint and squarefree guardrails

G412's allowed pre-freeze audit independently agreed on:

- principal effective modulus `d/(c,d)`;
- diagonal modulus `lcm(c,d1,d2)`;
- zero-mode density `1/(lcm(c,d1,d2)p1p2)`;
- exact physical compatibility `(c,d_i)|N` and `(d1,d2)|N(s1-s2)`.

G430 supplied the missing exact off-zero normalization.

For squarefree restoration, G430 does **not** re-run Route166 by replacing `nu` with `2nu`. Instead the exact arithmetic claim is that `(s,c)=1`, so `s|L` implies `L=sL1` with `c|L1`; the `s^2` secondary has the identical prefix architecture. The already-certified Route166 two-level repair is then inherited with no new prefix obstruction.

## 6. Post-freeze unblinding hashes

After the provisional freeze, read:

- Route176 — `2152659AEEBC81C47BF69DF9056DC476E0C36AE5F2711C9C84506C08FDF63063`
- G413 RESULT — `3737248E515A84E57799D4A66CEF816D84B438615F9810455DA1875B7E0B7734`
- G413 TRACE — `EB44551CD2AEE8FA32C4823C05AA3D47D6433E347DBA3D23D2E42DC3AAC285C0`
- G425 PROVISIONAL — `7A0428870DF27DE20F164C3DD61C94CA93427B7E50E6F098BB5386026FA8AB71`
- G425 RESULT — `04E1C178B9074A226F5AF8D31EC847EA5791041884943AC3485B3EB707083E41`
- G425 TRACE — `0C51239AF84FCF116E292DBDF8B34AFFECA2B6E23B90853C8B6A5987B9AFF116`
- G426 RESULT — `78A8D7D1CFE9EEAB0BD1A0DA8F2583CB9C752E53F543942EDF7940F5EE67A0F7`
- Route177 — `A95383668118BC5C7CDBAF3B0A01306E63D9433B664CE72DCC2ECD90A1D36377`
- Route179 — `AD7469F7F9B97E57182EF84C27D8DC26FCD7AF4526FBDCE6783E5A3E288AE6F2`

`outputs/G411` is absent; its task exists, but the current project map records no bound/completed G411 execution.

## 7. Unblinding comparison

No direct mathematical discrepancy was found. Instead, the later line found a stronger structural simplification.

G413 sums the complete size-biased low-prime recursion tree to the first high prime and removes `c|L` before any analytic theorem. G425 independently reproduces that mechanism blind and obtains an end-to-end Route166 PASS. G426 independently verifies the weighted-Möbius BV sublemma on the exact localized macroscopic scale. Route179 therefore promotes the first-high mechanism to hostile-certified status.

Consequently:

- G430's direct prefix theorem is **positive**;
- the old Route167 off-zero prefix gate is **not intrinsic**;
- current Route179 does not need G430 to prove the local extension;
- G430 remains independent evidence that even the literal fixed-depth route was theorem-stable.

## 8. Final residual map

Closed here / by current parent:

- direct fixed-rank prefix CRT gate inside strict Route166 cells;
- complete subpower low end inside compact post-root Route166 cells via Route179;
- literal `(R,2R]` endpoint.

Still open:

- fixed-positive-power first-high cells outside
  `33 alpha + 36 nu < 17`, `alpha + nu < 8/15`;
- Route119 ordinary central exterior;
- H4/H5 residual cores;
- binary Goldbach.

## 9. Finalization state

`RESULT.md` is written after all blind and unblind checks. It must now be frozen read-only, hashed, scope-validated, and used as the durable completion reference. `PROVISIONAL.md` remains frozen at its earlier blind hash.

## 10. Freeze record

Final `RESULT.md` was frozen read-only after all blind/unblind comparisons and validations.

Final RESULT SHA-256:

`0FF652FDC9212A70310AD0FA03496F76ABFE5746C81BB4685635B887253B5802`

The blind `PROVISIONAL.md` remains read-only at:

`4979ADAD96E138D24266AA5D78A18B50AA8AE6ED3144ECCACAF35032A0CC3E47`

No edit to either frozen file is permitted after its recorded hash. Durable completion is the only remaining step.

## 11. Durable completion

`python -m lws child-complete goldbach-g430-260830 --completion-ref sha256:0FF652FDC9212A70310AD0FA03496F76ABFE5746C81BB4685635B887253B5802 --json` succeeded.

Returned status: `durable_task_status = completed`, legacy state `COMPLETED`, generation `0`.
