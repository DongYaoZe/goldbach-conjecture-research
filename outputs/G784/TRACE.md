# G784 TRACE — H4 matched long exceptional actual-conductor contour theorem

Date: 2026-09-01  
Durable logical session: `s_ac07348adf592721281bd458`

## 0. Scope and protocol

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G784.md` before substantive work. G784 is not STRICT BLIND. Only frozen/hash-validated sibling outputs are used as certified project evidence. No target averaging is introduced. No Lean/lake command is used. No push is performed. All writes are confined to `outputs/G784`.

Task: start from G732's repaired long exceptional residue `G_C(beta_*)/L'(beta_*,chi_*)`, replace the global synchronization cutoff by the actual primitive exceptional conductor `q_*`, and determine a rowwise physical long-`v` contour corridor giving a fixed logarithmic remainder.

## 1. Certified project inputs

### G732

Read frozen `outputs/G732/RESULT.md`, verified read-only and SHA-256

`21AB2B62A68B8891E43F697C8119D390AF3631E4F0F7952ECE7AABCC64D34258`.

Imported exact facts:

- matched branch `xi=eta=chi_*`, with `q_*/(q_*,c_h) in {1,2}`;
- exact sign `mu(hv)mu(g_h)=mu(v)mu(t_h)`;
- target-coprime series `F_C(s)=G_C(s)/L(s,chi_*)`;
- corrected residue `G_C(beta_*)/L'(beta_*,chi_*)`;
- `G_C(beta_*)>0`;
- primary-source bound `1/L'(beta_*,chi_*)<<1`;
- physical `log V=O_A((loglog N)^4)`;
- global-cutoff width `1/log T` is too narrow;
- G732 candidate standard actual-conductor criterion `log V >> ell log(q_*H)`, giving only an `ell^3` maximum-conductor design frontier.

### G735 / Route357 / Route278 / G716

Read frozen G735 RESULT, verified SHA-256

`706AA72EA527BB782D3DF9E5C417A4D11BD38AD5561BBA56612D608EC4499832`.

This identified the current explicit Deuring--Heilbronn source and showed how it is used after a common-modulus embedding. G784 noticed a sharper attachment for the present task: for the third contour we need only zeros of the **same exceptional primitive L-function**, so the theorem can be applied at modulus `q_*` itself.

Read/checked hostile G716 (`C6F9858...E265371`), Route357 (`830CFB...EFA27E0`), and Route278 (`38E4D8...98B312A`) for label/sign, global conductor/depth, and material physical-`tau` scales.

## 2. Primary sources read directly

### Benli--Goel--Twiss--Zaman current v3

Downloaded the current arXiv source archive directly into

`outputs/G784/sources/benli_goel_twiss_zaman_2410.06082.tar`

SHA-256

`F619F61AD7A9EC4F21CEE3EE462E17646C48994740B2B089EB5CACAFD9E83E0C`.

Extracted `main-arxiv-v3.tex`, SHA-256

`01059A1A6BAADF97F740F2DFDF5651B4ADD5A796F35C38AC7484EBDAD4B4012F`.

Directly checked Corollary 1.1: for `q>400000`, `T>=4`, if the Dirichlet product modulo `q` has a real zero `beta_1>1-1/(10logq)`, every other zero `rho=beta+i gamma`, `beta>1/2`, `|gamma|<=T`, satisfies the explicit repulsion formula with constants

`c1=10, c2=1, c3=107, c4=1/16`.

Also directly checked the primitive-character Phragmen--Lindelof lemma and the explicit convexity input used by the paper.

### Tao--Teräväinen local Siegel source

Copied/read `outputs/G784/sources/tt_sieve.tex`, SHA-256

`C5D099FA00638E27E4AD3AD6702EE328322E36E5BE392539953BD447E99B2D93`.

Lines around the local Siegel lemma explicitly give `L'/L=1/(s-beta)+O(log q)`, `L(s)>>|s-beta|` near the exceptional zero, and hence `1/L'(beta)<<1`.

### Ford--Maynard--Tao Landau--Page

Copied/read `outputs/G784/sources/ford_maynard_tao_1511.04468.txt`, SHA-256

`91CB1390B7C85026C973D27BF1CA890029E0C9D3B94EA05565F6295069398803`.

Used for ordinary exceptional uniqueness/background and the lower bound on the exceptional conductor at the synchronized cutoff.

## 3. Actual-conductor DH substitution

Set `L=log N`, `ell=log L`, `delta_*=1-beta_*`, and choose Mellin height `H=L^D`.

With

`D_*=10 log q_* + log(2H)+107`,

Route357/G732 give `D_*=O_A(sqrt L)` and `delta_*<<L^{-73/100}`. Therefore

`delta_* D_* <<_A L^{-23/100}`.

This verifies the near-one hypothesis at actual modulus `q_*` for sufficiently large N. Applying the current DH corollary at q=q_* shows every other zero of L(s,chi_*) to height 2H is left of

`1-eta_*`,

where

`eta_*=log(1/(16 delta_* D_*))/D_* >>_A ell/D_*`.

This was the central new source attachment.

## 4. First attempted shift and repair

Initial thought: take `Delta=min(1/ell,eta_*)`. Hostile check found this can be too large when the Siegel zero is extremely close to 1. If `eta_*` is large while `log q_*` is near its global upper range, moving by `1/ell` makes a convexity upper bound cost roughly `exp(log q_*/ell)`, which is not a fixed power of `L`.

Repair: cap the displacement also by the actual analytic conductor scale. Since `eta_*>>ell/D_*`, take instead

`Delta_*=c0 min(1/ell,ell/D_*)`.

Then both `20Delta_*<eta_*` and `Delta_* log(q_*H)=O(ell)` hold. This repair is essential and is included in final RESULT.

## 5. Target-coprime Euler factor audit

For `Re(s)>=1-20Delta_*`, have `epsilon=1-Re(s)=O(1/ell)`.

Bound

`|G_C(s)| <= product_{p|C}(1-p^{-1+epsilon})^{-1}`.

Split p|C at `L^2`.

- Small p: `p^epsilon<=exp(O(1))`, so log product is bounded by the crude harmonic sum `O(sum_{n<=L^2}1/n)=O(ell)`; no prime-distribution theorem is needed.
- Large p: at most `L/(2ell)` such prime factors because C<=N, and each contributes O(L^-2), hence total o(1).

Conclusion: `G_C(s)<=L^{O(1)}` uniformly in the fixed target on the entire usable strip; this fixed-polylog cost is sufficient for the contour theorem.

## 6. Reciprocal L argument

Define `M_*(s)=L(s,chi_*)/(s-beta_*)`, filling the removable value by `L'(beta_*)`. DH says M_* is zero-free in the enlarged rectangle.

Direct primary Phragmen--Lindelof plus `Delta_*log(q_*H)=O(ell)` gives `|L|<=L^{O(1)}` there. Cauchy gives `|M_*|<=L^{O(1)}`.

For each height t, anchor at `s_R=1+4Delta_*+it`. Absolute convergence gives `1/|L(s_R)|<=zeta(1+4Delta_*)<<Delta_*^-1`; hence `1/|M_*(s_R)|<=L^{O(1)}`.

Because log M_* is analytic on a fixed-ratio disk joining s_R to s_L=1-Delta_*+it, apply Harnack/Borel--Caratheodory to `B ell-Re log M_*` to propagate the lower bound. This yields `1/|M_*(s_L)|<=L^{O(1)}`. Since `delta_*=o(Delta_*)`, get `1/|L(s_L)|<=L^{O(1)}`.

No global H4 correlation theorem is smuggled into this step: it is a one-complex-variable lemma for the actual exceptional L-function.

## 7. Localized Mellin deformation

For a smooth physical row J(v), supported v~V, assume fixed-order derivative L1 seminorms `<=S_J V L^{B_J}`. Repeated integration by parts gives Mellin decay `Jhat(s)<<S_J L^{B_J}V^sigma(1+|t|)^-K`.

Use inversion on `sigma0=1+1/logV`, truncate at H=L^D, and move to `sigma1=1-Delta_*`.

Only beta_* is crossed. Residue is exactly `G_C(beta_*)/L'(beta_*) * Jhat(beta_*)`.

Left vertical is `<< S_J V^{1-Delta_*} L^B`; since delta_*=o(Delta_*), this is `S_J V^{beta_*} L^B exp(-Delta_*logV/2)`.

Horizontal and tail pieces are killed by fixed-order Mellin decay after choosing fixed K,D sufficiently large.

Hence fixed log L^-A follows from `Delta_*logV >= C ell`, i.e.

`logV >= C_A max(ell^2,D_*)`,

which simplifies to

`logV >= C_A(ell^2+log q_*)`

because logH=D ell is lower order than ell^2.

## 8. Shifted numerator repair

G732 left `L'(beta_*-2i tau)` uncontrolled. For material `|tau|<=L^{D_tau}`, take a Cauchy circle of radius c/log(3q_*(2+|tau|)). The directly read primitive Phragmen bound is polynomial on that circle, so Cauchy yields

`|L'(beta_*-2i tau)|<=L^{O(1)}`.

Combined with `1/L'(beta_*)<<1`, all derivative ratios in the corrected matched double/triple residue are fixed-polylog scalars. This does not cancel the main, but it prevents this numerator from invalidating the rowwise fixed-log budget.

## 9. Final frontier

The physical maximum is only `logV=O_A(ell^4)`. Thus the proved actual-conductor contour can cover at most `log q_*=O_A(ell^4)` and only rows satisfying the lower-length inequality. The global synchronized family allows much larger `logq_*~sqrt L`, so high conductor survives.

Inside the corridor: extract corrected residue, delete remainder by any requested fixed log.
Outside: keep explicit localized long sum / exceptional main. Short v remains finite and untouched.

Goldbach and H4 remain OPEN.


## 10. Final source/version and pre-freeze validation

The arXiv abstract/history was rechecked online on 2026-09-01: `2410.06082` is currently **v3**, last revised **2026-01-08**. This agrees with the directly downloaded source member `main-arxiv-v3.tex`. The positive result uses Corollary 1.1 and the primitive-character Phragmen--Lindelof lemma actually present in that v3 source.

The diagnostic helper was extended to assert source hashes/constants. Two diagnostic-only coding mistakes occurred during that extension: an incorrectly quoted TeX substring caused a Python `SyntaxError`, and the next attempt omitted `Path` import. Neither touched `RESULT.md` or changed any mathematical claim. Both were repaired; the final diagnostic run passed all scale, Euler-split, source-constant, and source-hash assertions.

Final pre-freeze checks:

- task-owned files are confined to `outputs/G784/` (RESULT, TRACE, diagnostic checker, and cached primary-source material);
- `git diff --check -- outputs/G784` returned exit 0;
- `git status --short -- outputs/G784` showed only `?? outputs/G784/`;
- strict UTF-8 decoding of RESULT/TRACE/checker passed with no U+FFFD replacement character;
- scoped secret-pattern scan returned `SECRET_SCAN_PASS`;
- `python outputs/G784/check_g784.py` returned final `G784 DIAGNOSTIC PASS` and `PASS cached primary-source constants and hashes`;
- no Lean/lake command was run;
- no push was performed.

The only post-freeze operations permitted on `RESULT.md` are hashing/read-only verification. Durable completion will use the frozen result SHA-256 as its completion reference.

## 11. Freeze and durable completion

`RESULT.md` was set read-only before hashing. Final SHA-256:

```text
47fb100e9492a5f1c9d1354a4916a3477d1771fda474fb5d744a42ab1aff8b4e
```

`outputs/G784/RESULT.sha256` records the same digest. LWS durable completion was invoked with the frozen result path+hash and returned `durable_task_status=completed`, `legacy_task_state=COMPLETED`, generation 0, protocol revision 1. The completion call was re-run idempotently during continuation and returned the same completed record. No browser mutation or prompt replay was needed.
