# G767 TRACE — residual-parity weight inside Li–Liu

Date: 2026-09-01
Durable child: `goldbach-g767-260901`
Logical session: `s_2a4b24c2c2dcf53c02f53b63`

## 0. Initialization and protocol

- Read `tasks/G767.md` and `00_RESEARCH_PROTOCOL.md` before substantive analysis.
- G767 is not STRICT BLIND. No unfinished sibling output was used as a positive theorem source.
- Read frozen G745 primary-source audit and Route378/Route380 only to locate the exact Li–Liu interface; all Li–Liu statements used positively below were then checked directly in the preserved primary TeX.
- Started a new durable Local Shell logical session in Goal mode and bound it to authoritative child dispatch `goldbach-g767-260901`.
- Fixed one adversarial even `N` throughout. No target averaging was introduced.
- No Lean/lake and no push.
- All G767 writes are under `outputs/G767`.

## 1. Primary source opened directly

Primary source:

Jiamin Li and Jianya Liu, *Theorem `(1+1.9)` on the Goldbach Conjecture*, arXiv:2606.05224v2 (2026).

Preserved source file read directly:

`outputs/G745/sources/li_liu_src/1+1.9v2.tex`

SHA-256 inherited from the frozen source audit and re-used as provenance:

`819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.

Checked the following source locations/labels:

- Theorem `Goldbach1`: definition of Proposition `(1+a)`, `N=p+rq`, `r<=q^(a-1)`, `r=1` or prime, and the quantitative lower bound `D_{1,1.9}>0.0004 C(N)N/log^2N`.
- Proposition `Goldbachbasic`: exact fundamental weight `w(n)` and its case-by-case support classification.
- Proposition `Goldbachweight1`: the 12-term weighted inequality used for the unconditional `a=1.9` result.
- Section `Proof of Theorem Goldbach1`: parameters `alpha=4/53`, `beta=4/33`, `gamma=3/11`, `tau=9/19-epsilon`.
- Completion of Theorem `Goldbach1`: final numerical lower bound `4D>=0.00172 C(N)N/log^2N`.
- Definition of well-factorable coefficients and Lemma `WuWF`.
- Lemma `Sieve-WF`: well-factorable Rosser–Iwaniec sieve and its `z<=Q^(1/2)` condition.
- Lemma `Wu-level`: unconditional piecewise well-factorable levels; maximum exponent is `3/5`.
- Lemma `Fouvry-new`: level `X^{5(1-nu)/9-epsilon}`, hence at most `5/9`.
- Lemma `Fouvry-level`: almost-well-factorable auxiliary factor and conditions (C.1), (C.2), (C.3).

## 2. Exact branch decomposition

Defined:

- `P(N)` = Li–Liu representations with residual `r=1`;
- `S(N)` = Li–Liu representations with residual `r` prime.

The semiprime orientation is unique: if `r,q>1` are prime and `r<=q^(9/10)`, then `r<q`; swapping fails and `r=q` fails. Thus no multiplicity correction is needed.

Therefore `D=P+S` exactly.

On residual support `{1, prime}`, both Möbius and Liouville have values `+1` at 1 and `-1` at a prime. Defining

`J_r=sum lambda(r)`

over the exact Li–Liu representation support gives

`J_r=P-S`, hence

`P=(D+J_r)/2`, `S=(D-J_r)/2`.

This immediately gives the sufficient target

`J_r >= -0.0004 C(N)N/log^2N`,

because Li–Liu have the strict inequality `D>0.0004 ...`.

This is the cleanest exact answer to the task's request for a residual parity weight. It is algebraically strong enough to compare to the published positive lower bound, but the new one-sided bound itself is open.

## 3. Divisor-sum and logarithmic selectors

Recorded the universal identity

`1_{r=1}=sum_{d|r} mu(d)`.

On the fundamental Li–Liu semiprime support `r<N^tau`, it can be truncated at `R=N^tau`:

`1_{r=1}=sum_{d|r,d<R} mu(d)`.

Also recorded the exact support identity

`1_{r=1}=1-Lambda(r)/log r`

with the quotient term defined as zero at `r=1`.

These are exact, but each is simply a different representation of the same parity subtraction.

## 4. Exact selector on Li–Liu's own `w(n)` support

Read Proposition `Goldbachbasic` directly. Its weight is

`w(n)=1_{P^-(n)>=N^alpha}`
`     -1_{Omega(n)=2}1_{P^-(n)>=N^tau}`
`     +1_{Omega(n)>=3}1_{P^-(n)>=N^tau}`
`     -1_{Omega(n)>=3}1_{P^-(n)>=N^alpha}`.

The paper proves exactly that `w(n)=1` iff either:

- `n` is prime; or
- `n=rq` with primes `N^alpha<=r<N^tau` and `q>epsilon N^(1-tau)`.

Set

`kappa_R(n)=sum_{d|n,d<R} mu(d)`, `R=N^tau`.

On the `w=1` support:

- prime `n>epsilon N>R` gives `kappa=1`;
- semiprime `rq` has `r<R`, and for large N `q>epsilon N^(1-tau)>N^tau=R` because `1-2tau=1/19+2epsilon>0`; hence only divisors `1,r` are below R and `kappa=0`.

Therefore

`P_A=sum_{n in A} w(n) kappa_R(n)`

is an exact identity literally inside Li–Liu's support.

Equivalent Liouville form:

`P_A=(1/2) sum w(n)(1-lambda(n))`,

since lambda(prime)=-1 and lambda(semiprime)=+1.

## 5. Sign audit: why the selector cannot simply be pushed backward

Checked the selector away from final support. If `p1,p2<R` and `p1p2>R`, then

`kappa_R(p1p2)=1-mu-sign contributions = 1-1-1=-1`.

Thus `kappa_R` is not nonnegative on intermediate Buchstab cells.

This matters because Li–Liu's weighted-sieve proof repeatedly drops nonnegative terms and substitutes upper/lower sieve bounds. The final fact that `kappa_R` is 0/1 on the already classified `w=1` support does not justify multiplying earlier inequalities by it. That would reuse parity information after positivity and can reverse inequality steps.

This is the first rigorous no-go: exact selector exists, but it is not a monotone refinement of the published inequality chain.

## 6. Uniqueness of divisor-kernel prime coefficients

Proved a small exact lemma.

If `K(r)=sum_{d|r} a(d)`, `K(1)=1`, and `K(p)=0` for all relevant residual primes, then

- `a(1)=1`;
- `0=K(p)=a(1)+a(p)` implies `a(p)=-1` for every such prime.

Therefore no alternative exact truncated divisor kernel can avoid a full negative coefficient on every residual prime. Composite kernel coefficients are irrelevant to this forced prime-level sign.

## 7. Direct well-factorability support barrier

Audited Li–Liu's definition of well-factorable level `Q`: for every factorization `Q=Q1Q2`, the coefficient must be a Dirichlet convolution of functions supported below `Q1` and `Q2`.

Choose balanced `Q1=Q2=sqrt(Q)`. At any prime `p>=sqrt(Q)`, both factor functions vanish at p, and their convolution at p is therefore zero.

An exact residual divisor selector instead requires coefficient `-1` on each relevant residual prime up to `R=N^tau`.

Hence a **literal realization of the selector itself as a well-factorable modulus coefficient** needs, at exponent level, `sqrt(Q)` to reach R, i.e.

`Q>=R^(2-o(1))=N^(18/19-o(1))`.

For the actual unconditional parameters `tau=9/19-epsilon`, this is far above the maximum `3/5` exponent displayed in Li–Liu's `Wu-level` theorem; the exponent gap is

`18/19-3/5=33/95`.

The same `R^2` requirement is visible in `Sieve-WF` through `z<=Q^(1/2)`.

Important scope correction made before final RESULT: this is **not** claimed as a universal no-go for every possible rearrangement. It rules out the direct implementation in which the exact parity divisor kernel itself is expected to remain in the existing well-factorable coefficient class.

Also checked Lemma `WuWF`. A generic auxiliary arithmetic factor can be convolved with a well-factorable coefficient at a multiplied level. This does not make the literal product `w(n)kappa_R(n)` automatically legal: multiplying two divisor sums produces overlap/lcm structure rather than the same simple Dirichlet convolution, and using a full residual factor still consumes a very large level. I therefore did not overstate the balanced-support argument beyond the direct-selector implementation.

## 8. Almost-well-factorable auxiliary-factor test

Li–Liu Lemma `Fouvry-level` has three source conditions. Treating the physical residual range as an auxiliary support `Q2=R=N^(9/19-o(1))` at `X~N` gives:

- (C.1): `Q2<=Q1` implies `Q1Q2>=R^2=N^(18/19-o)`, violating `<=N^(4/7-epsilon)`;
- (C.2): even with `Q1=1`, `Q2^6=N^(54/19-o)>N^2`, violating its condition;
- (C.3): the favorable `xi=Lambda` case explicitly needs `Q2<=N^(1/3-epsilon)`, below the full `9/19` range.

Thus the paper's own almost-well-factorable auxiliary-factor theorem also does not carry a full-range residual parity/logarithmic selector as a free extra factor.

This check is source-interface-specific, not a claim against all future prime-variable dispersion or switching arguments.

## 9. Partial cutoff observation

For `R0=N^rho`, the truncated residual divisor selector has value:

- 1 at `r=1`;
- 0 at prime `r<R0`;
- 1 at prime `r>=R0`.

Thus it peels a lower residual-prime segment exactly.

The direct `R0^2` level heuristic/interface test reaches at best `rho<=3/10` under the published `3/5` ceiling, while the special `Lambda` auxiliary clause naturally stops near `1/3`.

This suggests focusing future new technology on an upper residual collar around `[N^(1/3),N^(9/19)]`, but G767 does not claim that the published inequality ledger already yields a positive prime count after such peeling.

## 10. Finite diagnostic

Created `selector_diagnostic.py` and captured `selector_diagnostic.txt`.

The script checks:

- `kappa_R(prime above R)=1`;
- `kappa_R(rq)=0` for certificate shape `r<R<q`;
- negative intermediate-support example `kappa_100(83*89)=-1`;
- finite balanced-WF support witness at `Q=10000`.

Output ends `SELECTOR_DIAGNOSTIC=PASS`.

Hashes:

- script: `d59525ac3fa9d7d323ce31ade117d3211db94f1c53ac3f25bd496d298aab8e7e`;
- output: `3a1551d0bf542f795686deca9b7f1cb12b1a80c8a3c89d228ea429a3d4605279`.

Finite checks are diagnostic only.

## 11. Final mathematical classification before freeze

- Li–Liu `(1+1.9)` lower bound: `literature`, direct primary-source read.
- Branch decomposition and residual Liouville/Möbius identity: `proved_lemma`.
- Certificate-local truncated Möbius selector: `proved_lemma`.
- Sign failure on intermediate support: `proved_lemma`.
- Forced prime coefficient of every exact divisor selector: `proved_lemma`.
- Direct WF-selector `18/19` wall: `proved_lemma`, with explicit scope guardrail.
- Full-range `Fouvry-level` auxiliary-factor mismatch: `proved theorem-interface check`.
- One-sided residual correlation needed for Goldbach: `open theorem target`.
- Goldbach: `OPEN`.

Next step for parent/integrator: either attack the exact fixed-target correlation `J_r`, or rebuild the Li–Liu weighted inequality with a partial residual selector and isolate the remaining upper residual collar before positivity.

## 12. Freeze and validation

- Final `RESULT.md` SHA-256: `96b38a0b38b23e55d5b91465697f3bb432f8908effa6799b3b071cfecff6d8e3`.
- `RESULT.md` was set read-only before `RESULT.sha256` was written.
- UTF-8/trailing-whitespace validation passed on all authored text files before freeze.
- Scoped Git status shows only the untracked `outputs/G767/` tree for this child; no shared file was edited.
- Native secret scan returned no findings before freeze; a final scan is run after sidecar creation.
- Durable completion uses the frozen result hash as its completion reference.
