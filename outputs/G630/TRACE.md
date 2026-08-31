# G630 TRACE — direct H4 exceptional `r_g=2` matched-pole attack

Date: 2026-08-31
Durable child: `goldbach-g630-260831`
Logical session: `s_043c6addd6a35f6259dc85b5`
Goal plan: `651231c7797b473b9fdfebd56d98b94f`

## Protocol / isolation

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G630.md` before the substantive attack.
- Started a new Local Shell durable logical session in Goal mode and bound it successfully to `goldbach-g630-260831`.
- Fixed adversarial target throughout; no target averaging is introduced.
- No Lean/lake command. No push. Writes are confined to `outputs/G630/`.

## Project material read

- Route250 — repaired H4 ratio-Mellin principal-density deletion.
- Route261 — hostile-certified all-`tau` primitive collapse and recentering.
- Route273 — candidate exceptional Fourier/pole channel.
- Route278 — hostile-certified punctured-`tau` reduction.
- Route279 — hostile-certified repaired exceptional double-pole anatomy.
- Route282/G613 — parent-checked / one-child fully aligned `q0|c` outer `E/L` pole; explicitly does **not** cover the whole `r_g=2` collar.
- Route286 — maintained Wave25 frontier.
- G552, G567, G581, G596, G610, G611, G613 RESULTS.

## Primary sources read directly

Task-local cached primary texts were opened directly, not only through project summaries:

- `outputs/G610/sources/guo_exceptional_modulus.tex`, SHA-256 `698796585D87045F8316172C642CB84A9A64A307955113E28CFED85300CDEAD2`.
  - Confirms one global possible primitive real exceptional conductor across the relevant KMT calls and the exact exceptional-shift condition `q0/(q0,h) <= Omega`.
- `outputs/G610/sources/kmt_mainthms.tex`, SHA-256 `48AE4146428EB2B6BCB2C9334FC1744DDE4EB3635893857683980BCB011DEBD6`.
  - Confirms the real-character main/exceptional-modulus organization and the Möbius exclusion of moduli induced by the possible exceptional conductor.
- `outputs/G610/sources/kmt_linnik.tex`, SHA-256 `39C229B951DBD2F4757EA78D6164E0685271BCE75AC703633F4633D89C52131A`.
  - Confirms the standard possible real simple exceptional zero in the relevant zero-free alternative.

No withdrawn/corrected theorem is used positively in the developing argument.

## Certified starting coordinate

For one heavy-H4 row, set

`q=Bu=ga`, `C=gc`, `M=c-an`, `g=(Bu,C)`, `(a,c)=1`.

Route261 gives exactly for every real material `tau`:

`P_q^(tau)(gM) = 1_{mu^2(g)=1} 1_{(M,g)=1} mu(g) g^(-i tau) P_1^(tau)(M)`.

Thus the physical exceptional analysis must retain the outer coefficient

`mu(u) mu(g) g^(-i tau) mu(n)`

and the actual factor/ratio localizers/endpoints. Ordinary principal density has already been globally deleted; exceptional character poles remain explicit.

For the possible primitive real exceptional character `chi`, conductor

`q0 = 2^nu q_odd`, `nu in {0,2,3}`,

with simple real zero `beta0`, direct Dirichlet-series algebra gives

`sum_M chi(M) P_1^(tau)(M) M^(-s) = -L'(s-i tau,chi)/L(s+i tau,chi)`,

with projector pole at `s=beta0-i tau` and residue

`-L'(beta0-2 i tau,chi)/L'(beta0,chi)`.

On the repaired coherent branch Route279/G610 gives

`q0/(q0,2) | c`, equivalently `r_g=q0/(q0,c) in {1,2}`,

and pointwise

`chi(c-an)=epsilon_chi(a,c) chi(n)`.

The outer `n` sequence is therefore `mu(n)chi(n)` up to a unit scalar, and its Dirichlet series `1/L(s,chi)` has the same exceptional pole.

## New `r_g=2` exact 2-adic anatomy

The branch `r_g=2` can occur only for an even exceptional conductor, so `nu in {2,3}`. Since all odd conductor primes are aligned, the sole residual conductor factor is `2`.

Write

`t=v_2(Bu)`, `C_2=v_2(C)`, `v_2(g)=min(t,C_2)`.

Because `r_g=2`,

`v_2(c)=v_2(C/g)=nu-1 > 0`.

Hence `(a,c)=1` forces `a` odd, so necessarily `t<C_2` and `v_2(g)=t`. Therefore

`t=C_2-(nu-1)`.

Route261 requires squarefree `g`, hence `t<=1`. Consequently the `r_g=2` exceptional branch is **identically empty** unless

`v_2(C) in {nu-1, nu}`.

More precisely:

- if `v_2(C)=nu-1`, then `v_2(Bu)=0`: `B` and `u` are both odd;
- if `v_2(C)=nu`, then `v_2(Bu)=1`: exactly one factor `2` occurs in `Bu` (so either `B` odd and `u` even, or `v_2(B)=1` and `u` odd);
- if `v_2(C)<nu-1` or `v_2(C)>=nu+1`, there is no surviving `r_g=2` primitive row;
- `v_2(B)>=2` is therefore impossible on this branch.

This is an exact component deletion, not an asymptotic estimate.

On the surviving full-conductor exceptional `n` layer, `n` is a unit modulo `q0`, hence odd. Since `c` is even and `a` odd,

`M=c-an` is odd.

Therefore the 2-part of `(M,g)=1` is automatic. The repaired half-conductor collar is not killed by a hidden parity incompatibility; its surviving unit layer is 2-adically compatible.

## New `r_g=2` character sign

G610's exact primitive 2-adic table gives

`epsilon_chi(a,c)=chi(-a)(-1)^(c/2)` for `nu=2`,

`epsilon_chi(a,c)=chi(-a)(-1)^(c/4)` for `nu=3`.

On `r_g=2`, `v_2(c)=nu-1`, so `c/2` (for `nu=2`) or `c/4` (for `nu=3`) is odd. Hence in both cases

`boxed: epsilon_chi(a,c) = - chi(-a)`.

Equivalently, the same-character Fourier coefficient is

`boxed: kappa(a,c;q0) = -chi(-a), |kappa|=1`

throughout the surviving `r_g=2` coherent branch.

Thus the projector and outer-`n` matched-pole product does not vanish; it differs from the stronger `q0|c` face by a definite 2-adic sign.

## Outer `u/g` attack — completed

Split squarefree `u=hv` uniquely with `h=(u,rad C)`, `h|rad C`, `(v,C)=1`. Then `g=(Bhv,C)=(Bh,C)=g_h`, so the target gcd, primitive target `c_h=C/g_h`, and target-sharing support are independent of `v`.

Because every conductor prime divides `C` on `r_g=2`, `(v,q0)=1`. With `a_h=Bh/g_h`, the exact repaired sign gives

`kappa(a_h v,c_h;q0)=-chi(-a_h)chi(v)`.

Hence the bare physical outer coefficient factors exactly as

`omega_{2,tau}(hv)=A_{2,tau}(h) mu(v)chi(v)`.

For `Re s>1`,

`F_{2,tau}(s)=sum omega(u)u^-s=E_{2,tau}(s)/L(s,chi)`.

The finite `h`-sum factors primewise. Every populated local factor is either a single nonzero monomial or `zeta0+zeta1 p^-s` with `|zeta0|=|zeta1|=1`. At the real exceptional zero `beta0>0`, triangle inequality gives magnitude at least `1-p^-beta0`; target-coprime Euler corrections are also nonzero. Therefore

`E_{2,tau}(beta0) != 0`

for every real `tau` on every nonempty `r_g=2` branch. This proves that the surviving physical `mu(u)mu(g)` signs do not algebraically kill the exceptional pole.

## `(M,g)=1` mask audit

The primitive gcd mask also fails to provide a hidden deletion.

- If `p|g` and `p|q0`, the mask is automatic on the full-conductor unit layer (including `p=2`).
- For `p|g`, `p∤q0`:
  - if `p|a`, local factor is `1`;
  - if `p∤a`, `p|c`, the same-pole factor is `(1-chi(p)p^-beta0)^-1`;
  - if `p∤ac`, character expansion of the one excluded nonzero residue gives same-pole factor
    `1-1/((p-1)(1-chi(p)p^-beta0))`.

All are nonzero in the inherited near-1 exceptional window. Nonprincipal mod-`p` twists are analytic at `beta0` by Landau--Page uniqueness. Thus the exact `(M,g)=1` mask changes the exceptional residue by a finite nonzero factor but cannot erase it.

## Exact `r_g=1` / `r_g=2` toggle no-go

When `v2(C)=nu` and `B` is odd, pair target-coprime odd `v` as

- `u1=v`: fully aligned `r_g=1`;
- `u2=2v`: repaired `r_g=2`.

Then `g2=2g1`, the primitive slope `a` is identical, both `mu(u)` and `mu(g)` flip so their product is unchanged, while `kappa` flips once. Therefore the bare coefficient ratio is exactly `-2^-i tau`, and including the outer Mellin variable gives local factor

`1-2^(-s-i tau)`.

At `s=beta0`, this never vanishes for real `tau` because `|2^(-beta0-i tau)|=2^-beta0<1`. So even the natural repaired/full-alignment recombination cannot algebraically cancel the pole.

## Physical matched-pole formula and remaining obstruction

I retained the exact transformed cell kernel as `mathscr W_{lambda,tau}(u,x;g)`, extended by zero outside the original `n` window, positive affine endpoint `c-a x>0`, and physical factor/product support. The mandatory projector + outer-`n` residue has coefficient

`-(q0/phi(q0)) mu(u)mu(g)g^-i tau kappa(a,c;q0) L'(beta0-2i tau,chi)/L'(beta0,chi)^2`

times the nonzero gcd-mask factor and

`integral x^(beta0-1)(c-a x)^(beta0-i tau-1) mathscr W dx`.

On `r_g=2`, `kappa=-chi(-a)`, so the displayed leading sign becomes positive with `chi(-a)`.

After `u=hv`, this physical double-residue packet has the exact theorem-facing moving coefficient `mu(v)chi(v)` but a genuinely `h,v,tau`-dependent localized density. A third outer Mellin extraction would therefore encounter the same pole once more and produce another `1/L'(beta0,chi)`, schematically a denominator `L'(beta0,chi)^3` and a two-dimensional `(v,n)` beta-density. I record this only as the mandatory residue template: no current source-legal theorem has been established here that gives the complete third-pole physical asymptotic with arbitrary-log remainder.

## Independent exact diagnostic

Created `outputs/G630/checker.py` independently. Exact integer/Fraction checks passed:

- 112 2-adic valuation states;
- 462 exact `r_g=2` quadratic-character/kappa tests, including conductor 4, both conductor-8 characters, and odd quadratic tensor factors;
- 3,866 populated `h-v` factorization states;
- 719 exact `r_g=1/r_g=2` parity-toggle pairs.

Final line: `G630 EXACT DIAGNOSTICS PASS`.

## Hostile conclusion before freeze

- Exact 2-adic incompatibility deletes every `r_g=2` state except `v2(C) in {nu-1,nu}`.
- The surviving state is fully compatible with `n,M,k,E'` parity and carries a unit exceptional Fourier coefficient.
- The `(M,g)=1` mask has a nonzero same-pole factor.
- Bare outer `u/g` signs regenerate `1/L(s,chi)` with nonzero finite factor.
- Natural `r=1/r=2` recombination has nonzero local factor `1-2^(-beta0-i tau)`.
- Complete physical explicit-main cancellation across finite `h`, actual `tau` kernel and endpoints is **OPEN**.
- Whole H4 remains **OPEN**.
- Goldbach remains **OPEN**.

## Pre-freeze validation

- Independent `checker.py`: PASS.
- UTF-8 replacement-character scan: zero.
- Non-whitespace control-character scan: zero.
- RESULT display-math delimiter counts matched (`89` opens, `89` closes).
- Native task-scoped secret scan: zero findings.
- `git diff --check -- outputs/G630`: clean.
- Scoped git status shows only `outputs/G630/` for this child. Other untracked `outputs/G618`--`G633` artifacts and one root hash-named path appeared concurrently from sibling work; G630 did not write them.
- Final owned pre-freeze files: `TRACE.md`, `RESULT.md`, `checker.py`.
- No Lean/lake. No push.

## Freeze / completion record

`RESULT.md` was frozen read-only before the durable completion reference was issued.

Final frozen SHA-256:

`375b0dcbbd120101ef8e1087c918167df4053895e7baa12a9070b4478a2ba21b`.

`RESULT.sha256` contains exactly that digest and `RESULT.md`; immediate rehash matched and Windows attributes are `ReadOnly, Archive`.

Final task-scoped secret scan remained clean. `child-spawn-status goldbach-g630-260831 --json` returned an empty list, so no spawn reconciliation or prompt replay was required.

Official `child-complete` then succeeded with durable status `completed`, generation `0`, protocol revision `1`, legacy state `COMPLETED`, and completion ref

`file:outputs/G630/RESULT.md#sha256=375b0dcbbd120101ef8e1087c918167df4053895e7baa12a9070b4478a2ba21b`.
