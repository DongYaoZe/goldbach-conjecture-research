# G524 TRACE — blind hostile duplicate of the G510 MPSSh tensor polygon

Date: 2026-08-31  
Durable child: `goldbach-g524-260831`  
Logical session: `s_40bfc32f5bea902ac86d3f9a`  
Run: `r_f19b9593d71d81f4e4000ecc`

## 0. Protocol and binding

Task packet: `tasks/G524.md`.

The packet required a blind independent duplicate of G510's explicit Macourt–Petridis–Shkredov–Shparlinski tensor polygon, with the following hard fence:

- do not read G510 RESULT/TRACE;
- do not read Route222/227 or any G510-derived synthesis;
- first reconstruct from certified G489/G505 geometry and primary sources;
- freeze `PROVISIONAL.md` read-only before unblinding;
- only write under `outputs/G524`;
- preserve TRACE + RESULT;
- no Lean/lake;
- no push;
- freeze final RESULT read-only, write `RESULT.sha256`, scope-validate, durable-complete.

A new Local Shell logical session was started in Goal mode and the exact durable child id was recovered from the per-user LWS registry rather than guessed:

`goldbach-g524-260831`.

It was bound successfully to

`s_40bfc32f5bea902ac86d3f9a`.

The first guess `goldbach-g524-260830` was rejected by LWS as unknown and caused no state mutation.

## 1. Blind input ledger

Before the provisional freeze, the following mathematical sources were read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G524.md` (UTF-8 BOM text; the connector initially classified it as binary because of embedded encoding artifacts, so it was decoded explicitly as UTF-8-sig);
- `outputs/G489/RESULT.md` and `TRACE.md`;
- `outputs/G505/RESULT.md` and `TRACE.md`;
- `synthesis/PARENT_ROUTE_200_certified_post_9_16_TypeIII_geometry.md`;
- MPSSh 2020 primary TeX at `outputs/G525/sources/mpssh_2003.03493.tex`.

No G525 RESULT/TRACE was read; only the primary-source TeX file stored under its source directory was used.

Pre/post source hashes used in the audit:

- G524 task: `99eea1ada31eea92815a5a56905e936ff3d717b2d42404ce4279ebb19e12131b`;
- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- G489 RESULT: `2c8b9b153b5de72f4830d9e46f392fb26f821a7162ce1ff6b124890a0490ac84`;
- G505 RESULT: `9f379d19e0550367aa96a75695b086fe06314342235568ab936f02e629d6c55f`;
- MPSSh TeX: `f8538608572f63747b9a7216638d491f65ab8728119381abf9bdc70a2ff58fa0`.

## 2. Blind reconstruction of the theorem map

Certified geometry:

`q=p*r~N^(1/2)` with

`p=N^(1/2-rho+o(1))` prime,

`r=N^(rho+o(1))`,

`9/16<beta<7/12`,

`0<=rho<=2 beta-1`,

and balanced Type-III factors

`d,l,k~T=N^(beta/3)`.

The full G489 split writes

`d=a1+r m1`, `l=a2+r m2`, `k=a3+r m3`.

On a fixed reduced residue triple, the residual CRT phase is constant and the prime phase becomes

`e_p(A * y1^(-1) y2^(-1) y3^(-1))`

with each `yi` ranging over a translated interval of length

`K=T/r=N^(beta/3-rho)`.

MPSSh Theorem 6.1 was inspected directly in the primary TeX. Its first part gives

`S <=~ p^(1/4) X^(3/4) Y^(21/26) Z^(1/2) E^x(Z)^(1/8)`

for arbitrary bounded unary weights and `Y<=sqrt(p)`.

The coefficient mapping was checked:

- residue-restricted `mu(d)` is unary/bounded;
- normalized `Lambda(l)/log(2T)` is unary/bounded;
- the third Type-III coefficient and smooth masks are unary after normalization;
- the fixed numerator A can be absorbed by multiplying one theorem set by a unit;
- the energy-bearing set can remain an unscaled inverse translated interval.

The condition `K<sqrt(p)` is automatic with fixed margin in the whole inherited beta/rho strip.

## 3. Blind provisional error

Before reading G510, I used the generic multiplicative-energy estimate printed later in the MPSSh paper for sets

`{z^(-1)+a : z in I}`:

`E^x <= K^(7/2) p^(-1/2+o(1)) + K^(2+o(1))`.

This led to two MPSSh branches. After adding the certified Route200 deficit `Delta200=(16 beta-9)/24`, the two exponents were computed exactly as

`EA=(622 beta+396 rho-351)/1248`,

`EB=(68 beta+69 rho-39)/156`.

Their difference is

`EA-EB=(2 beta-1-4 rho)/32`.

Using that weaker input, the first branch dominates at the task witness and gives a positive exponent. The blind provisional therefore concluded that `68 beta+69 rho<39` was only a subbranch and rejected `(113/200,1/200)`.

That derivation was frozen as `outputs/G524/PROVISIONAL.md`, marked read-only, with SHA-256

`4a4929c166b0a7dcec5b07e543241e9ca77408532e451f5d751f36f2db60a10f`.

This freeze occurred before any G510-derived artifact was opened.

## 4. Unblind comparison and source-level repair

Only after the provisional was read-only did I open:

- `outputs/G510/RESULT.md`;
- `outputs/G510/TRACE.md`;
- both Route222 maintained/closeout files relevant to G510;
- `PARENT_ROUTE_227_reopened_wave19_live_frontier.md`.

Hashes:

- G510 RESULT: `8f27a8bcb39c52ff52cb5dd37c17f81bf1458ab5bb07a29959fbcd2172cfbc97`;
- Route222 reopened U1: `a73bd819a48116b7db93e5639847e5b4839bd774ae1be0236fa9d2add8c52b00`;
- Route227: `b8145e8af40285a6627656046e1f2051adc7ccb47b14036446a227ead4c43500`.

G510 used a stronger special energy fact:

`E^x(I^(-1))=E^x(I) <= K^(2+o(1))`

when `I` is an interval and `K^2<p`.

I did not accept this from G510 alone. I independently located and read Bourgain–Garaev's primary/local text `outputs/G423/sources/bourgain_garaev2012.txt`, SHA-256

`5302551191855eea7593fb82c912f8e7292ad464d388e4dc49a61c6716959ed3`.

Its Lemma 12 explicitly states that if `I1,I2` are intervals in `F_p^*` with `|I1||I2|<p`, then the number of solutions to

`xy=zt`, `(x,z) in I1^2`, `(y,t) in I2^2`,

is at most `(|I1||I2|)^(1+o(1))`.

Taking `I1=I2=I` gives `E^x(I)<=K^(2+o(1))` whenever `K^2<p`.

The inversion identity is elementary and exact:

`x1^(-1)x2^(-1)=x3^(-1)x4^(-1)` iff `x1 x2=x3 x4`.

Therefore `E^x(I^(-1))=E^x(I)`.

This directly refutes the blind provisional's choice of the weaker generic `I^(-1)+a` bound. In the G489 geometry the translation is inside the interval before inversion; there is no external `+a` after inversion.

The condition

`K^2<p`

is equivalent to

`2 beta/3-rho<1/2`,

and has a fixed power margin throughout `beta<7/12,rho>=0`; at the worst point `beta=7/12,rho=0`, the margin is `1/9` in the doubled exponent inequality.

## 5. Correct MPSSh exponent

With `X=Y=Z=K` and `E^x(Z)<=K^(2+o(1))`, MPSSh gives

`S <= p^(1/4+o(1)) K^(30/13)`.

Relative to the block volume `K^3`, the factor is

`p^(1/4) K^(-9/13) N^o(1)`.

Thus the prime-field N-saving is

`g2020 = (9/13)(beta/3-rho) - (1/4)(1/2-rho)`

`       = 3 beta/13 -1/8 -23 rho/52`.

## 6. Residue restoration

There are at most `r^3` full-split residue triples. Each quotient interval has length `K+O(1)` and `K` is a fixed positive power. Summing the theorem bound gives

`r^3 p^(1/4) K^(30/13)`

`=T^3 p^(1/4) K^(-9/13)`

up to constant/subpower factors.

Thus there is no additional positive residual factor beyond `K=T/r`. This reproduces the certified G489/G505 tensor restoration mechanism.

## 7. Route200 restoration and exact polygon

The certified direct Route200 deficit is

`Delta200=(16 beta-9)/24`.

The tensor component is deleted if

`g2020>Delta200`

with a strict fixed margin.

Exact arithmetic gives

`g2020-Delta200`

`=1/4 -17 beta/39 -23 rho/52`

`=(39-68 beta-69 rho)/156`.

Hence the exact strict polygon is

`68 beta+69 rho<39`

inside the inherited structural strip.

This is exactly G510's condition.

## 8. Witness exact audit

For

`beta=113/200`, `rho=1/200`:

- `beta>9/16`;
- `rho<2 beta-1=13/100`;
- `K=N^(11/60)`;
- `p=N^(99/200)`;
- `K^2<p`;
- `68 beta+69 rho=7753/200<39`;
- `g2020=33/10400`;
- `Delta200=1/600`;
- surplus `g2020-Delta200=47/31200`.

The exact checker `outputs/G524/check_g524.py` verifies these identities with `fractions.Fraction` and prints

`G524 EXACT CHECKS PASS`.

The checker SHA-256 is

`38e2893aa74dbc521b2d45ef68a484b41bed4a2e1b13b9182e9ef3dc8b046b9d`.

## 9. Scope / exceptional audit

Inherited G489/G505 guardrails were rechecked rather than widened:

- fixed adversarial target N throughout;
- nonzero material frequencies only;
- h=0/principal packet untouched;
- if p divides the material numerator Nh, then because |h|<p with fixed margin, only the O(1) giant prime factors p|N are exceptional; inherited absolute restoration makes them power-negligible;
- inverse supports use unit residue classes only;
- the physical Mobius/residual sign is preserved and no cancellation credit is taken from it;
- Lambda prime powers remain inside a normalized unary coefficient;
- the result is a direct balanced Type-III component theorem, not the complete grouped Vaughan-B or whole U1 statement;
- factorization transition/equality collars are untouched;
- Goldbach remains open.

## 10. Final comparison verdict

G510 claims checked after unblinding:

- MPSSh unary-weight theorem interface: PASS;
- three inverse translated interval map: PASS;
- energy invariance under inversion: PASS;
- `K^2<p` interval-energy input: PASS from primary BG Lemma 12;
- block exponent `p^(1/4)K^(30/13)`: PASS;
- no positive residual restoration: PASS;
- exact polygon `68 beta+69 rho<39`: PASS;
- witness `(113/200,1/200)`: PASS;
- surplus `47/31200`: PASS;
- component-vs-whole caveat: PASS.

The blind provisional's FAIL verdict is withdrawn and preserved only as an audit artifact showing the weaker-energy false lead.

Route222/227 explicitly marked G510 as candidate pending an independent hostile/source duplicate. G524 supplies that duplicate for the balanced Type-III component theorem.

## 11. Writes and tool constraints

All G524 writes are under `outputs/G524`:

- `PROVISIONAL.md` — frozen blind audit;
- `check_g524.py` — exact rational checker;
- `RESULT.md`;
- `TRACE.md`;
- `RESULT.sha256` to be created at final freeze.

No Lean/lake command was run. No push was performed. No destructive Git operation was used.

Final scope/hash/read-only/durable-complete validation is recorded below after RESULT freeze.

## 12. Final validation and durable completion

- `python outputs/G524/check_g524.py`: **PASS**, output begins `G524 EXACT CHECKS PASS`.
- `git diff --check -- outputs/G524`: **PASS**.
- `secret_scan` on `outputs/G524/*`: **no findings**.
- Blind `PROVISIONAL.md` remained read-only after its pre-unblind freeze.
- Final `RESULT.md` was frozen read-only.
- Frozen RESULT SHA-256: `cf2fe0eaccfdd9f4330ebf7cc633eae04ce3d70713fa4488a45caf4552bdea34`.
- `RESULT.sha256` contains that exact digest.
- `child-complete goldbach-g524-260831` succeeded:
  - `durable_task_status=completed`;
  - `legacy_task_state=COMPLETED`;
  - `generation=0`;
  - `protocol_revision=1`;
  - `completion_ref=sha256:cf2fe0eaccfdd9f4330ebf7cc633eae04ce3d70713fa4488a45caf4552bdea34`.
- Scope validation: all files created by G524 are confined to `outputs/G524`; no pre-existing project artifact was reset, cleaned, pushed, or edited.

No Lean/lake was used. No push was performed.
