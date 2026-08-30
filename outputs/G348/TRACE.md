# G348 TRACE

Date: 2026-08-30
Durable child: `goldbach-g348-260830`
Logical session: `s_aee666a89a4c9a87e86cbb12`

## Independence / scope

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G348.md` first.
- Did **not** read `outputs/G347/RESULT.md` or `outputs/G347/TRACE.md`.
- Read current parent synthesis relevant to the task: Routes 097, 125, 126, 128, 135, 137, 138.
- Read Maynard's primary source independently before using older project hostile audits as metadata cross-checks.
- Later cross-checked older G183/G196/G199 notes only for source-numbering/context after the primary derivation was already complete.
- No Lean/lake. No push.
- All task writes are under `outputs/G348`.

## Primary Maynard source

Local archive:
`literature/maynard_2006.08250_source.tar`
member `Uniform.tex`.

Independently inspected:

1. Section 4 definition of the Siegel--Walfisz condition, source equation `(4.1)`.
2. Section 5 `Main Propositions`.
3. Proposition 5.3, source label `prpstn:Zhang`, `Type II estimate near x^{1/2}`.
4. The source convention that `epsilon` is one fixed small real number.
5. The statement after Proposition 5.1 that the propositions do not require `delta>0`.
6. The exact nested residue suprema and ordered `q_1,q_2` sum.

Published/accepted-manuscript metadata was cross-checked after the source read: Maynard, _Primes in arithmetic progressions to large moduli III: Uniform residue classes_, Memoirs AMS 306 (2025), no.1544; Proposition 5.3 occurs on accepted-manuscript p.9.

No Dong--Robles--Zeindler input was used.

## Algebraic theorem map

Route125 pre-Poisson congruence:
`mf == N (mod a)` with `a~N^alpha`, `m~N^beta`, `f~N^(1-beta)`.

Select one factorization `a=q1*q2` with `q1~N^rho`.
For Maynard, take the SW length exponent `gamma=1-beta` and `delta=alpha-1/2`.

Source conditions become:

- determinant: `12 alpha - 5 rho < 4 - 10 epsilon`;
- lower SW length: `rho + 2 alpha - 1 + epsilon < gamma`;
- upper SW length: `gamma < 1-rho-epsilon`.

Elimination gives:

- `22 alpha - 5 gamma < 9 - 15 epsilon`;
- `12 alpha + 5 gamma < 9 - 15 epsilon`.

With `gamma=1-beta`:

- `22 alpha + 5 beta < 14 - 15 epsilon`;
- `12 alpha - 5 beta < 4 - 15 epsilon`.

At `alpha=1/2`:
`2/5+3 epsilon < beta < 3/5-3 epsilon`.

Exact witness checked:
`alpha=1/2`, `beta=11/20`, `gamma=9/20`, `rho=13/30`; this is outside the BC wall because `11/20>10/19`, and all Maynard inequalities hold for `epsilon<1/60`.

## Hostile coefficient audit

`kappa=mu*mu` is multiplicative with local values `-2,1,0` on `p,p^2,p^e(e>=3)`, hence `|kappa(n)|<=tau(n)`. It stays in Maynard's arbitrary divisor-bounded coefficient slot. No illegal multiplicative split across gcd layers was used.

The smooth `f` factor is assigned to the SW slot.

## Coupled quotient/log weight audit

The actual smooth amplitude includes
`W_B((N-mf)/(aB)) log((N-mf)/a) log f / log(mf)`.
This depends jointly on `a,m,f`, so it cannot simply be ignored.

On central/macroscopic shares, all normalized fixed-order derivatives cost only powers of `log N`. A 3D Fourier expansion in normalized `(a/A,m/M,f/F)` variables, truncated at polylog frequency, gives a polylog number of tensors `c(a)u(m)v(f)` plus a uniform arbitrary-log remainder.

The remainder is summable because
`sum_{m|y}|kappa(m)| <= tau_3(y)`
and the `a,b` factorization count is `<=tau(N-y)`; fixed divisor moments give total absolute mass `N log(N)^O(1)`.

Thus quotient/log coupling does not make the theorem-facing `f` coefficient modulus-dependent.

## Smooth SW audit

For a smooth separated `v(f)` with polylog sup norm and variation, open only `(f,d)=1` by Mobius. For each divisor `e|d`, the chosen primitive residue modulo `q` plus `e|f` is either incompatible when `(e,q)>1`, or a single CRT class modulo `eq`. Smooth AP counting gives a common main term and polylog error per `e`.

Because the same common main term occurs for every primitive residue modulo `q`, its average over primitive residues is exactly Maynard's comparison term `(1/phi(q))*sum_{(f,dq)=1}v(f)`. The discrepancy is `O(tau(d) log(N)^C)`, which is stronger than Maynard SW at the polynomial `F` lengths in this polygon.

## Residue/fixed-N audit

On `(a,N)=1`, choose Maynard outer residue `b=N mod q1` and inner residue `r=N mod q1q2`. Both are primitive and `r==b mod q1`. The theorem is therefore pointwise legal for the one adversarial fixed target `N`; no target average is used.

Nonreduced `(a,N)>1` layers are outside this application.

## q1/q2 and multiplicity audit

The source condition is asymmetric; `rho` was consistently assigned to outer `q1`. No `Q1<=Q2` hypothesis appears.

A deterministic single admissible factorization per modulus is essential. Maynard's theorem then already sums the containing ordered pair family in L1, and restriction to the selected subset is legal. Summing all admissible factorizations and paying `tau(a)=N^o(1)` would not be a valid arbitrary-log ledger; G348 does not do that.

## Principal term audit

For every reduced modulus the actual progression sum is exactly `discrepancy + principal`, with principal `(1/phi(a))*sum_{(mf,a)=1}`. Maynard bounds only the discrepancy. No factorable principal term was discarded.

Route135's zero/principal cancellation is certified only after complete box/anatomy recombination. Therefore a full exterior deletion still requires reduced nonfactorable discrepancy, nonreduced gcd layers, a disjoint anatomy partition/collars, and global principal recombination.

## Exact checker

Created `outputs/G348/route138_hostile_check.py`.
It checks with exact rational arithmetic:

- polygon/window equivalence;
- literal `alpha=1/2` interval;
- exterior witness and source inequalities;
- `11/20>10/19`;
- finite exact `|kappa|<=tau` sanity check;
- fixed-N nested residue compatibility;
- exact `actual = discrepancy + principal` decomposition on a finite sample.

Initial run: PASS.

## Result classification

The reduced selected-factorable centered discrepancy lemma survives hostile attack. The result is partial and cannot be promoted to a complete Route125 exterior-box deletion.

Goldbach remains OPEN.

## Finalization

- RESULT.md frozen read-only.
- SHA-256: `19c8b0058bb8bffdb8901c29b0969e5d5b931c87cbba5bb281c3ca9ba290d8cc`.
- Final checker/write-scope revalidation follows after freeze; RESULT.md will not be modified.
- Post-freeze verification: hash match PASS; RESULT.md read-only PASS; exact checker PASS.
- Final task artifacts: RESULT.md, RESULT.sha256, TRACE.md, route138_hostile_check.py only.
- Intentional writes for this child were confined to outputs/G348.
