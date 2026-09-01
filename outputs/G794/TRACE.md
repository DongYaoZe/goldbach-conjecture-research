# G794 TRACE — hostile audit of G790

Date: 2026-09-01

## T0 — assignment and scope

Durable child created under `goldbach-main-260828`:

- child: `goldbach-g794-260901`
- child key: `G794`
- objective: hostile audit of G790 coherent reciprocal-prime contraction and full M2 attachment
- bound logical session: `s_f1555e96ea774e9131ca3729`

Task SHA-256:

`b411ace73cdc2a10aecc74d314c07f6589736c2aedad8f947a29c603414156cf  tasks/G794.md`

Only child-result writes after assignment are under `outputs/G794`.

Fixed adversarial even `N`; no target averaging. No Lean/lake. No push.

## T1 — aligned live siblings

Read G789--G793 tasks/results before defining G794.

Key state:

- G789: corrected mask-aware active-subset deletion survives with rescaled cutoff `Gamma x <= J L^-B`; hard collar remains.
- G790: exact coherent Fourier/shell contraction + claimed local fixed-power prime reciprocal theorem; candidate breakthrough pending hostile global restoration.
- G791: exact cross-Omega factorization; hard divisor collar still open.
- G792/G793: I30 pair-trace/operator line remains open.

G790 is the unique immediate claim requiring hostile promotion audit.

## T2 — direct reconstruction of G790 kernel

Started from frozen G742 pre-h-Poisson packet, not from G790 formula.

For fixed legal `(r,s,h,p2)`, expanding `p1` gives the kernel

`K_r(u)=mu(r)/phi(r) sum_chi^* tau_r(chi) chi(u)`.

Opened the Gauss sum and used the squarefree primitive projector

`sum_chi^* chi(z) = product_{p|r} ((p-1)1_{z=1 mod p}-1)`.

Prime-local calculation gives

`-( e_p(inv(r/p)*inv(u)) + 1/(p-1) )`.

CRT subset expansion yields exactly

`K_r(u)=mu(r) sum_{d|r} phi(r/d)^(-1) e_d(inv(r/d)*inv(u))`.

No positive norm used.

## T3 — hostile checker false alarm and correction

The first independent checker run FAILED:

`AssertionError: (247, 1.5764340471034244)`.

This was investigated before drawing any conclusion.

Cause: the checker implementation mistakenly set the prime-local sum over nonprincipal characters at `z=1` to `p-1`; the correct value is `p-2` because there are exactly `p-2` nonprincipal characters mod a prime. The algebraic projector expression itself is `(p-1)1_{z=1}-1`.

The checker was corrected from

`(p-1) if z%p==1 else -1`

to

`(p-2) if z%p==1 else -1`.

After correction:

`PASS independent coherent kernel identity cases=247 maxerr=1.460e-15`.

This was a checker bug, not a G790 mathematical defect.

## T4 — primary-source audit

Independently inspected the official MathNet record and full-text PDF for:

M. A. Korolev and M. E. Changa, “New Estimate for Kloosterman Sums with Primes”, Mat. Zametki 108:1 (2020), 94--101; Mathematical Notes 108:1 (2020), 87--93.

Official PDF Theorem 1 states:

- arbitrary integer modulus `q`;
- `(a,q)=1`;
- fixed `0<delta<1/100`, `0<epsilon<=1/6`;
- `q^(1/2+epsilon) <= X <= q^(3/2)`;
- `T_q(X) << X q^delta Delta` with the five explicit printed branches.

The paper explicitly says arbitrary, not merely prime, modulus.

G790's specialization `epsilon=1/30`, `delta=alpha_K/60` was rechecked. The weakest branch at `theta=17/30` gives exactly `alpha_K/20`.

No withdrawal/erratum was found on the official record during this audit.

## T5 — divisor range audit

M2:

`P=Q^beta`, `4/7<beta<7/12`, `r=Q^(1-o(1))`.

Set `D0=P^(3/4)`.

Large divisor legality:

- `4/7-17/30=1/210>0`, so `P>=d^(17/30)` for `d<=r` on large Q;
- `d>=P^(3/4)` gives `d^(3/2)>=P^(9/8)>>P`, so fixed-width dyadic prefixes satisfy the theorem upper limit.

Small divisor mass:

`sum_{d|r,d<D0} 1/phi(r/d) << (D0/r)Q^o(1) <= Q^(-9/16+o(1))`.

Local split passes.

## T6 — legal smooth-prime coefficient audit

Read frozen G418 and hostile G491.

G418 certifies every legal transformed Route125 M2 localizer as a `L^C`-controlled tensor superposition of one-variable weights in `q,h,p1,p2`, with arbitrary-power small truncation tail. Thus fixed `(r,s,h,p2)` leaves a genuine smooth one-variable `p1` coefficient.

G491 certifies:

- near-primitive lift compression `s<=L^B`;
- exact lift coefficient `chi*(s)/phi(s)`;
- prime boxes are independent of the small lift on the audited range;
- Route125 normalization is `H^-1`;
- nonprimitive numerator layers are separately power-small in the relevant pre-Poisson reduction.

Therefore G790's local Abel/partial-summation transfer is legal.

## T7 — G718/G789 compatibility

G718's correction is to mask-aware h-Poisson:

- retained `(h,s)=1`;
- period `ds`;
- Ramanujan lift state;
- correct no-lift common frequency.

G790 freezes legal `h` and sums characters before h-Poisson. Therefore G718 does not refute the local G790 kernel.

G571/G789 `(t,c,A,v,g,w,D)` states are post-Poisson/common-frequency coordinates. They are not an additional multiplicity to be multiplied onto the pre-Poisson G742 packet. Treating them as an independent restoration would double-count parameterizations.

Compatibility passes locally.

## T8 — decisive global restoration audit

Returned to frozen G418 physical block:

`B = H^-1 sum_{q~Q} mu(q) sum_{h~H} sum_{p1,p2~P} W e_q(Nh inv(p1p2))`.

G790 fixes `(r,s,h,p2)` and proves only a `p1` bound

`F_{r,s,h,p2} << P Q^-c0 L^O(1)`,

`c0=alpha_K/1000`.

Restore `s,r,h,p2` positively.

The lift/conductor count is harmless:

`sum_{s<=L^B} phi(s)^(-1) * (Q/s) << Q sum_s 1/(s phi(s)) << Q`.

But literal `h` restoration costs `H`.

Thus

`B_G790_pos << H^-1 * Q * H * P^2 * Q^-c0 * L^O(1)`

`= Q^2 H Q^-c0 L^O(1)`

using `P^2=QH`.

Frozen G418 critical joint moment gives after `H^-1` only

`B_critical << Q^2 N^o(1)`.

Ratio:

`H Q^-c0 = Q^(2 beta - 1 - c0)`.

Since `2 beta-1 > 1/7`, the pointwise restoration is worse by a fixed positive power.

Numerics:

- `c0 = 0.000034648...`;
- lower-edge H exponent `1/7 = 0.142857143...`;
- deficit with c0 `>0.14282`;
- even stronger G790 displayed large-divisor exponent `3 alpha_K/140 = 0.000742465...` leaves deficit `0.142114678...`.

This is not a polylogarithmic issue.

Cauchy based only on the same pointwise bound cannot repair it: without a new L2/arithmetic estimate for the family `F_{r,s,h,p2}`, the square-root count in the coefficient norm is exactly paired by the square-root count in the pointwise majorant family.

## T9 — repaired mathematical classification

PASS:

- exact coherent kernel;
- divisor l1 mass;
- Korolev--Changa source interface;
- M2 large/small divisor local split;
- smooth physical `p1` attachment;
- fixed `(r,s,h,p2)` G790 theorem.

REPAIR / no promotion:

- the whole G742 near-primitive packet is not shown power-saving;
- “fixed power absorbs all restoration” is false because `H` is a fixed positive power;
- G790 does not delete the live M2 wall.

New successor target:

Keep `h` coherent in

`sum_{h,p1,p2} a_h b1(p1)b2(p2) e_d(C h inv(p1p2))`

before positivity. Either prove a genuinely joint trilinear reciprocal/Kloosterman theorem or perform exact mask-aware h-Poisson, which reconnects to the corrected G718/G789/G791 hard collar.

M2 OPEN. Goldbach OPEN.

## T10 — diagnostic checker

Current `python outputs/G794/CHECKER.py` output:

```text
PASS independent coherent kernel identity cases=247 maxerr=1.460e-15
PASS exact divisor coefficient l1 mass r/phi(r)
PASS KC uniform exponent: min=0.001732417296, kappa=0.001732417296, beta-gap=1/210
PASS split margins: large-Q-saving=0.000742465 > claimed=0.000034648; small exponent=-9/16
PASS restoration diagnosis: H exponent >= 0.142857143; claimed c0=0.000034648; stronger G790 margin=0.000742465
PASS positive restoration remains power-large by >= Q^(0.142114678+o(1)) before logs
ALL_G794_DIAGNOSTICS_PASSED
```

Finite checks are diagnostic only.

## T11 — provenance hashes before freeze

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
b411ace73cdc2a10aecc74d314c07f6589736c2aedad8f947a29c603414156cf  tasks/G794.md
7005a9ef592fdc99ce9fdf66388498f87f67a97e8681432fa82e60ab6b1f6b07  outputs/G418/RESULT.md
9cbec6c9b849400b344666cbee62516d2bc7d70f36d5f816c28bc869e61a8a8e  outputs/G491/RESULT.md
b559886fcb9b9b5b479f0961633e08ca2e9b5ab56bdc440225fb666b1ad69624  outputs/G571/RESULT.md
db61c69482a754fbf5b57434be75a56b50973a11f6d571d60d8ab848e7ef20d3  outputs/G679/RESULT.md
56c500ef238421da614bbec9b87ca2ec7d64a234fab2dffc4d6e2f09a53df485  outputs/G718/RESULT.md
3ff988ffa98bf1aad33df3ae9681fd67f508c527c6bfdc4e32dcaac5d4b3461e  outputs/G742/RESULT.md
989979bd465d70243257d2192cb3ddeff76c00affc8aaf83bb5ec9eef071154c  outputs/G789/RESULT.md
4ee11afaf8e32be75be4e90ef379b7c6d5e5e794e209e9534aae6189651ca252  outputs/G790/RESULT.md
15ff2f3d8d5e5dd19f047e2f95393fa934f5c13abb15d8484ad2402f261f92ce  outputs/G790/SOURCE_AUDIT.md
f122fe5ec4fa21cbfa57915a46a20974c6ef50e68126e166c63e656264c3e453  outputs/G791/RESULT.md
```

Final RESULT hash/freeze/scope/secret/durable-completion evidence is appended below.

## T12 — frozen RESULT and pre-completion validation

Final frozen RESULT SHA-256:

`b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45`

`RESULT.sha256` contains the same digest and `RESULT.md` is read-only.

Pre-completion validation:

- `python outputs/G794/CHECKER.py`: PASS;
- UTF-8 text hygiene: PASS for RESULT/TRACE/CHECKER;
- scoped `git diff --check -- outputs/G794 tasks/G794.md`: clean;
- child result writes are under `outputs/G794`; parent task definition is `tasks/G794.md` and predates child assignment;
- secret scan on `outputs/G794/**`: no findings;
- no Lean/lake; no push/reset/rebase/clean.

The frozen RESULT is not modified after this point.

## T13 — durable completion

`lws child-complete` succeeded for `goldbach-g794-260901`:

- durable task status: `completed`;
- completion ref: `sha256:b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45`;
- generation: `0`;
- protocol revision: `1`;
- legacy task state: `COMPLETED`.

The frozen RESULT hash remained unchanged through completion.
