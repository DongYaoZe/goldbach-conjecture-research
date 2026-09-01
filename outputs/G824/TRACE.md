# G824 TRACE — Bettin–Chandee/Wright attack on joint M2 `h × p1 × p2`

Date: 2026-09-01

## T0 — assignment and scope

Task: `tasks/G824.md`.

Logical session:

`s_b5baed1d4ffcd4cf1882a326`.

Hard constraints observed:

- fixed adversarial even Goldbach target throughout;
- no target averaging used positively;
- no Lean/lake;
- no push/reset/clean;
- child-result writes only under `outputs/G824`;
- physical Möbius/kappa/root-number chronology retained until theorem positivity;
- Goldbach remains OPEN unless independently verified complete proof appears.

Task SHA-256:

`72c98f5557588662ec0119a69291f554c4b25c8858ac8b54aa74ba8d6eeb8b76`.

## T1 — frozen inputs read

Read and hash-checked:

- G794 hostile audit of G790, RESULT hash `b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45`;
- G790 coherent contraction, RESULT hash `4ee11afaf8e32be75be4e90ef379b7c6d5e5e794e209e9534aae6189651ca252`;
- G418 balanced pre-Poisson normalization and tensor separation;
- G491 lift compression / exact small-lift coefficient and mask;
- G679/G742 for maintained M2 scale and coherent shell chronology.

Later, after it was frozen/hash-valid, G823 was read only for comparison. Its RESULT hash is

`54d0ae18ebc6740cec9f39793f431555cf5fca57695097827516cd1c4612b9c5`.

No provisional G823 statement is used as an input to the G824 BC proof.

## T2 — exact phase reconstruction

G794 gives the coherently contracted divisor phase

`e_d(inv(e) * N0*h * inv(s*p1*p2))`

with `r=d*e`, `(d,e)=1` and exact divisor coefficient `1/phi(e)`.

Since `inv(e)*inv(s*p1*p2)=inv(e*s*p1*p2) mod d`, the phase is exactly

`e_d(N0*h*inv(e*s*p1*p2))`.

This immediately yields the literal BC coordinates

- `a = h`;
- `m = e*s*p1*p2`;
- `n = d`;
- `vartheta = N0`.

This step uses no positivity and no reciprocity approximation.

## T3 — physical family norm

Fix one small lift `s` and a dyadic shell `e~E`.

The `m` coefficient includes the exact `1/(phi(s)phi(e))` weight before its norm is taken.

Ignoring only fixed logarithms/subpower factors:

- number of `(e,p1,p2)` states is `E*P^2`;
- coefficient magnitude from `1/phi(e)` is `E^-1`;
- ordered prime-pair / divisor representation multiplicity is divisor-bounded.

Hence

`||alpha||^2 << E*P^2*E^-2*Q^o(1)`

and

`||alpha|| << P*E^-1/2*Q^o(1)`.

The `d` interval has length `Q/E` up to the subpower lift, hence

`||beta|| << (Q/E)^1/2 Q^o(1)`.

The retained material variable gives

`||nu|| << H^1/2`.

Therefore

`||alpha||||beta||||nu|| << Q H E^-1 Q^o(1)`.

This is the crucial family restoration. An earlier mental calculation that applied a theorem to one fixed `e` and then did not restore the full `e` family was rejected before RESULT was written.

## T4 — theorem lengths and phase-size factor

On M2:

`P^2=QH`, `H=Q^eta`, `1/7<eta<1/6`.

The BC lengths are

`A=H`, `M=E Q H`, `N=Q/E` (small lift suppressed at power scale).

Thus

`MN=Q^2 H`

and because the fixed target has size `N0=Q^2`,

`|vartheta| A/(MN) ~ 1`.

Also

`M/N = E^2 H > 1`,

so the primary BC proof's `M>=N` branch is the natural orientation.

## T5 — primary Bettin–Chandee source audit

Directly read the cached primary source archive

`literature/bettin_chandee_1502.00769_source`

SHA-256

`2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`.

Source: Bettin--Chandee, *Trilinear forms with Kloosterman fractions*, Adv. Math. 328 (2018), 1234--1262 / arXiv:1502.00769.

Important optimization found while reading the primary proof:

before the authors symmetrize to their headline theorem, for `M>=N` they have the sharper four-term expression

`A^1/2 M^1/2 N^3/8`

`+ A^1/2 N^7/8`

`+ A^1/5 M^3/5 N^7/20`

`+ A^7/20 M^3/10 N^13/20`.

The headline theorem replaces the third geometry by a coarser symmetric `A^(7/20)` envelope. G823's BC comparison used that coarser headline geometry. G824 retains the stronger proved source line.

No withdrawal/correction affecting the published BC result was found.

## T6 — sharp BC exponent substitution

After inserting the norm from T3 and restoring the physical `H^-1` normalization, the four ratios to critical `Q^2` are

`R1 = Q^-1/8 H E^-7/8`,

`R2 = Q^-1/8 H^1/2 E^-15/8`,

`R3 = Q^-1/20 H^4/5 E^-3/4`,

`R4 = Q^-1/20 H^13/20 E^-27/20`.

With `E=Q^rho`, their excess exponents are exactly the four `bc_sharp_exponents` in `exponent_check.py`.

`R3` is the dominant branch for every `rho>=0` on the maintained M2 strip. The deletion threshold is

`rho > (16 eta - 1)/15`.

Endpoint values:

- eta=1/7: `rho>3/35`;
- eta=1/6: `rho>1/9`.

The equality boundary is not promoted because the theorem carries `Q^epsilon`; a fixed positive shell margin is required for a fixed power saving.

## T7 — top-shell deficit and comparison to pointwise G790

At `E=1`, BC leaves excess

`Delta_BC_top = 4 eta/5 - 1/20`.

Endpoints:

- `9/140` at eta=1/7;
- `1/12` at eta=1/6.

Thus the joint theorem recovers

`eta - Delta_BC_top = eta/5 + 1/20`

of the pointwise G794/G790 `H` loss, but not all of it.

This confirms that the correct architecture is genuinely joint in `h,p1,p2`; the surviving obstruction is still a fixed power, not a logarithm.

## T8 — frozen G823 comparison

After G823 was frozen, read its RESULT.

G823's Bourgain--Garaev restored excess is

`Delta_BG=(eta-3rho)/2`

and its shell frontier is `rho>eta/3`, strictly stronger than G824's BC shell frontier.

Hence G824 does not enlarge the total deleted divisor family after G823.

However, compare BC3 and BG:

`BC3 < BG`

iff

`rho < 1/15 - 2 eta/5`.

At eta=1/7 this is `rho<1/105`; at eta=1/6 it is zero. Thus BC slightly lowers the certified residual exponent in the innermost collar, especially at the lower M2 edge.

## T9 — Wright I primary audit

Directly read

`literature/wright_2604.25177/b-c_with_fixed_R_4.tex`

SHA-256

`c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`.

Current arXiv status checked live:

- arXiv:2604.25177;
- current version v2;
- revised 7 August 2026.

Literal fixed-factor use requires `d=R*n` with one fixed integer `R` in one theorem call.

The theorem requires `M << N^2`, which becomes

`E^3 R^2 H << Q`.

The top prime-conductor slice already blocks a uniform nontrivial fixed factor: for `e=1,d=r` prime, the only choices are `R=1` and `R=d`; the latter has `n=1` and violates the length condition.

For composite slices I nevertheless carried out the full family ledger. For a fixed `R=Q^sigma`, the theorem statement exponents are recorded in `wright_fixed_R_exponents`. Restoring a dyadic family of varying `R` values by the legal triangle adds `+sigma`. The potentially dominant branches W1--W4 then have nonnegative/positive sigma slopes, so a variable fixed factor does not repair the packet.

### Wright source discrepancy

The displayed Wright theorem has `A^{-1/20}` in its third bracket, while a later proof line derives `A^{-3/10}`. This was not silently normalized.

G824 uses the conservative displayed theorem for the explicit ledger. For robustness, the stronger proof-line version was also checked mentally: at `R=1` it only lowers the hard third branch to the same `Q^-1/20 H^4/5` obstruction as the sharp BC line, and positive restoration of variable `R` still does not close the family.

## T10 — correction of a provisional Wright ledger

Before RESULT was frozen, an initial scratch formula for the fixed-R exponents omitted one `R^{-1/4}` contribution from the common Wright factor and paired it with an unjustified optimistic square-root restoration of the R-family.

This was caught and corrected.

The final checker now uses:

- the exact fixed-R theorem-statement powers;
- the legal L1 restoration cost for a varying R-family;
- an optional `sqrt` mode only as explicitly unproved comparison code, not as a positive argument.

The corrected legal slopes are printed by the checker and used in RESULT.

## T11 — Wright II current primary audit

Current source checked live from

`https://arxiv.org/html/2608.27732v1`

on 2026-09-01.

ArXiv status:

- Thomas Wright, *Trilinear Kloosterman fractions II: subdyadic intervals and nearly balanced convolutions*;
- arXiv:2608.27732v1;
- submitted 27 August 2026.

Theorem 2.1 requires both theorem-facing M and N sets to have cardinalities shorter than the full dyadic scales by `X^-theta`, and each set must be an interval or consecutive congruence-class segment.

The primary proof-level `M>=N` expression includes the sharpened branch

`A^1/5 M^3/5 N^7/20 X^-2theta/5`.

The physical G824 M/N supports are full dyadic. Artificially partitioning both creates `X^theta` cells in each variable. Summing the restricted L2 norms by Cauchy costs `X^theta`, so the structural `X^-2theta/5` gain restores as `X^3theta/5`, a loss.

The paper's own per-cell 1-bounded comparison says a single cell can gain `X^-7theta/5`; multiplying by `X^2theta` artificial cells gives the same `X^3theta/5` loss.

Therefore no Wright-II positive theorem is imported.

## T12 — variable-permutation audit

Checked alternatives:

1. `m=e*s*p1`, leaving `p2` in the numerator multiplier: illegal joint `(p2,d)` dependence;
2. leave `e` outside `m`: illegal `inv(e) mod d` coupling;
3. reciprocity swap `m,d`: gives the source's usual extra smooth reciprocity phase and no stronger branch than the direct M>=N proof line;
4. freeze `p2`: collapses back to the G790 pointwise architecture and loses the whole purpose of G824;
5. factor `d=R*n`: Wright-I analysis above;
6. artificial subdyadic partitions: Wright-II analysis above.

The exact separable BC map in T2 is therefore the natural theorem-facing coordinate system.

## T13 — diagnostic checker

Replayed `outputs/G824/exponent_check.py` with exact `fractions.Fraction` arithmetic.

It reports PASS and verifies:

- sharp BC endpoint thresholds `3/35`, `1/9`;
- headline BC thresholds `4/35`, `13/90`;
- sharp top deficits `9/140`, `1/12`;
- recovered H powers `11/140`, `1/12`;
- BG/BC crossover `1/105` and `0` at the two endpoints;
- legal Wright-I L1 restoration slopes.

Finite execution is diagnostic only.

## T14 — provenance hashes before freeze

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
72c98f5557588662ec0119a69291f554c4b25c8858ac8b54aa74ba8d6eeb8b76  tasks/G824.md
b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45  outputs/G794/RESULT.md
4ee11afaf8e32be75be4e90ef379b7c6d5e5e794e209e9534aae6189651ca252  outputs/G790/RESULT.md
54d0ae18ebc6740cec9f39793f431555cf5fca57695097827516cd1c4612b9c5  outputs/G823/RESULT.md
9cbec6c9b849400b344666cbee62516d2bc7d70f36d5f816c28bc869e61a8a8e  outputs/G491/RESULT.md
2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22  literature/bettin_chandee_1502.00769_source
c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f  literature/wright_2604.25177/b-c_with_fixed_R_4.tex
745043ee66ddea9a611acc16093d82bfff8a99748b2a90dbb1be9baa20de969d  outputs/G824/exponent_check.py
```

## T15 — final validation and frozen RESULT

Final RESULT SHA-256:

`728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`.

`outputs/G824/RESULT.sha256` records the same digest and `RESULT.md` was set read-only. A post-freeze recomputation returned exactly the same digest.

Pre/post-freeze validation:

- exact rational `exponent_check.py`: PASS; full replay saved to `CHECKER.txt`;
- UTF-8 / NUL / trailing-whitespace hygiene: PASS for RESULT, TRACE, checker and replay output;
- balanced `\\[` / `\\]` display delimiters in RESULT: PASS (51/51);
- `git diff --check -- outputs/G824 tasks/G824.md`: clean;
- scoped `git status --short -- outputs/G824 tasks/G824.md`: only `?? outputs/G824/`; the task definition predates this child and was not edited;
- `secret_scan` on `outputs/G824/**`: zero findings;
- no Lean/lake; no push/reset/rebase/clean.

The frozen RESULT is not modified after this point.

## T16 — durable completion mechanism

The available LWS registry at `D:/Documents/tools/localshell-web-supervisor/.lws/registry.sqlite3` was inspected before completion. It contains no Goldbach task, worker-protocol or child-dispatch records at all, including no G794/G824 record, so issuing `lws child-complete` against that registry would target the wrong durable namespace and was deliberately not done.

This child is durably bound instead to Local Shell logical session

`s_b5baed1d4ffcd4cf1882a326`.

After all filesystem validation, the Goal plan is completed and this logical session is finished with the frozen RESULT digest as the completion finding. The `session_manage finish` return is the authoritative durable-completion evidence for this worker.
