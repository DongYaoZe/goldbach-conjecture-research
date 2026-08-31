# G711 TRACE — cross-factor-scale signed composite-conductor M2 attack

Date: 2026-08-31  
Durable child: `goldbach-g711-260831`  
Logical session: `s_db3d0bc47173a4e0aa0f054d`  
Write boundary: `outputs/G711/` only.

No Lean/lake. No push. Fixed adversarial even target `N` throughout. No target averaging was introduced.

## T00 — startup and durable binding

Read first:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G711.md`;
- `tasks/G711_PROMPT.txt`;
- `tasks/BATCH_22_G698_G713_MANIFEST.md`.

Started a new Local Shell durable logical session in Goal mode and bound

`goldbach-g711-260831 -> s_db3d0bc47173a4e0aa0f054d`.

Task requirement: attack the unrestricted squarefree composite near-primitive M2 conductor family jointly across factor scales before positivity. Do not return another prescribed-cell theorem. Preserve CRT structure, physical `mu(r)` and Gauss/root-number phase until any explicit positive norm.

No blindness fence was imposed by G711.

## T01 — maintained project geometry inspected

Read the relevant M2 ancestry and current frontier, including:

- Route194: hostile-certified exact conductor decomposition and near-primitive criticality;
- Route249/G571: hostile-certified common-frequency map and repaired descendant `(t,c)` geometry;
- Route338/G679: prime-conductor exact logarithmic boundary;
- Route354/G695: prescribed composite factor-window deletion and its coverage obstruction;
- G696: exact composite common-frequency CRT projector and principal-baseline deletion;
- G462/G476: exact primitive Gauss/root-number reassembly and root-number saturation;
- G518: positive same-character / fully separated moment saturation;
- Route341/352/356 operational frontiers.

The maintained scales are

`Q=N^(1/2)`, `H=Q^(2 beta-1)`, `P=Q^beta`, `U=P^2=QH`, with `4/7<beta<7/12`.

The target is only one additional true negative power of `log N` in the full signed near-primitive composite family; any fixed `N`-power would be much stronger than required.

## T02 — first cross-scale attempt: canonical giant conductor prime

Instead of choosing prescribed factor windows as in G695, isolate the intrinsic one-count sector

`p=P^+(r)>Q^(beta+eta)`

for one fixed `eta>0` and write canonically

`r=p s`.

Because `beta>1/2`, two prime factors larger than `Q^(beta+eta)` cannot both divide `r~Q`. Therefore the giant prime is unique; there is no factorization multiplicity.

The legal same-orientation physical coefficient remains

`P1_chi P2_chi = sum_{u~U} c_u chi(u)`

with `U=P^2` and `sum |c_u|^2 << U/L^2` up to fixed tensor logs. The tempting opposite-orientation `H_chi P_chi` grouping was not used because its coefficient contains a modulus-dependent inverse.

For fixed complementary primitive character `chi_s`, the semiprime coefficient `c_u chi_s(u)` is independent of the varying prime modulus `p`. Since `s<Q^(1-beta-eta)<P`, physical primes cannot divide `s` on this sector.

## T03 — direct primary-source audit: Iwaniec 2022

Directly inspected the primary PDF

`literature/iwaniec_2022_large_sieve_prime_moduli.pdf`

SHA-256

`86C22DD08687EFFB6E458E45C33EF4220F3F02860575EB488D87BE6DB29A568B`.

The inspected pages were text-extracted to the owned note

`outputs/G711/source_notes/iwaniec_2022_theorems_p1_p6.txt`.

Theorem 2 gives prime-modulus large sieve scale

`R^2/log D * sum |a_n|^2`, `D=R/sqrt(X)`,

under the printed short-length / small-prime-free conditions. For G711,

`R=Q/s`, `X=U=Q^(2 beta)`, hence `D=Q^(1-beta)/s >= Q^eta`.

Thus the theorem is uniformly legal on the canonical giant-prime sector with a fixed-power margin. Theorem 4's endpoint crop is not used.

The scalar theorem is extended to Hilbert-valued complementary coordinates only by applying the scalar nonnegative inequality coordinatewise and summing; no new literature theorem is claimed.

## T04 — all-scale positive vector-Iwaniec ledger

Let

`w_r=sqrt(r)/phi(r)`.

At the explicit Cauchy step, all `mu(r)` / root-number unit phases are declared spent and never reused:

`|G_giant| <= (sum w_r |H_chi|^2)^(1/2) (sum w_r |P1_chi P2_chi|^2)^(1/2)`.

Material orthogonality gives

`M_H^> << Q^(3/2) H L^(C_H)`.

For fixed `(s,chi_s)`, Iwaniec gives the prime-modulus semiprime moment. Restoring all complementary primitive characters produces

`M_U^> << Q^(3/2) U L^(-2+C_P) * S`,

where

`S = sum_s phi*(s)/(s phi(s) log(Q^(1-beta)/s))`.

The elementary upper bound `phi*(s)<=phi(s)` gives `S<<1`. Hence

`G_giant << Q^2 H L^(-1+(C_H+C_P)/2)`.

This is a genuine all-factor-scale positive theorem on the canonical giant-prime sector: no prescribed `p` or `s` windows were triangle-summed.

But Route125 restores one positive macroscopic logarithm. Therefore even in the clean tensor ledger this route returns to critical strength and gives no new `L^-delta` after physical normalization.

## T05 — saturation of the complementary harmonic coordinate

To ensure the loss in T04 was not merely a crude upper bound, set for odd squarefree `s`

`b(s)=phi*(s)/phi(s)=prod_{p|s}(p-2)/(p-1)`.

Its Dirichlet series factors as

`sum b(s)s^-z = zeta(z) G(z)`

with an absolutely convergent Euler product near `z=1`. At each odd prime the local value at `z=1` contributes

`(1-p^-1)(1+(p-2)/(p-1)p^-1)=1-2/p^2`,

so `G(1)>0`. Therefore elementarily

`sum_{s<=x} b(s)=G(1)x+o(x)`

and

`sum_{s<=x} b(s)/s=G(1)log x+o(log x)`.

On any fixed subrange `s<=Q^c` with `c<1-beta-eta`, the denominator `log(Q^(1-beta)/s)` is comparable to `L`, while the numerator harmonic mass is comparable to `L`. Thus

`S asymp 1`.

This proves that the direct-sum complementary coordinate genuinely consumes the Iwaniec prime-family logarithm. A stronger method must use off-diagonal covariance between different complementary conductor coordinates before a positive Hilbert norm.

## T06 — fixed Omega sectors and physical sign

For squarefree `r`,

`mu(r)=(-1)^omega(r)`.

Hence on every fixed `Omega(r)=k` sector the physical conductor sign is constant. It cannot give cancellation inside that sector. Any use of `mu(r)` must keep different `Omega` sectors together before positivity.

This observation does not rule out cross-Omega cancellation; it motivates the exact reassembly below.

## T07 — exact all-factor-scale common-frequency reassembly

Starting from the clean G696 common-frequency kernel with polylog lift `ell|j`, set

`M=N-j u`, `q=ell r`, `v=(r,j)`, `d=r/v`.

Squarefree/unit support gives uniquely

`r=v d`, `(v,d)=1`, `(d,ell j)=1`, `d|M`, `(ell r,j)=ell v`.

Therefore the full primitive-conductor family is exactly

`1/phi(ell) * sum_{v|j,(v,ell)=1} mu(v)/phi(v) * sum_{d|M,(d,ell j)=1} mu(d) A_{ell v d,j,u}`.

For a separated conductor localizer this is the localized Möbius divisor shell displayed in RESULT equation (711.2)/(711.39).

No factor scale, conductor factorization or Omega sector is triangle-summed. A composite-only theorem is obtained by inserting the exact condition `omega(vd)>=2` before any norm.

The full Route249 `(a,m,t,c)` descendants are not collapsed by this clean-layer identity; a successor theorem must retain their already-certified masks/signs and restoration ledger.

## T08 — Mellin factor-scale coordinate and composite-only zero mode

For a smooth conductor profile, Mellin/Fourier inversion in `log x` turns the inner full squarefree divisor sum into

`prod_{p|M,p not| ell j} (1-p^(it))`.

On the primitive gcd-one face `ell=v=1`, after restricting to composite conductors only,

`D_comp(t)=sum_{d|M,(d,j)=1,omega(d)>=2} mu(d)d^(it)`

has the exact finite Euler polynomial

`D_comp(t)=prod(1-p^(it))-1+sum p^(it)`.

If `k` eligible prime divisors occur, then

`D_comp(0)=k-1`.

Thus the most obvious cross-Omega zero-frequency cancellation belongs to the **full** squarefree family including unit/prime sectors. Once the prime-conductor sector is separated, the composite-only zero factor-scale mode does not vanish; it leaves an eligible-prime-divisor statistic.

This is an exact no-free-lunch identity, not a lower bound for the full physical sum. Nonzero factor-scale frequencies may still cancel and would constitute new mathematics.

## T09 — root-number / CRT phase audit

Keeping primitive Gauss/root-number phases linearly and summing primitive characters exactly returns the reciprocal/projector kernel by G462/G476. Taking a positive norm instead makes those unit phases invisible.

Therefore the root-number phase is not a second independent random sign that can be multiplied onto the cross-scale vector large sieve. Either it is spent in a positive norm, or one must prove cancellation in the same signed reciprocal/divisor-shell object represented by T07.

Likewise, indexing one physical conductor by multiple possible designated factors cannot create arithmetic interference; a one-count partition is required before such an auxiliary representation is meaningful.

## T10 — remaining theorem after G711

The natural successor is a genuinely non-positive fixed-target covariance for the localized composite Möbius divisor shell on

`M=N-j p1 p2`, `j~Q/H`,

with the exact two prime variables, small lift, centered principal subtraction, and Route249 descendant masks retained. In the clean counting normalization the two physical prime densities already contribute `L^-2`; one needs any further `L^-delta` before restoring the inherited positive physical logarithm.

Equivalent forms are:

1. a non-positive cross-`s` covariance strengthening the giant-prime CRT decomposition;
2. a centered composite common-frequency divisor theorem;
3. a nonzero factor-scale Mellin covariance for the composite divisor polynomial;
4. a direct signed near-primitive Gauss theorem which never passes through a positive direct-sum norm.

No such theorem is proved here. M2 remains open.

## T11 — diagnostics

Created under owned scope:

- `checker.py`;
- `checker.out`;
- `source_notes/iwaniec_2022_theorems_p1_p6.txt`.

`checker.py` checks:

- canonical giant-prime uniqueness and uniform Iwaniec `D>=Q^eta` margins;
- the complementary scale integral is constant-size, not a negative logarithm;
- the global vector-Iwaniec logarithmic ledger;
- exact common-frequency `r <-> (v,d)` reassembly;
- the composite-Omega Mellin polynomial;
- zero-mode cancellation for the full squarefree family and the `omega-1` composite obstruction.

Diagnostic output before final freeze:

```text
PASS canonical giant-prime uniqueness and Iwaniec D>=Q^eta margins
beta=0.57142857: integral int dσ/(1-beta-σ) = 3.94019388 (constant)
beta=0.57500000: integral int dσ/(1-beta-σ) = 3.93182563 (constant)
beta=0.58333333: integral int dσ/(1-beta-σ) = 3.91202301 (constant)
PASS global vector-Iwaniec ledger: pre-physical Q^2 H / L, post-physical Q^2 H
PASS primitive-character cofactor Euler factor: (1-1/p)(1+b(p)/p)=1-2/p^2
PASS exact common-frequency r <-> (v,d) conductor reassembly: 31506 states
PASS composite-Omega Mellin polynomial identity: 16 cases
At factor-scale frequency t=0, composite-only Mobius sum = omega_eligible(M)-1 (not zero).
PASS all-Omega zero mode vanishes; removing prime sector leaves the omega-1 obstruction
ALL G711 DIAGNOSTIC CHECKS PASSED
```

Finite checks are diagnostic only.

## T12 — provenance hashes

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  protocol
E3807C68BE5F50C34EBBC5CBEC6143F1ABB3711F5D68C3B7A213A7DEC443C4C6  tasks/G711.md
91605217D87D82B53BBD1D543CC397A994EA89F379EDD3EA703C061C8993768C  G711 prompt
C819CA15BBC479E262175929BBB9FA6AE89559B4E22C57401A3F65BA853D250B  Wave31 manifest
E7565D430C0B32FFCAEC57A0212BA554D604C8E875AC080107AF9B6567B54A58  Route194
11564B68AA26E732550CB61DA477218D66D9DA610653BE02F657848AFC59E099  Route249
8E45694C560D88FC25146E122F0E2A5596952E086F192416886DC2F466BEBB07  Route338
83A075CBD350313028579C4A98B0B8280D8553B3D2512A62EB4AE31BDEC0958D  Route354
DB61C69482A754FBF5B57434BE75A56B50973A11F6D571D60D8AB848E7EF20D3  G679 RESULT
492530726645317A9817A6EF7A7A758E9F24279D5E1C50F581B3CDFCFDD0B76A  G695 RESULT
A5D822B476709932CDCC3124F8B50B38BED3B67ED347F8C34589A9C82D3FC814  G696 RESULT
0AEEBF8E1EE2B0447FA538D9DB5014A13D956ED43C46B71757E91A1325F45359  G476 RESULT
AFA23892A58A1F3564ABA62E181463FB923769EB2C41F0492B62183188D572CD  G518 RESULT
86C22DD08687EFFB6E458E45C33EF4220F3F02860575EB488D87BE6DB29A568B  Iwaniec 2022 primary PDF
```

## T13 — continuation / pre-freeze status

The first web turn ended after `RESULT.md` had been written but before protocol finalization. No completion was claimed. The durable logical session remained active and was explicitly resumed/taken over in the continuation turn.

Current mathematical verdict before final validation:

- unrestricted positive vector-Iwaniec across factor scales: **proved critical-scale saturation**;
- exact cross-factor-scale Möbius divisor-shell reassembly: **proved clean-layer identity**;
- composite-only zero factor-scale automatic Möbius cancellation: **refuted by exact `omega_eligible-1` identity**;
- unrestricted composite `L^-delta` theorem: **OPEN**;
- M2: **OPEN**;
- Goldbach: **OPEN**.

Final checker rerun, RESULT/TRACE reread, scope/secret validation, freeze/hash, durable completion, and Goal/session finish follow after this entry.

## T14 — transient scope deviation and repair

During the primary-source extraction in the first turn, `pdftotext` was initially pointed at the temporary path `outputs/G711_iwaniec_tmp.txt`, which is outside the literal owned `outputs/G711/` directory. The file was immediately moved to `outputs/G711/source_notes/iwaniec_2022_theorems_p1_p6.txt`; no copy remains at the temporary path. This was a protocol-scope mistake in tool path selection and is recorded explicitly rather than hidden.

The continuation scope check includes both `outputs/G711/` and `outputs/G711_iwaniec_tmp.txt`; current status shows only the owned `outputs/G711/` tree and no residual temporary file. No pre-existing or sibling file was modified or deleted.

## T15 — final freeze and durable completion

Final diagnostic rerun: `ALL G711 DIAGNOSTIC CHECKS PASSED`.

Final owned artifacts:

- `RESULT.md`;
- `TRACE.md`;
- `RESULT.sha256`;
- `checker.py`;
- `checker.out`;
- `source_notes/iwaniec_2022_theorems_p1_p6.txt`.

Secret scan over `outputs/G711/**`: no findings.

Final scope validation confirms `outputs/G711_iwaniec_tmp.txt` does not exist and the current G711 status is only the owned untracked directory `outputs/G711/`.

`RESULT.md` was frozen read-only with SHA-256

`28299184BF3433BD08EF1CA9F6CAACF7791670A7ADFF25EE997928A14A0B1D76`.

`RESULT.sha256` contains the same digest. Reverification after freeze confirmed both digest and read-only flag.

Durable completion succeeded:

`goldbach-g711-260831` -> `durable_task_status=completed`, `legacy_task_state=COMPLETED`, completion ref

`outputs/G711/RESULT.md#sha256=28299184BF3433BD08EF1CA9F6CAACF7791670A7ADFF25EE997928A14A0B1D76`.

No Lean/lake. No push. M2 and Goldbach remain OPEN.
