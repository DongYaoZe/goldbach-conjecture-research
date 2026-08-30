# G214 TRACE — giant-prime/cofactor Möbius recombination

Date: 2026-08-30
Durable child task: `goldbach-g214-260830`
Durable logical session: `s_832f7505ad498f755c97edeb`
Logical run: `r_3e7b4e18a58a4e204d59d506`
Mode: Goal
Ownership: only `outputs/G214` in the Goldbach workspace.
Restrictions observed: no Lean/lake; no push.

## 0. Session and task binding

Started a NEW Local Shell durable logical session, then bound it from the LWS repository with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g214-260830 --session-id s_832f7505ad498f755c97edeb
```

Binding returned:

```text
goldbach-g214-260830 session=s_832f7505ad498f755c97edeb
```

The Goal plan was registered before research work.

## 1. Governing/task/project sources read independently

Read:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G214.md`
- `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`
- `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`
- `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`
- `synthesis/PARENT_ROUTE_098_balanced_semiprime_residual.md`
- `outputs/G183/RESULT.md`
- `outputs/G196/RESULT.md`
- `outputs/G197/RESULT.md`

Relevant project facts rechecked rather than assumed:

1. Route086 gives the globally exact identity `Lambda = mu * log` inside the symmetric `ab+cd=N` coordinate but explicitly warns that global recombination alone is no analytic progress.
2. Route093 distinguishes complete cumulative objects from localized shells: a shell is a difference of cumulative cutoffs, so a constant zero mode can cancel between endpoints.
3. Route097/G183 identify the Maynard Zhang factorable-modulus corridor.
4. G196 identifies the first corridor `17/33 < t < 9/17` and the unresolved anatomy.
5. G197 constructs a positive-density nonfactorable family `a=p m` with squarefree cofactor exponent below `2t-1`, and explicitly leaves signed recombination as the missing possibility.

## 2. Primary sources inspected

Primary/local source files were opened directly and theorem statements/hypotheses checked:

### Maynard

`outputs/G127/sources/maynard_III/Uniform.tex`

- Definition (lines around 305–317): exact Siegel–Walfisz condition; source explicitly notes that `1`, `mu`, and the prime indicator satisfy it.
- Proposition `prpstn:MainProp`: Type II with factorized modulus `Q R=x^(1/2+delta)`.
- Proposition `prpstn:SecondProp`: three-factor modulus variant near the `x^(2/5)` sequence length.
- Proposition `prpstn:Zhang`: near-balanced Type II. With `Q1 Q2=x^(1/2+delta)` and `N M~x`, hypotheses include
  `Q1^7 Q2^12 < x^(4-10 epsilon)` and
  `x^(2delta+epsilon) Q1 < N < x^(1-epsilon)/Q1`.
- The source states the first two propositions do not handle balanced convolutions and introduces the Zhang proposition for that regime.

### Fouvry–Radziwill

`literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex`

Checked the general unbalanced-convolution theorem and the preparatory/corollary ranges (`Generalresult`, `NOS-W`, `pr:prep`). The general theorem requires a genuinely long convolution factor (`M > Q (MN)^epsilon` in the notation of the paper), while the quoted corollary ranges force the short factor far below the nearly-square-root lengths occurring here.

### Yang (2026)

`outputs/G191/sources/recent2.tex`

- Definition of a well-factorable modulus weight at lines around 122–127: for *every* `Q=Q1 Q2`, the weight must factor as a convolution of two 1-bounded sequences at the corresponding levels.
- Theorem 1.1 (lines around 166–175): convolution `l*p` with a well-factorable modulus weight, with level function `L(nu)`.
- Theorem 1.2 (lines around 177–192): extra divisor-bounded `d` factor, still with a well-factorable `q` weight.
- The paper also records the classical `Q<=x^(1/2)` result allowing a bounded `f(l)`; the beyond-half theorem is not stated with an arbitrary shell coefficient in the `l` slot.

### Wright (2026)

`literature/wright_2604.25177/b-c_with_fixed_R_4.tex`

Checked the unbalanced-convolution theorem/corollary and the fixed-factor Bettin–Chandee improvement. The relevant beyond-half distribution regime is still an unbalanced-convolution interface; the wider auxiliary ranges quoted later are at `Q<=X^(45/89-epsilon)` and do not reach the G214 first corridor `t>17/33` for the balanced factors below.

### Huang–Li

`outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`

- The paper defines the fixed-target binary Goldbach convolution `sum Lambda(n)Lambda(N-n)`.
- Its main theorem is conditional on an Elliott–Halberstam hypothesis and a Möbius-twisted Elliott–Halberstam hypothesis.
- It states the equivalence of the Goldbach asymptotic with `sum Lambda(n) mu(N-n)=o(N)` in its setting.
- Therefore a generic invocation of “circle method” is not an unconditional theorem for the fixed-target Möbius/prime correlation needed here.

### Assing–Blomer–Li

`literature/assing_blomer_li_2005.13915.tex`

- Theorem `thm-a`: uniform Titchmarsh divisor sum `sum Lambda(n) tau(sigma n+f)`.
- Theorem `PrimeAp`: average distribution of a *single* prime sequence in residue classes, with a restricted multiplicative residue denominator parameter.
- Theorem `thm1`: shifted ternary-divisor/Hecke correlation.

None is a literal theorem for the G214 prime times truncated-Möbius-log convolution modulo an arbitrary `c~X^t`.

## 3. Proven algebraic recombination lemma

Work in the first corridor

`17/33 < t < 9/17`, and put `r=2t-1`.

For a G197 giant-prime slice write

- `a=p m ~ X^t`,
- `m~M=X^s`, with `0<s<r`,
- `p~P=X^(t-s)`,
- `b~B=X^(1-t)`.

Because `t<2/3` and `s<r<t/2`, one has `p>>m`. Thus on the squarefree cofactor support, `p=P^+(pm)` and `mu(pm)=-mu(m)` are automatic for the power-scale slice.

Put `n=m b`, so

`n~H=MB=X^(1-t+s)` and the additive equation becomes

`p n + c d = N`.

Define, for a real cutoff `R>=1`,

`T_R(n) = sum_{m|n, m<=R} mu(m) log(n/m)`

and

`E_R(n) = sum_{m|n, m>R} mu(m) log(n/m)`.

Since the full divisor sum is `mu*log=Lambda`, coefficientwise

`T_R(n)=Lambda(n)-E_R(n)`.

Hence for every hard divisor shell `(U,V]`, exactly

`sum_{m|n, U<m<=V} mu(m) log(n/m)`
`= T_V(n)-T_U(n)`
`= E_U(n)-E_V(n)`.

**Key consequence:** the `Lambda(n)` term cancels identically in every genuine shell. A `p-Lambda` term occurs only in a cumulative cutoff, not in the localized G197 shell.

The complementary-divisor form is also exact:

`E_R(n)=sum_{b|n, b<n/R} mu(n/b) log b`.

For `n~MB` and a cutoff `R~M`, this tail has complementary divisor length `n/R~B`. Thus the object one would call the “completion error” is not thin: it lives on precisely the original dense `b~X^(1-t)` scale.

For smooth compactly supported shell weights, discrete Stieltjes/Abel summation gives the same conclusion. If `w` is compactly supported in the `m` shell, then

`sum_{m|n} mu(m) log(n/m) w(m) = - integral T_y(n) d w(y)`

(up to the standard endpoint convention). Substituting `T_y=Lambda-E_y`, the constant `Lambda(n)` integrates to zero because the shell weight has zero total jump. The smooth shell is therefore entirely a weighted superposition of tails `E_y`.

This is the exact shell-vs-cumulative mechanism anticipated by Route093.

## 4. Whole giant family: exact dyadic packet

After dyadically localizing the giant prime `p~P`, the `a~X^t` condition fixes `M~X^t/P`. Define the shell coefficient

`beta_{M,B}(n) = sum_{m b=n, m~M, b~B} mu(m) log b`

(with the actual hard/smooth shell weights inserted as needed).

Then the G214 contribution on this slice is exactly of the schematic form

`- sum_{p,n,c,d: p n+c d=N} 1_P(p) beta_{M,B}(n) mu(c) log d`

with the inherited smooth/localization weights.

There is no illegal absolute value in `m`; its Möbius sign is retained inside `beta`.

For a hard `m` shell and no additional `b` cutoff, `beta` is exactly `T_V-T_U=E_U-E_V`. With the actual `b~B` cutoff, the same statement holds after intersecting the divisor interval with `n/B` endpoints. Concretely, for fixed `p,n`, the legal `m` interval is an intersection of

- the `a=pm` shell (`m~X^t/p`),
- the `b=n/m` shell (`m~n/B`),
- the giant-cofactor range (`m<X^r`).

It is therefore still a difference of two cumulative `T` values, and the two `Lambda(n)` terms cancel.

As `P` changes, `M=X^t/P` changes inversely. Consequently there is no same-`p` telescoping across the full G197 exponent family. Forcing a same-`p` cumulative sum imports `a=pm` values outside the original `a~X^t` shell.

## 5. Quantification of the truncation boundary

For a slice `M=X^s`, `H=MB`, the natural completion tail starts at `m>M`; by complementary divisors it has `b'<H/M~B`.

Thus:

- the boundary has a power-length dense factor `B=X^(1-t)`, about `X^0.47` in the corridor;
- the elementary absolute mass is of the same order as the original shell, e.g.
  `sum_{n~H}|beta_{M,B}(n)| <= (MB) (log B) * polylog`, with no power/log gain produced by completion itself;
- a global artificial cutoff `R=X^r` gives complementary length exponent
  `(1-t+s)-r = 2-3t+s`, still a macroscopic power.

Therefore the p–Lambda completion is not “main term plus a small endpoint error”. The endpoint/tail is the original-scale arithmetic packet.

## 6. New useful structure: the shell coefficient is Siegel–Walfisz

Normalize by `log X` and set

`alpha_H(n)=beta_{M,B}(n)/log X`.

Then `|alpha_H(n)| <= tau(n)` (up to harmless fixed smooth-weight constants), so it is divisor-bounded in Maynard's sense.

It also satisfies Maynard's exact Siegel–Walfisz condition. Proof sketch, with the required `d` parameter retained:

For `(a,q)=1`, expand

`sum_{n~H, n=a (q), (n,d)=1} beta(n)`

as a sum over `m~M`, `(m,dq)=1`, followed by `b~B` in the single class

`b = a m^{-1} (q)`, `(b,d)=1`.

For fixed `m`, inclusion-exclusion over divisors of `d` and elementary summation of `log b` in one arithmetic progression gives the expected `1/phi(q)` main term with error

`O(tau(d) (log B)^O(1))`.

Summing over `m` gives

`O(M tau(d)^O(1) (log B)^O(1))`.

Since `H=MB` and `B=X^(1-t)` is a fixed positive power of `H`, this is

`<<_A H tau(d)^O(1)/(log H)^A`

for every fixed `A`. This is stronger than the required SW error. No cancellation of `mu(m)` is even needed for this local property; the long dense `b` variable supplies it.

So the exact signed recombination does create a legitimate theorem-facing coefficient: a divisor-bounded SW sequence `beta_{M,B}`. It is **not** `Lambda`, but it is analytically useful.

## 7. Maynard mapping on factorable `c`

Use `c~X^t` as modulus and the two sequence factors

- prime `p` of exponent `t-s`,
- recombined `n=mb` of exponent `nu=1-t+s` with coefficient `beta_{M,B}(n)/log X`.

Both are SW sequences (Maynard explicitly lists the prime indicator as SW; Section 6 proves it for `beta`).

For `c=q1 q2`, write `q1~X^rho`, `q2~X^(t-rho)`. Maynard `prpstn:Zhang` gives

`rho > (12t-4)/5 + 2 epsilon`

from `q1^7 q2^12 < X^(4-10epsilon)`.

### Orientation A: the prime `p` is the SW factor `N`

Taking Maynard's `N` exponent as `t-s`, the length inequalities reduce to

`rho < 1-t-s-epsilon`

(the other upper bound is weaker for `s>0`). Hence a legal `rho` exists if

`17t+5s < 9-15epsilon`, i.e.

`s < (9-17t)/5 - 3epsilon`.

### Orientation B: the recombined `n` coefficient is the SW factor `N`

Taking Maynard's `N` exponent as `1-t+s`, the two upper restrictions are

`rho < 2-3t+s-epsilon`,
`rho < t-s-epsilon`.

Thus a legal `rho` exists when

`s > (27t-14)/5 + 3epsilon`

and

`s < (4-7t)/5 - 3epsilon`.

Inside `0<s<r=2t-1` and away from the endpoint `t=9/17`, the second upper condition is automatically compatible; the new lower threshold is the important one.

Ignoring epsilon margins, the two orientations cover

`0<s<(9-17t)/5`

or

`(27t-14)/5<s<2t-1`.

Their thresholds meet exactly at

`t=23/44`.

At the exponent-existence level, the two orientations leave no `s`-gap throughout the trimmed range

`17/33 < t < 23/44 - O(epsilon)`.

However, a given `c` still has to possess a divisor in the corresponding `rho` interval. These new `rho` intervals are stricter subsets of the old Route097 interval, so this does **not** enlarge the factorable-`c` anatomy or reach a G197-nonfactorable modulus.

At the witness `t=21/40`, `r=0.05`, the two ranges are

`s<0.015` and `s>0.035`,

leaving the middle interval `(0.015,0.035)` uncovered by this Zhang orientation test.

At `t -> 9/17`, the useful union collapses.

This is a genuine partial positive result, but it only applies when `c` has the required factorization. Maynard's `MainProp`, `SecondProp`, and `Zhang` propositions all retain a modulus-factorization requirement in the beyond-half regime; setting the small modulus factor to 1 violates their lower-factor conditions or the balanced length conditions.

## 8. Why this does not close the positive-density family

G197 applies symmetrically to a squarefree `c~X^t`: there is a positive-density family `c=p' m'` with cofactor exponent below `2t-1` having no legal Maynard divisor. Hence even if the `a=pm` side has been successfully recombined into `p * beta(n)`, the double-nonfactorable `(a,c)` sector remains positive density.

So the Maynard mapping above is a valid theorem check on already-factorable subpackets, but it gives no new modulus-anatomy coverage and is not a complete-shell closure.

## 9. Other theorem interfaces

### Fouvry–Radziwill

For the recombined product sequence, the factors have exponents

`p: t-s`, `n: 1-t+s`,

while the modulus has exponent `t`.

For `0<s<2t-1`, both sequence factors are `<=X^t`; in the interior they are strictly shorter than the modulus. This fails the general FR unbalanced condition requiring a factor longer than `Q` by a power. Their short-factor corollaries require a factor of exponent roughly `<=0.16` (or smaller in the relevant branch), whereas here the shorter factor is at least `X^(1-t)`, exponent about `0.47`.

No match.

### Wright

Wright improves the same unbalanced-convolution architecture. The recombined factors are near-balanced and the modulus exponent lies above `17/33`; the later `45/89` range is below the corridor. The fixed-factor denominator theorem does not average the arbitrary complete `c` shell needed here.

No complete match.

### Yang

Yang's `l*p` shape is superficially close, but two independent hypotheses fail for the actual packet:

1. the beyond-half theorem is stated for the unweighted `l` convolution (not an arbitrary `beta_{M,B}(l)` shell coefficient; the bounded-`f(l)` theorem quoted in the introduction only reaches the Bombieri–Vinogradov half-level), and
2. more decisively, the modulus weight must be well-factorable for every level split. The actual `mu(c)` shell is not supplied as a well-factorable sieve weight, and G197's prime/semiprime/giant-prime anatomy shows why one cannot silently identify the two notions.

No direct application.

### Assing–Blomer–Li

The Titchmarsh theorem treats `Lambda * tau` at an additive shift; `PrimeAp` treats a single prime sequence in AP with restricted residue parameters. Fixing the recombined `n` in `p n = N (mod c)` makes the denominator parameter of the residue of size `n~X^(1-t+s)`, not the tiny denominator allowed in `PrimeAp` relative to the prime variable. The theorem does not state the required arbitrary `beta(n)` product-sequence estimate.

No direct application.

### Circle method / binary Goldbach

The recombined summand is a product-sequence additive convolution, not the standard binary `Lambda(k)Lambda(N-k)` coefficient. Huang–Li's fixed-target theorem itself requires EH plus a Möbius-twisted EH input and explicitly identifies a fixed-target `Lambda`–`mu` correlation as the parity obstruction. Therefore “apply the circle method” supplies no unconditional theorem for the remaining G214 packet.

No direct application found.

## 10. Finite audit checks (not proofs)

A small Python audit (standard library only) checked for every `2<=n<=60` and several cutoffs that

- `T_R(n)=Lambda(n)-E_R(n)`,
- the hard shell equals `T_V-T_U`, and
- the same shell equals `E_U-E_V`.

Result: PASS.

A first optional audit attempt used `sympy` and failed only because that package is not installed in the Local Shell environment; it was immediately replaced by a standard-library implementation. No mathematical conclusion depended on the failed run.

Rational arithmetic also checked the Maynard threshold table:

| `t` | `r=2t-1` | prime-SW range endpoint `(9-17t)/5` | recombined-SW lower endpoint `(27t-14)/5` |
|---|---:|---:|---:|
| `17/33` | 0.0303030 | 0.0484848 | -0.0181818 |
| `14/27` | 0.0370370 | 0.0370370 | 0 |
| `23/44` | 0.0454545 | 0.0227273 | 0.0227273 |
| `21/40` | 0.05 | 0.015 | 0.035 |
| `9/17` | 0.0588235 | 0 | 0.0588235 |

The overlap condition is exactly `t<=23/44` before epsilon trimming.

## 11. Source SHA-256 provenance

- `00_RESEARCH_PROTOCOL.md`: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G214.md`: `F21B085087DA7166D42B0CB791BA633AC0EF8470039DFC303BB69BA757818DF4`
- Route086: `0D94E1659F8DAC15FF571454916A800C0B46FCCC340C921F2C9D831CAA29D864`
- Route093: `128CAF4A9645969DD7A3D75DA0D3C511C21621F76D4BDF28B82A23435D2419E1`
- Route097: `A5EE7904585A68E0ED23E218EF095A754C11F65C991B3F99CAB04C56D359347D`
- Route098: `5C4E3EF84C10DF132AEFBD7CAE0467C055885D5E3500A0748383174062198B0D`
- G183 RESULT: `0114AC8996EDDE23DA74C91014CCFD6BB4E21CBDB8DA1B393028BBB40373DD36`
- G196 RESULT: `238C777B43B9C19784837495A8AFF39838A6CDFBCD2C824A24793080E79A8F24`
- G197 RESULT: `66751B5A18465CD92E6294D7A05F05BA31AB111425A7C022B6229299AE604C02`
- Maynard `Uniform.tex`: `E7C53EAF47783EC05F6A589A677038831CFD131E17DE91E9B8AB81AD87133DE1`
- Fouvry–Radziwill: `6206814742ED079D75742556D0A214F3E8DB97419AA813D4C0CB4E6ACB052CB7`
- Yang 2026: `9BB792063F09F3537455C657E1D8BBDF909D3B1DAC479ECD71BE6ACD09B5C86A`
- Wright 2026: `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`
- Huang–Li: `9B9A204484EA053EAC27ECA53FF515075FB6C48BF29F7550711CFB2983F8EE4F`
- Assing–Blomer–Li: `5805686CB7BF581FF50DC8BA02893F41D91DE3876DF944AA01827421C3B53A7F`

## 12. Research conclusion to carry into RESULT

The signed recombination is useful but not in the naive hoped-for form:

- **proved:** a localized giant-prime/cofactor shell recombines exactly to a prime times a divisor-bounded SW *truncated* Möbius-log coefficient;
- **proved:** the literal `Lambda` contribution cancels between shell endpoints; cumulative completion creates a same-scale boundary, not a negligible error;
- **proved theorem mapping:** the two Maynard orientations meet at `t=23/44` in epsilon-free exponent geometry, but their required `rho` intervals are stricter subsets of Route097, so they give no new coverage of the double-nonfactorable residual;
- **negative:** positive-density nonfactorable `c` remains, and FR/Yang/Wright/ABL/circle-method statements checked here do not cover the complete residual.

No claim of Goldbach is made.

## 13. Durable completion

Final `RESULT.md` SHA-256: `894EE7DE778D7FDB2A6E1225E1EA9D6312E55C1B2BB4EC2F288139ECFC3D49E8`.

The first `child-complete` attempt was correctly fenced by historical spawn `spawn_e4e88e01585c44f5` in state `ARMED`. Inspection showed that this record had `window_handle=null`, `browser_pid=null`, `conversation_url=null`, and `worker_id=null`, so no browser spawn side effect had been recorded or authorized. The stale pre-open record was terminalized through LWS's allowed `ARMED -> FAILED` registry transition, without any browser mutation. Retrying

`child-complete goldbach-g214-260830 --completion-ref sha256:894EE7DE... --json`

then returned `durable_task_status=completed` and `legacy_task_state=COMPLETED` with that exact hash reference.
