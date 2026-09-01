# G861 TRACE — exact Stage-B moving-discrete-family extraction

Date: 2026-09-01
Owned scope: `outputs/G861/` only
Fixed target: one adversarial even integer `N` throughout

## 1. Task and protocol gate

Read `tasks/G861.md` and `00_RESEARCH_PROTOCOL.md` before substantive work. The task is deliberately narrower than a new Stage-B proof: starting from frozen G813/G814, identify the *literal* hard-prime-dependent discrete family hidden by the conservative notation `w_n`, and either separate it into source-admissible coordinates or isolate the smallest remaining vector family. The already-solved reciprocal-phase collapse is not reopened.

The direct baseline records were read and hash-validated where hashes exist: G724, G752, G813 and G814. The exact one-copy ancestry was then traced through G529/G550/G562/G645/G706/G720 and the Route125/205/equality records.

Dependency chronology required by the task:

- G824 was unfinished at G861 dispatch. During G861 it became read-only/hash-valid; its RESULT hash currently matches `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`. It concerns another axis and is not used positively here.
- G830 still has no `RESULT.sha256` at the G861 dependency gate. It is provisional only and is not used.
- Directly relevant sibling successors G812, G815, G816 and G817 were checked after the independent ancestry reconstruction. Their RESULT files are read-only/hash-valid. They are used as frozen corroboration, not as substitutes for the explicit extraction below.

No target averaging is used. No sign is resurrected after positivity.

## 2. What G813/G814 actually leave open

Frozen G813 correctly rejects the inference

`alpha_n(h,r,p)=c_h mu(r) w_n(h,r,p)`

`=> w_n is automatically independent of n or polylog-projective`.

At that point `w_n` was intentionally typed broadly enough to retain one-count, support/localizer, gcd/numerator, fixed-target and other physical restrictions. Thus the absence of an equality-specific dependency proof was a genuine theorem-interface gap.

Frozen G814 separately repairs the on-shell/off-shell criterion for the already-collapsed reciprocal phase. G861 does not revisit that phase. It asks instead whether the broad *permission* for `w_n` to move reflects an actual discrete moving predicate in the physical ancestry.

## 3. Return to the pre-black-box physical packet

The repeated pre-positive packet in G529/G550/G562/G720 is

\[
\frac1H\sum_h c_h\sum_{n\asymp P}\eta_n
\sum_{r\asymp R}\mu(r)
\sum_{p\asymp G}^{p\,\mathrm{prime}}
\Gamma_{n,h}(r,p)
 e_n(-Nh\overline{rp})e\!\left(\frac{Nh}{rpn}\right).
\tag{T3.1}
\]

The ancestry explicitly describes `Gamma` as the bounded deterministic one-count selector plus controlled smooth localizers and exact gcd restrictions. The fast modular reciprocal phase is outside `Gamma`. The hard grouped coefficient `eta_n` is subsequently reassembled, at equality, to the genuine von Mangoldt/prime family `Lambda(n)` plus already-certified fixed-power-small pieces.

Thus `w_n` in the later Gram notation is a safe joint container, not itself evidence for a new arbitrary `n`-dependent selector.

## 4. Physical Stage-B geometry

On one compact strict prime-residual equality cell put

\[
Q_0=N^{1/2},\quad P=N^\beta,\quad H=N^{\beta-1/2},
\]
\[
R=H^2=N^{2\beta-1},\quad
G=N^{3/2-2\beta},\quad
D=H^3=N^{3\beta-3/2}=P/G.
\tag{T4.1}
\]

After material gcd descent write

\[
h_i=e a_i,\qquad (a_1,a_2)=1,\qquad c=k/e\ne0,
\]

and group the two physical sides by

\[
A=a_2r_1,\qquad B=a_1r_2.
\tag{T4.2}
\]

The G724 affine-prime incidence is

\[
A p_1-B p_2=c n,
\qquad p_1,p_2\asymp G,\quad n\asymp P\text{ prime}.
\tag{T4.3}
\]

Equation (T4.3) is the detector/incidence kernel to which G724 is applied. It is not a coefficient mask to be placed inside `w_n`.

`CHECKER.py` verifies exactly on the strict strip that

\[
2(2\beta-1)-(3\beta-3/2)=\beta-1/2>0,
\]

so `R^2>D`. It also verifies `H,R,G,D<P` in the required exponent sense.

## 5. Complete discrete dependency inventory

### 5.1 One-count selector

If a slope `A\asymp D` contained two distinct physical residual primes `r,r'\asymp R`, then `rr'\gg R^2>D\asymp A`, impossible for large `N`. Hence each populated slope contains at most one residual prime in the physical window.

Define `J_A(A)` to be the exact indicator that `A` carries the legal one-count residual representation and inherited window labels, and define `J_B(B)` similarly. Then the exact prime-residual one-count mask is

\[
J_A(A)J_B(B).
\tag{T5.1}
\]

It has no hard-`n` dependence and creates no representation multiplicity.

### 5.2 Hard-prime unit/gcd conditions

All supported material/slope/residual/giant variables are below `n\asymp P` by a fixed power on the strict cell. Therefore for prime `n`,

\[
(n,r_ip_iA B)=1
\]

automatically. Also `|h_i|<n` on the maintained material range. Hence

\[
n\mid Nh_i\Longrightarrow n\mid N.
\tag{T5.2}
\]

Since `P>N^{1/2}`, a fixed `N` has at most one prime divisor in the hard box. Thus the only literal discontinuous hard-`n` target predicate remaining before exceptional deletion is

\[
E_N(n):=1_{n\mid N},
\qquad |\operatorname{supp}E_N\cap[n\asymp P]|\le1.
\tag{T5.3}
\]

In the maintained nonprincipal centered packet this exceptional layer is already zero/fixed-power-small after the exact centered reassembly. Even if retained, it is a rank-one singleton error, not a long moving Gram family.

### 5.3 `(AB,cn)=1`

Because `A,B<n` and `n` is prime,

\[
(AB,cn)=1\iff(AB,c)=1.
\tag{T5.4}
\]

The right-hand side depends only on the bounded nonzero integer `c`. It is a finite product of sidewise local exclusions and contains no `n` coordinate.

### 5.4 Cross-slope coprimality

The physical mask `(A,B)=1` is independent of `n`. Before major/minor splitting use the globally valid exact projector

\[
1_{(A,B)=1}
=\sum_{d\ge1}\mu(d)1_{d\mid A}1_{d\mid B}.
\tag{T5.5}
\]

G752's exact `L^2` ledger gives, for the `d` component,

\[
\|F_{A,d}\|_2^2,\ \|F_{B,d}\|_2^2
\ll \frac Pd(\log N)^{O(1)}.
\tag{T5.6}
\]

Thus absolute projective restoration costs

\[
\sum_{d\le D}\frac Pd(\log N)^{O(1)}
\ll P(\log N)^{O(1)}.
\tag{T5.7}
\]

No Mobius cancellation is claimed here. The finite `d|c` identity is not substituted inside separated arc pieces.

### 5.5 Fixed-target divisor faces and numerator gcd layers

Conditions involving divisibility of the fixed target `N` by residual/giant physical primes are conditions on the side variables (or sparse fixed-target exceptional faces), not a moving predicate in `n`. Irving-style numerator gcd layers are functions of the fixed numerator `Nh` and reciprocal pair variables; they are restored with the already-certified convergent reciprocal weights and are independent of the running hard modulus.

### 5.6 Prime diagonal

On exact incidence a common prime `p_1=p_2=p` would imply

\[
p(A-B)=cn.
\]

For large `N`, `p<n`, `(p,n)=1` and `p>|c|`, contradicting `p|cn`. Hence the prime diagonal is empty on the exact physical shell. It is not an `n`-moving selector.

### 5.7 Signs and root-number chronology

On the prime-residual Gram pair, `mu(r_1)mu(r_2)=+1`; this is only recorded after the physical two-copy pairing and is not used as a cancellation gain. Root-number arithmetic has already been spent in the exact centered/reciprocal reassembly. No root-number or residual sign is reintroduced as a new hard-`n` coordinate.

## 6. Smallest genuine moving discrete family

The preceding inventory is exhaustive for the discrete contents explicitly listed in the physical ancestry. Therefore:

\[
\boxed{\text{generic prime-residual Stage-B cell: no nonexceptional discrete hard-}n\text{ mask remains}.}
\tag{T6.1}
\]

If the target-divisor exceptional layer is retained instead of deleted first, the smallest literal moving discrete family is exactly the singleton coordinate `E_N(n)=1_{n|N}` of (T5.3). It needs no vector-valued hard-prime theorem.

This is the central G861 resolution of the G813 typing gap: G813 correctly demanded a proof; G861 finds that the broad `w_n` type had more freedom than the actual physical coefficient.

Frozen G812, G815 and G817 were then checked as independent corroboration. All three arrive at the same physical inventory by different routes: one-count is `n`-independent, hard-prime gcds are automatic, `n|N` is at most one prime, root-number data are already spent, and the remaining nonexceptional `n` dependence is smooth/local plus the intended `Lambda(n)` prime factor.

## 7. The actual theorem-facing coefficient before G724

After removing the fixed-power exceptional layers and extracting the exact discrete projectors, the generic coefficient may be written schematically but literally in dependency type as

\[
\begin{aligned}
W_{\mathrm{gen}}(A,p_1;B,p_2;n)
={}&\Lambda(n)\,\omega_P(n)
J_A(A)J_B(B)
T_A(N;A,p_1)T_B(N;B,p_2)\\
&\times 1_{(A,B)=1}1_{(AB,c)=1}
C_A(A,p_1)C_B(B,p_2)
\Psi\!\left(\frac AD,\frac{p_1}G;\frac BD,\frac{p_2}G;\frac nP\right).
\end{aligned}
\tag{T7.1}
\]

Here:

- `omega_P` is the ordinary smooth hard-prime box weight;
- `J_A,J_B` are the exact one-count selectors;
- `T_A,T_B` contain fixed-target side restrictions/window labels;
- `(A,B)=1` is kept by (T5.5);
- `(AB,c)=1` is finite-cost;
- `C_A,C_B` include the physical material coefficients after the exact slope labels are recovered;
- `Psi` consists only of the inherited fixed-dimensional smooth/localizer amplitude (and any already-certified slow smooth factor). G861 does not reopen the reciprocal-phase identity.

The material labels are crossed by the affine geometry (`h_1` is recovered from the opposite slope label and vice versa), but this is still `n`-independent side/cross-side data; it is not a hard-prime moving selector.

## 8. Exact/projective separation

The discrete factors in (T7.1) already have an exact separation:

1. `J_AJ_B`, target side masks and material side factors are `n`-independent;
2. `(AB,c)=1` has `O_c(1)` finite side components;
3. `(A,B)=1` has the exact Mobius projective expansion (T5.5) with logarithmic absolute `L^2` cost;
4. the optional `E_N(n)` exceptional coordinate is a singleton error.

For the genuine smooth remainder, frozen G583/G603 give a concrete `C^{12}`/Abel normalization with bounded total variation after the already-accounted Route125 lift. Frozen G418/G528 give the corresponding fixed-dimensional smooth tensor principle in its actual scope. Thus, for every fixed `E>0`, on a normalized compact cell one may write

\[
\Psi(x,y,z)
=\sum_{\rho\le (\log N)^{C(E)}}
 a_\rho u_\rho(x)v_\rho(y)t_\rho(z)
+O((\log N)^{-E}),
\tag{T8.1}
\]

with total coefficient/seminorm mass `(log N)^{O_E(1)}` and every `t_rho` a fixed smooth function of `z=n/P`. Equivalently, the direct Stieltjes version has bounded/fixed-polylog projective variation and no need to discretize the measure.

After tensoring (T8.1) with (T5.5),

\[
W_{\mathrm{gen}}
=\sum_{d,\rho}
\mu(d)a_\rho
U_{d,\rho}(A,p_1)V_{d,\rho}(B,p_2)
\Lambda(n)\omega_P(n)t_\rho(n/P)
+W_{\mathrm{err}}.
\tag{T8.2}
\]

For each component the exact G724 injectivity/Parseval ledger gives

\[
\|F_{A,d,\rho}\|_2^2,
\|F_{B,d,\rho}\|_2^2
\ll \frac Pd(\log N)^{O_E(1)}.
\tag{T8.3}
\]

Therefore

\[
\boxed{
\sum_{d,\rho}|a_\rho|\,
\mathcal T(t_\rho)
\|F_{A,d,\rho}\|_2
\|F_{B,d,\rho}\|_2
\ll P(\log N)^{C_E}
}
\tag{T8.4}
\]

for some fixed `C_E`, where `T(t_rho)` records the fixed smooth hard-prime seminorm required by the prime Fourier source. No polynomial count of slopes occurs in the projective rank.

The uniform `O((log N)^-E)` smooth remainder is controlled in the same two-side Parseval/incidence norm at `P^2(log N)^(-E+O(1))`; `E` may be chosen after the finite restoration exponent is fixed.

## 9. Prime-Fourier admissibility

The hard-prime scalar coordinates in (T8.2) are

\[
\Lambda(n)\omega_P(n)t_\rho(n/P),
\tag{T9.1}
\]

not arbitrary bounded sequences. Primary/current source checks on 2026-09-01:

- H. A. Helfgott, *Minor arcs for Goldbach's problem*, arXiv:1205.5252v4, current listed version 2013-12-30. The paper's basic object is the smoothed von-Mangoldt exponential sum and its main theorem is stated for controlled smooth weights.
- H. A. Helfgott, *Major arcs for Goldbach's problem*, arXiv:1305.2897v4, current listed version 2014-04-14. It develops major-arc formulas for a broad controlled smooth-weight class.

No withdrawal or later corrected replacement was shown by the current arXiv records checked. G861 uses these sources only to identify (T9.1) as the appropriate theorem-facing smooth prime class; no assertion is made for arbitrary `t_n`.

## 10. What G861 resolves and what it does not

G861 resolves the **moving-discrete-family blocker** itself:

- there is no generic positive-density discrete `n`-moving one-count/support/gcd/target mask before G724;
- the only literal discontinuous hard-`n` exception is the at-most-one-prime target-divisor layer;
- all remaining nonexceptional `n` dependence is the intended `Lambda(n)` prime coordinate multiplied by a fixed-dimensional smooth/BV localizer;
- the exact cross-slope discrete projectors have finite/logarithmic projective cost;
- the resulting smooth hard-prime coordinates are source-admissible, with controlled polylog projective `l1/L2` mass.

This discharges the particular uncertainty left by G813 about the *existence and complexity of a remaining discrete moving family*. G861 does not, by itself, re-audit every major/minor estimate in G724/G752 or the G814 main-functional compatibility condition, so it does not independently promote the entire Stage-B route. Frozen G812 separately claims that integrated closure; G861 does not use that global conclusion as a premise.

U1 Stage A, whole U1 equality, and binary Goldbach remain OPEN.

## 11. Diagnostic computation

`outputs/G861/CHECKER.py` uses exact rational arithmetic to verify the exponent inequalities behind residual-prime one-count and the fact that all material/slope/residual/giant scales lie below the hard-prime exponent throughout the relevant strict strip. It returned PASS. This is diagnostic only; the dependency inventory above is the mathematical argument.

No Lean/lake command was run. No push was performed. All writes are under `outputs/G861/`.

## 12. Final validation before freeze

Pre-freeze validation completed after the mathematical text stabilized:

- reran `outputs/G861/CHECKER.py`: PASS;
- scoped file set contained only `CHECKER.py`, `RESULT.md`, and `TRACE.md` under `outputs/G861/`;
- scoped `git status --porcelain=v1 -- outputs/G861` showed only the owned untracked directory;
- `git diff --check -- outputs/G861` reported no tracked whitespace error;
- an explicit scan of all owned files found no trailing whitespace;
- Local Shell MCP `secret_scan` over `outputs/G861/*` returned no findings;
- durable child id `goldbach-g861-260901` was successfully bound to logical session `s_31634230a95417913be78fe4`.

No browser mutation or prompt replay was performed during this child execution.

## 13. Durable completion receipt

The durable child registry accepted completion after RESULT freeze:

- child task id: `goldbach-g861-260901`;
- durable task status: `completed`;
- legacy task state: `COMPLETED`;
- completion reference: `sha256:7382e5f6385fd0d8adf5991937fb38c17434aae2d1404c94728c9e2251b1a8f0`.

This receipt is appended to TRACE only. The frozen `RESULT.md` and its SHA-256 are unchanged.
