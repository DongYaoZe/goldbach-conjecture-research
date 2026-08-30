# G55 TRACE — hostile audit of Route032 medium-prime partition and MP-AM

Date: 2026-08-29
Durable child: `goldbach-g55-260829`
Logical session: `s_d090d7930da4192d9e615a20`
Goal run: `r_05cc6491f4d74e2621bc029f`

## 1. Governing inputs read

Read `00_RESEARCH_PROTOCOL.md`, `tasks/G55.md`, Route021, Route025, Route031, Route032, `outputs/G51/RESULT.md`, `outputs/G51/TRACE.md`, and `outputs/G53/RESULT.md`.

Initial parent claims to attack:

- gap sieve for one `x^(1/5)` variable avoiding primes in `[y,z]`, `y=exp((log x)^(1/10))`, `z=x^(1/100)`, gives `x^(1/5)(log x)^(-9/10)`;
- five independent localized variables then give `(log x)^(-9/2)`, enough after the HB and Route006 logarithms;
- a fine multiplicative partition with `Delta=(log x)^(-20)` allegedly makes medium-prime extraction separable after deleting same-cell repeated-prime cases;
- the remaining MP-AM claim is supposed to follow from published Bettin–Chandee inserted into the ABL Section-4 large-residue dispersion geometry for `nu<=1/100`, with a parent-level exponent threshold `nu<1/72` after restoring outer factors.

No conclusion is accepted from the parent or G51 without re-derivation. Wright's packaged AP theorem is excluded by the task and will not be used.

## 2. Immediate provenance observations

The local primary ABL source is `literature/assing_blomer_li_2005.13915.tex` (Assing–Blomer–Li, *Uniform Titchmarsh divisor problems*, Adv. Math. 393 (2021), 108076).

The local Bettin–Chandee source `literature/bettin_chandee_1502.00769_source` is a gzip-compressed TeX source (magic `1f8b`). It will be unpacked only under `outputs/G55/` so all G55 writes remain task-local.


## 3. Gap sieve — source-level parameter check

Write `X=x^(1/5)`, `P=prod_{y<=p<=z} p`, `y=exp((log x)^(1/10))`, `z=x^(1/100)`.  For the interval sequence `A={n in (X,2X]}`, every squarefree `d|P` has

`|A_d|=X/d+O(1)`.

Use the dimension-one upper-bound beta/Rosser sieve with level

`D=X^(1/2)=x^(1/10)`.

Here `s=log D/log z=10`, so the upper-sieve function is an absolute constant.  The Rosser weights satisfy `|lambda_d^+|<=1`, hence the total remainder is at most

`sum_{d<D,d|P} O(1) <= D=x^(1/10)`.

The main sieve density is

`V(y,z)=prod_{y<=p<=z}(1-1/p) << log y/log z << (log x)^(-9/10)`

by Mertens.  Since `D=o(X (log x)^(-9/10))`, this gives the rigorous uniform localized bound

`|E_i| << X (log x)^(-9/10)`.

Thus Route032's one-variable exponent is valid; its displayed `O(x^{o(1)} z^{O(1)})` was too vague, but a concrete sieve level removes the ambiguity.  Multiplying the five independent interval upper bounds gives

`#E << x (log x)^(-9/2)`.

For a fixed tuple `m=n1...n5` and a fixed near-balanced semiprime box with modulus primes `>=x^(1/4-rho)`, a nonzero `N-m=O(x)` has only `O_rho(1)` prime factors in that range and hence only `O_rho(1)` balanced semiprime divisors.  If `N=m`, the tuple count is at most `tau_5(N)=x^o(1)` and even the crude modulus count `O(Q)=x^(1/2+o(1))` is negligible.  The centered mean uses `sum_q 1/phi(q)<<1`.  Restoring the one HB logarithm and the Route006 `log q` costs `(log x)^2`, leaving `x/(log x)^(5/2)+x^(1/2+o(1))=o(x/log x)`.

Verdict on the gap-sifted remainder: **verified, with an explicit beta-sieve level/remainder**.

## 4. Fine-cell repeated-prime exception and exact separability

Let `Delta=(log x)^(-20)` and `I_l=[Y_l,(1+Delta)Y_l)`.  Brun--Titchmarsh on each short interval gives

`sum_{p in I_l} 1/p << Delta/log Y_l`.

Therefore

`sum_l (sum_{p in I_l}1/p)^2 << Delta/log y`.

For one `n~X=x^(1/5)`, the number divisible by two not-necessarily-distinct primes `r,s` in the same cell is

`<< X*Delta/log y + sum_l pi(I_l)^2`

and the `+1` part is `<<x^(2/100+o(1))`.  After the other four original variables and the two logarithmic weights this is

`<< x (log x)^2 Delta/log y + x^(4/5+2/100+o(1)) = o(x/log x)`.

This part of Route032 is valid.

However, Route032's sentence that the remaining cell is immediately an exact tensor convolution `beta_l(s)*alpha_l(m)` is **not literally true as written**: the original localization `n_i~X_i` imposes `s t~X_i`, so the admissible `t`-interval depends on the exact `s`.

The cited Fouvry--Radziwill source confirms the correct mechanism.  In their proof of Corollary `cor:mult` (local source lines 1275--1338), after deleting same-cell double prime factors they write uniquely

`n=b p c`,

where `p in I_l`, all prime factors of `b` are below the bottom `M_0=y`, and all prime factors of `c` exceed the upper endpoint `M_{l+1}`.  Their coefficient on `m=bc` depends on `l`, not on the exact `p`, but the bilinear sum still retains the **joint support** `pm~x` (source lines 1326--1337).

For G55 this is repairable.  Choose the first original variable containing a medium prime and then its first occupied cell.  On the no-repeat set the factorization `n_i=b s c` above is unique; earlier original variables carry only the condition 'no medium prime', later variables are unrestricted, and all these conditions depend on `i,l` but not the exact `s`.  The remaining dependence on the exact `s` is the original localization of the selected factor, schematically `w_i(st/X_i)` before `t` is merged with the other four variables into the long coefficient.  Separate this cutoff **before collapsing the long variables** by Mellin inversion: `w_i(st/X_i)=int \widehat w_i(u)s^{-iu}t^{-iu}du`.  The factor `s^{-iu}` goes into the short coefficient and `t^{-iu}` into the long factorization coefficient, whose modulus is unchanged.  A secondary `1+Delta` multiplicative partition gives the same conclusion.  Standard smooth dyadic localization (or a logarithmically truncated Perron treatment of sharp endpoints) costs only a fixed power of `log x`; the fine-cell conditions themselves depend on the interval index but not the exact prime.

The one Heath--Brown logarithm is also harmless: if it falls on the extracted factor, `log(st)=log s+log t`, giving two separable terms.  The Route006 `log q` is a modulus coefficient.  The resulting long coefficient is bounded by a fixed divisor function and has `L2` norm `<<M^(1/2)(log x)^C`.

Verdict on separability: **parent wording refuted literally, but standard FR/Mellin repair verified with only polylogarithmic loss**.

## 5. Published Bettin--Chandee theorem checked directly

Unpacked the local arXiv/published TeX to `outputs/G55/bettin_chandee_primary.tex`.  Theorem `thm:boundTri` (source lines 196--206) states for arbitrary dyadic coefficients and `(m,n)=1`

`B(M,N,A) << ||alpha||_2 ||beta||_2 ||nu||_2 (1+|vartheta|A/(MN))^(1/2)`

multiplied by

`(AMN)^(7/20+eps)(M+N)^(1/4) + (AMN)^(3/8+eps)(AN+AM)^(1/8)`.

No smoothness or density is required of the three coefficient sequences.  In particular sparse coefficients supported on the inflated values `s_2 q_1` and `s_1 q_2`, with the balanced-semiprime indicator and `log q` included, are legitimate.  The journal metadata was independently checked against the current Elsevier/arXiv records: Bettin--Chandee, Adv. Math. 328 (2018), 1234--1262, DOI 10.1016/j.aim.2018.01.026.

## 6. Goldbach-specialized ABL normalization and why the main sector simplifies

ABL Section 4 was read directly.  Their generic Type-II proof has short variable `N`, long variable `M`, `x=MN`, Poisson modulus `W`, frequency cutoff `H~W/M`, and after Fourier inversion the critical block carries the outer factor `M q0/Q^2` (plus generic auxiliary residue factors).  Their Kloosterman phase is exactly the one recorded by G51.

For the actual MP-AM Goldbach cell one can specialize before the generic ABL auxiliary decompositions:

- `a1` is the Goldbach target, `a2=1`, `c=1`, `R=1` (`u_1` is the centered principal-character discrepancy);
- the short sequence is supported on the extracted primes `s in I_l`, so two distinct copies are automatically coprime; their equality is isolated as a diagonal;
- each progression modulus is a balanced squarefree semiprime whose prime factors are `~x^(1/4+o(1))`, much larger than `s<=x^(1/100)`;
- two distinct semiprime moduli either are coprime or share one such large prime; the shared-prime sector is isolated separately;
- the arithmetic restrictions `(q,a1)=1`, semiprime support, dyadic/fine support, and `log q` can be left inside the arbitrary BC coefficient.  Hence the ABL `delta_1,delta_2` Mobius inversion is unnecessary in the BC replacement.

On the main sector `s1!=s2` and `(q1,q2)=1`, the ABL variables reduce to

`W=q1 q2`, `H~Q^2/M`,

and, after removing the flat CRT term exactly as in ABL,

`e( a1 h (s1-s2) * overline(q1 s2)/(s1 q2) )`.

Set

`m'=s2 q1`, `n'=s1 q2`, `a=h`, `vartheta=a1(s1-s2)`.

Because `q1,q2` are coprime, `s1!=s2`, and every modulus prime is larger than `z`, `(m',n')=1` automatically.  Thus this is exactly the published BC form.

The remaining ABL Fourier factor is a smooth function of `q1 q2` and `h/(q1q2)`.  ABL's own Fourier inversion separates the `h` dependence; one further Mellin inversion of the smooth `q1q2` cutoff separates the two q-coefficients.  Its Mellin L1 norm is polylogarithmic under the standard smooth dyadic localization.  Independently, the selected original-variable cutoff `w_i(st/X_i)` was already Mellin-separated before the long variables were collapsed, so it does not reintroduce an exact-s dependence into the long coefficient.  Positive/negative `h` and the range `1<=|h|<=H` are split dyadically.  No power loss is introduced by smoothing.

For fixed `s1,s2`, the sparse norms are

`||alpha||_2 ||beta||_2 << Q (log x)^C`, `||nu||_2 << H^(1/2)(log x)^C`.

The large-shift factor is harmless: with `U,V~SQ` and `A=H~Q^2 S/x`,

`|vartheta|A/(UV) << (|a1|/x)*(|s1-s2|/S) * (log x)^C`,

which is polylogarithmic and in fact gains `Delta` inside one fine cell.

## 7. Exact full BC exponent after all outer factors

Let `S=x^nu`, `M=x/S`, and first allow `Q=x^(1/2+kappa)`.  The BC inner exponents (including sparse q norms and the h norm) are

`e1=39/40 + (73/20)kappa + (9/5)nu`,

`e2=15/16 + (31/8)kappa + (15/8)nu`.

Summing the two frozen short copies contributes `S^2`, while the ABL Poisson prefactor is `M/Q^2=x^(-nu-2kappa)`.  Compared with the required second-moment scale `M S^2=xS`, the **full** gaps are therefore

`g1=-1/40 + (33/20)kappa + (9/5)nu`,

`g2=-1/16 + (15/8)kappa + (15/8)nu`.

At `kappa=0` the two thresholds are exactly

`nu<1/72`, `nu<1/30`,

so the first BC term is limiting.  At `nu=1/100`,

`g1=-7/1000`, `g2=-7/160`.

Thus the parent `1/72` threshold is independently verified for the off-diagonal main sector, and at the concrete top cell `nu=1/100` it has a genuine second-moment power saving `x^(-7/1000+eps)`.  Choosing BC epsilon and all smooth losses sufficiently small gives, for example, the safe fixed bound `x^(-1/200)` on this second-moment sector; after the outer Cauchy inequality this is an `x^(-1/400)` saving for the original fine-cell discrepancy.

For a fixed beyond-square-root exponent `kappa>0`, the omitted q-exponent matters.  At `nu=1/100` the first BC term requires

`kappa<7/1650 ~=0.0042424`.

So `nu<1/72` alone is not a theorem uniformly in a fixed-power beyond-square-root modulus range.  In the Route006/031 application, however, `Q=x^(1/2+o(1))` (indeed only polylogarithmically beyond square root), so `kappa=o(1)` is absorbed without changing the fixed `7/1000` margin.

Exact rational arithmetic is preserved in `outputs/G55/bc_mpam_exponents.py`.


## 8. The `s_1=s_2` diagonal, including the exact `ms=a_1` diagonal

The BC theorem is used only after Cauchy on the long coefficient.  For one repaired fine cell write schematically

`D_l = sum_m alpha_m sum_s beta_s sum_q lambda_q K_q(ms)`,

where

`K_q(u)=1_{u==a_1 (mod q)} - 1_{(u,q)=1}/phi(q)`,

`q` runs over the localized balanced squarefree semiprimes coprime to `a_1`, `|lambda_q|<<log^C x` includes the semiprime arithmetic weight and the Route006 `log q`, `s` is prime in one fine medium cell, and the repaired long coefficient is divisor-bounded.  Cauchy gives

`|D_l|^2 <= ||alpha||_2^2 T_l`,

with `||alpha||_2^2 << M log^C x` and

`T_l=sum_m |sum_s beta_s sum_q lambda_q K_q(ms)|^2`.

For the short-variable diagonal `s_1=s_2`, define

`A(m,s)=sum_q lambda_q K_q(ms)`.

If `r=ms-a_1 !=0`, the hard congruence requires `q|r`.  Since the two prime factors of every admissible q are `>=x^(1/4-rho)`, the fixed nonzero integer `r=O(x)` has only `O_rho(1)` such balanced semiprime divisors.  Also

`sum_q |lambda_q|/phi(q) << log^C x`

by the crude facts `#q<<Q` and `phi(q)~q~Q`.  Hence `|A(m,s)|<<log^C x`.

If `r=0`, i.e. the **exact Goldbach/Poisson diagonal** `ms=a_1`, every admissible modulus satisfies the hard congruence.  But for each prime s the long variable m is then determined.  The number of medium prime divisors s of `a_1` is at most

`log a_1/log y << (log x)^(9/10)`.

For each such pair, the crude bound `|A(m,s)|<<Q log^C x` gives total square contribution `<<Q^2 log^C x=x^(1+o(1))` after the subpower divisor count.  Therefore, including both `r!=0` and `r=0`,

`T_diag << x log^C x`.

The natural second-moment scale is `M S^2=xS`; hence the diagonal gains `S^{-1}` at the second-moment level and after Cauchy contributes

`D_diag << x log^C x / sqrt(S)`.

This is a fixed power when `S=x^nu` with fixed `nu>0`, but **not uniformly a fixed power** at the bottom of Route032, `S>=y=exp((log x)^(1/10))=x^{o(1)}`.  Nevertheless

`S^{-1/2} <= exp(-0.5 (log x)^(1/10)) = o_A((log x)^(-A))`

for every fixed A.  Thus the diagonal is much smaller than required after summing polylogarithmically many fine cells.

This refutes the literal strongest reading of MP-AM (“a fixed x-power saving uniformly for every cell down to y”) but does not obstruct the Route032 application.

## 9. Shared-prime gcd sector of the two semiprime modulus copies

Let `q_1,q_2~Q` be balanced squarefree semiprimes.  If they are not coprime, they share a prime

`p~Q^(1/2)=x^(1/4+o(1))`.

On the off-diagonal `s_1!=s_2`, the hard-hard product of congruence indicators vanishes identically.  Indeed, if

`m s_1 == a_1 (mod q_1)`, `m s_2 == a_1 (mod q_2)`,

then modulo the common p we have `m(s_1-s_2)==0`.  Since `(a_1,p)=1`, the first congruence implies `(m,p)=1`, so `s_1==s_2 (mod p)`.  But `s_j<=z=x^(1/100)<<p`, hence `s_1=s_2`, contradiction.

It remains to bound the hard-mean and mean-mean pieces of the centered kernels.  The number of ordered pairs `(q_1,q_2)` sharing a balanced prime is `Q^(3/2+o(1))`: choose the common prime and the two complementary balanced primes.  A hard-mean pair contributes at most

`(M/Q+1)/Q << M/Q^2+1/Q`

for each `(s_1,s_2,q_1,q_2)`, while mean-mean is no larger at the exponent level.  Hence this entire gcd sector is

`<< log^C x [ M Q^(-1/2) S^2 + Q^(1/2) S^2 ]`.

Against `M S^2=xS`, the first term saves `Q^{-1/2}=x^{-1/4+o(1)}` and the second saves `Q^(1/2)/M=x^{-3/4+nu+o(1)}`.  The exact exponent script `outputs/G55/easy_sector_exponents.py` records these gaps.  Thus the common-modulus-prime sector has a large fixed saving and can be removed before BC.

The case `q_1=q_2` is included here.  Its hard-hard off-diagonal also vanishes by the same congruence argument.

## 10. Coprime-modulus off-diagonal: exact zero-frequency cancellation and easy floor errors

Now take `(q_1,q_2)=1` and `s_1!=s_2`.  Expanding the centered kernels gives hard-hard, two hard-mean terms, and mean-mean.

For the hard-hard term, CRT gives one residue class modulo `q_1q_2`, so the zero Poisson frequency has mass

`M/(q_1q_2)`.

For hard1-mean2, because `s_2` is smaller than every prime factor of `q_2`, the mean coprimality condition is simply `(m,q_2)=1`.  Inclusion-exclusion over the four divisors of the squarefree semiprime q2 gives

`#{m~M: m==a_1 overline{s_1} (mod q_1), (m,q_2)=1}`
`= M phi(q_2)/(q_1q_2) + O(1)`

(up to an absolute fixed divisor-count constant), and after division by `phi(q_2)` its main term is again `M/(q_1q_2)` and its floor error is `O(1/Q)`.

Similarly mean-mean has main term `M/(q_1q_2)` and error `O(1/Q^2)`.  Therefore the four zero-frequency main terms cancel exactly with signs

`1-1-1+1=0`.

The nonzero hard-hard Poisson frequencies are precisely the BC sector audited in Sections 6--7.  The cross floor errors sum to at most

`Q S^2 log^C x`

and mean-mean to `S^2 log^C x`; relative to `xS` these save `x^{-1/2+nu+o(1)}` and more.  They are harmless for `nu<=1/100`.

## 11. Corrected full fine-cell estimate

Combining the three disjoint sectors gives, for a repaired fine cell with `y<=S<=z`,

`T_l << xS log^C x [ x^{-1/200} + S^{-1} + x^{-c_0} ]`

for some absolute fixed `c_0>0`, where `x^{-1/200}` is a deliberately conservative version of the off-diagonal BC second-moment saving (the exact top-cell margin is `x^{-7/1000+o(1)}`).  Consequently

`|D_l| << x log^C x [ x^{-1/400} + S^{-1/2} + x^{-c_0/2} ]`.

Since `S>=y=exp((log x)^(1/10))`, this is

`D_l = O_A(x (log x)^(-A))`

for every fixed A, uniformly over all fine cells, after enlarging the fixed logarithmic constant C to include the Mellin separation, dyadic h decomposition, the HB log split, and the Route006 modulus log.

The number of fine intervals is `O((log x)^(21))` for B=20; the five possible original variables and all finite decomposition choices add only another fixed polylogarithmic factor.  Thus the total medium-prime contribution remains `O_A(x(log x)^(-A))` for arbitrarily large fixed A and in particular is `o(x/log x)`.

**Important wording correction.** The *off-diagonal BC sector* has a fixed power saving.  The *entire fine cell* does not have a uniform fixed x-power saving down to `S=y`, because of `s_1=s_2`.  What is uniformly true, and all Route032 needs, is arbitrary logarithmic saving (indeed a stretched-exponential saving from the diagonal).

## 12. Scope of the modulus range

The exact generalized first BC gap for `Q=x^(1/2+kappa)` is

`-1/40+(33/20)kappa+(9/5)nu`.

Thus at `nu=1/100` the off-diagonal argument itself requires `kappa<7/1650`.  More importantly, a generic fixed-power ABL enlargement also carries source-level `x^{O(delta)}` auxiliary losses unless one specializes them away as above.  G55 therefore does **not** promote MP-AM to an arbitrary fixed-power beyond-square-root semiprime range.

The relevant Route006/031 critical band is only root-adjacent, `Q=x^(1/2+o(1))` (polylogarithmically beyond the square-root cutoff).  In that regime `kappa=o(1)` and the concrete `7/1000` margin at `nu=1/100` survives all fixed polylogarithmic losses.

No Wright packaged AP theorem was used anywhere in this derivation.


## 13. Final hostile verdict before hashing

The attempted failure modes produce two genuine wording corrections but no fatal obstruction to the localized Route032 application:

1. **Immediate tensor separability is false.** The exact selected-factor localization still couples `s` and `t`; separating `w_i(st/X_i)` before collapsing the long variables repairs this at polylogarithmic cost.
2. **Uniform fixed-power saving for the whole fine cell is false.** The `s_1=s_2` diagonal gives only `S^{-1/2}` after Cauchy, and at `S=y=x^{o(1)}` this is not `x^{-c}`. It is nevertheless `exp(-0.5(log x)^(1/10))`, so it beats every fixed logarithmic loss.

The main published-BC off-diagonal estimate survives all requested normalization checks. At `Q=x^(1/2+o(1))`, `nu<=1/100`, its limiting second-moment margin is uniformly at least `7/1000-o(1)` at the top short scale. Shared semiprime-prime gcds, exact `ms=a_1`, centered zero frequency, sparse norms, Mellin smoothing and all outer Cauchy/Poisson factors are separately controlled.

Therefore the corrected theorem-level output is an **arbitrary-log-saving MP-AM lemma** for the fixed root-adjacent `j=5` balanced-semiprime cell, not the stronger uniform fixed-power statement and not an arbitrary fixed-power beyond-square-root theorem. Combining it with the verified gap-sifted and repeated-cell bounds removes the Route025 obstruction only in this fixed localized scope.

Wright's packaged AP theorem was not used. No Lean/lake command was run and no push was performed.

## 14. Finalization

`RESULT.md` SHA-256: `550dd04ea8466f529bf07d3994b305781c06995d1be3b18dca71f40f61c5a6a7`.

Digest persisted in `outputs/G55/RESULT.sha256`.

LWS `child-complete` returned durable status `completed` for `goldbach-g55-260829` with completion reference:

`outputs/G55/RESULT.md#sha256=550dd04ea8466f529bf07d3994b305781c06995d1be3b18dca71f40f61c5a6a7`.
