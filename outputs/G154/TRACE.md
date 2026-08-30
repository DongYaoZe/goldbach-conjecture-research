# G154 TRACE — hostile audit of the enlarged adaptive subpower cutoff window

Date: 2026-08-29  
Durable child: `goldbach-g154-260829`  
Logical session: `s_f52aceee22a20572cf47d605`  
Session run: `r_30e566fbbc2ab8abda0f0110`

## T00 — new Goal session, durable binding, and write isolation

Started a new Local Shell MCP logical session in Goal mode and created the plan `c03b64d40b26435d9075af6cbeb69c2b`.

From

`D:\Documents\tools\localshell-web-supervisor`

ran the required binding command

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g154-260829 --session-id s_f52aceee22a20572cf47d605
```

which returned

```text
goldbach-g154-260829 session=s_f52aceee22a20572cf47d605
```

All G154-owned writes are restricted to `outputs/G154/`. No Lean/lake command has been used. No push has been performed. No destructive workspace operation has been used.

## T01 — protocol and task packet

Read in full:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`;
- `tasks/G154.md`, SHA-256 `F7FF17D6F847A3AADB52688725E1674BED832CDD0BADB50CE9AE3498ED156F9C`.

The task asks for an independent re-derivation of the full `A_N=log alpha` ledger, an audit of the Route082 Davenport cutoff, tests of the two explicit adaptive cutoffs, mixed transport to `N^(1/3)`, Route065 tax recomputation, a near-optimal cutoff within the audited method, and a statement of what changes for Route070.

## T02 — mandatory project routes read

Read the following project routes directly:

- Route006: `PARENT_ROUTE_006_BV_signed_scalar_criterion.md`;
- Route011: `PARENT_ROUTE_011_high_k_BV_wedge.md`;
- Route061: `PARENT_ROUTE_061_subpower_hyperbola_zero_free_extension.md`;
- both Route064 notes;
- Route065: `PARENT_ROUTE_065_alpha_tradeoff_parity_density.md`;
- Route066: `PARENT_ROUTE_066_full_subpower_infrastructure_candidate.md`;
- Route070: `PARENT_ROUTE_070_preCauchy_additive_product_interface.md`;
- Route080: `PARENT_ROUTE_080_mixed_subpower_one_third_coordinate_bridge.md`;
- Route082: `PARENT_ROUTE_082_subpower_rough_Mobius_Davenport_candidate.md`;
- Route084: `PARENT_ROUTE_084_adaptive_subpower_cutoff_window_candidate.md`.

Key hashes recorded during the run include:

- Route006 `A4373FB07F8B7B0AC1C55A90735ACBFF86681E69F16BDC300034B910F8831650`;
- Route011 `56C910CEE7B10DA3CF75C4914817D32ED3BEB73878B788D5B01AA1AEF37E260C`;
- Route061 `0FE650E62B402D83CC8FD6995CACE5E5C150DB9184B5A9955A16F0279A2BA3D1`;
- Route064 centered kernel `95F3A9DA15C4BC252ED20DD00C7364AFDC3F61E48A181E17D3EE47A192DE6106`;
- Route064 least-prime reduction `58AFDD84F0C20F246AD77D4863B75F860218813983EC88345C2CCABCBAB08278`;
- Route065 `9BFDB069A2AB243E10FC0945BA9B623606EF7B02501C081EE17E83D6E96CF9B3`;
- Route066 `0BF3840E531BF32C6355BA794FF6323E7F4F495C8FB6D83D44ED53F39345752A`;
- Route070 `76B254D71C7012782D40CC8ECB8E776BAE93CC77421C4C1999AEB94C40900968`;
- Route080 `18C525BA6486D9FAB540D8D48D22337401753D3B7AAE1544A9C7943EFC65BCD5`;
- Route082 `89C1E6002E9BF8C0453EB4034C52A3E6589BC9A17ED4C4B4A178487AC9E66F55`.

Route084 changed during the run. An early read saw a different hash; the final reread returned SHA-256 `1548D8F377B4B9E5501FB35B0556AD2F48897B29B48488BB4B5B180A83142671`. G154 audited the final displayed content rather than assuming source immutability.

## T03 — mandatory adversarial audits read

Read both RESULT/TRACE where available for the mandatory audits:

- G106;
- G108;
- G116;
- G119;
- G120;
- G148;
- G150;
- G153 after it appeared during the run.

Also read G151 and G152 because they completed in the same project generation and materially change the correct post-major Route070 statement.

Selected final hashes:

- G108 RESULT `44433DAEFA6F6AB6553936F6F08ED010E6F8BE3592131D77541135D08127345E`;
- G148 RESULT `48F3D36D9ADE78F71C58CB4645923670018BA85B4C6CD35F739BC67D98B342BC`;
- G150 RESULT `912E975D116AA0BCAFD71A74C4695A21F9A141D9DBA7DA86F90357CC3165B003`;
- G150 TRACE `F3ED82995F2B3B4CBD0269001E3BCC5303F331ADFE8DAD47DA3F98C2E26DAD70`;
- G151 RESULT `3DAD7C354E4C93763E7A47A166184FB0490B2243A0F9EF0C41EE5267F3F680E9`;
- G152 RESULT `B6ACD16CDFEC614977427F9343D399354B513EF72424EA06F6D4018146C52981`;
- G153 TRACE `ED9D0BED4B82BC1AA954308E5992EF45BA8267E1F2865A38B1B73AF31F771FAC`;
- current G153 RESULT `B5F1CC8571278A58D475ADBA312E2C5EF4C681EDC58965DAF06AF51AFD3C91BC`.

### G153 source-integrity irregularity

G153 TRACE says that its RESULT was frozen and the durable child completed against

`3406D9A798AF48C243791806597DF4896F5F37B9DC4621980F4269E60C51EEAD`.

The current G153 RESULT has hash

`B5F1CC8571278A58D475ADBA312E2C5EF4C681EDC58965DAF06AF51AFD3C91BC`.

The later RESULT includes an optimized `U log U` Rankin discussion which the earlier TRACE's main range audit did not prove in that form. I therefore treated G153 only as a prompt to check the optimization and rederived it independently in T10 below. No G154 conclusion depends on trusting the stale completion hash.

## T04 — primary Huang--Li / Goldston--Yildirim source checks

Read directly:

`outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`

SHA-256

`9B9A204484EA053EAC27ECA53FF515075FB6C48BF29F7550711CFB2983F8EE4F`.

Relevant source-level facts:

1. Huang--Li quote the Goldston--Yildirim coefficient estimate with error
   \[
   e^{-c\sqrt{\log R}}.
   \]
2. Their Perron proof factors a coefficient series through `1/zeta(s+1)` and shifts using the classical zero-free region.
3. Their S1 expansion has the exact modulus `q=[b^2,d]`, so after a polylogarithmic `b` truncation the maximal modulus is `alpha B^2`.
4. Their raw nonprimitive high-modulus packet has the crude `N/alpha` scale used in the G116 ledger.

I also read the original Goldston--Yildirim 2003 journal PDF in memory from the Integers archive. Page 16, Lemma 2.1, states the coefficient error `r_j(R,k)<<_j exp(-c_1 sqrt(log R))` under `0<=log|k|<<log R`. This confirms both the exponential scale and the fact that the original theorem cannot simply be applied at subpower `R=alpha` with the growing parameter `k=N`. G106's independent contour repair is required.

## T05 — classical Bombieri--Vinogradov check

Cross-checked the exact classical square-root/log-loss form in current primary project source TeX: for every fixed requested saving `A` there is a fixed `B(A)` such that the average discrepancy is controlled for

\[
q\le x^{1/2}/(\log x)^{B(A)}.
\]

This is the exact source of the G116 S1 condition

\[
\alpha B^2\le\sqrt N/L^{\beta(A)}.
\]

No Elliott--Halberstam range is imported into G154.

## T06 — primary Davenport check

Read Ben Green and Terence Tao, *The Möbius function is strongly orthogonal to nilsequences*, arXiv `0807.1736`, primary PDF directly in memory.

Its introduction states equation (1.1)

\[
|\mathbb E_{n\in[N]}\mu(n)e(\alpha n)|\ll_A\log^{-A}N
\]
uniformly for all real `alpha`, and explicitly attributes the linear case to Davenport. This is exactly the complete-Mobius Fourier input used in Route082.

The original Davenport 1937 QJM papers were bibliographically cross-checked in G150/G153; their full OUP text is access-restricted in this environment. No stronger modern exponential-sum estimate is used.

## T07 — independent G116 scale ledger

Set

\[
A=A_N=\log\alpha.
\]

Re-ran every G116 occurrence of the fixed `ell^3` cutoff.

### Coefficients

The common bound is `poly(log R,ell)e^{-c sqrt(log R)}`. At `R=alpha`, one cutoff gives all fixed logarithmic orders iff the displayed bound has

\[
\sqrt A/\ell\to\infty,
\]
i.e. `A/ell^2->infinity`.

### `alpha` crude counts

`alpha L^C=o(N/L^M)` for all fixed `C,M` requires `(L-A)/ell->infinity` at the level of that estimate.

### `K=N/alpha`

`K L^C=o(N/L^M)` for all fixed orders requires `A/ell->infinity`, weaker than the coefficient condition.

### S1 nonprimitive pairs

`E_np,S1<<alpha B L^2` has the same `(L-A)/ell->infinity` requirement after `B=L^{b_M}`.

### S1 BV modulus

`q<=alpha B^2` inside classical maximal BV gives the stronger

\[
(L/2-A)/\ell\to\infty.
\]

### Triangular mean, large x

The general bound is `log(m/x_m)<=A+O(1)`. Since `A<=L` in every relevant regime, it costs one spare fixed logarithmic power and creates no new cutoff condition.

### Triangular mean, small x

G116's literal auxiliary threshold `R0=e^{C_M ell^3}` would produce support `alpha R0` and therefore the hidden condition `(L-A)/ell^3->infinity` if transplanted mechanically.

However the actual coefficient estimate only needs `log R>=C_M ell^2` for each fixed requested order, so one may choose `R_M=e^{C_M ell^2}`. The optimized exceptional-support condition is `(L-A)/ell^2->infinity`.

This distinction is included in RESULT because G154 explicitly asks to identify the first hidden upper/lower bound rather than merely verify Route084's two examples.

### Route011 top blocks

The AP modulus is `dgc^2<=DGC^2`, with `D=N/H<=sqrt N/L^R`; it is independent of the size of the lower `d` cutoff except for interval emptiness. At `D~alpha`, the U/V coefficient endpoints are all at least alpha, the V constants cancel, and `H alpha<N`. No new upper cutoff appears.

## T08 — independent G108 boundary upper condition

G108 proves the exact low-`k` physical support

\[
m\le \alpha^2\sqrt N L^R.
\]

Restoring divisor/logarithmic multiplicity leaves `sqrt N alpha^2 polylog`. To make it arbitrary-log negligible for one cutoff function, the support gap must satisfy

\[
(L/2-2A)/\ell\to\infty.
\]

This is the strongest upper condition in the pre-Davenport infrastructure and implies the S1 BV upper condition with large slack.

Hence the infrastructure compresses to

\[
A/\ell^2\to\infty,
\qquad
(L/2-2A)/\ell\to\infty.
\]

## T09 — Route082 convolution checked coefficientwise

For

\[
a_y(n)=\mu(n)1_{P^-(n)>y},
\qquad
h_y(d)=1_{P^+(d)\le y},
\]
checked at each prime power that

\[
a_y=h_y*\mu.
\]

Thus exactly

\[
A_y(X;\theta)
=
\sum_{d\le X,P^+(d)\le y}
\sum_{m\le X/d}\mu(m)e(dm\theta).
\]

For `d<=sqrt X`, Davenport plus Mertens gives

\[
\ll_B XL^{-B}\log(2y).
\]
Since `log(2y)<=L+O(1)`, this part never determines the subpower upper cutoff; one asks Davenport for one extra fixed logarithm.

## T10 — independent optimization of the Rankin tail

For `d>D=sqrt X`, Rankin with

\[
\delta=\eta/\log(2y),
\qquad
U=\log D/\log(2y)
\]
gives

\[
\sum_{d>D,P^+(d)\le y}\frac1d
\le
\exp(-U\eta)
\prod_{p\le y}(1-p^{-1+\delta})^{-1}.
\]

The shifted finite product satisfies

\[
\prod_{p\le y}(1-p^{-1+\delta})^{-1}
\ll
\log(2y)\exp\{C e^\eta\eta\}.
\]

The exponent to optimize is therefore

\[
-U\eta+O(e^\eta\eta)+O(\log\log y).
\]

Route082 fixes eta, giving the sufficient condition `U/ell->infinity`.

I instead chose

\[
\eta=\tfrac12\log U.
\]
Then the negative term is `-(1/2)U log U`, while the shifted-product cost is only `O(sqrt U log U)`. Hence the tail is

\[
\ll X\log(2y)e^{-cU\log U}.
\]

For `log X~L`, `y<=alpha`, `U~L/A=u`, this gives the all-orders sufficient condition

\[
u\log u/\ell\to\infty.
\]

The same majorant family cannot furnish all arbitrarily large fixed logarithmic powers if `U log U=O(ell)`, because the optimized gain in `U eta-Ce^eta eta` is itself only `O(U log(2+U))`. This is a method-level frontier, not a necessity theorem for the actual arithmetic sum.

## T11 — independent optimization of G150's rough-harmonic Perron contour

G150's fixed deep shift `delta~1/sqrt L` superficially makes `log p<<sqrt L` look necessary. I re-ran the contour for only a requested fixed logarithmic saving.

Use

\[
\delta=\eta/A,
\qquad T=L^{B_M}.
\]

For `p<=alpha`, the finite product costs at most

\[
\log(2p)\exp\{C e^\eta\eta\}.
\]
The left contour gains `exp(-u eta)`. The zero-free region permits the shift as long as `delta<<1/ell`. Under the coefficient lower condition `A/ell^2->infinity` and `eta=(1/2)log u`, this is automatic because

\[
\delta\ell
\ll
\frac{u\log u\,\ell}{L}
=
\frac{u\ell^2}{L}\frac{\log u}{\ell}
\to0.
\]

The optimized Perron exponent is therefore again `-c u log u+O_M(ell)`, proving that the fully recombined large-endpoint G150 rough-harmonic cancellation survives throughout the same joint window.

No claim is made for shallow `X<=p` or fixed rough depth; the G150/G146 quantifier warning remains mandatory.

## T12 — intersection and explicit candidates

Because `u log u/ell->infinity` forces `u->infinity`, it implies `A=o(L)`. Therefore every upper infrastructure condition, including G108's `A<L/4` with arbitrary-log margin, becomes automatic.

The final clean all-orders window is

\[
A/\ell^2\to\infty,
\qquad
u\log u/\ell\to\infty,
\qquad u=L/A.
\]

Checked explicitly:

- `A=L/ell^2`, `u=ell^2`: coefficient ratio `L/ell^4->infinity`; Davenport ratio `2ell logell->infinity`;
- `A=L/(ell log(3ell))`, `u=ell log(3ell)`: coefficient ratio `L/(ell^3 log(3ell))->infinity`; optimized Davenport ratio `log(3ell) log(ell log(3ell))->infinity`.

Both Route084 examples pass.

A finite Python sanity calculation was also run on toy values only to guard against a reversed `log ell` factor. It corroborated the algebra; it is not used as proof.

## T13 — near-frontier cutoff and parity-tax recomputation

Solving the method frontier `u log u~ell` gives `u~ell/logell`. For all-orders slack take

\[
u=(ell/logell)h(ell),\qquad h->infinity.
\]
Then

\[
A=L logell/(ell h).
\]
The coefficient lower bound requires only

\[
h=o(L logell/ell^3),
\]
which leaves huge room for slow `h`.

Route065's scale law is

\[
P(alpha)~(L/A)\log A=u\log A.
\]
For `log h=o(ell)`, `log A~ell`, so

\[
P(alpha)~ell^2h/logell,
\qquad
D(alpha)=u~ell h/logell.
\]

Thus Route084's `ell^2h` formula is correct for its narrower `u=ell h` family but is not near-optimal. For one pre-budgeted fixed saving, `u~C ell/logell` yields tax `~C ell^2/logell`.

## T14 — mixed transport re-audit

Re-read G148 in full.

For the adaptive lower cutoff satisfying the joint window and upper cutoff `alpha1=N^(1/3)`:

- low `k` incidence bound depends only on `d<=alpha1`, giving `N^(5/6)polylog`;
- high `k` is a common dyadic sum of whole physical blocks;
- the fixed-power endpoint uses Route011/G44;
- the adaptive endpoint uses the generalized G116 whole-physical proof; its AP modulus depends on `D`, and its U/V lower endpoints are legal under `A/ell^2->infinity`;
- unequal natural tops and partial `D~alpha` blocks remain legal;
- only `O(log N)` blocks occur.

Thus whole physical transport survives. Restoring the independently controlled adaptive mean/nonprimitive terms gives whole centered transport.

No factor-restricted, least-prime-band, semiprime, Omega, or `c`-band transport is inferred.

## T15 — Route070 conclusion after G151/G152

G151 removes the fully recombined local major, reducing the centered obstruction to a coupled minor scalar. G152 proves long rough-Mobius one-variable Fourier cancellation but shows all separated norm placements lose powers of N.

The theorem-facing hard geometry remains

\[
ab+pcd=N.
\]
It already survives at `c=1`, fixed odd `p`, including `p=3`, where one sees a pointwise two-prime linear correlation. Enlarging the upper allowed `p` cutoff cannot remove a fixed-`p` obstruction.

Therefore G154 changes the density/tuning ledger, not the missing analytic theorem.

## T16 — task-owned files before finalization

Created only:

- `outputs/G154/RESULT.md`;
- `outputs/G154/TRACE.md`.

After the full reread and the one boundary-wording clarification, `RESULT.md` was frozen with SHA-256

`94131AD177EC919CCE71B19867AC0C68EACC6351CC8AFE6D0501C0DB91CFFC05`.

The output directory contains exactly `RESULT.md` and `TRACE.md`. Scoped git status is only `?? outputs/G154/`. A secret scan of the two Markdown files returned no findings. `RESULT.md` will not be modified after this frozen hash.

## T17 — durable completion pending

The exact LWS syntax was checked with `python -m lws child-complete --help`. The completion reference to submit is

`outputs/G154/RESULT.md#sha256=94131AD177EC919CCE71B19867AC0C68EACC6351CC8AFE6D0501C0DB91CFFC05`.

The completion command returned:

- child task: `goldbach-g154-260829`;
- durable status: `completed`;
- generation: `1`;
- protocol revision: `4`;
- completion reference: `outputs/G154/RESULT.md#sha256=94131AD177EC919CCE71B19867AC0C68EACC6351CC8AFE6D0501C0DB91CFFC05`;
- legacy task state: `COMPLETED`.

`RESULT.md` was not modified after the frozen hash. No Lean/lake command was used. No push was performed.
