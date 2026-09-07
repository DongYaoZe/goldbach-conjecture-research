# G1016 TRACE — hostile audit of G842/G955 high-shell theorem

Date: 2026-09-01  
Logical session: `s_edd2bb7f94085e5cc2586462`
Durable child id: `goldbach-g1016-260901`

## T00 — assignment and hard fences

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G1016.md`.

Objective: directly audit the mathematics of G842/G955: primitive `nu mod C`, CRT phase, Möbius coprimality opening, Poisson normalization, high-divisor-shell `K^{-eta}` saving, exact one-count chronology, and all four physical arithmetic structures. Fixed adversarial even `N`; no target averaging. No Lean/lake. No push. Write only under `outputs/G1016`.

G1016 is not itself a strict-blind duplicate; the task explicitly asks to audit G842/G955 directly.

## T01 — evidence opened and frozen status

Read directly:

- `tasks/G842.md`, `outputs/G842/RESULT.md`, `TRACE.md`;
- `tasks/G955.md`, `outputs/G955/RESULT.md`, `TRACE.md`;
- frozen `outputs/G736/RESULT.md`, `TRACE.md`;
- frozen `outputs/G787/RESULT.md`;
- frozen `outputs/G710/RESULT.md`;
- `outputs/G678/RESULT.md` and `outputs/G694/RESULT.md` for exact common-one-count chronology.

Checked SHA-256 values. G842/G955/G736/G787/G710 RESULT hashes matched their recorded `RESULT.sha256` files.

## T02 — primary source

Read the cached primary text/PDF of Heath-Brown, *A New Form of the Circle Method, and its Application to Quadratic Forms*, Theorem 1. It supplies the exact one-dimensional delta symbol used twice by G736.

Current-status check on 2026-09-01: journal publisher and Oxford archive still list the 1996 article under DOI `10.1515/crll.1996.481.149`; targeted search found no erratum/correction/withdrawal affecting Theorem 1.

No other external theorem is used positively by the G842/G955 shell transform.

## T03 — first suspected one-count flaw tested and narrowed

Initial hostile suspicion: G736 writes `r0=c0+a0 k` but later Poisson-sums over all integer `r0`, possibly losing the physical progression.

After reading G710/G678/G736 carefully, this is not by itself a valid refutation. G736 has independently unfolded `b1,b2,r0` and inserted the exact product `delta(E1)delta(E2)`, where

`Ei=a0 bi-qi r0-N0`.

The two delta equations restore the original common-`k` affine line after recombination. Thus an all-integer `r0` Poisson sum can be legal in the unfolded representation.

Guardrail retained: the physical one-count cardinality may be quoted only after the complete delta cancellation is legitimately restored; it does not automatically hold shellwise after absolute values.

## T04 — primitive-frequency lemma rederived

On `(q1 c2,c1)=(q2 c1,c2)=1`, these conditions imply `(c1,c2)=1`.

For

`nu=h1 q1 c2-h2 q2 c1+m c1 c2`,

reduce modulo `c1` and `c2`:

`nu == h1 q1 c2 (mod c1)`,

`nu == -h2 q2 c1 (mod c2)`.

Primitive `hi` and the favorable unit conditions give `(nu,c1)=(nu,c2)=1`, hence `(nu,C)=1`, `C=c1 c2`.

Verdict: exact; G842/G955 correctly repair G787's favorable-sector `nu=0` statement.

## T05 — bijection rederived

For primitive integer `nu`, inverse congruences determine unique primitive residues `h1 mod c1`, `h2 mod c2`. The residual numerator is divisible by `C`, determining integer `m`. Conversely every `(h1,h2,m)` gives primitive `nu`.

Verdict: exact.

## T06 — CRT phase rederived

Define `rho mod C` by

`rho == X1 inverse(q1) (mod c1)`,

`rho == X2 inverse(q2) (mod c2)`,

where `Xi=a0 bi-N0`.

CRT character decomposition gives exactly

`e_C(nu rho)=e_{c1}(nu X1 inverse(q1 c2)) e_{c2}(nu X2 inverse(q2 c1))`.

Verdict: exact.

## T07 — local primitive trace and Poisson normalization

For fixed unfolded outer variables and fixed circle pair, the two Heath-Brown kernels and legal `r0` localizer are functions of `r0` but not of the primitive numerators. Poisson gives

`R sum_m hatW(R(m+theta))`.

Using the primitive bijection, the full untruncated packet is

`T_C(rho)=R sum_{(nu,C)=1} hatW(R nu/C)e_C(nu rho)`.

Verdict: exact local transform.

## T08 — Möbius opening and second Poisson

Opened

`1_(nu,C)=1 = sum_{d|C,d|nu} mu(d)`.

With `M=C/d`, checked the Fourier normalization

`R sum_l hatW(R l/M)e_M(l rho) = M sum_{r == rho (mod M)} W(r/R)`.

Hence

`T_C(rho)=sum_{d|C} mu(d)(C/d) sum_{r == rho (mod C/d)}W(r/R)`.

Verdict: exact.

## T09 — local high-shell bound

For one shell modulus `M=C/d`, a compact `R`-scale weight meets one residue class in `O(1+R/M)` points. Thus shell size `O(M+R)`. Summing divisors above `D` gives

`T_>D << N^o(1)(C/D+R)`.

At `C~Q^2`, `R~Q K^-o(1)`, `D=K^eta`, this is

`T_>D << C K^{-eta+o(1)}`.

Verdict: valid pointwise/local trace lemma.

## T10 — decisive hostile finding: positive-envelope transfer gap

Searched G736 for the claimed inherited “positive envelope.” G736 does **not** prove an `L1` bound of size `ARK^2` for the unfolded transformed packet. It states a maintained **physical trivial scale** `ARK^2`.

More importantly, G736 Section 6 explicitly says that after independently unfolding the two semiprime variables of length `B0=QK`, the combined relative gains

`B0^-1 * K^-1 * R^-1 = B0^-2`

are exactly what is needed merely to restore the density of the two physical delta constraints and recover `ARK^2`.

Therefore the high-shell pointwise ratio cannot simply be multiplied by `ARK^2` after absolute values unless a new shellwise transfer estimate is proved.

Formalized the missing implication:

If `|K_hi(X)| <= K^-eta M_X`, triangle gives

`|sum_X a_X K_hi(X)| <= K^-eta sum_X |a_X| M_X`.

To obtain `ARK^{2-eta}` one needs

`sum_X |a_X| M_X << ARK^2 N^o(1)`.

No such estimate is in G736; exact signed delta recombination does not imply it.

Verdict: G842 (7.5)/(0.9) is not proved. G955's statement that the outer state can then be bounded absolutely has the same gap.

## T11 — one-count and sign chronology

Local transform chronology:

1. both physical Möbius factors remain live;
2. both centered-semiprime factors remain live;
3. CRT and primitive-frequency steps use none of them;
4. shell `mu(d)` is a new Möbius factor and is not a physical sign;
5. the local high-shell bound takes `|mu(d)|` only after the exact shell decomposition.

No physical sign is demonstrably spent and reused.

However the complete common-one-count selector is a cancellation property of the full two-delta expansion. Taking absolute values shellwise and then quoting the physical `ARK^2` count loses that chronology unless a transfer theorem is supplied.

Verdict: sign chronology locally passes; one-count-to-positive-envelope transfer fails.

## T12 — `d=1` orbit wording audited

On exact physical support `Ei=0`, one has `Xi=qi r0`, so `rho=r0 mod C`. Thus the physical-locus identity is correct.

But the `d=1` shell is part of the off-shell unfolded delta expansion and is not itself supported on `Ei=0`. Calling the whole shell “exactly the original common quotient orbit” is too strong. The exact statement is only its restriction to physical support.

This matters because G842/G955 then speak of a sparse physical `rho` measure as if the shell decomposition already lived on physical states. A successor theorem must retain the off-shell delta weights or prove a legal push-forward.

## T13 — promotion decision

Promote:

- primitive `nu mod C`;
- primitive-frequency bijection;
- CRT single-character collapse;
- exact primitive trace for fixed unfolded state;
- Möbius/Poisson divisor-shell identity;
- local pointwise high-shell `K^-eta` trace saving.

Reject promotion:

- `ARK^{2-eta}` high-shell M1 component deletion;
- claim that G736 supplies a shellwise positive envelope `ARK^2`;
- claim that only low shells remain as the physical M1 theorem after G842/G955;
- global identification of `d=1` shell with the physical one-count orbit.

Sharp successor: prove the aggregate high-shell theorem on the full unfolded favorable-coprime state with exact delta weights and all four structures, or prove a valid shellwise `L1` transfer bound. Only then compress to a low-shell problem.

M1 OPEN. Goldbach OPEN.

## T14 — files written

Task-owned files:

- `outputs/G1016/RESULT.md`
- `outputs/G1016/TRACE.md`

No write outside `outputs/G1016`. No Lean/lake. No push.

## T15 — final validation and freeze

- secret scan: zero findings before freeze;
- scope validation: task-owned files confined to `outputs/G1016`;
- final RESULT SHA-256: `89455220c28f216b87849f4989eb9f89be303fac41f4b4f117ffdd3ace7181fa`;
- `RESULT.sha256` written under `outputs/G1016`;
- `RESULT.md` frozen read-only after hashing;
- no Lean/lake; no push; no target averaging.
