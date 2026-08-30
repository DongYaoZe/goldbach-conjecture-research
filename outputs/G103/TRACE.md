# G103 TRACE — adversarial non-circularity audit of Route059

Date: 2026-08-30
Durable child: `goldbach-g103-260829`
Logical session: `s_d0f6d1806219c25659f54754`
Active run: `r_38f46e837d1364ed7a2d0f70`

Scope: only `outputs/G103/` is written by this child. No Lean/lake. No push.

## 0. Durable setup

Started a NEW Local Shell logical session in Goal mode and bound it from the LWS repository with

`$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g103-260829 --session-id s_d0f6d1806219c25659f54754`.

Binding succeeded.

## 1. Mandatory inputs read

Protocol/task:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G103.md`

Parent routes required by G103:

- `synthesis/PARENT_ROUTE_004_signed_diagonal_modulus.md`
- `synthesis/PARENT_ROUTE_005_huang_li_eq18_repair.md`
- `synthesis/PARENT_ROUTE_006_BV_signed_scalar_criterion.md`
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
- `synthesis/PARENT_ROUTE_007_counterexample_dyadic_witness.md`
- `synthesis/PARENT_ROUTE_008_joint_margin.md`
- `synthesis/PARENT_ROUTE_053_reciprocal_high_divisor_log_difference.md`
- `synthesis/PARENT_ROUTE_056_composite_sector_excision.md`
- `synthesis/PARENT_ROUTE_059_variable_alpha_rough_composite_reduction.md`

Required hostile audits:

- `outputs/G80/{RESULT,TRACE}.md`
- `outputs/G82/{RESULT,TRACE}.md`
- `outputs/G83/{RESULT,TRACE}.md`
- `outputs/G89/{RESULT,TRACE}.md`
- `outputs/G91/{RESULT,TRACE}.md`
- `outputs/G92/{RESULT,TRACE}.md`

The required predecessors establish three constraints that G103 treats as audited input, not as authority for the new least-prime conclusion:

1. a selected squarefree-composite physical sector can be canceled low/high exactly, but doing so spends its matching low-side `S1` mass;
2. a factor-restricted centered zero is false — the original whole Route006 mean must remain intact unless a new restricted-mean theorem is proved;
3. fixed factor boxes can be cheap while a full fixed-power factor-scale strip restores a logarithm and can reach the parent `N/log N` budget.

## 2. Primary sources checked directly

### Huang–Li v2

Read the primary TeX

`outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`.

The source defines

`S1(alpha)` from `d<=alpha` and `S2(alpha)` from `d>alpha`, after inserting `mu^2(N-n)`, and changes the high divisor to the complementary divisor `k<(N-n)/alpha`. Its `S1` proof is a prime-AP calculation after expanding `mu^2`, with actual moduli `[b^2,d]`; its `S2` manipulation carries the reflected `mu(N-n)` coefficient. The introduction explicitly identifies the Chen-to-Goldbach gap as the parity problem: sieve information cannot tell whether `N-p` has one or two prime factors.

This is important for G103: the already-proved/candidate `S1` information is an *unpartitioned low-divisor prime-AP theorem*. It is not a theorem for a least-prime-selected quotient.

### Wu / Chen double sieve

Read the primary text

`outputs/G128/wu_0709.3764.txt`.

Wu states that Chen proved the `P2` Goldbach theorem by a system of weights and the switching principle. The introduction also records the sharp parity model for the ordinary linear sieve: the upper and lower linear-sieve bounds are attained by the two Liouville/parity classes `B_nu={n<=x: Omega(n)=nu mod 2}`. Wu's improvement comes from extra structure specific to the shifted-prime sequence, not from changing coordinates inside the classical linear sieve.

Wu's weighted decomposition contains sums over a first/small prime factor and then applies Chen's double sieve. Thus extracting a least prime is classical Chen architecture; the extra information is the switched/double-sieve estimate applied afterwards.

### Matomäki–Zuniga Alterman, *Weighted sieves with switching*

Read the cached primary text

`outputs/G128/matomaki_zuniga_2405.19063.txt`, especially Definition 2.4, Lemma 2.5 and Section 3.

The explicit linear-sieve functions satisfy

`sf(s)=0` for `0<s<=2`, `sF(s)=2e^gamma` for `0<s<=3`.

More relevant to Route059, their switching setup does exactly what G103 is auditing: write `n=p1 m` with `p1` the smallest prime factor, then switch coordinates. Crucially, ordinary level of distribution of the original sequence is only Assumption `(A1*)`. To make switching useful they separately require `(A4*)`, a level of distribution for the **switched sequence** `b_{P,l}`, and `(A5*)`, comparability of the two main terms. These are additional hypotheses, not consequences of `(A1*)`.

This provides a clean primary-source template for the Route059 non-circularity threshold.

### Friedlander–Iwaniec, *Asymptotic sieve for primes*

Read the primary text

`outputs/G40/fi_asymptotic_sieve.txt`, especially the introduction and hypotheses `(R)` and `(B)`.

Friedlander–Iwaniec state that the classical sieve assumptions, even with a very high remainder level `(R)`, do not detect primes. Their added bilinear hypothesis `(B)` breaks the parity problem; they explicitly say the cancellation comes from sign changes of `mu(mn)`. Selberg's Liouville parity example satisfies the classical remainder information but fails `(B)`.

For G103 this is the second exact model of what “new information” must look like: a bilinear Möbius-sensitive estimate, not another scalar BV evaluation.

## 3. Exact least-prime algebra

Grant Route059's exact rough-composite annihilation. Fix

`alpha=N^eta`, `0<eta<1/2`.

For squarefree `m` define

`W_low(m)=-sum_{d|m,d<=alpha} mu(d) log d`,

`W_high(m)=-sum_{d|m,d>alpha} mu(d) log d`.

For every squarefree composite `m`,

`W_high(m)=-W_low(m)`.

Now write the surviving nonrough composite canonically as

`m=p r`,

where `p=P^-(m)<=alpha`, `r>1`, `(p,r)=1`, and `P^-(r)>p`.

Every divisor of `m` is either `e|r` or `p e` with `e|r`. Since `mu(pe)=-mu(e)`, direct separation gives the exact formula

`W_low(pr)`

`= log p * sum_{e|r,e<=alpha/p} mu(e)`

`  - sum_{e|r, alpha/p<e<=alpha} mu(e) log e`.        (LP)

Therefore the least prime `p` does **not** determine either the size or the sign of the fixed-complement coefficient. It leaves a truncated Möbius divisor functional of the quotient `r`.

Equation `(LP)` is the first exact coefficient geometry after Route059's support localization.

## 4. The next Buchstab layer is sign-definite and large

There is, however, one important sublayer where `(LP)` collapses completely. Suppose

`P^-(r)>alpha`.

Then the only divisor `e|r` with `e<=alpha` is `e=1`. Hence

`W_low(pr)=+log p`,

`W_high(pr)=-log p`.                                  (ONE)

Thus after Route059 annihilates the `0`-small-prime composite layer, the **exactly one alpha-small prime factor** layer is a sign-definite negative physical high sector.

There is an even stronger signable least-prime range. If

`p=P^-(m) >= sqrt(alpha)`, 

then a divisor `d<=alpha` of squarefree `m` cannot contain two prime factors: every second prime factor is `>p`, so any product of two nontrivial factors exceeds `alpha`. Hence the low divisors are just `1` and the individual prime factors `l|m` with `l<=alpha`, and

`W_low(m)=sum_{l|m,l<=alpha} log l >0`,

`W_high(m)=-sum_{l|m,l<=alpha} log l <0`.            (TOPSIGN)

Therefore the **entire** least-prime band

`sqrt(alpha)<=P^-(m)<=alpha`

is pointwise nonpositive on the physical high side. This is real sign information obtainable from the least-prime partition — but it has the *same negative sign* that a Goldbach counterexample needs.

Define

`B_1(N)={m=pr: mu^2(m)=1, p<=alpha, P^-(r)>alpha}`.

Then its complete physical high contribution is exactly

`S2[B_1](N)`
`= - sum_{m=pr in B_1} (log p) Lambda(N-pr) <= 0`.

No Möbius cancellation remains inside this layer. This is the first alternating Buchstab/linear-sieve layer, not a free Route059 cancellation.

## 5. Finite sign stress: least prime alone gives no sign

A dependency-free scratch calculation (no file written) checked the fixed-complement weights.

At `alpha=10`:

- `m=2*11=22`: `W_low=+log 2`, `W_high=-log 2`;
- `m=2*3*5=30`: `W_low=-log 2`, `W_high=+log 2`.

Both have the same least prime `p=2`, but opposite high-side signs.

The second identity is exact: for `p<q<r<=alpha` with `pq,pr<=alpha<qr`, the low divisors are `1,p,q,r,pq,pr`, and

`W_low = log p+log q+log r-log(pq)-log(pr)=-log p`,

so `W_high=+log p`.

Such scale patterns exist asymptotically for every fixed `eta`: for example take prime exponents approximately

`eta/10, 0.46 eta, 0.56 eta`,

so the two products involving the least prime stay below `alpha` while the product of the other two exceeds it. Hence no theorem whose sign depends only on `p=P^-(m)` can be correct.

## 6. PNT averaging stress family for the one-small-factor layer

To test any proposal that the exactly-one-small-factor survivor is uniformly negligible, vary the target.

Fix any exponent

`0<u<eta`.

For large `X`, choose independent primes in

`p in [0.60 X^u, 0.61 X^u]`,

`r in [0.30 X^(1-u), 0.31 X^(1-u)]`,

`q in [1.00 X, 1.01 X]`,

and define

`N=pr+q`.

Then

`0.18X <= pr <= 0.1891X`,

`1.18X <= N <= 1.1991X`.

For all sufficiently large `X`:

- all selected primes are odd, hence `N` is even;
- `p<r` because `u<eta<1/2`;
- `p<alpha(N)` by the power gap `u<eta`;
- `r>alpha(N)` because `1-u-eta>1-2eta>0`;
- `m=pr` is squarefree composite and has exactly one prime factor below `alpha`;
- `q>X>m`, so `(m,N)=1` and the reflected value is a genuine proper prime.

Every tuple is therefore an exact term of `-S2[B_1](N)` with weight

`(log p)(log q)`.

PNT gives

`sum_{p in I_p} log p = (0.01+o(1)) X^u`,

`# {r in I_r} = (0.01/(1-u)+o(1)) X^(1-u)/log X`,

`sum_{q in I_q} log q = (0.01+o(1))X`.

Hence

`sum_{N in [1.18X,1.1991X], N even} (-S2[B_1](N))`

`>= (10^-6/(1-u)+o(1)) X^2/log X`.                  (AVG1)

The target interval contains at most

`(0.00955+o(1))X`

even integers. Therefore for each sufficiently large `X` some even target satisfies

`-S2[B_1](N)`

`>= (1.04712e-4/(1-u)+o(1)) X/log X`

and, since `N<=1.1991X`,

`-S2[B_1](N)`

`>= (8.733e-5/(1-u)+o(1)) N/log N`.                (AVG2)

Taking geometrically separated `X` gives infinitely many distinct targets. Thus the uniform all-even claim

`S2[B_1](N)=o(N/log N)`

is **false**.

This is stronger than merely finding a bad fixed box at `N/log^2 N`: a single fixed-power least-prime scale already reaches the global Route008 margin scale after averaging over its primes.

The same construction proves the matching low-side price

`S1[B_1](N)=-S2[B_1](N)`

also reaches `Omega(N/log N)` infinitely often.

### 6A. Stronger exponent-strip stress: the layer can be `Omega_eta(N)`

The preceding box kept `p` in one narrow scale. Summing a fixed positive range of least-prime exponents restores the missing logarithm.

Set

`u0=eta/4`, `u1=3 eta/4`.

For each prime

`X^u0 < p < X^u1`, 

choose a prime

`r in [0.18 X/p, 0.19 X/p]`

and a reflected prime

`q in [X,1.01X]`,

then put `N=pr+q`.

Now `m=pr` always lies in `[0.18X,0.19X]`, while

`p<=X^u1=o(N^eta)`

and

`r>=0.18 X^(1-u1) >> N^eta`

because `1-u1-eta = 1-7eta/4>0` for every `eta<1/2`. Hence every tuple is still in the exactly-one-`alpha`-small-factor layer and has physical high coefficient `-log p`.

Uniform PNT on the fixed-ratio `r` intervals gives, writing `u_p=log p/log X`,

`# {r in [0.18X/p,0.19X/p]}`

`= (0.01+o(1)) X / (p (1-u_p) log X)`

uniformly in the selected `p` range. Therefore

`sum_p (log p) #r`

`= (0.01+o(1)) X/log X * sum_{X^u0<p<X^u1} log p/[p(1-u_p)]`

`= (0.01 I_eta+o(1)) X`,

where

`I_eta := integral_{u0}^{u1} du/(1-u)`

`       = log((1-eta/4)/(1-3eta/4)) > 0`.

Multiplying by

`sum_{X<q<1.01X} log q=(0.01+o(1))X`

gives

`sum_{1.18X<N<1.20X, N even} (-S2[B_1](N))`

`>= (10^-4 I_eta+o(1)) X^2`.                         (AVG3)

There are at most `(0.01+o(1))X` even targets in this interval, so some target obeys

`-S2[B_1](N) >= (0.01 I_eta+o(1)) X`

and hence, since `N<=1.20X`,

`-S2[B_1](N) >= (I_eta/120+o(1)) N`.                (AVG4)

For Route059's stress value `eta=1/100`,

`I_eta/120 = 4.1876... * 10^-5`.

Geometrically separated `X` again gives infinitely many distinct targets. Consequently the complete exactly-one-small-factor physical layer is not uniformly `o(N)`; along some even targets it has a positive-proportion (eta-dependent) amount of the full `S1` scale. The matching low-side price has the same size and opposite sign.

This stronger stress makes the centering issue unavoidable: a physical least-prime sector can be order `N`, while the parent Route008 contradiction reserve is only order `N/log N`. Any useful sectorwise argument must therefore control the corresponding restricted mean/cross-sector cancellation rather than merely bound the physical packet.

### 6B. The fully signable top least-prime band is itself `Omega_eta(N)`

The `Omega(N)` phenomenon is not an artifact of restricting to `P^-(r)>alpha`. Put instead

`u0=5 eta/8`, `u1=7 eta/8`.

Then every selected least prime satisfies

`p>N^(eta/2)=sqrt(alpha)`

for large targets, so `(TOPSIGN)` applies to **every** squarefree composite in that least-prime band. Use the same prime-semiprime subfamily

`X^u0<p<X^u1`,

`r in [0.18X/p,0.19X/p]` prime,

`q in [X,1.01X]` prime,

`N=pr+q`.

The chosen `r` still obeys `r>>N^eta` because

`1-u1-eta = 1-15 eta/8 >0`

for every `eta<1/2`. Repeating `(AVG3)`--`(AVG4)` gives an explicit constant

`I_eta^top := log((1-5eta/8)/(1-7eta/8))>0`

such that infinitely many even `N` satisfy

`-S2[sqrt(alpha)<=P^-(m)<=alpha](N)`

`>= (I_eta^top/120+o(1)) N`.                        (TOPAVG)

There is no hidden cancellation from the other complements in this full top band, because `(TOPSIGN)` makes every physical term nonpositive. For `eta=1/100`, the displayed constant is

`I_eta^top/120 = 2.0990... * 10^-5`.

Hence G103 can answer the task's sign question sharply:

- **yes**, least-prime partitioning yields an exact sign on the top band;
- **no**, that sign does not help close Route059 — it is negative and its magnitude can be order `N`, so it cannot be discarded or paid for from an `N/log N` reserve.

## 7. Why ordinary BV/S1 does not convert this into progress

For the one-small layer, ordinary beta-sieve/BV can plausibly count the rough quotient because after fixing `p=N^(u+o(1))`, divisibility `d|r` corresponds to the prime progression

`n=N-pr == N (mod p d)`.

Thus the effective quotient level is `d<=N^(1/2-u-o(1))`, and at roughness `alpha=N^eta` the linear-sieve parameter is

`s_p=(1/2-u)/eta+o(1)`.

For Route059's intended `eta=1/100` and `u<=eta`, this is at least `49+o(1)`, so there is ample lower-sieve room. This numerical observation is not asserted for all `eta<1/2`, and it is not the obstruction.

The obstruction is that the resulting term has a genuine nonzero main density and the wrong sign for a contradiction: physical `S2[B_1]` is negative and matching `S1[B_1]` is positive. Evaluating it more accurately simply identifies a large piece of the already-known low/high cancellation.

Moreover, once `r` contains further factors below `alpha`, `(LP)` becomes a signed truncated Möbius divisor functional. Ordinary BV controls the prime AP after fixing a divisor/modulus; it does not provide cancellation of that quotient-dependent Möbius packet after least-prime selection.

Thus least-prime partitioning produces either:

1. a sign-definite Buchstab layer with a real main term, which costs the same amount on `S1` if excised; or
2. a multi-small-factor layer whose sign is a parity-sensitive truncated Möbius problem not controlled by the scalar `S1` theorem.

## 8. Exact point of circularity

Let

`C_alpha(N)={m<N: m squarefree composite, P^-(m)<=alpha}`.

The rough composite sector has `W_low=W_high=0`. Therefore all squarefree-composite physical mass lies in `C_alpha`, and for every partition

`C_alpha = disjoint_union_j B_j`

chosen from complement-side factor data,

`S2[B_j] = -S1[B_j]` exactly.                         (PART)

The least-prime partition `B_p={m in C_alpha:P^-(m)=p}` is just one such partition.

The route becomes the classical Goldbach tautology at the first step where one uses `(PART)` for the complete surviving partition and then appeals only to the already-known total `S1` evaluation. Summing all `p` has thrown away the only new information — *which factor packet produced the mass* — and reconstructs the original low/high von Mangoldt identity.

The same problem appears if one excises every `B_p` against its matching low side: doing this for all composite `p`-sectors removes every squarefree composite and leaves exactly the prime-complement Goldbach support. That is an identity, not a proof.

Route056/G91's centering warning is decisive here. A physical identity `S1[B_p]+S2[B_p]=0` does not imply a centered `B_p` discrepancy is zero. Re-centering each least-prime packet would require a new restricted-mean theorem, essentially a shifted prime–Möbius/rough correlation.

## 9. Comparison with beta-sieve parity

The Route059 least-prime split is a Buchstab/linear-beta-sieve coordinate system.

- The `0`-small-factor composite layer vanishes because the complete Möbius-log coefficient sums to zero.
- The `1`-small-factor layer has coefficient `-log p` on the high side.
- Further layers alternate according to truncated Möbius divisor patterns; least prime alone does not determine the sign.

Classical sieve data can count rough numbers, but parity sequences show it cannot distinguish the terminal prime/parity class. Wu's primary introduction explicitly states that the linear-sieve upper/lower bounds are sharp on the two `Omega mod 2` classes. Friedlander–Iwaniec likewise show that a very strong classical remainder hypothesis `(R)` still does not detect primes; their extra bilinear Möbius hypothesis `(B)` is what breaks parity.

For small `eta` (e.g. Route059's `eta=1/100`) the ordinary lower beta sieve is *not* at the numerical `f(s)=0` endpoint: there is plenty of level to count `alpha`-rough quotients. That distinction is important. G103's obstruction is subtler: the rough quotient has a nonzero main term, and continuing the Buchstab recursion until one distinguishes the required prime parity is exactly where classical sieve information ceases to suffice.

## 10. Comparison with Chen switching

Modern switching makes the non-circularity requirement explicit.

Matomäki–Zuniga Alterman write `n=p1 m` with `p1` the smallest prime factor — exactly the proposed Route059 least-prime move. But they do not claim this factorization itself is a gain. They then switch coordinates and separately require:

- `(A1*)`: distribution of the original sequence;
- `(A4*)`: distribution of the switched sequence `b_{P,l}`;
- `(A5*)`: comparability of the two main terms.

Route059's low-side BV theorem is an analogue only of the first item. Nothing in the current parent chain supplies the analogue of `(A4*)` for the complement-side least-prime-selected sequence.

Wu's account of Chen's theorem says the same thing in older language: the improvement comes from the switching principle / double sieve on special shifted-prime sequences after the weight decomposition. Extracting a small prime is merely the combinatorial setup.

## 11. Route059-specific new-information target

A genuinely new continuation must prove something not recoverable from `(PART)` plus ordinary prime AP distribution. Two equivalent-looking interfaces are natural.

### Switched-distribution form

For a dyadic least-prime packet `P<p<=2P<=alpha`, define a complement-side switched sequence, before imposing primality on the reflected variable,

`b_{P,l}^{(N)} := sum  w_alpha(p,r)`

over `N-l=pr`, `P<p<=2P`, `P^-(r)>p`, squarefree/order restrictions, where `w_alpha` retains the exact Route006/Buchstab coefficient packet rather than taking absolute values.

One needs a positive level `theta_2(P)`, a multiplicative sieve density `g(d)`, and a packet scale `X_P` such that uniformly in the relevant packet

`sum_{d<=N^theta_2} mu^2(d) | sum_{d|l} b_{P,l}^{(N)} - g(d)X_P/d |`

has a power/log saving strong enough to survive the Route008 `N/log N` margin, together with an explicit comparison of the switched main term to the original one. This is the Route059 analogue of switching assumptions `(A4*)` and `(A5*)`. A literal lower/upper linear-sieve use would apply this to nonnegative cells or positive/negative pieces while keeping the final signed Route006 combination coupled.

### Bilinear Möbius form

Alternatively one needs a Friedlander–Iwaniec-type estimate in which the quotient parity remains visible, schematically

`sum_{p~P} sum_{r~R} Gamma_alpha(p,r) mu(r) Lambda(N-pr)`

`= o(N/log N)`

(or an explicit one-sided bound with a constant beating the Route008/010 budget), for the exact rough/order/truncation coefficient `Gamma_alpha` generated by `(LP)`. The essential feature is cancellation from the Möbius sign of the quotient; a theorem obtained after replacing it by absolute values is not parity-breaking.

Neither interface follows from the current scalar `S1` evaluation or ordinary BV.

## 12. Current decision

- Route059 rough-composite annihilation: **genuine exact support localization** (granted by task).
- Least-prime partition by itself: **change of coordinates / Buchstab organization, not new analytic information**.
- Exactly-one-`alpha`-small-factor layer: **exact high coefficient `-log p`; sign-definite negative**.
- Uniform `o(N/log N)` for that whole layer: **refuted by PNT averaging**.
- Least prime alone determines sign of the full survivor packet: **refuted** (`22` versus `30` at `alpha=10`, and scalable factor patterns).
- Summing complete least-prime packets through `S2[B_p]=-S1[B_p]` and invoking total `S1`: **classical Goldbach tautology**.
- Ordinary BV / beta sieve can count some rough quotient layers: **yes, but this only evaluates nonzero main terms and does not break parity**.
- Chen-style switching becomes genuinely stronger only after a new switched-distribution theorem: **verified from primary source architecture**.
- FI-style parity breaking similarly requires a new bilinear Möbius estimate beyond classical remainder/BV data: **verified from primary source architecture**.
- Goldbach conjecture: **open**.

## 13. Final mechanical verification

A package-free Python brute-force check over squarefree composites below `5000` and cutoffs `alpha in {10,20,50,100,200}` verified:

- the exact least-prime formula `(LP)` against the direct divisor definition on **11,220** cases;
- `W_low+W_high=0` on those composite cases;
- the top-band implication `p>=sqrt(alpha) => W_low>0, W_high<0` on **2,227** cases.

The first optional scratch attempt used SymPy, which is not installed in the Local Shell Python environment; it wrote no project file. The package-free rerun passed.
