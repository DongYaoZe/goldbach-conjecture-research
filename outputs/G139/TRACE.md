# G139 TRACE — constructive signed Buchstab LP audit

Date: 2026-08-29  
Durable child: `goldbach-g139-260829`  
Logical session: `s_f6c63fdb27cd0c5bdfdfd07c`  
Active run: `r_bba2194dfa06495900ef771e`

## 1. Scope and constraints

Task: construct, if possible, a legal signed Buchstab/switching linear program for the exact Route006 centered packet at `alpha=N^(1/3)`, retaining the favorable alpha-rough `P2` parent together with negative `P1/P2` and deeper smooth-core children. Published one-sided sieve inequalities may be used only before signs are discarded and only with their source hypotheses.

Constraints obeyed:

- started a new Local Shell durable logical session in Goal mode;
- bound it to `goldbach-g139-260829`;
- wrote project files only under `outputs/G139`;
- no Lean or lake command was run;
- no push was performed;
- no shared synthesis file was edited.

## 2. Durable setup

New logical session:

`session_id = s_f6c63fdb27cd0c5bdfdfd07c`

Binding command, run in the LWS repository:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g139-260829 --session-id s_f6c63fdb27cd0c5bdfdfd07c
```

Binding returned successfully.

A Goal plan was created with stages: bind, read, audit, write, finalize.

## 3. Required project inputs read

Directly read:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.
- `tasks/G139.md`, SHA-256 `41661DB95B975266C883B4CD03DB20FC97A9A848F0C18B29EA22D49CBFD3E51C`.
- `outputs/G128/RESULT.md`, SHA-256 `E4DA7FC21A044E7BFA8B3DA74275332A21AE378081A4041B7052F6366A2F721D`.
- `outputs/G128/TRACE.md`.
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`.
- `synthesis/PARENT_ROUTE_069_eta_phase_minimal_survivor_and_signed_target.md`, SHA-256 `F0A3540802F9C3358FACB80A210B66DFAABB2644D76F886EB4ADC0C343FDC070`.
- `synthesis/PARENT_ROUTE_070_preCauchy_additive_product_interface.md`, SHA-256 `1C7A1D147A85C9F3CBFC0D4B7C3ABF48E25D9C3E771C06F9679F82EF380DCF86`.
- `synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md`, SHA-256 `FD1E9952719CC89FB19BC0EE4A96EABDD0A4D03C1BE894FA53AA74E762D8C980`.

Sibling task packets G137, G138, G140, G141, G142 were inspected only to avoid duplicating their assignments. Their conclusions were not imported.

## 4. Primary literature provenance

### Wu 2008

J. Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), arXiv:0709.3764.

Local primary PDF:

`outputs/G128/wu_0709.3764.pdf`

SHA-256:

`6715A00765161E566DF6CF12A8155474E9BCB07A3B2F198395A8334E35A42392`

Inspected the primary-source extraction around Lemmas 2.1 and 2.2, equations (2.1)--(2.6), including all definitions of `Upsilon_1,...,Upsilon_11`.

Source facts used:

- Lemma 2.2 has `kappa_2>kappa_1>=1/18`, `3kappa_1+kappa_2<1/2`, `3kappa_1-kappa_2<1/6`.
- Equation (2.3) explicitly drops `S_4` by non-negativity.
- Several later transformations are exact Buchstab equalities.
- Other transformations are one-sided comparisons.
- All extracted-prime `Upsilon` ranges in Lemma 2.2 start at `N^kappa_1`.

Conclusion: exact Buchstab equalities are safe LP equalities; the final Wu certificate is safe only as an inequality among nonnegative state masses, not after multiplication by a sign-changing Route006 coefficient.

### Runbo Li 2026

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78) (2026), 39--61.

Local primary PDF:

`outputs/G128/runbo_li_chen_2026.pdf`

SHA-256:

`1C0B3B34E42F55F6DDE4612DEF89316BF11C9555EEFEAC1A27827E12D3292E15`

Inspected Theorem 1.1, distribution Lemmas 2.1 and 2.2, the stated maximum level `19101/32000`, the Chen parameters `1/11.49` and `1/6.18`, equations (26)--(34), and the final combination.

Source constants recorded:

- `kappa_1=1/11.49=0.0870322019147...`;
- `kappa_2=1/6.18=0.161812297735...`;
- maximum stated Goldbach distribution level `19101/32000=0.59690625`;
- `D_{1,2}(N)>=1.9728 C(N)N/log^2N`;
- fourfold certificate constant `7.8912`;
- switched term `S_11<=1.30656 C(N)N/log^2N`;
- displayed neighboring constants `3.912436`, `2.835087`, `0.193502`, `0.183611` in equations (30), (31), (33), (34).

The switched estimates are one-sided bounds for nonnegative states. Runbo's stronger distribution changes available state estimates but not the sign legality.

### Matomaki--Zuniga Alterman 2025

K. Matomaki and S. Zuniga Alterman, *Weighted sieves with switching*, arXiv:2405.19063 / Math. Proc. Camb. Phil. Soc. 179 (2025).

Local primary PDF:

`outputs/G128/matomaki_zuniga_2405.19063.pdf`

SHA-256:

`D647614DF18640E77156C0B2C89CCE15024EE4DB30AEAD5B205D565D05F47E12`

Inspected Lemma 2.5 and Section 3 setup through Theorem 3.2.

Source facts used:

- `f(s)=0` for `0<s<=2`;
- `F(s)=2e^gamma/s` for `0<s<=3`;
- the bad switched term replaces `W(n)` by `W^+(n)=max(W(n),0)`;
- it then uses `|mu(n)|W^+(n)`;
- Theorem 3.2 uses equal original/switched level `0.267` to detect `(p,P3)` under its assumptions.

Conclusion: useful nonnegative switching constraints, but Möbius parity is explicitly erased.

### Maynard large-modulus inputs

James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*.

Local primary source archive:

`literature/maynard_2006.08250_source.tar`

SHA-256:

`C7AD67993081A9901AE8C7A6C2D6641AFAB3B3E645BB1DBF2CDFCB73F0550AF0`

The archive contains `Uniform.tex`; the local extracted text `outputs/G38/maynard_2006.08250.txt` was used for line-oriented inspection.

Inspected Theorems 1.1--1.3 and Propositions 5.1--5.4.

Relevant source facts:

- uniform residue classes are available for selected factorized moduli near/beyond the root;
- Proposition 5.1 allows divisor-bounded Type-II coefficients with one Siegel--Walfisz coefficient in its explicit range;
- Proposition 5.4 treats one small arbitrary factor and three smooth factors;
- the paper explicitly records unresolved balanced convolution geometries.

Also inspected the earlier well-factorable paper in `outputs/G40/maynard_well_factorable.pdf`, SHA-256 `04516B141DFAC689F317D533189EABF9B50CEC200706159AAA3D8DBE1E25BFB4`. Its setup fixes the residue class `a` as a fixed positive integer, so it cannot simply be reinterpreted with the varying Goldbach residue `N`; the uniform-residue paper is the relevant source when residue uniformity is needed.

Conclusion: these theorems can sharpen selected nonnegative LP leaf estimates but do not create a signed relation between complement factorization states.

### Assing--Blomer--Li

Edgar Assing, Valentin Blomer, Junxian Li, *Uniform Titchmarsh divisor problems*.

Local primary TeX:

`literature/assing_blomer_li_2005.13915.tex`

SHA-256:

`5805686CB7BF581FF50DC8BA02893F41D91DE3876DF944AA01827421C3B53A7F`

Inspected the introduction and Theorem `thm-a`.

The theorem gives an arbitrary-log-saving asymptotic, uniform in the long shift, for `sum Lambda(n) tau(sigma n+f)`, including the dual Titchmarsh geometry.

Conclusion: this is a legal positive divisor-moment input. It does not isolate least-prime logarithms, alpha-roughness, or the Boolean truncated Möbius coefficient `B_alpha(a)`.

## 5. Independent reconstruction of the endpoint states

Starting from the exact full-centered formula, independently re-derived:

`C(a,r)=B_alpha(a)-mu(a)mu(r)J_N(ar)`.

For fixed-power bulk:

`C(a,r)=B_alpha(a)+S(N)mu(a)mu(r)+o(1)`.

At `alpha=N^(1/3)`:

- `Omega(r)<=2`;
- `Omega(r)=2 => a<alpha`;
- `a<=alpha => B_alpha(a)=-Lambda(a)`.

First state coefficients:

- `a=1,r=P2`: `+S(N)`;
- `a=p,r=P2`: `-log p-S(N)`;
- `a=p,r=P1`: `S(N)-log p`;
- `a=p1p2<=alpha,r=P2`: `+S(N)`;
- `a=p1p2<=alpha,r=P1`: `-S(N)`;
- deeper `a<=alpha` states alternate with Möbius parity;
- `a>alpha` states require the truncated Boolean divisor pattern.

The strict `eta>1/3` large-large mismatch from earlier work is not reused at the endpoint.

## 6. Finite state-space construction

A finite legal LP was formulated by choosing:

- finite exponent boxes for each exposed smooth-core prime;
- finite extraction depth `K`;
- rough residual order `j=0,1,2`;
- the Boolean pattern of subset products below `alpha`;
- a macroscopic reflected-prime interval;
- a terminal state for deeper small-prime cores.

For exponent vector `u=(u_1,...,u_k)`, the exact derivative part is

`B_alpha/log N = sum_{J: sum_{i in J}u_i<=1/3} (-1)^|J| sum_{i in J}u_i + o(1)`.

This makes the Route006 objective a linear functional of nonnegative state masses after interval lower envelopes are taken.

Exact Buchstab identities become linear equalities. Wu/Runbo/MZA/source sieve estimates become oriented linear inequalities only on their matching nonnegative states.

A successful proof would be a dual certificate of this LP.

## 7. First LP obstruction: Wu/Runbo-blind semiprime band

Take a compact exponent interval `0<u_0<u<u_1<1/11.49` and a macroscopic semiprime complement

`m=pq~N`, `p=N^{u+o(1)}`, `q=N^{1-u+o(1)}`.

Its coefficient is

`S(N)-log p <= -(u_0+o(1))log N`.

Inspection of Wu Lemma 2.2 gives this configuration coefficient zero in every `Upsilon_i` term. Runbo's numerical architecture keeps the same first extraction threshold.

If the normalized state count is allowed at its natural positive-sieve scale `C(N)N/log^2N`, restoring the reflected `Lambda` and `log p` yields an `N`-scale signed allowance. The Route010 reserve is only `N/log N`.

Therefore a source inequality that merely gives a natural-scale positive upper bound cannot close the LP. One needs either:

- a state upper bound smaller by about `C(N)log N`, or
- a cross-state inequality forcing compensating derivative-positive mass.

No inspected source gives either.

This is a relaxation-strength statement, not a lower bound for the actual arithmetic blind-band population.

## 8. Second LP obstruction: Boolean crossing terminal

Created `signed_lp_probe.py`, which computes `B_alpha/log N` exactly for toy exponent patterns.

Output:

```text
u=(0.2, 0.2), sum=0.400, B/logN=-0.400000
u=(0.12,0.12,0.12), sum=0.360, B/logN=+0.360000
u=(0.09,0.09,0.09,0.09), sum=0.360, B/logN=-0.360000
u=(0.08,0.08,0.08,0.08,0.08), sum=0.400, B/logN=+0.400000
```

The alternating derivative-sized crossings persist with depth. Replacing the deep terminal by `|mu|`, `W^+`, or a positive total count destroys exactly the sign information that could pay for the negative semiprime children.

Hence finite truncation is rigorous only with an explicit terminal variable, and current sources provide no suitable signed terminal theorem.

## 9. Exact/source numerical probe

Task-local files:

- `signed_lp_probe.py`;
- `signed_lp_probe.txt`.

The probe prints:

- `kappa1=0.087032201914708`;
- `kappa2=0.161812297734628`;
- `theta_runbo=0.59690625`;
- endpoint linear-sieve `s=1.79071875`;
- `f(s)=0`;
- Runbo constants `1.9728` and `7.8912`;
- Route010 `e^gamma`;
- MZA threshold `0.267`;
- exact algebraic Boolean-core examples.

It separately labels as heuristic only:

- blind semiprime derivative integral `2 log(1/(1-kappa1))=0.182109338905...`;
- full `0<u<1/3` derivative integral `2 log(3/2)=0.810930216216...`.

These heuristic constants are not used in the rigorous verdict.

## 10. Hostile conclusion

The constructive part succeeds: there is a clean way to turn current sieve technology into a **legal signed-state LP** without the forbidden operation of multiplying a one-sided certificate by a sign-changing arithmetic weight.

The closing part fails with current sources:

1. the earliest negative semiprime state below `1/11.49` is invisible to the Wu/Runbo certificate;
2. Runbo's total `P2` lower constant does not allocate mass between favorable rough and unfavorable nonrough states;
3. the ordinary lower sieve at `N^(1/3)` has zero main term even at the stated record level;
4. MZA deliberately erases parity in its switched bad term;
5. Maynard improves nonnegative AP leaf estimates but supplies no complement-state sign coupling;
6. ABL supplies a positive `tau_2` moment, not the least-prime/Boolean logarithmic moment;
7. deeper alpha-crossing states carry alternating derivative-sized `B_alpha` signs, so an unsigned terminal estimate is structurally inadequate.

The missing theorem is a signed cross-state Buchstab/dispersion inequality before absolute values, compatible with the Route070 pre-Cauchy formulation.

No proof of Goldbach is claimed.
