# G212 TRACE

Date: 2026-08-30  
Durable child task: `goldbach-g212-260830`  
Logical session: `s_c9edb5caab36cc863e736fbd`  
Goal run: `r_743379e3112def3706d12651`

## Constraints honored

- Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`
- Project writes restricted to `outputs/G212/`.
- No Lean or lake command run.
- No git push performed.
- Existing dirty/untracked repository state was observed and left untouched.
- Research protocol read before finalizing claims.

## Durable-session setup

Started a NEW Local Shell MCP durable logical session in Goal mode, then bound it from the LWS repository with:

`$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g212-260830 --session-id s_c9edb5caab36cc863e736fbd`

Binding succeeded.

## Required project reads

Read directly:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G212.md`
- `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`
- `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`
- `synthesis/PARENT_ROUTE_098_balanced_semiprime_residual.md`
- `outputs/G183/RESULT.md`
- `outputs/G196/RESULT.md`

Key protocol/route constraints retained:

- partial arithmetic-subsector discrepancy control does not license complete-shell zero-mode deletion (Route093);
- Maynard's Zhang-type proposition reaches the post-BC factorable corridor only when the modulus has the required divisor window (Route097/G183);
- G196 independently certified the window and showed balanced semiprimes remain outside it;
- Route098 identifies balanced semiprime anatomy as a genuine residual and warns against fixed-factor restoration losses.

## Primary/current source reads

### Maynard III

File: `outputs/G127/sources/maynard_III/Uniform.tex`  
SHA-256: `E7C53EAF47783EC05F6A589A677038831CFD131E17DE91E9B8AB81AD87133DE1`

Read Proposition `prpstn:Zhang` directly.  Relevant conditions:

- `Q_1 Q_2 = x^{1/2+delta}`;
- `Q_1^7 Q_2^12 < x^{4-10 eps}`;
- `x^{2delta+eps} Q_1 < N_SW < x^{1-eps}/Q_1`;
- L1 absolute discrepancy over the complete `q_1,q_2` family and supremum over reduced residues.

Independent G212 substitution for `c=rs`, smaller factor exponent `sigma`:

- choose `Q_1=x^{t-sigma}` (large factor), `Q_2=x^sigma`;
- choose SW convolution factor `p` of length `x^t`;
- obtain `sigma < (4-7t)/5 - 2eps` and `sigma > 2t-1+eps`.

This proves the exact centered factor-ratio window used in RESULT.md.

Also tested prime-modulus degeneration:

- `Q_1=p=x^t,Q_2=1` gives lower SW scale `x^{3t-1}`;
- the longest natural factor has length `x^t`, requiring `3t-1<t`, i.e. `t<1/2`;
- hence prime-modulus Maynard cannot enter G212.

### Yang 2026

File: `outputs/G191/sources/recent2.tex`  
SHA-256: `9BB792063F09F3537455C657E1D8BBDF909D3B1DAC479ECD71BE6ACD09B5C86A`

Read directly:

- definition of well-factorable level-Q sequence (lines around 123-127);
- equation (1.2) (lines around 134-142);
- Theorems 1.1 and 1.2 (around lines 166-192);
- fixed-residue dependence `<<_{eps,A,a}`;
- upper-bound well-factorable linear-sieve variants.

Independent G212 mapping:

- `d=r`, exponent `theta=sigma`;
- `q=s`, exponent `t-sigma`;
- `l=b`, exponent `nu=1-t`;
- Yang prime variable = G212 prime `p`.

Since `3/8<nu<1/2`, `L(nu)=1/4+nu=5/4-t` and
`L(theta,nu)=5/4-t-sigma`.
Required q exponent fits with fixed margin:

`(5/4-t-sigma) - (t-sigma) = 5/4-2t > 0`.

The coefficient interface fails for exact prime `s`: at Yang's level, `s` is larger than the square root of the level throughout `sigma<=t/2`, so the equal factorization split in the definition of well-factorability cannot represent a prime-supported sequence.  The theorem is also stated with constants depending on fixed residue `a`, whereas Goldbach uses growing residue `N`.

### Fouvry–Radziwill

File: `literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex`  
SHA-256: `6206814742ED079D75742556D0A214F3E8DB97419AA813D4C0CB4E6ACB052CB7`

Read Corollary 4 directly: for fixed `k>=2`, centered distribution of `Omega(n)=k` for averaged moduli `Q<=x^{17/33-eps}`.  Therefore the semiprime (`k=2`) result stops before every fixed G212 `t>17/33`.

### Wright 2026 / Bettin–Chandee presentation

File: `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`  
SHA-256: `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`

Read Corollary `cor1.1.5` directly.  Its first unbalanced range requires
`N_short <= Q^{-33/28} X^{17/28-eps}`.  Substituting G212 `N_short=X^{1-t}`, `Q=X^t` would require `11+5t<=0`, impossible.  Other displayed ranges require much smaller short factors (`7/90` or `101/630`).

Local Bettin–Chandee arXiv source archive inspected at:
`literature/bettin_chandee_1502.00769_source`.
The archive is compressed; Wright's source contains the theorem presentation used for the direct theorem cross-check.  The project-normalized BC diagonal `t<17/33` was separately cross-checked against G183/G196.

## External freshness check

A short current web search for 2025-2026 semiprime/almost-prime arithmetic-progression results was used only as a freshness check.  It surfaced Lilu Zhao, *On products of primes and almost primes in arithmetic progressions*, Acta Arith. 204 (2022), an existence/product congruence result rather than the averaged centered discrepancy required here.  No claim in RESULT.md depends on this web search.

## Exact arithmetic sanity checks

Used exact Python rational arithmetic (no project writes) to verify:

- at `t=17/33`: `ell=1/33`, `u=13/165`, Maynard width `8/165`;
- at `t=21/40`: `ell=1/20`, `u=13/200`, `t/2=21/80`, width `3/200`;
- at `t=9/17`: `ell=u=1/17`, width zero;
- symbolic width `u-ell=(9-17t)/5`;
- prime-modulus Maynard lower-bound excess at `t=21/40` is `1/20` in exponent;
- Wright condition (i) fails by `109/224` at `t=21/40`;
- Yang reflected level margin at `t=21/40` is `1/5` for representative `sigma=1/20`, `13/200`, and `21/80`;
- generic h-c Fourier/Poisson route has final power exponent `t+1/2`, hence power gap `t-1/2` versus N;
- PNT averaging tuple exponent is exactly 2 and three prime densities versus two physical logarithms leaves `N/log N` after averaging over target N.

## New mathematical findings recorded

1. **Positive:** exact Maynard centered factor-ratio window
   `2t-1 < sigma < (4-7t)/5`.
2. **Exact residual:** low band `sigma<=2t-1`; high/balanced band `sigma>=(4-7t)/5` up to `t/2`.
3. **No-go:** the uncentered physical cell is not uniformly `o(N/log N)`; PNT averaging gives infinitely many even N with main-scale mass for any fixed positive exponent/share box.
4. **Yang near-hit:** exponent conditions cover the whole sigma range after reflected factorization, but exact prime modulus-factor weight is not well-factorable and displayed theorem is not uniform in growing Goldbach residue.
5. **Prime-modulus reciprocal normalization:** generic Fourier cancellation still misses by fixed power `N^{t-1/2}` after restoring p-family and physical logs.
6. **Current AP checks:** FR stops at 17/33; Wright unbalanced ranges do not approach the near-balanced G212 geometry.

## Pre-write repository state

`git status --short` showed extensive pre-existing modified/untracked project state (`00_RESEARCH_PROTOCOL.md`, audit/, claims/, literature/, outputs/, synthesis/, tasks/, etc.).  `outputs/G212` did not exist before this child wrote it.  No pre-existing file outside `outputs/G212` was modified by this child.

## Source hashes recorded before write

- protocol: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- task G212: `60694FE1755ED2E09D147D8D3611D1A2B97EA5A8601186B803039D5E6B4DAAF6`
- Route093: `128CAF4A9645969DD7A3D75DA0D3C511C21621F76D4BDF28B82A23435D2419E1`
- Route097: `A5EE7904585A68E0ED23E218EF095A754C11F65C991B3F99CAB04C56D359347D`
- Route098: `5C4E3EF84C10DF132AEFBD7CAE0467C055885D5E3500A0748383174062198B0D`
- G183 RESULT: `0114AC8996EDDE23DA74C91014CCFD6BB4E21CBDB8DA1B393028BBB40373DD36`
- G196 RESULT: `238C777B43B9C19784837495A8AFF39838A6CDFBCD2C824A24793080E79A8F24`
- Maynard III source: `E7C53EAF47783EC05F6A589A677038831CFD131E17DE91E9B8AB81AD87133DE1`
- Yang source: `9BB792063F09F3537455C657E1D8BBDF909D3B1DAC479ECD71BE6ACD09B5C86A`
- Fouvry–Radziwill source: `6206814742ED079D75742556D0A214F3E8DB97419AA813D4C0CB4E6ACB052CB7`
- Wright source: `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`

Final RESULT hash and durable-completion command are appended after verification.

## Final RESULT identity

- RESULT.md SHA-256: `94EB2832DA46CA17100DA71DE48D347F2C203CFA5D7E40B068C609846F3E7744`
- Durable completion reference: `sha256:94EB2832DA46CA17100DA71DE48D347F2C203CFA5D7E40B068C609846F3E7744`
- Hash computed after final RESULT content/UTF-8 checks; RESULT.md is not modified after this point.

