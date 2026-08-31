# G664 TRACE — M2 Möbius-modulus weighted refinement beyond Bettin–Chandee

Date: 2026-08-31  
Durable child: `goldbach-g664-260831`  
Logical session: `s_43943dc38b011923485ed349`

## Scope and protocol

Worked only under `outputs/G664`. No Lean/lake commands were run. No push/reset/rebase/clean was used. The fixed adversarial target was retained throughout; no target averaging was imported as a positive argument.

The G664 task was to attack the residual exponent of Route299 directly while exploiting the physical modulus coefficient `mu(d)` rather than treating it merely as an arbitrary `ell^2` sequence. The task explicitly required the full denominator and fixed-target numerator to survive every positive theorem attachment.

Dependency fence: G664 did not read `outputs/G648/RESULT.md` or `outputs/G648/TRACE.md`, and did not wait for or depend on G648. A later broad synthesis scan, after the independent baseline/no-go analysis was already obtained, surfaced Route311's parent statement that G648 had certified the same baseline Bettin–Chandee attachment. No G648-specific proof content was imported.

## Durable session

- Started fresh logical session: `s_43943dc38b011923485ed349`.
- Started Goal-mode plan with steps: read / bind / research / write / verify.
- Exact durable child id recovered from `tasks/G664_PROMPT.txt`: `goldbach-g664-260831`.
- Bound successfully with LWS `child-bind-session`.
- Session later resumed after a frontend/tool turn boundary; mathematical state was preserved in the Goal plan and filesystem.

## Project material read

Primary project inputs included:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G664.md`
- `tasks/G664_PROMPT.txt`
- `tasks/BATCH_19_G650_G665_MANIFEST.md`
- `synthesis/PARENT_ROUTE_299_candidate_M2_grouped_semiprime_Bettin_Chandee.md`
- `synthesis/PARENT_ROUTE_300_wave26_full_maintained_frontier.md`
- `synthesis/PARENT_ROUTE_310_wave27_partial_maintained_frontier.md`
- hostile-certified M2 route material around Routes249/268/285
- `outputs/G632/RESULT.md` and `TRACE.md` as the Route299 source child and theorem-interface ledger.

G632 was permitted project ancestry, not the active blind duplicate G648.

## Primary/source material inspected directly

### Bettin–Chandee

Cached primary TeX:
`outputs/G632/sources/bettin_chandee/bc.tex`

SHA-256:
`6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`

Inspected the definition of the trilinear fraction, the headline theorem, and the proof-level asymmetric estimate used by Route299. The source takes arbitrary coefficient sequences, so `mu(d)b_d` is a legal input but receives no arithmetic benefit from being Möbius.

### Wright I

Cached primary TeX:
`outputs/G632/sources/wright1_2604.25177/b-c_with_fixed_R_4.tex`

SHA-256:
`c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`

Inspected the fixed denominator-factor architecture. It is not a theorem averaging a family of fixed factors with Möbius signs.

### Wright II

Cached primary TeX:
`outputs/G632/sources/wright2_2608.27732/b-c_subdyadic_6_8-19.tex`

SHA-256:
`9ff5963ea621d44d980bd8d07a2994e93e9e0f66ef2a3e69c5a33efc28b24769`

Inspected the subdyadic trilinear theorem and the nearly balanced convolution theorem. The former requires genuinely short interval/congruence-class supports; the latter is a dispersion/Siegel–Walfisz convolution statement. No literal mapping was found that simultaneously preserves arbitrary material `h` weight, grouped semiprime support, physical `mu(d)` on the modulus, full denominator, and fixed target numerator.

### Banks–Shparlinski

Downloaded current arXiv source for arXiv:2506.08787 to child-owned `sources/`.

Archive SHA-256:
`23e99ae3aab01eb0f136ba38b3b010be2308cb7817099cfe18881e4d3e87a16b`

Extracted primary TeX SHA-256:
`4079a3adb195e9e610056813b6e893151bbab53ee55f3addff7da8c084433fdb`

The paper is William D. Banks and Igor E. Shparlinski, *Multiple sums with the Möbius function*. Its data theorem concerns weights `mu(n1 n2 n3)` on additive/bracket-polynomial equations `f(n1)+g(n2)+wp(n3)=M`; the source explicitly states binary analogues remain out of reach. It does not estimate the M2 reciprocal denominator packet or the multiplicatively coupled exact divisor relation.

### Shao–Shparlinski–Wijaya

Downloaded arXiv:2411.12113 to child-owned `sources/`.

Archive SHA-256:
`da2f6739299c8388c44c1514e650619056f14fdc308f3d7f2689b8c7ca5d6203`

Extracted primary TeX SHA-256:
`cfdd6ad457189dbddd9bce7fb80ce814c5ca486e96465cf365995912cddd51f3`

The paper is Xuancheng Shao, Igor E. Shparlinski, Laurence P. Wijaya, *Sums of Kloosterman sums over square-free and smooth integers*. The squarefree theorem concerns complete normalized Kloosterman trace functions for a prime modulus and weights the parameter by `|mu(n)|`, not the signed physical `mu(n)`. It is wrong-modulus and wrong-sign for G664.

### Dong–Robles–Zeindler guardrail

Read current cached arXiv metadata:
`outputs/G304/sources/arxiv_2601.00292_metadata.xml`

SHA-256:
`4b071722f9b91749406619232c6835bcec249aef75b7d87eaa80c5ea5e072dd6`

The current record says a missing `L^2` factor in equation (2.53) changes `L^5` to `L^7`; the rest of the argument remains valid but does not yield the advertised improved bound. No exponent from the withdrawn/corrected improvement was used.

## Current literature search

A focused current arXiv/web search was run for 2025–2026 combinations of Möbius, Kloosterman fractions, weighted Bettin–Chandee, and Wright. It surfaced the already-audited Wright I/II and corrected Dong–Robles–Zeindler papers, plus Banks–Shparlinski and older prime-modulus Möbius/trace work. No current primary theorem was found whose literal hypotheses provide the required signed Möbius-modulus reciprocal average. This is a literature scan, not an impossibility proof that no unpublished theorem exists.

## Mathematical reconstruction

### T1 — baseline scale

Set

`P=Q^beta`, `H=Q^(2 beta-1)`, `P^2=QH`, `x=m p1 p2`.

The direct packet has trivial size

`Q H P^2 = Q^(4 beta)`.

The maintained target is

`Q^2 H = Q^(2 beta+1)`.

So a full factor `H=Q^(2 beta-1)` must be recovered.

### T2 — Route299 Bettin–Chandee exponent

Using the proof-level asymmetric BC estimate at

`A=H`, `M=P^2`, `N=Q`, `theta=N0`,

the four total exponents are the known Route299 ledger

- `E1 = 4 beta - 1/8`
- `E2 = 3 beta + 3/8`
- `E3 = 18 beta/5 + 3/20`
- `E4 = 33 beta/10 + 3/10`.

On `4/7<beta<7/12`, `E3` is dominant. Therefore

`g_BC = 4 beta - E3 = 2 beta/5 - 3/20`.

### T3 — exact residual

The required extra exponent beyond BC is

`Delta_req = (2 beta-1) - g_BC = 8 beta/5 - 17/20`.

Endpoint arithmetic:

- beta=4/7: `Delta_req=9/140`.
- beta=7/12: `Delta_req=1/12`.

The derivative is `8/5`, hence the gap is monotone increasing.

A constant extra saving `Q^-delta` with `delta=1/12` wins pointwise at each strict beta<7/12 but has no fixed uniform margin as beta approaches 7/12. A uniform positive margin on the entire open strip requires `delta>1/12`, or beta-dependent `Delta_req(beta)+eta` with fixed eta>0.

### T4 — norm-only Möbius cannot help

On any nonzero smooth dyadic tensor,

`sum mu(d)^2 |b(d/Q)|^2 = Q^(1+o(1))`,

so

`||mu b||_2 = Q^(1/2+o(1))`.

Therefore the BC arbitrary-sequence norm is power-sharp for the actual coefficient. Any proof that has already replaced the modulus coefficient by its `ell^2` norm has irreversibly discarded the only feature G664 is supposed to exploit.

### T5 — exact Möbius opening

Used the exact identity

`mu(d) log d = -(mu * Lambda)(d)`.

On d~Q this turns the d-sum into

`sum_{uv~Q} mu(u) Lambda(v) ... e_{uv}(N0 h bar{x})`

up to a smooth `1/log d` factor.

This preserves the full denominator but creates a true four-variable object. Existing Wright I can fix one denominator factor, but it does not average the factor family. The previous exact restored factor ledger has the dominant branch

`E3(sigma)=E3(0)+sigma/2`

for fixed factor size `Q^sigma`. Even granting an optimistic external square-root restoration `Q^-sigma/2` merely returns to the BC exponent; it does not beat it by `Delta_req`.

### T6 — reciprocity orientation

For `(d,x)=1`, used

`e_d(N0 h bar{x}) = e_x(-N0 h bar{d}) e(N0 h/(d x))`.

Because `N0~Q^2`, `h~H`, `d~Q`, `x~QH`, the residual real phase is order one and smooth. The natural missing theorem is therefore an incomplete Möbius reciprocal sum modulo semiprime x:

`M_x(A)=sum_{d~Q} mu(d)b_d e_x(A bar d)`.

Since `x=Q^(2 beta)`, a saving `x^-eta` corresponds to `Q^(-2 beta eta)`. Hence the required semiprime-modulus exponent is

`eta_x_req = Delta_req/(2 beta) = 4/5 - 17/(40 beta)`.

Endpoint values:

- beta=4/7: `9/160`.
- beta=7/12: `1/14`.

### T7 — exact complete-then-Cauchy barrier

For the primitive layer, extend `a_d=mu(d)b_d 1_(d,x)=1` modulo x and write

`sum_d a_d e_x(A bar d) = (1/x) sum_k hat{a}(k) S(k,A;x)`.

Exact Parseval:

`sum_k |hat a(k)|^2 = x sum_d |a_d|^2 = x Q^(1+o(1))`.

Exact Kloosterman first-argument second moment for `(A,x)=1`:

`sum_k |S(k,A;x)|^2 = x phi(x)`.

Cauchy therefore gives

`<= (Q x)^(1/2+o(1)) = Q H^(1/2+o(1))`.

The original trivial d-sum is Q, so complete-then-Cauchy is worse by H^(1/2). Any spectral completion that uses only generic Fourier/Kloosterman L2 norms is therefore structurally incapable of supplying the missing gain.

### T8 — recent theorem interfaces

- Banks–Shparlinski: additive/bracket-polynomial three-variable Möbius theorem; no literal reciprocal M2 attachment.
- Shao–Shparlinski–Wijaya: prime-modulus complete Kloosterman trace and `|mu|`; wrong sign/modulus/interface.
- Wright II: subdyadic or SW convolution hypotheses, no literal signed modulus-weight mapping.
- Dong–Robles–Zeindler: corrected/withdrawn improvement; inadmissible.

No positive theorem attachment survived.

## Final theorem target

The clean future target is either:

1. a four-linear/signed-factor-modulus theorem for
   `sum_{uv~Q} mu(u)Lambda(v) sum_h sum_x alpha_x nu_h e_{uv}(N0 h bar{x})`
   beating BC by `Q^(Delta_req(beta)+eta)` after all family restoration; or
2. a direct incomplete semiprime-modulus Möbius reciprocal theorem for
   `sum_{d~Q} mu(d)b_d e_x(A bar d)`
   with saving at least `x^(eta_x_req(beta)+eta)`.

Both targets must retain the fixed numerator and full denominator. Neither is proved here.

## Files written

Child-owned artifacts currently include:

- `RESULT.md`
- `TRACE.md`
- downloaded/extracted primary sources under `sources/`

`SOURCE_MANIFEST.txt` records SHA-256 hashes for every downloaded/extracted child-owned primary-source file. `RESULT.sha256` and the final frozen/read-only state are added during the verification step.

## Exact diagnostic arithmetic

A `fractions.Fraction` check (diagnostic only, not a proof substitute) independently reproduced:

- at `beta=4/7`: `g_BC=11/140`, `Delta_req=9/140`, `eta_x_req=9/160`;
- at `beta=7/12`: `g_BC=1/12`, `Delta_req=1/12`, `eta_x_req=1/14`;
- the Bettin–Chandee branch `E3` is maximal at both endpoints and at the interior test `beta=23/40`.

No finite computation is used to assert an infinite cancellation theorem.

## Claim status

- baseline/theorem substitution: literature + proved algebra;
- exact gap and target exponents: proved;
- norm-only no-gain: proved structural lemma;
- Möbius opening: exact reduction;
- fixed-factor restoration comparison: architecture no-go, not universal impossibility;
- completion/Parseval barrier: exact proved architecture no-go;
- recent theorem non-attachments: source/interface audit;
- weighted BC/Wright refinement strong enough for full M2: open;
- M2: OPEN;
- Goldbach: OPEN.

## Freeze / verification record

Final `RESULT.md` SHA-256:

`410648c56028f0f404b4eed29798555705d0c5552aa93f1c48e4ca61bd0632fe`

`RESULT.sha256` was written with the same digest and `RESULT.md` was set read-only. Pre-freeze and post-freeze `git diff --check -- outputs/G664` passed; child-scope secret scans returned no findings. Final scope/hash/sidecar/read-only validation passed.

Durable completion succeeded for `goldbach-g664-260831` with:

`sha256:410648c56028f0f404b4eed29798555705d0c5552aa93f1c48e4ca61bd0632fe`

LWS reported `durable_task_status=completed` and legacy state `COMPLETED`.
