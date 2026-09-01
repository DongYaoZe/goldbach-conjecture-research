# G759 TRACE

## Task

Hostile bridge audit of G745's proposed Li–Liu `10/19` gate against Route135/Route125/Bettin–Chandee project coordinates. Fixed adversarial even `N`; no target averaging; no Lean/lake; no writes outside `outputs/G759`.

Durable logical session: `goldbach-g759-260901`, session id `s_e443fc63598499cb910a7a66`.

## 1. Initial inspection

Read:

- `tasks/G759.md`;
- `00_RESEARCH_PROTOCOL.md`;
- repository status.

Initial git status had unrelated pre-existing untracked directories `outputs/G687/` and `outputs/G696/`; they were not touched.

Started a Goal plan with five stages: read G745/project coordinates; read Li–Liu/BC primary sources; hostile variable map; write RESULT/TRACE; freeze/hash/scope/secret/durable completion.

## 2. G745 audit

Read frozen `outputs/G745/RESULT.md`, `TRACE.md`, and `tasks/G745.md`.

G745's actual bridge claim was deliberately weak and correctly guarded:

- Li–Liu Theorem 1.1 proves positive `D_{1,1.9}(N)`;
- on the semiprime branch `m=rq`, `r<=q^(9/10)` is equivalent to `q>=m^(10/19)`;
- G745 explicitly did **not** identify that physical `q` with Route125's transformed `M=N^beta` variable.

Thus G759's job was not to refute G745's stated theorem, but to audit whether the proposed future bridge can be made literal.

## 3. Project coordinate reconstruction

Read:

- `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`;
- `synthesis/PARENT_ROUTE_124_quotient_isolating_BC_endpoint_region_candidate.md`;
- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`;
- `synthesis/PARENT_ROUTE_135_complete_log_lift_BC_smooth_box_theorem.md`;
- `outputs/G273/RESULT.md`;
- `outputs/G301/RESULT.md`.

Reconstructed exact project chain:

1. pre-lift core has `ab+y=N` with signed coefficient `mu(a)mu(y)log b`;
2. exact log lift of the second Möbius weight is
   `mu(y)=-(1/log y) sum_{mf=y} (mu*mu)(m) log f`;
3. transformed box is `ab+mf=N` with signed coefficient `mu(a)kappa(m)`, `kappa=mu*mu`;
4. after `g=(a,m)`, Poisson creates the reciprocal family in `(h,a0,m0)`;
5. Bettin–Chandee supplies the strict project polygon;
6. at project `A=N^(1/2)` the first BC frontier is project `M=N^(10/19)`.

G301's legal BC orientation was recorded explicitly:

- BC amplitude variable = `|h|`, length `H`;
- BC inverse variable = `a0`, length `A/g`;
- BC denominator variable = `m0`, length `M/g`;
- `vartheta=±N/g`.

G273's Poisson-in-`f` orientation interchanges the reciprocal lengths and gives the same exponent ledger.

## 4. Primary Bettin–Chandee read

Read `outputs/G55/bettin_chandee_primary.tex`, especially Theorem 1 / `thm:boundTri`.

Exact theorem-side object:

`B(M,N,A)=sum_{a,m,n,(m,n)=1} alpha_m beta_n nu_a e(vartheta a bar(m)/n)`

with arbitrary dyadic coefficients. This confirmed that BC's letters are theorem-side reciprocal variables and cannot be mapped directly to Li–Liu's physical semiprime factors by notation.

Primary TeX SHA-256:
`6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`.

## 5. Primary Li–Liu read

Read the complete local primary TeX:
`outputs/G745/sources/li_liu_src/1+1.9v2.tex`.

SHA-256:
`819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.

Independently checked the current arXiv record on 2026-09-01. The current record still serves v2; the PDF header says `arXiv:2606.05224v2 [math.NT] 8 Aug 2026` and the manuscript title page is dated 11 Aug 2026. No withdrawal marker was observed.

Primary-source facts extracted:

- `D_{1,a}(N)` counts `N=p+rq`, `r<=q^(a-1)`, with `r=1` or prime and `p,q` prime.
- Goldbach complement set `A={N-p:p<(1-eps)N}`.
- basic sifting weight uses `P^-(n)`, `Omega(n)`, thresholds `N^alpha` and `N^tau`.
- `tau=(a-1)/a-eps`; at `a=1.9`, `tau=9/19-eps`.
- on weighted semiprime support `N^alpha<=r<N^tau`, while `n>eps N` forces `q>eps N^(1-tau)=eps N^(10/19+eps)`.
- optimized unconditional parameters are `alpha=4/53`, **`beta=4/33`**, `gamma=3/11`, `tau=9/19-eps`.
- sharpened certificate is the signed combination
  `4D >= 3G1+G2-4G3-G4-G5+G6+G7-2G8-G9-G10-G11-G12+error`.
- `G3` starts at extracted prime `N^tau`; later `G8-G10` use switching for upper bounds.

Critical correction: Li–Liu's own Greek `beta` is not `10/19`.

## 6. Hostile semiprime algebra

For a physical allowed semiprime `y=rq`, with distinct primes `r<q`, computed the exact Route125 log-lift placements.

`kappa(1)=1`, `kappa(r)=kappa(q)=-2`, `kappa(rq)=4`.

Hence

`mu(rq) = -[log(rq)-2log q-2log r+4log1]/log(rq) = 1`.

Nonzero placements and their outer coefficients are:

- `(m,f)=(1,rq)` -> `-1`;
- `(m,f)=(r,q)` -> `+2 log q/log(rq)`;
- `(m,f)=(q,r)` -> `+2 log r/log(rq)`.

They sum to `+1`.

This directly refutes any one-to-one identification of the physical large prime `q` with the Route125 `m` variable. The exact identity uses multiple placements simultaneously.

On Li–Liu support:

- `m=r` lies strictly below the project `10/19` wall;
- `m=q` lies beyond it and has short companion `f=r`;
- the latter is precisely Route135's excluded large-`M`/short-`f` geometry and has a fixed-proportion coefficient, not a negligible endpoint coefficient.

This turned the numerical coincidence into a precise structural statement: the exact transform recreates the wall; it does not cross it.

## 7. Hostile first-share algebra

From the project pre-lift core,

`sum_{ab=x} mu(a) log b = Lambda(x)`

only after the full divisor family is recombined.

If the physical first share is already restricted to a Li–Liu prime `x=p`, the only factor pairs are `(a,b)=(1,p),(p,1)`, and the second has `log b=0`. Thus the only nonzero factor placement is `a=1`, not `a~sqrt(N)`.

Therefore Route135's central `A~sqrt(N)` box is not a nonnegative subset of Li–Liu prime representations. It is a signed convolutional cancellation object prior to collapsing to the prime detector.

This is an independent no-go against post-processing Li–Liu's final positive count with Route135.

## 8. Classification reached

Exact:

- fixed target `N`;
- arithmetic identity `r<=q^(9/10) <=> q>=(rq)^(10/19)`;
- Li–Liu support `q>eps N^(10/19+eps)`.

Transform-dependent:

- Li physical complement `n` versus project second share `y`;
- physical `r,q` versus project log-lift `m,f`;
- numerical `10/19` coincidence as a factor-imbalance boundary.

Unrelated until a new derivation:

- Li–Liu `alpha,beta,gamma,tau` versus project exponent names;
- Li sieve moduli / well-factorable `lambda` versus project Möbius divisors;
- Li switching variables versus Route125 log-lift variables;
- BC theorem's letters versus physical semiprime factors.

## 9. Future interface specification

RESULT.md records ten mandatory gates:

1. name the exact Li–Liu `G_i`/pre-switch object;
2. expand before positivity/sign loss;
3. give the many-to-many semiprime/log-lift support map;
4. verify Route135 first-share `A` hypotheses;
5. map to BC only after gcd split + Poisson;
6. preserve every physical/sieve sign;
7. restore large-`M`, `m=1`, boundary, endpoint, and exterior pieces;
8. prove an exact or correctly oriented inequality at the Li–Liu `N/log^2 N` normalization;
9. re-run the full Li–Liu weighted certificate/numerical constant;
10. hostile independent duplicate before any positive theorem claim.

## 10. Files/hashes used

- G745 RESULT: `ee1abb0a7215af41124c8576755a98bce83a6623f23d921f6b6d4d0b31019371`.
- Li–Liu primary TeX: `819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.
- Bettin–Chandee primary TeX: `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`.
- Route111: `fd13a3e30755e0222c2b477323a76a60b358bceda04ff275ae018334fa1e85ea`.
- Route125: `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`.
- Route135: `024cd34b8d0c0bffa2161c9d5b1d18cc1ae04ae22444fe38c212a4cfdd38c153`.
- G273 RESULT: `6e47c34a14127c43a3f0d023108880eb133b7a29092229742ca9f9821a011e61`.
- G301 RESULT: `9d20f4e3550a07e80935e69ca3e9297d5682af11f75d412013baa5f0be1210af`.

## 11. Final research status

Direct Li–Liu/Route135 `10/19` variable identification: **REFUTED**.

Structural coincidence after exact signed transform: **REAL BUT TRANSFORM-DEPENDENT**.

Usable present theorem transfer: **NONE**.

Goldbach conjecture: **OPEN**.

## 12. Completion evidence

- `RESULT.md` SHA-256: `ec2e9c754a8b45950a1c81ab5b3dc4a4d928edc3b15f9218a0f843508c911b0b`.
- `RESULT.sha256` written with that digest.
- `RESULT.md` read-only attribute verified `True` after hashing.
- Scope audit: every mutating tool call in this child wrote only `outputs/G759`. Initial unrelated untracked outputs included `G687` and `G696`; additional sibling output directories appeared concurrently during execution and were not touched by this child.
- Local Shell MCP secret scan on `outputs/G759/*.md`: no findings.
- Persisted LWS child task `goldbach-g759-260901` was located in the registry and bound to durable session `s_e443fc63598499cb910a7a66` before completion.
