# G56 RESULT -- weighted semiprime dispersion / Bettin-Chandee hostile audit

Date: 2026-08-29  
Durable child: `goldbach-g56-260829`  
Logical session: `s_b81d96f4d3f99c00ed38b635`

## Executive verdict

**The central Route033 reconstruction survives, but not verbatim.** I find no fatal obstruction to retaining balanced-squarefree-semiprime support, `(q,a)=1`, and the Route006 `log q` inside arbitrary one-variable modulus coefficients all the way to the published Bettin-Chandee (BC) nonzero-frequency estimate. The key reason is that BC really does allow arbitrary complex coefficient sequences, while the dangerous `q_0>1` sector can be removed *before* BC using the semiprime support.

Three corrections are required.

1. **Route033's generic `K=S^(1/2)` large-gcd citation is not source-uniform at the sub-power lower endpoint.** Drappeau's displayed tail sits inside a fixed `N>=x^eta`/small-target argument and excludes the exact equality case using those hypotheses. For Goldbach-sized `a` and `S=exp((log x)^(1/10))`, the safe proof is to remove `ms=a` directly and bound `s_1=s_2` and shared-modulus-prime sectors from the semiprime structure. These direct bounds are stronger than the claimed tail.

2. **The complete fine cell does not have a uniform fixed `x`-power saving down to sub-power S.** The nonexact short-copy diagonal contributes
   `D_diag << x S^(-1/2) log^C x`,
   which is stretched-exponentially (hence arbitrarily logarithmically) small at the lower endpoint, but not `x^(1-c)` with fixed c. The BC off-diagonal itself does have a fixed power.

3. **For fixed `Q=x^(1/2+kappa)`, remove the exact `ms=a` term before Cauchy.** Treating its Cauchy square by `Q^2` is harmless only when `kappa=o(1)`; for fixed kappa it would create a fake `kappa<nu/2` restriction. Directly in the original sum,
   `D_exact << Q x^o(1)`,
   so it is negligible throughout the true BC range.

With these repairs, the localized weighted MP-AM lemma required by Route032 is valid in the root-adjacent balanced-semiprime cell, with arbitrary logarithmic saving after all fine-cell/polylogarithmic losses. More generally, for

`S=x^nu`, `Q=x^(1/2+kappa)`, `M=x/S`,

the exact BC second-moment gaps are

`g1 = -1/40 + (33/20) kappa + (9/5) nu`,

`g2 = -1/16 + (15/8) kappa + (15/8) nu`.

Thus the published BC estimate gives a power saving precisely (up to the usual strict epsilon margin) when

`66 kappa + 72 nu < 1`,

`kappa + nu < 1/30`.

For the relevant nonnegative kappa range the first is limiting. Uniformly for every `nu<=1/100`, one needs

`boxed: kappa < 7/1650`.

At `kappa=0`, `nu=1/100`, the limiting second-moment gap is exactly `-7/1000`, hence `-7/2000` after the outer Cauchy inequality before epsilon/polylog bookkeeping.

This result removes only the specified localized theorem-interface obstruction. It is **not** a proof of Goldbach and does not settle other Heath-Brown layers, the global signed aggregate, switching, or all modulus boxes.

---

## 1. Primary-source conclusions

### ABL does not itself allow arbitrary moving q-coefficients

In `literature/assing_blomer_li_2005.13915.tex`, ABL Theorem `thm-dr` starts at line 206. Its arbitrary sequence is `b_{n,r,s}`; the moving `c,d` variables sit in a smooth function. Therefore one cannot simply attach the semiprime arithmetic weight to ABL's moving `c,d` variables and quote that theorem.

ABL line 648 explicitly introduces `delta_1,delta_2` by Mobius inversion to detect `(q_1q_2,a_1)=1`; lines 672-727 then perform Poisson/Fourier normalization and map into `thm-dr`.

This confirms the original Route021 obstruction against a naive ABL application.

### BC has exactly the coefficient flexibility needed

Task-local primary source:

`outputs/G56/bettin_chandee_primary.tex`

SHA-256:

`6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`.

BC lines 190/198 state that the coefficient sequences are arbitrary; Theorem `thm:boundTri` begins at line 200. There is no multiplicativity, density, or smoothness hypothesis on them. Thus after fixing the two short primes, each denominator coefficient may contain simultaneously:

- balanced-semiprime support;
- `(q,a)=1`;
- a dyadic/fine support indicator;
- the actual Route006 `log^C q` weight (at only polylog cost);
- a Mellin phase of modulus one.

BC lines 210-218 also allow a controlled smooth perturbation of the phase. This gives a clean way to retain ABL's first "flat" phase without performing partial summation through an arbitrary arithmetic coefficient.

### Drappeau's algebra is stable under pair weights, but his generic tail has contextual hypotheses

Task-local source:

`outputs/G56/drappeau_src/divtm-siegel.tex`

SHA-256:

`871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763`.

Drappeau lines 977-990 are the pre-dispersion Cauchy expansion. Lines 1067-1072 show `X_2=X_3` by a pairwise character-orthogonality calculation. Lines 1154-1169 express `X_1-X_3` through `u_R(...;(q_1,q_2))`, so on `q_0=1` it vanishes exactly. Multiplying each pair by `lambda(q_1) conjugate(lambda(q_2))` preserves both identities.

However, the generic `q_0,n_0` tail at lines 1084-1095 is proved in the surrounding theorem regime `N>=x^eta` and with hypotheses used to exclude an exact equality. It is not a verbatim source for the Goldbach-sized-a/sub-power-S statement made in Route033. The direct structural bounds below are the safe repair.

---

## 2. Exact weighted dispersion algebra

For one repaired medium-prime fine cell, write

`D = sum_m alpha_m sum_s beta_s sum_q lambda_q K_q(ms)`,

where

`K_q(u)=1_{u==a (mod q)} - 1_{(u,q)=1}/phi(q)`.

Because every supported modulus is a squarefree semiprime `q=pr` whose prime factors exceed a chosen `R`, every nonprincipal character modulo q has conductor `p,r`, or `pr`; hence `u_R=u_1` pointwise on the support. There is no low-conductor remainder.

Cauchy gives

`|D|^2 <= M log^C x * T`,

`T=sum_m |sum_s beta_s sum_q lambda_q K_q(ms)|^2`.

Every pair `(q_1,q_2)` in T carries exactly

`lambda(q_1) conjugate(lambda(q_2))`.

No positivity or multiplicativity is used. In the centered-kernel expansion the four pieces are hard-hard, hard-mean, mean-hard, mean-mean; equivalently they are the specialized `S_1,S_2,conjugate(S_2),S_3`.

The actual `log q` weight only enlarges the coefficient norms by fixed powers of `log x`; it can be normalized to a 1-bounded coefficient if desired.

---

## 3. Remove `ms=a` before Cauchy

The exact equality is the one place where a fixed kappa can be mishandled.

If `ms=a`, then m is determined by the prime s. There are only `x^o(1)` relevant prime divisors s of a, and trivially at most `Q` supported moduli. Hence

`D_exact << Q x^o(1) = x^(1/2+kappa+o(1))`.

This is power-saving in the entire BC range. Removing it before the square is essential if one wants an exact fixed-kappa envelope; it prevents the artificial constraint `kappa<nu/2` that would arise from the crude Cauchy mass `Q^2`.

After this removal every hard congruence has a nonzero difference `ms-a`, so large-prime divisor counting is legitimate.

---

## 4. Direct `s_1=s_2` and shared-prime estimates

### Short-copy diagonal

For `s_1=s_2=s` and `ms-a !=0`, a supported hard modulus must divide a fixed nonzero `O(x)` integer. Since every modulus prime factor is at least `x^(1/4-rho)`, there are only `O_rho(1)` such supported semiprime divisors. Also `sum_q |lambda_q|/phi(q)<<log^C x`. Therefore

`T_diag << x log^C x`,

and

`D_diag << x S^(-1/2) log^C x`.

This is arbitrary-logarithm saving for `S>=exp((log x)^(1/10))`, but not a uniform fixed x-power at the bottom endpoint.

### Shared modulus prime (`q_0>1`)

On `s_1!=s_2`, if `q_1,q_2` share a prime p, two hard congruences imply

`m(s_1-s_2)==0 (mod p)`.

The target coprimality makes m invertible modulo p, and `|s_1-s_2|<p`, contradiction. Hence hard-hard vanishes identically in the shared-prime sector.

Let `P_min>=x^(1/4-rho)` be the smaller prime-factor scale and `P_max<=Q/P_min` the larger. Counting ordered modulus pairs sharing a prime and bounding the remaining centered pieces gives

`T_shared << S^2 log^C x ( M/P_min + P_max )`.

Thus, relative to `MS^2=xS`,

`T_shared/T0 << x^(-1/4+rho) + x^(-3/4+kappa+rho+nu)`.

After Cauchy this is a large fixed saving. No BC theorem is needed for any `q_0>1` term, so no joint coefficient `lambda_{q_0q_1} conjugate(lambda_{q_0q_2})` survives into the BC application.

This is the robust replacement for Route033's generic `K=S^(1/2)` tail argument.

---

## 5. Main sector zero frequency and the delta issue

After the preceding removals,

`q_0=n_0=1`, `s_1!=s_2`, `(q_1,q_2)=1`.

For each fixed pair, the four centered zero-frequency densities are all exactly `1/(q_1q_2)`. Therefore they cancel pointwise:

`1-1-1+1=0`.

The common complex lambda-pair does not affect this. The hard-mean floor errors total at most

`Q S^2 log^C x`,

which is smaller than `xS` by `x^(-1/2+kappa+nu+o(1))`; the mean-mean floor error is smaller still.

ABL introduces `delta_1,delta_2` because its final `thm-dr` needs the moving denominator variables to remain smooth. In the present main sector the final theorem is BC, whose q-denominator coefficients are arbitrary. We can set the q coefficient to zero unless `(q,a)=1`; then every inverse used in CRT/Poisson is valid pointwise. No later algebra forces a Mobius expansion of this support condition.

So the correct statement is not "ABL permits arbitrary q weights"; it is:

> after ABL/Drappeau dispersion has been specialized to the coprime main sector, replace ABL's final `thm-dr` step by BC and keep all one-variable q arithmetic in the BC coefficients.

That proof reorganization is valid.

---

## 6. CRT phase, first phase, Mellin factor, and BC map

For the hard-hard main sector, the CRT solution satisfies

`mu/(q_1q_2) == a/(q_1q_2s_1) + a(s_1-s_2) overline(q_1s_2)/(s_1q_2) (mod 1)`.

The omitted ABL term has denominator one and is trivial. I independently checked the identity on four exact finite examples; see `outputs/G56/crt_phase_check.txt`.

Poisson gives

`H ~ Q^2/M`.

Fix `s_1!=s_2` and define

`m_BC=s_2q_1`, `n_BC=s_1q_2`, `a_BC=h`, `theta=a(s_1-s_2)`.

Then the main phase is

`e(theta h overline(m_BC)/n_BC)`.

All BC gcd conditions hold because the q moduli are coprime, the two s are distinct primes, and every modulus prime factor is much larger than s.

The first CRT phase becomes

`f_h(m_BC,n_BC)=a h s_2/(m_BC n_BC)`.

BC's published perturbation remark applies with `X<<|a|HS`, and

`X/(S^2Q^2) << |a|/x = x^o(1)`.

Thus arbitrary lambda causes no partial-summation obstruction.

The Poisson Fourier amplitude `F(xi q_1q_2)` is smooth. Mellin inversion on a dyadic product box writes it as an integral of `q_1^(it)q_2^(it)`. For fixed s-pair, those become one-variable unit phases on `m_BC` and `n_BC`. There is no coefficient depending on the opposite denominator. The same operation is what is required to make Route032's selected-prime `w(st/X)` localization genuinely separable before the long variables are merged.

---

## 7. Exact `nu,kappa` envelope

Let

`Q=x^(1/2+kappa)`, `S=x^nu`, `M=x^(1-nu)`, `H=Q^2/M=x^(nu+2kappa)`.

For fixed `s_1,s_2`, the complete BC inner exponents, including the sparse q norms `Q^(1/2)` twice and the h norm `H^(1/2)`, are

`e1 = 39/40 + (73/20)kappa + (9/5)nu`,

`e2 = 15/16 + (31/8)kappa + (15/8)nu`.

Restoring the `S^2` outer pairs and the Poisson/Fourier factor

`M/Q^2=x^(-nu-2kappa)`,

then comparing with the second-moment target `MS^2=xS`, gives

`boxed g1 = -1/40 + (33/20)kappa + (9/5)nu`,

`boxed g2 = -1/16 + (15/8)kappa + (15/8)nu`.

Therefore the strict BC saving region is

`boxed 66 kappa + 72 nu < 1`,

`boxed kappa + nu < 1/30`.

For `0<=kappa<1/66`, the first inequality is the limiting one, so

`nu < (1-66kappa)/72`.

At the Route032 endpoint `nu=1/100`,

`boxed kappa < 7/1650 ~= 0.004242424...`.

At `kappa=0,nu=1/100`:

`g1=-7/1000`, `g2=-7/160`.

The outer Cauchy halves the limiting saving to `7/2000` before epsilon/polylog losses.

Reproducible exact arithmetic:

- `outputs/G56/exponent_audit.py`;
- `outputs/G56/exponent_audit.txt`.

At `kappa=7/1650,nu=1/100`, `g1=0` exactly, so the inequality must be strict.

---

## 8. Corrected weighted cell bound

Define

`c_BC(nu,kappa) = 1/2 min(1/40-(33/20)kappa-(9/5)nu, 1/16-(15/8)(kappa+nu))`.

When `c_BC>0`, the specialized reconstruction gives (with fixed log powers suppressed)

`|D| << Q x^o(1)`

`      + x S^(-1/2)`

`      + x[x^(-1/8+rho/2)+x^(-3/8+kappa/2+rho/2+nu/2)]`

`      + x*x^(-1/4+kappa/2+nu/2)`

`      + x*x^(-c_BC+o(1))`.

The terms are respectively: exact equality, short diagonal, shared modulus prime, coprime centered floor error, and BC nonzero frequency.

For `Q=x^(1/2+o(1))` and `Y<=S<=x^(1/100)`, every fine cell is therefore `O_A(x/log^A x)` for every fixed A after restoring the polylogarithmic number of Mellin/fine/dyadic pieces. This is enough for Route032.

For a fixed beyond-square-root exponent, the localized analytic lemma remains valid under the explicit inequalities above, but nothing in G56 asserts that all other pieces of the Goldbach argument reach the same fixed Q range.

---

## 9. Classification of the hostile checks

| Question | G56 verdict |
|---|---|
| Can arbitrary complex lambda pass pre-dispersion Cauchy? | **Yes.** It becomes the common pair factor `lambda(q1) conjugate(lambda(q2))`. |
| Does `X_2=X_3` fail for complex lambda? | **No.** Drappeau's identity is pairwise; direct centered zero-frequency cancellation is also pointwise. |
| Is `X_1-X_3` zero on `q_0=1`? | **Yes exactly**, because `u_R(.;1)=0`. |
| Can balanced-semiprime support stay in BC coefficients? | **Yes.** BC coefficients are arbitrary. |
| Can `(q,a)=1` stay there rather than introducing `delta_1,delta_2`? | **Yes in the specialized BC proof.** This is a reorganization, not an ABL `thm-dr` application. |
| Can `log q` stay there? | **Yes**, at fixed polylog norm cost. |
| Does q0>1 create a joint coefficient that BC cannot factor? | **No**, because the entire shared-prime sector is removed directly before BC. |
| Is Route033's generic `K=S^(1/2)` tail citation valid verbatim down to sub-power S with Goldbach-sized a? | **Not established by the cited source.** Replace it by the direct diagonal/shared-prime proof. |
| Does the shared-prime hard-hard sector survive? | **No.** It vanishes identically for `s1!=s2`. |
| Does `s1=s2` have a uniform fixed x-power saving at `S>=Y`? | **No.** It gives `S^-1/2` after Cauchy, which is nevertheless arbitrary-log saving. |
| Is the exact `ms=a` term harmless for fixed kappa if left inside Cauchy? | **Not with the root-adjacent Q^2 argument.** Remove it before Cauchy; then it is `Q x^o(1)`. |
| Is the ABL CRT phase correct after setting q0=n0=a2=1 and omitting delta? | **Yes**, independently finite-checked. |
| Does the first CRT phase force smooth lambda? | **No.** BC's perturbation remark handles it with O(1) phase factor. |
| Does Mellin separation make one BC coefficient depend on the opposite denominator? | **No.** After fixing the s-pair it separates into one-variable unit phases. |
| Are all BC gcd conditions satisfied? | **Yes** on the coprime, distinct-short-prime sector. |
| Exact root threshold at kappa=0? | **nu<1/72** (first BC term); second gives `nu<1/30`. |
| Exact fixed-kappa envelope? | **`66kappa+72nu<1` and `kappa+nu<1/30`.** |
| Uniform for every `nu<=1/100`? | **Requires `kappa<7/1650`** (strict). |
| Does this prove Goldbach? | **No.** |

---

## 10. Deliverables / reproducibility

G56 files:

- `TRACE.md` -- detailed source audit and derivation;
- `RESULT.md` -- this self-contained verdict;
- `exponent_audit.py`, `exponent_audit.txt` -- exact rational `nu,kappa` arithmetic and easy-sector gaps;
- `crt_phase_check.txt` -- finite exact CRT identity checks;
- `bettin_chandee_primary.tex` -- task-local BC primary source;
- `drappeau_1504.05549v4_source` and `drappeau_src/*` -- task-local Drappeau primary source package.

ABL primary source was read in place and not modified. No Lean/lake command was run. No push was performed.
