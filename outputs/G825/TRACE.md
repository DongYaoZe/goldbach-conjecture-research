# G825 TRACE

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g825-260901`
Logical session: `s_1de1b8b16d5389b32478812b`

## T0 — assignment and durable binding

Read `tasks/G825.md` and `00_RESEARCH_PROTOCOL.md` first. The task is to test an asymmetric M2 architecture after hostile G794: retain the joint `h x p1` reciprocal phase, make only one positive move in `p2` (or symmetrically), and determine whether the missing material `H` can be recovered without abusing physical signs.

Started a new Local Shell logical session and Goal plan. Bound it to the durable LWS child with

`python -m lws child-bind-session goldbach-g825-260901 --session-id s_1de1b8b16d5389b32478812b`.

No Lean/lake. No push.

## T1 — controlling frozen frontier

Read and hash-checked the controlling frozen materials:

- G418 — exact pre-`h`-Poisson physical block and legal tensor Fourier/Mellin separation in `(q,h,p1,p2)`;
- G679 — M2 critical normalization and prime-density norm benchmark;
- G789 — corrected mask-aware active hard collar;
- G790 — exact coherent full-Fourier/primitive-character contraction and divisor shell;
- G791 — corrected cross-conductor hard covariance;
- G794 — hostile repair showing G790's local theorem is correct but positive restoration of frozen `h` costs a full factor `H`;
- Route394 and Route395 maintained M2 frontier.

No unfinished G821--G824 output was used. At the time of analysis there was no frozen task-owned result for those siblings.

The exact live phase from G794 is

`e_d(C_d h inv(p1 p2))`

with `d|r`, shell coefficient `1/phi(r/d)`, exact `(h,s)=1` retained, and

`P^2=QH`, `P=Q^beta`, `H=Q^(2 beta-1)`, `4/7<beta<7/12`.

## T2 — first attempted architecture: Cauchy in p2, then termwise reciprocal-prime bounds

For one separated tensor and fixed `(r,s,d)`, wrote

`S_d = sum_p2 b2(p2) T_d(C_d inv(p2))`,

where

`T_d(a)=sum_{h,p1} a_h b1(p1) e_d(a h inv(p1))`.

Cauchy only in `p2` gives

`|S_d|^2 <= ||b2||_2^2 sum_p2 |T_d(C_d inv(p2))|^2`.

Expanding the second moment produces off-diagonal prime reciprocal sums with numerator

`h1 inv(p1) - h2 inv(p1')`.

If one now applies the frozen Korolev--Changa pointwise estimate term by term, its exponent is halved by Cauchy. With G794's audited

`kappa=alpha_K/20=0.001732...`,

the resulting saving is only `d^(-kappa/2)`. To pay `H=Q^(2 beta-1)` at `d~Q` would require `kappa/2 >= 2 beta-1 >= 1/7`, impossible by more than two orders of magnitude.

Even a hypothetical termwise square-root bound `O(d^(1/2))` gives only `H^(-1/4)` relative to the trivial three-variable mass at `d~Q`.

Conclusion: Cauchy followed by pairwise off-diagonal Kloosterman estimates does **not** repair G794.

Korolev--Changa is used here only as a frozen comparison/no-go benchmark, not positively.

## T3 — key change: do not expand/bound off-diagonals separately

Observed that the Cauchy second moment samples the function `T_d(a)` only at points

`a=C_d inv(p2) mod d`.

If these points are distinct, positivity permits

`sum_p2 |T_d(C_d inv(p2))|^2 <= sum_{a mod d}|T_d(a)|^2`.

The right side has exact additive Parseval. The issue reduces entirely to collision multiplicity of the frequency map

`(h,p1) -> h inv(p1) mod d`.

This is different from a pointwise prime-Kloosterman theorem: it is a complete second-moment/large-sieve viewpoint.

## T4 — injectivity threshold

On the fixed dyadic support, choose a fixed constant `C_*` large enough that

`d>C_* H P`

implies every difference `h1 p1' - h2 p1` has absolute value `<d`.

If

`h1 inv(p1) == h2 inv(p1') (mod d)`,

then

`d | h1 p1' - h2 p1`,

hence integer equality

`h1 p1' = h2 p1`.

Because `H/P=Q^(beta-1)->0`, supported `h` values are smaller than supported primes. If `p1 != p1'`, primality forces `p1|h1`, impossible. Therefore `p1=p1'` and then `h1=h2`.

So `(h,p1)->h inv(p1) mod d` is injective for `d>C_*HP`.

Also `d>>HP>>P`, so distinct `p2` give distinct inverse samples modulo `d`.

This is an exact elementary lemma; no external theorem is involved.

## T5 — exact one-sided Cauchy + complete Parseval

Complete additive Parseval gives

`sum_{a mod d}|T_d(a)|^2 = d sum_z |sum_{h inv(p1)=z} a_h b1(p1)|^2`.

By T4 each fiber is a singleton, hence

`sum_a |T_d(a)|^2 = d sum_{h,p1}|a_h b1(p1)|^2`.

Therefore

`|S_d| <= sqrt(d) ||a||_2 ||b1||_2 ||b2||_2`.

At cardinality scale this is

`sqrt(d) * sqrt(H) * sqrt(P) * sqrt(P) = P sqrt(Hd)`.

For `d<=r~Q`,

`P sqrt(HQ)=P^2`

because `P^2=QH`.

The trivial three-variable mass is `H P^2`, so the new estimate wins exactly one full factor `H`.

For normalized smooth prime indicators, the two prime `L2` norms additionally contribute the clean prime-density factor `1/log P` before the fixed tensor/restoration logarithms are charged.

This is the main G825 result.

## T6 — divisor shell aggregation

G790's exact coherent shell has positive coefficient

`1/phi(r/d)`

and exact total mass

`sum_{d|r} 1/phi(r/d)=r/phi(r)`.

For `d>C_*HP`, triangle restoration after the hybrid estimate gives

`E_large <= sqrt(r) (r/phi(r)) ||a||_2||b1||_2||b2||_2`

which is `P^2 L^O(1)` on near-primitive M2.

The outer physical `mu(r)` is not needed for this gain and can remain linearly outside the fixed-`r` estimate.

## T7 — re-audit the enlarged small-divisor shell

The new threshold `C_*HP` is much larger than G790's old `P^(3/4)` split, so small divisors had to be recomputed from scratch.

For `D_*=C_*HP`,

`sum_{d|r,d<=D_*} 1/phi(r/d) << (D_*/r) Q^o(1)`.

Using the trivial three-variable mass `HP^2`,

`E_small << HP^2 * HP/Q * Q^o(1)`

`= P^2 * Q^(5 beta-3+o(1))`.

On `4/7<beta<7/12`,

`5 beta-3 <= -1/12`

at the upper edge and equals `-1/7` at the lower edge. Thus the entire small shell is a fixed-power error relative to `P^2`.

This closes the only obvious gap in using the new large-divisor threshold.

## T8 — global restoration ledger

G794's physical pre-Poisson restoration is schematically

`B = H^-1 sum_{s<=L^B} phi(s)^(-1) sum_{r~Q/s} mu(r) E_{r,s}`.

The lift/conductor count remains

`sum_s phi(s)^(-1) * (Q/s) << Q`.

With `E_{r,s}<<P^2 L^O(1)`, positive restoration **after** the hybrid gain gives

`B << H^-1 * Q * P^2 L^O(1)`

`= Q^2 L^O(1)`.

Thus the fixed-power G794 deficit `H Q^-c0` is removed. This is a full material-H restoration, not merely square-root H.

The remaining problem is logarithmic/interface certification: G418 tensor separation and the complete Route125/descendant restoration carry a fixed logarithmic budget. G825 does not prove a spare `L^-delta` after all of it. Therefore M2 remains open.

## T9 — sign and one-count chronology

- Fixed adversarial `N` throughout; no target average.
- G790 coherent primitive/full-Fourier contraction is already complete before G825 starts.
- Exact `(h,s)=1` and unit masks stay in support.
- One Cauchy only, in one physical prime.
- Signs/phases inside the `(h,p1)` coefficient are spent in that `L2` norm once and never reused.
- Outer cross-conductor `mu(r)` can remain linear through the fixed-`r` proof; the H gain does not come from it.
- Divisor-shell triangle is used only after each large shell has the Parseval gain.
- If the parent later restores `r` positively, `mu(r)` is spent then and not reused.
- No physical prime or lift is counted twice.

The same proof is symmetric with `p1` and `p2` interchanged.

## T10 — finite diagnostics

Created only under the task-owned directory:

`outputs/G825/CHECKER.py`.

Its output is

```text
PASS M2 scale: HP=o(Q) and small-shell ratio <= Q^(-1/12) at upper edge
PASS KC-after-Cauchy comparison: kappa/2=0.000866208648 << 1/7
PASS injective frequency map on composite d=1729, pairs=9
PASS full additive Parseval relerr=1.533e-15
PASS one-sided Cauchy + injective inverse sampling + Parseval bound
ALL_G825_DIAGNOSTICS_PASSED
```

Finite computations are diagnostic only.

## T11 — claim classification before freeze

Promote as proved on the frozen separated pre-Poisson tensor architecture:

- large-`d` frequency injectivity at threshold `d>C_*HP`;
- one-sided Cauchy + complete additive Parseval bound;
- full factor-`H` saving on each large shell;
- small-shell power deletion with exponent at least `1/12-o(1)` at the upper M2 edge;
- fixed-`(r,s)` `P^2L^O(1)` theorem;
- removal of G794's fixed-power global H-restoration deficit.

Do not promote:

- spare full-packet `L^-delta` after every tensor/Route125/descendant cost;
- nonseparable-weight theorem independent of G418 tensorization;
- automatic deletion of G789/G791 hard collar;
- global M2 deletion;
- Goldbach.

Final RESULT hash/freeze/scope/secret/durable-completion evidence follows.

## T12 — frozen RESULT and pre-completion validation

Final frozen RESULT SHA-256:

`a25ffc0d1a14c0b7fc6f1fde9b1b1ad6478fdcded7b4d0eae7f0790112fa2775`

`RESULT.sha256` contains the same digest and `RESULT.md` is read-only.

Pre-completion validation:

- `python outputs/G825/CHECKER.py`: PASS;
- UTF-8 text hygiene: PASS for RESULT/TRACE/CHECKER;
- scoped `git diff --check -- outputs/G825 tasks/G825.md`: clean;
- scoped git status shows only `outputs/G825/` as the child-owned untracked addition; `tasks/G825.md` is unchanged;
- child result writes are confined to `outputs/G825`;
- secret scan is run after this append and must have no findings before completion;
- no Lean/lake; no push/reset/rebase/clean.

The frozen RESULT is not modified after this point.

## T13 — durable completion

`lws child-complete` succeeded for `goldbach-g825-260901`:

- durable task status: `completed`;
- completion ref: `sha256:a25ffc0d1a14c0b7fc6f1fde9b1b1ad6478fdcded7b4d0eae7f0790112fa2775`;
- generation: `0`;
- protocol revision: `1`;
- legacy task state: `COMPLETED`.

The frozen RESULT hash remained unchanged through completion.
