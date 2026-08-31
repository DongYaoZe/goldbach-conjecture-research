# G705 TRACE ? strict-blind duplicate of H4 short exceptional z=un finite-main compression

Date: 2026-08-31  
Durable child: `goldbach-g705-260831`  
Logical session: `s_3f5f325949a86a8a7adbb864`

## 1. Bootstrap and durable binding

The user requested child `G705`. I started a fresh Local Shell MCP logical session labeled `Goldbach G705 child` and created a Goal plan with separate strict-blind, provisional-freeze, comparison, write, and verification stages.

The Local Shell MCP connector exposed a stale `plan_manage` schema: the runtime required `session_id`, while the advertised tool schema omitted that field. I therefore used the installed Local Shell MCP `SessionRuntimeManager` against the same state backend only for Goal-plan bookkeeping. This tooling workaround did not touch the Goldbach workspace or LWS child registry.

The task packet was read from `tasks/G705.md`. Normal LWS binding succeeded:

`goldbach-g705-260831 session=s_3f5f325949a86a8a7adbb864`.

No browser mutation was required. No Lean/lake command was used. No push was performed.

## 2. Strict-blind boundary

G705 explicitly required strict blindness relative to G693 until a provisional result had been frozen.

Before `PROVISIONAL.md` was frozen I did **not** read:

- `outputs/G693/RESULT.md` or TRACE;
- Route350;
- any synthesis identified as derived from G693.

I did inspect synthesis **filenames** to identify safe upstream H4 routes. The blind derivation used only certified/pre-G693 material:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G705.md`;
- Route332;
- Route337 and its certified `t_h`/sign input from G677;
- G661/G669 for the finite-entire short-v guardrail;
- cached KMT/Guo primary text for inherited exceptional-character facts.

## 3. Source hashes before provisional freeze

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
B51A75168E81C64FD87DB860C1D42DF3A9A392EA3FA231BC07EADED3C92940E4  tasks/G705.md
50CC957265B65677BA1EFEEE0D0ED2B5A04063B9FB61006A059FF829F90CAC4F  Route332
343EDDB2BB3AE17D45630DE703C380BB3EE6CBB9D1BDE48DECB6CD435D414881  Route337
A344F8271477ABFB95E24C90709F5A4F8665DB312E4592F2AD017F2057CDA871  outputs/G677/RESULT.md
A677A78017743C07C16BBD397085483549C28B67A892D84366FCCC980A806C80  outputs/G669/RESULT.md
F82C49E3FE55E15CE3AB6BB332E4997102592E65E63A5F470787BA448822E216  outputs/G661/RESULT.md
39C229B951DBD2F4757EA78D6164E0685271BCE75AC703633F4633D89C52131A  KMT linnik source
48AE4146428EB2B6BCB2C9334FC1744DDE4EB3635893857683980BCB011DEBD6  KMT mainthms source
698796585D87045F8316172C642CB84A9A64A307955113E28CFED85300CDEAD2  Guo exceptional-modulus source
```

The KMT source was read directly at the lines stating that the possible exceptional zero in the stated smooth-modulus setting is real, simple, and corresponds to a unique real character. The KMT hybrid source retains a most-correlated character main. Guo's source was used only for its inherited one-possible-real-conductor organization. No new positive literature theorem is required for the new G705 identities.

## 4. Certified starting coordinate

On a coherent nonzero primitive short-v row,

\[
u=hv,\qquad h=(u,\operatorname{rad}C),\qquad (v,C)=1,
\]

and the certified target-sharing compression gives

\[
t_h=(B,C/h),\qquad g_h=h t_h,\qquad (h,t_h)=1,
\qquad a_h=B/t_h,
\]

with squarefree `g_h`, together with

\[
\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).
\]

On the repaired coherent exceptional branch,

\[
r_h=q_0/(q_0,c_h)\in\{1,2\},\qquad c_h=C/g_h,
\]

and the same-character factor is

\[
\sigma(r_h)\chi(-B/t_h)\chi(v),
\qquad \sigma(1)=1,\ \sigma(2)=-1.
\]

Route332 requires the actual physical short-v packet to remain finite and entire; no third short-v pole was introduced anywhere in G705.

## 5. Blind derivation: fixed-w M?bius alignment

Group the remaining physical variables through

\[
w=vn.
\]

For every nonzero term, both `v` and `n=w/v` lie on squarefree M?bius support. Therefore coefficientwise

\[
\boxed{\mu(v)\mu(n)=\lambda(vn)=\lambda(w).}
\]

This remains true if `v,n` share a prime: that prime appears twice in `w` and contributes even Liouville parity. Hence all admissible divisor splits of one fixed `w` have the same M?bius sign.

After extending every physical localizer by zero outside its original support, the exact finite divisor coefficient is therefore

\[
\mathcal D_h^{sh}(w)=\lambda(w)\mathcal A_h^{sh}(w),
\]

where `A` keeps every non-M?bius physical weight literally. No positivity is claimed for `A`.

This proves a cancellation no-go: divisor switching cannot use `mu(v)mu(n)` to cancel the fixed-w splits.

## 6. Blind derivation: z=un compression

Set

\[
\boxed{z=h w=hvn=un},\qquad R(z)=C-Bz.
\]

Then exactly

\[
M_h(w)=\frac{C}{h t_h}-\frac{B}{t_h}w
      =\frac{R(z)}{g_h}.
\]

Consequently:

- positivity is simply `R(z)>0`, equivalently `z<C/B`;
- the primitive mask is `(R(z)/g_h,g_h)=1`;
- `g_h|R(z)` is automatic on any admissible row.

This is a many-to-one coordinate change, not a quotient: all original `(h,v,n)` terms remain counted exactly once inside the resulting finite divisor coefficient.

## 7. Blind derivation: exact material-tau scaling

The decisive phase identity is

\[
\begin{aligned}
g_h^{-i\tau}M_h(w)^{\beta_0-i\tau-1}
&=g_h^{-i\tau}
  (R(z)/g_h)^{\beta_0-i\tau-1}\\
&=\boxed{g_h^{1-\beta_0}R(z)^{\beta_0-i\tau-1}.}
\end{aligned}
\]

Thus the apparent row-dependent phase `g_h^{-i tau}` is consumed algebraically by the affine-density scaling. At fixed `z`, all target-sharing states have the same explicit geometric phase `R(z)^(-i tau)`.

This does **not** make the whole integrand tau-independent. `rho_proj(tau)` and exact physical Fourier/Mellin/tensor weights remain tau-dependent. It only refutes cancellation based on the free `g_h^{-i tau}` factor.

## 8. Blind derivation: exact one-dimensional finite main

For fixed `z`, sum over physical coherent `h|z`, with `w=z/h`. The exact finite coefficient is

\[
\begin{aligned}
\mathcal C^{sh}_{\lambda,\tau}(z)
=\sum_{h|z}^{phys}
&\sigma(r_h)\mu(t_h)\lambda(z/h)
 g_h^{1-\beta_0}
\chi(-B/t_h)\chi(z/h)\\
&\times1_{(R(z)/g_h,g_h)=1}
\mathcal A^{sh}_{h,\lambda,\tau}(z/h).
\end{aligned}
\]

Hence, after one legally justified projector exceptional extraction,

\[
\boxed{
\mathfrak S^{(1)}_{\lambda,sh}
=
\frac{q_0}{\varphi(q_0)}
\int \rho_{proj}(\tau)
\sum_{R(z)>0}R(z)^{\beta_0-i\tau-1}
\mathcal C^{sh}_{\lambda,\tau}(z)
\frac{d\tau}{2\pi}.}
\]

This is the narrow one-dimensional `z=un` theorem interface. The entire finite short-v, h, gcd, ratio/factor, endpoint, and one-count structure remains inside `C`.

## 9. Blind sharpening: full z-sign compression

Because `h` is squarefree and `g_h=h t_h` with `(h,t_h)=1`,

\[
\boxed{
\mu(t_h)\lambda(z/h)=\lambda(z)\mu(g_h).}
\]

Thus the exact `z` coefficient may be written as

\[
\mathcal C(z)=
\lambda(z)
\sum_{h|z}^{phys}
\sigma(r_h)\mu(g_h)g_h^{1-\beta_0}
\chi(-B/t_h)\chi(z/h)
1_{prim}\mathcal A_h(z/h).
\]

At fixed `z`, every physical decomposition shares the common Liouville sign `lambda(z)`. The only row-dependent M?bius sign remaining is `mu(g_h)`, already coupled to the repaired exceptional sign and physical localizers. There is no independent `mu(h)` to spend.

## 10. Shared-prime toggle audit

For a natural clean shared prime `p|B,C` with `v_p(C)=1`, transfer the factor at fixed `z` by

\[
(h,t_h,n)\mapsto(ph,t_h/p,n/p).
\]

When both rows exist on primitive support this preserves

\[
z,\quad g_h=h t_h,\quad R(z),\quad c_h,\quad r_h.
\]

Therefore the physical M?bius sign is preserved. If `p` is a unit modulo `q_0`, the two character factors acquire matching quadratic `chi(p)` factors, so their product is also unchanged. If `p|q_0`, the transfer leaves the full-conductor same-character unit channel instead of creating a nonzero opposite partner.

For `v_p(C)>=2`, the two-way h/t transfer is not available on nonzero primitive squarefree support because it forces overlap or higher multiplicity in `g_h`.

Conclusion: the natural shared-prime transfer is sign-preserving, not a cancellation involution.

## 11. Factor-2 toggle audit

For the repaired even-conductor case

\[
q_0=2^\nu q_{odd},\quad \nu\in\{2,3\},
\qquad v_2(C)=\nu,
\qquad B\text{ odd},
\]

keep `z` fixed via

\[
(h,n_1=2n_2)\mapsto(2h,n_2).
\]

Then

\[
g_{2h}=2g_h,\qquad t_{2h}=t_h,
\]

and the repaired residual toggles `r=1<->2`. Both `sigma(r)` and `mu(g_h)` flip, so their product is unchanged. The common `lambda(z)` is unchanged.

After affine-density restoration, the formal geometric ratio is

\[
\boxed{2^{1-\beta_0}},
\]

with no residual `2^{-i tau}` phase.

On the actual even-conductor same-character channel, the odd-h source row has even `n_1`, so the primitive character vanishes. Hence the transfer leaves the full-conductor unit channel and cannot pair two nonzero same-character exceptional terms.

Conclusion: no sign reversal, no geometric tau oscillation after density restoration, and no same-channel involution.

## 12. Finite diagnostics

An initial brute-force script exceeded the default 10-second shell limit before producing output; it wrote no files and supplied no evidence. I then reran an optimized sieve-based exact diagnostic.

Output:

```text
generic z/sign/tau compression PASS 15866
shared-prime transfer sign PASS 46104
factor-2 z-toggle sign/density PASS 6252
```

The optimized checks verified:

- the exact `t_h,g_h` split on populated squarefree rows;
- `mu(v)mu(n)=lambda(vn)` including shared-prime splits;
- `mu(u)mu(g_h)mu(n)=mu(t_h)mu(v)mu(n)=lambda(z)mu(g_h)`;
- the complex nonzero-tau scaling identity;
- shared-prime sign preservation;
- factor-2 preservation of `sigma(r)` times physical M?bius sign and density ratio `2^(1-beta_0)`.

These finite checks are diagnostic only. The displayed algebra proves the claims.

## 13. Provisional freeze

After the blind derivation and diagnostics, I wrote and froze:

- `outputs/G705/PROVISIONAL.md`
- `outputs/G705/PROVISIONAL.sha256`

`PROVISIONAL.md` was set read-only before any G693-derived material was opened.

Frozen SHA-256:

`D7293BD200E55BE0A13248AF898DDA5613EECACAC76BB4642F5B823BF535AB9E`.

## 14. Post-freeze unblinding

Only after the provisional freeze I read:

```text
7712F08DF2E6529FD14AA52474A61FC610868DB8FAB99393171117D0C36A1B68  outputs/G693/RESULT.md
72BC1DCEA657ABD0448C403B47D907DEF9577F0A5F6BAEC253A161EEDB716FB2  Route350
```

The blind derivation agrees with G693/Route350 on every requested structural point:

1. fixed-w squarefree divisor splits have identical M?bius product sign;
2. the finite main compresses exactly to `z=un`;
3. `g_h^{-i tau}` disappears after restoring affine density;
4. natural shared-prime toggles preserve the arithmetic sign;
5. the factor-2 branch gives no universal cancellation;
6. no new macroscopic arbitrary-log deletion follows.

G693 writes the fixed-w sign as `epsilon(w)=mu(m_1(w))`; G705 writes it as `lambda(w)`. They are identical on cubefree `w` admitting squarefree v/n splits because exponent-two primes contribute even Liouville parity.

G705's additional compact formulas

\[
\mu(t_h)\lambda(z/h)=\lambda(z)\mu(g_h)
\]

and the phase-restored factor-2 ratio `2^(1-beta_0)` sharpen the bookkeeping but do not change the verdict.

**Post-freeze comparison: PASS.** Route350's structural candidate survives an independent strict-blind duplicate.

## 15. Completed-series comparison guardrail

As a comparison only, completing the finite physical split to the multiplicative sequence `lambda(m)chi(m)` would give

\[
\sum_{m\ge1}\lambda(m)\chi(m)m^{-s}
=\frac{L(2s,\chi^2)}{L(s,\chi)}
\]

in its initial half-plane. This retains the same exceptional denominator direction and supplies no hidden zero. It is **not** the physical finite packet: the exact `A_h` coefficient is finitely localized and need not be multiplicative. No pole is assigned to the short physical packet from this comparison.

## 16. Final mathematical classification before freeze

- strict-blind duplicate of Route350 central structural claims: **PASS**;
- fixed-w M?bius split alignment: **proved exact**;
- `z=un` product compression: **proved exact**;
- endpoint and primitive-mask compression: **proved exact**;
- free `g_h^{-i tau}` orthogonality: **refuted exactly**;
- full fixed-z sign `lambda(z)mu(g_h)`: **proved exact**;
- natural shared-prime sign-reversing involution: **refuted**;
- factor-2 same-character cancellation: **refuted**;
- one-dimensional finite-main interface: **proved exact theorem-interface identity**;
- arbitrary-log estimate for that finite coefficient: **OPEN**;
- whole short exceptional branch: **OPEN**;
- H4: **OPEN**;
- binary Goldbach: **OPEN**.

## 17. Completion metadata

Final `RESULT.md` SHA-256, read-only status, scope/diff/secret validation, LWS durable-completion response, Goal-plan completion and logical-session completion are appended after final verification. No mathematical content of `RESULT.md` will be changed after its final digest is frozen.

### Final verification and durable completion

- Strict-blind provisional: `PROVISIONAL.md`, read-only, SHA-256 `D7293BD200E55BE0A13248AF898DDA5613EECACAC76BB4642F5B823BF535AB9E`.
- Final `RESULT.md` SHA-256: `336DE54B4D7E5FA60B36A7977096A34E2740C675100290698F8E9FBD1A1149A0`.
- `RESULT.sha256` written with that digest and filename.
- `RESULT.md` frozen `ReadOnly, Archive`.
- UTF-8 validation: all G705 text/hash artifacts decoded cleanly; no BOM on md/hash artifacts checked, no NUL, no U+FFFD replacement character.
- `git diff --check -- outputs/G705`: clean.
- Local Shell MCP `secret_scan` on `outputs/G705/*`: no findings.
- Normal LWS `child-complete` succeeded without registry workaround:
  - `child_task_id`: `goldbach-g705-260831`
  - `durable_task_status`: `completed`
  - `completion_ref`: `sha256:336DE54B4D7E5FA60B36A7977096A34E2740C675100290698F8E9FBD1A1149A0`
  - `generation`: `0`
  - `protocol_revision`: `1`
  - `legacy_task_state`: `COMPLETED`

No browser mutation was used. No Lean/lake command was used. No push was performed.
