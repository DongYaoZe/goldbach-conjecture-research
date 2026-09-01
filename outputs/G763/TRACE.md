# G763 TRACE

Date: 2026-09-01
Task: Chen-style switching/double-sieve refinement of the Li–Liu `(1+1.9)` certificate.
Durable session: `s_49809b84ac3fa56b4790f091`

## 0. Protocol and scope

Read first:

- `tasks/G763.md`;
- `00_RESEARCH_PROTOCOL.md`;
- `CURRENT_FRONTIER.md`;
- frozen `outputs/G745/RESULT.md` for the already certified project-level interface to Li–Liu;
- neighboring task descriptions `G751` and `G764` to avoid duplicating their source-audit / support-bridge roles.

The task is not STRICT BLIND. G745 is frozen/hash-validated evidence. No unfinished sibling result was promoted to evidence.

Fixed adversarial even `N` is retained throughout. No target averaging is used positively. No Lean/lake. No push. Writes are confined to `outputs/G763`.

The target question was interpreted literally:

1. locate where the `r=1` and `r`-prime branches first become joined;
2. locate every place where switching contributes to the unconditional `(1+1.9)` proof;
3. test Wu double sieve and modern weighted switching for branch preservation;
4. quantify the numerical price of moving the `9/10` exponent;
5. distinguish a current-architecture no-go from a universal impossibility claim.

## 1. Primary source preservation

Copied the already frozen arXiv source bundle from G745 into the G763-owned source directory and unpacked it.

Li–Liu bundle:

- `sources/li_liu_2606.05224v2.tar.gz`
- SHA-256 `F183FD810DDDB5FD1AC94040B769F1D906AB16B78D7F16A68E28B7E3ACD03353`.

Primary TeX:

- `sources/1+1.9v2.tex`
- SHA-256 `819995667A2BD1246BF489B11F398B4694323EA6FDD400C83D51A497C0E33283`.

Also copied primary texts already preserved in frozen project evidence:

- Wu `sources/wu_0709.3764.{pdf,txt}`;
- Matomäki–Zuniga Alterman `sources/matomaki_zuniga_2405.19063.{pdf,txt}`.

Text hashes:

- Wu: `2E6BD146E686A5F263E5A8A024DC949B33C116036843814004290A802CD218EC`;
- MZA: `17A05CCB05624C8E81461C5A172CF12F3616C35C2C692EF7F54DD6C8A13CC407`.

## 2. Li–Liu theorem statement and 1.894 remark

Primary TeX around lines 250--285 defines Proposition `(1+a)`:

`N=p+rq`, `r<=q^(a-1)`, `r=1` or prime, `p,q` prime.

Theorem 1.1 states `(1+1.9)` and

`D_{1,1.9}(N)>0.0004 C(N) N/log^2 N`

for every sufficiently large even fixed `N`.

Immediately after this theorem the source states that `1.9` can be improved to `1.894` using more intricate parameters and Wu's double sieve.

A full-source search for `1.894`, `0.894`, and `894` found only that single remark. No separate parameter choice or numerical proof of `1.894` occurs in v2. Therefore:

- `(1+1.9)` is imported as the proved theorem of the source;
- `1.894` is recorded as an author-stated available refinement;
- G763 does not claim to have independently reproduced the `1.894` proof.

## 3. Exact place where the branches merge

Primary TeX lines about 850--905 contain Proposition `Goldbachbasic` and its proof.

For

`tau=(a-1)/a-eps`, `0<alpha<tau<1/2`, the source defines

`w(n)=1_{P^-(n)>=N^alpha}
      -1_{Omega(n)=2}1_{P^-(n)>=N^tau}
      +1_{Omega(n)>=3}1_{P^-(n)>=N^tau}
      -1_{Omega(n)>=3}1_{P^-(n)>=N^alpha}`.

The source then checks three least-prime cases. Repeating the case split independently gives:

- below `N^alpha`: all coefficients cancel to 0;
- between `N^alpha` and `N^tau`: weight 1 precisely for `Omega=2`;
- above `N^tau`: weight 1 precisely for `Omega=1`.

Thus, defining

`P_A = # {n in A: n prime}`

and

`E_{alpha,tau}=# {n=rq in A: r<=q primes, N^alpha<=r<N^tau}`,

one gets the exact identity

`sum_A w = P_A + E_{alpha,tau}`.

This is before switching. This was the first decisive finding.

The same source proof uses `n>eps N` to show that for the retained semiprime branch

`q>eps N^(1-tau)`.

With `rho=a-1` and `tau=rho/(1+rho)-eps`, this implies `r<=q^rho` for sufficiently large N under the source's epsilon condition.

For `rho=.9`, `tau=9/19-eps`.

Classification: the branch identity is a `proved_lemma`, derived directly from the primary-source case split.

## 4. Reopened weighted inequalities / Buchstab stages

Read primary TeX lines about 909--1237.

For `a>1.5`, Proposition `Goldbachbig` gives

`2D >= 2S1(kappa)-2S2(tau)-S3(kappa,sigma)-2S4(sigma)
      -S5(kappa,sigma)+S6(kappa,sigma)+O(N^(1-kappa))`.

The proof repeatedly uses Buchstab identities to compare two sieve cutoffs. The positive and negative `S_j` are nonnegative set counts carrying signs only from the outer weighted inequality.

The refined Proposition `Goldbachweight1` nests this process and creates the twelve final terms.

For the unconditional theorem the source chooses

`alpha=4/53`, `beta=4/33`, `gamma=3/11`, `tau=9/19-eps`.

The final combinatorial inequality is

`4D >= 3G1+G2-4G3-G4-G5+G6+G7-2G8-G9-G10-G11-G12+O(N^49/53)`.

No operation at this stage changes the initial branch indicator found in Section 3. These identities reorganize the cost of proving a positive lower bound for the starting positive observable.

## 5. Source constants

Read Sections 5.1--5.5 of Li–Liu.

Recorded source constants:

- `g1 >= 14.87710`;
- `g2 >= 9.11587`;
- `g3 <= 0.84289`;
- `g4 <= 23.60636`;
- `g5 <= 19.51976`;
- `g6 >= 1.63357`;
- `g7 >= 3.79029`;
- `g8 <= 0.60962`;
- `g9 <= 5.27231`;
- `g10 <= 5.40996`;
- `g11 <= 0.10191`;
- `g12 <= 0.66821`.

Final source calculation:

`3*14.87710+9.11587-4*0.84289-23.60636-19.51976+1.63357+3.79029
 -2*0.60962-5.27231-5.40996-0.10191-0.66821 >= 0.00172`.

This is the certified rounded margin used in G763. I did not replace it by a more optimistic value obtained from unrounded/recomputed subconstants.

## 6. Exact `G3` dependence on the semiprime exponent

The source defines

`G3=sum_{N^tau<=p<=N^1/2} S(A_p;P(N),p)`

and obtains

`g3=8 int_tau^(1/2) du/[u(1-u)]`.

Let `rho=a-1` and ignore only the arbitrarily small epsilon in the exponent budget. Then

`tau=rho/(1+rho)`.

Compute:

`int du/[u(1-u)] = log(u/(1-u))`.

At the upper endpoint `1/2` the logarithm is zero. At `tau`,

`tau/(1-tau)=rho`.

Therefore

`g3(rho)=8 log(1/rho)`.

Since the final inequality has `-4G3`, moving from `.9` to `rho<.9` costs exactly

`32 log(.9/rho)`

in the normalized `4D` constant if all other changes are summarized separately.

This yields the general budget

`K(rho,J)=.00172+J-32 log(.9/rho)`,

where J is the net normalized improvement in all non-G3 rows.

Classification: algebraic consequence of the source integral.

## 7. Reproducible exponent-budget diagnostic

Created `constant_budget.py`; ran it with system Python; preserved stdout in `constant_budget.txt`.

Hashes:

- script `EBA0F0B7F7CD9815B44356AC4BE023020F0DD7E204BF359F57346924426114E1`;
- output `C968CBC48148C2D2E645CB33609D82CF39DFC47559160E1ACBD916928AE8B540`.

Results using the certified source margin `.00172`:

### Frozen-other-terms threshold

Solve

`.00172-32 log(.9/rho)=0`.

Output:

`rho_threshold=0.899951626300054832...`

`a_threshold=1.899951626300054832...`

`tau_threshold=0.473670810268265017...`.

Thus the current reserve alone buys only

`.9-rho = 0.000048373699945...`.

### Author-stated target `a=1.894`

`rho=.894`.

`tau=.894/1.894=0.472016895459345300... = 447/947`.

`g3(.9)=0.8428841252626104...`.

`g3(.894)=0.8963960304689833...`.

Increment:

`0.05351190520637287...`.

Fourfold penalty:

`0.21404762082549149...`.

Subtract current source reserve:

required additional net gain

`>0.21232762082549149...`.

Ratio to current `.00172` margin:

`123.446291...`.

This is a useful quantitative certificate: the stated 1.894 improvement must be driven by a substantial reoptimization/double-sieve gain, not merely spending the existing reserve.

## 8. Where switching enters: G8 and G3 family

Read Li–Liu Section 5.4 and the later methodological discussion.

For `G8`, source proves it counts quadruples

`N-p=p1 p2 p3`

with the displayed prime-size restrictions. It then defines a product variable `m=p1p2`, forms a switched set `B={N-mp}`, and upper-sieves `B`.

This is a one-sided upper bound for a bad higher-almost-prime contribution.

In the methodological discussion, Li–Liu consider a generic

`G=sum_{N^tau<=p<=N^1/2} S(A_p;P(N),p)`.

They show a direct non-switched upper linear-sieve integral diverges as the prime range reaches `N^1/2`, explaining why switching is indispensable for the correct order of magnitude.

They then explicitly title a subsection “The switching principle can only be used to estimate upper bounds” and explain that their use of switching yields upper rather than lower bounds. They use G8 as the example: the useful bound is an upper bound, while the lower linear-sieve bound is trivial because `f(s)=0` for `s<=2`.

They further state that they chose the more complicated twelve-term weighted inequality because they were unable to obtain a lower bound for `S6` by switching; direct use of the simpler inequality produces a worse-than-trivial result.

This primary-source discussion strongly supports the architecture diagnosis: switching deletes bad mass; it does not produce a lower bound for the prime-only branch.

## 9. Wu double sieve audit

Read Wu Sections 3--4 from the preserved primary text.

Wu works with convolutional functions `sigma` formed from characteristic functions of prime intervals. Thus `sigma` is nonnegative. He defines

`Phi(N,sigma,s)=sum_d sigma(d) S(A_d;...,d^(1/s))`

and a corresponding positive main term `Theta`.

Double-sieve correction functions are defined through inequalities

`Phi <= {A(s)-H}Theta`

and

`Phi >= {a(s)+h}Theta`.

Wu proves nonnegative corrections `H,h` and gives numerical tables. Section 4 applies them to improve specific `Upsilon_j` upper/lower bounds.

Important nuance recorded:

- This is more than the classical linear sieve and can genuinely improve constants.
- Some lower bounds are improved, so it would be inaccurate to say “double sieve only upper-bounds everything.”
- However, the source objects receiving those bounds are nonnegative sifted sums. There is no published row carrying a signed label that is `+` on a prime complement and `-` on the selected semiprime complement.

Therefore replacing Li–Liu's scalar sieve estimates with Wu's sharper scalar estimates can contribute positive `J` in the exponent budget but leaves the initial observable `P_A+E` unchanged.

This is the correct limited no-go; no universal impossibility is inferred.

## 10. Modern weighted switching audit

Read MZA Section 3 and Section 5.

Their general weight is

`W(n)=1-sum_{p|n} w_p`.

To control the bad `Omega>=S+1` contribution they explicitly discard negative values via

`W+(n)=max(W(n),0)`.

They then replace the bad sum by a squarefree nonnegative sum

`Sigma2=sum |mu(n)| a_n W+(n)`

up to a negligible nonsquarefree correction.

Before switching they factor `n=p1 m` with `p1` the least prime factor. The switched sequence has coefficients built from

`|mu(m)| W_P+(m)`.

Assumptions `(A4*)` / `(A4)` provide switched level of distribution, and `(A5*)` / `(A5)` compare main terms. Section 5 applies an upper linear sieve to the switched sequence.

Thus the theorem is excellent for upper-bounding a nonnegative bad branch. It does not transport an arbitrary negative semiprime coefficient through switching and return it later with the original sign.

A legal use in a prime-only identity would be:

`P = (P+E)-E`

and use switching to upper-bound `E`. The missing issue is quantitative: no audited theorem gives the extremely small `E` upper bound needed to fit under the available positive reserve.

## 11. Alternative Buchstab partition test

Introduced exact interpolation

`w_lambda = w -(1-lambda) 1_{Omega=2, alpha<=log P^-/log N<tau}`.

Then

`sum_A w_lambda=P_A+lambda E`.

This makes the branch-separation requirement explicit.

At `lambda=1`: current Li–Liu.

At `lambda=0`: prime-only.

Every reduction of lambda inserts a negative multiple of E and therefore demands an upper bound for E. This is the missing linear-program row. Merely adding more Buchstab cells does not remove the need for that row; it only decomposes E into finer positive cells whose upper bounds must still sum below the positive reserve.

No such support-matched tiny upper bound was found in the audited primary sources.

## 12. Prime-only terminal sieve diagnostic

A separate exact viewpoint is to sieve `A` all the way to `N^(1/2)`.

If the defining prime `p` does not divide `N`, then `(N-p,N)=1`. A composite `N-p` has a prime divisor below `sqrt(N-p)<sqrt N` that does not divide N, so it is removed by `P(N)`.

If the defining prime divides `N`, this argument can fail, but there is at most one `A` element per prime divisor of `N`, hence `O(omega(N))` exceptions.

Therefore the terminal sift represents the prime complement branch up to an explicitly negligible exceptional set.

The ordinary linear sieve in Li–Liu has the property `f(s)=0` for `s<=2` (explicitly invoked in their estimates). For sieve threshold `z=N^(1/2)` and distribution level `Q=N^theta`,

`s=log Q/log z=2theta`.

Hence:

- BV theta=1/2 -> s=1;
- even WEH(.999) -> s=1.998.

Both are inside the zero lower-sieve region.

This does not exclude special double-sieve corrections, but it shows why the simplest “just keep Buchstab splitting until only primes remain” route loses the positive lower bound.

## 13. Attempted no-go strength and boundary

A stronger claim such as “the admitted semiprime branch E is necessarily larger than the source lower-bound margin for every large fixed N” was **not** proved. Establishing such a fixed-N lower bound is itself a nontrivial prime-times-prime correlation problem.

Therefore RESULT.md deliberately does not use heuristic semiprime-density calculations as proof.

The rigorous no-go is instead logical/architectural:

- the initial weight has coefficient +1 on both P and E;
- sharpening downstream inequalities on the same nonnegative cells cannot alter those initial coefficients;
- to conclude P>0 one must either subtract E with a new upper bound or directly lower-bound a prime-only observable;
- the audited source rows supply neither missing theorem.

This is sufficient to reject the shortcut “double-sieve the existing `(1+1.9)` proof harder and positivity will eventually force r=1” without rejecting future branch-sensitive sieve inventions.

## 14. Main findings for parent integration

1. **Exact branch-merger location:** Li–Liu `Goldbachbasic`, before switching. `sum w=P_A+E_{alpha,tau}`.
2. **Exact exponent budget:** `g3(rho)=8 log(1/rho)` and the final coefficient makes the penalty `32 log(.9/rho)`.
3. **Current-margin threshold:** with other rows frozen, only `rho>0.8999516263...` remains positive.
4. **1.894 cost:** moving to `rho=.894` costs `0.2140476208...` in the G3 row and requires `>0.2123276208...` compensating net gain elsewhere.
5. **Wu double sieve:** real scalar improvement on nonnegative sieve sums; no branch-sensitive prime-minus-semiprime row found.
6. **MZA switching:** explicitly uses `W+` and `|mu|`; legal for an E upper bound, not for preserving arbitrary signed branch data.
7. **Alternative Buchstab LP:** branch separation reduces to acquiring an upper-bound row for `E`, or a prime-only terminal lower bound.
8. **Prime endpoint:** ordinary lower linear sieve remains zero at `z=sqrt N`, even under WEH(.999), because `s<2`.
9. **Goldbach:** OPEN.
