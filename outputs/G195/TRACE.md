# G195 TRACE — hostile primary-source certification of the Route097 Maynard corridor

## Session / protocol state

- Durable child: `goldbach-g195-260830`
- New logical session: `s_d1ff3186b79d7e0f51b11ce2`
- Active run: `r_fcb1c76132095422da82cc70`
- Goal-mode plan used.
- Bound from the LWS repo with:
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g195-260830 --session-id s_d1ff3186b79d7e0f51b11ce2`
- Project writes confined to `outputs/G195/`.
- No Lean/lake command run.
- No git push/reset/rebase/clean run.

## Required task

Task packet: `tasks/G195.md`.

Requested hostile checks:

1. start before Poisson from `cd≡N (mod a)`;
2. verify coefficient hypotheses;
3. verify the Siegel–Walfisz slot;
4. verify factorable modulus structure;
5. verify residue primitivity;
6. verify `q_1,q_2` dyadic ranges;
7. retain Maynard's theorem `\varepsilon` losses;
8. verify smooth `log b/log d` separation;
9. verify whether the source is already `L^1` over the complete `q_1,q_2` family;
10. independently eliminate `\rho`;
11. stress-test `t=21/40, \rho=37/80`;
12. classify exact scope and principal/zero bookkeeping.

All twelve were addressed.

## Files read

### Protocol/task

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G195.md`

### Required route synthesis

- `synthesis/PARENT_ROUTE_089_BV_BC_root_bridge_to_high_high_parity.md`
- `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`
- `synthesis/PARENT_ROUTE_094_certified_symmetric_coordinate_phase_diagram.md`
- `synthesis/PARENT_ROUTE_096_minimal_post_BC_double_Mobius_theorem_target.md`
- `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`

### Additional exact-coordinate material read because G195 starts before Poisson

- `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`
- `synthesis/PARENT_ROUTE_088_symmetric_Poisson_Bettin_Chandee_candidate.md`

### Prior child under audit

- `outputs/G183/RESULT.md`
- `outputs/G183/TRACE.md`

### Primary source

- `outputs/G127/sources/maynard_III/Uniform.tex`
- title in source: James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*
- exact source label used: `prpstn:Zhang`, “Type II estimate near x^{1/2}”
- exact SW definition read at source label `eq:SiegelWalfisz`
- source notation convention for fixed `\varepsilon` read directly.

## Source hashes observed during audit

- `00_RESEARCH_PROTOCOL.md` — `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G195.md` — `5ece9709c749d106bab9ff358592a7248a364dd91ab33cdc5beefe2773ed05fa`
- Route089 — `2362b63ac798318b0e6d64761c437e41111e69d5d93c9619b9f44b3e8bb05a9e`
- Route093 — `128caf4a9645969dd7a3d75da0d3c511c21621f76d4bdf28b82a23435d2419e1`
- Route094 — `c32aa431ffd82800b717d2da38cdb952567312c65ae9a05930904ecf9c703327`
- Route096 — `9d0c1a824ac1671c05d500b6622066cafc3e24a21cf3c1082b59d38b8ef7dadf`
- Route097 — `b1f9b1de702963c10d5c5649e2743de47dc006f1dfa6e3a0ab2922500ff0464c`
- Route086 — `0d94e1659f8dac15ff571454916a800c0b46fccc340c921f2c9d831caa29d864`
- Route088 — `1aad200d0eb6cd86139c06f3ca44b0bb3731e89cdb2b69de58c492b7bd4ee9f6`
- G183 RESULT — `0114ac8996edde23da74c91014ccfd6bb4e21cbdb8da1b393028bbb40373dd36`
- G183 TRACE — `f08fa283e84c39bda384f12b6cd217cca0d1365e329f1fd7f222716571e75101`
- Maynard `Uniform.tex` — `e7c53eaf47783ec05f6a589a677038831cfd131e17de91e9b8ab81ad87133de1`

## Primary-source facts reconstructed independently

### Siegel–Walfisz definition

Maynard defines `\alpha_n` to be Siegel–Walfisz if for every `d,q`, reduced residue `a mod q`, and every fixed log power,

\[
\left|
\sum_{\substack{n\sim N\\n\equiv a(q)\\(n,d)=1}}\alpha_n
-
\frac1{\phi(q)}\sum_{\substack{n\sim N\\(n,dq)=1}}\alpha_n
\right|
\ll_A N\tau(d)^{O(1)}(\log N)^{-A}.
\]

The next source paragraph explicitly says this condition is satisfied by `\alpha_n=\mu(n)`.

### Zhang-style Type II proposition

The source assumes

\[
Q_1Q_2=x^{1/2+\delta},\qquad NM\asymp x,
\]

\[
Q_1^7Q_2^{12}<x^{4-10\varepsilon},
\]

\[
x^{2\delta+\varepsilon}Q_1<N<x^{1-\varepsilon}/Q_1.
\]

It allows divisor-bounded complex `\alpha_n,\beta_m`, with only `\alpha_n` required to be Siegel–Walfisz.

The conclusion is literally

\[
\sum_{q_1\sim Q_1}\sup_{(b,q_1)=1}
\sum_{q_2\sim Q_2}\sup_{\substack{(a,q_1q_2)=1\\a\equiv b(q_1)}}
|\text{centered product discrepancy}|
\ll_A x(\log x)^{-A}.
\]

This ordering matters: both dyadic factor families are already inside an absolute `L^1` theorem sum.

### Epsilon convention

The source says throughout the paper `\varepsilon` is one fixed small real number and remarks that `10^{-100}` would probably suffice. Therefore a witness needing only `\varepsilon<1/800` is compatible with the primary source.

## Exact pre-Poisson reconstruction

For `d>1`, Route086 has

\[
\sum_{ab+cd=N_G}\mu(a)\mu(c)\log b\log d.
\]

On a fixed smooth dyadic box, fixing `a,c,d` gives

\[
b=(N_G-cd)/a.
\]

The integrality condition is exactly

\[
cd\equiv N_G\pmod a.
\]

On `(a,N_G)=1`, any solution is automatically primitive with respect to the modulus:

\[
(cd,a)=1.
\]

Reason: if a prime `p|a` also divides `cd`, the congruence would force `p|N_G`, contradicting `(a,N_G)=1`.

The theorem-facing centered discrepancy is therefore exactly of Maynard's reduced-residue product form.

## Coefficient-slot audit

Chosen source mapping:

- Maynard `n` = Goldbach `c`;
- Maynard `m` = Goldbach `d`;
- `N_src=C=X^gamma`;
- `M_src=D=X^(1-gamma)`;
- `alpha_c=mu(c)` times separated smooth/multiplicative twists;
- `beta_d=(log d/log X)` times arbitrary separated smooth twists.

Why legal:

1. Maynard explicitly states `mu` is SW.
2. Smooth cutoffs / `c^{it}` twists preserve the SW estimate by partial summation, with only polylog losses for the truncated separation range.
3. `log d/log X` is bounded on the box and Maynard's beta-slot is arbitrary divisor-bounded.
4. Restoring the logarithm costs only `log X`.

## Smooth `log b` separation audit

Potential danger: the exact Route088 box has the coupled factor

\[
W_B((N_G-cd)/(aB))\log((N_G-cd)/a),
\]

which depends on both the modulus and the product variable. It cannot simply be inserted into a theorem whose coefficient sequences are independent of `q_1,q_2`.

Resolution used in G195:

1. split
   \[
   \log b=\log(N_G-cd)-\log a;
   \]
2. on a fixed macroscopic additive-share box, scale `u=a/A`, `z=cd/X`; the remaining coupled weight is smooth on a compact rectangle;
3. approximate it to arbitrary logarithmic accuracy by a separated Fourier/tensor expansion `sum f_j(u)g_j(z)` with total coefficient mass polylogarithmic;
4. Mellin-separate `g_j(cd/X)` into `c^{it}d^{it}` factors;
5. outer `f_j(a/A)` is bounded and discarded under Maynard's `L^1` absolute theorem sum;
6. `mu(c)c^{it}` remains the SW sequence; the `d` twist remains arbitrary bounded.

Thus the box/logarithm coupling costs only powers of `log X`, not a polynomial family factor.

Scope caveat: this argument uses the fixed-share smooth interior. A singular additive endpoint requires the separately certified endpoint machinery and was not silently folded into this audit.

## Factorable modulus audit

Because the target has `mu(a)`, only squarefree `a` contributes.

For an eligible target modulus choose one canonical factorization

\[
a=q_1q_2,
\]

with the theorem dyadic restrictions. For squarefree `a`, `q_1,q_2` are automatically coprime/squarefree.

The target's chosen pairs form a subset of Maynard's complete rectangular `q_1,q_2` sum. Therefore

\[
|\sum_{a\in F}\mu(a)\Delta(a)|
\le \sum_{\text{selected }(q_1,q_2)}|\Delta(q_1q_2)|
\le \sum_{q_1\sim Q_1}\sum_{q_2\sim Q_2}\sup|\Delta|.
\]

There is no factor-family restoration after the theorem. This is stronger than merely saying “multiple factorizations are harmless”: a canonical choice turns the target family into an actual subsum of a nonnegative primary-source `L^1` family.

The theorem's factor slots are asymmetric because the exponents are `7` on `Q_1` and `12` on `Q_2`. At the rational witness `q_1` is the large factor and `q_2` the small complement; swapping them fails badly.

## Residue compatibility audit

To avoid collision with the Goldbach variable `b`, denote Maynard's residues by `r_1 mod q_1` and `r mod q_1q_2`.

Take

\[
r=N_G\pmod{q_1q_2},\qquad r_1=N_G\pmod{q_1}.
\]

If `(N_G,a)=1`, then both residues are reduced and

\[
r\equiv r_1\pmod{q_1}.
\]

This matches the exact source supremum and needs no Chinese-remainder adjustment.

## Independent rho elimination

Set

\[
Q_1=X^rho,\quad Q_2=X^{alpha-rho},\quad delta=alpha-1/2,\quad N_src=C=X^gamma.
\]

Maynard factor inequality:

\[
7rho+12(alpha-rho)<4-10eps
\]

becomes

\[
12alpha-5rho<4-10eps.
\]

Maynard length window:

\[
x^{2delta+eps}Q_1<C<x^{1-eps}/Q_1
\]

becomes

\[
rho+2alpha-1+eps<gamma<1-rho-eps.
\]

So

\[
rho>(12alpha-4+10eps)/5,
\]

\[
rho<gamma-2alpha+1-eps,
\qquad rho<1-gamma-eps.
\]

Comparing the lower bound with the first upper bound gives

\[
22alpha-5gamma<9-15eps.
\]

Comparing it with the second gives

\[
12alpha+5gamma<9-15eps.
\]

No sign was imported from G183; these were rederived directly from the source conditions.

At `eps=0`, an exact-rational grid check on `alpha,gamma in [0.500,0.550]` found zero mismatches between existence of a `rho` interval and the two eliminated inequalities.

## Rational witness stress test

Input:

\[
alpha=gamma=21/40,
\qquad rho=37/80.
\]

Derived:

\[
delta=1/40,
\qquad alpha-rho=1/16.
\]

Factor inequality:

\[
7(37/80)+12(1/16)=319/80=4-1/80.
\]

Thus the source threshold `4-10eps` is met for `eps<1/800`.

SW lower exponent:

\[
rho+2delta=41/80<42/80=gamma.
\]

SW upper exponent:

\[
gamma=42/80<43/80=1-rho.
\]

Both SW margins are `1/80`, so the factor inequality is the tight condition.

BC comparison at the same point:

\[
E_1-1=13/800>0,
\qquad E_2-1=-1/64<0.
\]

Hence the point is strictly outside the BC polygon.

Exact endpoint gap:

\[
9/17-17/33=8/561.
\]

No attempted source-level refutation of the witness succeeded.

## Important bookkeeping correction: Maynard principal != Poisson zero

Maynard centers against

\[
P_M(a)=\frac1{phi(a)}\sum_{(cd,a)=1}(\cdots).
\]

Route088 Poisson for fixed coprime `a,c` has zero mode schematically

\[
P_P(a,c)=\frac1a\int (\cdots)\,dd.
\]

These are not identical. Even discretely,

\[
phi(a)^{-1}\sum_{(d,a)=1}F(d)
\]

is not equal to

\[
a^{-1}\sum_d F(d).
\]

In the post-BC high-high range `D` can be shorter than `a`, so no cheap long-interval averaging makes the difference disappear on a single box.

Therefore the result certified by Maynard is

\[
\text{actual reduced progression} - \text{reduced-residue AP principal}
\]

small on the factorable family. It is **not** a theorem directly saying the Route088 nonzero Poisson frequencies are small after subtracting the Poisson zero mode.

This does not refute Route097 as written narrowly, because Route097 says the principal is retained. It does refute any stronger interpretation that the factorable arithmetic subsector can be deleted boxwise or that its Maynard principal may be identified with Route093's complete-shell zero mode.

## Final classification

Certified:

- factorable, squarefree, reduced `a`-modulus subsector;
- fixed-share smooth `d>1` boxes;
- Maynard centered reduced-residue discrepancy;
- complete dyadic `q_1,q_2` family already inside theorem L1;
- source-epsilon corridor
  `22alpha-5gamma<9-15eps`, `12alpha+5gamma<9-15eps`;
- limiting corridor
  `22alpha-5gamma<9`, `12alpha+5gamma<9`;
- diagonal limiting endpoint `9/17`;
- witness `(21/40,21/40;37/80)`.

Not certified:

- inconvenient-factorization complement;
- `(a,N_G)>1` layers;
- d=1 atom;
- full complete-shell extension;
- deletion of the partial arithmetic principal;
- identification of Maynard's reduced-residue principal with Route088 Poisson zero.

## Files written

Only:

- `outputs/G195/TRACE.md`
- `outputs/G195/RESULT.md`

## Final validation ledger

- `git status --short -- outputs/G195`: only the task-owned untracked directory `outputs/G195/`, containing exactly `RESULT.md` and `TRACE.md`.
- `git diff --check -- outputs/G195`: exit 0.
- independent trailing-whitespace scan on `outputs/G195/*.md`: none.
- `secret_scan outputs/G195/*.md`: no findings.
- final `RESULT.md` SHA-256:
  `c98be77f78511afa48b5db772abb9db6b938c3f2de578f64e90a4e4fd143a9dd`
- initial `child-complete` was correctly blocked by stale spawn `spawn_f7e08df188fc44f8` in `RECONCILE_REQUIRED`; no replay was attempted.
- read-only UIA inspection of the existing Goldbach project exposed the exact G195 hyperlink
  `https://chatgpt.com/g/g-p-6a91643683808191ae3825afc8f1d7b4-goldbach-conjecture/c/6a930afd-0df8-83e8-8be8-c2b5acaf318c`
  together with a preview containing `goldbach-g195-260830` and the G195 task text.
- exact conversation adopted as worker `worker_fd4bcdf8dcce`; the stale spawn fence was resolved through the LWS Registry's allowed `RECONCILE_REQUIRED -> COMPLETED` transition, recording the UIA hyperlink evidence and `reconcile_no_replay=true`.
- durable completion succeeded with reference
  `sha256:c98be77f78511afa48b5db772abb9db6b938c3f2de578f64e90a4e4fd143a9dd`.
- durable task status: `completed`; generation `1`; protocol revision `4`; legacy task state `COMPLETED`.
