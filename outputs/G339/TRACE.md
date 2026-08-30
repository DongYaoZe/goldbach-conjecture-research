# G339 TRACE — asymmetric Poisson orientation beyond the Route125 wall

Date: 2026-08-30
Durable child: `goldbach-g339-260830`
Logical session: `s_9ea5579c9975c4c94005ee2f`
Session run: `r_3de0a3c1d0d247266626b8fe`
Write scope: `outputs/G339/` only

## 0. Task discipline

G339 asks whether the now-certified Route125 zero-mode deletion changes the conclusion of G303 once one allows a genuinely asymmetric divisor lift: choose which factor in the exact `kappa*log` identity carries `kappa=mu*mu`, and then Poisson the longer of the two smooth solution variables. The target is an exact switching polygon or a no-go.

I started a fresh Local Shell durable logical session in Goal mode and bound it to `goldbach-g339-260830`. No Lean/lake command was run and no push was performed. Goldbach is kept OPEN throughout.

The task does not designate G303 as an independent duplicate forbidden to read; it explicitly cites Route303 as prior work. I read G303 only after independently reading the task, protocol, current parent routes and the relevant primary theorem.

## 1. Project sources independently read

Core files and SHA-256 values observed during this run:

- `tasks/G339.md`: `ae54fa0d76637549c01c7838461ce652198544c10cf2f8a6a78b90f4c0efc31c`.
- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `synthesis/PARENT_ROUTE_124_quotient_isolating_BC_endpoint_region_candidate.md`: `81dd5ecb3d0a811a1e9f39d1c779571068ee960e1a56e8665b18d73d54d2d8b0`.
- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`: `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`.
- `synthesis/PARENT_ROUTE_128_log_lift_zero_mode_deletion_candidate.md`: `5d3710eb983071cab6b1311675622e895c71dfc4773fc19405957738d8985918`.
- `synthesis/PARENT_ROUTE_135_complete_log_lift_BC_smooth_box_theorem.md`: `024cd34b8d0c0bffa2161c9d5b1d18cc1ae04ae22444fe38c212a4cfdd38c153`.
- `synthesis/PARENT_ROUTE_136_wave3_live_obstruction_map.md`: `0579f15ea07f8c6af1ba8fa8795e763c97baa0d95d02f37f04f6fffaf19a501c`.
- `synthesis/PARENT_ROUTE_138_prePoisson_Maynard_loglift_factorable_H5_candidate.md`: `500f1c78afe7e50b626cf43364f5996cac2c0da1d51bdca1cab81542d2d91842`.
- `outputs/G273/RESULT.md`: `6e47c34a14127c43a3f0d023108880eb133b7a29092229742ca9f9821a011e61`.
- `outputs/G273/TRACE.md`: `f20e64b549db0c09a83cea35cfc5342e15c30cb793ea9d3becae6cdfbcbcde76`.
- `outputs/G303/RESULT.md`: `ad37bc5d03b2b58e5e5d343e7105b700867c20384c6e5672c69dd03c53c29e3e`.
- `outputs/G303/TRACE.md`: `6e7b3028dd0d4dbac2562683f4d9149a473f56a801e901e532c3c5fcca38634f`.

Route128/135 are taken as the current hostile-certified project theorem that the Route125 zero mode is arbitrary-log small throughout the relevant central/macroscopic lifted geometry. G339 does not re-open that theorem. Route138 is a separate pre-Poisson factorable-modulus candidate and is not used to claim an asymmetric-Poisson gain.

## 2. Primary source audit

I independently decompressed and inspected the cached primary source

`literature/bettin_chandee_1502.00769_source`

SHA-256 `2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`.

Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769.

The relevant result is Theorem 1, source label `thm:boundTri`, printed pp. 2–3. It treats

\[
\mathcal B(M,N,A)=\sum_{a\sim A}\sum_{m\sim M,n\sim N\atop(m,n)=1}
\alpha_m\beta_n\nu_a e\!\left(\vartheta a\bar m/n\right)
\]

for arbitrary complex dyadic coefficient sequences and every nonzero real `vartheta`, with

\[
\mathcal B\ll \|\alpha\|_2\|\beta\|_2\|\nu\|_2
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}
\left((AMN)^{7/20+\varepsilon}(M+N)^{1/4}
 +(AMN)^{3/8+\varepsilon}(AN+AM)^{1/8}\right).
\]

The only reciprocal coprimality condition is `(m,n)=1`; there is no reduced-residue or `(vartheta,n)=1` hypothesis and no averaging in a Goldbach target. The following Remark (`ptrmk`, immediately after Theorem 1) permits a controlled smooth perturbation of the phase, replacing the conductor by the displayed perturbed conductor. This is the precise source needed for the reciprocity comparison of the two Poisson directions.

## 3. Exact coefficient structure: why a local favorable lift is not free

The Route125 identity is

\[
-\mu(y)\log y=(\kappa*\log)(y)
=\sum_{uv=y}\kappa(u)\log v,
\qquad \kappa=\mu*\mu.
\tag{3.1}
\]

Commutativity also writes it as `sum kappa(v) log u`, but this is a global reindexing, not permission to replace an arbitrary dyadic summand by its reflected one.

The exact unordered-divisor decomposition is

\[
\boxed{
-\mu(y)\log y
=\sum_{uv=y\atop u<v}
\big(\kappa(u)\log v+\kappa(v)\log u\big)
+1_{y=\square}\kappa(\sqrt y)\log\sqrt y.
}
\tag{3.2}
\]

Thus every off-diagonal unordered factor pair carries **both** coefficient placements. A rule that, for `u<v`, keeps only `kappa(u) log v` because it has the shorter arithmetic coefficient changes (3.1): it duplicates the easy orientation and drops the hard one.

The square diagonal in the additive core is harmless. On `u=v=r`, one has `ab+r^2=N`. Using `|kappa(r)|<=tau(r)`, the absolute diagonal is

\[
\ll \sum_{r\le\sqrt N}\tau(r)\tau(N-r^2)\log N
= N^{1/2+o(1)},
\]

up to fixed logarithms, hence `o(N/log N)`. The genuine issue is the two-term off-diagonal pair in (3.2).

The task-local checker verifies (3.1) and (3.2) exactly for `2<=y<=150` using formal prime-log exponent vectors, so no floating-point logarithm identity is being assumed.

## 4. All four Poisson orientations

Work first with one oriented term of (3.2). Let

\[
a\asymp A,\quad b\asymp B,\quad c\asymp C,\quad s\asymp S,
\qquad ab+cs=N,
\]

where `c` is the factor carrying `kappa(c)` and `s` is its smooth logarithmic partner. Put

\[
X:=AB,\qquad Y:=CS,\qquad X+Y\asymp N
\]

inside one fixed smooth additive-share cell. In the Route125 central/macroscopic geometry, `X,Y=N^{1+o(1)}`.

Let

\[
g=(a,c),\qquad a=ga_0,\qquad c=gc_0,\qquad N=gN_0,\qquad(a_0,c_0)=1.
\]

A solution requires `g|N`. The coefficient is kept exactly as `kappa(gc_0)`; it is not factored across `g`, matching the G301 correction recorded in Route125.

The reduced equation is

\[
a_0b+c_0s=N_0.
\tag{4.1}
\]

### 4.1 Poisson in the factor-smooth variable `s`

The congruence is

\[
s\equiv N_0\bar c_0\pmod{a_0}.
\]

The material dual length and phase are

\[
\boxed{H_s\asymp \frac{a_0}{S}\asymp\frac{AC}{gY},}
\tag{4.2}
\]

\[
\boxed{e\!\left(N_0h\frac{\bar c_0}{a_0}\right),}
\tag{4.3}
\]

with Poisson prefactor `S/a_0`.

### 4.2 Poisson in the other smooth variable `b`

Now

\[
b\equiv N_0\bar a_0\pmod{c_0},
\]

so

\[
\boxed{H_b\asymp \frac{c_0}{B}\asymp\frac{AC}{gX},}
\tag{4.4}
\]

\[
\boxed{e\!\left(N_0h\frac{\bar a_0}{c_0}\right),}
\tag{4.5}
\]

with prefactor `B/c_0`.

Therefore

\[
\boxed{\frac{H_b}{H_s}\asymp\frac{Y}{X}.}
\tag{4.6}
\]

The fixed-target Bettin--Chandee conductor is also exact. For `s`-Poisson the theorem-facing variables are `(h,c_0,a_0)` and

\[
\frac{(N/g)H_s}{(C/g)(A/g)}\asymp\frac NY,
\]

while for `b`-Poisson the exchanged variables give

\[
\frac{(N/g)H_b}{(A/g)(C/g)}\asymp\frac NX.
\]

Thus both conductors are `log(N)^{O(1)}` in the central/macroscopic geometry and require no target average.

In that same geometry `X/Y=log(N)^{O(1)}`, so the two dual lengths have **the same power exponent**, even if one physical smooth interval is longer by a fixed power. This is the exact compensation missed by a naive “Poisson the longer interval” heuristic.

The phases are also theorem-equivalent. Since `(a_0,c_0)=1`,

\[
\frac{\bar c_0}{a_0}+\frac{\bar a_0}{c_0}\equiv\frac1{a_0c_0}\pmod1.
\tag{4.7}
\]

After `h->-h`, (4.3) and (4.5) differ by the smooth reciprocity factor

\[
e\!\left(\frac{N_0h}{a_0c_0}\right),
\]

which is within Bettin–Chandee Remark `ptrmk` at the same conductor scale.

### 4.3 Reflected coefficient placement

The other term in the same unordered divisor pair has `kappa(s) log c`. Extract

\[
g'=(a,s),\qquad a=g'a_1,\qquad s=g's_1,\qquad N=g'N_1.
\]

Its two Poisson options are exactly

\[
\boxed{H_c^{\rm ref}\asymp \frac{a_1}{C}\asymp\frac{AS}{g'Y},
\quad
 e\!\left(N_1h\frac{\bar s_1}{a_1}\right),}
\tag{4.8}
\]

and

\[
\boxed{H_b^{\rm ref}\asymp \frac{s_1}{B}\asymp\frac{AS}{g'X},
\quad
 e\!\left(N_1h\frac{\bar a_1}{s_1}\right).}
\tag{4.9}
\]

Again their ratio is `Y/X` and their phases are related by the same inverse reciprocity identity.

These are all ordinary one-dimensional Poisson choices: for fixed reduced arithmetic coefficients the solution set of (4.1) has rank one, so there is no fifth independent frequency geometry hidden in a second transform.

## 5. Central exponent surfaces

Write

\[
A=N^\alpha,\qquad C=N^c,
\]

and use `X,Y=N^{1+o(1)}`. Then either Poisson direction for the oriented `kappa(C)` term has

\[
\boxed{H_C=N^{\alpha+c-1+o(1)}.}
\tag{5.1}
\]

For the reflected coefficient `S=N^{1-c+o(1)}`,

\[
\boxed{H_S=N^{\alpha-c+o(1)}.}
\tag{5.2}
\]

Three distinct switching surfaces must not be conflated:

1. the physical “which smooth variable is longer” surface for the `kappa(C)` term is `c=alpha` (`B` is longer for `c>alpha` and `S` for `c<alpha`);
2. the standard material-frequency surface is `c=1-alpha` from (5.1);
3. the reflected material-frequency surface is `c=alpha` from (5.2).

The physical longer-variable switch does **not** alter the power of `H_C`: both (4.2) and (4.4) remain `N^(alpha+c-1+o(1))` centrally.

At the headline Route125 point

\[
\alpha=\frac12,\qquad c=\frac{10}{19},
\]

the standard term has

\[
H_C=N^{1/38+o(1)},
\]

whereas the reflected companion has coefficient exponent `1-c=9/19` and

\[
\boxed{H_S=N^{-1/38+o(1)}.}
\tag{5.3}
\]

So a genuine kinematic switch **does exist**: exactly when the standard BC term reaches its wall, the reflected companion already has no material nonzero frequency. The obstruction is arithmetic, not geometric: (3.2) says the hard standard term has not disappeared.

## 6. Individual Bettin–Chandee polygon

For a single oriented term with coefficient exponent `c`, Route125’s coefficient norms and the primary theorem give

\[
E_1(\alpha,c)=\frac7{10}(\alpha+c)+\frac14\max(\alpha,c)+\frac3{20},
\tag{6.1}
\]

\[
E_2(\alpha,c)=\frac78(\alpha+c)+\frac18\max(\alpha,c).
\tag{6.2}
\]

The gcd sum costs only `N^{o(1)}`: for fixed `g|N`,

\[
\|\mu(ga_0)\|_2\ll(A/g)^{1/2},
\qquad
\|\kappa(gc_0)\|_2\ll\tau(g)(C/g)^{1/2}L^{3/2},
\]

and the frequency norm is `H_C^(1/2)L^{O(1)}`. No positive Cauchy step outside Bettin–Chandee is used.

Thus one oriented central term is solved off-zero if either

\[
\alpha+c<1
\tag{6.3}
\]

(by rapid smooth Fourier decay) or, for material frequencies,

\[
E_1<1,\qquad E_2<1
\tag{6.4}
\]

with fixed margin.

For `alpha>=1/2`, the relevant `E_1` boundary is explicitly

\[
14\alpha+19c<17\qquad(c\ge\alpha),
\tag{6.5}
\]

or

\[
19\alpha+14c<17\qquad(c\le\alpha),
\tag{6.6}
\]

with the corresponding `E_2` inequalities

\[
7\alpha+8c<8\quad(c\ge\alpha),
\qquad
8\alpha+7c<8\quad(c\le\alpha).
\tag{6.7}
\]

On the H5 boundary neighborhood the `E_1` inequalities are the binding ones.

At `alpha=1/2`, (6.5) gives exactly `c<10/19`; at `c=10/19`, `E_1=1` and `E_2=293/304`.

## 7. Exact pairwise switching wedge

Let an unordered central factor pair have exponents

\[
C=N^\beta,\qquad S=N^{1-\beta}.
\]

Because (3.2) contains both ordered coefficient placements, processing the pair by ordinary Poisson + Bettin–Chandee requires both `(alpha,beta)` and `(alpha,1-beta)` to lie in the individual good set (6.3)–(6.4).

For the Route111/H5 range `alpha>=1/2`, the resulting exact nonempty pairwise wedge is

\[
\boxed{1-\tau(\alpha)<\beta<\tau(\alpha),}
\tag{7.1}
\]

where

\[
\boxed{
\tau(\alpha)=
\begin{cases}
\dfrac{17-14\alpha}{19},&\dfrac12\le\alpha\le\dfrac{17}{33},\\[6pt]
\dfrac{17-19\alpha}{14},&\dfrac{17}{33}\le\alpha<\dfrac{10}{19}.
\end{cases}}
\tag{7.2}
\]

The wedge collapses at `alpha=10/19`; for `alpha>=10/19` no central unordered factor pair can have both coefficient placements inside the current rapid/BC region.

Exact cross-sections are

\[
\alpha=\frac12:
\qquad
\boxed{\frac9{19}<\beta<\frac{10}{19}},
\tag{7.3}
\]

\[
\alpha=\frac{17}{33}:
\qquad
\boxed{\frac{16}{33}<\beta<\frac{17}{33}},
\tag{7.4}
\]

and at

\[
\alpha=\frac{10}{19}
\]

the interval collapses to the single boundary point `beta=1/2`, where there is no fixed power margin.

Equivalently, the boundary curves are

\[
\frac{2+14\alpha}{19}<\beta<\frac{17-14\alpha}{19}
\quad\left(\frac12\le\alpha\le\frac{17}{33}\right),
\tag{7.5}
\]

\[
\frac{19\alpha-3}{14}<\beta<\frac{17-19\alpha}{14}
\quad\left(\frac{17}{33}\le\alpha<\frac{10}{19}\right).
\tag{7.6}
\]

This is the exact answer to the proposed switching search. There is a reflected short-frequency region, but it covers only the companion orientation. It never licenses deletion of the simultaneously present large-coefficient term.

## 8. Fixed-N, gcd and family restoration

The target `N` is fixed throughout. After either gcd extraction, necessarily `g|N` and the Bettin–Chandee phase parameter is `vartheta=±N/g`. The primary theorem is uniform in every nonzero real `vartheta`; it does not average it. It also does not require `(vartheta,denominator)=1`.

All outer restorations are subpower or logarithmic:

- `g|N`: `tau(N)=N^{o(1)}`;
- dyadic `(A,B,C,S)` and unordered-pair partitions: `log(N)^{O(1)}` with bounded overlap;
- positive/negative frequency signs and dyadic `h`: `log(N)^{O(1)}`;
- `kappa(gc_0)` is retained intact and its `L^2` norm costs only `tau(g)L^{3/2}` beyond square-root length;
- smooth separation of `1/log(cs)` and the logarithmic amplitudes costs fixed powers of `log N`;
- large Fourier frequencies are arbitrary-power small by integration by parts.

The square divisor diagonal was separated in Section 3 and is power-negligible. No family of size `N^rho` has been silently frozen.

## 9. Zero mode and current frontier

Route128/135 already certify

\[
Z^{(0)}(N)\ll_J N(\log N)^{-J}
\]

throughout the central/macroscopic Route125 lifted smooth-box geometry. The reflected orientation is the same exact lifted theorem after the names of the two divisor factors are exchanged, so this zero-mode result does not create a new asymmetry. G339 therefore keeps zero frequency out of the obstruction ledger.

At `alpha=1/2`, for `beta>=10/19`, the reflected companion is indeed easier and at the wall has no material nonzero frequencies by (5.3), but the `kappa(N^beta)` ordered term still lies on/outside the BC boundary. Thus the large-coefficient nonzero family survives exactly as Route135/136 state.

Route138 may cover a factorable reduced-modulus subsector by a different **pre-Poisson** Maynard mechanism. That does not alter the G339 conclusion about ordinary asymmetric log-lift + Poisson + Bettin–Chandee.

## 10. Exact checker

Created `outputs/G339/asymmetric_orientation_check.py`.

It verifies:

1. `kappa*log=-mu log` exactly for `2<=n<=150` using formal prime-log vectors;
2. the exact unordered-pair decomposition (3.2), including square diagonals;
3. `E1(1/2,10/19)=1`, `E2=293/304`;
4. the reflected exponent is `9/19` and `1/2+9/19=37/38<1`;
5. the pairwise cross-sections `(9/19,10/19)`, `(16/33,17/33)` and collapse at `alpha=10/19`;
6. representative exact rational slices of the equivalence between “both ordered terms are good” and (7.1).

Final checker output before RESULT freeze:

`G339 asymmetric orientation exact checks: PASS`

`alpha=1/2 pairwise BC/rapid band: 9/19 < beta < 10/19`

`switch: beta=10/19 => reflected exponent 1-beta=9/19 and H_ref=N^(-1/38)`

`pairwise wedge collapses at alpha=10/19, beta=1/2`

## 11. Conclusion prepared for RESULT

The task’s proposed switching phenomenon is real but not exploitable by a legal local reorientation. Poisson on the physically longer smooth variable does not shorten the central dual family at power scale. Reflecting the divisor lift makes the companion term short-frequency exactly where the standard term becomes hard, but exact convolution arithmetic contains both coefficient placements. The full rapid/BC pairwise polygon is the wedge (7.1)–(7.6), and there is no extension of the Route125 `10/19` wall from asymmetric ordinary Poisson alone.

A future gain would have to estimate the two-term paired coefficient
`kappa(u) log v + kappa(v) log u` jointly before arbitrary coefficient norms, exploit the internal `mu*mu` signs, or use a genuinely different theorem such as a pre-Poisson modulus-distribution input. Goldbach remains OPEN.
