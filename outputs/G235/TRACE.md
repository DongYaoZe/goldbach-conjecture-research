# G235 TRACE — hostile independent Route107 completion-face audit

Date: 2026-08-30  
Durable child: `goldbach-g235-260830`  
Logical session: `s_b50e1dba571207bb82a86501`  
Goal plan: `32cb2c593901488d84b4635b8ad09ec6`

## 0. Protocol / isolation

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G235.md` before substantive work.
- Started a **new** Local Shell durable logical session in Goal mode.
- The first noninteractive bind invocation timed out at the tool layer. I did not assume success. I opened a persistent PowerShell in the LWS repository and reran the exact required command:
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g235-260830 --session-id s_b50e1dba571207bb82a86501`.
- Persistent-shell output confirmed:
  `goldbach-g235-260830 session=s_b50e1dba571207bb82a86501`.
- No Lean/lake command was run.
- No git push, reset, clean, rebase, or destructive workspace operation was run.
- Goldbach-workspace writes are confined to `outputs/G235/`.
- Finite computation is diagnostic only; mathematical claims below use exact algebra or cited analytic theorems.

## 1. Required sources read independently

Controlling files:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G235.md`, SHA-256 `4dc37a9c28ca7913b12803a0d8500fb3fc0aa452898b2cdeaa825e196385f44b`.

Required parent routes:

- Route085, SHA-256 `741e96f37a5a77c9107f5be92b237b24f8bf23e248013ada9e54f3c25057c55f`.
- Route086, SHA-256 `0d94e1659f8dac15ff571454916a800c0b46fccc340c921f2c9d831caa29d864`.
- Route100, SHA-256 `d2eb9a04454501d315555a54562c05694a5c9f70f838322cf7aa2684ef8f9ed0`.
- Route102, current repaired file SHA-256 `912c325a9e33186f21c328a507fd771755e53af23ededa3a20fcbb2112002aab`.
- Route107, SHA-256 `e429181b294913e1084fc673c6685b61b4baf6115926423d7fbb9c4b900cf05b`.

Required child audits:

- G219 RESULT, SHA-256 `e3013b29fa2e0fe2d7855051db71c64854ded5d812760a9effe3df7f88a9d198`, plus TRACE.
- G225 RESULT, SHA-256 `0b0f09a969cf7436c3bd16f530721ff850c75ed6e02441da66c666537d052900`, plus TRACE.
- G226 RESULT, SHA-256 `e4192b750bb013773331df0e6502f305fde1bb741db23f522835fd3adfa29593`, plus TRACE.
- G228 RESULT, SHA-256 `20fd7b15670d2fb62246e5874516b564ad26130a2cda8f8c9e785da2719dcb96`, plus TRACE.

Parent checker:

- `audit/route107_completion_faces_check.py`, SHA-256 `b94b347a7c801ff4adc4b9eee8938cc25ea47619ad39ecfabad434c916834c87`.
- It was read only after the task and routes were understood. I did not import it into the G235 checker.

Supporting audits used to scrutinize Route100/G219's low-low and subpower inputs:

- G116 RESULT, SHA-256 `a896d2242c81db707d03a055236e315bee6e5ff19dc2e75e597e4fcedd95cb1c`.
- G170 RESULT, SHA-256 `34860e4f45c67f87c301e340034a9d559cdc0aaa72eb68273791d571bbef1cd5`.
- G171 RESULT, SHA-256 `2c953714856a02f3ff146205d523694b1da01592b903d945f2e63a3ff183ebb4`.

## 2. Primary Möbius-BV source check

Independently hashed and extracted PDF p.5 of
`literature/murty_vatwani_chowla.pdf`.

SHA-256:
`8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.

Murty--Vatwani, *A remark on a conjecture of Chowla* (2018), Proposition 3 states the Siebert--Wolke Möbius Bombieri--Vinogradov theorem in the exact form needed here:

- sum over moduli `q<=x^(1/2)/(log x)^B`;
- maximum over **all** residue classes modulo `q`;
- maximum over partial-sum endpoints `y<=x`;
- arbitrary fixed logarithmic saving, with `B=B(A)`.

This independently confirms the source-level point stressed by G219: no reduced-residue condition is needed for the centered low-`a` Möbius packet.

## 3. Exact coefficient derivation

Started from only

`M_R=mu_{<=R}*1`, `log=1*Lambda`, `mu*log=Lambda`.

Associativity gives exactly

`A_R=mu_{<=R}*log=M_R*Lambda`.

Because the integer divisors partition into `<=R` and `>R`, including for real/noninteger `R`,

`Q_R=(mu_{>R}*log)=Lambda-A_R`.

Then

`Q_R oplus Q_R = Lambda oplus Lambda - Lambda oplus A_R - A_R oplus Lambda + A_R oplus A_R`.

The two mixed terms are equal by additive commutativity, proving

`H_R^(0)=r_Lambda-2 Lambda oplus A_R+A_R oplus A_R`.

No sign was imported from Route107; it follows directly from the coefficient identity.

## 4. Route100 low-`c` identification

Expanded

`(Lambda oplus A_R)(N)`

as

`sum_{c<=R} mu(c) sum_{cd<N} log(d) Lambda(N-cd)`.

This is exactly the ordinary Route100 low-`c` packet. The `d=1` term is identically zero in the ordinary packet. The Route086-centered low-`c` packet has the additional explicit atom

`S(N) sum_{c<=R} mu(c)Lambda(N-c)`.

Absolute size is at most `S(N) R log N`, which is `O_A(N log^-A N)` because `R=exp((loglog(3N))^3)=N^o(1)`. Thus removing the centered atom does not change the asymptotic.

Prime-power audit: the live progression coefficient is literal `Lambda`, not a pure-prime indicator. Classical prime BV is applied to `psi`, hence includes proper powers. Route100's nonprimitive progression treatment also retains the possible same-base prime powers and bounds them; no proper-prime-power deletion is hidden here.

Conclusion:

`Lambda oplus A_R = S(N)N + O_A(N log^-A N)`.

## 5. Route100 low-low identification

Expanded both `A_R` factors:

`A_R oplus A_R = sum_{a,c<=R} mu(a)mu(c) sum_{ab+cd=N} log b log d`.

This is exactly the ordinary double-log part of Route100's low-low overlap.

The Route086 centered `d=1` correction is

`S(N) sum_{a,c<=R, ab+c=N} mu(a)mu(c) log b`.

There is at most one `b` for each `(a,c)`, hence absolute size
`O(S(N)R^2 log N)=O_A(N log^-A N)`.

I rechecked the G219/G170/G171 mechanism rather than merely accepting the final phrase “low-low is small”: the lcm density is `1/[a,c]`, the local Euler factors have the unique Goldbach singular-series residue, the mixed one/zero-log kernels have no residue after reciprocal-zeta cancellation, and G219 supplied the needed sharp finite-Perron repair for the `1/t` kernels. Additive collars and lattice discrepancy are subpower-negligible.

Conclusion:

`A_R oplus A_R = S(N)N + O_A(N log^-A N)`.

Therefore the ordinary completion is

`H_R^(0)=r_Lambda-S(N)N+O_A(N log^-A N)`.

## 6. `A_R oplus mu`: no illicit sum over R pointwise estimates

Coefficient expansion gives exactly

`A_R oplus mu = sum_{d<=R} mu(d) sum_{dt+y=N} log(t)mu(y)`.

For fixed `d`, set

`B_d(z)=sum_{y<=z, y=N mod d}mu(y)`.

Abel summation yields

`|sum_{dt+y=N}log(t)mu(y)| <= log(N/d) max_{z<=N}|B_d(z)|`.

The derivative is in the progression variable `y`, so there is no factor `d`. Summing over `d<=R` uses the **already averaged** Murty--Vatwani theorem once. One does not first get an `O(N log^-B N)` bound for each `d` and then multiply by `R`.

Since `R` is below `sqrt(N)/log^B N` for every fixed `B` when `N` is sufficiently large, spare logarithms give

`A_R oplus mu = O_A(N log^-A N)`.

## 7. Literal `y>R` collar

The centered Route102 term is

`E_R=sum_{x+y=N,y>R}Q_R(x)mu(y)`.

Completing to full `mu` adds the collar `1<=y<=R`, including `y=1`.

From the divisor definition,

`|Q_R(n)| <= tau(n) log N`.

Thus the collar is at most

`R log N max_{n<=N}tau(n)=N^o(1)`.

The standard uniform divisor bound makes this `O_A(N log^-A N)` for every fixed `A`. Integer/noninteger `R` causes no ambiguity: `y<=R` and `y>R` are an exact partition of the integer values.

Hence

`E_R=Q_R oplus mu+small=(Lambda-A_R)oplus mu+small=C_mu+small`.

This independently fixes the positive sign.

Multiplying by `S(N)` in

`H_R=H_R^(0)+S(N)E_R`

requires only spare logarithmic accuracy. Therefore

`H_R=T_N-S(N)N+small`.

## 8. Missing `m=1` face and dyadic no-escape

Since `M_R(1)=1`,

`A_R = Lambda + sum_{m>1} M_R(m) Lambda(./m)`

coefficientwise, so the `m>1` target is exactly `A_R-Lambda=-Q_R`.

After expanding `M_R(m)` and writing `m=dk`, the condition `m>1` has only one exceptional completion cell: `(d,k)=(1,1)`. For `d=1`, target summation has `k>=2`, hence exactly

`sum_{kr=t,k>=2} Lambda(r)=log t-Lambda(t)`.

Any disjoint dyadic partition of the integers `k>=2` recombines to the same `log-Lambda`. Adding `k=1` gives the smoother completed packet but changes the target by the missing `Lambda` face. Omitting further dyadic boxes changes the target and must be compensated by a substantive estimate; it is not an algebraic escape.

This is why the final verdict is “Route107 exact no-free-lunch barrier for full completion,” rather than the stronger and unjustified statement “all Route102/pre-Cauchy methods are impossible.”

## 9. Independent exact-formal checker

Created `outputs/G235/independent_check.py`, SHA-256
`28b3061ec65311036cd51354e815f180ce9dcfedfaa45450c60ae486d7a94473`.

It does not import the parent checker. Design:

- `log n` is an exact prime-exponent vector, not a floating-point logarithm;
- `Lambda(p^k)` is the exact formal basis element `log p`;
- log-log products are exact quadratic monomials;
- cutoffs include both integers and half-integers;
- direct four-variable high-high sums are compared with the grouped convolution identities.

Checked:

1. `A_R=mu_{<=R}*log=M_R*Lambda`;
2. `Q_R=Lambda-A_R`;
3. all four ordinary completion signs;
4. direct Route100 low-`c`, low-low, and low-`a` packet identities;
5. literal `y>R` plus `y<=R` collar equals full centered sum;
6. centered sign `Q_R oplus mu=C_mu-A_R oplus mu`;
7. direct strict-high-high ordinary and Route086 centered `d=1` sums;
8. arbitrary dyadic `k>=2` recombination to `log-Lambda`.

Run output:

`G235 independent exact-formal checker: PASS (382 even-N/cutoff cases; t<= 90)`.

## 10. Hostile findings

No fatal defect was found.

- No sign error in `Q_R`, `H_R^(0)`, `E_R`, or the final `H_R` formula.
- No endpoint error at `d=1`, `y=1`, `y=R`, or noninteger cutoffs.
- No doubled/missing singular-series main in the ordinary completion.
- No pure-prime substitution: proper prime powers remain in all von-Mangoldt packets where they belong.
- No illicit sum of `R` pointwise Davenport bounds: the needed centered packet uses a genuine modulus-average Möbius-BV theorem.
- No hidden reduced-residue hypothesis: Murty--Vatwani maximizes over all residue classes.
- The low-`y` centered collar is genuinely subpower-negligible.
- The missing `m=1`/`k=1` face is exact and cannot be erased by dyadic bookkeeping.

Scope repair only: the phrase “exact no-free-lunch barrier” should always be read as applying to the **full completion maneuver**. New incomplete/pre-Cauchy cancellation remains logically open.

Goldbach remains **OPEN**.

## 11. Freeze and durable completion record

- Frozen `RESULT.md` SHA-256 from creation: `11BA6C4961372BB7284913814DE4F5709E7E925EDF03E89469A433ECDBDD1243`.
- Independent `Get-FileHash` recheck matched exactly: `11BA6C4961372BB7284913814DE4F5709E7E925EDF03E89469A433ECDBDD1243`.
- `git diff --check -- outputs/G235` passed and the independent checker passed again immediately before completion.
- Initial `child-complete` was blocked by pre-existing spawn `spawn_25b28eaf691e47f6` in `WINDOW_BOUND`. Read-only UIA inspection proved the recorded HWND/PID was this exact G235 conversation; `child-adopt` bound its canonical conversation URL without prompt replay. The CLI `child-spawn-reconcile` exposed an LWS state-machine bug by attempting the forbidden direct transition `WINDOW_BOUND -> COMPLETED`. After confirming the public Registry transition table, I used `Registry.update_child_spawn_attempt` (not raw SQLite) for the legal bridge `WINDOW_BOUND -> RECONCILE_REQUIRED`; official `child-spawn-reconcile` then completed the existing spawn.
- `child-complete` subsequently succeeded.
- Durable task status: `completed`; legacy state: `COMPLETED`.
- Completion ref: `sha256:11BA6C4961372BB7284913814DE4F5709E7E925EDF03E89469A433ECDBDD1243`.
- Generation: `1`; protocol revision: `4`.
- No Lean/lake. No push.
