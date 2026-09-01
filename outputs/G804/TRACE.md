# G804 TRACE — end-to-end hostile reproduction of claimed `(1+1.768)`

Date: 2026-09-01  
Durable logical session: `s_1e04eb397c28f1c4fb5ebe96`  
Owned write scope: `outputs/G804/` only.  
Final mathematical classification: **NOT PROMOTED / REPAIR GATE; Goldbach OPEN.**

## 1. Protocol intake

1. Read `00_RESEARCH_PROTOCOL.md` and `tasks/G804.md` before final integration.
2. Kept one adversarial sufficiently large fixed even `N` throughout. No average-over-target result was substituted for a fixed-target theorem.
3. G804 was allowed to read G796–G803 as frozen/provisional evidence. Their freeze/hash status was checked explicitly before finalizing the promotion decision.
4. Positive external inputs were traced to primary sources already independently audited in the sibling tasks: Runbo Li's published fixed-target `D_{1,2}` lower bound and Lichtman's primary Proposition 3.2/5.2 interfaces.
5. No Lean/lake. No push. No destructive workspace operation.
6. G804 wrote only under `outputs/G804`.

## 2. Dependency freeze/status check

A direct filesystem/hash audit of `outputs/G796` through `outputs/G803` returned:

- G796: RESULT, TRACE, RESULT.sha256 present; stored SHA matches `33b96003b023326fba3c3c0e47064c0f1fa5bd44cb62923cc0ca9605e77d6200`.
- G797: RESULT, TRACE, RESULT.sha256 present; stored SHA matches `b2bd37cf77b1855996f64328327e76a855b60fe47346530608209ee567b5b250`.
- G798: RESULT present with verdict `REPAIR`; at the check time TRACE and RESULT.sha256 were absent, so it remained provisional/unfrozen evidence.
- G799: RESULT, TRACE, RESULT.sha256 present; stored SHA matches `008309f922ac73f2e2647e9f5f3be5e824c7e72f182e231238e28ec71a458b03`.
- G800: RESULT, TRACE, RESULT.sha256 present; stored SHA matches `3b6bccab19a9b760ac8be755f33f4c6b63b65a90f7cbef859dd0751da2d81ac5`.
- G801: RESULT, TRACE, RESULT.sha256 present; stored SHA matches `38352019420c6c5837286a8692ed228de181c33de5bbaf64e1865f80e622b289`.
- G802: RESULT, TRACE, RESULT.sha256 present; stored SHA matches `e6535774dd57ab973894e5416cbdd3306cd30704e1e1c1e45c8aafb47220d7c1`.
- G803: RESULT, TRACE, RESULT.sha256 present; stored SHA matches `1888019c85b1d582687239af7a9aaf6effe1367ab404ffbdcf9739a5d76511f8`.

This check is itself decisive for the G804 promotion rule: not every dependency is a PASS, and G798 was not yet frozen. Therefore G804 cannot promote the claimed theorem even if all local repairs appear plausible.

## 3. Mathematical reconstruction trail

### A. Physical implication

Reconstructed the one-count bridge with canonical semiprime ordering `r<=q`:

`B_a(N) < D^*_{1,2}(N)` implies at least one representation in the repaired Chen count is not an `a`-bad semiprime. Prime complements are automatically good; a semiprime complement has a unique nondecreasing prime factorization. No factor two is present.

Carried the isolated `Omega(1)=0` endpoint by defining `D^*_{1,2}` with `N-p>=2`, so `D^*_{1,2}>=D_{1,2}-1`.

Imported G801's terminal-sieve repair: because `P_N(z)` omits primes dividing `N`, composite terminal survivors must be excised when `r|N` or `q|N`. Their total is `o(N/log^2 N)`.

### B. Published lower bound

Used Runbo Li's published fixed-target theorem

`D_{1,2}(N) >= (1233/625) C(N) N/log^2 N`,

for every sufficiently large even `N`.

G802 independently checked that the Bado bad-count coefficient and Li's lower bound use the same `C(N)` convention and the same unweighted physical count normalization.

### C. Baseline upper coefficient

Independently accepted the frozen strict-blind G796 derivation and rechecked the algebraic primitive:

`K0(a)=4 ∫_{tau(a)}^{1/2} d rho/[rho(1-rho)^2]`

with `tau(a)=(a-1)/a`, giving

`K0(a)=4(2-a-log(a-1))`.

At `a=221/125`, `tau=96/221`.

### D. Exact numerical correction

Used the exact rational certificates from G803 and independently recomputed their combination:

- `E1 > 4/615`;
- `E2 > 1152/150775`;
- `log(125/96)<33/125`;
- hence baseline `<248/125`;
- therefore
  `K(221/125) < 248/125 - 4/615 - 1152/150775`
  `=182658044/92726625`.

Exact comparison with Li:

`1233/625 - 182658044/92726625`
`=1365209/463633125 > 0`.

Diagnostic decimal only:

`1365209/463633125 ~= 0.00294458900019`.

No floating-point quadrature is load-bearing.

### E. Fixed-target distribution interfaces

Rechecked the sibling primary-source conclusions:

- Lichtman Proposition 5.2 is uniform for `0<|a|<x^(1+epsilon)`, so the growing Goldbach residue `a=N` is legal because after the small-product deletion `x>=N/(log N)^K` and hence `N<x^(1+epsilon)` for sufficiently large `N`.
- Lichtman Proposition 3.2 is uniform over nonzero residues.

No target average is used.

### F. Anatomy exponent algebra

The Type-II substitution into Lichtman Proposition 5.2 gives the three principal restrictions

`vartheta < (1+s)/2`,
`vartheta < (32-34s)/39`,
`vartheta < 57/64 - 3s/2`,

hence

`vartheta(s)=min((1+s)/2,(32-34s)/39,57/64-3s/2)`.

The complementary two-large branch has raw power reserve

`2/3 - 153/256 = 53/768`.

For the advertised rational exponent,

`tau(221/125)-21/50 = 159/11050 > 0`.

Thus no principal exponent or fixed-target endpoint failure was found at `1.768`.

## 4. Hostile repair ledger

The following defects were treated as blocking for promotion unless explicitly repaired and re-audited.

### R1 — lower Type-II factor scale

Bado's written range permits `epsilon<=nu<2epsilon` while setting `D1=x^(nu-2epsilon)<1`. G800/G799 classify this as a literal theorem-interface defect. A nested hierarchy such as `eta_HB>=4 epsilon_L`, or an explicit small-`nu` branch, appears to repair it without closing the complementary exponent gap. The repaired proof object has not yet received an independent end-to-end audit.

### R2 — two Heath-Brown logarithms

Two separate `k=3` Heath-Brown decompositions generically create two logarithmic factors. Bado accounts for at most one. Lichtman Proposition 3.2 explicitly gives a one-log extension; Proposition 5.2 is stated for 1-bounded coefficients. A two-log partial-summation/normalization lemma is plausible but not yet a frozen proved dependency.

### R3 — long coefficient truncation

The manuscript cites Lichtman Lemma 4.3 for deleting large values of a divisor-bounded long coefficient. Direct source inspection shows that Lemma 4.3 only preserves Siegel-Walfisz after truncating the short sequence. The correct source chain uses Lichtman Lemma 4.1 / the divisor-tail argument in the proof of the Type-II proposition, followed by Lemma 4.3 for SW preservation. This is a source-supported local repair.

### R4 — coupled product inequalities

The separate parent-prime interval conditions surviving the double HB expansion require separation before the source theorem is applied. Lichtman Lemma 4.2 is the natural uniform tool and costs only polylogarithmic entropy, but the local instantiation must be written.

### R5 — moving-cutoff freezing

Bado's written upper-sieve justification for freezing the Buchstab cutoff is not source-complete. G798 supplied an elementary non-circular replacement:

`#A_{ell p} << N/(ell p)+1`.

Summed over a short relative packet of width `eta=(log N)^(-B)`, the total freezing error is

`<< eta N + eta Y^2`.

With `Y<=N^(19/96+o(1))`, the `Y^2` term is power-negligible; `B` gives arbitrary logarithmic saving.

The sign must remain explicit:

`-S(A_ell,ell)=-S(A_ell,Y)+E_freeze`, `E_freeze>=0`.

### R6 — modulus coprimality

Noncoprime discrepancy moduli may not be deleted merely because the congruence indicator vanishes. The legal repair is to carry from the physical sieve support `d|P_N(z)` and `ell not|N`, hence `(ell d,N)=1` before the analytic theorem is invoked.

### R7 — proper prime powers

Bado Appendix A's generic bounded-kernel argument drops the outer modulus sum. For the actual congruence discrepancy, repair it using

`sum_d |lambda_d| [1_{d|uv-N}+1/phi(d)] = N^{o(1)}`

per fixed `(u,v)`, from divisor support and reciprocal-phi summability. Then the number of proper prime powers gives a power-saving error on every compact prime-variable range.

### R8 — count endpoints/survivors

Carry the isolated `N-p=1` endpoint and remove terminal composite survivors with `r|N` or `q|N`. Both are negligible but needed for literal one-count correctness.

### R9 — correction rectangle boundary

The admissible correction region has strict `L>1/2` while the source writes closed rectangles beginning at `1/2`. Use half-open rectangles or an epsilon limiting argument; the integral and exact rational lower bounds are unchanged.

## 5. Sign firewall

The physical Buchstab chronology is

`terminal = initial - positive layers`.

Upper-sieve the initial term and lower-sieve each subtracted layer. The anatomy improvement increases a positive lower bound and therefore subtracts a positive correction from the bad upper coefficient.

Heath-Brown/Mobius signs are retained algebraically until a discrepancy error is placed inside an absolute norm. After that norm their signs are considered dead and are never reused as main-term information. No sign-resurrection cycle was found.

Runbo Li's switching signs remain internal to Li's published theorem and do not cross the theorem boundary into Bado's upper-count argument.

## 6. Conditional scalar endgame

If the repaired analytic transfer proves

`B_a(N) <= (U+o(1)) C(N)N/log^2 N`,

with

`U=182658044/92726625`,

then

`D^*_{1,2}(N)-B_a(N)`
`>= (1365209/463633125 + o(1)) C(N)N/log^2 N - 1`.

The base Euler product in `C(N)` is positive and the finite factors for primes dividing `N` are >=1, so the fixed positive coefficient dominates the `O(1)` and `o(main)` errors for sufficiently large `N`. The desired `(1+1.768)` representation then follows.

This verifies the logic of the **conditional implication**, not the missing repaired analytic hypothesis.

## 7. Promotion decision

The task instruction says: `Do not promote unless every dependency passes.`

That condition fails. In particular:

- G798 was still provisional/unfrozen at the dependency check and says `REPAIR`;
- G799/G800 do not certify Proposition 4.5 as written;
- G801 is `REPAIR / BLOCKING AS WRITTEN`;
- G802 is `REPAIR`;
- the two-log and lower-Type-II repaired proof has not yet been presented as a single independently audited theorem.

Therefore the final G804 decision is

`NOT PROMOTED / REPAIR GATE`.

The failure is not the final constant: the exact coefficient slack is positive. The failure is the project proof gate for the still-unclosed source/legal analytic transfer.

## 8. Output/finalization operations

Created only:

- `outputs/G804/RESULT.md`
- `outputs/G804/TRACE.md`

Finalization results:

- secret scan over `outputs/G804/*.md`: zero findings;
- exact owned file set after hash creation: `RESULT.md`, `RESULT.sha256`, `TRACE.md`;
- frozen `RESULT.md` SHA-256: `59bfff1075c1686ff2ffa1ea9428495abe86aa7fe8f1d47cdd7428d43e90b446`;
- `RESULT.sha256` written in sha256sum-style format and matched the frozen RESULT bytes;
- `RESULT.md` set read-only; post-freeze write-access check returned false;
- `git status --short -- outputs/G804` showed only the new task-owned `outputs/G804/` tree;
- `git diff --check -- outputs/G804` returned success with no whitespace errors;
- no file outside `outputs/G804` was intentionally written by G804;
- durable plan/session completion is executed after this TRACE update and final recheck.

**Goldbach remains OPEN.**
