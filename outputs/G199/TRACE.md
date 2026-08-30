# G199 TRACE — replacement hostile source audit of Route097 Maynard corridor

## Session / durable-task state

- Durable child task: `goldbach-g199-260830`
- New logical LSM session: `s_6d835d7dd9080cf76535f685`
- Active run: `r_1638c8b27ac0e559efbab61b`
- Goal mode: enabled with five steps: bind, inspect, research, write, verify.
- Binding command executed from `D:\Documents\tools\localshell-web-supervisor`:
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g199-260830 --session-id s_6d835d7dd9080cf76535f685`
- Binding succeeded and returned `goldbach-g199-260830 session=s_6d835d7dd9080cf76535f685`.
- Project writes were confined to `outputs/G199/`.
- No Lean/lake/lean command was run.
- No git push/reset/rebase/clean command was run.

The project protocol requests an `audit/ACTIVITY.jsonl` trace for substantive work, but the child task explicitly says **only write under `outputs/G199`**. The narrower child ownership rule was obeyed; all trace material is therefore preserved here instead of editing shared `audit/` state.

---

## Required sources read independently

### Protocol / task

1. `00_RESEARCH_PROTOCOL.md`
   - SHA-256: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
2. `tasks/G199.md`
   - SHA-256: `a58c7d4eb86e2097f1ac163656e68e4c2c14ffa3e48b6d61055c546147282955`

### Required parent routes

3. `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`
   - SHA-256: `128caf4a9645969dd7a3d75da0d3c511c21621f76d4bdf28b82a23435d2419e1`
4. `synthesis/PARENT_ROUTE_094_certified_symmetric_coordinate_phase_diagram.md`
   - SHA-256: `c32aa431ffd82800b717d2da38cdb952567312c65ae9a05930904ecf9c703327`
5. `synthesis/PARENT_ROUTE_096_minimal_post_BC_double_Mobius_theorem_target.md`
   - SHA-256: `9d0c1a824ac1671c05d500b6622066cafc3e24a21cf3c1082b59d38b8ef7dadf`
6. `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`
   - SHA-256: `a5ee7904585a68e0ed23e218ef095a754c11f65c991b3f99cab04c56d359347d`

### Required predecessor child

7. `outputs/G183/RESULT.md`
   - SHA-256: `0114ac8996edde23da74c91014ccfd6bb4e21cbdb8da1b393028bbb40373dd36`
8. `outputs/G183/TRACE.md`
   - SHA-256: `f08fa283e84c39bda384f12b6cd217cca0d1365e329f1fd7f222716571e75101`

### Extra local geometry sources needed to rederive the pre-Poisson object rather than copy G183

9. `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`
   - SHA-256: `0d94e1659f8dac15ff571454916a800c0b46fccc340c921f2c9d831caa29d864`
10. `synthesis/PARENT_ROUTE_088_symmetric_Poisson_Bettin_Chandee_candidate.md`
    - SHA-256: `1aad200d0eb6cd86139c06f3ca44b0bb3731e89cdb2b69de58c492b7bd4ee9f6`
11. `outputs/G161/RESULT.md`
    - SHA-256: `01cb66e1e2876865db06de14d687d1fe79d18b7452b4174ad65949c8283215ed`

G161 was used only as historical theorem-interface context after the exact Route086 algebra had been read; the G199 corridor calculation below was rederived directly from the primary Maynard statement.

---

## Primary source read directly

Primary local source:

- James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*.
- File: `outputs/G127/sources/maynard_III/Uniform.tex`
- SHA-256: `e7c53eaf47783ec05f6a589a677038831cfd131e17de91e9b8ab81ad87133de1`
- Total lines reported by the local reader: 3239.

The source was read directly, not through G183's transcription.

### Exact primary passages checked

#### Global epsilon convention

Lines 285–289 state that throughout the paper `x` is the large parameter and `epsilon` is a **single fixed small real number**, with the remark that `epsilon=10^{-100}` would probably suffice; implied constants may depend on `epsilon`.

This matters because Route097's clean exponent polygon suppresses the fixed theorem margin. G199 therefore distinguishes the exact fixed-`epsilon` range from the epsilon-free open endpoint.

#### Siegel–Walfisz definition

Lines 305–310 define the condition as

\[
\left|
\sum_{\substack{n\sim N\\n\equiv a\,(q)\\(n,d)=1}}\alpha_n
-
\frac1{\phi(q)}
\sum_{\substack{n\sim N\\(n,dq)=1}}\alpha_n
\right|
\ll_A \frac{N\tau(d)^{O(1)}}{(\log N)^A}.
\]

Line 317 explicitly says the condition is certainly satisfied when `alpha_n=mu(n)`.

#### Decisive proposition

Lines 397–408 give Proposition `prpstn:Zhang`, Type II estimate near `x^{1/2}`.

The proposition assumes

\[
Q_1Q_2=x^{1/2+\delta},\qquad NM\asymp x,
\]

\[
Q_1^7Q_2^{12}<x^{4-10\epsilon},
\qquad
x^{2\delta+\epsilon}Q_1<N<\frac{x^{1-\epsilon}}{Q_1},
\]

and bounds

\[
\sum_{q_1\sim Q_1}\sup_{(b,q_1)=1}
\sum_{q_2\sim Q_2}
\sup_{\substack{(a,q_1q_2)=1\\a\equiv b\,(q_1)}}
|\Delta(a;q_1q_2)|
\ll_A x(\log x)^{-A},
\]

where `Delta` is the centered bilinear product-progression discrepancy.

#### Proof-side family/residue check

Lines 2759–2770 were also read. The proof explicitly reduces to the same nested structure

- sum over all `q_1~Q_1`;
- one `sup_b` for each `q_1`;
- sum over all `q_2~Q_2`;
- full-residue supremum constrained by `a congruent b (mod q_1)`.

The proof begins by invoking Bombieri–Vinogradov for convolutions because `Q_1<x^{1/2-epsilon}`. G199 checked that in the strict high-high Goldbach range this bound follows automatically from the SW-length inequalities once the theorem is attached as below.

---

## Independent reconstruction of the pre-Poisson object

Route086 gives, for `d>1`,

\[
T_{N_G}^{(d>1)}
=
\sum_{ab+cd=N_G}\mu(a)\mu(c)\log b\log d.
\]

After smooth localization to

\[
a\asymp A,\quad b\asymp B,\quad c\asymp C,\quad d\asymp D,
\]

with both additive products in a fixed macroscopic share, fix the orientation with `a` as modulus.

From

\[
ab=N_G-cd
\]

one gets exactly

\[
b=(N_G-cd)/a,
\]

so the integrality condition is

\[
cd\equiv N_G\pmod a.
\]

The centered theorem-facing block is therefore

\[
\mathcal E
=
\sum_a\mu(a)
\sum_{c,d}\mu(c)F(a,c,d)
\left(
1_{cd\equiv N_G\,(a)}
-
\frac{1_{(cd,a)=1}}{\phi(a)}
\right),
\]

where `F` contains all four smooth box weights and `log((N_G-cd)/a) log d`.

This derivation was done before consulting G183's parameter algebra. It explains why Maynard must be attached **before Poisson**: the theorem directly sees the complete centered progression discrepancy.

Consequently the later Route088 Poisson prefactor and frequency count are not independent quantities that need to be restored after the Maynard theorem.

---

## Reduced residue / primitive sector check

Assume

\[
(a,N_G)=1.
\]

If `cd congruent N_G (mod a)` and a prime `p` divides both `a` and `cd`, then `p|N_G`, contradiction. Hence every progression solution automatically satisfies

\[
(cd,a)=1.
\]

In particular `(a,c)=1`, so this is inside the primitive `g=(a,c)=1` sector used later by Route088.

For `a=q_1q_2`, define

\[
b_{q_1}=N_G\pmod{q_1},
\qquad
r_{q_1q_2}=N_G\pmod{q_1q_2}.
\]

Then `(b_{q_1},q_1)=1`, `(r_{q_1q_2},q_1q_2)=1`, and

\[
r_{q_1q_2}\equiv b_{q_1}\pmod{q_1}.
\]

Crucially, `b_{q_1}` is independent of `q_2`, exactly as required by the placement of the outer supremum in Maynard's proposition.

No nonreduced `(a,N_G)>1` layer was silently included.

---

## Coefficient and smooth-weight audit

### Natural theorem slots

Maynard `n` slot:

\[
n=c,\qquad N_{\rm M}\asymp C.
\]

Use `mu(c)` as the SW coefficient.

Maynard `m` slot:

\[
m=d,\qquad M_{\rm M}\asymp D.
\]

Use normalized `log d / log X` times bounded smooth twists as the arbitrary divisor-bounded coefficient.

### Why the coupled b-weight is not ignored

The quantity

\[
W_B((N_G-cd)/(aB))\log((N_G-cd)/a)
\]

depends jointly on modulus `a` and on both inner variables. It is **not** literally one of Maynard's coefficient sequences.

On a fixed-share interior box, however, it is a smooth compactly supported function of the dimensionless triple

\[
a/A,\ c/C,\ d/D.
\]

A standard finite Fourier/Mellin tensor expansion, truncated to arbitrary logarithmic accuracy, reduces it to a polylogarithmically summable family of products

\[
f_j(a)g_j(c)h_j(d).
\]

- bounded `f_j(a)` is harmless after the outer absolute-value sum;
- `mu(c)g_j(c)` remains SW by standard partial summation for bounded smooth/polylog-frequency twists;
- `h_j(d) log d/log X` remains bounded/divisor-bounded.

Restoring the two logarithms and tensor decomposition costs only `log^{O(1)}X`, absorbed by increasing Maynard's arbitrary log-saving exponent.

This was treated as a technical stability step, not as an extra cancellation hypothesis.

---

## Parameter elimination done from the source statement

Let the target modulus scale be

\[
A=X^\alpha,
\]

and the SW-variable scale be

\[
C=X^\gamma.
\]

Choose an **ordered** factorization

\[
q_1\asymp X^\rho,
\qquad
q_2\asymp X^{\alpha-\rho}.
\]

Then

\[
\delta=\alpha-1/2.
\]

Substitution into `Q_1^7Q_2^12<x^(4-10epsilon)` gives

\[
12\alpha-5\rho<4-10\epsilon.
\]

The lower/upper SW-length inequalities give

\[
\rho+2\alpha-1+\epsilon<\gamma<1-\rho-\epsilon.
\]

Hence

\[
\frac{12\alpha-4+10\epsilon}{5}
<\rho<
\min(\gamma-2\alpha+1-\epsilon,1-\gamma-\epsilon).
\]

Eliminating `rho` yields

\[
22\alpha-5\gamma<9-15\epsilon,
\]

\[
12\alpha+5\gamma<9-15\epsilon.
\]

Suppressing the fixed positive theorem margin gives exactly Route097's two inequalities.

### Small-factor form

Set

\[
\eta=\alpha-\rho,
\]

so `eta` is the exponent of Maynard's `q_2`, the small factor in the relevant post-BC regime.

The equivalent window is

\[
\max(3\alpha-\gamma-1+\epsilon,\alpha+\gamma-1+\epsilon)
<\eta<\frac{4-7\alpha}{5}-2\epsilon.
\]

This makes the arithmetic anatomy requirement explicit.

In the strict high-high region `alpha,gamma>=1/2`, the lower bound is nonnegative and the SW inequalities force

\[
\rho<1/2-\epsilon.
\]

Thus the `Q_1<x^(1/2-epsilon)` step used in the primary proof is consistent with the Goldbach attachment.

---

## Reflected orientation

The reflected result was rederived from the Goldbach equation, not obtained by relabeling Maynard's internal factors.

Use `c` as modulus:

\[
ab\equiv N_G\pmod c.
\]

Restrict `(c,N_G)=1`, use `mu(a)` as the SW sequence, and factor

\[
c=q_1q_2.
\]

The same primary proposition then gives the exchanged corridor

\[
22\gamma-5\alpha<9-15\epsilon,
\qquad
12\gamma+5\alpha<9-15\epsilon.
\]

Dropping the fixed margin gives Route097's reflected epsilon-free polygon.

---

## q1/q2 ordering check

The Maynard theorem is asymmetric in the factor labels.

At the Route097 witness

\[
t=21/40,
\qquad
q_1\text{-exponent}=37/80,
\qquad
q_2\text{-exponent}=1/16=5/80,
\]

an exact rational Python check through Local Shell returned

- ordered determinant exponent: `319/80`;
- swapped determinant exponent: `479/80`.

Since `319/80<4` but `479/80>4`, the witness is valid only in the stated ordering: the **large complement is `q_1` and the small divisor is `q_2`**.

Therefore “reflection” means swapping the Goldbach modulus orientation (`a` versus `c`), not freely swapping `q_1,q_2` inside Maynard.

---

## Diagonal and epsilon audit

Set

\[
\alpha=\gamma=t.
\]

The exact corridor becomes

\[
17t<9-15\epsilon.
\]

In small-factor form:

\[
2t-1+\epsilon<\eta<\frac{4-7t}{5}-2\epsilon.
\]

Thus the epsilon-free limiting endpoint is

\[
t<9/17.
\]

But with one literal fixed `epsilon_0`, the theorem only reaches

\[
t<(9-15\epsilon_0)/17.
\]

This is the main precision added by G199. Route097's `t<9/17` is valid as ordinary open exponent notation in which one works on a fixed compact subrange and chooses the globally fixed small epsilon below that range's margin.

---

## Exact witness audit

The Local Shell exact-rational check evaluated

\[
t=21/40,
\quad
\rho=37/80,
\quad
\eta=1/16,
\quad
\delta=1/40.
\]

It returned:

- `eta = 1/16`;
- determinant exponent `319/80`;
- determinant margin `1/80`;
- lower SW endpoint `41/80` with margin `1/80` to `t=42/80`;
- upper SW endpoint `43/80` with margin `1/80`;
- determinant-imposed maximum `epsilon = 1/800`;
- endpoint gap `9/17 - 17/33 = 8/561`.

Hence the source-facing witness is robust for every fixed

\[
0<\epsilon<1/800.
\]

Maynard's stated convention that `epsilon=10^-100` would probably suffice is far inside that margin.

---

## Factor-family aggregation audit

This was checked against the exact nesting of the primary theorem rather than inferred from the title “factorable moduli.”

For every target squarefree modulus `a` in one dyadic shell that has at least one acceptable factorization `a=q_1q_2`, choose one canonical ordered factorization. Then

\[
\left|\sum_a\mu(a)\Delta(a)\right|
\le\sum_a|\Delta(a)|.
\]

The chosen factor pairs form a subset of the pairs in Maynard's theorem, so

\[
\sum_a|\Delta(a)|
\le
\sum_{q_1\sim Q_1}\sup_b\sum_{q_2\sim Q_2}\sup_r|\Delta(r;q_1q_2)|.
\]

The polynomial number of factors is therefore already part of the theorem's `L^1` average. There is no post-theorem multiplication by `Q_1`, `Q_2`, `X^rho`, `X^(rho/2)`, or a number-of-factorizations factor.

Multiple factor representations of one modulus only increase the full theorem sum; a canonical selection prevents double counting on the target side.

This part of G183/Route097 is confirmed.

---

## Route093 shell-deletion check

Route093's zero-mode cancellation applies only to a **complete smooth shell** in both Möbius variables.

The Maynard attachment is not complete because it restricts at least:

1. modulus factor anatomy (must contain an ordered factor in the theorem window);
2. reduced residue `(a,N_G)=1` or reflected `(c,N_G)=1`;
3. the theorem controls only the centered discrepancy, retaining the `1/phi` principal term.

A partial arithmetic restriction destroys the full two-Möbius shell cancellation used by Route093. Therefore the factorable subsector's principal term cannot be set to zero, and the whole smooth shell cannot be deleted by this theorem.

This agrees with Route094/097's bookkeeping distinction: the complete-shell frontier remains the certified BC polygon even though a factorable reduced arithmetic anatomy extends farther.

---

## Hostile verdict ledger

### Verified / literature-dependent

- Maynard `prpstn:Zhang` has exactly the theorem architecture Route097 needs on a reduced factorable subsector.
- `mu` is explicitly allowed in the SW slot by the primary source.
- The Goldbach residue compatibility matches the nested `sup_b` / full-residue supremum exactly.
- The ordered factor-family average is already inside the theorem.
- Exact fixed-`epsilon` corridor:
  `22alpha-5gamma < 9-15epsilon`,
  `12alpha+5gamma < 9-15epsilon`.
- Epsilon-free projection:
  `22alpha-5gamma<9`,
  `12alpha+5gamma<9`.
- Diagonal open-limit endpoint: `t<9/17`.
- Rational witness `(t,rho)=(21/40,37/80)` with small-factor exponent `1/16` and binding `epsilon<1/800`.
- Reflected Goldbach orientation after `alpha<->gamma`.

### Qualification / correction

- `t<9/17` is not the literal endpoint for one already-fixed nonzero `epsilon_0`; the exact source-facing endpoint is `(9-15epsilon_0)/17`.
- `q_1,q_2` cannot be freely swapped. Their roles are theorem-asymmetric.
- Smooth coupled `b` weights require tensor separation; they are not literally permitted as one unsplit coefficient sequence. The separation is standard and costs only logs on a fixed-share interior box.

### Refuted promotions

- complete-shell extension past BC from Route097 alone;
- deletion of a whole Route093 shell or shell zero mode;
- silent inclusion of nonreduced `(a,N_G)>1` layers;
- any claim that the principal term on the factorable subsector is itself small;
- any post-theorem factor-family multiplier (none is needed, but adding one would misread the theorem);
- arbitrary internal swap of Maynard `q_1,q_2`.

---

## Files written

Only:

- `outputs/G199/TRACE.md`
- `outputs/G199/RESULT.md`

Final validation and durable-child completion are recorded below after the checks are run.

---

## Final validation and durable completion

- `git diff --check -- outputs/G199` passed with no diagnostics.
- `secret_scan` on `outputs/G199/*.md` returned no findings.
- Final `RESULT.md` SHA-256: `8cf936198fed05fb28ab13a10f37bfa446f6f19c3f4b5b4fbd206b9f55ba278a`.
- Initial `child-complete` was correctly fenced by historical spawn `spawn_aa1e84bbd7984b83` in `RECONCILE_REQUIRED`; its prior prompt-send outcome was ambiguous, so no replay was attempted.
- Read-only UIA inspection showed the historical HWND was absent. A subsequent read-only enumeration found exactly one current ChatGPT Chrome window in the Goldbach project, conversation `6a93990f-20f8-83e8-8e1e-1271a9c1e527`; LWS's auto-watch registry independently contained the same recent conversation id.
- `child-adopt` adopted that exact existing conversation without opening a page or sending anything, yielding authoritative worker `worker_05e1a311723d`.
- The stale spawn was terminalized through LWS's allowed `RECONCILE_REQUIRED -> COMPLETED` registry transition with `do_not_replay` and manual-supersede metadata, pointing to the adopted authoritative conversation/worker. This terminalization does **not** claim the historical ambiguous Send was positively observed; it records that the current exact conversation supersedes the unresolved dispatcher attempt.
- Retried durable completion succeeded:
  - durable task status: `completed`
  - legacy task state: `COMPLETED`
  - generation: `1`
  - protocol revision: `4`
  - completion ref: `sha256:8cf936198fed05fb28ab13a10f37bfa446f6f19c3f4b5b4fbd206b9f55ba278a`
- No browser open/send replay occurred during reconciliation.