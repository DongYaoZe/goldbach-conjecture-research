# G128 TRACE — signed Chen/Buchstab endpoint audit

Date: 2026-08-29  
Durable child: `goldbach-g128-260829`  
Logical session: `s_2422ef46a65929ebbd5794ad`  
Active run: `r_b1ae83ec001c356cecce5f73`

## Scope and constraints

Task: at `alpha=N^(1/3)`, derive the complete signed smooth-core/nonrough Route006 packet with the full centered mean, retain the positive rough-semiprime sector, and test current Chen/Wu/weighted-sieve switching machinery against the sharp Route010 counterexample reserve without taking factorwise absolute values.

Constraints obeyed:

- started a new Local Shell durable logical session in Goal mode;
- bound it to `goldbach-g128-260829` with the requested `lws child-bind-session` command;
- wrote project files only under `outputs/G128`;
- no Lean or lake command;
- no push;
- no shared synthesis file was edited;
- primary-source downloads and text extractions were kept inside `outputs/G128`.

## Durable setup

New logical session:

`session_id = s_2422ef46a65929ebbd5794ad`

Bound with:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g128-260829 --session-id s_2422ef46a65929ebbd5794ad
```

Binding returned:

`goldbach-g128-260829 session=s_2422ef46a65929ebbd5794ad`

A Goal plan was created with bind/read/audit/write/verify stages.

## Required project inputs read

Directly read:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.
- `tasks/G128.md`, SHA-256 `B648E6AA13A8F4F8BDE159C133C4D500DF8FB05460A5A47A666F6C4C27038C0B`.
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`.
- `synthesis/PARENT_ROUTE_008_joint_margin.md`, SHA-256 `B7D7396AFCBE575BDE841D01AFCE1CCE47B26CD7D47E54E80CF9864F64EE2E74`.
- `synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md`.
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`.
- `synthesis/PARENT_ROUTE_068_eta_one_third_sign_phase.md`.
- `synthesis/PARENT_ROUTE_069_eta_phase_minimal_survivor_and_signed_target.md`.
- `synthesis/PARENT_ROUTE_009_li_wu_semiprime_weights.md` as a configuration-level cross-check after the primary-source derivation.

Required hostile/current audits read:

- `outputs/G119/RESULT.md` and `TRACE.md`.
- `outputs/G120/RESULT.md` and `TRACE.md`.
- `outputs/G121/RESULT.md` and `TRACE.md`.
- `outputs/G123/RESULT.md` and `TRACE.md`.
- `outputs/G122/RESULT.md` and `TRACE.md` (live/final material available in the workspace).

Key inherited facts were not accepted blindly: the complete mean and endpoint signs were independently reconstructed and finite-checked below.

## Primary literature acquired and inspected

All primary PDFs were downloaded into `outputs/G128` and converted with `pdftotext -layout` for source-level inspection.

### Wu 2008

File: `wu_0709.3764.pdf`  
SHA-256: `6715A00765161E566DF6CF12A8155474E9BCB07A3B2F198395A8334E35A42392`

Source: J. Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), arXiv:0709.3764.

Inspected extracted-text lines approximately 160--315, especially:

- Lemma 2.2 and definitions of `Upsilon_1,...,Upsilon_11`;
- equation (2.3);
- source sentence immediately after (2.3): the `S4` term is dropped by non-negativity;
- threefold/twofold Buchstab equalities feeding (2.4);
- equation (2.5), addition to (2.6), and the final one-sided comparison producing `Upsilon_10,Upsilon_11`.

This directly verifies that Wu's final certificate is a one-sided inequality with irreversible positivity deletions, not an arithmetic-function identity.

### Matomaki--Zuniga Alterman weighted switching

File: `matomaki_zuniga_2405.19063.pdf`  
SHA-256: `D647614DF18640E77156C0B2C89CCE15024EE4DB30AEAD5B205D565D05F47E12`

Source: K. Matomaki and S. Zuniga Alterman, *Weighted sieves with switching*, arXiv:2405.19063 / Math. Proc. Camb. Phil. Soc. 179 (2025).

Inspected:

- linear-sieve definition and Lemma 2.5, extracted lines about 259--294;
- exact formulas `sf(s)=0` for `0<s<=2` and `sF(s)=2e^gamma` for `0<s<=3`;
- weighted setup lines about 312--419;
- the reduction at lines about 325--376 replacing the bad sum by `W^+(n)=max(W(n),0)` and then by `|mu(n)|W^+(n)` before switching;
- Theorem 3.2 and its `0.267` original/switched distribution threshold for finding `(p,P3)` pairs.

This verifies source-level parity loss: the switching theorem is purposely formulated in nonnegative weights and absolute squarefree support, not in signed Mobius parity.

### Runbo Li 2026

File: `runbo_li_chen_2026.pdf`  
SHA-256: `1C0B3B34E42F55F6DDE4612DEF89316BF11C9555EEFEAC1A27827E12D3292E15`

Source: Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78) (2026), 39--61.

Inspected:

- Theorem 1.1, `D_{1,2}(N)>=1.9728 C(N)N/log^2 N`;
- stated maximum Goldbach distribution level `19101/32000 approx 0.5969`;
- Lemma 2.2, the switched/factorized distribution estimate actually used after Chen switching;
- Lemma 3.1, obtained by taking `kappa_1=1/11.49`, `kappa_2=1/6.18` in Wu Lemma 2.2;
- equations (26)--(29): exact Chen switch for `S11`, Buchstab expansion, then one-sided upper estimate `S11<=1.30656 C(N)N/log^2 N` and `G1<6.06932`;
- equations (30)--(31) for neighboring switched terms;
- equation (32): the stated Harman-sieve device, replacing a sieve at `p3` by the larger sieve at `p4` because `p3>p4`;
- final combination giving `4D_{1,2}>=7.8912 C(N)N/log^2 N`.

The actual Chen switch itself is an exact reparametrization; the estimates after it are one-sided and nonnegative. The Harman-style step is also monotone, not sign preserving.

## Independent derivation A — smooth core and complete mean

For primitive squarefree composite `m`, write

`m=a r`,

where every prime factor of `a` is `<=alpha` and every prime factor of `r` is `>alpha`.

Route006 gives the exact moving endpoint

`x_m=ceil(m/alpha)-1`

and the complete mean

`J_N(m)=sum_{k<=x_m,(k,N)=1} mu(k)/phi(k) log(k/m)`.

Define

`B_alpha(a)=sum_{d|a,d<=alpha} mu(d) log d`.

Every low divisor `d<=alpha` of `m` divides `a`; no divisor containing a rough prime can be low. For a squarefree composite, the total Mobius-log divisor sum is zero, hence

`W_high,alpha(m)=B_alpha(a)`.

Therefore the exact primitive centered coefficient is

`C_{N,alpha}(a,r)=B_alpha(a)-mu(a)mu(r)J_N(ar)`.

No divisor restriction is placed on `J_N`.

For fixed-power bulk `m>N^(1/2)`, `x_m>>N^(1/6)` and the audited coefficient estimate gives

`J_N(m)=-S(N)+o(1)`

uniformly, hence

`C=B_alpha(a)+S(N)mu(a)mu(r)+o(1)`.

The short strip was kept exact rather than pointwise replaced.

## Independent derivation B — exact endpoint geometry

At `alpha=N^(1/3)`, if `Omega(r)>=3`, then strict roughness gives

`r>alpha^3=N`,

impossible because `r|m<N`. Hence `Omega(r)<=2`.

If `Omega(r)=2`, then `r>alpha^2`; since `ar<N=alpha^3`, necessarily `a<alpha`. Thus the nominal `Omega(r)=2, a>alpha` branch is empty.

If `a<=alpha`, all divisors of `a` are low and

`B_alpha(a)=sum_{d|a}mu(d)log d=-Lambda(a)`.

These are exact endpoint statements; no asymptotic endpoint convention is used.

## Independent derivation C — signed branch ladder

The bulk coefficients are:

- `r=1`: `B_alpha(a)+S(N)mu(a)`, for `a>alpha`; `a<=alpha` lies in the exact short/no-high range.
- `r=q`: `B_alpha(a)-S(N)mu(a)`; if `a<=alpha`, this is `-Lambda(a)-S(N)mu(a)`.
- `r=q1q2`: `B_alpha(a)+S(N)mu(a)` and automatically `a<alpha`, hence `-Lambda(a)+S(N)mu(a)`.

First cells:

- `a=1,r=P2`: `+S(N)` — favorable rough semiprime.
- `a=p,r=P2`: `-log p-S(N)` — negative `P3` child.
- `a=p1p2<=alpha,r=P2`: `+S(N)`.
- `a=p,r=P1`: `S(N)-log p` — negative macroscopic semiprime for power-sized `p`.
- `a=p1p2<=alpha,r=P1`: `-S(N)`.
- `a=p1p2>alpha,r=P1`: first Boolean-truncated cell `-log(p1p2)-S(N)` when the only low nontrivial divisors are the individual primes.
- `a=p1p2>alpha,r=1`: `S(N)-log(p1p2)` in the same simple truncation geometry.

This is the signed Buchstab ladder before any absolute value.

## Endpoint correction to G122

G122's strict-`eta>1/3` Wu large-large mismatch used an exponent `beta` with `1/3<beta<eta`. At exact `eta=1/3` that interval is empty.

A semiprime with both factors strictly larger than `N^(1/3)` is now exactly `a=1,r=P2`, whose coefficient is positive. Therefore the strict-phase obstruction cannot simply be copied to the endpoint.

This is why G128 retains the rough `P2` mass.

## First source-level legality failure

The task explicitly forbids factorwise absolute values. The source audit finds that all three modern routes cease to be signed before their useful constants appear:

1. Wu (2.3): drops `S4` by non-negativity.
2. Matomaki--Zuniga: replaces the bad term by `W^+`, then uses `|mu|` before switching.
3. Runbo/Harman: after exact switching, upper-sieves the switched cells; the Harman device enlarges a sifted set monotonically.

Thus none of the final inequalities can be multiplied by `B_alpha(a)+S(N)mu(a)mu(r)` when that coefficient changes sign.

This is the earliest logical failure, before numerical optimization.

## First exact configuration failure after granting transport

Take

`0<u<kappa_1=1/11.49`

bounded away from the endpoints, and a macroscopic primitive semiprime

`m=pq~N`, `p~N^u`, `q~N^(1-u)`.

It belongs to `a=p<=alpha`, `r=q`, so its Route006 coefficient is

`S(N)-log p+o(1)<0`.

Direct inspection of the Wu `Upsilon_i` ranges shows the certificate weight is zero:

- the base sifted terms are killed by `p<N^kappa1`;
- all extracted-factor correction ranges begin at `N^kappa1`, while the other factor `q` is much larger than their upper ranges;
- the four-factor cells do not apply.

So the record Chen certificate gives no positive budget at all to the first low-factor semiprime band carrying a negative Route006 derivative.

This independently reproduces the `w_Wu(u)=0` first interval in Route009's configuration profile.

## Linear/beta-sieve constant test

At `z=N^(1/3)`:

- BV `theta=1/2` gives `s=3/2`;
- Runbo's stated maximum `theta=19101/32000` gives `s=57303/32000=1.79071875`.

Matomaki--Zuniga Lemma 2.5 has `f(s)=0` for every `s<=2`. Therefore neither distribution level yields a positive ordinary lower-sieve main term. A direct lower linear sieve would need `theta>2/3`.

At BV level the upper function is

`F(3/2)=4e^gamma/3`.

Combined with the audited endpoint local product

`V_N(N^(1/3))=(3e^-gamma+o(1))S(N)/log N`,

the standard upper envelope is exactly

`(4+o(1))S(N)N/log N`.

This is already too large for the sharp uniform Route010 reserve on primorial-type targets.

## Scale test with the retained rough `P2` cell

A power interval of nonrough semiprime smaller factors contains `Theta(log N)` multiplicative dyadic shells. A two-linear-form upper sieve costs

`O(S(N)N/log N)`

per shell once both the outer `Lambda` and the derivative `log p` are restored. Taking absolute values over the interval therefore costs

`O(S(N)N)`.

A Chen-sized rough `P2` count, even if one could isolate it positively, is only of order `C(N)N/log^2 N`; multiplying by the outer `Lambda~log N` and the positive centered coefficient `S(N)` gives order

`C(N)S(N)N/log N ~ S(N)^2 N/log N`.

Since `S(N)<<loglog N`, the positive rough scale is smaller than the sign-blind negative envelope by `O(loglog N/log N)`.

This is not an asymptotic claim for the true signed negative mass. It is a proof-method diagnosis: factorwise positive majorants destroy the cancellation by a full logarithmic scale.

## Route010/local-factor stress test

Route010's exact primorial extremizer gives counterexample reserve

`E_triangle <= -(e^gamma-o(1))N/log N`.

On the extremizing targets, `S(N)~e^gamma loglog N`; the squarefree-gap factor simultaneously shrinks, so the final reserve has no extra `loglog N`.

The blind semiprime cell can be chosen with `p=N^u` for fixed `u>0`, far larger than the prime divisors forced into a primorial target (`<=~log N`). Thus `(p,N)=1` leaves a full cell after local exclusions. The construction also stays strictly away from `p=alpha`, `u=kappa1`, and every other endpoint.

No local singular-factor accident removes the failure.

## Constant/heuristic probe

Created `constant_probe.py`. Exact outputs used for theorem-facing checks:

- `kappa1=0.087032201915`;
- `kappa2=0.161812297735`;
- `g=0.238903394256`;
- BV `s=1.5`;
- Runbo maximum-level `s=1.79071875`;
- `f(s)=0` for both;
- `F(1.5)=2.374763223987`;
- endpoint `V` multiplier `1.684378450701`, product exactly `4*S(N)N/log N`;
- Runbo lower certificate `4*1.9728=7.8912`.

The script also records heuristic, explicitly non-proof, configuration integrals:

- Wu nonrough semiprime certificate `6.148973941018`;
- Wu rough large-large certificate `5.545177444480`;
- total `11.694151385497`;
- leading negative Route semiprime derivative `2 log(3/2)=0.810930216216` on the `C(N)N` scale;
- the Wu-blind `u<kappa1` part alone `0.182109338905` on the same heuristic scale.

These numbers were kept separate from rigorous conclusions.

## Finite exact checks

### `exact_packet_check.py`

SHA-256: `BCDCE608297D4B3E00F7123D5ABBB4541843FC59D8C20567BAD1BC45001E80E3`

Checks on an exact `N=1000`, `alpha=10` toy geometry:

- direct `W_high` equals `B_alpha(a)` for squarefree composite examples;
- `a<=alpha => B_alpha(a)=-Lambda(a)`;
- `Omega(r)=2 => a<alpha`;
- exhaustive squarefree composites in the toy range satisfy `Omega(r)<=2` and the stronger `R2` core bound.

Output ended with:

`exhaustive squarefree endpoint checks: 138`

### `centered_packet_check.py`

SHA-256: `904FDCDE418570F5D252A5477FF7D3819714E412DDC35ED4C45081C497B8DBC7`

Uses primitive examples at `N=20000`, `alpha=N^(1/3)` and computes the **full** mean `J_N(m)` over all primitive `k<=x_m`.

For every example it verifies exactly/numerically to floating precision

`physical_high = B_alpha(a)`

and

`C = B_alpha(a)-mu(a)mu(r)J_N(ar)`.

Representative output:

```text
m=  899 a=  1 r= 899 j=2 ... C=+1.961868593
m= 2697 a=  3 r= 899 j=2 ... C=-2.896816572
m=18879 a= 21 r= 899 j=2 ... C=+1.720629904
m=   87 a=  3 r=  29 j=1 ... C=+1.683647915
m=  609 a= 21 r=  29 j=1 ... C=-2.153245545
m=  957 a= 33 r=  29 j=1 ... C=-5.461550664
m=   33 a= 33 r=   1 j=0 x=1 ... C=+0.000000000
m=  429 a=429 r=   1 j=0 ... C=-8.297835266
ALL_CENTERED_PACKET_ASSERTIONS_PASS
```

The `m=33` row is a useful warning: `a>alpha` does not by itself justify the asymptotic mean; the short strip must keep exact `J_N` or be removed globally.

### `constant_probe.py`

Current SHA-256 before final verification: `7C5ED8AADFC3DD9A4D6E3893075642084D93DA17A8E3F69631A627135E95CAC5`.

It records source constants and heuristic calibrations only.

## Weakest additional signed theorem isolated

After removing the already-audited short/nonprimitive/prime-power errors, define the composite endpoint packet

`P_1/3(N)=sum Lambda(N-ar)[B_alpha(a)-mu(a)mu(r)J_N(ar)]`

over primitive squarefree composite `ar<N`, `P^+(a)<=alpha<P^-(r)`, `Omega(r)<=2`.

A sufficient and essentially minimal complete new input is one fixed-gap uniform lower bound

`P_1/3(N) >= -(e^gamma-delta)N/log N`

for some `delta>0`, proved **with the entire signed Buchstab ladder coupled before absolute values**.

It must retain the positive rough `a=1,r=P2` parent and the negative/positive descendants simultaneously. A `P2`-only theorem, a theorem with `|mu|`, a factor-restricted mean, or shellwise triangle inequality is insufficient.

A smaller first milestone is a signed theorem on the Wu-blind semiprime band `0<u<1/11.49`, but that alone cannot close the endpoint because the `P3` and Boolean-truncated smooth-core cells remain.

## Final hostile conclusion before finalization

- The exact endpoint is better than every strict `eta>1/3`: large-large `P2` is now favorable.
- The complete centered packet is exactly derivable and has only `Omega(r)=0,1,2` residual branches.
- Existing Chen/Wu/weighted-switching tools do not preserve the needed signs.
- The first explicit record-certificate blind cell is already a negative macroscopic `Omega(m)=2` semiprime.
- Ordinary lower beta sieve remains below parity threshold even at Runbo's improved maximum level.
- Factorwise positive estimates lose a full logarithmic scale against Route010.
- A genuinely signed smooth-core-coupled Buchstab/switching inequality is the missing theorem.
- No proof of Goldbach has been obtained.

## Verification checkpoint

- Re-ran `exact_packet_check.py`: endpoint factor/decomposition assertions passed.
- Re-ran `centered_packet_check.py`: `ALL_CENTERED_PACKET_ASSERTIONS_PASS`.
- Re-ran `constant_probe.py`: source constants unchanged.
- Local secret scan on G128 markdown/Python/text outputs: no findings.
- `git status --short -- outputs/G128` from the Goldbach workspace shows only `?? outputs/G128/`.
- `git diff --check -- outputs/G128` exited 0.
- Frozen `RESULT.md` SHA-256:
  `e4da7fc21a044e7bfa8b3da74275332a21ae378081a4041b7052f6366a2f721d`.
- Digest persisted in `RESULT.sha256`.

## Durable child completion

`lws child-complete goldbach-g128-260829 --completion-ref sha256:e4da7fc21a044e7bfa8b3da74275332a21ae378081a4041b7052f6366a2f721d --json` returned:

- `durable_task_status = completed`;
- `legacy_task_state = COMPLETED`;
- `generation = 1`;
- `protocol_revision = 4`;
- completion ref exactly matches the frozen `RESULT.md` digest.

No Lean/lake command was run. No push was performed.
