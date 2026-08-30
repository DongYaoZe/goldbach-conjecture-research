# G83 TRACE — independent replication of the G80/G81 conflict

Date: 2026-08-29  
Durable child: `goldbach-g83-260829`  
Logical session: `s_43172645acb7760c7b1a7000`  
Active run: `r_d36ee671ba333267c9b9a289`

Scope: only `outputs/G83/` is written by this child. No Lean/lake command. No push.

## 0. Durable-session setup

Started a new Local Shell logical session, then started a Goal plan. The first attempt to execute the requested PowerShell binding command was mangled by outer-shell interpolation (`$env:PYTHONPATH` was stripped) and failed before binding. Retried with equivalent `cmd` environment syntax:

`set PYTHONPATH=src&& python -m lws child-bind-session goldbach-g83-260829 --session-id s_43172645acb7760c7b1a7000`

Binding succeeded.

Before child writes, `outputs/G83` did not exist. The repository was already broadly dirty/untracked from the parent and other children; those paths were treated as pre-existing state and not modified.

## 1. Required material read

Protocol/task:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G83.md`

Required prior children:

- `outputs/G70/RESULT.md`
- `outputs/G74/RESULT.md`
- `outputs/G78/RESULT.md`
- `outputs/G79/RESULT.md`
- `outputs/G80/RESULT.md`
- `outputs/G81/RESULT.md`

Required parent routes:

- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
- `synthesis/PARENT_ROUTE_006_BV_signed_scalar_criterion.md`
- `synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md`
- `synthesis/PARENT_ROUTE_014_budgeted_one_hole_extremizer.md`
- `synthesis/PARENT_ROUTE_053_reciprocal_high_divisor_log_difference.md`

Additional audit material used to resolve support semantics:

- `outputs/G54/RESULT.md`
- `outputs/G80/TRACE.md`
- `outputs/G81/TRACE.md`
- `tasks/G80.md`
- `tasks/G81.md`

Primary-source theorem text inspected directly:

- Assing--Blomer--Li, `literature/assing_blomer_li_2005.13915.tex`, especially Theorems `thm-a` and `PrimeAp`.
- Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, cached primary source `outputs/G58/_maynard_uniform.txt`, especially the weak complete-uniformity theorem and the three-factor good-error theorem.
- Wu 2008 canonical semantics were cross-checked against the primary-source reconstruction already preserved in G54; arXiv metadata for 0709.3764 was also checked independently.

## 2. First hostile check: make G80 and G81 use one function

Both children agree on the physical algebra. For squarefree `m=kd`, the Route006 physical coefficient is `-mu(d)log d`. For canonical `m=p1p2p3`, the mutual-high pair gives

`-log(p1p2)+log p3 = log(p3/(p1p2))`.

The remaining low complementary moduli `k=1,p1,p2` give

`+log(p1p2p3)-log(p2p3)-log(p1p3) = -log p3`.

Thus the disputed function is exactly

`L_low(N) = - sum_C log(p3) Lambda(N-p1p2p3)`

on the canonical Route053 support `C`. G80 calls it `L_low`; G81 calls it `R_low`. There is no singular-series factor, centered mean, or alternate Lambda normalization in either object.

This eliminated the possibility that the apparent conflict came from comparing a physical sum to a centered discrepancy.

## 3. Stress-test of G80's varying-target construction

G80 selects primes in

- `[0.60 X^(1/4),0.61 X^(1/4)]`,
- `[0.70 X^(1/4),0.71 X^(1/4)]`,
- `[0.45 X^(1/2),0.46 X^(1/2)]`,
- `[X,1.01X]`,

and defines `N=p1p2p3+q`.

Independently recomputed:

- `m in [0.189X,0.199226X]`;
- `N in [1.189X,1.209226X]`;
- all primes odd for large X, hence N even;
- `p1<p2<p3`, squarefree and uniquely ordered;
- `q>X>m`, hence `(m,N)=1` and the reflected value is a proper prime;
- `p1p2 in [0.42,0.4331]sqrt(X)`, `p3 in [0.45,0.46]sqrt(X)`.

For any fixed parent `L`, both mutual-high factors exceed `alpha_L(N)=sqrt(N)/log^L N` eventually. The low high divisors `m,p2p3,p1p3` exceed alpha by power margins, so the exact moving endpoint retains `k=1,p1,p2`.

The Wu/U7 lower exponent `g=1/2-3/11.49=0.238903...` is strictly below 1/4, so the fixed-ratio quarter-scale `p1` eventually exceeds `N^g`; the other ordered-factor inequalities also hold with power room. Thus the construction does not accidentally leave the canonical residual-prime branch.

## 4. Independent PNT constant calculation

PNT in fixed-ratio intervals gives

`#I1 = (0.04+o(1)) X^(1/4)/log X`,
`#I2 = (0.04+o(1)) X^(1/4)/log X`,
`sum_I3 log p3 = (0.01+o(1)) X^(1/2)`,
`sum_Iq log q = (0.01+o(1)) X`.

Product:

`(1.6e-7+o(1)) X^2/log^2 X`.

The target interval length is `0.020226X`, so it contains only

`(0.010113+o(1))X`

even integers. Pigeonhole gives an even N with coefficient

`C_X = 1.6e-7 / 0.010113 = 1.5821220211608937e-5`

in `X/log^2X` units. Since `N<=1.209226X`, the corresponding N-normalized limsup constant is at least

`C_N = C_X / 1.209226 = 1.3083757884472331e-5`.

Choosing `X_j=2^j` gives disjoint target intervals, hence infinitely many distinct targets.

Important logical observation: this never requires a fixed-target lower bound for two simultaneous linear prime forms. The four primes are chosen independently first; N is then defined. That is why the parity objection raised in G81 does not apply to refuting a uniform all-even statement.

## 5. Exact point where G81 overreaches

G81's literature/interface conclusion is mostly retained: the checked existing theorems do not yield an off-the-shelf fixed-target little-o or a parent-budget constant for this exact weighted cell.

The invalid inference is its final sentence that the mathematical little-o itself is “not refuted” because a lower bound for the exact fixed target would be parity-hard. Uniform little-o only requires one infinite violating subsequence to fail. The PNT averaging construction supplies that subsequence by varying N.

So the reconciliation is:

- G80: all-even uniform little-o is false — **verified**.
- G81: surveyed fixed-target tools do not prove little-o — **compatible and useful**.
- G81: therefore little-o remains mathematically unrefuted — **false**.

## 6. Primary-source interface cross-check

Assing--Blomer--Li's `thm-a` has a nonzero divisor-weight main term with arbitrary log-saving error. Their `PrimeAp` permits a large numerator but does not impose a prime complementary quotient with an arbitrary balanced-semiprime selector. This supports G81's interface warning only.

Maynard III explicitly says complete residue uniformity beyond square root is obtained for moduli with conveniently sized factors; its weak theorem requires a factor near `x^(1/10)`, and its good-error theorem uses three factors. The balanced `p1p2` modulus with both primes near `x^(1/4)` does not fit those displayed hypotheses. Again this does not affect the PNT average.

## 7. Finite reproducibility

Created `sanity_check.py` and captured `sanity_check.txt` under this child directory only.

The script checks `X=10^8,10^12,10^16` with deterministic 64-bit Miller--Rabin primality, target parity/coprimality, target interval, high-divisor inequalities for `L=1,2,10`, exact low/mutual/full coefficient identities, and all averaging constants.

Captured result ends with `ALL_ASSERTIONS_PASSED`.

Representative `X=10^12` case:

`p1=601, p2=701, p3=450001, q=1000000000039, N=1189585871340`,

with `gcd(m,N)=1`, `p3/(p1p2)=1.068122...`, and coefficients

- low `=-13.017005083966... = -log p3`;
- mutual `=0.065902262396... = log(p3/(p1p2))`;
- full `=-12.951102821570... = -log(p1p2)`.

Computation is only a finite sanity check; the infinite result rests on the PNT proof.

## 8. Final mathematical disposition

The exact theorem and constants are frozen in `RESULT.md`.

Core verdict: `limsup_even (-L_low(N)) log^2N/N >= 1.3083757884...e-5`, so uniform all-even little-o is rigorously false. This does not produce Goldbach counterexamples and does not close the Route010/014 one-sided counterexample budget.

## 9. Freeze / completion

Frozen `RESULT.md` SHA-256, independently matched by `certutil` and Python:

`5a979cc1af847fa4f55ada2de603d285d82c3b4dad8f62842d82e3356372714f`

Recorded in `RESULT.sha256`.

LWS completion call used:

`python -m lws child-complete goldbach-g83-260829 --completion-ref sha256:5a979cc1af847fa4f55ada2de603d285d82c3b4dad8f62842d82e3356372714f --json`

LWS returned `durable_task_status=completed`, `generation=1`, `protocol_revision=4`, `legacy_task_state=COMPLETED`.
