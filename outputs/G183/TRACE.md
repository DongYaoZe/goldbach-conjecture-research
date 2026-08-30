# G183 TRACE — hostile exponent-LP audit of double-Möbius factorization beyond Bettin–Chandee

## Session / protocol state

- Durable child: `goldbach-g183-260829`
- New logical session: `s_7d1a05fc51c31b27f468a83e`
- Active run: `r_3900d7d12596ace37007f9d4`
- Bound from the LWS repo with:
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g183-260829 --session-id s_7d1a05fc51c31b27f468a83e`
- Goal-mode plan used.
- Project writes confined to `outputs/G183/`.
- No Lean/lake command was run.
- No git push/reset/rebase/clean was run.
- G182 was deliberately not used as a source of conclusions. At the time checked, `outputs/G182` did not yet exist; only its task packet was read after the independent G183 route had already been derived, to ensure the sibling roles were not confused.

## Required local material read

1. `00_RESEARCH_PROTOCOL.md`
2. `tasks/G183.md`
3. `synthesis/PARENT_ROUTE_082_subpower_rough_Mobius_Davenport_candidate.md`
4. `synthesis/PARENT_ROUTE_088_symmetric_Poisson_Bettin_Chandee_candidate.md`
5. `synthesis/PARENT_ROUTE_089_BV_BC_root_bridge_to_high_high_parity.md`
6. `synthesis/PARENT_ROUTE_090_high_high_short_factor_second_moment_target.md`
7. `synthesis/PARENT_ROUTE_091_zero_mode_two_variable_Selberg_kernel_candidate.md`
8. `synthesis/PARENT_ROUTE_092_polylog_product_endpoint_removal_candidate.md`
9. `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`
10. `synthesis/PARENT_ROUTE_094_certified_symmetric_coordinate_phase_diagram.md`
11. `outputs/G152/RESULT.md`, `TRACE.md`
12. `outputs/G153/RESULT.md`, `TRACE.md`
13. `outputs/G165/RESULT.md`, `TRACE.md`
14. `outputs/G166/RESULT.md`, `TRACE.md`
15. `outputs/G167/RESULT.md`, `TRACE.md`
16. `outputs/G168/RESULT.md`, `TRACE.md`
17. `outputs/G169/RESULT.md`, `TRACE.md`
18. `outputs/G161/RESULT.md`, `TRACE.md` and `tasks/G161.md` for the earlier Maynard product-AP audit
19. `outputs/G178/RESULT.md`, `TRACE.md` and `tasks/G178.md` for the direct reciprocal Möbius literature normalization
20. `tasks/G182.md` only after the independent derivation, as sibling-role context.

## Local source hashes recorded at final audit stage

- `00_RESEARCH_PROTOCOL.md` — `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G183.md` — `f715caa2ffa013d4278944dab910748ce64c8870f70e36086fb792c8c0731e6e`
- Route082 — `2217baad4f125e9146a816c48cda363e046691ebb2468a26f8a2936f4ee235e6`
- Route088 — `1aad200d0eb6cd86139c06f3ca44b0bb3731e89cdb2b69de58c492b7bd4ee9f6`
- Route089 — `2362b63ac798318b0e6d64761c437e41111e69d5d93c9619b9f44b3e8bb05a9e`
- Route090 — `7a01b322984d3dd808ff9b10e51e7f050031274813b412c5ed9716b9a79f0f2b`
- Route091 — `adeafb35242af37116d584a7799712590aa0a5a36f1784100329161dbf7fde5f`
- Route092 — `32b9a07c6e2852f4da29eaf68b58e32a6598bef0d98684c9c5a6c75a8e16f4b6`
- Route093 — `128caf4a9645969dd7a3d75da0d3c511c21621f76d4bdf28b82a23435d2419e1`
- Route094 — `c32aa431ffd82800b717d2da38cdb952567312c65ae9a05930904ecf9c703327`
- cached Bettin–Chandee primary TeX `outputs/G55/bettin_chandee_primary.tex` — `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`
- Maynard III primary TeX `outputs/G127/sources/maynard_III/Uniform.tex` — `e7c53eaf47783ec05f6a589a677038831cfd131e17de91e9b8ab81ad87133de1`

## Primary/current theorem inputs audited

### Bettin–Chandee

Cached primary TeX read directly. The trilinear form is

\[
\mathcal B(M,N,A)=\sum_{a,m,n}\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{n}\right),
\]

with arbitrary coefficients, and Theorem `thm:boundTri` gives

\[
\|\alpha\|\|\beta\|\|\nu\|
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}
\left((AMN)^{7/20+\epsilon}(M+N)^{1/4}
 +(AMN)^{3/8+\epsilon}(AN+AM)^{1/8}\right).
\]

The proof outline explicitly begins with Cauchy in one arbitrary coefficient family. This is relevant to the hostile question “does simply splitting a Möbius coefficient create extra cancellation?”: BC sees `L^2` energy unless a genuinely different theorem interface is used.

### Duke–Friedlander–Iwaniec

Primary author-hosted PDF inspected, including the page on which the authors state that their method begins by Cauchy's inequality. The primary theorem has the characteristic older bound

\[
(a+MN)^{3/8}(M+N)^{11/48+\epsilon}
\]

after coefficient norms. The already normalized G165/G166 calculation gives the symmetric endpoint `48/95`, strictly inside BC. A visual PDF page check was made during this audit as required for the PDF source.

### Maynard III

Primary `Uniform.tex` read directly around the definition of Siegel–Walfisz and all relevant Type-II propositions.

Maynard explicitly states that `\alpha_n=\mu(n)` satisfies his Siegel–Walfisz condition.

Main Type II (`prpstn:MainProp`):

\[
QR=x^{1/2+\delta},\quad NM\asymp x,
\]

\[
x^{6\delta}(\log x)^C\le R\le
x^{1/10-3\delta}(\log x)^{-C},
\]

\[
Qx^{2\delta}(\log x)^C\le N\le
x^{1/2-3\delta}(\log x)^{-C}.
\]

Second Type II near `x^{2/5}` also read; its small-factor lower/upper constraints impose the same necessary `\delta<1/90` obstruction for our symmetric post-BC purpose.

Zhang Type II near `x^{1/2}` (`prpstn:Zhang`) is the decisive theorem:

\[
Q_1Q_2=x^{1/2+\delta},\qquad NM\asymp x,
\]

\[
Q_1^7Q_2^{12}<x^{4-10\epsilon},
\]

\[
x^{2\delta+\epsilon}Q_1<N<\frac{x^{1-\epsilon}}{Q_1},
\]

and

\[
\sum_{q_1\sim Q_1}\sup_b
\sum_{q_2\sim Q_2}
\sup_{\substack{a\equiv b\,(q_1)\\(a,q_1q_2)=1}}
\left|\sum_{nm\sim x}\alpha_n\beta_m
\left(1_{nm\equiv a\,(q_1q_2)}-
\frac{1_{(nm,q_1q_2)=1}}{\phi(q_1q_2)}\right)\right|
\ll_A \frac{x}{(\log x)^A}.
\]

The residue compatibility is exactly favorable for the Goldbach residue: for each fixed `q_1`, take `b=N_G mod q_1`; for `q_1q_2`, take the residue `a_res=N_G mod q_1q_2`. If `(N_G,q_1q_2)=1`, then `a_res` is reduced and automatically satisfies `a_res\equiv b mod q_1`.

### Trace-function literature

The direct Möbius reciprocal-sum sources audited in G178 were re-used only after independently checking the normalization target. Their fully restored conclusion is:

- Fouvry–Michel prime region `38m+25n<32`, inside BC;
- Fouvry–Kowalski–Michel 2014 prime region `27m+20n<24`, inside BC;
- general/composite direct Möbius reciprocal estimates in Gong–Jia/Korolev are logarithmic at the decisive high-high scale;
- Korolev's fixed-power theorem is prime-only and has an unspecified absolute saving constant, so it does not cover a complete squarefree shell.

A current source check was also made on Fouvry–Kowalski–Michel–Sawin, *Bilinear forms with trace functions*, arXiv:2511.09459v2 (2025). Its Theorem 1.3 Type-I/II bounds are stated for `gallant and light` sheaves. The source later states that gallant sheaves have rank at least `2`; Section 9.10 treats rank-one kernels separately and says one must decide case-by-case when the resulting sheaves are geometrically trivial. Therefore the rank-one rational additive kernel `x\mapsto e_q(K/x)` from Route088 is not a black-box instance of Theorem 1.3. I did not import its displayed saving into the G183 LP.

## Route088 normalization reconstructed independently

On the primitive `g=1` fixed-share component,

\[
E_{off}=\frac DA\sum_{h\asymp H}\nu_h
\sum_{a\asymp A}\mu(a)\sum_{c\asymp C}\mu(c)
 e(N_Gh\bar c/a),
\qquad H\asymp AC/N_G.
\]

With `A=N_G^\alpha`, `C=N_G^\gamma`, the certified BC exponents are

\[
E_1=\frac3{20}+\frac7{10}(\alpha+\gamma)+\frac14\max(\alpha,\gamma),
\]

\[
E_2=\frac78(\alpha+\gamma)+\frac18\max(\alpha,\gamma).
\]

Equivalently, with `m=max`, `n=min`,

\[
19m+14n<17,\qquad 8m+7n<8.
\]

On `\alpha=\gamma=t`, the first endpoint is `17/33`.

The central audit rule was to reject any split whose apparent saving appeared before restoring `D/A`, `H`, coefficient norms and new family counts.

## Attempted splitting taxonomy

### Attempt A — exact convolution identity `mu=mu*1*mu`

This identity is legal:

\[
(\mu*1)*\mu=\varepsilon*\mu=\mu.
\]

However, a dyadic decomposition necessarily contains both balanced and extreme factor configurations. Favorable Type-II pieces cannot be retained while discarding the compensating pieces. If one regroups all factor variables back into the product, BC sees essentially the original `L^2` coefficient energy (up to divisor/polylog factors), hence no exponent improvement.

A canonical-divisor partition can force a chosen factor length only by introducing a product-dependent partition weight. Once a factor is frozen, the remaining sequence may still be treated as arbitrary, but the frozen factor family must later be summed. This is the fixed-factor obstruction below.

### Attempt B — fixed factor `a=Rn`

This is exact on a divisibility slice. G168's Wright attachment was independently rechecked at the level relevant to G183: for one fixed `R=N_G^rho` there are thin post-BC improvements. But a full dyadic `R`-family is outside Wright's theorem. Even granting only square-root aggregation, the binding exponent becomes `(37t+1)/20`, already `>1` for `t>19/37` and hence throughout the first BC collar.

This is a valid negative example of the user's required “restore every new factor-family count” rule.

### Attempt C — split `c=uv`

The phase becomes

\[
e_a(N_Gh\bar u\bar v).
\]

This does not turn into two independent BC variables. Treating `uv` as one variable returns to the original coefficient norm. Fixing one factor can improve one local length but creates an external polynomial-size factor family. No checked theorem averages that family simultaneously with the varying Route088 modulus.

For fixed prime modulus this is a rank-one bilinear trace-function kernel. The current FKMS 2025 generic theorem is not directly stated for rank-one sheaves; its rank-one section requires a separate degeneracy analysis. In any case a fixed-prime theorem does not include the full varying composite modulus family.

### Attempt D — split both `a=rs`, `c=uv`

The phase is

\[
e\!\left(N_Gh\overline{uv}/(rs)\right).
\]

On squarefree support one may factor the Möbius signs only with the corresponding pairwise coprimality restrictions. CRT and reciprocity move factors between numerator and denominator but leave reciprocal coupling. No checked BC/DFI/trace theorem accepts all four varying polynomial-scale factors plus `h` while retaining both arithmetic coefficient families. Freezing factors recreates the family-restoration loss.

### Attempt E — subpower factor extraction

Legal and cheap under Route082's subpower budget, but incapable of moving a fixed exponent boundary such as `17/33`. It was rejected as irrelevant to the requested fixed-power exponent LP.

### Attempt F — Maynard Main/Second product-AP

Main Type II requires simultaneously

\[
R\ge x^{6\delta},\qquad R\le x^{1/10-3\delta},
\]

so `9delta<1/10`, i.e. `delta<1/90`. Therefore its modulus exponent is `<23/45=0.51111...`, already below `17/33`.

The second near-`x^{2/5}` proposition has the same necessary obstruction from its lower/upper small-factor range. It cannot create the desired symmetric post-BC region.

### Attempt G — Maynard Zhang product-AP before Poisson

This was the surviving loophole and became the positive result.

## Exact Maynard Zhang derivation

Use `X\asymp N_G` as local product scale. Take

\[
A=X^\alpha,\quad C=X^\gamma,\quad D=X^{1-\gamma}.
\]

Before Poisson,

\[
cd\equiv N_G\pmod a,
\qquad b=(N_G-cd)/a.
\]

Restrict to `(a,N_G)=1`. Then the residue is reduced.

Choose an eligible modulus factorization

\[
a=q_1q_2,\quad Q_1=X^\rho,\quad Q_2=X^{\alpha-\rho}.
\]

Set the Maynard Siegel–Walfisz factor equal to `c`, so its exponent is `gamma`. Since the modulus exponent is `alpha=1/2+delta`, the theorem conditions, ignoring a fixed arbitrarily small epsilon, are

1. factorability/determinant:
   \[
   7\rho+12(\alpha-\rho)<4,
   \]
   hence
   \[
   12\alpha-5\rho<4;
   \]
2. lower SW length:
   \[
   \gamma>\rho+2\delta=\rho+2\alpha-1;
   \]
3. upper SW length:
   \[
   \gamma<1-\rho.
   \]

Thus

\[
\rho>\frac{12\alpha-4}{5},
\]

and

\[
\rho<\min(\gamma-2\alpha+1,1-\gamma).
\]

Elimination gives

\[
22\alpha-5\gamma<9,
\qquad
12\alpha+5\gamma<9.
\]

Swapping the two long coordinates gives

\[
22\gamma-5\alpha<9,
\qquad
12\gamma+5\alpha<9.
\]

On the diagonal both become `17t<9`, hence `t<9/17`.

## Exact epsilon margin

Maynard's actual factor condition is

\[
12\alpha-5\rho<4-10\epsilon,
\]

and the SW range is

\[
\rho+2\alpha-1+\epsilon<\gamma<1-\rho-\epsilon.
\]

Strict membership in the epsilon-free corridor therefore permits some fixed epsilon. On the diagonal elimination gives

\[
17t<9-15\epsilon.
\]

So every compact `t<9/17` is legal.

## Rational witness checked by exact arithmetic

Chosen point:

\[
t=21/40,\quad \rho=37/80,
\quad \delta=1/40,
\quad q_2\text{-exponent}=1/16.
\]

Factor inequality:

\[
7(37/80)+12(1/16)=319/80=4-1/80.
\]

SW lower/upper:

\[
41/80<42/80<43/80.
\]

Thus any `epsilon<1/800` works for the determinant condition, and the SW margins are larger.

BC check:

\[
E_{BC,1}=813/800>1,
\qquad E_{BC,2}=63/64<1.
\]

So this is strictly outside the BC polygon.

The exact symmetric endpoint gap is

\[
9/17-17/33=8/561.
\]

## Exhaustive grid / LP sanity check

A read-only local Python calculation (temporary script outside the project output tree) independently evaluated the inequalities on a `0.001` grid for `alpha,gamma in [0.500,0.550]`.

Results:

- 1546 grid points lay in the oriented Maynard-Zhang union but outside BC.
- maximum symmetric grid point found was `t=0.529`, consistent with exact `9/17=0.529411...`.
- at `alpha=21/40`, the exact allowed gamma interval is
  \[
  51/100<\gamma<27/50,
  \]
  of width `3/100`.
- the Maynard Main/Second necessary maximum modulus exponent was independently checked as `23/45=0.51111...`, below BC's symmetric endpoint.

The grid was only a sanity check; the proof of the corridor is the exact linear elimination above.

## Coefficient, smoothing and norm ledger for the positive route

- Möbius/SW coefficient: `mu(c)`, modulus at most `1`; Maynard explicitly certifies `mu` as Siegel–Walfisz.
- `log d`: normalize by `log X`, becoming bounded/divisor-bounded; restore one `log X` afterward.
- `log b`: use `log b=log(N_G-cd)-log a` in the fixed-share interior. `log a=O(log X)` is an outer modulus weight; the smooth `cd`-dependent factor is separated by Mellin/partial summation with polylog cost.
- Smooth packet weights: fixed Sobolev/smooth dyadic weights admit standard separation at polylog cost.
- Möbius sign `mu(a)`: discarded by absolute value. This is important: the positive theorem does **not** exploit both Möbius signs. It exploits the factorability of the modulus plus the SW property of the other Möbius sequence.
- `q_1,q_2` family count: already inside Maynard's `L^1` discrepancy theorem. No extra multiplication is legal or needed afterward.
- multiple factorizations of one modulus: choose one canonical pair for the target subset; the theorem's sum over all pairs is only larger.
- gcd: positive claim restricted to `(a,N_G)=1`; then the progression residue is reduced and `g=(a,c)=1` automatically on solutions.
- zero/principal term: retained. Maynard controls only the centered progression discrepancy.
- Poisson `D/A` and `H`: not separately present because the theorem is applied pre-Poisson to the complete discrepancy. Fourier expansion of that discrepancy would contain all nonzero modes with their correct normalization already included.
- target scale: Maynard supplies `X/(log X)^A` for arbitrary `A`; choose `A` large enough to absorb log weights, smoothing and dyadic decompositions, yielding `o(X/log X)`.

## Why the positive result is only an arithmetic subsector

At the symmetric witness the convenient factors are roughly

\[
q_1=X^{37/80},\qquad q_2=X^{1/16}.
\]

A prime modulus has no such factor. Many composites also have no divisor in the required dyadic band. The reverse orientation only helps if `c` is factorable in its corresponding band. Therefore there is a nonempty residual in which neither long divisor has a theorem-compatible factorization.

The theorem also needs a reduced residue; nonreduced gcd layers were not silently absorbed.

Route093's rule was applied: control of a factorable arithmetic subsector does not authorize deletion of the complete smooth shell or its whole local zero mode.

## Current trace-function cross-check

The 2025 FKMS primary HTML source was checked because it could superficially look like a new post-G178 Type-II input. Its Theorem 1.3 indeed gives strong bilinear Type-I/II estimates for general trace functions in its `gallant/light` class, but the source's own rank-one discussion prevents a direct citation for the rational additive reciprocal kernel. Rank-one requires a dedicated degeneracy analysis; no such ready-made theorem for the full Route088 varying-modulus packet was found. Consequently no extra exponent polygon was credited.

## Final interpretation

The hostile audit changed the expected dichotomy:

- `complete shell`: no improvement over Route094 BC was certified;
- `factorable primitive arithmetic subsector`: a real post-BC improvement exists and is stronger than the earlier G161 concrete `.501` example;
- diagonal factorable range: `17/33<t<9/17` is rigorously theorem-facing for the centered discrepancy;
- residual obstruction: inconvenient modulus anatomy + nonreduced layers + retained principal/zero modes.

Thus the blanket “all double-Möbius splits fail past BC” claim is false, but the stronger statement “current checked inputs do not yet enlarge the **complete shell** past BC” survives.

## Files written

Only:

- `outputs/G183/TRACE.md`
- `outputs/G183/RESULT.md`

## Final validation

- `git diff --check -- outputs/G183` passed with no diagnostics.
- `secret_scan` on `outputs/G183/*.md` returned no findings.
- Final `RESULT.md` SHA-256:
  `0114ac8996edde23da74c91014ccfd6bb4e21cbdb8da1b393028bbb40373dd36`
- Durable child completion succeeded: `goldbach-g183-260829` has `durable_task_status=completed`, generation `1`, protocol revision `4`, with completion reference `sha256:0114ac8996edde23da74c91014ccfd6bb4e21cbdb8da1b393028bbb40373dd36`.
