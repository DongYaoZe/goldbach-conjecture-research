# G583 TRACE — explicit numerical U1 transition log normalization

Date: 2026-08-31  
Durable child: `goldbach-g583-260831`  
Logical session: `s_9b55188170eac356f211b850`

## Protocol / write scope

Task read from `tasks/G583.md`.  The task is constructive, so G557 and ancestry were allowed.  Only `outputs/G583` is written.  No Lean/lake and no push.

Goal: replace the symbolic G557 transition budgets by one concrete legal numerical implementation, or identify an irreducible blocker.

## Input hashes

- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G583.md`: `53288d645a3dfabf1f76d7fdeea02530022989611283f0f69646b1d4f2ac0114`
- `outputs/G557/RESULT.md`: `609b082f485500efec97a84043afe0b09bbcb31d14c401f9174e3be84ba889c0`
- `outputs/G527/RESULT.md`: `782b1549d5a37c38fe7fd8e9e8c186a3bc43cd4e6a8843bec8f2d9aa3159f0bd`
- `outputs/G528/RESULT.md`: `a078c748d909975763d8f56591c95529bc509b263b61acb506e20e97b6d315af`
- Route125 synthesis: `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`
- Route216 synthesis: `ce567854620653a601a4de4d9ae4c29ce1d6c6e6d75131f5c4256b19bebb1794`
- `outputs/G484/RESULT.md`: `f72713219939ecde20ae0f505fb4fe4473541bede8e0f5cb47dbf62903a5c17e`
- `outputs/G506/RESULT.md`: `c9aea4ef7f07d3e8c07307de78c21a8e83e3fe1454b932cfdd0061e05e8b7da8`
- Irving primary text: `2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`
- Fouvry--Shparlinski primary text: `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`

## Read / reconstruction chronology

1. Read G557 completely.  Its source/naked-Vaughan subtotal is explicit (`3/2+5/2=4`), but complete smooth/grouped/frequency/gcd conventions were left as `B_eta,B_sep,B_dyad,B_freq,B_gcd`.
2. Read G527/G528 and directly reread Irving Lemma 3.2 plus the Fouvry--Shparlinski Lemma 2.1 input.  Confirmed that the binding source should retain the literal `tau(c)tau((b,c))log(2c)c^(1/2)` term instead of converting the printed `(aQ)^epsilon` shorthand to a guessed log power.
3. Read Route125/G273/G301.  The corrected original gcd restoration has geometric factors `g^-9/5` and `g^-15/8`, so the target-divisor `g|N` family is absolutely summable.  This kills the potential `B_gcd` obstruction.
4. Read Route216/G484/G506.  The live post-9/16 atom is residual-free in the **U1** residual, i.e. `r_U1=1`; this matters because `kappa=mu*mu` then contributes exactly `kappa(1)=1`.  The later Route205 physical cofactor denoted `r` is a different variable and carries the physical squarefree/Mobius structure.
5. Chose a fresh concrete localization rather than assigning arbitrary integers to old `O(1)` placeholders.

## Concrete smooth partition

Define the normalized polynomial transition

`F(t)=int_0^t u^12(1-u)^12 du / int_0^1 u^12(1-u)^12 du`

on `[0,1]`, extended by 0/1, then `chi(x)=1-F(x-1)` and `w(x)=chi(x)-chi(2x)`.

Facts used:

- `w` is `C^12`, nonnegative, supported in `[1/2,2]`;
- `sum_j w(x/2^j)=1` exactly;
- for `1<=x<=N` the global dyadic index set has size `D_N=ceil(log_2 N)+3<=2L` once `L>=128`;
- four Route125 lifted variables give at most `16L^4` cells.

Thus `B_dyad=4`.

The concrete central convention is `AB,MF>=N/L^8`.  Hence `log(mf)>=L-8log L>=L/2` for sufficiently large N and the lifted ratio is at most `2L`.

## Direct Abel / separation

After extracting that one `L`, the normalized log-lift and the four smooth cutoffs have absolute scale-invariant variation on each factor-two box.  Repeated Abel summation uses theorem bounds for rectangle restrictions and costs only an absolute Stieltjes mass.  No Mellin integral and no `N^o(1)` tensor mass are used.

Decision: `B_sep=0`.

## Material frequency implementation

Use the same `C^12` smoothness in Poisson.  Normalize the coefficient so

`|c_h| <= C (1+|h|/H)^-12`, `H=QP/N`.

Choose material core `|h|<=H L^4`.  The reciprocity correction `e(Nh/(rpn))` has three-variable Abel variation `O((1+|h|/H)^3)`.  Therefore

`H^-1 sum_h |c_h|(1+|h|/H)^3 = O(1)`.

For the tail, exponent arithmetic is

`12 - 3 - 1 = 8`, `(L^4)^(-8)=L^-32`.

Decision: `B_freq=0` and the explicit derivative/truncation budget is `(D,B)=(12,4)`.

## Complete grouped coefficient

Because the U1 residual is exactly 1, no nontrivial `kappa` divisor coefficient survives inside the grouped Vaughan modulus variable.  Physical `mu(q)` is kept in the one-count pair mask.

After moving coupled smooth/lift/reciprocity factors to direct Abel, every remaining unary factor is absolutely bounded.  Therefore

`|eta_n| <= C sum_{ell|n} Lambda(ell) tau(n/ell) <= C tau(n) log n`.

So `B_eta=1` relative to `tau_3(n)L^B_eta`.

For the L2 moment, use the elementary pointwise inequality `tau(n)^2<=d_4(n)` and `sum_{n<=x} d_4(n)<=x(1+log x)^3`.  Hence

`||eta||_2 <= C P^(1/2)L^(5/2)`.

This is the crucial improvement over mechanically inserting `B_eta=1` into G557's robust `tau_3` fallback.

## Gcd/divisor restoration

- Route125 outer gcd: `sum_{g|N} tau(g)g^-9/5` and the `15/8` analogue are bounded by convergent Euler products.
- Irving numerator-gcd critical states: `u^-5/4 v^-3/2`, absolutely summable.
- giant primes dividing `Nh`: fixed-target exceptional family, fixed-power negligible.
- deterministic factor selector: one-count.

Decision: `B_gcd=0`.

## Source log ledger

Direct primary-source chain:

- F-S completion log after Irving square root: `+1/2`.
- unrestricted `tau(r)` first moment: `+1`.
- giant-prime pair density after square root: `-1`.
- Route125 lift: `+1`.
- grouped eta L2: `+5/2`.
- four dyadic restorations: `+4`.
- direct Abel / frequency / gcd: 0.

Total unrestricted critical exponent:

`1/2 + 1 + 5/2 + 4 + 1 - 1 = 8`.

Hence `C0_explicit=8`.

For prescribed exactly-J-prime residuals, `tau(r)=2^J` is constant, so remove the unrestricted `+1` and add residual density `-J`:

`1/2 + 5/2 + 4 + 1 - 1 - J = 7-J`.

Exact arithmetic check run through Local Shell Python:

- unrestricted per-cell exponent: 4;
- after four dyadic families: 8;
- prescribed J=8: exponent `-1`, target ratio exponent 0 (not o);
- prescribed J=9: exponent `-2`, target ratio exponent `-1` (o);
- frequency tail: `L^-32`.

Therefore direct minimum `J=9`.

The older generic parent rule `J>C0+1` would give `J>=10`; that is conservative because it does not remove the unrestricted residual first-moment logarithm before imposing the J-prime family.

## Fixed-power branches

No numerical logarithmic exponent is inferred from their old `N^o(1)`.  They retain a fixed power margin on compact beta strips and are quarantined as `N^(1-c_beta)` after shrinking that margin.  They are not part of the power-exact `C0` ledger.

## Final mathematical conclusion before validation

Concrete budgets:

- `B_eta=1`, with actual `||eta||_2 << P^(1/2)L^(5/2)`;
- `B_sep=0`;
- `B_dyad=4`;
- `B_freq=0`;
- `B_gcd=0`.

Certified critical exponent: `C0_explicit=8`.

Certified direct prescribed-prime threshold: `J_min=9`.

Goldbach remains open.

## Pre-freeze validation

- Independent exact ledger checker: PASS.
- git diff --check -- outputs/G583: passed with no diagnostics.
- Pre-freeze owned files: RESULT.md, TRACE.md only.
- Pre-freeze RESULT SHA-256: $h.
- No Lean/lake and no push were used.
- Local Shell MCP secret_scan on outputs/G583/*: no findings.


## Final freeze / durable completion

- Final child-owned set: `RESULT.md`, `RESULT.sha256`, `TRACE.md`.
- Frozen `RESULT.md` is read-only.
- Frozen SHA-256: `6c99d57d7eeb1eb3a689a5eb508e13ea616acd435f92117d6c034875c983de1b`.
- `RESULT.sha256` matches exactly.
- Post-freeze `git diff --check -- outputs/G583`: passed.
- Post-freeze Local Shell MCP secret_scan: no findings.
- Durable `child-complete` succeeded:
  - `durable_task_status=completed`
  - `legacy_task_state=COMPLETED`
  - `generation=0`
  - `protocol_revision=1`
  - `completion_ref=sha256:6c99d57d7eeb1eb3a689a5eb508e13ea616acd435f92117d6c034875c983de1b`
