# G151 TRACE — hostile audit of the entire subpower centered major packet

Date: 2026-08-29  
Durable child: `goldbach-g151-260829`  
Logical session: `s_c4c98a75559667b172adb9ba`  
Session run: `r_4c8e3b306621e3d869f6caf9`

## Bootstrap and scope

- Started a new Local Shell MCP logical session in Goal mode.
- Bound it to durable child `goldbach-g151-260829` with the required LWS command.
- Restricted all task-owned writes to `outputs/G151/`.
- No Lean/lake command and no push.

## Sources read

Controlling documents:
- `00_RESEARCH_PROTOCOL.md`.
- `tasks/G151.md`.

Required parent routes:
- Route064 centered kernel / alpha invariance.
- Route064 least-prime reduction.
- Route066 full subpower infrastructure.
- Route070 pre-Cauchy additive-product interface.
- Route079 fixed-power `c`-band/Dickman major analysis.
- Route080 mixed subpower / one-third bridge.
- Route081 rough-harmonic zero-free candidate.
- Route006 exact triangular signed criterion and repaired BV scalar criterion for sign/closure checks.

Required audits read:
- G116, G119, G120, G131, G138, G146, G148.
- G150 was initially absent/incomplete, then appeared during this run; its full RESULT and TRACE were read before finalizing G151.

Primary/direct source checks:
- `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex` read directly.  The source explicitly factors the relevant coefficient Dirichlet series through `zeta(s+1)^-1`, shifts Perron into the classical zero-free region, computes the singular-series residue, and obtains arbitrary-log coefficient completion.  Its `S1` lemma was also read in the source.
- Bhowmik–Grimmelt, arXiv:2607.27282v2, direct HTML source read through the circle-method sections.  Checked `r_2(N)=int S(alpha)^2 e(-N alpha)`, the prime major model, the Ramanujan rational factor, and the pointwise major formula `N*S(N)+exp-small` with the unresolved minor coefficient left over.
- Davenport 1937 original PDF retrieval was attempted through OUP from inside the allowed `outputs/G151` directory, but OUP returned HTTP 403.  No inaccessible theorem text was fabricated.  The exact bibliographic entry and the well-known uniform Möbius exponential-sum theorem were independently cross-checked via OUP metadata and modern sources.

## Adversarial path

### 1. Initial danger

Route081/G150 concerns only the peeled rough Möbius core.  Route064's full coefficient also contains the physical `W_high`, including clean `-log p` terms and multiple-small-prime boundary cells.  Route080 proves only whole-packet cutoff transport.  Therefore it would have been invalid to infer full-major smallness directly from Route081.

G138 made this danger concrete: an isolated one-third semiprime shell has a genuine negative main of roughly `N/log N` scale.  So any proof saying every physical sector is separately small is false.

### 2. Exact recombination found

Introduce the physical low/high divisor coefficients with `mu^2(m)` retained.  The elementary identity
`Lambda(m)=-sum_{d|m}mu(d)log d`
gives exactly

`R_sf(N)=S1(alpha)+P(alpha)`.

This identity includes every least-prime and multiple-small-prime state automatically and uses the true moving divisor boundary.  It is the decisive whole-packet recombination.

A finite numerical sanity check (not proof) tested `W_low+W_high=Lambda` and `R_sf=S1+P` for 20 small `(N,alpha)` pairs.  Maximum floating residual: `5.684e-14`.

### 3. Proper-prime-power comparison

`R_sf` differs from the ordinary von-Mangoldt Goldbach convolution only when the reflected argument is a proper prime power.  This gives a safe `O(sqrt(N) log^2 N)` envelope, hence arbitrary-log negligibility relative to `N`.

### 4. Prime-prime major checked before absolute values

At a rational `a/q+beta`, the principal prime model contributes

`mu(q)^2/phi(q)^2 * e(-aN/q) * int V(beta)^2 e(-N beta) dbeta`.

Summing `a` gives the exact rational factor

`mu(q)^2 c_q(-N)/phi(q)^2`,

and completing the beta integral gives archimedean factor `N` (or `N J(B)` in the G07 truncated normalization).  Thus the full prime-prime major is `N*S(N)+exp-small` for every fixed `N`.

### 5. Full physical major cancellation

G116 supplies independently

`S1(alpha0)=N*S(N)+O_A(N/log^A N)`.

Therefore the exact recombination forces

`P(alpha0)=r_minor(N)+O_A(N/log^A N)`.

This is an **equivalent local-main statement**, not a claim that every arbitrarily chosen frequency decomposition of `P` has individually tiny literal major integral.  That distinction was retained deliberately.

### 6. Centered Möbius major

Fourier orthogonality gives

`C_mu=int S_Lambda S_mu e(-N theta)`.

Davenport uniform Fourier decay for `S_mu`, combined with polylog-major measure `O(R^2/N)` and `sup S_Lambda=O(N)`, makes the major portion of `C_mu` arbitrary-log small.  A spare logarithm absorbs the safe singular-series growth.

Hence the whole centered packet reduces to

`E_triangle = r_minor + S(N) C_mu,minor + O_A(N/log^A N)`.

### 7. G150 cross-check

G150 independently proves the Route081 rough harmonic cancellation at the full large hyperbolic endpoint and explicitly rejects arbitrary interior-cutoff smallness.  This confirms that no rough Möbius major residue was hidden.  It does not control the physical `-log p` sector; the exact `R_sf=S1+P` recombination is what handles the full physical packet.

### 8. Tautology/equivalence check

Substitution into Route006 returns the ordinary Goldbach major/minor decomposition.  Therefore G151's major cancellation is structurally useful but not a new estimate on the binary Goldbach problem.  The remaining theorem is exactly the coupled fixed-target minor coefficient; claiming otherwise would disguise the parity barrier.

### 9. Remaining criterion checked against Route006

Route006/Route008 permit the strong sufficient target

`E_triangle=o(N/log N)`

and the weaker one-sided target

`E_triangle >= -(1-delta) S(N)(1-A(N)) N + o(N/log N)`.

After G151 these become identical statements with `E_triangle` replaced by the coupled minor coordinate

`r_minor + S(N) C_mu,minor`,

up to arbitrary-log error.  The two minor terms must not be bounded separately by absolute values.

## Final claim discipline

Promoted in RESULT:
- exact low/high recombination;
- complete physical local-major cancellation at `alpha0` in the task-authorized equivalent local-main sense;
- complete centered local-major cancellation after Davenport;
- minor-only remaining coordinate.

Explicitly not promoted:
- sectorwise major smallness;
- arbitrary interior rough-cutoff decay;
- literal smallness for every alternative frequency split of the physical packet;
- any pointwise bound for the surviving minor coordinate;
- Goldbach.

## Pending finalization steps

After writing RESULT/TRACE: inspect output scope, run text/diff checks, hash final `RESULT.md`, append the hash to this TRACE, and mark durable child complete.

## Final verification and freeze

- UTF-8 integrity: RESULT.md and TRACE.md contain no U+FFFD or NUL code points.
- Output scope: outputs/G151/ contains exactly RESULT.md and TRACE.md.
- Whitespace check: no accidental trailing-space lines; git diff --check -- outputs/G151 reported no tracked-patch errors (files are new/untracked in this child workspace).
- No Lean/lake command was run and no push was performed.
- Frozen RESULT.md SHA-256: $h.

## Durable completion

- `child-complete` accepted by LWS.
- Durable task status: `completed`.
- Completion ref: `sha256:3DAD7C354E4C93763E7A47A166184FB0490B2243A0F9EF0C41EE5267F3F680E9`.
- Generation: 1; protocol revision: 4; legacy state: `COMPLETED`.
