# G507 TRACE — integration audit for U1 tiny-residual mechanisms

Date: 2026-08-31
Durable child: `goldbach-g507-260830`
Logical session: `s_e4f24ad2844ddb9aefcf5cab`

## 1. Task recovery and durable setup

`tasks/G507.md` contained a UTF-8 BOM plus embedded null/control bytes, so the ordinary text reader classified it as binary. I decoded it directly from bytes without modifying the task file. The recovered goal is to integrate Route205/216 geometry with G486 fixed-residual Irving, G489 tensor CRT, and Route215 joint-Fourier, while refusing to invent an explicit Bourgain--Garaev exponent.

A new Goal-mode Local Shell logical session was started and bound successfully:

- session: `s_e4f24ad2844ddb9aefcf5cab`;
- durable child: `goldbach-g507-260830`.

No Lean/lake command was run. No push was performed.

## 2. Source ledger

Exact SHA-256 hashes recorded before final writing:

- `00_RESEARCH_PROTOCOL.md`
  `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G507.md`
  `b0e0265fb0749dfaf66eca6318284db06247ac5bba7fc71f190b294a19a33e7d`
- Route205
  `3178364aef9fd62da2f2e5dba5c7b01dcb081b6bba441c4d52023b21c389a5d6`
- Route216
  `d1c1d41cd3aa5a4b2acc9bc5d600fa11893e6708425b0b6819dd6032409fdff9`
- Route213
  `27d258e8bef74d3d51aee927c6ae5d85c900b9e50425516dbe3ee24e19cd3e20`
- Route214
  `149164b55f18c343db7a287bc6040cc3d73e5c829d39a7628a43903b9d34194f`
- Route215
  `6ad7b05dee5ece25e5e7f14bae6f4656a542412704824e4041258d4ab90b32c8`
- G486 RESULT
  `77582a5a3c59c0f9aed77a16248fa06c7ec02d08e6d0ecf3037cf2b7a2792250`
- G489 RESULT
  `2c8b9b153b5de72f4830d9e46f392fb26f821a7162ce1ff6b124890a0490ac84`
- G501 RESULT
  `0273e0ffc5aba86f29a02469319c53519c796c349a4f13c2abc8295562797ddf`
- Irving primary TeX cached under G483
  `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`
- Bourgain--Garaev primary text extraction cached under G489
  `5302551191855eea7593fb82c912f8e7292ad464d388e4dc49a61c6716959ed3`

G485 and G487 were read only after the main G507 threshold derivation, as consistency comparisons for the independently derived Route213 residual-gain target.

## 3. Neighbor-task status

I decoded neighboring Batch-14 tasks G502--G510 to identify intended independent audits. At the time of G507 execution none of `outputs/G502/RESULT.md` through `outputs/G510/RESULT.md` existed. Thus G507 did not rely on future sibling verdicts and independently checked the requested interfaces.

## 4. Route216 geometry reconstruction

Set

`lambda=2 beta-1`, `nu=3/2-2 beta`.

For the asymmetric Vaughan identity with

`U=P^(2/5)`, `V=P^(5/8)`:

- Type-I `A` has bound `P+Q^(3/2)U`; at beta=7/12 the second exponent is `59/60`;
- `C` is empty because `UV=P^(41/40)>2P` eventually;
- `D` is empty because `V=o(P)` on `n~P`;
- the full `B` packet groups by `n=d ell k~P` with coefficient at most `tau_3(n) log^{O(1)}N=N^{o(1)}`.

Thus the complete selected off-zero B packet is controlled by Route205 on any physical-q family with a selected divisor exponent strictly between lambda and nu.

The strict complement proof was rechecked: because `2lambda<nu` and `2nu>1/2`, no-divisor-in-(lambda,nu) forces exactly one giant prime and a complementary cofactor exponent `rho<=lambda`.

Fixed theorem margins do not imply the same structure on endpoint transition families. Therefore the correct survivor is structural giant-prime x tiny-cofactor plus transition collars.

## 5. Irving primary audit for G486

From the primary TeX:

- Lemma 3.2 (`typeiinomax`) allows arbitrary `L,M,Q>=1`, fixed integer numerator, arbitrary bounded Type-II coefficient arrays, and gives
  `Q L M^(1/2) + Q^(1/2)L^(5/4)M^(3/2)` times the conductor/epsilon factors.
- The proof's temporary `LM^2<=Q^2` assumption is only for the nontrivial branch; the complementary range is stated trivial. It is not a final theorem hypothesis.
- Lemma 3.4 (`typei`) requires literal `beta_m=1` and gives `LM+Q^(3/2)L` for fixed numerator as well as max numerator.
- Vaughan uses `U=V<=x^(1/3)`, Type I `L<=U`, Type II `U<=L<=x/U`.

Independent cofactor insertion:

Type II, `m'=r m`:

`r^(1/2) Q x^(1/2)L^(1/2) + r^(3/2)Q^(1/2)x^(3/2)L^(-1/4)`.

Worst over oriented Type II:

`r^(1/2) Q x U^(-1/2) + r^(3/2)Q^(1/2)x^(11/8)`.

Type I, `l'=r l` so the long m coefficient remains exactly 1:

`r x + r Q^(3/2)U`.

Balance:

`U=r^(-1/3)Q^(-1/3)x^(2/3)`.

One fixed residual:

`r^(2/3)Q^(7/6)x^(2/3) + r^(3/2)Q^(1/2)x^(11/8) + r x`.

After residual-family restoration, exact exponents:

- `J1=7 beta/6+1/3+rho`;
- `J2=beta/2+11/16+9rho/8`;
- `J3=1/2+rho`.

Thresholds:

- J1: `rho<(4-7beta)/6`;
- J2: `rho<(5-8beta)/18`.

Difference J1-threshold minus J2-threshold is `(7-13beta)/18<0`, so J1 binds.

Vaughan `U>=1` requires `rho<=(1-beta)/3`; the G486 region lies strictly inside. `U<=x^(1/3)` is automatic in the target strip. Material numerator conductor is O(1) at power scale because `r x Q=N^(1/2+beta)` matches the maximal `Nh` scale.

Verdict: G486 interface/source algebra PASS inside G507.

## 6. Route215 independent exponent check

Using the hostile-certified Route214/G501 no-residue-split Fourier transform, after residual restoration the three relevant exponents are

`EA=beta+1/2+3rho/2-u/2`,

`EB=beta/2+11/16+5rho/8`,

`EI=3beta/2+u+rho`.

Balance `EA=EI`:

`u=(1-beta+rho)/3`.

Common exponent:

`7beta/6+1/3+4rho/3`.

Thus strict saving is exactly

`rho<(4-7beta)/8`, beta<4/7.

The Type-I fixed coprimality repair from G501 was rechecked: expand `1_(m,r)=1` over divisors of r, substitute `m=dm'`, and recover literal unit long coefficient. Only divisor/subpower cost results.

Comparison:

`(4-7beta)/8 < (4-7beta)/6` whenever beta<4/7.

Therefore Route215 is explicitly redundant once G486 is admitted.

## 7. Tensor CRT independent check

For `q=pr` and `(n,pr)=1`, CRT gives

`e_(pr)(K bar(n)) = e_p(K bar(r) bar(n)) e_r(K bar(p) bar(n))`.

On balanced Type III, split all three variables modulo r. On a residue triple `(a,b,c)` the residual phase is constant. The p-phase becomes a three-inverse prime-field sum on translated quotient intervals.

The block-volume identity is exact:

`sum_(a,b,c) |I_a||I_b||I_c| = T^3`.

Hence no `r^(1/2)` or other positive power is restored simply because of the residue decomposition.

The Bourgain--Garaev primary Theorem 13 was independently located. It states for intervals `I_1,...,I_n` with product length greater than `p^(1/2+epsilon)` and arbitrary bounded unary coefficients a relative saving `p^(-delta)` for some `delta=delta(epsilon,n)>0`.

For n=3 this maps to

`beta-3rho > (1/2+epsilon_BG)(1/2-rho)`.

At epsilon=0 the formal edge is

`rho_ent=(4beta-1)/10`.

Direct Route200 deficit is `(16beta-9)/24`, hence a prime-field `p^(-eta)` saving must satisfy

`eta>(16beta-9)/(24(1/2-rho))`.

The source does not print a numerical eta. I did not manufacture one.

The exceptional case `p|K` does not create a polynomial family: material `h` is shorter than the giant p, so p cannot divide nonzero h; if p divides K it must be a giant divisor of fixed N, of which there are O(1) at this scale. Zero mode is inherited separately.

## 8. Exact rational geometry checks

A transient exact-Fraction Python calculation verified the following formulas and orderings on representative rational beta values and a dense rational sample of the strict strip.

Definitions:

- `lambda=2beta-1`;
- `rho_486=(4-7beta)/6`;
- `rho_JF=(4-7beta)/8`;
- `rho_x=(3-4beta)/6`;
- `rho_ent=(4beta-1)/10`.

For `9/16<beta<4/7`:

`0 < rho_JF < rho_486 < rho_x < rho_ent < lambda`.

For `4/7<=beta<7/12`:

`0 < rho_x < rho_ent < lambda`.

The exact explicit whole-core residual-band width is

- `(19beta-10)/6` below 4/7;
- `2beta-1` at and above 4/7.

The entropy-inaccessible top width is

`lambda-rho_ent=(16beta-9)/10`.

Representative exact output included:

- beta=113/200: lambda=13/100, G486=3/400, JF=9/1600, rho_x=37/300, rho_ent=63/500;
- beta=4/7: lambda=1/7, rho_x=5/42, rho_ent=9/70;
- beta=23/40: lambda=3/20, rho_x=7/60, rho_ent=13/100;
- beta=7/12 limit: lambda=1/6, rho_x=1/9, rho_ent=2/15.

At the tensor/Route213 crossover the two required prime exponents were checked exactly equal.

## 9. Next-theorem threshold derivation

Route213 hard excess:

`Delta_213=(lambda-rho)/4`.

A physical giant-prime saving `p^(-sigma)` therefore requires

`sigma_213=(lambda-rho)/(4(1/2-rho))`.

Tensor direct threshold:

`eta_tensor=(16beta-9)/(24(1/2-rho))`.

Equating them gives

`rho_x=(3-4beta)/6`.

The common value is

`sigma_x=(16beta-9)/(16beta)`.

Monotonicity:

- eta_tensor increases with rho;
- sigma_213 decreases with rho.

Thus their pointwise lower envelope is maximized at rho_x, proving the minimax threshold quoted in RESULT.

At beta=7/12:

- rho_x=1/9;
- common prime exponent=1/28;
- rho_ent=2/15;
- sigma_213 at rho_ent=1/44;
- Route213 N-deficit at rho_ent=(lambda-rho_ent)/4=1/120.

## 10. Consistency comparison with G485/G487

Only after deriving the Route213 gain formulas, G485 and G487 were read.

G485 independently records the same residual-gain conversion

`eta>(lambda-rho)/(4rho)`

and the same warning that current signed residual theorems do not supply it.

G487 records a different vector-valued Baker square-root-family target. It is compatible with, but not needed for, the G507 minimax derivation.

No discrepancy requiring repair was found.

## 11. Scope/classification decisions

- G486: independently source-checked by G507 and used as the strongest explicit whole-core attachment. G507 is not a blind duplicate, so parent hostile-promotion bookkeeping remains separate.
- Route215: independently exponent/source-interface checked; strict subset of G486.
- G489: algebraic/source interface checked; qualitative/non-effective theorem consequence only because BG delta is unspecified.
- Tensor mechanism is balanced-TypeIII specific and is not silently promoted to an arbitrary grouped-eta_n whole-B theorem.
- Route216 transition collars are kept separate from every rho polygon.
- Fixed adversarial N, complete frequency restoration, inherited zero/principal bookkeeping, exact squarefree signs, and strict margins are preserved.

## 12. Freeze and validation

Final `RESULT.md` SHA-256:

`8dfc0673e0085905653002e1f217a050d9bc55c4e9acfaa8cc33e5f935a0b917`

Freeze actions:

- `RESULT.sha256` written with the final hash;
- `RESULT.md` marked read-only;
- UTF-8 decode: PASS, zero U+FFFD and zero NUL bytes;
- trailing whitespace: zero lines;
- `git diff --check -- outputs/G507`: PASS;
- targeted Local Shell secret scan on `outputs/G507`: no findings.

Final scope before durable completion contains only:

- `RESULT.md`;
- `TRACE.md`;
- `RESULT.sha256`.

The first secret-scan call supplied a `path` argument and the scanner wandered into an unrelated stale `node_modules` tree, producing a filesystem-not-found error. It made no mathematical or scope change. The corrected targeted scan used `cwd=outputs/G507` and passed cleanly.

Durable child completion succeeded:

- `child-spawn-status goldbach-g507-260830 --json` returned an empty unresolved-fence list;
- `child-complete` returned `durable_task_status=completed`;
- completion ref: `sha256:8dfc0673e0085905653002e1f217a050d9bc55c4e9acfaa8cc33e5f935a0b917`.

The frozen RESULT was not modified after hashing.
