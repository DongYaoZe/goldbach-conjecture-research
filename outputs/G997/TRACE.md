# G997 TRACE — M2 top-collar wildcard: elementary ultra-high-factor deletion

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g997-260901`  
Logical session: `s_be7f9719b9a380e73fbc0de8`

## 0. Protocol / scope

Read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G997.md`, SHA-256 `4c9b4bc28f23cc6d508ecf62b976c94bc1db7b6436656f8df01dac6a6f89b61e`;
- `tasks/BATCH_28_G957_G1020_MANIFEST.md`, SHA-256 `6ebfb0606d10ede55ac4229b2e4ccbe318b0536ba6d476929365526549ed8fad`.

G997 has no STRICT BLIND fence. Unfinished Wave37 siblings may be inspected only as provisional planning evidence. All Goldbach-workspace writes are under `outputs/G997`. No Lean/lake. No push. Fixed sufficiently large adversarial even target `N` throughout.

Fresh Local Shell Goal session was bound successfully:

`goldbach-g997-260901 session=s_be7f9719b9a380e73fbc0de8`.

## 1. Maintained M2 frontier read

Read:

- `synthesis/PARENT_ROUTE_411_M2_wave35_critical_log_frontier.md`, SHA `55b83b68cbebf6cc959e9b18a9de753cb48d04660719ceb50d7465d395768381`;
- `synthesis/PARENT_ROUTE_421_M2_wave36_top_factor_entropy_sampling_frontier.md`, SHA `64ee20057addd359bcb675ed451af612b954afecf43119d591d205b01260a32c`;
- `synthesis/PARENT_ROUTE_425_wave36_maintained_frontier.md`, SHA `63c06e6a5718c11852a1aed2e3cc7d362a3eb57728e51e1205f3bf034984bcce`.

Maintained scale:

`L=log N`, `Q=N^(1/2)`, `P=Q^beta`, `H=Q^(2 beta-1)`, `P^2=QH`, `4/7<beta<7/12`.

The fixed-power `H` restoration wall is already crossed. The remaining top problem is logarithmic: a near-primitive/polylog-complement conductor family and the centered inverse-prime restricted-Parseval/cross-level covariance. One genuinely new negative logarithm is needed before all remaining fixed restoration costs.

## 2. Frozen positive inputs and provisional siblings

Frozen/read-only/hash-valid inputs checked directly:

- `outputs/G868/RESULT.md`, SHA `215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a`;
- `outputs/G872/RESULT.md`, SHA `b72d161ab844a16c0d30c5838055d181b6ffc6b73acbba1b974926d2b5a24876`;
- `outputs/G986/RESULT.md`, SHA `6aa667726e660e526e0b575c84d3d49a1611d2c7133cfe0c3bf900d20c3bc7d1` (context/cross-check only);
- `outputs/G700/RESULT.md`, SHA `d5e881a5a9b7bcdbacc7f4acebbacf38e8ca0b5b113a4012215d5feb1c8eaecc` (context/cross-check only).

At the G997 gate:

- `outputs/G925/RESULT.md` existed but was writable and had no sidecar. Its stronger `V^-3/2` complement localization was therefore **provisional only and is not used positively**.
- `outputs/G985/RESULT.md` existed but was writable and had no sidecar. Its hostile restoration discussion was **provisional only and is not used positively**.
- G987--G996 were mostly unfinished at the gate. No unfinished sibling theorem is promoted here.

The new G997 positive theorem is deliberately rebuilt from frozen G868 using only elementary divisor counting, so it does not depend on G925 or G985.

## 3. Exact frozen G868 shell input

On one legal separated pre-`h`-Poisson cell, frozen G868 gives for every large divisor shell

`d>C_* H P`

and fixed `(r,s,d)`:

`|S_d| << P sqrt(H d) / log P`.

The squarefree conductor `r` and divisor shell have exact complementary coordinate

`r=v d`, `(v,d)=1`,

with positive restoration coefficient `1/phi(v)` after the local estimate. This is simply the reparameterization `v=r/d` of G868's exact divisor sum

`sum_{d|r} sqrt(d)/phi(r/d)`.

The physical pre-Poisson restoration contains

`H^{-1} sum_s 1/phi(s) sum_{r~Q/s} (...)`.

Therefore after applying the fixed-`d` positive estimate, any shell-defined subset may be majorized by

`P/(sqrt(H) log P) * sum_s 1/phi(s) * sum_v 1/phi(v) * sum_{d~Q/(sv)} sqrt(d)`

with the physical squarefree/coprime masks retained or dropped only when dropping them enlarges a positive bound.

Since `P/sqrt(H)=sqrt(Q)`, this is the normalization used below.

The small divisor branch `d<=C_*HP` is already fixed-power negligible by frozen G868, uniformly after every fixed legal restoration. It is never reassigned a new G997 saving.

## 4. Independent polylog-complement localization without G925

Let `V>=1`. Drop squarefree/coprime restrictions only inside the positive majorant. For fixed `(s,v)`, put

`X~Q/(sv)`.

Trivially

`sum_{d~X} sqrt(d) << X^(3/2)`.

Hence the contribution of `v>V` to the large-`d` clean packet is

`<< sqrt(Q)/log P * sum_s 1/phi(s) * sum_{v>V} 1/phi(v) * (Q/(sv))^(3/2)`

`= Q^2/log P * [sum_s 1/(s^(3/2)phi(s))] * [sum_{v>V}1/(v^(3/2)phi(v))]`.

Using only `phi(v)>=1`,

`sum_{v>V}v^(-3/2)/phi(v) <= sum_{v>V}v^(-3/2) << V^(-1/2)`.

Thus

`B_{v>V}^{clean} << Q^2 V^(-1/2)/log P`.

After the exact Route125 macroscopic `+L` weight, `L/log P~1`, and after charging a fixed remaining restoration budget `L^(C_rest)`,

`B_{v>V}^{full} << Q^2 L^(C_rest) V^(-1/2)`.

Consequently for every prescribed fixed `R`, choosing a fixed `B` with

`B/2 > C_rest+R`

and `V=L^B` gives

`v>L^B => O_R(Q^2 L^(-R))`.

This is weaker in `V` than the provisional G925 `V^-3/2` claim, but it is independent, elementary, and fully sufficient to produce a polylogarithmic complement collar.

Classification: **proved consequence of frozen G868 + elementary counting**.

## 5. New ultra-high-omega divisor-shell deletion

The key elementary observation is that for squarefree `n`,

`tau(n)=2^(omega(n))`.

Also

`sum_{n<=X} tau(n) = # {(a,b):ab<=X} <= X sum_{a<=X}1/a <= X(1+log X)`.

Fix a constant `a>0` and restrict the large divisor shell to

`omega(d) >= a log L`, where `L=log N`.

For a dyadic shell `d~X<=Q`, Markov's inequality on the exact squarefree support gives

`# {d~X: mu^2(d)=1, omega(d)>=a log L}`

`<= 2^(-a log L) sum_{d<=2X} tau(d)`

`<< X L^(1-a log 2)`.

Therefore

`sum_{d~X, omega(d)>=a log L} sqrt(d)`

`<< X^(3/2) L^(1-a log 2)`.

Insert this into the exact G868 complement reparameterization and sum even over all `v>=1`:

`B_{omega(d)>=a log L}^{clean}`

`<< sqrt(Q)/log P * L^(1-a log2)`

`   * sum_s 1/phi(s) sum_v 1/phi(v) (Q/(sv))^(3/2)`

`<< Q^2/log P * L^(1-a log2)`

because both `sum_s s^(-3/2)/phi(s)` and `sum_v v^(-3/2)/phi(v)` converge absolutely.

The Route125 macroscopic factor contributes `L` and `log P~L`, so the clean physical bound becomes

`Q^2 L^(1-a log2)`.

After charging the fixed remaining restoration budget `L^(C_rest)`,

`boxed: B_highomega^full << Q^2 L^(C_rest+1-a log2)`.

Thus, for every requested fixed `R`, choose a fixed `a` satisfying

`a log 2 > C_rest+R+1`.

Then

`boxed: omega(d)>=a log log N => O_R(Q^2 L^(-R))`

on the entire large-`d` M2 shell, uniformly through the complement `v` and lift `s` families.

No external theorem, PNT, Sathe-Selberg theorem, probabilistic normal order, or target average is used.

Classification: **new proved component theorem**.

## 6. Combined survivor

For every requested fixed `R`, choose fixed constants `B_R,a_R` satisfying the two inequalities above. Up to the already-frozen small-`d` power-small branch, every state outside

`v<=L^(B_R), omega(d)<a_R log L`

is `O_R(Q^2 L^(-R))` after the full fixed restoration budget.

Since squarefree `r=vd` has `(v,d)=1`,

`omega(r)=omega(v)+omega(d)`.

Also `v<=L^B` implies

`omega(v)<=log v/log2 <= (B/log2) log L`.

Hence every G997 survivor satisfies

`omega(r) <= (a_R+B_R/log2) log L = O_R(log log N)`.

This removes the genuinely ultra-high-factor-count conductor population. The remaining factor-count wall is a central band of at most constant-times `log log N` factors; fixed bounded factor count is separately known to have a one-density-log phenomenon (frozen G986), but G997 does not use that theorem to claim full deletion.

## 7. New deterministic largest-prime consequence

On the large shell,

`d>C_*HP`, and `HP=Q^(3 beta-1)` with `3 beta-1>5/7` throughout M2. Hence

`d >= Q^(5/7-o(1))`.

For squarefree `d`,

`P^+(d)^(omega(d)) >= d`.

On the G997 survivor `omega(d)<a_R log L`, so

`log P^+(d) >= log d / omega(d)`

`>= (5/(14 a_R)+o(1)) L/log L`, since `log Q=L/2`.

Therefore

`boxed: P^+(d) >= exp(c_R L/log L)`

for some fixed `c_R>0` on every sufficiently large surviving large-`d` state.

This is super-polylogarithmic but only subpower in `Q`. It sharpens the factor-entropy diagnosis: after the ultra-high-factor tail is removed, every survivor contains a substantial modulus prime, but current positive-power designated-prime/factor-block theorems need much more than this subpower guarantee.

## 8. Bourgain--Garaev comparison / successor interface

For context only, G997 re-read the Bourgain--Garaev residue-ring source

`outputs/G451/sources/bourgain_garaev_residue_rings.tex`, SHA `f357df07ff019761adbbe971a72851c8c6059eccf3f8b2967fb0bfa0273e0eac`.

Its printed Lemma `lem:B2`, attributed there to Bourgain 2008, is an arbitrary-modulus multilinear product-phase theorem. It requires a theorem-selected number `k=k(gamma)` of sets, each of size `>q^gamma`, together with quantitative anti-concentration modulo every sufficiently large divisor of `q`. The printed lemma gives no quantitative relation adequate to infer the M2 volume condition `2 beta gamma k<1` from the physical factorization.

G997 does **not** use this lemma positively, so no external theorem claim depends on an inaccessible/uncertain interface. It is only a comparison identifying what a future factor-block theorem would need.

The sharp successor after G997 is therefore not merely “high omega.” It is one of:

1. a signed/restricted-Parseval matrix theorem on the `omega(r)=O(loglog N)` central band;
2. a one-count factor-entropy decomposition converting the central band into theorem-legal positive-power blocks, including exact anti-concentration and physical coefficients;
3. a theorem for the super-polylogarithmic/subpower designated modulus-prime scale `exp(c L/log L)` that still retains the physical two-prime/material/cross-level structure and wins a logarithm before positivity.

None is proved here.

## 9. Sign and one-count chronology

- Fixed adversarial `N` throughout.
- The shell partition by `v` and by `omega(d)` is inserted linearly before the positive shell restoration.
- Each pair `(v,d)` corresponds to exactly one physical divisor state `r=vd`, `d|r`; no factorization multiplicity is introduced.
- The fixed-`d` Cauchy/Parseval bound spends the local prime/material phases exactly as in frozen G868.
- G997 then takes absolute values over `(s,v,d)` on the components it deletes. From that point onward `mu(r)=mu(v)mu(d)` and any still-linear root-number/kappa phases are spent and never reused.
- Dropping `(v,d)=1`, squarefreeness, or unit masks occurs only inside positive upper bounds and only enlarges support.
- No post-Poisson descendant family is multiplied on top of this pre-Poisson packet.
- No target average occurs.

## 10. Diagnostics

Created:

- `outputs/G997/check_g997.py`;
- `outputs/G997/check_g997.txt`.

The checker verifies:

1. `tau(n)=2^omega(n)` on 12,160 squarefree integers up to 20,000;
2. `sum_{n<=X}tau(n)<=X(1+log X)` for every `X<=20,000`;
3. `P^+(d)^omega(d)>=d` on 12,159 squarefree `d>1`;
4. exact omega additivity under squarefree coprime `r=vd` on 6,503 pairs;
5. the high-omega restored exponent `C_rest+1-a log 2` and sufficient threshold;
6. the crude complement tail `O(V^-1/2)` and sufficient polylog collar exponent.

Output ends:

`G997 CHECK PASS`.

Finite diagnostics are not the proof; Sections 4--7 contain the elementary arguments.

## 11. Working verdict before freeze

`NEW ULTRA-HIGH-OMEGA LARGE-DIVISOR DELETION + INDEPENDENT POLYLOG-COMPLEMENT LOCALIZATION + CENTRAL FACTOR-ENTROPY REDUCTION; NO WHOLE M2 LOG THEOREM`.

The result produces arbitrary-fixed-log deletion on two explicit complements and reduces the top shell to `v<=L^B`, `omega(d)=O(loglog N)`, with a super-polylogarithmic largest divisor prime. It does not control the resulting centered covariance on that central band.

M2 remains OPEN. Goldbach remains OPEN.

## 12. Final freeze / validation record

Authoritative final RESULT freeze:

- `RESULT.md` SHA-256: `7b3629fe37d7ad0a76563761ada3c984edf2a558e96ce7ddea845a529f34e6e7`;
- `RESULT.md` set read-only before final validation;
- `RESULT.sha256` stores the same digest;
- pre-freeze RESULT structure markers: PASS;
- checker rerun: `G997 CHECK PASS`;
- `git diff --check -- outputs/G997`: clean.

Final classification remains:

`NEW ULTRA-HIGH-OMEGA LARGE-DIVISOR DELETION + INDEPENDENT POLYLOG-COMPLEMENT LOCALIZATION + CENTRAL FACTOR-ENTROPY REDUCTION; NO WHOLE M2 LOG THEOREM`.

No theorem from writable G925/G985 was promoted.  The positive new argument depends on frozen G868 plus elementary counting only.  No Lean/lake; no push/reset/rebase/clean.  Goldbach remains OPEN.
