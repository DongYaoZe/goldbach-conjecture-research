# G775 TRACE — remove prescribed-window restriction from the J=7 Vaughan–Irving theorem

Date: 2026-09-01
Durable child: `goldbach-g775-260901`
Logical session: `s_f8a0e0bf3914acd6815b767a`

## T00 — task, protocol, durable binding

Read directly before substantive work:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G775.md`, SHA-256 `d0c4c896eec18229ad78ed8f5be6a59ba49ab58da6873c8bad96fa4118eeb6eb`.

Task objective: assuming G721's mechanism is sound, remove its seven prescribed positive-power residual-prime windows, cover every squarefree residual `r~R` with `Omega(r)=7`, build a canonical scale partition, control the expected `O(log^6 N)` entropy, preserve one-count through Vaughan, and determine the maximal uniform beta range.

Hard constraints obeyed: fixed adversarial even `N`; no target average; preserve physical sign chronology until a stated positive estimate; no Lean/lake; no push; write only under `outputs/G775`.

Started a fresh Local Shell durable Goal session and bound it:

`goldbach-g775-260901 session=s_f8a0e0bf3914acd6815b767a`.

## T01 — G721 certified input verified rather than assumed from prose

Read `outputs/G721/RESULT.md` and `TRACE.md` directly. Verified:

- actual RESULT SHA-256 `921b216b9b0b68bca7a15799c535db3a338041b9f7cdac729deb9d73d75d80f4`;
- sidecar declares the same hash;
- RESULT file attributes include `ReadOnly`.

G721 proves its deterministic prescribed-window J=7 equality component is fixed-power small on every compact `K subset (9/16,4/7)`, with the survivor `4/7<=beta<7/12` caused solely by the giant-variable Vaughan Type-I exponent.

G775 uses the mechanism as the task explicitly permits, but does not assume that G721's *prescribed-window theorem statement* is already uniform over moving dyadic windows.

## T02 — Irving primary source read directly

Primary cached source:

`outputs/G483/sources/irving-src/kloost_paper2.tex`

SHA-256 `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Directly checked the source passages:

1. bilinear section: `alpha_l,beta_m` are arbitrary complex numbers bounded by 1;
2. fixed-numerator Type-II lemma `typeiinomax`;
3. Type-I lemma `typei`, with the long coefficient equal to 1;
4. prime-to-Lambda replacement and proper-prime-power removal;
5. Vaughan decomposition with `U=V<=x^(1/3)`;
6. source statement that Vaughan coefficients are divisor-function bounded and absorbed in `Q^epsilon`;
7. overlap Type-I range may be treated as Type II, leaving short Type I `L<=U`.

An external arXiv abstract-page check also found the same Irving title/author/arXiv record; no contradictory withdrawal/correction signal was encountered. The positive proof itself uses the directly read cached primary TeX.

## T03 — false shortcut rejected: dyadic cells are not all fixed positive-power windows

First tempting route: factor every squarefree `Omega(r)=7` residual into seven primes, dyadize each prime, and invoke G721 separately on each cell.

Fatal issue with that wording: some cells have one or more primes of size `N^{o(1)}`. Such a factor-two interval is not a fixed positive-power window, so the literal G721 theorem statement does not apply as a black box with constants automatically uniform in the cell.

Repair: rerun the source-level G721/Irving argument after compressing the ordered cell selector into the aggregate residual coefficient. Irving only sees the aggregate reciprocal factor `r~R`, not the seven internal prime scales. This removes the need to certify each small-prime cell as a prescribed-window theorem instance.

## T04 — canonical ordered factorization and exact one-count partition

For squarefree `r` with `Omega(r)=7`, define the unique ordered prime factors

`pi_1(r)<...<pi_7(r)`.

Define dyadic indices

`k_j=floor(log_2 pi_j(r))`.

Then every residual belongs to exactly one nondecreasing index vector `k_1<=...<=k_7`. Equal dyadic indices cause no ambiguity because the underlying primes remain strictly ordered.

Define the exact cell selector by requiring the j-th ordered prime to lie in `[2^{k_j},2^{k_j+1})`. The unrestricted squarefree seven-prime selector is the disjoint sum of these cell selectors.

No `7!` is introduced. This is the physical one-count before Vaughan.

## T05 — exact O(log^6 N) scale entropy

For a physical shell `R<=r<2R`, any nonempty ordered cell obeys

`log_2 R - 7 < k_1+...+k_7 < log_2 R + 1`.

Thus the sum of the seven integer dyadic indices has only O(1) possibilities. Each `k_j` has O(log N) possibilities. Given `k_1,...,k_6` and the total sum, `k_7` is determined. Hence

`#cells << (log N)^6`.

The ordered constraint only decreases the count.

This is a proof, not a finite-count heuristic. `CHECKER.py` contains only a toy finite sanity check for the same dimension count.

## T06 — coefficient compression removes dependence on internal prime scales

For one ordered cell, compress every residual-side physical condition into a coefficient `a_{r,k}` on the integer `r` before theorem use.

The key interface facts inherited from G721 remain true:

- `r~R` uniformly;
- the cell selector depends only on the residual side;
- canonical factorization makes it one-count;
- smooth product/localizer couplings can be separated before Irving exactly as in G721;
- after separation, theorem-facing arrays are independent of the varying hard modulus;
- the coefficient has fixed-depth divisor/log growth.

Crucially, no individual lower bound `pi_j>N^{delta_j}` enters Irving's lemmas. A cell with a tiny first prime is just a different bounded residual coefficient on the same aggregate dyadic `r` interval.

This is why the per-cell exponent margin can be made uniform over all O(log^6 N) scale vectors.

## T07 — one-count through Vaughan

Replace the giant-prime indicator by `Lambda/log` on the same giant box and use the same off-prime smooth extension as G721. Proper prime powers are separated later.

Apply Vaughan only to the giant variable, keeping hard prime `n~P` as the Irving modulus and numerator `a=Nh` fixed for each material frequency.

Type II: write the smaller synthetic factor `s`, `U<=s<=G^(1/2)`, and group `ell=r*s`.

Type I: short synthetic factor `d<=U`, group `ell=r*d`.

For one cell, the grouped coefficient is

`A_ell=sum_{rs=ell} a_{r,k} c_s`

or

`A_ell=sum_{rd=ell} a_{r,k} c_d`.

Several synthetic divisor pairs may contribute to one `ell`; this is not a second physical residual representation. It is the exact signed Vaughan convolution. The Vaughan signs remain inside `A_ell` until Irving's absolute estimate.

For Type I, the residual cell mask is entirely on `A_ell`; the complementary long `m` variable carries only constant/log/smooth weight and is reduced by partial summation to Irving's literal Type-I hypothesis. This prevents the arbitrary-pair-mask failure G721 explicitly warned about.

## T08 — uniform Type-II exponent ledger

Inherited scales:

`lambda=2 beta-1`, `nu=3/2-2 beta`, `lambda+nu=1/2`.

For reciprocal factor exponent `theta`, Irving fixed-a Type II gives restored exponents

`E1=beta+1/4+theta/2`,

`E2=beta/2+3/4-theta/4`.

Exactly,

`1-E1=(nu-theta)/2`,

`1-E2=(theta-lambda)/4`.

With synthetic smaller factor `s=N^delta`,

`theta=lambda+delta`, `eta<=delta<=nu/2`.

For compact `K`,

`mu_K=min_K(nu/2-lambda)=min_K(7/4-3 beta)>0` as long as the inherited strict range remains below `7/12`.

Therefore

`1-E1>=mu_K/2`,

`1-E2>=eta/4`.

No internal residual scale index appears.

## T09 — uniform Type-I frontier

Type I has short synthetic factor `d<=U=N^eta`, so grouped reciprocal exponent satisfies `theta<=lambda+eta`.

Irving Type I gives dangerous exponent

`E_I<=3 beta/2+lambda+eta=7 beta/2-1+eta`.

For compact `K subset (9/16,4/7)` define

`Delta_K=min_K(2-7 beta/2)>0`.

Choose fixed

`0<eta<min(nu_min/3,Delta_K/2)`.

Then

`E_I<=1-Delta_K/2`.

The limiting `eta=0` exponent equals 1 exactly at `beta=4/7`. Thus the unrestricted residual extension does not move the G721 Type-I frontier.

Endpoint audit: at `beta=4/7`, fixed positive eta makes Type I supercritical; eta tending to zero removes the fixed Type-II margin and prevents fixed-epsilon absorption. Above `4/7`, the eta=0 excess `(7 beta-4)/2` is a genuine fixed power.

## T10 — entropy restoration

After choosing source epsilons below the compact Type-I/II margins, every ordered residual cell has

`|U_k| << N^(1-c0) L^C`

with fixed `c0>0` and `C` independent of the cell indices.

There are at most `O(L^6)` cells, so

`sum_k |U_k| << N^(1-c0) L^(C+6)`.

Because `c0` is fixed, `L^(C+6)=o(N^(c0/2))`. Thus the complete unrestricted `Omega(r)=7` family is still `N^(1-c_K)` for some fixed `c_K>0`.

No cancellation between cells is used after this positive summation.

## T11 — prime powers and centering remain harmless

G721 proper giant-prime powers have exponent

`2 beta-1/4`.

At `beta=4/7` this is `25/28`; at the larger inherited top `7/12` it is `11/12`. The extra `L^6` cell factor cannot remove that fixed-power saving.

The principal-centering `1/(n-1)` mode remains on the `N^(1/2)` power scale up to fixed logs, again unaffected by `L^6`.

Material-frequency normalization, fixed gcd states, smooth localizers and Vaughan dyads are the same fixed-polylog restoration as G721.

## T12 — stronger observation, not needed for the promoted theorem

Once the residual family is compressed to a unary coefficient

`a_r 1_{mu^2(r)=1,Omega(r)=7,r~R}`,

the primary Irving interface itself does not require the internal seven-prime scale partition at all. Thus one can view the `O(L^6)` partition as a conservative explicit bridge proving that no hidden scale entropy appears.

G775 does not use this observation to enlarge scope beyond squarefree `Omega(r)=7`, because the task specifically requests the canonical partition and because other residual anatomies may carry different physical coefficient structures.

## T13 — diagnostics

Created `outputs/G775/CHECKER.py` and ran it to `CHECKER.txt`.

Exact rational diagnostics verify:

- `lambda+nu=1/2`;
- Type-II safe-window identities;
- positive Type-II upper-end margin `nu/2-lambda=1/28` at `beta=4/7`;
- exact Type-I frontier `beta=4/7`;
- prime-power exponents `25/28` at `4/7` and `11/12` at `7/12`.

The checker also performs a finite toy count of nondecreasing seven-index vectors in an O(1)-width sum band; this is diagnostic only.

Current output ends with

`ALL_G775_DIAGNOSTICS_PASSED`.

## T14 — mathematical classification

Promoted:

- canonical ordered squarefree seven-prime one-count: **proved_lemma**;
- `O(log^6 N)` admissible scale entropy: **proved_lemma**;
- uniform theorem-facing residual coefficient compression, under the G721 source-separation mechanism: **proved interface repair**;
- Type-II margin uniform over all residual factor-scale patterns: **proved**;
- Type-I margin uniform over all residual factor-scale patterns: **proved**;
- unrestricted squarefree `Omega(r)=7` U1 equality deletion on every compact `K subset (9/16,4/7)`: **PROVED COMPONENT THEOREM**.

Not promoted:

- literal black-box application of G721 to subpower dyadic cells;
- `beta=4/7` endpoint;
- `4/7<beta<7/12`;
- outside inherited U1 equality geometry;
- non-squarefree/unfixed-Omega residuals;
- whole U1;
- Goldbach.

Goldbach remains OPEN.

## T15 — closeout pending at time of writing

Before durable completion, rerun the checker, validate UTF-8/whitespace/marker cleanliness, verify git scope, secret-scan only `outputs/G775`, freeze `RESULT.md` read-only, write `RESULT.sha256`, reverify hash/read-only, and durable-complete using the final RESULT hash.


## T16 — final freeze/hash/scope/secret closeout

Final exact checker rerun passed and ends with `ALL_G775_DIAGNOSTICS_PASSED`.

Strict file validation passed before freeze:

- UTF-8 decoding clean;
- zero replacement characters;
- zero trailing-whitespace lines;
- zero tabs;
- marker scan clean;
- scoped `git status --short -- outputs/G775` shows only the task-owned untracked directory;
- `git diff --check -- outputs/G775` is clean.

Local Shell `secret_scan` over `outputs/G775/**` returned zero findings before freeze.

`RESULT.md` was then frozen read-only and `RESULT.sha256` written. Final RESULT SHA-256:

`4cccbb22bc7ab27fb5b7932af30e2865084793de836b971b8602ebba32d5c329`.

Post-freeze verification confirmed the sidecar matches the current RESULT bytes and the file remains read-only.

A final secret scan is run after this TRACE append, followed by durable child completion with completion ref

`sha256:4cccbb22bc7ab27fb5b7932af30e2865084793de836b971b8602ebba32d5c329`.

No Lean/lake. No push. Goldbach remains OPEN.
