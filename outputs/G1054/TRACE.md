# G1054 TRACE — central-band factor-entropy decomposition

Date: 2026-09-03 (+08:00)
Logical session: `s_f95eff9dc3c923245d9e8bbe`
Task: `tasks/G1054.md`
Write scope: `outputs/G1054` only

## 1. Task interpretation and discipline

The task asks for a fixed-target, one-count partition of the maintained M2 central band `omega(r)=O(loglog N)` into theorem-legal factor blocks or a small exceptional family, with all scale entropy and anti-concentration costs paid explicitly and with a current multilinear reciprocal theorem attached if possible.

The interpretation used throughout was deliberately hostile:

- one fixed sufficiently large adversarial even `N`; no target average;
- preserve exact physical one-count and the Mobius/kappa/root-number chronology;
- do not freely color/assign prime factors to labeled blocks if this duplicates one conductor;
- distinguish exact algebra, frozen project theorem, current primary-source theorem, diagnostic computation, and open successor;
- if no current theorem literally accepts the resulting physical selector, return the sharpest obstruction instead of optimistic black-box prose.

The task is not marked STRICT BLIND, so frozen sibling results were allowed as explicit provenance. No unfinished sibling RESULT/TRACE was promoted.

## 2. Frozen project evidence read positively

Before positive use, the following RESULT hashes were rechecked against sidecars and read-only status where available:

- `outputs/G986/RESULT.md` — `6aa667726e660e526e0b575c84d3d49a1611d2c7133cfe0c3bf900d20c3bc7d1`
- `outputs/G992/RESULT.md` — `ba3d09e7856d6f31340bf477c31126254d1f44231fea873711aebe0f08e67faa`
- `outputs/G993/RESULT.md` — `bdbc5be6ba6df43e21742e633063f0a23b262a8be545bc2e79c05b9024631210`
- `outputs/G997/RESULT.md` — `7b3629fe37d7ad0a76563761ada3c984edf2a558e96ce7ddea845a529f34e6e7`
- `outputs/G1046/RESULT.md` — `81ecfca974ca90cfee4177e648a3f9be59da43582c44ce0ca51bc2f76dcd422d`

G1045 was inspected for context but was not needed as positive evidence in RESULT because it lacked the same frozen sidecar state at the inspection point.

The frozen starting geometry is:

`L=log N`, `Q=N^(1/2)`, `P=Q^beta`, `H=Q^(2 beta-1)`, `4/7<beta<7/12`, `P^2=QH`.

From G997/G1046, after arbitrary-fixed-log deletion outside the maintained central band, one may restrict to a large coherent divisor `d` with

`d>C_*HP`, `v=r/d<=L^B`, `omega(d)<=A log L`

for constants selected after the requested restoration accuracy is fixed. The full conductor still has only `O(log L)=O(loglog N)` prime factors, and every large survivor has a super-polylogarithmic largest factor but not necessarily an `N^c` factor.

From G992, for every fixed integer `J>=2`, one has a deterministic canonical one-count block algorithm at threshold

`T=X^(1/(4J))`, `X~Q/(sv)`.

Every entropy-good conductor supplies at least `J` pairwise-coprime squarefree blocks with sizes at least `T`; failure gives the exact low-rank giant-skeleton alternative. This block construction is used, not re-proved from an unrestricted free coloring.

G986 supplies the bounded-factor-count support theorem: each fixed `omega` slice gains one conductor-density logarithm, but this is not arbitrary-log negligible after the still-unfrozen separated localization budget.

G993 supplies the previously audited Bourgain–Garaev theorem interface and physical restoration threshold. G1054 independently reread the primary theorem statement rather than merely quoting G993.

## 3. Primary/current literature read

### Bourgain–Garaev 2014

Primary source: J. Bourgain and M. Z. Garaev, *Kloosterman sums in residue rings*, Acta Arith. 164 (2014), 43–64, arXiv:1309.1124.

Cached extracted text SHA-256:
`f6b8e7ae4b6253b77f2c00a46d6f4f21cdba5f31ae4c27d93cd96beec3500270`.

Lemma 1 was read directly. It is a Cartesian-set theorem: for each fixed `gamma>0`, there exist `epsilon(gamma)>0`, `tau(gamma)>0`, and integer `k(gamma)` so that `k` sufficiently large, divisor-anti-concentrated subsets of `Z_q` give a relative product-phase saving `q^-tau`. The statement does not quantify the relation `gamma -> k,tau` strongly enough for the M2 volume/restoration ledger.

Theorem 3 was also read directly. It is an explicit arbitrary-weight bilinear inverse-product estimate. On the balanced M2 specialization it supplies exactly one eighth of the exponent needed to pay the physical pointwise `H` restoration.

### Pascadi 2026

Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, Geom. Funct. Anal., published online 21 Aug 2026, DOI 10.1007/s00039-026-00746-0, arXiv:2511.08445.

Current publisher record was checked again on 2026-09-03. Theorem 1.1 / Theorem 7.1 are bilinear complete-Kloosterman forms at fixed composite modulus; the main technical theorem exploits a factorization of the modulus. It does not literally estimate the G1054 inverse-product conductor-block phase with arbitrary joint selector.

### Blomer–Pascadi 2026

Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1, 27 Jul 2026.

Local `main.tex` SHA-256:
`77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

The paper gives bilinear forms in complete Kloosterman sums for all moduli, with headline `c^-1/32` saving at square-root length. Again, this is not a literal theorem for the selector-weighted inverse product `e_u(xi \bar w \bar x_1...\bar x_J)`.

No 2026 theorem is promoted through an unstated completion.

## 4. First attempted architecture: localize every prime atom

The maintained central band allows `m=omega(d)<=A log L` prime atoms. There are `O(L)` ordinary dyadic bins below the conductor scale. If each ordered prime atom is localized before compression, a crude admissible upper bound for the cell count is

`(C L)^m`.

At `m=A log L`, its logarithm is

`A log L * log(CL)=O((log L)^2)`, hence the count is

`exp(O((log L)^2))`.

This is not `L^C` for any fixed `C`. Therefore an atom-first implementation is not covered by the fixed-polylog restoration ledger. This is a method-specific entropy obstruction, not a lower bound claiming all cells occur physically.

## 5. Successful repair: canonical compression first, scales second

Use G992's deterministic fixed-`J` canonical block map first. Write the resulting exact tuple schematically as

`d=w x_1 ... x_J`,

where every retained `x_i>=X^(1/(4J))` and all factors are pairwise coprime/squarefree as inherited from the physical conductor. Then localize only

`w~W`, `x_i~R_i`.

For fixed `J`, each coordinate has at most `O(L)` dyadic scales, hence the total number of scale cells is

`O_J(L^(J+1))`.

Since the tuple multiplies to `d~X`, every nonempty cell obeys

`W R_1...R_J ~ X`

up to fixed dyadic constants.

This proves the new scale-entropy ledger: **fixed-block compression before dyadic localization costs only a fixed polylogarithm.**

## 6. Sparse projection as an exceptional-family theorem

Fix one scale cell and let

`Gamma subset [W,2W) x [R_1,2R_1) x ... x [R_J,2R_J)`

be the exact canonical tuple support. Because the canonical map is one-count, `|Gamma|` is the physical conductor count on the cell.

Let `A_i` be the projection of `Gamma` to coordinate `x_i`. If for some `i`

`|A_i| <= R_i L^-D`,

then without any independence assumption,

`|Gamma| <= O_J(W) |A_i| prod_{j!=i} O_J(R_j)`

`<<_J W R_1...R_J L^-D`

`<<_J X L^-D`.

There are `O_J(L^(J+1))` fixed-block scale cells, so the union of all cells with some sparse retained projection has cardinality

`<<_J X L^(J+1-D)`.

The frozen G868/G997 density-transfer ledger preserves a conductor-density factor at the `Q^2` wall after the absolutely summable lift/complementary-divisor weights. Thus if the remaining declared fixed restoration exponent is `C_rest`, choosing

`D > J+1+C_rest+R+10`

makes the sparse-projection family `O_R(Q^2 L^-R)`.

This is a new positive component result: theorem-block density need not be assumed; a block projection that is too sparse becomes a paid exceptional set.

## 7. Dense projections imply the literal divisor anti-concentration

On the remaining cells,

`|A_i| >= R_i L^-D`.

The physical reciprocal modulus is

`u=s p_1p_2 ~ Q^(2 beta) L^O(1)`.

The block-size lower bound gives

`R_i >= X^(1/(4J)) = u^(1/(8 beta J)+o(1)) >= u^(3/(14J)+o(1))`

uniformly through M2. Fix

`0<gamma<gamma+eta<3/(14J)`.

Then eventually `|A_i|>u^(gamma+eta)`.

For every divisor `q_1|u` with `q_1>u^epsilon`, one residue class meets `[R_i,2R_i)` in at most `O(R_i/q_1+1)` integers, hence

`max_a |A_i intersect (a mod q_1)| / |A_i|`

`<< L^D(q_1^-1+R_i^-1)`.

Because `q_1>u^epsilon` and `R_i>u^(gamma+eta)`, fixed powers of `L` are absorbed by the positive powers `q_1^(1-gamma)` and `u^eta`; thus the right side is eventually at most `q_1^-gamma`. Inversion on units modulo `u` is a bijection modulo every divisor `q_1`, so the same fiber bound holds for inverse block sets.

Conclusion: after sparse projections are deleted, **ordinary Bourgain–Garaev large-divisor anti-concentration is automatic and costs no new fixed logarithm.**

## 8. The surviving combinatorial obstruction

Even with all scale and marginal conditions passed, the physical support remains

`Gamma subset W x A_1 x ... x A_J`,

not the full Cartesian product.

The greedy canonical grouping, product-shell condition, pairwise coprimality, unit masks, and physical localizers couple the coordinates. Bourgain–Garaev Lemma 1 accepts independent Cartesian sets, not an arbitrary joint `0/1` selector `1_Gamma`.

Two tempting repairs fail as formal steps:

1. Free reassignment/coloring of the prime atoms produces `J^omega(d)` representations and breaks one-count.
2. Dense marginals do not imply low rectangle rank. The diagonal/perfect-matching support is a finite witness: both coordinate projections have full size `n`, but every nonempty Cartesian rectangle contained in the support is a singleton, so an exact rectangle cover needs `n` rectangles.

This witness is not a claim that the physical selector is a perfect matching. It proves only the logical point needed here: dense projections plus anti-concentration do not by themselves rectangularize an arbitrary selector.

Therefore the sharp high-entropy obstruction is now **selector rectangularity / direct selector cancellation**, not scale entropy or ordinary marginal anti-concentration.

## 9. Independent source-quantitative walls

Even granting perfect rectangularization for free, two source/restoration walls remain.

Let

`rho=log d/log u=1/(2 beta)+o(1)`, so `6/7<rho<7/8`.

If `k(gamma)` theorem blocks all have size at least `u^(gamma+eta)`, their product must fit inside `d`, so necessarily

`k(gamma)(gamma+eta)<rho`.

Uniform M2 use requires `<6/7`. Bourgain–Garaev Lemma 1 does not quantify `gamma k(gamma)` enough to certify this.

Second, a pointwise-in-`u` relative saving `u^-tau` must pay the physical factor

`H=u^(1-rho+o(1))`

when the physical prime pair is restored positively. The audited pointwise ledger is

`Q^2 L^-1 H u^-tau L^C_rest`.

At the lower M2 endpoint `1-rho=1/8`; at the upper endpoint it tends to `1/7`. Therefore any nonempty interval needs `tau>1/8`, and hostile-uniform use requires `tau>1/7` after margin/restoration. The qualitative lemma asserts only `tau(gamma)>0`.

The explicit Bourgain–Garaev bilinear theorem provides `(1-rho)/8`, exactly one eighth of the exponent needed to pay `H`.

## 10. Exceptional families outside the entropy-good dense branch

The task asks for theorem blocks **or a small exceptional family**. The evidence does not support calling the entire complement small.

- Bounded fixed factor count: G986 yields one genuine conductor-density logarithm but not arbitrary-log negligible mass after the unfrozen separated-localizer exponent.
- Low canonical rank: G992 forces a bounded giant-prime skeleton and a small smooth tail. The completely subpower-smooth portion is arbitrary-log negligible, and the low-rank smooth-tail portion gains nearly one conductor log, but the nonsmooth remainder has exact form `A q m'` with a mesoscopic largest tail prime and is not proved negligible.

Thus the requested global partition into “current-theorem legal” plus “fully negligible exception” is not established.

## 11. Successor theorem isolated

The weakest clean successor is not another finer anatomy split. It is a theorem directly for the exact canonical selector at the physical varying-semiprime interface.

A useful theorem should accept:

- the one-count selector `Gamma` rather than require a product set;
- the pairwise-coprime squarefree factor variables and exact masks;
- the physical `p_1,p_2,h` variables jointly, before the final positive norm;
- dense positive-power coordinate projections satisfying the divisor-fiber condition;
- legal one-variable outer coefficients and the surviving sign/localizer chronology.

It must produce at least one negative logarithm after the complete physical ledger, or a fixed power before positivity without recreating `H`.

A stronger alternative is a low-polylog exact rectangularization theorem plus a quantified reciprocal theorem satisfying both the M2 volume and `tau` requirements.

## 12. Reproducible diagnostic checker

Created `outputs/G1054/checker.py` and persisted output in `checker.txt`.

The checker verifies algebra/finite models only:

- atom-first versus fixed-block scale entropy growth;
- the sparse-projection restoration exponent;
- the uniform block exponent `3/(14J)`;
- pointwise restoration thresholds `1/8` and `1/7`;
- the fact that the explicit BG balanced bilinear exponent is one eighth of the `H` deficit;
- a finite diagonal selector witness showing dense projections do not imply low rectangle complexity;
- asymptotic interval-fiber dominance on sample log scales.

Checker output:

```text
entropy_ledger=PASS
sparse_projection_restoration=PASS
block_exponent_uniform=PASS
pointwise_tau_thresholds=PASS lower=1/8 upper=1/7
BG_bilinear_is_one_eighth_of_H_deficit=PASS
dense_projection_not_rectangular=PASS
interval_fiber_asymptotic=PASS
G1054_DIAGNOSTICS=PASS
```

Finite diagnostics are not evidence for an infinite analytic cancellation theorem.

## 13. Final mathematical verdict before acceptance

The task is a partial positive structural success, not an M2 deletion.

Proved/new in G1054:

- fixed-block-first scale entropy is fixed-polylog payable;
- sparse coordinate projections form an arbitrary-fixed-log negligible exceptional family after choosing the density threshold beyond the declared restoration budget;
- every remaining dense block projection satisfies the literal BG divisor anti-concentration condition, also after inversion;
- the remaining good support is precisely a selector/rectangularity problem.

Not proved:

- low-polylog rectangularity/tensor rank for the physical selector;
- a current theorem estimating the selector directly;
- quantitative Bourgain parameters sufficient for M2 restoration;
- deletion of bounded-omega and G992 `A q m'` exceptions to arbitrary-log precision;
- whole M2 or Goldbach.

Final verdict remains:

`PARTIAL POSITIVE DECOMPOSITION / SHARP CARTESIAN-SELECTOR OBSTRUCTION / NO M2 DELETION.`

Binary Goldbach remains OPEN.

## 14. Acceptance steps

At the time this TRACE was written, `RESULT.md`, `checker.py`, and `checker.txt` existed only under `outputs/G1054`. The remaining acceptance actions are performed after this text is persisted so their exact final hashes/status can be appended by direct validation output or recorded in the final session report: UTF-8/trailing-whitespace checks, `git diff --check`, scoped Git status, secret scan, RESULT SHA-256 sidecar, RESULT read-only freeze, and durable logical-session completion. No push is performed.

### Acceptance validation completed

- `checker.py` rerun: `G1054_DIAGNOSTICS=PASS`.
- UTF-8 decode/replacement-character scan: PASS for all text artifacts.
- trailing-whitespace scan: PASS after normalizing `RESULT.md`.
- `git diff --check -- outputs/G1054`: clean.
- scoped Git status before sidecar/freeze: only `?? outputs/G1054/`; no G1054 write exists outside the authorized output directory.
- Local Shell native `secret_scan` with glob `outputs/G1054/**`: zero findings.
- pre-freeze hashes after normalization:
  - `RESULT.md`: `bd7cdd5623a56eb160578a544bf045d00731ec915fe43284d2627e5a435b8f65`
  - `TRACE.md` before this acceptance append: `5f8f62721a295e76ca15bff84d9fe99b890350d6207ea71e1f961717f8601917`
  - `checker.py`: `018cb8c17cb09cf74f92f5ae7fae471ebfd9ccf107d9bdd70ab8973ca08cb0a7`
  - `checker.txt`: `27ded477225a9c72f55f682a886d38ccc1f95e547c8cd88d336b11d44726b154`

`RESULT.sha256` and the read-only RESULT freeze are created after this append. No push is performed.

