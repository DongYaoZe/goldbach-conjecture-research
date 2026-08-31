# G639 TRACE — hostile source/localizer audit of G630 exceptional third-pole functional

Date: 2026-08-31
Durable child: `goldbach-g639-260831`
Local Shell logical session: `s_8428cf940d1f2512f239175b`
Goal plan: `0be74e8e0563497c99dd8b87b5c37d0c`
Write scope: `outputs/G639/` only

## T00 — protocol and durable binding

Read first:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G639.md`, SHA-256 `2afbb7cc97d642c2ee617c6329cb3b9304bb83c1891a4e3db2f8a9d15a4fbaa3`;
- `tasks/G639_PROMPT.txt`, SHA-256 `8f3ff8422815a669fd9841d0cc68624bddebddec7de42418e01aff13fcd0b1db`.

Bound the preregistered durable child successfully:

`goldbach-g639-260831 -> s_8428cf940d1f2512f239175b`.

Fixed adversarial even target throughout. No target averaging. No Lean/lake. No push. No writes outside `outputs/G639`.

## T01 — G630 / Route295 / Route288 state

Read G630 fully:

- `outputs/G630/RESULT.md`, SHA-256 `375b0dcbbd120101ef8e1087c918167df4053895e7baa12a9070b4478a2ba21b`;
- `outputs/G630/TRACE.md`, SHA-256 `728ac6ebb806e25eb5f06914d9fe9104daf89418ef05f5aed523527d8c212d07`.

Read maintained synthesis:

- Route295, SHA-256 `8a0476faf58fbb5394f6bd7f232fc0e6c9c602fbe43b52618adb4d20717995c4`;
- hostile-certified Route288, SHA-256 `cbaca321fa4f357f70b7760badd6e92d9220435c775ac978ef9b03caf30cda89`;
- Route279, SHA-256 `6f1a88dfaf51df7e77e266726d46306a42236dd3f77ba430709cf36a7e1277dc`;
- Route278, SHA-256 `38e4d89bea102da4ed496c7a4a9b89406ee570a193298c2a1eb09937998b312a`;
- Route261, SHA-256 `799db30e92ec56584904115084e312bbe330a7183305c6d9eae002d7911c8426`;
- Route250, SHA-256 `7089255c325322fba4b6a4f85ec207b8d00346c035fcd3800cb95d3894750e34`.

Also read the relevant projector/H4 predecessors G552, G567, G596, G610 and G499 to avoid silently strengthening the inherited localizer or range hypotheses.

## T02 — primary exceptional-character sources

Read the cached source texts directly:

- Guo exceptional-modulus section: `outputs/G610/sources/guo_exceptional_modulus.tex`, SHA-256 `698796585d87045f8316172C642CB84A9A64A307955113E28CFED85300CDEAD2`;
- KMT main-theorem source excerpt: `outputs/G610/sources/kmt_mainthms.tex`, SHA-256 `48AE4146428EB2B6BCB2C9334FC1744DDE4EB3635893857683980BCB011DEBD6`;
- KMT Linnik/exceptional-zero source excerpt: `outputs/G610/sources/kmt_linnik.tex`, SHA-256 `39C229B951DBD2F4757EA78D6164E0685271BCE75AC703633F4633D89C52131A`.

Source conclusions actually imported:

1. the relevant KMT architecture retains one possible exceptional real-character main rather than declaring it error;
2. Guo constructs one possible primitive real exceptional conductor uniformly over its explicitly stated outer KMT family;
3. that family has conductor ceiling `Q_R=e^{R^rho}R^2` and a common near-one Landau--Page window;
4. the possible zero is real/simple/unique in the inherited source range.

No source read here states a three-stage fixed-target H4 contour theorem, nor a uniform localized asymptotic for arbitrary subpower intervals of `mu(v)chi(v)`.

## T03 — exact primitive coordinate and pole algebra

Certified coordinate:

`q=Bu=ga`, `C=gc`, `M=c-an`, `g=(Bu,C)`, `(a,c)=1`.

Route261 exact all-tau collapse:

`P_{Bu}^{(tau)}(gM)=1_{mu^2(g)=1,(M,g)=1} mu(g)g^{-itau}P_1^(tau)(M)`.

Direct factorization gives

`sum chi(M)P_1^(tau)(M)M^-s = -L'(s-itau,chi)/L(s+itau,chi)`.

For a simple real zero `beta0`, denominator pole location and residue are exactly

`s=beta0-itau`,

`-L'(beta0-2itau,chi)/L'(beta0,chi)`.

The outer `mu(n)chi(n)` transform is `1/L(s,chi)` with residue `1/L'(beta0,chi)`.

Classification: exact meromorphic algebra, with existence/simple-zero input from the cited exceptional-character source range. This is not yet a localized H4 remainder theorem.

## T04 — independent 2-adic support rederivation

On `r_g=2`, write `q0=2^nu qodd`, `nu in {2,3}`. Let

`t=v2(Bu)`, `C2=v2(C)`.

`r_g=2` means `v2(c)=nu-1`. Since `c` even and `(a,c)=1`, `a` odd, hence `t<C2` and `v2(g)=t`. Therefore

`t=C2-(nu-1)`.

Squarefree primitive support gives `t<=1`, so necessarily

`C2 in {nu-1,nu}`.

This exactly reproduces G630. No analytical assumption is used.

## T05 — same-character phase and parity

Read G610's repaired primitive conductor-4/8 table directly from its result/source audit.

- conductor 4 surviving factor: `chi(-a)(-1)^(c/2)`;
- conductor 8 surviving factor: `chi(-a)(-1)^(c/4)`.

On `r_g=2`, the exponent is odd, hence

`kappa=-chi(-a)`.

Ran an independent in-memory finite diagnostic over conductor-4/8 rows. Output:

`r=2 kappa mismatches 0 []`.

The finite check is diagnostic only; the exact table gives the proof.

On the full-conductor unit layer, `n` odd. With `c` even and `a` odd, `M=c-an` odd. Therefore the 2-part of `(M,g)=1` is automatic and the row remains compatible with primitive support.

Verdict: PASS.

## T06 — bare `u=hv` factorization and finite Euler nonvanishing

For squarefree `u`, split

`u=hv`, `h=(u,rad C)`, `(v,C)=1`.

Then `g=(Bhv,C)=(Bh,C)=g_h`, so target gcd and primitive target are fixed in `h`. All conductor primes lie in `C` on the coherent branch, hence `(v,q0)=1`, and

`kappa(a_h v,c_h;q0)=-chi(-a_h)chi(v)`.

Thus the bare coefficient is exactly

`A_{2,tau}(h) mu(v)chi(v)`.

The global unlocalized series is therefore

`F_{2,tau}(s)=E_{2,tau}(s)/L(s,chi)`.

The finite h-support factors primewise. Every populated local polynomial has either one nonzero monomial or two unit-modulus coefficients with ratio multiplied by `p^-s`. At real `beta0>0`, reverse triangle inequality gives a positive lower bound `1-p^-beta0`; target Euler corrections are also nonzero. Hence `E(beta0)!=0`.

Verdict: PASS as **bare arithmetic pole anatomy**. Localized dyadic v-sums are a separate problem.

## T07 — exact r=1/r=2 toggle

In the state `v2(C)=nu`, `B` odd, pair odd target-coprime `v` by `u1=v`, `u2=2v`.

Then `g2=2g1`, slopes agree, both Möbius signs flip, while kappa flips once. Including `g^-itau`, bare coefficient ratio is

`-2^-itau`.

After `u^-s`, local factor is

`1-2^(-s-itau)`.

At `s=beta0`, its second term has modulus `2^-beta0<1`; exact zero is impossible for real tau.

Verdict: PASS in exactly this toggle state. This does not identify the full localized H4 weights on the two rows.

## T08 — `(M,g)=1` mask: rederive original-chi coefficient

For `p|g`, `p∤q0`:

1. `p|a`: since `(a,c)=1`, `p∤c`; then `c-an` is never `0 mod p`, so multiplier `1`.
2. `p∤a`, `p|c`: mask is `p∤n`; deleting the p-Euler factor of `1/L(s,chi)` gives original-pole multiplier
   `(1-chi(p)p^-s)^-1`.
3. `p∤ac`: one nonzero residue `n=c/a mod p` is removed. Expand the residue indicator over multiplicative characters mod p. The principal mod-p component contributes original-pole multiplier
   `1 - 1/((p-1)(1-chi(p)p^-s))`.

At beta0 near one all displayed original-chi multipliers are nonzero.

This verifies the arithmetic formulas in G630.

## T09 — source-range defect in the complete mask claim

The same residue-class expansion in T08(3) also creates nonprincipal `psi mod p` and twisted series in the character direction `chi psi`.

G630 says these directions are analytic at beta0 by inherited Landau--Page uniqueness. That requires the induced primitive conductors to belong to a common conductor family for which beta0 lies in the uniqueness window.

The Guo source read in T02 proves this for conductors up to its specified `Q_R=e^{R^rho}R^2`. The H4 source ledger only gives

`p|g <= Bu << BX = N^o(1)`.

`N^o(1)` alone does not imply `q0*p<=Q_R`, nor does it imply that `(1-beta0)log cond(chi psi)` remains inside the same Landau--Page window. No cited primary/project source read in G639 supplies the missing conductor comparison for every p|g.

Therefore:

- the displayed Gamma is certified as the coefficient multiplying the inherited original-chi pole;
- Gamma(beta0) is nonzero;
- but “Gamma is the entire mask exceptional residue” is not certified without an added conductor-range/uniqueness lemma.

This is a source-scope REPAIR, not evidence of cancellation.

## T10 — localizer audit of the first two residues

G630 defines the physical cell kernel with all required supports/endpoints retained. This is the correct theorem-facing object.

The projector pole and outer-n pole are exact global transforms. If legal contours cross them, G630's displayed residue densities are mandatory.

But neither KMT nor Guo proves a statement equating the complete physical H4 cell to those two residues plus arbitrary-log remainder. Thus the localized double-residue formula is a conditional residue formula/theorem interface, not an imported theorem.

Route278 only deletes the complete aggregate at very small and very large tau after actual mixed seminorms are accounted for. It cannot be used to discard one exceptional residue component in isolation.

## T11 — outer-v range audit: decisive third-pole guardrail

Read the physical H4 scales in G499/G552/G567:

`u~X`, `X=N^o(1)`, `B=N^o(1)`, with long/macroscopic n-scale Y.

Under `u=hv`, the moving target-coprime interval has scale

`V~X/h`.

Nothing in the inherited fixed-target packet prevents `h` from sharing essentially all of u. Therefore no uniform lower bound `V->infinity` is available; in particular the structural packet permits very short/bounded V states unless they are separately deleted by a theorem not present in the cited source chain.

This blocks a uniform conversion of the bare global `1/L(s,chi)` pole into a physical continuous beta0-density with arbitrary-log relative error. A bounded finite sum cannot generally admit such an asymptotic solely from the global Euler product.

For larger but still subpower V, a legal contour shift additionally needs reciprocal-L bounds/zero bookkeeping tied to V, q0, tau and the localizer. No KMT/Guo theorem read in G639 supplies this transform.

Hence G630's third-pole display is correctly only a template. Route295 must not promote it to a proved main term.

## T12 — weakest missing theorem isolated

A source-legal successor can take either form.

### Option A: long-v transform plus short-v split

Prove a uniform localized exceptional transform above an explicit lower threshold V_min, including:

- the `1/L'(beta0,chi)` main density;
- actual h/tau/endpoints/localizers;
- exact `(v,C)=1` restriction;
- every auxiliary mask twist in a certified conductor window;
- arbitrary-log remainder at the restored H4 scale.

Then treat V<V_min separately as a finite/short exceptional main or by another cancellation theorem.

### Option B: no third contour

Prove direct arbitrary-log cancellation of the already-explicit localized double-residue functional after the complete signed h,v,tau restoration.

A theorem for only the nonexceptional centered remainder is insufficient.

## T13 — final mathematical classification

- G630 exact r_g=2 2-adic support: PASS.
- G630 exact same-character phase/parity: PASS.
- Bare E/L and finite Euler nonvanishing: PASS.
- Bare r=1/r=2 factor `1-2^-s-itau`: PASS.
- Original-chi mask coefficient: PASS and nonzero.
- Completeness of mask Gamma after auxiliary twists: REPAIR / source-range not established.
- Localized first two pole asymptotic: OPEN; residue formula conditional on legal shifts.
- Uniform third-pole extraction across physical h states: OPEN and not source-legal from the cited inputs.
- H4: OPEN.
- Goldbach: OPEN.

## T14 — files before freeze

Created only:

- `outputs/G639/RESULT.md`;
- `outputs/G639/TRACE.md`.

`RESULT.md` was reread/validated and frozen read-only.

Frozen SHA-256:

`2d967f9c1525249f91a332a61623f86a2a1e130af9a3a6d101c5e69f82809012`.

`RESULT.sha256` contains exactly that digest plus `RESULT.md`. Pre-freeze UTF-8/control inspection, task-scoped `git diff --check`, scoped Git status, and secret scan passed.

Official `child-complete` then succeeded for `goldbach-g639-260831` with durable status `completed`, legacy state `COMPLETED`, generation `0`, protocol revision `1`, and completion ref

`outputs/G639/RESULT.md#sha256=2d967f9c1525249f91a332a61623f86a2a1e130af9a3a6d101c5e69f82809012`.

A final post-completion validation rechecks that the frozen RESULT hash/read-only state is unchanged, scope remains exactly `RESULT.md`, `RESULT.sha256`, `TRACE.md`, `git diff --check` is clean, and the task-owned secret scan has no findings.
