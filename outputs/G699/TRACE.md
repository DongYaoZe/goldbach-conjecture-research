# G699 TRACE — hostile primary-source replay of G692 / Route346

Date: 2026-08-31  
Durable child: `goldbach-g699-260831`  
Logical session: `s_365f2da2ca38180a7862047b`  
Goal plan: `7c1567f9bd3a42c9840c9409c8c7bed8`

## 0. Durable setup and scope

User continuation key: `G699`.

Started a fresh Local Shell logical session in Goal mode and bound the registered durable child by

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g699-260831 --session-id s_365f2da2ca38180a7862047b
```

Successful bind output:

`goldbach-g699-260831 session=s_365f2da2ca38180a7862047b`.

Write discipline:

- only `outputs/G699`;
- preserve self-contained `RESULT.md` + chronological `TRACE.md`;
- direct primary sources for all positive literature claims;
- fixed adversarial even `N` throughout;
- no target average used;
- no Möbius/root-number/one-count sign cancellation claimed;
- no Lean/lake;
- no push;
- final RESULT to be frozen read-only and hashed before child completion.

## 1. Task and protocol

Read directly:

- `tasks/G699.md`, SHA-256 `c2113cd4839d29344049042af4e6fdb0f3d7d09f03a1ef96a2ec19f4472f00f5`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Assigned audit:

- replay G692 / candidate Route346 against Guo v3;
- use a primary Landau–Page source;
- check beta, rho, gamma, a, kappa;
- check `R_N=(log N)^(1/5)`, `x=N`;
- check all Guo/KMT base, shift, typicality and partial-length ranges;
- check q0 / Q_N ceiling;
- check physical Q_partial attachment;
- prove/refute `R_N^-kappa log T_N ->0`;
- hostile-test whether physical H4 heavy target C can literally be a Guo shift;
- state strongest safe exceptional-conductor conclusion without estimating its main.

## 2. Candidate under audit

Read:

- `outputs/G692/RESULT.md`, SHA-256 `6c1f1c7106436a39e5135bb1895f57ceedf81bc9bd6110efc64ab0e52aa2f128`;
- `outputs/G692/TRACE.md`, SHA-256 `40a49449f3a86bda97c6cc8ca4a63c4b51da500c7e789bd4305f14204a1bed66`;
- candidate parent copy `audit/WAVE30_PARALLEL_PARENT_DUPLICATES_2026-08-31/late_parent_PARENT_ROUTE_346_candidate_H4_explicit_N_R_synchronization.md`, SHA-256 `f635fa9a83d54c526a6cfbc372a34413e9b361c7ba41ec3c3da978b21d2a5d0f`.

The candidate states the explicit source family

`beta=5, rho=5/2, gamma=15/4, a=1/2000, kappa=73/20`,

sets `R_N=(log N)^(1/5)`, `x=N`, and proposes one enlarged Landau–Page cutoff `T_N=Q_N Q_partial`.

Initial hostile concerns recorded before accepting it:

1. check that the source really has `kappa=gamma-200a`, not another exponent from the final APF saving;
2. check partial KMT intervals, not only the full M range;
3. check typicality with `rho=5/2`, because `rho` is larger than 1 and the local block exponent is near 1;
4. check whether `Q_partial` has a suppressed precision parameter;
5. check whether `C`-as-shift no-go confuses a literal theorem attachment with all conceivable indirect uses;
6. check Landau–Page constants rather than only comparing exponents informally.

## 3. Independent current Guo v3 source

Downloaded arXiv v3 directly into the G699 output directory:

`outputs/G699/sources/guo_v3.tar`

SHA-256:

`9dbf542383507343814acda2b4dccb19d81cf6ea77f58c54a5767e807f843eb3`.

Extracted under `outputs/G699/sources/guo/`.

Critical section hashes:

- `08_progression_fourier.tex`: `f60c71c31635ec954921b32c535076bf0ad96a35fc2ef6a9a4475d18d3df43fa`;
- `09_exceptional_modulus.tex`: `698796585d87045f8316172c642cb84a9a64a307955113e28cfed85300cdead2`;
- `10_superpolylog_transfer.tex`: `f3d38a68cd7c558af5a8a55f5ee4fdc615243643b3d0274c0b9c81d9d9eb0d0d`.

These exactly match G692's cached v3 source. Therefore G699 is not auditing a stale mathematical snapshot.

The source main TeX labels itself August 26, 2026. A minor title-wording mismatch between local TeX and arXiv metadata was noted but is mathematically irrelevant.

## 4. Guo parameter audit

Direct Section 8 source conditions:

- `a>0`;
- `0<rho<5`;
- `2.01<gamma<beta`;
- `rho<gamma`;
- `a<(1-epsilon_b)/200`;
- `rho<gamma-200a`.

Local scales:

- `H_R=floor(exp(R^rho))`;
- `Omega=R^2`;
- `epsilon_K=R^-a`.

Local range:

- `1<=h<=H_R`;
- `exp(R^(1-epsilon_b))<=M<=exp(R)`;
- `log Z>=R^gamma-R`.

Direct Section 10 optimized family for `0<eta<1`:

- `beta=5`;
- `rho=5 eta`;
- `gamma=(5/2)(1+eta)`;
- `a=(1-eta)/1000`;
- source identity `gamma-200a-rho=(23/10)(1-eta)>0`.

At `eta=1/2`:

- beta `5`;
- rho `5/2`;
- gamma `15/4`;
- a `1/2000`;
- `200a=1/10`;
- kappa `gamma-200a=73/20`;
- `gamma-200a-rho=23/20`.

Exact ratio ledger:

- rho/beta = 1/2;
- gamma/beta = 3/4;
- kappa/beta = 73/100;
- (kappa-rho)/beta = 23/100;
- gamma/rho = 3/2.

No arithmetic error found.

Precision note: Section 10 chooses a sufficiently small fixed `epsilon_b` after fixing eta/a. It is not numerically specified universally. This does not affect the N-to-R bridge; it only means “explicit” should refer to the synchronization exponents, not every auxiliary block constant.

## 5. Exact R_N convention

Set

`R_N=(log N)^(1/5)`, `x=N`.

Because beta=5,

`R_N^beta=log N=log x`

exactly.

Derived source powers:

- `R_N^rho=(log N)^(1/2)`;
- `R_N^gamma=(log N)^(3/4)`;
- `R_N^kappa=(log N)^(73/100)`.

This convention is chosen before q0 or any physical H4 row, so no circular exceptional-conductor dependence enters.

## 6. KMT range replay inside Guo

Copied/read task-owned primary KMT source:

- `outputs/G699/sources/kmt_mainthms.tex`, SHA-256 `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`;
- `outputs/G699/sources/kmt_linnik.tex`, SHA-256 `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`.

Guo's specialized KMT range is

`X>=L>=10Q>=10`,

`(log(L/Q))^(-1/200)<=epsilon<=1`,

`Q<=X^(epsilon^200)`,

plus `(L/Q)^(epsilon^2)` typicality.

For rational major arcs, after exact gcd reduction:

`Q_d=Q/d`, `X_d=Z/d`, `L_d=hM/d`, `L_d/Q_d=M/q`.

For every partial interval `U>=M/Omega^4`, Guo proves:

`log(U/q)>=R^(1-epsilon_b)-O(logR)`.

This implies the epsilon lower range because `a<(1-epsilon_b)/200`.

The modulus ceiling is checked by

`log(X_d^(epsilon_K^200)) >= R^(gamma-200a+o(1))`.

Since gamma-200a=kappa>rho, this dominates `log(hq)<=R^rho+O(logR)`.

Typicality uses

`y_typ=(U/q)^(epsilon_K^2)`

and

`log y_typ >= R^(1-epsilon_b-2a+o(1))`.

The exponent is positive for the fixed small source epsilon_b. Hence `y_typ` is exponentially larger than `log(hq)`, and KMT's direct lemma (all q<=Q are y-typical once y>=1000 log Q) applies.

Also `Z>>hM`, since gamma>rho and gamma>1, so the basic KMT relation X_d>=L_d is not hidden.

Conclusion: full and partial KMT source ranges PASS.

## 7. Guo outer family and q0 ceiling

Direct Guo Section 9 outer family:

- `log x=R^beta`;
- `exp(R^gamma)<=N_src<=exp(R)x`;
- `d0<=exp(R)`;
- `Z=N_src/d0`;
- `0<=T<=exp(R)`;
- `d|hq`;
- `X'=(Z+hT)/d`.

Source band:

`exp(R^gamma-R^rho-O(R)) <= X' <= 2 exp(R)x`,

hence for large R

`1/2 R^gamma <= log X' <= 2 R^beta`.

Global exceptional conductor source lemma:

`q0 <= Q_R := exp(R^rho) R^2`.

Bad zero depth:

`theta > 1-C_G R^-(gamma-200a)`.

The source itself checks

`R^-(gamma-200a) log Q_R ->0`

and applies Landau–Page to show one source exceptional real direction.

No discrepancy found.

## 8. Physical H4 attachment

Read physical conductor ancestry, especially:

- `outputs/G676/RESULT.md`, SHA-256 `98775c672bf80c04a8bde8805c387c5357d3788cde61b69da88b71cc5b7fbb3b`;
- `outputs/G660/RESULT.md`, SHA-256 `d40a14fdc9e50ee7a18eaed5d1a9f85286b8dc67a0194860afc109f49fb0528d`;
- `outputs/G479/RESULT.md` for `C=N/(gFH)`.

Exact physical facts used:

`C=N/(gFH)`,

`q_orig=FHBu`,

`g<=Bu`,

`D_+<=g<=Bu<=q_orig<=Q_partial`.

The retained derivative cutoff has

`log Q_partial = O_A((loglog N)^4)`.

Thus

`gFH <= BuFH=q_orig<=Q_partial`

and

`N/Q_partial <= C <= N`.

For fixed A,

`log C=(1+o(1))log N`.

Important quantifier finding: Q_partial depends on the fixed requested logarithmic precision A. Therefore the safe notation is `Q_{partial,A}` and later `T_{N,A}`. G692 suppresses this dependency in its displayed notation; the mathematics remains valid after restoring it.

## 9. Literal heavy-C shift no-go replay

Assume a direct physical Guo call sets h=C.

Since C>=N/Q_partial and fixed-A log Q_partial=o(logN),

`log C=(1-o(1))logN`.

Guo shift admissibility `C<=exp(R^rho)` forces

`R^rho >= (1-o(1))logN`.

But the same Guo theorem architecture forces every KMT base in the outer family to have

`log X' >= (1/2)R^gamma`.

Hence

`log X' >> (logN)^(gamma/rho)`.

Here gamma/rho=3/2, so

`log X'/logN >> (logN)^(1/2) -> infinity`.

Thus X' exceeds N^B for every fixed B.

The physical H4 equation `Ek+Bun=C<=N` supplies polynomial-size physical Liouville/Mobius bases; Guo's theorem is for the actual Liouville sequence, not arbitrary zero-padded coefficients. Therefore there is no literal direct source attachment with h=C and an actual H4 base.

Precision repair: do not promote this as a universal theorem that no future indirect coordinate change could use Guo. It is a direct-interface no-go.

## 10. Exact auxiliary conductors

G660 proves on the coherent inherited real branch:

`cond(chi psi_d)=q0 d`,

`d|D_+`, `(d,q0)=1`,

where only dangerous odd primes enlarge the primitive conductor. Real directions correspond to quadratic local choices.

With

`q0<=Q_N=exp(R_N^rho)R_N^2`

and

`D_+<=Q_{partial,A}`,

all exact auxiliary real twist conductors satisfy

`q0d<=T_{N,A}:=Q_N Q_{partial,A}`.

For a more general source character f<=Q_N and mask conductor d<=Q_partial, conductor of the product is <=lcm(f,d)<=fd<=T_{N,A}. Thus the cutoff covers the whole restored real family.

## 11. Synchronization asymptotic

At the audited parameters:

`log Q_N=(logN)^(1/2)+(2/5)loglogN`.

For fixed A:

`log Q_{partial,A}=O_A((loglogN)^4)`.

Multiply by

`R_N^-kappa=(logN)^(-73/100)`.

Then

`R_N^-kappa log T_{N,A}`

is bounded by

`(logN)^(-23/100)`

plus smaller

`(logN)^(-73/100) loglogN`

and

`O_A((logN)^(-73/100)(loglogN)^4)`.

All tend to zero. Dominant exponent is -23/100 exactly.

## 12. Primary Landau–Page replay

Task-owned primary text:

`outputs/G699/sources/ford_maynard_tao_1511.04468.txt`

SHA-256:

`91cb1390b7c85026c973d27bf1ca890029e0c9d3b94ea05565f6295069398803`.

Ford–Maynard–Tao Lemma 2.1 states: for primitive conductor <=Q, a zero sigma+it either has

`1-sigma >> 1/log(Q(1+|t|))`

or t=0 and the character is the unique possible quadratic exceptional character for that Q.

Take Q=T_{N,A}. The Guo bad zero has

`1-beta < C_G R_N^-kappa`.

Because

`R_N^-kappa log T_{N,A}->0`,

for sufficiently large N the bad strip is strictly narrower than the fixed-constant ordinary Landau–Page zero-free alternative. Therefore all primitive real characters <=T_{N,A} have at most one direction with a zero in the Guo bad strip.

If original Guo chi exists and supports the source main, it has such a near-1 zero and occupies that slot. Distinct real auxiliary twists are then nonexceptional in the inherited strip.

If original Guo slot is empty, the enlarged cutoff may still expose one real exceptional direction. It must remain explicit. No statement about its main size is made.

## 13. Exact checker

Wrote:

- `outputs/G699/checker.py`, SHA-256 `61f1054168618fe724368f8e06a64d1510cf8193b44ae004028a4129e09676f9`;
- `outputs/G699/checker.txt`.

Exact rational checks:

- beta=5;
- rho=5/2;
- gamma=15/4;
- a=1/2000;
- kappa=73/20;
- gamma-200a-rho=23/20;
- rho/beta=1/2;
- gamma/beta=3/4;
- kappa/beta=73/100;
- (kappa-rho)/beta=23/100;
- gamma/rho=3/2.

It also checks a sample fixed epsilon_b=1/200 for consistency with the source inequalities; this sample is diagnostic only and does not replace Guo's existential block-parameter choice.

Output ends:

`ALL G699 EXACT/ASYMPTOTIC DIAGNOSTICS PASSED`.

Finite numerical diagnostics are not proof.

## 14. Final hostile verdict before freeze

Core G692/Route346 synchronization: PASS.

Precision repairs required for promotion:

1. use `Q_{partial,A}` and `T_{N,A}`, fixed A before N->infinity;
2. note epsilon_b remains a sufficiently small fixed source constant;
3. narrow “C cannot be a Guo shift” to a literal direct physical APF/KMT attachment no-go.

Strongest safe result:

For fixed A and sufficiently large N, at most one primitive real character of conductor <=T_{N,A} has a real zero in the inherited Guo/KMT depth `1-C_G R_N^-73/20`. Original Guo chi, if it exists and survives, occupies the unique slot. If it does not exist, at most one newly exposed restored real direction may occupy it and must be retained explicitly.

Not proved:

- exceptional main small;
- H4 closed;
- Goldbach.

No Lean/lake. No push.
