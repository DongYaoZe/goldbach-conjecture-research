# G785 TRACE

Date: 2026-09-01
Durable child: `goldbach-g785-260901`
Logical session: `s_a08f1c07cc34fc69ad616d3c`

## Task

Execute `tasks/G785.md`: combine frozen G734 conductor classification with G735 quantitative Deuring--Heilbronn repulsion, and push source-legal localized deletion of unmatched H4 exceptional auxiliary functionals while keeping matched long/short branches untouched.

## Certified inputs checked

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G785.md`, SHA-256 `bed876c18aa4f0bf43ad4903fdceeee0b08ea7d3637c6fdeba8a8c8bb3d140e5`.
- G734 `RESULT.md`, SHA-256 `e07837449a555f658af52bf5c13e7da4e476cff5a7404c1828f899d0b94eb8cf`; sidecar matched.
- G735 `RESULT.md`, SHA-256 `706aa72ea527bb782d3df9e5c417a4d11bd38ad5561bba56612d608ec4499832`; sidecar matched.
- Hostile G756 `RESULT.md`, SHA-256 `c64054ca37afeb3b356aaaaf23dfd89ee5ca4aa27e46dbb2a1d23c026bfe1565`; sidecar matched. Its key repair is that a newly introduced Mellin/Perron height must be independently controlled; Route278's physical ratio frequency does not automatically control it.
- Frozen G716 primitive-label repair, SHA-256 `c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371`.
- G609 mixed physical-localizer seminorm audit, SHA-256 `40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364`.
- Route278 hostile-certified punctured-tau synthesis, SHA-256 `38e4d89bea102da4ed496c7a4a9b89406ee570a193298c2a1eb09937998b312a`.

G709 was read for exact notation/anatomy only; G734/G716 already document its provenance defect, so primitive-label claims are taken from frozen G716/G734 rather than promoted from G709 alone.

## Primary sources directly re-read

1. Ford--Maynard--Tao, `outputs/G692/sources/landau_page/ford_maynard_tao_1511.04468.txt`, SHA-256 `91cb1390b7c85026c973d27bf1ca890029e0c9d3b94ea05565f6295069398803`. Lemma 2.1 directly states the Landau--Page alternative and uniqueness of the real quadratic exceptional character.
2. Benli--Goel--Twiss--Zaman, current cached arXiv:2410.06082v3 HTML, `outputs/G756/sources/benli_goel_twiss_zaman_2410.06082v3.html`, SHA-256 `679af7661a8f76c082e70bbc0bc36b8785ec08e6dc02dd9fbe28d41298fa771f`. Corollary 1.1 directly checked, including constants `c1=10,c2=1,c3=107,c4=1/16` and the "another zero" quantifier.
3. Klurman--Mangerel--Teravaainen, `outputs/G692/sources/kmt/linnik.tex`, SHA-256 `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`. Directly checked the primary discussion that away from zeros by the natural logarithmic spacing, `L'/L` has logarithmic-square cost, and its Hadamard/zero-sum contour mechanism.
4. Tao--Teravaainen, `outputs/G290/sources/tt_2107.02158/sieve.tex`. Directly checked lines proving near a Siegel zero `L'/L=1/(s-beta)+O(log q)`, `L(s) >> |s-beta|`, hence `1/L'(beta) << 1`.
5. Lichtman, `outputs/G112/sources/lichtman/Lichtman_Mobius_shifted_QJM3.tex`, SHA-256 `034e3f3a69d4a0f9c15f8746c13992c9aa55ab5ea379680ed892573e778cb526`. Used only as a comparison/no-go guardrail: the source states fixed-shift Mobius-on-shifted-primes cancellation as a folklore conjecture and proves an averaged-in-shift theorem. It is not used positively for H4.

No withdrawn/corrected theorem was used positively.

## Derivation path

### 1. Reject naive physical contour extraction

At `tau=0`, the exact primitive projector coefficient satisfies

`P_1^(0)(M) = sum_{uv=M} mu(v) log u = Lambda(M)`.

Therefore a claim that the literal projector-only fixed-reflection row is killed merely by moving the projector contour would implicitly control a fixed-target prime--Mobius reflection. The directly read Lichtman source confirms that the analogous fixed-shift cancellation is not supplied by its theorem. This prevented an illicit whole-row deletion.

### 2. Exact coefficientwise pole centering

Instead of moving the physical coupled contour, subtract the unique pole model coefficientwise.

For the exceptional projector `Q_{*,tau}(m)=chi_*(m) P_1^(tau)(m)`, write

`s_tau=beta_*-i tau`,
`c_tau=-L'(beta_*-2i tau,chi_*)/L'(beta_*,chi_*)`,
`Q^circ_{*,tau}(m)=Q_{*,tau}(m)-c_tau m^(s_tau-1)`.

Then exactly

`sum Q^circ(m)m^{-s}= -L'(s-i tau,chi_*)/L(s+i tau,chi_*) - c_tau zeta(s-s_tau+1)`,

so the exceptional projector pole cancels without altering the fixed physical sum.

For the exceptional moving sequence `b_*(n)=mu(n)chi_*(n)`, write

`r_*=1/L'(beta_*,chi_*)`,
`b_*^circ(n)=b_*(n)-r_* n^(beta_*-1)`.

Then exactly

`sum b_*^circ(n)n^{-s}=1/L(s,chi_*)-r_* zeta(s-beta_*+1)`.

Again the distinguished pole is canceled coefficientwise. Tao--Teravaainen gives `r_* << 1`.

### 3. Independent low-height truncation is now available for the explicit pole models

G609 proves mixed normalized derivative bounds for the actual H4 factor cells and, along `M=c-an` with `aY/c asymp 1`, fixed-polylog derivative/variation bounds in `n`, uniformly on the material `|tau|<=L^D` band. Multiplication by `M^(beta_*-i tau-1)` or `n^(beta_*-1)` preserves fixed-polylog normalized derivatives.

Repeated Mellin integration by parts therefore gives, for every requested logarithmic precision, an independent truncation `T_c=L^K` with arbitrary-log tail. This explicitly repairs the G756 height guardrail: the new contour height is proved from the physical seminorm ledger rather than borrowed from Route278's `tau` variable.

### 4. DH contour-cost lemma

At conductor logarithm `O_A(sqrt L)` and polylogarithmic height, Benli--Goel--Twiss--Zaman gives every zero other than `beta_*` horizontal separation

`Delta_N >>_A (log L)/sqrt L`.

On a contour a fixed fraction of this distance from the zero set, the standard Hadamard/log-derivative mechanism used in the directly read KMT primary source gives reciprocal/log-derivative cost at most `exp(O_A(sqrt L))`; finite Euler factors and the elementary numerator bound for nonprincipal Dirichlet `L'` have the same or smaller exponential scale. A macroscopic physical variable `Z=N^{eta+o(1)}` gains

`Z^{-c Delta_N}=exp(-c_A sqrt L log L)`,

which dominates `exp(O_A(sqrt L))` and every fixed power of `L`.

### 5. Projector-only

G734: `xi=chi_*`, `eta!=chi_*`, `q_eta=q_* d`, `d>1`.

After coefficientwise projector centering, the explicit pole model is a smooth factor

`c_tau (c_h-a_h v n)^(beta_*-i tau-1)`

against the long macroscopic nonexceptional moving sequence `mu(n)eta(n)`. The G609 seminorm lemma gives a genuinely isolated low-height `n` transform while retaining all physical endpoints/localizers. DH then gives arbitrary-log decay uniformly, and one-count restoration sums over `v,h,tau` relative to the original physical baseline without spending `mu(v)` twice.

Thus the projector-only **pole model** is deleted on both finite short-v and completed long-v branches. The remainder containing `Q^circ_{*,tau}(c_h-a_hvn)` is exact, has no distinguished projector pole, but remains a fixed-reflection centered correlation and is not claimed small.

### 6. Outer-only short-v

G734: `xi!=chi_*`, `eta=chi_*`, `q_*=q_xi d`, where `d>1` is the unique odd squarefree dangerous complementary conductor factor and `(d,q_xi)=1`.

Center the long `n` sequence. The explicit `n`-pole model is

`r_* n^(beta_*-1) Q_{xi,tau}(c_h-a_h v n)`.

For fixed physical `h,v`, set `A=a_h v` and `m=c_h-An`. Exact geometry gives `(A,c_h)=1`, and `A<=q_orig<=Q_partial`. Character orthogonality on the progression `m == c_h (mod A)` converts the model into a normalized sum of smooth one-variable projector transforms twisted by characters modulo `A`.

A conductor-exclusion lemma was checked for the nonprincipal source-projector subtype `q_xi>1`: no such progression twist can have primitive label `chi_*`, because `chi_*` contains the dangerous conductor factor `d` while `(d,A)=1`; and no twist can become principal, because projector coherence puts every odd conductor prime of `xi` in `c_h` while `(A,c_h)=1`, with the repaired 2-primary collar forcing `A` odd when `q_xi` is 4 or 8. Remaining dangerous-mask local factors are supported away from both `d` and `q_xi` and do not change this conclusion.

The twisted projector conductors are at most `q_xi A` times the certified finite local collar, hence still have log-conductor `O_A(sqrt L)`. Pairwise DH with `chi_*` therefore supplies the same zero-free width. The character average has normalization `1/phi(A)`, so the number of characters does not create a loss. For `q_xi>1`, the explicit short outer `n`-pole model is arbitrary-log negligible.

The `b_*^circ(n)` remainder is exact and has no distinguished outer `n` pole, but remains a centered fixed-reflection correlation.

Guardrail: G734 does not separately state whether conductor `1` is excluded by its phrase “primitive real quadratic projector label”. Therefore, if a principal source projector mode `xi=1` is admitted, it has an ordinary zeta/prime pole and is NOT covered by this DH deletion; G785 retains it as a separate survivor.

### 7. Outer-only completed long-v

Write exactly

`b_*(v)b_*(n)`
`= r_*^2 v^(beta_*-1)n^(beta_*-1)`
` + r_* b_*^circ(v)n^(beta_*-1)`
` + r_* v^(beta_*-1)b_*^circ(n)`
` + b_*^circ(v)b_*^circ(n)`.

For the nonprincipal source-projector subtype `q_xi>1`, the first two terms contain the macroscopic `n` pole model and are arbitrary-log negligible by the same fixed-v progression/projector argument. The third term is the genuine survivor:

`r_* v^(beta_*-1) b_*^circ(n) Q_{xi,tau}(c_h-a_hvn)`.

It has only the explicit long-v residue model left, while the macroscopic n coefficient has been pole-centered. Current audited sources do not bound this centered fixed-reflection product. Reversing the progression argument to sum in `v` is not source-safe: the physical long-v length is only subpower and the corresponding modulus involving `n` can be macroscopic, outside the DH/common-modulus scale that made the n-model argument work.

The fourth term is fully pole-centered and also belongs to the generic fixed-reflection core.

Therefore, for `q_xi>1`, G785 lowers the outer-only completed-long exceptional frontier from the G734 two-pole ledger to one explicit `v`-residue functional plus a fully centered remainder; it does not delete the complete long row. A possible principal `xi=1` subtype remains separately open.

### 8. Matched branches

No manipulation in G785 is applied to `xi=eta=chi_*`. The matched finite short-v main and matched completed long-v exceptional continuation remain exactly the separate theorem walls inherited from G709/G716/G732.

## Main outcome

- projector-only exceptional pole model: arbitrary-log deleted, short and long;
- outer-only finite-short n-pole model with nonprincipal source projector `q_xi>1`: arbitrary-log deleted;
- outer-only completed-long pieces containing the n-pole model with `q_xi>1`: arbitrary-log deleted;
- possible principal outer-only source-projector subtype `xi=1`: retained; not DH-deleted;
- outer-only completed-long v-only residue against pole-centered n: survives;
- all pole-centered fixed-reflection remainders: not estimated here;
- matched short/long: untouched;
- H4: OPEN;
- binary Goldbach: OPEN.

## Continuation/final hostile repair

The original durable session `s_a08f1c07cc34fc69ad616d3c` terminated during the final principal-mode patch. Continuation was taken in durable session `s_d2390c7311ee3513435eadb1` without changing the mathematical route.

A final hostile terminology check found that G734 says “primitive real quadratic projector label” but does not separately state whether conductor `1` is excluded. The final RESULT therefore restricts the positive outer-only DH deletion to the **nonprincipal** source-projector subtype `q_xi>1` and explicitly retains any possible `xi=1` subtype as an ordinary zeta/prime-pole survivor. This guardrail does not alter the projector-only result or the `q_xi>1` conductor-exclusion argument.

Final pre-freeze checks:

- `python outputs/G785/check_g785.py`: `G785 DIAGNOSTIC PASS`;
- `git diff --check -- outputs/G785`: PASS / no whitespace errors reported;
- `git status --short -- outputs/G785`: only `?? outputs/G785/` for this child scope;
- Local Shell secret scan on `outputs/G785/**`: zero findings;
- stale-claim search confirms outer-only positive claims are qualified by `q_xi>1`, while `xi=1` is retained.

## Protocol compliance

No target averaging was introduced. No Lean/lake command was run. No push was performed. No shared synthesis file was edited. All writes are under `outputs/G785`. Exact character/sign identities are kept before any absolute one-count restoration; no Möbius sign is reused after a positive norm.

## Freeze record

Final `RESULT.md` SHA-256:

`008a687a9c4c9d6738e55b424af99f3e1b477f1308346d8a416f3f882390b98f`

`RESULT.sha256` was written with this value and independently re-read. `RESULT.md` was then set read-only; final attributes were `ReadOnly, Archive`, and a post-freeze hash recomputation matched the sidecar exactly.
