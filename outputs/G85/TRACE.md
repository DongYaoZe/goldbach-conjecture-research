# G85 TRACE

Date: 2026-08-29  
Durable child: `goldbach-g85-260829`  
Logical session: `s_39d356764eacf77e96776506`  
Run: `r_360ad52bf1924ab759f3cd00`

## Constraints

- Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`
- Task packet: `tasks/G85.md`
- Writes restricted to `outputs/G85/`.
- No Lean/lake command run.
- No push performed.
- Arithmetic scripts are diagnostics only, not proofs.

## Durable session setup

Started a new LWS logical session in Goal mode and bound it successfully from the LWS repository with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g85-260829 --session-id s_39d356764eacf77e96776506
```

Goal plan:

1. bind child;
2. read protocol/task/routes/audits/sources;
3. hostile independent analysis;
4. write `TRACE.md` + `RESULT.md`;
5. hash `RESULT.md` and mark child complete.

## Required reading completed

Read in full or directly inspected as relevant:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G85.md`
- `outputs/G70/RESULT.md`
- `outputs/G74/RESULT.md`
- `outputs/G76/RESULT.md`
- `outputs/G77/RESULT.md`
- `outputs/G80/RESULT.md`
- `outputs/G81/RESULT.md`
- `synthesis/PARENT_ROUTE_006_BV_signed_scalar_criterion.md`
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
- `synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md`
- `synthesis/PARENT_ROUTE_014_budgeted_one_hole_extremizer.md`
- `synthesis/PARENT_ROUTE_053_reciprocal_high_divisor_log_difference.md`

Additional cross-checks used because they directly control claimed interfaces:

- Route011 root-block mean
- Route018 and Route052 full-divisor/circularity warnings
- Routes026/027 large-sieve log ledger and point-mass obstruction
- Route035 canonical `Omega=4` two-dimensional upper sieve
- Route051 F4 pair-energy warning
- G57 hostile audit of Route035
- G72/G73 fine-cell and square-function recombination audits
- completed sibling G84, read only after independently deriving the core G85 reciprocal identities, as a hostile cross-check.

## Primary-source checks

### Huang--Li

Direct local source:

`outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`

SHA-256:

`9B9A204484EA053EAC27ECA53FF515075FB6C48BF29F7550711CFB2983F8EE4F`

Directly verified:

- lines 195--210: Goldston--Yildirim Lemma 2.1 as quoted by Huang--Li assumes `log N << log R` and gives
  `sum mu(d)/phi(d) log(R/d) = S(N) + O(exp(-c sqrt(log R)))`
  and
  `sum mu(d)/phi(d) = O(exp(-c sqrt(log R)))`;
- lines 811--825: exact complementary-divisor change for `S_2(alpha)` and the reflected Möbius relation;
- lines 1075--1099: `sum Lambda(n)Lambda(N-n)=S_1(alpha)+S_2(alpha)+...` and their final decomposition.

This confirms both the legal unfiltered root-mean interface and the circularity of completing all divisor shells.

### Assing--Blomer--Li

Directly inspected local `literature/assing_blomer_li_2005.13915.tex`, especially labels `thm-a` and `PrimeAp`, to confirm the shape and averaging restrictions of the available product/modulus distribution theorem. It does not directly provide the G85 all-factor-scale fixed-target transpose estimate.

### Maynard

Directly extracted `Uniform.tex` from `literature/maynard_2006.08250_source.tar` and checked Lemma `lmm:DoubleDivisor`: the theorem controls two interval variables whose product is of size `x`, uniformly in fixed residues/moduli in its stated range. Its coefficient interface is not the full reflected Route006 signed reciprocal family.

### Wu / Runbo Li

The exact primary equations and provenance used in G70/G76 were cross-checked through those hostile audits: Wu Lemma 2.2 is one-sided and cannot be multiplied by the Route006 sign-changing weight; Li's later switched prime variables lie on the prime side rather than becoming extra complement factors. No new literal Wu-to-centered identity was assumed.

## Independent derivation 1: symmetric physical packet

Starting from Route006's raw squarefree high-divisor form

`-sum_{d>alpha} mu(d) log d sum_{k<N/d} mu^2(dk) Lambda(N-dk)`,

identified the exact mutual region

`alpha<k,d<K`, `kd<N`,

which is invariant under `(k,d)<->(d,k)`. For symmetric `W`, averaging the ordered expression with its transpose gives

`-1/2 sum W mu^2(kd)Lambda(N-kd)[mu(d)log d+mu(k)log k]`.

No centered mean was included in this pointwise identity.

Parity gives immediately:

- odd `Omega(kd)`: `mu(k)=-mu(d)`, coefficient `mu(d)log(k/d)`;
- even `Omega(kd)`: `mu(k)=mu(d)`, coefficient `-mu(d)log(kd)`.

Over the full mutual root band `K/alpha=(log N)^(2L)(1+o(1))`, hence the odd coefficient is `O_L(loglog N)`.

## Independent derivation 2: fixed-m mutual/boundary master identity

For squarefree composite `m>alpha^2`, defined

`A_alpha(m)=sum_{a|m,a<=alpha} mu(a)`

and

`B_alpha(m)=sum_{a|m,a<=alpha} mu(a)log a`.

Using the full composite divisor derivative identity

`sum_{d|m} mu(d)log d=0`,

derived

- full high coefficient `H_alpha=B_alpha`;
- low-complement boundary
  `O_alpha=mu(m)[B_alpha-log(m)A_alpha]`;
- mutual coefficient
  `M_alpha=(1-mu(m))B_alpha+mu(m)log(m)A_alpha`.

Thus

- odd: `M_alpha=2B_alpha-log(m)A_alpha`;
- even: `M_alpha=log(m)A_alpha`.

### Diagnostic chronology

Created only under `outputs/G85/`:

- `reciprocal_packet_probe.py`
- `reciprocal_packet_probe.txt`

The first run intentionally exposed an error in my initial master formula usage: I had omitted the needed hypothesis `m>alpha^2`, so not every low divisor necessarily has a high complementary divisor. The assertion failed. I corrected the script by making `m>alpha^2` explicit and reran 4424 squarefree cases built from primes `[3,5,7,11,13,17,19,23,29,31]` and cutoffs `4,10,20,40,80,150`. All corrected identities passed.

This diagnostic is only an algebra check.

## Independent derivation 3: the low-divisor rewrite is circular

Noted that Route006

`S1(alpha)=-sum Lambda(N-m)mu^2(m) B_alpha(m)`.

For squarefree composite `m`, the full high physical coefficient is `+B_alpha(m)`. Thus low and high pieces cancel fixed-composite-`m`; for prime `m`, completing the divisor derivative yields `Lambda(m)`. Therefore completing the high-tail rewrite with low divisors reconstructs

`sum Lambda(n)Lambda(N-n)`.

This independently recovers the Route052 prime-detector circularity and blocks the tempting “all moduli are now <=alpha, apply BV” shortcut.

## Independent derivation 4: global budget before dyadic localization

The crucial scale observation is that Route006's audited sufficient target and Route010's counterexample lower margin are both global `N/log N` statements. The `N/log^2 N` obstruction appears only after a family of about `log N/(2log2)` one-dimensional blocks is pigeonholed.

Therefore, after reciprocal pairing but before localization, any complete odd-sector estimate of size

`N (loglog N)^C / log^2 N`

would be `o(N/log N)` and hence removable globally. This is one logarithm more forgiving than demanding each resulting block/subpacket be `o(N/log^2 N)`.

Cross-check against G84: its PNT lower examples have size `cN/log^2N`; they refute per-subpacket little-o but are still subcritical relative to the global G85 margin. No contradiction.

Hostile limitation retained: Route026's true-family-size `N/log^2N` estimate is only an ideal scaling ledger. No current theorem was found that supplies it for the complete signed all-factor-scale odd family, and unrestricted factor-scale aggregation can spend the local gain.

## Independent derivation 5: witness-preserving packet count

Keep ordinary dyadic `k` blocks for `k<=alpha`. Their number is

`J_low=log N/(2log2) - (L/log2)loglog N + O_L(1)`.

The root band `alpha<k<K` has only

`J_root=(2L/log2)loglog N+O_L(1)`

ordinary dyadic intervals. Replace its one-dimensional blocks by unordered transpose pairs of interval boxes, at cost

`J_root(J_root+1)/2=O_L((loglog N)^2)`.

Hence

`J_new=log N/(2log2)+O_L((loglog N)^2)`.

After globally deleting any proved `o(N/log N)` sectors, Route010's `-(e^gamma-o(1))N/log N` counterexample mass still forces a residual packet of size

`-(2e^gamma log2-o(1))N/log^2N`.

So the universal leading witness constant is unchanged.

For Route014, only the global support margin is invariant automatically. Its old `J_q` is attached to the old block family; after transpose packetization the residual denominator must be recomputed rather than copied.

## Independent derivation 6: even-parity sign and Omega=4 coupling

For even total parity, mutual coefficient is `-mu(d)log m`. Negative iff `Omega(d)` is even. Hence:

- `Omega(m)=2`: only `1+1`, positive;
- `Omega(m)=4`: first negative case is `2+2`;
- `Omega(m)=6`: negative `2+4`/`4+2`, while `3+3` is positive.

Then re-read Route035/G57's proof. The canonical ordered condition `p1p2>alpha` forces all four primes into quarter-size polylog shells. G57's nonnegative two-linear-form tuple bound is obtained before restoring the single Route006 divisor logarithm. For a four-prime tuple, `tau(m)=16` and every high-divisor log is `<=log N`. Therefore multiplying the underlying tuple bound by all possible high-divisor orientations costs only an absolute factor. This proves the G85 corollary that the **entire high-divisor contribution attached to canonical quarter-shell Omega=4 tuples** remains `o(N/log^2N)`.

Hostile scope check: this does not cover unbalanced cross `2+2` root pairs when the smallest pair is below `alpha`, nor any `Omega>=6` sector.

## Low-boundary audit

G80's canonical `Omega=3` low-complement recombination yields a sign-definite `-log p3` and an infinite PNT-averaged sequence with negative mass of order `N/log^2N`. This falsifies a uniform isolated-boundary `o(N/log^2N)` claim.

Under the G85 pre-dyadic budget, that scale is subcritical versus `N/log N`, so it is not by itself a global obstruction. But no complete centered low-boundary `o(N/log N)` theorem was located, and factor-scale aggregation can lose a logarithm. Therefore the boundary remains in the residual.

## Final classification

Promoted as proved structural facts:

- exact symmetric physical transpose packet;
- exact odd/even parity coefficients;
- exact fixed-`m` master identities with `m>alpha^2`;
- full low-divisor recombination is prime-detector circularity;
- pre-dyadic global budget relaxes the odd target by one logarithm;
- low-block + transpose-root packetization preserves Route010's leading witness constant;
- first negative even mutual parity is `Omega=4`, split `2+2`;
- canonical quarter-shell `Omega=4` whole high-divisor tuple tail is `o(N/log^2N)` as a direct bounded-orientation corollary of G57.

Not promoted / still open:

- a complete all-factor-scale signed odd reciprocal estimate `o(N/log N)`;
- an all-unbalanced-`Omega=4` estimate;
- `Omega>=6` even-even survivors;
- a complete centered low-boundary estimate at `o(N/log N)`;
- a Goldbach proof.

## Finalization record

`RESULT.md` is to be frozen before hashing. The SHA-256 and durable `child-complete` reference are appended below only after final hostile review.

Frozen RESULT.md SHA-256, independently matched by PowerShell Get-FileHash and certutil:

1f256c0ab5946c7de0bc133e2f21a006a04097dca3739d223e0f920e3af25fe3

Completion reference: sha256:1f256c0ab5946c7de0bc133e2f21a006a04097dca3739d223e0f920e3af25fe3.

LWS `child-complete` returned:

- `durable_task_status=completed`
- `legacy_task_state=COMPLETED`
- `generation=1`
- `protocol_revision=4`
- completion ref `sha256:1f256c0ab5946c7de0bc133e2f21a006a04097dca3739d223e0f920e3af25fe3`

Final `RESULT.md` rehash after completion bookkeeping remained:

`1f256c0ab5946c7de0bc133e2f21a006a04097dca3739d223e0f920e3af25fe3`

