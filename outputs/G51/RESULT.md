# G51 RESULT — adversarial audit of Route021

Date: 2026-08-29
Child: `goldbach-g51-260829`
Durable session: `s_8208c23e954ddbe8b5d1cdf2`

## Verdict

**Route021 survives hostile audit, with two ABL source-typo corrections and an important scope tightening.**

The central theorem-interface claim is sound. In Assing–Blomer–Li (ABL) Section 4, the two large variables coming from the original progression modulus become the moving Kloosterman variables `d=q1` and `c=q2`, whereas ABL's arbitrary coefficient is `b_{n,r,s}` and does not depend on `c,d`. An extra arithmetic factor such as `mu(q1)mu(q2)` therefore sits on the wrong variables for the published ABL theorem.

Fixing the remaining variables produces an exact Duke–Friedlander–Iwaniec (DFI) Kloosterman-fraction phase with coprime inflated variables. After inserting the *actual sparse L2 norms*, DFI Theorem 2 saves over direct `q1 q2` counting only for `nu<1/94` in the main-exponent model. DFI Theorem 1 does not rescue positive fixed `nu` in this direct mapping. Retaining the Poisson frequency `h` and using Bettin–Chandee (BC) gives the two exact thresholds `nu<1/32` and `nu<1/14`. At the target `nu=1/5`, all these classical replacements are worse than direct counting by fixed powers.

A particularly relevant August-2026 preprint of Thomas Wright, designed to exploit a partially fixed denominator in a trilinear Kloosterman fraction, was also mapped to the G51 phase. Under the natural exact mapping its five terms require, collectively, `nu<1/36`; every term loses at `nu=1/5`. Thus even this targeted loophole does not bridge Route021.

No published theorem located through 2026-08-29 simultaneously permits arithmetic/Möbius coefficients on both moving Kloosterman-fraction modulus variables, retains the `n1,n2,h` averaging, tolerates the large reflected numerator, and gives the needed saving at `nu=1/5`.

This is a **mismatch/barrier certificate for the cited theorem interfaces**, not an impossibility theorem. A new Möbius-specific decomposition, cross-cell cancellation, or genuinely modulus-weighted multilinear theorem is not ruled out.

The withdrawn Dong–Robles–Zeindler improvement is not used as a theorem.

## 1. Exact ABL Section 4 mapping

Primary source: E. Assing, V. Blomer, J. Li, *Uniform Titchmarsh divisor problems*, Advances in Mathematics 393 (2021), 108076, arXiv:2005.13915.

ABL theorem `thm-dr` estimates

`sum b_{n,r,s} g(c,d,n,r,s) e(a n overline(r d)/(s c))`,

with fixed residue classes for `c,d`, the gcd condition `(q r d,s c)=1`, and arbitrary coefficients only in `(n,r,s)`.

After the Type-II Cauchy/Poisson steps and residue-class splitting, the relevant nonzero-frequency phase is

`e( a1 h (n1-n2)/q0 * overline(q1 a2 n0 n2 delta1)/(n1 delta2 q2) )`.

The logically correct mapping is

- `c=q2`, `d=q1`;
- `a=a1`;
- `n=h(n1-n2)/q0`;
- `r=a2 n0 n2 delta1`;
- `s=n1 delta2`;
- the theorem congruence modulus is the lcm of the small ABL auxiliary moduli.

### ABL source typo 1

The active local TeX mapping line writes `s=n0 delta2`. This is a source typo. Four independent neighboring checks force `s=n1 delta2`: the preceding commented mapping says so; the stated geometric scale is `S=N delta2/n0`; the later coefficient definition imposes `s=n1 delta2`; and the subsequent gcd verification uses `(n0 a2,q2 n1 delta2)=1` to establish the condition involving `cs`.

### ABL source typo 2

A nearby displayed line writes the first smooth factor with `q2` where the surrounding derivation has `gamma(q0 delta1 q1) gamma(q0 delta2 q2)`. This is immaterial to the phase and exponent audit but is recorded because G51 was required to rederive all mappings hostilely.

## 2. Why the Möbius modulus weight is outside ABL's stated coefficient slot

Under the exact mapping, `q1,q2` are theorem variables `d,c`. Hence `mu(q1)mu(q2)` is an arithmetic coefficient on the two moving modulus variables themselves.

It cannot simply be put into `b_{n,r,s}`, because that sequence is independent of `c,d`; the residue-class conditions constrain `q1,q2` but do not determine them from `(n,r,s)`. It cannot simply be put into the smooth `g`, because ABL requires continuous derivative bounds in `c,d`, whereas Möbius is an arithmetic discontinuous sequence.

Fixed-conductor characters are different: periodic weights can be split into finitely many residue classes. Möbius has no fixed period. A growing-conductor character expansion is a new estimate, not a corollary of `thm-dr`.

The identity `mu(q)=c_q(1)=S(1,0;q)` also does not close the interface. It replaces the missing weight by an additional degenerate Ramanujan/Kloosterman factor with the same moving modulus, creating a product-of-Kloosterman problem not covered by ABL.

## 3. Exact DFI rewrite, integrality and gcd

Fix `n1,n2,h` and the small ABL auxiliary variables. Define

`C=a2 n0 n2 delta1`, `B=n1 delta2`, `m'=C q1`, `n'=B q2`,

and

`A_eff=a1 h (n1-n2)/q0`.

Then the oscillatory factor is exactly

`e(A_eff overline(m')/n')`.

Because `n1 == n2 (mod q0)`, `A_eff` is an integer. On the nonzero-frequency off-diagonal piece `h!=0` and `n1!=n2`, hence `A_eff!=0`. A negative value is handled by conjugation and `|A_eff|`.

The gcd `(m',n')=1` follows factor by factor from ABL support:

- `(delta1 q1,delta2 q2)=1`;
- `(n1,n2)=1`;
- `(n0 n1,q0 delta1 q1 a2)=1`;
- `(n0 n2,q0 delta2 q2 a2)=1`;
- `(delta1 delta2 q1 q2,a2)=1`;
- ABL explicitly proves `(n0 a2,q2 n1 delta2)=1` in checking `(q,cs)=1`.

Thus `a2 n0` is coprime to `B q2`; `n2` is coprime to `n1 delta2 q2`; and `delta1 q1` is coprime to `n1 delta2 q2`. Hence `(Cq1,Bq2)=1`.

DFI Theorems 1–2 do not require an additional condition `(A_eff,m'n')=1`.

## 4. Geometric lengths, sparse norms, and the reflected shift

After ABL removes large auxiliary factors, `q0,n0,delta1,delta2,|a2| <= x^{O(delta)}`. On a dyadic cell,

`q1 ~ Q/(q0 delta1)`, `q2 ~ Q/(q0 delta2)`, `n1,n2 ~ N0/n0`.

Therefore

`m' ~ a2 N0 Q/q0`,

`n' ~ N0 Q/(n0 q0)`.

The `delta1,delta2` factors cancel from the geometric locations. With the main exponent model

`Q=x^(1/2)`, `N0=x^nu`, `M0=x/N0`,

both DFI locations have exponent `1/2+nu+O(delta)`.

The Poisson frequency length satisfies

`H = W^(1+epsilon)/M0`, `W=q0 delta1 q1 delta2 q2`,

so `H=x^(nu+O(delta)+epsilon)`. Since also `|n1-n2|<=x^(nu+O(delta))`,

`|A_eff| <= x^(1+2nu+O(delta)+epsilon)`.

But `M_DFI N_DFI=x^(1+2nu+O(delta))`. Hence the reflected shift is not larger than the product scale by a fixed power: the large target is **not** the fatal part of the DFI/BC mapping.

Although the inflated DFI variables live near size `QN0`, each sparse sequence has only about `Q/(q0 delta_j)` nonzero entries. For unit-size Möbius/smooth coefficients,

`||alpha||_2 ||beta||_2 ~ Q/(q0 sqrt(delta1 delta2))`,

with worst exponent `1/2+O(delta)`. This favorable sparsity is already included in all thresholds below. DFI's geometric `M,N` cannot be replaced by support cardinalities; the L2 norms are precisely where cardinality enters.

## 5. DFI thresholds

Primary source: W. Duke, J. Friedlander, H. Iwaniec, *Bilinear forms with Kloosterman fractions*, Inventiones Mathematicae 128 (1997), 23–43, DOI 10.1007/s002220050135.

Their Theorem 2 gives, for arbitrary complex dyadic coefficients,

`B << ||alpha||_2 ||beta||_2 (a+MN)^(3/8) (M+N)^(11/48+epsilon)`.

Insert the G51 exponents:

- sparse norms: `1/2`;
- `a+MN`: `1+2nu`;
- `M+N`: `1/2+nu`.

The total exponent is

`1/2 + (3/8)(1+2nu) + (11/48)(1/2+nu)`

`=95/96+(47/48)nu`.

Direct `q1 q2` counting has exponent `1`, so this saves iff

`nu<1/94`.

At `nu=1/5` the exact exponent is `569/480`, exceeding direct counting by `89/480`.

DFI Theorem 1 contains a second term proportional to `min(M,N)`. After the sparse norm is inserted, that term has exponent

`1/2 + (1/2+nu)=1+nu`,

which is worse than direct `q1 q2` counting by `x^nu`. The first term alone cannot be retained while discarding the second.

## 6. Bettin–Chandee with the `h` average retained

Primary source: S. Bettin, V. Chandee, *Trilinear forms with Kloosterman fractions*, Advances in Mathematics 328 (2018), 1234–1262, DOI 10.1016/j.aim.2018.01.026, arXiv:1502.00769.

Their theorem bounds

`sum alpha_m beta_n nu_a e(theta a overline(m)/n)`

by the coefficient L2 norms and the two geometric terms

`(AMN)^(7/20+epsilon)(M+N)^(1/4)`

and

`(AMN)^(3/8+epsilon)(AN+AM)^(1/8)`,

with the stated large-shift factor.

For G51 retain `h` as the trilinear `a` variable. In the main exponent model

- `M=N=x^(1/2+nu)`;
- `A=H=x^nu`;
- the three coefficient norms contribute `x^(1/2+nu/2)`;
- `theta=a1(n1-n2)/q0` has exponent `1+nu`;
- therefore `|theta|A/(MN)` has no fixed positive exponent.

The two total exponents are

`39/40+(9/5)nu`,

`15/16+(15/8)nu`.

Direct `q1 q2 h` counting has exponent `1+nu`, hence the two gaps are

`-1/40+(4/5)nu`,

`-1/16+(7/8)nu`.

The exact saving conditions are therefore

`nu<1/32`,

`nu<1/14`.

At `nu=1/5`, the two excesses are exactly `27/200` and `9/80`.

The ABL small auxiliary variables introduce `O(delta)+epsilon` perturbations, so the displayed threshold fractions are the delta-to-zero/main-exponent values. This nuance cannot rescue `nu=1/5`, where the losses have fixed positive margins. Likewise, these are cellwise direct-application barriers; hypothetical cancellation between auxiliary cells before absolute values is not disproved.

## 7. Strongest current loophole found: Wright's partially fixed modulus

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2, revised 2026-08-07, treats

`sum alpha_m beta_n nu_a e(theta a overline(m)/(nR))`

with a fixed denominator factor `R`. This is a serious loophole candidate because G51 has the fixed factor `B=n1 delta2` in the denominator.

Use the natural mapping

- Wright `a=h`, hence `A=x^nu`;
- `m=Cq1`, hence `M=x^(1/2+nu)`;
- `n=q2`, hence `N=x^(1/2)`;
- fixed `R=B=x^nu`;
- `theta=a1(n1-n2)/q0`, exponent `1+nu`;
- coefficient norms `x^(1/2+nu/2)`.

The hypotheses `M << N^2` and `R << M^K` (for the theorem's fixed constant `K`) hold in the target range `nu<1/2`.

After all norm and large-shift factors are inserted, the five terms in Wright's theorem have the following exponent gaps over direct `q1 q2 h` counting:

| term | gap | saving condition |
|---|---:|---:|
| `N^-1/8` | `-1/16+nu` | `nu<1/16` |
| `R^1/8 N^1/8 M^-1/4` | `-1/16+7nu/8` | `nu<1/14` |
| `M^1/10 R^-3/20 A^-1/20 N^-3/20` | `-1/40+9nu/10` | `nu<1/36` |
| `N^3/20 A^-3/20 M^-1/5` | `-1/40+13nu/20` | `nu<1/26` |
| `N^3/8 M^-1/2` | `-1/16+nu/2` | `nu<1/8` |

All five terms occur, so this natural application requires the minimum threshold

`nu<1/36`.

At `nu=1/5`, the five gaps are respectively

`11/80, 9/80, 31/200, 21/200, 3/80`,

all positive. Wright therefore does not repair the critical G51 range. It is a preprint, not a peer-reviewed published theorem, and is used here only as an adversarial loophole check.

Reciprocity does not obviously remove the other fixed factor `C` as well. Replacing `m=Cq1` by `q1` introduces `overline(C) mod Bq2`, which depends on moving `q2`; it is not a fixed numerator coefficient. CRT rewrites move the factor rather than erase it, and no theorem removing both fixed factors while retaining the needed averaging was located.

## 8. Other loopholes attacked

### Sparsity beyond L2 norms

The inflated variables occupy intervals of scale `QN0` but only `Q` values are nonzero. This sparsity is already reflected in the coefficient L2 norms. Classical DFI/BC have no extra support-cardinality parameter, so replacing the geometric lengths by `Q` would be an invalid theorem substitution. A genuinely sparsity-sensitive theorem remains a possible new direction.

### Periodic/character extension

ABL's fixed-conductor character manipulations do not imply arbitrary Möbius modulus weights. A fixed conductor yields finitely many classes; Möbius has no fixed period. Any growing-conductor character expansion would require new uniform estimates.

### Summing `h` first

The phase is linear in `h`, but the coefficient and reciprocal phases include the ABL Fourier/integration parameter and arithmetic inverses. There is no uniform lower bound for distance of the effective frequency to an integer. BC already exploits `h` as an averaged variable. A stronger `h`-first treatment would need new Diophantine information.

### Keeping `n1,n2` instead of freezing them

Retaining `n1,n2` is precisely where ABL obtains crucial higher-dimensional averaging. But they then occur both in the effective numerator and inside the fixed factors `B,C` attached to the reciprocal modulus. Classical DFI/BC do not provide arbitrary coefficients on the resulting full five-variable geometry. Reordering the sums does not by itself move `mu(q1)mu(q2)` into ABL's permitted coefficient slot.

### Factorizing Möbius

A Vaughan/Heath-Brown-type decomposition of `mu(qj)` is **not ruled out**. But merely writing `qj=uv` does not automatically invoke ABL: the moving theorem variable is still the full modulus product, and fixing one factor leaves arithmetic dependence on the remaining moving factor. Balanced pieces become a more multilinear modulus problem. Such a decomposition is an open new route, not a loophole already covered by the cited theorem.

## 9. Current literature check through 2026-08-29

The search targeted the missing feature: arithmetic coefficients on moving Kloosterman modulus variables together with enough additional averaging and a large effective numerator.

- Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, Geometric and Functional Analysis, published 2026-08-21, develops strong bilinear estimates for complete Kloosterman sums with composite external modulus. The modulus is an external/fixed parameter in that framework, not two independently moving Kloosterman-fraction modulus variables carrying Möbius weights. No direct G51 mapping was found.
- Djordje Milićević, Xinhua Qin, Xiaosheng Wu, arXiv:2511.07550, study general bilinear forms with complete Kloosterman sums modulo an arbitrary external modulus. Again, this is not the G51 moving-fraction-modulus interface.
- Valentin Blomer and Alexandru Pascadi, arXiv:2607.24311, obtain stronger bilinear complete-Kloosterman bounds via quadratic characters, but likewise do not state the required two-moving-modulus fraction theorem.
- Thomas Wright, arXiv:2604.25177v2, is the closest new fraction result located and was quantitatively tested in Section 7; it still fails at `nu=1/5`.
- Published Möbius/trace-function results such as Korolev–Shparlinski show that Möbius twists of fixed-modulus trace functions can exhibit cancellation. This is conceptually relevant but does not furnish the ABL moving-modulus quintilinear estimate.

### Withdrawn DRZ claim

Anji Dong, Nicolas Robles and Dirk Zeindler, arXiv:2601.00292, *Bilinear forms with Kloosterman fractions and applications*, carries a correction/withdrawal notice: a missing `L^2` factor changes an `L^5` contribution to `L^7`, and the remaining argument does not yield the claimed improved bound. **No claimed DRZ improvement is used as a theorem in G51.** It is only a record of a failed technique.

### Literature-search verdict

No published theorem was located that simultaneously has all four features needed here:

1. arbitrary/Möbius arithmetic coefficients on both moving `q1,q2` Kloosterman-fraction modulus variables;
2. joint retention of the `n1,n2,h` averaging;
3. tolerance of the reflected large effective numerator;
4. a power saving at `N0=x^(1/5)`.

This is a negative literature-search result, **not** a proof that no such theorem or reformulation exists.

## 10. Precise missing interface

A direct repair of Route021 would require an arithmetic-modulus-weighted ABL/Drappeau-type multilinear dispersion theorem controlling the actual Section 4 phase while retaining `q1,q2,n1,n2,h` jointly. The theorem would need Möbius/general coefficients on `q1,q2`, the exact ABL gcd/congruence restrictions, and uniformity for the large numerator `a1 h(n1-n2)/q0`, with a power saving at `nu=1/5`.

The exponent audits show why merely replacing the ABL quintilinear estimate by an arbitrary-coefficient bilinear or trilinear theorem after freezing variables is insufficient: the fixed factors generated by freezing inflate the geometric Kloosterman lengths faster than the sparse L2 norms can compensate.

## 11. Classification

- ABL Section 4 variable mapping used by Route021: **verified**, after correcting the source typo `s=n0 delta2` to `s=n1 delta2`.
- ABL arbitrary coefficient includes the moving modulus variables `c,d`: **false**.
- A Möbius weight on `q1,q2` can be inserted into `b_{n,r,s}` without a new argument: **false**.
- Exact DFI rewrite and `(m',n')=1`: **verified**.
- The large reflected shift alone makes DFI/BC trivial: **false**; it is comparable to the inflated product scale.
- Route021 omitted the favorable sparse L2 norms: **false**; they are exactly included in the threshold calculation.
- DFI Theorem 2 threshold `nu<1/94`: **verified in the main-exponent model**.
- DFI Theorem 1 rescues the target range: **false for the direct mapping**.
- BC thresholds `nu<1/32` and `nu<1/14`: **verified in the main-exponent model**.
- Wright 2026 partially fixed denominator theorem rescues `nu=1/5`: **false under the natural mapping**; its limiting condition is `nu<1/36`.
- Current fixed/external-modulus Kloosterman-sum improvements directly solve the G51 moving-modulus coefficient problem: **no direct mapping found**.
- DRZ arXiv:2601.00292 claimed improvement is usable as an established theorem: **false; explicitly excluded**.
- Route021 proves impossibility for every future Möbius-specific method: **false**.
- Route021 gives a rigorous theorem-interface mismatch/barrier certificate for the cited ABL/DFI/BC route at `nu=1/5`: **survives audit**.
- Goldbach conjecture: **open**.

## 12. Reproducibility

Detailed source-line checks, derivations, failed loopholes, and literature-search notes are preserved in:

- `outputs/G51/TRACE.md`
- `outputs/G51/exponent_audit.py`
- `outputs/G51/exponent_audit.txt`

The exact rational audit script reproduces:

- DFI Theorem 2 at `nu=1/5`: exponent `569/480`, gap `89/480`, threshold `1/94`;
- DFI Theorem 1 second term: gap `1/5` at `nu=1/5`;
- BC first term: gap `27/200`, threshold `1/32`;
- BC second term: gap `9/80`, threshold `1/14`;
- Wright five gaps at `nu=1/5`: `11/80, 9/80, 31/200, 21/200, 3/80`, overall threshold `1/36`.

No Lean/lake command was run. No push was performed. No Goldbach-workspace file outside `outputs/G51/` was written by this child.

