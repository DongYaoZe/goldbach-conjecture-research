# G449 TRACE — M2 short-frequency-first attack

Date: 2026-08-30  
Durable child: `goldbach-g449-260830`  
Logical session: `s_da159f9df55791fa21113c27`  
Initial run: `r_f08b4f26ab864227faeb4be9`  
Goal plan: `ac510201ce034e849837fa3a2af6a701`

## Bootstrap / scope

- Used Local Shell MCP.
- Started a new durable logical session before substantive work.
- Started a Goal-mode plan.
- Bound `goldbach-g449-260830` to the new logical session with the required LWS CLI command.
- G449-owned writes are restricted to `outputs/G449/`.
- No Lean/lake command was run.
- No push, reset, clean, rebase, or destructive workspace operation was run.
- G446/G447/G448 RESULT files were absent when checked; no conclusion from those sibling tasks was imported.

## Task

`tasks/G449.md` asks for a short-frequency-first attack on the residual-free balanced M2 Route125 packet.  The required geometry is

`Q=N^(1/2)`, `H=N^(beta-1/2)`, `P1 P2=QH`, `4/7<beta<7/12`,

and the task specifically forbids beginning by character-large-sieving away the h-family.  Requested mechanisms: Poisson/completion in h, additive reciprocity, divisor switching, or bilinear forms in `(h,p1p2)` before taking modulus absolute values; quantify why the ordinary frequency count cancels the Route125 prefactor and identify the weakest extra correlation theorem recovering a fraction of H.

## Controlling project sources read directly

1. `00_RESEARCH_PROTOCOL.md`
2. `tasks/G449.md`
3. `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`
4. `synthesis/PARENT_ROUTE_156_certified_direct_FS_nonprimitive_descent.md`
5. `synthesis/PARENT_ROUTE_162_certified_selector_compressed_H5_survivor_anatomy.md`
6. `synthesis/PARENT_ROUTE_184_wave12_unified_live_obstruction_map.md`
7. `synthesis/PARENT_ROUTE_190_M2_joint_Gauss_character_critical_target.md`
8. `outputs/G406/RESULT.md`
9. `outputs/G418/RESULT.md`

Route125 supplies the theorem-facing reciprocal packet and its `H^{-1}` Poisson prefactor.  Route162/G406 certify the unavoidable residual-free balanced-semiprime M2 cell.  Route156 shows that nonprimitive numerator-gcd descent is not the fixed-power obstruction.  Route190/G418 supplies a candidate character-critical coordinate, but G449 independently preserved h first and derived its own dual coordinate rather than beginning from that large-sieve step.

## Frozen source hashes

- protocol: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- G449 task: `0AA3E9704702CC49C732A84078C22F4DEC45096D2ED25013E73FD82DBB2A9607`
- Route125: `353B9BB5DB297026A632DF367FC4C7D6C4829AC9A7F8602CA799938E681BA085`
- Route156: `6063F27AADF8689E874076F247881931BFC2F5903516E69E480FAEC722EDA0BB`
- Route162: `F59E827CE58928B8C8F1CD55132967BEEEED5D185DB73386BAACCD4CC1757A5D`
- Route190: `92BC30A96972EC5575F51A46C63479C87DCF5A3E2738A8C2659B30981AA28707`
- G406 RESULT: `FC4B0A0966BC0104923121548BF13712EB06F45EA225C5C7A8115783620F4CCD`
- G418 RESULT: `7005A9EF592FDC99CE9FDF66388498F87F67A97E8681432FA82E60AB6B1F6B07`

## Current primary complete-Kloosterman sources checked

### Pascadi 2026

Cached primary text / source:

- `outputs/G423/sources/pascadi2026.txt`, SHA-256 `499AFFDDC118C99EBEA779A86EBF8EA09EC9996ED881D0898C183A48972BCF02`.
- exact TeX copy used for Corollary 7.9: `outputs/G305/sources/pascadi/main.tex`, SHA-256 `89BBB2E677D13D8F1F8A0B6E5F3C95BBAAF9152BB67BB6F628A3D5927330425B`.

Read theorem-level statements:

- Theorem 1.1: arbitrary complete Kloosterman bilinear form, argument lengths `<=c^(1/2+o(1))`, arbitrary complex coefficients, general modulus.
- Theorem 1.2 / Example 1.3: favorable factorization, approximately `c^(-1/12)` saving in the balanced semiprime-modulus square-root setting.
- Corollary 7.9: short average over moduli `c~C` divisible by one fixed common `q`, allows `c`-dependent arrays only under fixed pointwise envelope sequences; exact displayed formula was read from primary TeX.

### Blomer–Pascadi 2026

- `outputs/G423/sources/blomer_pascadi2026.txt`, SHA-256 `E0C290269A606476528F78A48886102A6353B35CB7C4DDA1EC1BEA28EFE253DF`.

Read:

- Theorem 1.1: arbitrary coefficients, arbitrary modulus, complete Kloosterman sums; in critical equal-length range the saving is `c^(-1/32+o(1))`.
- Theorem 5.5 unequal-length bound.
- Theorem 5.7 unequal-length bound.  With one coefficient array occupying a full modulus, its displayed branches do not supply a hidden short-H power gain.

### Milićević–Qin–Wu 2025/26

- `outputs/G304/sources/arxiv_2511.07550/twistedmoment-arXiv.tex`, SHA-256 `223B12EAC4148B448B4D4F34C8CF8884A9743A2AA51D0489E538DDCB9C379E5F`.

Read Theorem `thmmain` and the preceding Pólya–Vinogradov baseline.  For normalized Kloosterman kernel and lengths `M,N`, the theorem requires

`M<=N q^(1/4)`, `M^(7/5)N<q^(3/2)`, `MN<=q^(5/4)`

and has factors

`M^(-1/2)q^(1/6)`, `M^(-3/25)N^(-3/10)q^(1/5)`, `(MN)^(-3/16)q^(11/64)`.

At the G449 completed specialization `M=H`, `N=c`, the hypotheses are legal but the first factor is >1.  The older Pólya–Vinogradov branch has an `H^(-1/2)` factor, but exactly cancels the `H^(1/2)` energy inflation caused by completion.

A web freshness check was also made for 2026 publication/preprint status and nearby current complete-Kloosterman work.  Mathematical claims in RESULT use the primary cached papers above rather than tertiary summaries.  No exhaustive novelty claim is made.

## Derivation log

### 1. Starting block

On one separated smooth balanced M2 packet,

`B = H^(-1) sum_{q~Q} mu(q) sum_{h~H} sum_{p1,p2} W e_q(Nh inv(p1p2))`,

with

`U=P1P2=QH=N^beta`, `Q=N^(1/2)`, `H=N^(beta-1/2)`.

The legal smooth tensor separation is inherited from Route125/G418.  I did not freeze an arbitrary q-dependent prime cutoff and then feed it into a theorem.

### 2. Exact second Poisson in h

For one compact smooth weight w and Fourier transform

`what(xi)=integral w(x)e(-x xi) dx`,

ordinary Poisson gives

`sum_h w(h/H)e_q(Nh inv(u))
 = H sum_k what(H(k-N inv(u)/q))`.

Set

`v=N inv(u)-qk`.

Then

`H^(-1) sum_h ... = sum_{v=N inv(u) mod q} what(-Hv/q)`.

This is exact.  Rapid decay restricts to

`|v| << (Q/H) log^C N`

with arbitrary-log tail after taking C/A large enough.  Multiplying the residue by u gives

`u v = N (mod q)`.

The h-Poisson Jacobian H cancels the original Route125 `H^(-1)` prefactor.  This is the first exact explanation of why the apparent short-frequency factor is not automatically available as a saving.

### 3. Uncertainty-conservation identity

Define `V=Q/H`.  Since `U=QH`,

`UV=Q^2=N`.

For fixed q,v, the congruence places u in one residue class modulo q.  Since U/q=H, there are H interval lifts at power scale.  Therefore the raw dual slot count is

`Q * V * H = Q^2`.

This is not a heuristic random-sign argument; it is the exact scale forced by Poisson and the Route125 normalization.

### 4. Dual character check

On the unit layer,

`1_{uv=N mod q}=phi(q)^(-1) sum_chi chi(u)chi(v)bar chi(N)`.

Thus the dual moment has no Gauss sum:

`D=sum_q mu(q)/phi(q) sum_chi bar chi(N) V_{q,chi} P1_chi P2_chi`.

Standard multiplicative large sieve gives moments `Q^2 V` and `Q^2 U`, hence

`D << Q^(-1)(Q sqrt(V))(Q sqrt(U)) = Q sqrt(UV)=Q^2`.

This independently recovers the same critical `N^1` wall as Route190/G418.  It also shows that the joint Gauss sum in the original character coordinate is not itself the source of the wall: after Fourier dualizing h, the same wall is just `UV=Q^2`.

### 5. Fraction-of-H theorem target

A whole-family bound

`D << Q^2 H^(-theta) N^o(1)`

for any fixed theta>0 yields final `N^(1-theta(beta-1/2)+o(1))`.

For comparison, G406 direct-FS balanced-semiprime deficit is

`Delta_FS=(7beta-4)/8`.

An H^theta frequency-average gain inside the direct-FS architecture must have

`theta > (7beta-4)/(8(beta-1/2))`.

Endpoint arithmetic was independently checked with exact rational Python:

- fixed-u log_U(H) threshold: `1/8` at beta=4/7 and `1/7` at beta=7/12;
- direct-FS theta threshold tends to `1/8` at beta=7/12;
- Blomer–Pascadi c^-1/32 restored excess is `3/56` at beta=4/7 and `25/384` at beta=7/12;
- hypothetical Pascadi c^-1/12 restored excess is `1/42` and `5/144` at the same endpoints.

### 6. Additive reciprocity

Used exact identity

`e_q(Nh inv(u)) = e_u(-Nh inv(q)) e(Nh/(qu))`.

Since `NH/(QU)=1`, the real Archimedean phase is bounded/smooth and is not the obstruction.

For fixed u the q/h rectangle has area `QH=U`.  If a fixed-u theorem saves `u^-sigma`, absolute restoration of the u-family leaves factor `H U^-sigma` relative to critical Q^2.  Thus sigma must exceed

`a(beta)=(beta-1/2)/beta`,

which runs strictly from 1/8 to 1/7 on M2.

This produces the precise fixed-modulus threshold recorded in RESULT.

### 7. Full completion after reciprocity

For fixed c=u define

`F_c(n)=sum_q mu(q)B(q/Q)e_c(-nq)`.

Finite Fourier inversion gives exactly

`T_c = c^-1 sum_h a_h sum_{n mod c} F_c(n) S(n,Nh;c)`.

Parseval gives

`sum_n |F_c(n)|^2 = c sum_q |b_q|^2 ~ cQ`.

The Möbius coefficient makes F_c a rough, full-modulus, c-dependent array.  This is the completion-energy obstruction.

On outer c sharing a large prime with fixed N, the unit multiplier hypothesis can fail, but such p_i are fixed divisors of N and there are only N^o(1) choices; trivial restored exponent is `1/2+beta/2<1`.  Therefore current complete-Kloosterman theorem testing may focus on `(N,c)=1` without losing the hard core.

### 8. Blomer–Pascadi mapping

Theorem 1.1 is literal after padding the h-array.  Its critical saving gives

`T_c << c^(1-1/32+o(1))`.

After outer c and H^-1 restoration:

`B << Q^2 H U^-1/32`.

Since 1/32<1/8, this cannot meet the exact fixed-u threshold anywhere in M2.

### 9. Pascadi mapping

The favorable semiprime c^-1/12 specialization is not literal because its strong form assumes square-root-type argument lengths while F_c is full length c.  Moreover 1/12<1/8, so even granting it outside its literal interface cannot produce any M2 substrip.

Corollary 7.9 was read directly from primary TeX.  Grouping c=p1p2 by a fixed p1 gives a common divisor, but the modulus-dependent full-dual F_c must be dominated by a fixed pointwise envelope; power-scale envelope |F_c(n)|<=Q loses the completion energy.  The corollary does not supply a free average over the varying p1 family.

### 10. Milićević–Qin–Wu mapping

The unequal specialization is source-legal, but its new theorem has a non-saving `H^-1/2 c^1/6` branch.  The Pólya–Vinogradov baseline has `H^-1/2`, exactly compensating the H^1/2 completion-energy inflation.  The output is fixed-c trivial size, not an H-fraction gain.

### 11. Divisor switching

The Poisson dual congruence is equivalent to

`p1 p2 v - N = k q`.

Since `UV=N` and q~sqrt(N), generic k has scale Q.  k=0 forces p1p2v to divide/equal fixed N and is divisor-supported, hence negligible.  Generic dyadic k~Q survives.

There are UV=N power-scale triples (p1,p2,v), and each shifted integer has only N^o(1) divisors q~Q, so ordinary switching remains critical N^1.  A useful new theorem must exploit the inner mu(q) signed divisor correlation rather than merely switching variables.

### 12. Fixed-q bilinear `(h,u)` check

At fixed q, grouping u by residue modulo q creates H physical interval lifts per residue.  Completing h is exactly the dual congruence above; completing the reciprocal q after reciprocity is exactly the full-dual Kloosterman form above.  Therefore the two standard completions recover the two already quantified walls.

CRT factorization of u=p1p2 would instead require strong cancellation of the rough mu(q) coefficient modulo p_i~Q^beta with beta>4/7, beyond the ordinary square-root distribution scale in the q-variable.  No such literal current theorem was found in the audited primary interfaces.

## Current verdict before freeze

- Exact short-h Poisson dual compression: **PROVED**.
- `UV=Q^2` critical conservation wall: **PROVED**.
- Standard dual character large sieve: **critical N^1, no saving**.
- Additive reciprocity: **exact**, but current fixed-modulus savings are below the 1/8–1/7 threshold.
- Complete-Kloosterman current sources: **no legal fixed-power M2 deletion**.
- Divisor switching: **exact reformulation, no power saving by itself**.
- Weakest useful new theorem: any whole-family `H^-theta`, theta>0, beyond the dual critical moment.
- Goldbach: **OPEN**.

## Pending finalization

1. verify `outputs/G449/` contains exactly RESULT.md and TRACE.md;
2. UTF-8/NUL/replacement-character and `git diff --check -- outputs/G449` checks;
3. freeze and SHA-256 hash RESULT.md;
4. append frozen hash and LWS completion metadata to TRACE only;
5. mark durable child complete using the exact SHA-256 completion ref;
6. finish Goal plan and logical session.
