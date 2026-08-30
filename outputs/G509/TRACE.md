# G509 TRACE — Route205 factorization transition collar audit

Date: 2026-08-31  
Durable child: `goldbach-g509-260830`  
Logical session: `s_52d203473cf685e010c33b2e`  
Goal-mode run: `r_8bc5de5ddb452d7aa9ae4c1d`

## 0. Durable setup and scope

The user supplied the short continuation key `G509`; the corresponding project packet is `tasks/G509.md`.

A fresh Local Shell logical session was started in Goal mode. The initially inferred date-suffix child id `goldbach-g509-260831` was not present in the LWS registry. No mutation followed that failed lookup. The existing durable child was then verified by a successful bind using the established batch id

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g509-260830 --session-id s_52d203473cf685e010c33b2e
```

which returned

`goldbach-g509-260830 session=s_52d203473cf685e010c33b2e`.

Project-write discipline:

- only `outputs/G509/`;
- preserve `TRACE.md` and `RESULT.md`;
- no Lean/lake;
- no push;
- fixed adversarial `N` throughout;
- freeze final RESULT read-only, write `RESULT.sha256`, scope validate, durable-complete.

## 1. Task packet and protocol

`tasks/G509.md` is UTF-8 with BOM and unusual CR bytes; the generic text reader classified it as binary. It was read safely from bytes using Python `utf-8-sig` decoding without modification.

Task target:

- attack Route205 factorization transition collars;
- derive exact anatomy when every admissible factorization divisor is near `lambda` or `nu`;
- test Route214 joint Fourier, tensor CRT, second selectors, smooth-number anatomy, and a logarithmic Irving refinement;
- either delete a genuine subpower/log collar or isolate the sharpest next theorem;
- keep equality lines and `N^epsilon` uniformity honest.

Protocol read directly: `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

## 2. Project sources read

Core factorable-modulus theorem:

- `synthesis/PARENT_ROUTE_205_factorable_modulus_Irving_candidate.md`, current SHA-256 `3178364aef9fd62da2f2e5dba5c7b01dcb081b6bba441c4d52023b21c389a5d6`.

Integrated transition warning:

- `synthesis/PARENT_ROUTE_216_integrated_residual_free_U1_after_Route205.md`, SHA-256 `d1c1d41cd3aa5a4b2acc9bc5d600fa11893e6708425b0b6819dd6032409fdff9`.

Giant-prime residual deficit:

- `synthesis/PARENT_ROUTE_213_main_giant_prime_tiny_residual_deficit_map.md`, SHA-256 `27d258e8bef74d3d51aee927c6ae5d85c900b9e50425516dbe3ee24e19cd3e20`.

Joint-Fourier comparison:

- `synthesis/PARENT_ROUTE_214_candidate_I30_joint_fourier_extension.md`, SHA-256 `149164b55f18c343db7a287bc6040cc3d73e5c829d39a7628a43903b9d34194f`.

Previous transition audit:

- `outputs/G488/RESULT.md`, SHA-256 `9d4d220e0c1877a12840b129b269dc278ba1c79f5e973190d8cdba7af221479c`.

Tensor CRT:

- `outputs/G489/RESULT.md`, SHA-256 `2c8b9b153b5de72f4830d9e46f392fb26f821a7162ce1ff6b124890a0490ac84`.

Route214 source duplicate:

- `outputs/G501/RESULT.md`, SHA-256 `0273e0ffc5aba86f29a02469319c53519c796c349a4f13c2abc8295562797ddf`.

Full Vaughan integration / grouped coefficient:

- `outputs/G484/RESULT.md`, SHA-256 `f72713219939ecde20ae0f505fb4fe4473541bede8e0f5cb47dbf62903a5c17e`.

Adjacent G506--G511 task packets were decoded only to avoid duplicating sibling work. In particular G508 attacks the residual band below the transition core, while G510 audits explicit Bourgain--Garaev constants; G509 remains confined to Route205 collars.

## 3. Primary Irving source audit

Primary cached text:

`outputs/G483/sources/irving1301.6372.txt`

SHA-256:

`2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.

Read directly:

- Lemma 2.1 and its proof note about `phi` and divisor-function insertion;
- Lemma 2.3;
- Lemma 3.1;
- Lemma 3.2 and full proof pp. 6--9.

Important proof facts recorded independently:

1. Lemma 3.2 first fixes one reciprocal variable and Cauchys the modulus/other-factor sum.
2. After expansion, arbitrary bounded pair coefficients are used only through products of modulus <=1; this is the already-certified Route205 pair-mask extension.
3. The short Kloosterman step is where a standard divisor/phi `epsilon` loss enters.
4. The off-diagonal gcd sum uses `sum_{h<=H}(h,n)<=H tau(n)` and then a pointwise divisor bound.
5. The final factorization `a=uvc` is used only to remove coefficient support not coprime to the numerator.
6. On the primitive Route205 packet both reciprocal factors divide the primitive physical modulus, so the final numerator-coprimality factorization is unnecessary.

This opened the possibility of replacing the remaining pointwise divisor losses by average divisor moments once the exact collar anatomy is known.

## 4. Exact Route205 geometry

Write

`lambda=2 beta-1`,
`nu=3/2-2 beta=1/2-lambda`.

For strict `9/16<beta<7/12`:

`lambda>0`,
`nu>2 lambda`,
`lambda+nu=1/2`.

The fixed-margin Route205 theorem controls any factorization divisor exponent

`lambda<theta<nu`.

G488 had already established the exact critical slopes

`1-E2=(theta-lambda)/4`,
`1-E1=(nu-theta)/2`,

and showed the printed `N^epsilon` theorem cannot be pushed to a moving polylog collar by choosing `epsilon=epsilon(N)`.

## 5. New exact collar anatomy proof

Let `w=o(1)` satisfy eventually

`3w<min(nu-lambda,nu-2lambda)`.

Assume `q` has a central divisor but no central divisor outside the endpoint `w` collars. Complement if necessary and choose

`d|q`, `log_N d=lambda+e`, `0<=e<=w`.

Let `b=q/d`, exponent `nu-e`.

For a prime `t|b` of exponent `sigma`, the divisor `dt` has exponent `lambda+e+sigma`. Therefore no prime of `b` can have

`w-e < sigma < nu-lambda-w-e`.

Classify primes of `b` as:

- small: `sigma<=w-e`;
- large: `sigma>=nu-lambda-w-e`.

If the total small-prime exponent exceeded `w-e`, first crossing among small primes would give a divisor `c` with exponent in `(w-e,2(w-e)]`; then `dc` lies in the forbidden fixed interior because `3w<nu-lambda`. Hence the total small exponent is at most `w-e`.

At least one large prime is needed because `b` has exponent `nu-e`. Two large primes are impossible because

`2(nu-lambda-w-e)>nu-e`

from `nu>2lambda` and the chosen small `w`.

Thus exactly one large prime `p` occurs. If `s` is the small-prime product and `r=ds`, then

`q=pr`,
`lambda<=log_N r<=lambda+w`,
`nu-w<=log_Np<=nu`.

The converse was checked directly: for any such `q=pr`, divisors `c|r` can only enter the lower collar, while `pc< N^nu` implies `log_N c<rho-lambda<=w`, hence `pc` lies in the upper collar. No internal condition on `r` is required.

This proves exact equivalence, modulo the absorbed dyadic `O(1/log N)` uncertainty.

## 6. Finite sanity checks

Exact rational identities were checked for representative strict beta values:

- `nu>2lambda`;
- `lambda-rho_ent=(16beta-9)/10>0`;
- `nu-(2/3)(beta+lambda)=13/6-4beta<0`.

A first attempt to exhaust all discretized exponent compositions used a combinatorially explosive generator and hit the Local Shell 67-second timeout. It wrote no file and produced no evidence used in the result.

A replacement random finite check sampled 20,000 exponent compositions at

`beta=23/40`, `w=1/100`.

Among them 390 satisfied the transition-collar condition. Every one contained a prime-factor exponent in `[nu-w,nu]` with complementary exponent in `[lambda,lambda+w]`; no counterexample to the analytic anatomy lemma was found.

The finite check is supplementary only.

## 7. Prime-sensitive Irving refinement

On the exact transition anatomy write

`R=N^rho`, `G=N^(1/2-rho)` with the `G` variable prime, and let the grouped asymmetric-Vaughan Irving modulus have scale `P=N^beta`.

The critical source term in ordinary Lemma 3.2 is

`P^(1/2) R^(5/4) G^(3/2)`.

### Prime gain

After Cauchy and expansion, the source square-root Kloosterman contribution sums over pairs `(p1,p2)` of primes. Their cardinality is `O(G^2/log^2G)`, so after the final square root the critical term gains `1/log G`.

The diagonal term gains `1/sqrt(log G)` and remains fixed-power below one throughout the transition collar.

The gcd term is also noncritical: for distinct primes and primitive numerator,

`(A(p1-p2), r p1 p2)=(p1-p2,r)`.

A crude prime-pair count gives at least one prime-density log in this term, but its power is already below the critical source term, so no delicate prime-pair theorem is needed.

### Replacing pointwise divisor losses by average moments

All remaining fixed-order divisor factors occur on variables actually summed in the proof.

Use standard fixed-moment estimates

`sum_{n<=x} tau_k(n)^j << x log^C x`.

The grouped Vaughan coefficient obeys

`|eta_n|<=tau_3(n) log^B N`.

In the first modulus Cauchy step its squared mean is therefore `P log^C N`, not `P*N^epsilon`.

For the reciprocal factor `r`, the incomplete-Kloosterman divisor factors and the gcd-sum divisor factors have fixed moments and similarly cost only log powers after the positive sums are interchanged/enlarged. The prime factors contribute only bounded divisor multiplicity.

No `epsilon(N)` is chosen; the proof is rerun with explicit average divisor factors. Collecting the finitely many losses gives one constant `C0` and the estimate written as (4) in RESULT.md.

## 8. Collar consequence

Let

`delta=rho-lambda`, `Z=N^delta`.

The critical Route205 exponent is

`E2=1-delta/4`.

The prime-sensitive Irving term supplies `1/log G~1/log N`. Route125's physical logarithmic lift supplies one `+log N`; these cancel. All remaining finite decomposition and divisor-moment losses are included in `(log N)^C0`.

Hence the complete collar packet obeys

`T_delta << N Z^(-1/4) log^C0 N + N^(1-c_beta)`.

It is `o(N/log N)` when

`Z^(1/4)/log^(C0+1)N -> infinity`.

For example `Z>=log^C1 N`, `C1=4(C0+2)`, is sufficient.

This reaches exponent distance `O(loglog N/log N)`, a genuine polylog collar, and strictly improves G488's `1/loglog N` proof-level shoulder.

## 9. Requested mechanism tests

### Route214 joint Fourier

Taking cofactor `r`, theorem modulus `n~N^beta`, and prime `p~N^(1/2-rho)` leads after the Route214 transform to modulus scale `N^(beta+rho)`. The direct Irving prime theorem needs

`1/2-rho >= (2/3)(beta+rho)`.

At `rho=lambda`, the margin is

`13/6-4beta<0`

throughout the target strip. Thus the literal direct prime-theorem route is not source-legal on the transition collar.

A re-Vaughan / Lemma-3.2 version recreates the existing critical Type-II architecture and does not yield a new collar gain.

### Tensor CRT

G489 full tensor source entropy permits

`rho<(4beta-1)/10`.

At the transition,

`lambda-(4beta-1)/10=(16beta-9)/10>0`.

For fixed beta margin this is a fixed positive gap, so tensor CRT cannot approach `rho=lambda+o(1)`. Partial splitting is only a factorable-r component.

### Second selector

The exact converse anatomy allows `r` prime, so there need not be any second nontrivial divisor.

### Smooth numbers

Again `r` can be prime. Smooth-number estimates may delete a selected smooth-r subfamily but are not a whole-collar mechanism.

## 10. Equality and theorem target

At exact equality:

`q=pr`, `p~N^nu` prime, `r~N^lambda` arbitrary squarefree.

The forced prime density cancels the Route125 lift log but leaves an N-scale critical branch. A second independent logarithmic saving is still required for the `o(N/log N)` target.

Even the semiprime extremizer `r=ell` prime naturally reaches only the borderline `O(N/log N)` after counting both prime densities and restoring the lift.

The clean post-restoration target recorded in RESULT is

`T_inner(Z) << N Z^(-1/4) / log^(1+eta) N`

uniformly for bounded-polylog `Z`. This would close equality as well as the remaining innermost collar.

Potential sources of that final log must act before coefficient-blind Cauchy destroys `mu(r)`: signed reciprocal Mobius cancellation, centered prime×cofactor dispersion, or a genuinely log-saving epsilon-free Irving refinement.

## 11. Research classification

Proved in G509:

- exact transition-collar iff anatomy `q=p r` with unique prime `p` near `nu` and arbitrary cofactor `r` near `lambda`;
- converse showing no hidden second-factor structure is forced;
- prime-sensitive proof-level Irving refinement with finite polylog overhead;
- deletion criterion for a genuine polylog multiplicative collar;
- fixed tensor-entropy no-match at the transition;
- direct Route214/Irving-prime source-range no-match;
- prime-r hostile extremizer against second selector/smoothness;
- exact remaining logarithmic theorem target.

Not proved / not claimed:

- exact equality-line deletion;
- all bounded-polylog transition moduli;
- moving beta to `7/12` or `9/16` without fixed compact margins;
- a signed reciprocal-Mobius theorem supplying the final logarithm;
- Goldbach.

No Lean/lake command was run. No push was performed.
