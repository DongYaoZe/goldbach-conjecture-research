# G910 TRACE — strict-blind beta=4/7 U1 endpoint derivation

Date: 2026-09-01
Durable child: `goldbach-g910-260901`
Logical session: `s_18e6615d05ad75fc882cfb5e`

## Fence and protocol

Task fence followed literally: before the provisional endpoint derivation I did **not** read G817, G859, Route409, or any derivative of those artifacts. They were not used at any later stage either. No target averaging was introduced. No Lean/lake command was used. No push was performed. All writes are under `outputs/G910`.

The task asks for a strict-blind reconstruction from certified equality geometry and primary Irving/Fouvry--Shparlinski sources, with exact one-count/sign chronology and explicit endpoint logarithms.

## T01 — protocol / task

Read:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G910.md`, SHA-256 `6166eaeac795e435dfe29c0212b820d3846a82504b72bc00f97aa1dcc644de54`;
- `tasks/G910_PROMPT.txt`, SHA-256 `61bcd97725f5a18f7d02d9beff6d21de48856036be6c92b13e75acac8122fc3a`.

Bound the LWS child to logical session `s_18e6615d05ad75fc882cfb5e`.

## T02 — certified equality geometry and restoration

Read hostile-certified project inputs:

- Route253, SHA `43e2a30fb44228aff8979aff6e4cc87e8f4a06928d5aa394546b524bb478c089`;
- Route291, SHA `d6eba859159655b9aef5df38c9c175a18a751f3367aa1fc9422dc906f17a18e2`;
- Route301, SHA `a4ab7bbfc7d9932fccb6975177ac4d176247ec023b1a7c6227792cc0123ebf38`;
- Route315, SHA `73d4847ae3a323cfbe8817df592141ecb0aaa50471918bb4343cd3adf4ba9141`;
- Route335, SHA `23fbb678664406a11e56480769496c16910031e36268b59924e23c53cff0ae25`;
- G627, G603, G583, G605 and G673 for the exact fixed-log / hard-prime / root-number chronology.

At `beta=4/7` obtained exactly

`P=N^(4/7)`, `H=N^(1/14)`, `R=N^(1/7)`, `G=N^(5/14)`, `Q0=N^(1/2)`, `RG=Q0`.

Route291 gives prescribed-seven-window weighted one-count mass

`sum_{r in R_7}|a_r| <= R L^(-7+o(1))`.

Route301 gives a conservative complete **linear** restoration budget `L^3`: one Route125 lift logarithm plus two global arithmetic dyads; the concrete Abel/smooth/frequency/gcd restoration adds no further fixed logarithmic exponent.

Route335/G673 gives the exact principal-centered reciprocal kernel

`K_n(x)=e_n(-Nx)+1/(n-1)`

and no free root-number logarithm.

## T03 — primary Irving audit

Read cached primary TeX

`outputs/G483/sources/irving-src/kloost_paper2.tex`,
SHA `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Directly checked:

1. fixed-numerator Type II
   `sum_{q~Q}|W_{a,q}| << (1+a/(LMQ))^(1/2)(Q L M^(1/2)+Q^(1/2)L^(5/4)M^(3/2))(aQ)^eps`;
2. Type I with literal long coefficient `1`:
   `(LM+Q^(3/2)L)(aQ)^eps`;
3. Vaughan reduction with `U=V<=x^(1/3)`, Type I `L<=U`, Type II `U<=L<=x/U`, with overlap Type I promoted to Type II;
4. proof-level requirement that the pair coefficient be independent of the running modulus before Cauchy in that modulus.

Current arXiv metadata for arXiv:1301.6372 was checked on 2026-09-01; the paper remains live and no withdrawal/correction notice surfaced.

## T04 — primary Fouvry--Shparlinski audit

Read cached primary text

`outputs/G687/fs2011.txt`,
SHA `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

Directly checked Lemma 2.1. Its incomplete reciprocal/Kloosterman remainder displays the factor

`tau(c) tau((b,c)) log(2c) c^(1/2)`

rather than hiding it in `c^eps`. The lemma is uniform for arbitrary interval endpoints. Also checked the paper's explicit Vaughan decomposition and divisor-weight chronology.

The current IM PAN publication page for Acta Arithmetica 150 (2011), 285--314, DOI `10.4064/aa150-3-5`, was checked on 2026-09-01; no correction/withdrawal notice surfaced.

## T05 — initial Vaughan endpoint reconstruction

Using the G721/G747 scale algebra only after independently checking the primary source, recovered the direct Type-II exponents for `L1=N^theta`, `M1=N^(1/2-theta)`:

`E1=beta+1/4+theta/2`,
`E2=beta/2+3/4-theta/4`.

At the physical endpoint `theta=lambda=1/7`:

`E1=25/28`, `E2=1`.

For a genuine Vaughan Type-I small factor `d<=U`, the dangerous exponent is `P^(3/2) R U`. At `beta=4/7`, `P^(3/2)R=N`, so every fixed `U=N^eta` gives `N^(1+eta)`. Thus any endpoint Vaughan opening must be logarithmic/subpower, exactly as G747 warned.

At this stage I provisionally explored `U=(log N)^A` and explicit source logs.

## T06 — correction to the provisional prime-to-Lambda ledger

A provisional thought treated the giant-prime conversion `1_p = Lambda(p)/log p` as if its `1/log G` were an independent saving everywhere. This is not valid globally: Vaughan pieces carrying a `log m` or `Lambda` coefficient can spend that factor. I explicitly discarded that optimistic bookkeeping and did not use it in the final proof.

This correction motivates a cleaner endpoint strategy: do not open the giant prime by Vaughan at all if the direct physical Type-II interface is legal.

## T07 — G747 modulus blocker and allowed pre-fence repair G815

Read G747 RESULT, SHA `aeb72105248476edf0e7797958b521a4145756a0c97fca6692184ef8b71fa371`. G747 correctly shows that an arbitrary `n`-dependent equality weight cannot be fed into Irving.

Then read **G815 only** (allowed by the G910 fence; it is before the forbidden G817/G859 branch), RESULT SHA
`1f1eefde0135d60fc54cc808a6537a4d8d8335046310532979dcaa3cb2b80099`.

G815 proves the missing one-copy equality-specific separation:

- deterministic one-count is independent of hard `n`;
- `(n,rp)=1` is automatic on the physical scales;
- `n|Nh` forces the target-exceptional layer `n|N`;
- root-number arithmetic has already been reassembled into the explicit reciprocal kernel;
- hard `n` is reassembled to a genuine prime/von-Mangoldt family;
- the remaining `n` dependence outside the reciprocal phase is smooth/local and admits exact multidimensional Abel/Stieltjes separation;
- each Stieltjes atom leaves only an interval restriction in `n`, with an `n`-independent joint physical pair array;
- total smooth projective variation is `O(1)` at fixed-log level in the concrete G583/G603 normalization after the already-certified lift.

I independently specialized G815's Abel lemma to the **unopened physical pair `(r,p)`**. No Vaughan factor is required for the separation argument: it is the same exact one-copy packet with `s=1`, and the arithmetic inventory is simpler.

## T08 — endpoint optimization: direct physical Type II

The decisive observation is that at `beta=4/7` the endpoint optimum is to avoid Vaughan's Type-I branch entirely.

After G815 separation, for fixed material `h` and one Stieltjes atom, the theorem-facing critical packet has the schematic normalized form

`sum_{n~P, prime} log n * sum_{r in R_7} a_r * sum_{p~G, prime} b_{r,p} e_n(-Nh overline{rp})`,

with the joint `(r,p)` coefficient independent of `n`, fixed one-count, and normalized fixed-depth coefficient size `L^(o(1))`. Smooth/log macroscopic restoration is charged later by Route301.

Irving Type II accepts the prime indicator in the long variable as a bounded coefficient. Therefore no giant-prime `Lambda` replacement and no giant-prime Vaughan identity are needed.

## T09 — explicit critical branch replay

For fixed `r`, define

`F_r(n)=sum_{p~G, prime} b_{r,p} e_n(-Nh overline{rp})`.

Use the actual hard prime/von-Mangoldt weight rather than enlarging it prematurely:

`sum_{n prime~P} log n |F_r(n)|`
`<= (sum log n)^(1/2) (sum log n |F_r(n)|^2)^(1/2)`
`<= P^(1/2) L^(1/2) (sum_{n~P}|F_r(n)|^2)^(1/2)`

by Chebyshev and `log n<=L`. This is a legal weighted outer Cauchy; after the second inequality the `n` sum is unweighted, so Irving/Fouvry--Shparlinski applies. Hard smooth interval atoms are handled identically.

Expand the unweighted square in `p_1,p_2`.

### Diagonal

The diagonal gives, after the hard weighted-Cauchy factor and summing the prescribed residual mass, power

`P R G^(1/2)`

with exponent

`beta+lambda+nu/2=25/28<1`.

Hence it is fixed-power negligible regardless of finite logs.

### Off-diagonal square-root/completion branch

For `p_1 != p_2`, additive reciprocity produces the Fouvry--Shparlinski interval sum with completion modulus

`c=r p_1 p_2`

and numerator proportional to

`b=Nh(p_1-p_2)`.

On the prescribed-seven-window support, `tau(r)=2^7`. Also `p_i` cannot divide `p_1-p_2`; since `p_i>h`, any `p_i|Nh` lies in the fixed-target exceptional family `p_i|N`, containing only `O(1)` giant primes and treated separately. Thus away from that fixed-power/sparse exceptional family,

`tau(c) tau((b,c)) = O_J(1)`.

Fouvry--Shparlinski Lemma 2.1 therefore gives the critical off-diagonal interval bound

`O_J(c^(1/2) L)`

with exactly one explicit completion logarithm and no `N^eps`.

The number of prime pairs is `O(G^2/L^2)`. Hence for fixed `r`, the unweighted second-moment critical contribution is

`R^(1/2) G^3 L^(-1+o(1))`.

Multiplying by the weighted-hard-modulus Cauchy factor `P L` inside the square and taking the square root gives

`P^(1/2) R^(1/4) G^(3/2) L^(o(1))`.

Now sum the residual by its deterministic one-count l1 mass `R L^(-7+o(1))`:

`P^(1/2) R^(5/4) G^(3/2) L^(-7+o(1))`.

The equality geometry gives the exact power identity

`beta/2 + 5 lambda/4 + 3 nu/2 = 1`.

Therefore the raw critical physical endpoint is

`N L^(-7+o(1))`.

The other Irving/F-S branch is the fixed-power `E1=25/28` branch and is harmless.

## T10 — fixed-log interpretation

The same critical calculation can be presented as a fixed-log ledger:

- prescribed seven-window residual density: `-7`;
- hard `Lambda(n)` weighted-Cauchy norm: `+1/2`;
- explicit F-S completion `log c`, after square root: `+1/2`;
- two giant-prime indicators in the second moment, after square root: `-1`;
- net theorem-facing source log: `0`.

Then Route301 full linear restoration costs at most `+3`, while G815/G583/G603 Abel/smooth/frequency/gcd separation costs `0` additional fixed exponent.

Final endpoint exponent:

`-7 + 1/2 + 1/2 -1 +3 = -4`.

So

`U_eq,J=7,beta=4/7 << N L^(-4+o(1)) + fixed-power-small terms`.

This is strictly `o(N/L)`.

## T11 — sign / one-count chronology

- Fixed adversarial even target `N`; no target averaging.
- The physical residual sign `mu(r)` is retained until Irving's opening triangle over the residual variable. After that positivity step only the **support/l1 density** of the prescribed residual is used; no Möbius sign is reused.
- Root numbers are already exactly reassembled into the centered reciprocal kernel; no later root-number saving is claimed.
- Deterministic prescribed-window one-count is preserved exactly; no representation multiplicity is introduced.
- Hard-prime `Lambda` weight is handled before dropping to the unweighted interval second moment; it is not silently replaced by unweighted prime cardinality.

## T12 — comparison-only G772 after independent derivation

Only after the endpoint-positive mechanism had been independently derived, G772 was read as **candidate comparison evidence**, not as a proof input. G772 also found an endpoint deletion by a logarithmic Vaughan balance, but its Type-I discussion credits a cancellation between the completion logarithm and an unweighted prime-modulus count. The maintained equality hard family is naturally `Lambda(n)`, so G910 instead charges the rigorous `+1/2` weighted-Cauchy norm and avoids Type I altogether. No G772 conclusion is imported.

## T13 — diagnostics

Created `CHECKER.py`. Exact rational checks verify:

- `lambda=1/7`, `nu=5/14`;
- direct Type-II `E1=25/28`, `E2=1`;
- critical off-diagonal physical power exactly `1`;
- diagonal exponent `25/28`;
- Type-I limiting frontier exactly `1` at `beta=4/7`;
- final restored fixed-log exponent `-4`.

`CHECKER.txt` ends with `G910_DIAGNOSTICS_PASSED`.

## Final G910 status

The strict-blind endpoint derivation proves the deterministic prescribed-seven-window U1 equality component at exactly `beta=4/7` is

`O(N (log N)^(-4+o(1))) + O(N^(1-c)(log N)^C)`

for some fixed `c>0`, hence `o(N/log N)`.

The key optimization is architectural: **do not Vaughan-open the giant prime at the endpoint**. G815's repaired modulus separation makes the original physical `(r,p)` pair a legal Irving Type-II packet, and the explicit prime-density/completion/hard-Lambda logs cancel before the certified `L^3` restoration.

This is only the prescribed-seven-window component. It is not unrestricted `Omega(r)=7`, not whole U1, and not Goldbach.

Goldbach remains OPEN.

## T14 — final verification / freeze

Final checker rerun: `G910_DIAGNOSTICS_PASSED`.

Task-owned file scope at freeze is `outputs/G910/`; `git status --short -- outputs/G910` reports only the task directory and `git diff --check -- outputs/G910` reports no whitespace error.

Secret scan on `outputs/G910`: no findings.

`RESULT.md` was set read-only and frozen with SHA-256

`1b6d8f174290fe0ecb4f0acbaaa81c055913798cbac751a8af698f348217c03c`.

The manifest is `outputs/G910/RESULT.sha256`. Durable child completion and logical-session finish follow this trace update.
