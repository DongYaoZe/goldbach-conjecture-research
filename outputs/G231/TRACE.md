# G231 TRACE — hostile audit of Route105 small-prime-radical / Rankin boundary decomposition

Date: 2026-08-30  
Durable child: `goldbach-g231-260830`  
Logical session: `s_3f06d7c7dc73dbd77ed0d561`  
Active run: `r_973dd279a95edfc725abc434`

## 0. Protocol / isolation

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G231.md` before substantive work.
- Started a NEW Local Shell durable logical session in Goal mode.
- Bound it with
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g231-260830 --session-id s_3f06d7c7dc73dbd77ed0d561`.
- Wrote only under `outputs/G231/`.
- No Lean/lake/lean command was run.
- No git push was run.
- No destructive workspace operation was run.
- Finite computations below are diagnostics only; the mathematical claims are proved independently.
- Goldbach remains OPEN throughout.

## 1. Material read independently

Required project material:

- `synthesis/PARENT_ROUTE_102_truncated_mu_log_boundary_compression.md`
- `synthesis/PARENT_ROUTE_103_MR_first_moment_reduced_AP_candidate.md`
- `synthesis/PARENT_ROUTE_105_small_radical_boundary_decomposition.md`
- `synthesis/PARENT_ROUTE_106_two_toggle_cutoff_boundary.md`
- `outputs/G221/RESULT.md`, `outputs/G221/TRACE.md`
- `outputs/G225/RESULT.md`, `outputs/G225/TRACE.md`, `outputs/G225/independent_check.py`
- `outputs/G226/RESULT.md`, `outputs/G226/TRACE.md`
- `audit/route105_small_radical_check.py`

Adjacent imported coefficient audit:

- `outputs/G116/TRACE.md`, because Route103 explicitly points to G116 for the zero-free-region/subpower coefficient mechanism.

The G231 conclusions below do **not** inherit the Maynard/Yang/Wright/FR theorem-interface conclusions of G221/G226 as premises. The present audit uses only exact divisor algebra, the standard identity `sum_{d|n} Lambda(d)=log n`, Rankin's trick, and the standard Mertens bound

`sum_{p<=x} 1/p = log log x + O(1)`.

## 2. Exact small-radical identity

Definitions:

`M_R(m)=sum_{d|m,d<=R} mu(d)`,

`s_R(m)=prod_{p|m,p<=R} p`,

`B_R(s)=sum_{d|s,d<=R} mu(d)`.

Every nonzero Möbius divisor `d` is squarefree. If additionally `d<=R`, every prime factor of `d` is `<=R`. Hence every nonzero term in `M_R(m)` is a divisor of `s_R(m)`.

Conversely, every divisor `d|s_R(m)` is squarefree, divides `m`, and if `d<=R` occurs in the defining sum for `M_R(m)`.

Therefore coefficientwise

`M_R(m)=B_R(s_R(m))`

for every integer `m>=1` and every real cutoff `R>=1`.

No issue occurs when `R` is nonintegral: the conditions `d<=R` and `p<=R` are still exact conditions on integer divisors/primes.

## 3. Support trichotomy

Put `s=s_R(m)`.

1. `s=1`: no prime `<=R` divides `m`; only divisor `1` contributes, so `M_R(m)=1`.
2. `1<s<=R`: every divisor of `s` is `<=R`; therefore
   `B_R(s)=sum_{d|s}mu(d)=0`.
3. If `s>R`, the cutoff may truncate the squarefree divisor lattice. This is the only non-rough location where `M_R` can be nonzero.

Thus exactly

`M_R(m)=1_{s_R(m)=1}+1_{s_R(m)>R}B_R(s_R(m))`.

Important hostile wording repair: `s_R(m)>R` is a **necessary location** for non-rough support, not a guarantee that `B_R(s_R(m))` is nonzero. Some threshold-crossing radicals may still have `B_R(s)=0` by additional cancellation.

For `m=1`, the rough convention is harmless if `P^-(1)=+infinity` is understood.

## 4. Canonical factorization and repeated primes

For the prime factorization `m=prod p^{v_p(m)}`, define

`s=prod_{p|m,p<=R}p`,

`h=prod_{p|s} p^{v_p(m)-1}`,

`u=prod_{p|m,p>R} p^{v_p(m)}`.

Then

`m=s h u`

uniquely, with:

- `s` squarefree and R-smooth;
- prime support of `h` contained in prime support of `s`;
- `u` R-rough.

The factors `s` and `h` are intentionally **not coprime**; `h` stores repeated powers of the small primes already represented once in `s`.

Since `M_R` depends only on the small prime set,

`M_R(shu)=B_R(s)`.

This also recovers G226's exact giant-prime invariance:

`M_R(vu)=M_R(u)` whenever every prime factor of `v` exceeds `R`.

No contradiction exists: high-prime exponents are invisible to `M_R`.

## 5. Relation to the corrected Route102 recursion

Because only squarefree divisors matter,

`M_R(m)=M_R(rad(m))`.

Let `D=rad(m)` and let `p|D`. Since `D=p(D/p)` with `(p,D/p)=1`, squarefree divisors split disjointly according to whether they contain `p`, giving

`M_R(m)=M_R(D/p)-M_{R/p}(D/p)`.

This is the repetition-safe form of Route102 (102.27').

The unrestricted naive recursion on `m/p` is false when `p^2|m`, exactly as G225 found. The independent G231 checker reverified the counterexample regime and the radicalized identity for integer and noninteger cutoffs.

Therefore Route105 is not a new incompatible recursion; it is the closed-form support description obtained after fully radicalizing the corrected Route102 subset recursion.

## 6. Reciprocal mass without h

For squarefree `s`, trivially

`|B_R(s)|<=tau(s)=2^{omega(s)}`.

Hence

`sum_{s sf, P^+(s)<=R} |B_R(s)|/s`

is at most

`prod_{p<=R}(1+2/p)`.

Using `log(1+x)<=x` and Mertens,

`prod_{p<=R}(1+2/p) <= exp(2 sum_{p<=R}1/p) << (log R)^2`.

So Route105's polylogarithmic reciprocal mass claim is valid; one can take an unspecified absolute exponent `C=2+o(1)`, or a crude fixed exponent larger than 2 uniformly for large `R`.

## 7. Shifted Rankin product without h

Take

`delta=1/(2 log(2R))`.

For `p<=R`,

`delta log p <= log R/(2 log(2R)) < 1/2`,

so `p^delta<sqrt(e)<2`.

For `s>S`,

`1/s <= S^{-delta}s^{-1+delta}`.

Therefore

`sum_{s>S,s sf,R-smooth}|B_R(s)|/s`

is at most

`S^{-delta} prod_{p<=R}(1+2p^{-1+delta})`.

Since `p^delta<2`,

`1+2p^{-1+delta} <= exp(4/p)`, so

`prod_{p<=R}(1+2p^{-1+delta}) << (log R)^4`.

Thus a completely safe crude form is

`T_0(S) << S^{-delta}(log R)^4`.

The parent Route105 claim with an unspecified fixed `C` is correct.

## 8. Repeated-small-prime factor h

For fixed squarefree `s`, the repeated-power harmonic sum is exactly

`sum_{h: p|h => p|s} 1/h = prod_{p|s}(1-1/p)^{-1}`.

Thus the globally h-augmented reciprocal mass is bounded by

`sum_s |B_R(s)|/s prod_{p|s}(1-1/p)^{-1}`

`<= prod_{p<=R}(1+2/(p-1))`,

which is again polylogarithmic because `2/(p-1)=2/p+O(1/p^2)`.

For the shifted tail define

`T_h(S):=sum_{s>S,s sf,R-smooth}|B_R(s)|/s prod_{p|s}(1-1/p)^{-1}`.

Rankin gives

`T_h(S) <= S^{-delta} prod_{p<=R}(1+2p^{-1+delta}/(1-1/p))`.

For `p>=3`, using `p^delta<2` and `1/(p-1)<=3/(2p)`,

`2p^{-1+delta}/(1-1/p)=2p^delta/(p-1)<=6/p`.

The prime `2` contributes only an absolute constant. Hence

`boxed(T_h(S) << S^{-delta}(log R)^6)`.

This proves that repeated powers do not destroy the **reciprocal** tail. It does **not** say that `h` is harmless in an unweighted count.

## 9. Constants at R=exp(ell^3)

Let

`ell=log log(3N)`, `R=exp(ell^3)`.

For `R>=2`,

`log(2R)<=2 log R`, hence

`delta log R = log R/(2log(2R)) >= 1/4`.

Put

`S=R^{K}`, `K=C_A ell`.

Then

`S^{-delta} <= exp(-C_A ell/4)`.

Since `(log R)^6=ell^18`,

`T_h(S) << ell^18 exp(-C_A ell/4)`.

For sufficiently large `N`, `ell^18<=exp(3ell)`. Therefore a crude explicit asymptotic choice

`C_A=4(A+3)`

already gives

`T_h(R^{C_A ell}) <<_A (log N)^{-A}`

(after harmless comparison of `log(3N)` and `log N`).

More generally, if a later kernel estimate carries an additional fixed factor `(log N)^J`, choosing for example

`C_A=4(A+J+3)`

absorbs that fixed logarithmic loss.

This is an asymptotic statement. Route105 does not specify an effective numerical `N_0(A)`; none is needed for the present asymptotic Goldbach architecture.

## 10. The exact legal-use criterion

The reciprocal-tail lemma is **not** a statement about an arbitrary sum containing `M_R(m)`.

A sufficient legal hypothesis is the following.

Suppose, after the actual fixed-N constraints have been summed in a justified order, the contribution attached to a fixed small radical `s` admits a nonnegative envelope

`W_N(s) <= Z_N/s * prod_{p|s}(1-1/p)^{-1}`,

where `Z_N` has only the allowable global/fixed-logarithmic losses.

Then

`sum_{s>S}|B_R(s)| W_N(s)`

is bounded by

`Z_N T_h(S)`,

and the cutoff `S=R^{C_A ell}` is valid after enlarging `C_A` for those fixed logarithmic losses.

A stronger but common sufficient condition is that a term with `m=shu` carries a genuine factor `1/m`, because summing `h` and `u` harmonically produces exactly the envelope above (up to at most a logarithm from the rough `u` sum).

By contrast, if the actual kernel only supplies an unweighted count in `s`, or costs a factor `R^c`, Route105's advertised `S=R^{C_A ell}` tail cannot simply absorb that cost: `R^c=exp(c ell^3)` is much larger than any fixed power of `log N=exp(ell)`.

One could pay such an `R^c` loss by choosing a much coarser still-subpower cutoff with `K` of order `ell^3`, hence `S=exp(O(ell^6))`, but that is a different truncation from Route105's `exp(O_A(ell^4))` claim.

## 11. A genuine fixed-N application: the centered Route102 kernel

Route102's centered term is

`E_R(N)=-sum_{m>1} M_R(m) sum_{mr+y=N,y>R} Lambda(r)mu(y)`.

Define its large-radical tail by restricting to `s_R(m)>S`.

For fixed `m`, trivially

`|sum_{mr+y=N} Lambda(r)mu(y)|`

`<= sum_{r<=N/m} Lambda(r)`

`<= (N/m) log N`.

This is the required reciprocal factor, derived from the actual equation rather than inserted by fiat.

Now decompose `m=shu`. Since `|M_R(m)|=|B_R(s)|`,

`sum_{m<=N,s_R(m)>S}|M_R(m)|/m`

`<= (1+log N) T_h(S)`,

because the rough `u` harmonic sum is at most the full harmonic sum up to `N/(sh)`.

Therefore

`|E_R^{>S}(N)| << N (log N)^2 T_h(S)`.

Consequently, for every fixed `A`, choosing a sufficiently large `C_A` (for instance the crude choice obtained by applying the previous formula with two spare logarithms) gives

`boxed(|E_R^{>R^{C_A ell}}(N)| <<_A N/(log N)^A)`.

This is a **valid fixed-N Route105 truncation** for the centered one-outer-variable boundary kernel.

It does not estimate the remaining truncated centered kernel; it only proves the very-large-small-radical tail is negligible.

## 12. Ordinary two-outer Route102 kernel: why direct insertion is illegal

The ordinary kernel is

`H_R^(0)(N)=sum_{m1,m2>1} M_R(m1)M_R(m2)`

`* sum_{m1 r+m2 s=N} Lambda(r)Lambda(s)`.

For fixed `(m1,m2)`, the inner lattice-point sum has no literal multiplicative factor `1/s_R(m1)` or `1/s_R(m2)`. Therefore replacing a radical sum by Route105's reciprocal mass **termwise** is illegal.

A natural count gives

`# {r,s: m1r+m2s=N} <= N gcd(m1,m2)/(m1m2)+1`.

The `+1` is exactly the short-quotient endpoint where no reciprocal density is available. It is not uniformly dominated by a product `N/(m1m2)`.

This is the place where Route105 must not be inserted by fiat.

## 13. A legal ordinary-kernel truncation on long-quotient blocks

There is nevertheless a genuine partial application.

Fix `m1` and write `X=floor((N-1)/m1)`. After taking absolute values only for the tail under study,

`sum_{m2>1}|M_R(m2)| sum_{m1r+m2s=N}Lambda(r)Lambda(s)`

can be bounded by expanding

`|M_R(m2)| <= sum_{d|m2,d<=R}1`.

For `t=N-m1r`,

`sum_{m2|t}|M_R(m2)|Lambda(t/m2)`

`<= sum_{d<=R,d|t} sum_{e|t/d} Lambda(t/(de))`

`= sum_{d<=R,d|t} log(t/d)`

`<= (log N) D_R(t)`,

where `D_R(t)=#{d<=R:d|t}`.

Hence the fixed-m1 contribution is at most

`(log N)^2 sum_{r<=X} D_R(N-m1r)`.

For a divisor `d<=R`, the congruence

`m1 r == N (mod d)`

has either no solutions or one residue class modulo `d/g`, `g=(m1,d)`. If **X>=R**, then `Xg/d>=1`, so the number of solutions is at most

`2Xg/d`.

Thus

`sum_{r<=X}D_R(N-m1r) <= 2X C_R(m1)`,

where

`C_R(m)=sum_{d<=R}(m,d)/d`.

For `m=shu`, `u` is invisible in `C_R`. Using `(m,d)=sum_{k|m,d}phi(k)`,

`C_R(sh) <= (1+log R) F(sh)`,

`F(sh)=prod_{p^e||sh}[1+e(1-1/p)]`.

For fixed squarefree `s`, summing over repeated powers `h` gives exactly

`sum_h F(sh)/h`

`=prod_{p|s} sum_{j>=0} p^{-j}[1+(j+1)(1-1/p)]`

`=prod_{p|s} 2p/(p-1)`.

Combining this with `|B_R(s)|<=2^{omega(s)}` and Rankin yields the stronger shifted product

`prod_{p<=R}(1+4p^delta/(p-1)) << (log R)^12`.

Therefore on the exact **long-quotient region `X>=R`**, the one-sided radical tail is bounded by

`<< N (log N)^3 (log R)^13 S^{-delta}`

(up to an absolute constant; one `log N` comes from the rough-u harmonic sum).

At `R=exp(ell^3)` this is arbitrary-log small for

`S=R^{C_A ell}`

once `C_A` is enlarged to absorb the fixed `log N` and `log R` powers.

Thus Route105 is usable in ordinary Route102 dyadic blocks where the quotient length is at least `R`.

## 14. The short-quotient endpoint remains outside the advertised reciprocal lemma

If `X<R`, the congruence count only gives

`# solutions <= Xg/d+1`.

Summing the `+1` over `d<=R` costs `O(R)`. That factor is

`R=exp(ell^3)`,

which cannot be absorbed by the advertised tail

`S^{-delta}=exp(-Theta(C_A ell))`

for fixed `C_A`.

Therefore the global ordinary fixed-N kernel cannot be truncated at `s<=exp(O_A(ell^4))` by this elementary Route105 argument alone. The short-prime-power-quotient endpoint requires either:

- a separate structural argument (possibly Route106-style boundary analysis),
- a stronger averaged theorem that removes the `O(R)` lattice loss while preserving sign,
- or a coarser radical cutoff large enough to pay the subpower `R` loss.

This is the precise scope repair missing from a casual reading of Route105.

## 15. Comparison with Route106 / G221

No contradiction exists, but the two 'boundary' notions must not be identified.

Route105 concerns the **Route102 convolution variable** `m` and its small-prime radical `s_R(m)`.

Route106 concerns a **high Möbius divisor** `c|rad(y)` crossing the cutoff, `c=pm`, `m<=R<pm`, in the direct divisor-cube representation of `Q_R(y)`.

These are not the same variable.

A particularly sharp warning: a macroscopic Route106 crossing `c=pm` with `p>R` and `1<m<=R` has

`s_R(c)=m<=R`,

so as an `M_R` argument it would satisfy `M_R(c)=0`; nevertheless the Route106 crossing term is a genuine nonzero constituent of the *different* representation of `Q_R(y)`.

Thus any attempt to identify Route106 crossing support with Route105 threshold-radical support creates a false contradiction.

The correct relationship is only after full recombination:

- Route102: `Q_R=Lambda-M_R*Lambda`;
- Route105: exact support anatomy of `M_R`;
- Route106/G221: exact cutoff-crossing anatomy of `Q_R` itself.

They are complementary coordinate systems, not termwise refinements of the same summation variable.

## 16. Compatibility with G226 and Route103

G226's facts are fully compatible with Route105:

- `M_R=1` on R-rough integers is exactly the `s_R=1` branch.
- Linear-scale second moment is not challenged by reciprocal radical mass: the reciprocal lemma is a weighted statement and does not make `M_R` small in L2.
- Giant-prime invariance follows immediately from `s_R(pu)=s_R(u)` for `p>R`.

Route103's tiny complete first moment is also different in nature. It is signed cancellation in an unweighted macroscopic sum. Route105 does not justify replacing that cancellation by an absolute small-radical truncation unless a reciprocal/lattice-density factor has first been derived.

## 17. Parent checker audit and independent checker

The parent checker `audit/route105_small_radical_check.py` passes, but its scope is narrow. It verifies only:

- `M_R(m)=B_R(s_R(m))` on a finite range;
- rough branch `M_R=1`;
- complete-small-radical branch `M_R=0`.

It does **not** check:

- canonical `m=s h u` reconstruction;
- repeated-prime bookkeeping;
- radicalized Route102 recursion;
- Route102/Route105 Q decomposition;
- Route106 compatibility;
- Rankin finite diagnostics;
- any fixed-N kernel legality issue.

I wrote `outputs/G231/independent_check.py` from scratch. It does not import the parent checker.

It checks for integer and noninteger cutoffs:

- `M=B(s_R)`;
- the full trichotomy and exact indicator formula;
- unique `m=s h u` decomposition and repeated powers;
- `M_R(m)=M_R(rad m)`;
- corrected radicalized recursion for every prime of `rad(m)`;
- direct formal-log `Q_R` versus `M_R*Lambda`;
- Route105 rough/boundary split of `Q_R`;
- Route106 least-prime two-toggle formula versus the same formal `Q_R`;
- the R-rough identity `Q_R(n)=Lambda(n)-log n`;
- finite complete-squarefree-smooth-set Rankin inequalities.

Preserved output:

`G231 independent exact identities: PASS (9900 (R,n) pairs)`

`Finite complete-smooth-set Rankin diagnostics: PASS (20 cases)`.

The parent checker also reran successfully:

`route105 small-prime-radical support identities: PASS`.

## 18. Final hostile status

Survives:

- exact small-radical identity;
- support trichotomy;
- repeated-prime factorization;
- corrected radical recursion compatibility;
- reciprocal polylog mass;
- shifted Rankin tail;
- repeated-h reciprocal Euler factor;
- arbitrary-log radical tail at `R=exp(ell^3)`;
- actual centered-kernel large-radical truncation;
- ordinary-kernel truncation on long-quotient blocks.

Scope repair / unresolved:

- reciprocal tail cannot be inserted termwise into the full fixed-N ordinary Route102/106 kernel;
- short-quotient ordinary blocks do not satisfy the needed reciprocal envelope by the elementary argument above;
- Route105 and Route106 boundary variables must not be identified;
- none of these truncations estimates the remaining subpower radical range or proves the required Goldbach error bound.

Goldbach remains OPEN.

## 19. Completion record

- Final `RESULT.md` SHA-256: `C86BE9805E9D46A3384BE877D4BB89E7E997FE047CC975E6972F55C4CA516D77`.
- Final independent checker rerun: PASS (9,900 exact `(R,n)` pairs; 20 complete-smooth-set Rankin diagnostics).
- `git diff --check -- outputs/G231`: clean.
- Initial official `child-complete` was blocked by pre-existing spawn `spawn_e32b22c472b94678` in `WINDOW_BOUND`.
- Read-only UIA (`probe-uia`) identified the exact existing G231 conversation as `https://chatgpt.com/g/g-p-6a91643683808191ae3825afc8f1d7b4-goldbach-conjecture/c/6a932fa1-528c-83e8-a607-2579f4f79b83`, worker `worker_f1436dc3aeee`, HWND `7998858`, Chrome PID `11060`.
- Official `child-adopt` established that exact conversation as the current worker. No prompt was replayed.
- This LWS version's `child-spawn-reconcile` attempted an invalid direct `WINDOW_BOUND -> COMPLETED` transition. After reading the supervisor's own allowed state table, the exact child id, project id, worker id, conversation URL, HWND and PID were asserted and the public Registry API was used for the allowed `WINDOW_BOUND -> RECONCILE_REQUIRED -> COMPLETED` bridge and worker-window binding. No SQLite edit and no browser send occurred.
- Official `child-complete goldbach-g231-260830 --completion-ref sha256:C86BE9805E9D46A3384BE877D4BB89E7E997FE047CC975E6972F55C4CA516D77` then succeeded with `durable_task_status=completed`, generation `1`, protocol revision `4`, legacy state `COMPLETED`.
