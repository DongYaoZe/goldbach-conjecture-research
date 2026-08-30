# G140 TRACE — hostile feasibility audit of a signed Buchstab/Chen LP

Date: 2026-08-29  
Durable child: `goldbach-g140-260829`  
Logical session: `s_21b304a5b10b7796600c7e6d`  
Active run: `r_3ba9972446eb15131a52ebc8`

## Scope

Task: independently test whether the exact `eta=1/3` Route006 signed packet can be lower-bounded by a finite Buchstab/Chen LP assembled from currently published nonnegative sieve inequalities. In particular:

- do not inherit a G139 signed construction without reopening the sources;
- include the Wu-blind semiprime band `p<N^(1/11.49)`;
- include smooth-core parity children;
- seek a dual/Farkas obstruction, or reconstruct a legal positive certificate if one exists.

Constraints obeyed:

- new Local Shell durable logical session created in Goal mode;
- bound to `goldbach-g140-260829` with the requested LWS CLI;
- all project writes are under `outputs/G140`;
- no Lean/lake command;
- no push;
- no shared synthesis edit.

## Durable setup

New logical session:

`session_id = s_21b304a5b10b7796600c7e6d`

Binding command (run from `D:\Documents\tools\localshell-web-supervisor`):

```cmd
set PYTHONPATH=src&& python -m lws child-bind-session goldbach-g140-260829 --session-id s_21b304a5b10b7796600c7e6d
```

returned

`goldbach-g140-260829 session=s_21b304a5b10b7796600c7e6d`.

Goal plan stages: bind / read / audit / write / verify.

## Required project inputs read

Directly read and used:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G140.md`;
- `tasks/G139.md` and neighboring adversarial task packets for intended scope;
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`;
- `synthesis/PARENT_ROUTE_008_joint_margin.md`;
- `synthesis/PARENT_ROUTE_009_li_wu_semiprime_weights.md`;
- `synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md`;
- `synthesis/PARENT_ROUTE_069_eta_phase_minimal_survivor_and_signed_target.md`;
- `synthesis/PARENT_ROUTE_070_preCauchy_additive_product_interface.md`;
- `outputs/G123/RESULT.md`;
- `outputs/G125/RESULT.md`;
- `outputs/G128/RESULT.md`, `TRACE.md`;
- `outputs/G129/RESULT.md`;
- `outputs/G130/RESULT.md`;
- `outputs/G131/RESULT.md`.

G139 initially had no task output. During this audit `outputs/G139/signed_lp_probe.py` and `.txt` appeared. They were read only after the independent source audit below. Their constants agree with the independent derivation, but no G139 conclusion was accepted on authority.

## Primary sources reopened independently

The following locally cached primary copies were opened directly, rather than relying on G128 prose.

### Wu 2008

`outputs/G128/wu_0709.3764.pdf` / `.txt`  
J. Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), arXiv:0709.3764.

Primary extracted-text checks:

- lines 173--216: Lemma 2.2 and literal definitions of `Upsilon_1,...,Upsilon_11`;
- lines 220--223: after (2.3), the source explicitly says the `S4` term is **dropped by non-negativity**;
- lines 249--307: later Buchstab equalities are inserted into one-sided inequalities and the final comparison gives the stated Lemma 2.2 certificate.

This certifies that the final Wu row is not an arithmetic-function identity. Its signs cannot be multiplied by an unrelated sign-changing Route006 coefficient.

### Matomaki--Zuniga Alterman 2025

`outputs/G128/matomaki_zuniga_2405.19063.pdf` / `.txt`  
K. Matomaki and S. Zuniga Alterman, *Weighted sieves with switching*, arXiv:2405.19063 / Math. Proc. Camb. Phil. Soc. 179 (2025).

Primary extracted-text checks:

- lines 263--286: linear-sieve functions satisfy `sf(s)=0` for `0<s<=2`, and Lemma 2.5 uses `s=theta log x/log z`;
- lines 338--347: negative weighted contributions are treated trivially and `W^+(n)=max(W(n),0)` is introduced;
- lines 364--381: the switched bad term is replaced by `|mu(n)| W^+(n)` before factorization/switching;
- Theorem 3.2 uses level `0.267` in the original and switched problems to find `(p,P3)` pairs.

Thus the switching architecture deliberately removes Mobius parity before its useful upper estimates.

### Runbo Li 2026 Chen paper

`outputs/G128/runbo_li_chen_2026.pdf` / `.txt`  
Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78) (2026), 39--61.

Primary extracted-text checks:

- lines 129--132: maximum stated Goldbach distribution level `19101/32000 ~= 0.5969`;
- lines 496--500: Lemma 3.1 is obtained from Wu Lemma 2.2 using `kappa_1=1/11.49`, `kappa_2=1/6.18`;
- lines 1182 onward: `S11` is Chen-switched and then estimated from above; equation (28) gives `S11 <= 1.30656 C(N)N/log^2 N`;
- lines 1331--1340: the Harman step enlarges the sieve monotonically because `p3>p4`, yielding the one-sided inequality (32);
- lines 1397--1402: final combination gives `4D_{1,2}(N) >= 7.8912 C(N)N/log^2 N`.

Runbo improves analytic constants and distribution ranges, but the combinatorial certificate remains the Wu one-sided row and subsequent switched terms are again bounded one-sidedly.

## Exact endpoint target reconstructed

At `alpha=N^(1/3)`, on primitive squarefree composite support write

`m=a r`,

where every prime of `a` is at most `alpha` and every prime of `r` is strictly larger than `alpha`. Define

`B_alpha(a)=sum_{d|a,d<=alpha} mu(d) log d`.

The exact centered coefficient is

`C_{N,alpha}(a,r)=B_alpha(a)-mu(a)mu(r)J_N(ar)`.

In the macroscopic fixed-power bulk, the full Route006 mean gives

`J_N(m)=-mathfrak S(N)+o(1)`, hence

`C=B_alpha(a)+mathfrak S(N)mu(a)mu(r)+o(1)`.

At the endpoint `Omega(r)<=2`; if `a<=alpha` then `B_alpha(a)=-Lambda(a)`.

No factor-restricted recentering was introduced.

## Independent source-level blind-band computation

Let

`kappa1=1/11.49`, `kappa2=1/6.18`, `g=1/2-3*kappa1`.

Take a main-scale semiprime

`m=pq`, `p=N^(u+o(1))`, `q=N^(1-u+o(1))`,

with a compact `u` interval strictly inside `(0,kappa1)`.

Endpoint Route006:

- `a=p<=alpha`, `r=q`, `Omega(r)=1`;
- `B_alpha(p)=-log p`;
- `mu(pq)=+1`;
- therefore
  `C_{N,alpha}(pq)=mathfrak S(N)-log p+o(1)`;
- since `mathfrak S(N)=O(loglog N)`, `C/log N -> -u<0`.

Now evaluate every Wu Lemma-2.2 term directly on the same two-prime configuration:

- `Upsilon_1,Upsilon_2`: zero because the residual integer has the prime factor `p<N^kappa1`;
- `Upsilon_3,...,Upsilon_9`: every admissible extracted small factor starts at `N^kappa1`; `p` is below it, while the other factor `q=N^(1-u+o(1))` is above the printed extraction ranges;
- `Upsilon_10,Upsilon_11`: zero because they require four extracted prime factors.

Therefore the **entire right-hand Wu configuration weight is exactly zero** on this compact band.

The left side `D_{1,2}` does count a genuine semiprime. Hence adding blind-band mass makes the basic combinatorial inequality `4D>=W` easier, not harder.

This conclusion was derived from the primary definitions before reading G139's probe.

## Second null direction: a pure smooth-core parity child

Choose fixed exponents

`0<x<y<kappa1`, `x+y<1/3`,

and a macroscopic squarefree

`m=p1 p2 q`,

with `p1=N^(x+o(1))`, `p2=N^(y+o(1))`, `q=N^(1-x-y+o(1))`.

Then `a=p1p2<=alpha` and `r=q>P(alpha)`. Since `a` is squarefree composite,

`B_alpha(a)=-Lambda(a)=0`,

while `mu(m)=-1`. Thus

`C_{N,alpha}(m)=-mathfrak S(N)+o(1)`.

Wu incidence is again zero:

- base sifted terms fail because of the two factors below `N^kappa1`;
- the only factor above `N^kappa1` is the huge `q`, outside the extracted ranges;
- four-factor terms are impossible.

Also `D_{1,2}` does not count this `Omega=3` state. Hence the Wu row is `0>=0` on this atom. Matomaki--Zuniga's switching does not restore its sign: their switched bad observable is built from `W^+` and `|mu|`.

This is a literal pure-parity negative coordinate: its physical logarithmic derivative is zero and the negativity is entirely the full centered Mobius mean.

## Lower beta-sieve endpoint

For `z=N^(1/3)` and Runbo's maximum stated level

`theta=19101/32000`,

Matomaki--Zuniga's literal linear-sieve parameter is

`s=theta/(1/3)=3theta=57303/32000=1.79071875<2`.

Their source definition has `f(s)=0` for `s<=2`.

Thus even if Runbo's maximum distribution level is granted to an ordinary lower beta sieve, the lower main term at the sign-optimal cutoff is exactly zero. There is no hidden positive rough-parent row available from ordinary lower sieve constants.

## Farkas / LP sign ledger

For a lower-bound LP with nonnegative cell variables `x_j`, constraints of the form

`A_i x >= b_i`

may be combined with nonnegative multipliers. To imply a target lower bound `c x >= B` without an upper constraint on a coordinate, the combined row must have a coefficient no larger than the target coefficient on that nonnegative coordinate.

On the blind semiprime coordinate `B`:

- target coefficient: `c_B=mathfrak S(N)-log p<0`;
- Wu/Runbo right-hand certificate coefficient: `0`;
- the basic `4D-W` inequality coefficient is positive (`4`), so it points in the wrong direction for paying a negative target coordinate;
- ordinary lower beta-sieve main: `0` at `s<2`;
- Matomaki--Zuniga switched rows have no Mobius-signed coefficient.

Therefore no nonnegative combination of the currently available **lower rows** can produce the required negative blind-coordinate coefficient. A legal certificate must introduce either

1. an upper bound on the blind coordinate (a row `-x_B >= -U_B`), or
2. a genuinely signed cross-cell inequality coupling it to positive cells.

The same conclusion holds a fortiori for the pure-parity `Omega=3` null coordinate.

## Cost of repairing the blind coordinate by an ordinary positive upper sieve

Take one compact power shell `P<p<=2P`, `P=N^u`, `0<u<kappa1`, bounded away from endpoints. For fixed `p`, the simultaneous conditions

`q prime`, `N-pq prime`

form a two-linear-form upper-sieve problem of length `asymp N/p`. A standard positive Selberg/linear-sieve upper bound has the natural scale

`#(q,N-pq prime) <<_u mathfrak S(N) (N/p)/log^2 N`,

up to harmless local factors on a primitive shell.

Restoring the Route006 weights `Lambda(N-pq) <= log N` and `log p asymp u log N` cancels the two prime logarithms. Summing over primes `p` in one multiplicative shell uses

`sum_{P<p<=2P} 1/p asymp 1/log P asymp 1/(u log N)`.

Hence the safe termwise envelope is

`|P_blind-shell| <<_u mathfrak S(N) N/log N`.

This is an **upper-bound scale**, not a claim about the actual size or sign of the blind packet.

Route010's sharp uniform reserve is only

`(e^gamma+o(1)) N/log N`.

On the extremizing even primorial sequence,

`mathfrak S(N)~e^gamma loglog N`.

Therefore inserting the available sign-blind upper sieve as the needed LP upper row costs an extra diverging `loglog N` factor. Constant optimization inside the same positive-sieve architecture cannot remove it.

This proves a method-level dual no-go: either retain a new signed coupling before the upper bound, or lose more than the entire sharp Route010 margin on the extremal targets.

## Vanishing-contamination stress test

The blind direction is not numerically marginal. Compare a certificate-positive state with centered coefficient `+S` to the blind semiprime coefficient `S-u log N` (`S=mathfrak S(N)`). Ignoring common `Lambda` factors, the blind/positive event ratio needed merely to cancel the positive target is

`S/(u log N-S)`.

Along primorial targets `S~e^gamma loglog N`, this tends to zero.

`outputs/G140/dual_obstruction.py` checks the source constants and prints this ratio. For the representative blind exponent `u=kappa1/2`, the ratio falls from about `3.9e-2` at `log N=10^4` to `5.7e-4` at `log N=10^6`. The script is only a numerical illustration of the exact asymptotic `S/(u log N)->0`.

Thus a nonnegative certificate can look overwhelmingly supported on its favorable cells and still be destroyed in the signed Route006 objective by a vanishing fraction of Wu-blind semiprime mass.

## Why exact Buchstab refinement does not itself repair the obstruction

An exact Buchstab identity may subdivide the blind atom into more variables, but the atom itself remains a genuine basis configuration and every identity is satisfied by assigning all descendants their literal incidences. Refinement therefore does not manufacture a sign estimate.

The obstruction disappears only if one of the refined leaves can be bounded with a **new direction-compatible theorem**. The current source ledger does not provide one:

- Wu/Runbo useful constants appear only after one-sided positivity operations;
- MZA explicitly uses `W^+` and `|mu|`;
- ordinary lower beta sieve has zero endpoint main;
- the already-audited Maynard/Runbo/ABL large-modulus theorems do not accept the exact reflected rough-Mobius / simultaneous-prime quotient as a legal coefficient slot (G125/G131, with primary sources checked there).

Hence a finite state expansion is bookkeeping, not a legal signed certificate.

## G139 cross-check

After the source work above, the live G139 probe was read. It independently uses the same constants

- `kappa1=1/11.49`;
- `kappa2=1/6.18`;
- `theta=19101/32000`;
- `f(3theta)=0`;

and identifies a parametric blind-direction LP. This agreement is useful, but G140's verdict does not depend on accepting G139: the sign directions and blind incidence were independently reconstructed from Wu/MZA/Runbo primary text first.

At the time of this trace, G139 had not yet produced `RESULT.md`.

## Reproducibility files written

Only under `outputs/G140`:

- `dual_obstruction.py`;
- `dual_obstruction.txt`;
- `TRACE.md`;
- `RESULT.md` (written after this trace).

No computation is used as proof; the checker only verifies arithmetic constants and asymptotic-ratio examples.

## Input SHA-256 provenance

- `00_RESEARCH_PROTOCOL.md`: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G140.md`: `1F73CDB96AEB08524083A94AFDEFA4B98B2EE362133E52DBC2EA1ED214B5568D`
- Route006: `6BCFFB24AF24B915D092C036DB7788AC6FBA077B092F6ED3F1B73EC0A5CCB63E`
- Route009: `5BCB99FFCEF9BFFC6550D8FC4148223083DCBCFA186FC3DDDD628C9293D22186`
- Route010: `FD1E9952719CC89FB19BC0EE4A96EABDD0A4D03C1BE894FA53AA74E762D8C980`
- Route069: `F0A3540802F9C3358FACB80A210B66DFAABB2644D76F886EB4ADC0C343FDC070`
- Route070: `1C7A1D147A85C9F3CBFC0D4B7C3ABF48E25D9C3E771C06F9679F82EF380DCF86`
- Wu PDF: `6715A00765161E566DF6CF12A8155474E9BCB07A3B2F198395A8334E35A42392`
- Wu text: `2E6BD146E686A5F263E5A8A024DC949B33C116036843814004290A802CD218EC`
- MZA PDF: `D647614DF18640E77156C0B2C89CCE15024EE4DB30AEAD5B205D565D05F47E12`
- MZA text: `17A05CCB05624C8E81461C5A172CF12F3616C35C2C692EF7F54DD6C8A13CC407`
- Runbo Chen PDF: `1C0B3B34E42F55F6DDE4612DEF89316BF11C9555EEFEAC1A27827E12D3292E15`
- Runbo Chen text: `0FC4123421BAE6CAD440E731054B9877A9B8617DEF50C36F820F90EFEF18F45F`

## Interim classification

- exact blind semiprime coordinate: proved from Route006 algebra + primary Wu ranges;
- Wu/Runbo right-hand weight zero there: proved source-level;
- pure-parity `Omega=3` null coordinate: proved exact;
- MZA parity preservation: refuted by source (`W^+`, `|mu|`);
- ordinary lower beta-sieve positive endpoint main: refuted (`f(1.79071875)=0`);
- lower-row Farkas certificate without a blind upper/signed row: impossible coefficientwise;
- repairing the blind coordinate by current positive upper sieve: loses a factor `mathfrak S(N)`, hence `loglog N` on extremal targets;
- legal current signed LP closure of Route006 at `eta=1/3`: not found;
- a universal impossibility theorem against every future signed sieve/dispersion inequality: **not claimed**;
- Goldbach conjecture: open.

## Final verification checkpoint

- Re-ran `dual_obstruction.py`: `PASS`; source constants and endpoint checks unchanged.
- `git status --short -- outputs/G140` shows only `?? outputs/G140/`.
- `git diff --check -- outputs/G140` exited 0.
- Local secret scan of `outputs/G140`: no findings.
- Frozen `RESULT.md` SHA-256:
  `c1c9a6ea4dfe2b9316de218413118732351ae7f197051e5053df74bce2176398`.
- Digest persisted in `outputs/G140/RESULT.sha256`.

## Durable child completion

The command

```cmd
set PYTHONPATH=src&& python -m lws child-complete goldbach-g140-260829 --completion-ref sha256:c1c9a6ea4dfe2b9316de218413118732351ae7f197051e5053df74bce2176398 --json
```

returned:

- `durable_task_status = completed`;
- `legacy_task_state = COMPLETED`;
- `generation = 1`;
- `protocol_revision = 4`;
- completion ref exactly equal to the frozen `RESULT.md` digest.

No Lean/lake command was run. No push was performed.
