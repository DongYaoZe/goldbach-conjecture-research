# G960 TRACE — independent end-to-end fixed-N gate for `a=1.7510548`

Date: 2026-09-01
Task: `tasks/G960.md`
Continuation durable session: `s_4ce6523bce9a09444ed6b74c`
Bound child id: `goldbach-g960-260901`

## 0. Scope

Objective: decide whether Proposition `(1+1.7510548)` is promotion-grade after independently rechecking the two-Buchstab source interfaces and carrying the result through fixed-target deweighting, terminal survivors, one-count, singular-series normalization, Runbo Li's lower bound, and strict endpoint logic.

Hard constraints honored: one fixed adversarial sufficiently large even target `N`; no target averaging; no Lean/lake; no push; writes confined to `outputs/G960`.

The connector's Goal-plan API rejected a `plan_manage start` call because the deployed schema unexpectedly required a hidden `session_id` field not present in the exposed argument schema. No plan/schema mutation was attempted. The durable logical session itself was successfully started and bound through LWS.

## 1. Evidence gate

G960 is not STRICT BLIND. Unfinished siblings were not promoted as theorem evidence.

At the gate:

- `outputs/G957` had no result files.
- `outputs/G958` had only unfinished `TRACE.md`; it was read explicitly as provisional hostile guidance, not theorem evidence.
- `outputs/G959` had interval-certificate scripts/output but no `RESULT.md`; these diagnostics were treated as corroboration only.
- `outputs/G901/RESULT.md` existed but was not read-only/frozen. Current SHA-256 at the audit gate: `3226480e5412589ee2bb5623fed8d0f000991e19207ad97185e66d3dc5403264`. It is the candidate under audit, not a frozen dependency.

Frozen positive project inputs rechecked:

- G851: `3a12773e7c60147f621b204856dac0af206bc7e659e10b2edef8c54a5d9ea988` — hostile-certified repaired Bado/Lichtman transfer.
- G852: `49fd19b1f440c062e8239f8f30c8db5648803964e20fdd7d9d4c50d386ca388e` — two-log removal.
- G853: `c1ffd8fb0f53fc5f4ac61a6d4743e43f290818d8eb5fe663373861804a1e181e` — small-`nu` endpoint repair.
- G854: `2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345` — prime-power deweighting and terminal-survivor cleanup.
- G856: `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5` — repaired one-Buchstab coefficient architecture.
- G894: `17015757237ebbbe30e90f1a5a2690aead25858371710b98f7805f33aac7ee0f` — compact endpoint/support repair.
- G895: `ce31d9e1342ff51cda13863dd5eb48b210f1a021d9863f61c28f89b2461ad515` — independently reconstructed fixed-N count bridge and singular-series normalization.
- G896: `fab2e49c0e5f92512c08ffe985307e6fe06dbc92c6a1fba01645dc9d5e9a4dcf` — independent sixth-order Taylor interval certificate for the old coefficient.

## 2. Primary sources read directly

### 2.1 Lichtman

Primary archive:
`literature/lichtman_2309.08522_source.tar`
SHA-256 `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Directly re-read the proposition labelled `proposition:MainProp` (compiled Proposition 5.2). For a source short factor `U=x^nu` and modulus exponents `(A,B,C)`, with spectral exponent `theta=7/32`, the literal strict source requirements include

`A<nu`,
`2nu+B+2C<1-8 eps`,
`theta+nu+A+5B+2C<2-15 eps`,
`2theta(nu+C-B)+nu+A+5B+2C<2-15 eps`,

together with the 1-bounded/Siegel-Walfisz/roughness/coprimality hypotheses. The theorem is uniform over `0<|a|<x^(1+eps)`, so the fixed growing Goldbach residue is source-legal for local `x=N^(1+o(1))`.

The anatomy function at residue exponent 1 is

`vartheta(t)=min((1+t)/2,(32-34t)/39,57/64-3t/2)`.

The current arXiv record was rechecked on 2026-09-01 and still surfaces the 2023 paper; no correction/withdrawal affecting the used statement was found.

### 2.2 Maynard

Primary preserved text:
`outputs/G38/maynard_2006.07088.txt`
SHA-256 `2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.

Directly re-read Proposition 5.2 and its proof: two-large-variable divisor-function progression estimate, arbitrary interval reduction, smooth factors, and one-log robustness. This supports the frozen G851/G852 two-log removal interface. The current AMS record confirms Memoirs AMS 306 (2025), no. 1543; no correction/withdrawal surfaced.

### 2.3 Matomaki--Zuniga Alterman

Primary published text:
`outputs/G900/sources/matomaki_zuniga_2405.19063.txt`
SHA-256 `17a05ccb05624c8e81461c5a172cf12f3616c35c2c692ef7f54dd6c8a13cc407`.

Directly checked the standard linear-sieve differential equations. With `phi=f/(2e^gamma)` and `Phi=F/(2e^gamma)`, `(u phi(u))'=Phi(u-1)`, and on `3<u<=5`,

`Phi(u)=[1+int_2^(u-1) log(t-1)/t dt]/u`.

The current Cambridge record confirms publication in volume 179 (2025), pp. 351--372; no correction/withdrawal surfaced.

### 2.4 Runbo Li

Primary published PDF:
`outputs/G806/sources/li_2026_published.pdf`
SHA-256 `bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

Direct text and current bibliographic records state the fixed-even-target theorem

`D_{1,2}(N) >= 1.9728 C(N) N/(log N)^2`.

Current 2026 records identify the article in Mathematical Reports 28(78), nos. 1--2, pp. 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`. No correction/retraction surfaced in the targeted check. G806's epistemic caveat remains: G960 uses this exactly as a published literature theorem rather than internally re-proving Li's full numerical computation.

## 3. Hostile defect 1: source epsilon was not paid in G901's wording

G901 used principal levels `vartheta(s)` and `vartheta(s+v)` too literally. The source has fixed strict `-8 eps` and `-15 eps` margins.

Repair adopted in G960:

`eps=10^-10`, fixed once and for all,
`vartheta_*(t)=vartheta(t)-20 eps`.

On the retained safe triangle

`1/9 <= s <= 147/1280`,
`(1-s)/11 <= v <= 25/128-s`,
`t=s+v<=25/128`,

the first anatomy branch is active. The repaired source factors use the same G851 hierarchy and have exact positive reserves.

`checker.py` verifies:

- third source-factor positivity margin `53/768-14 eps = 0.069010415266...`;
- Proposition-5.2 condition-2 reserve `28 eps`;
- condition-3 reserve `22 eps`;
- condition-4 reserve `(23+36*7/32)eps = (247/8)eps`;
- old-level coverage of every physical second prime has margin `545/2560-20 eps = 0.212890623...`.

Thus source shrink is a repair, not a fatal obstruction.

## 4. Hostile defect 2: the second moving Buchstab cutoff

The unfinished G958 trace correctly noticed that `S(A_{ell p},p)` has an upper-sieve coefficient whose prime support depends on the running second prime `p`. It cannot be fed literally to Lichtman as an independent modulus array.

G960 repairs this before the theorem call.

Partition the second-prime range into short multiplicative packets

`Y < p <= Y(1+eta_B)`, `eta_B=(log N)^(-B)`.

By Buchstab/positivity,

`S(A_{ell p},Y)-S(A_{ell p},p)=sum_{Y<=r<p} S(A_{ell p r},r) >=0`.

Therefore for the needed second-layer upper bound it is safe to replace `S(A_{ell p},p)` by the fixed-cutoff `S(A_{ell p},Y)`. The resulting residual modified sieve coefficient depends only on the packet endpoint `Y`, not on the running `p`. All residual sieve primes are `<Y<p<ell`, so the two largest exposed prime factors recover `(ell,p)` uniquely; no modulus multiplicity is introduced.

The positive freeze loss is retained. Discarding the remaining sifting condition gives, over one outer `ell` dyadic range and one `p` packet, an elementary bound of the same form as G851's first-cutoff repair. Summing the packets gives

`E_freeze,2 << eta_B x + eta_B x^(s+2v+o(1))`.

On the safe triangle,

`s+2v <= 2*(25/128)-1/9 = 161/576 <1`.

Therefore

`E_freeze,2 << eta_B x + eta_B x^(161/576+o(1))`,

which is `O_A(x log^{-A}x)` after choosing `B` sufficiently large. It is asymptotically zero on the coefficient scale and cannot consume the fixed numerical margin.

This step uses only positivity and elementary counting; no distribution theorem is used circularly.

## 5. G901 polytope wording repair

G901 called one displayed finite union the 'complete exact' multi-Buchstab polytope. That label is stronger than needed and was not independently established: other legal placements of residual well-factorable factors may exist.

G960 does not promote that completeness claim. It promotes only the explicit assignment family actually used on the safe triangle, where `Q2=ell p` and the G851-style `Q1,Q3` split is source-legal after the `20 eps` shrink. This is sufficient for the theorem.

## 6. Independent numerical certificate

Task-owned checker:
`outputs/G960/checker.py`
SHA-256 `8af629540f177adb7cc3d872394eda14589fd6a78abff4d0368f71b38655e08f`.

Output:
`outputs/G960/checker.txt`
SHA-256 `5ac2a89f5ea1b72d7491eb2775386f20fcb45648f3743e262bb20649fa704bca`.

The old one-Buchstab coefficient is re-evaluated through frozen G896's independent sixth-order Taylor interval code at

`a=4377637/2500000=1.7510548`.

Certified old excess:

`K_old(a)-1.9728` in
`[9.139918032490400...e-6, 9.139918032518123...e-6]`.

For the repaired levels, the checker uses

`u0e=(1-s-2v-40eps)/(2v)`,
`u1e=u0e+1/2`,

and the source-shrunk outer weight

`W_e(s)=log((1+s-40eps)/(1-s+40eps))`.

It validates `Phi` decreasing on the needed interval and integrates a rational 10x10 inscribed rectangle core with directed interval arithmetic plus Simpson fourth-derivative remainder.

Certified source-shrunk saving:

`E_2,core` in
`[1.0247342540627665...e-5, 1.0247486709284282...e-5]`.

Hence

`E_2,core-(K_old(a)-1.9728)` in
`[1.1074245081095423...e-6, 1.1075686767938821...e-6]`.

The strict lower endpoint is positive.

Additional exact support diagnostics:

- `29/50-1/a = 1951473/218881850 >0`;
- `2/a-1-147/1280 = 153112001/5603375360 >0`;
- physical order `p<ell` holds on the safe triangle;
- nested freeze exponent `161/576<1`.

The checker is a finite certificate for explicit analytic inequalities; it is not finite verification of Goldbach.

## 7. Fixed-N endgame rechecked

Frozen G854 and G895 were re-opened for the exact cleanup and count bridge, not merely cited by label.

For `1<a<2`, orient every semiprime complement uniquely as `r<=q` and define the bad set by `r>q^(a-1)`. Prime-square complements `r=q` are physical prime pairs and occur once; they are not confused with analytic proper prime powers from von Mangoldt deweighting.

G854 proves for the actual AP discrepancy:

- proper analytic prime powers are removable with power/arbitrary-log saving;
- the exceptional equality `uv=N` is separately harmless;
- the endpoint `N-p=1` costs at most one;
- terminal `N-rq=1` costs `O(1)`;
- every false positive composite terminal survivor lies in `r|N` or `q|N`, and these are `o_A(N log^{-A}N)`;
- all cleanup is `o(C(N)N/log^2 N)` at fixed target.

The singular factor

`C(N)=prod_{p|N,p>2}(p-1)/(p-2) * prod_{p>2}(1-1/(p-1)^2)`

has a fixed positive lower bound, so `O(1)` endpoints are eventually dominated by a fixed positive coefficient gap.

The repaired bad coefficient therefore satisfies

`B_a(N) <= (1.9728-delta+o(1)) C(N)N/log^2 N`

with certified `delta>1.1074245081e-6`.

Runbo Li gives

`D_{1,2}(N) >= 1.9728 C(N)N/log^2 N`.

After deleting the at-most-one `N-p=1` endpoint, the difference is positive for every sufficiently large fixed even `N`. Hence at least one almost-prime complement is not `a`-bad. It is either a prime (take auxiliary `r=1`) or a uniquely oriented semiprime with `r<=q^(a-1)`.

No target averaging appears in this implication.

## 8. Sign chronology

- Buchstab identities are formed exactly before positive discrepancy norms.
- The first exposed layer is globally subtracted.
- Its nested second layers are positive and are upper-bounded before being subtracted inside the first-layer lower bound.
- A stronger legal second-layer upper transfer improves that first-layer lower bound, and therefore decreases the global bad-count upper coefficient.
- The packet-freeze errors have the adverse/positive sign and are retained explicitly.
- Heath--Brown/Mobius signs remain algebraic until an absolute discrepancy norm erases them; no erased sign is later reused.
- No root-number sign crosses the theorem interface in this branch. The `theta=7/32` parameter is a spectral exponent, not a sign resource.

## 9. Final classification reached before file freeze

G901 as written requires repair at two interfaces: explicit source-epsilon shrink and the nested moving-cutoff freeze; its 'complete exact polytope' wording is also narrowed.

After those repairs, G960 finds no remaining fixed-N, one-count, sign, source-interface, endpoint, deweighting, normalization, or numerical obstruction.

Planned final verdict: `PASS WITH EXPLICIT REPAIR — Proposition (1+1.7510548) is promotion-grade as a literature-dependent internal project theorem; G901 verbatim is not.`

Binary Goldbach remains OPEN.
