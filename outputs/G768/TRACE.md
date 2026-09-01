# G768 TRACE

Date: 2026-09-01
Durable child: `goldbach-g768-260901`
Logical session: `s_7a68bd114a8e9056f4a9f9a9`

## 1. Scope and protocol

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G768.md` first. Fixed one adversarial even target `N` throughout. No target averaging was used in a positive argument. No Lean/lake command was run. No push was performed. Writes were restricted to `outputs/G768`.

The task requested a direct attack on `D(N)+T_trunc(N)` while preserving the physical `mu(a)mu(b)log(ga)log(gb)` coefficients.

## 2. Independent reconstruction before relying on Route378

Started from

`R_Lambda(N)=sum_{n<N} Lambda(n)Lambda(N-n)`

and expanded both Lambda factors with `Lambda(m)=-sum_{d|m}mu(d)log d` before positivity.

Reconstructed

`R=sum_{d,e<N}mu(d)mu(e)log d log e C_N(d,e)`.

For `g=(d,e)`, compatibility forces `g|N`. On nonzero Möbius support, `d=ga,e=gb,N=gM` with `g,a,b` pairwise coprime and `mu(d)mu(e)=mu(a)mu(b)`. This gives the exact descended equation `ax+by=M`.

Only after this derivation did I read the frozen `outputs/G745/RESULT.md` and candidate Route378 synthesis. The algebra agrees. I then read frozen/hash-valid `outputs/G750/RESULT.md`, a strict-blind replay. G750 independently confirms the gcd coordinate and correctly warns that literal finite Fourier zero modes depend on the chosen completion coordinate. G768 therefore treats the singular series through a separate cumulative-kernel asymptotic, not as an exact identity for one finite `h=0` term.

## 3. Raw coordinate for G745's Z and D

Observed that `[d,e]=gab` on descended support. Hence

`Z(N)=N sum_{d,e<N,(d,e)|N} mu(d)mu(e)log d log e/[d,e]`.

Likewise

`D(N)=sum_{d,e<N,(d,e)|N} mu(d)mu(e)log d log e*(C_N(d,e)-N/[d,e])`.

This is exact and proved directly by changing variables between `(d,e)` and `(g,a,b)`.

## 4. Truncation attack

Defined

`K_N(X,Y)=sum_{d<=X,e<=Y,(d,e)|N} mu(d)mu(e)/[d,e] log(X/d)log(Y/e)`.

With `u=log X,v=log Y`, checked termwise that

`(u d/du -1)(v d/dv -1)K_N`

equals the same finite sum with weights `log d log e`. Taking `X=Y=N-1/2` therefore recovers `Q_N=Z(N)/N` exactly.

Derived the two-variable Dirichlet series

`F_N(s,t)=sum mu(d)mu(e)/([d,e]d^s e^t)` under `(d,e)|N`.

Local factors:

- `p not | N`: `1-p^(-1-s)-p^(-1-t)`;
- `p | N`: `1-p^(-1-s)-p^(-1-t)+p^(-1-s-t)`.

Factored `F_N=zeta(1+s)^(-1)zeta(1+t)^(-1)H_N` and computed `H_N(0,0)=mathfrak S(N)` exactly.

Corroboration note: frozen `outputs/G171/RESULT.md` already proves the same cumulative-kernel asymptotic in its zero-mode ledger. G768's distinct step is the exact raw rewrite of G745 `Z(N)` and the logarithmic differential identity that converts that existing kernel mechanism into a direct `T_trunc` bound for Route378.

## 5. Primary source for the zero-free/Perron input

Read directly:

`outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`.

The relevant source section proves its coefficient-series lemma using:

1. extraction of `1/zeta(1+s)`;
2. finite Perron formula;
3. a classical zeta zero-free contour;
4. bounds for the target-prime Euler product and derivatives;
5. `T=exp(c sqrt(log R))`, giving exponential-in-sqrt-log decay.

Adaptation here is two-dimensional but structurally simpler at the scale used: `X,Y=N-1/2`, so `log X,log Y` are comparable to `log N`. Shift `s` and `t` sequentially inside a fixed-slack zero-free rectangle. The two `1/zeta` zeros cancel one power of each Perron `1/s^2,1/t^2`, leaving residue `H_N(0,0)=S(N)`. The remaining integrals are `polylog * exp(-c sqrt(log N)+o(sqrt(log N)))`.

First `u,v` derivatives insert only polynomial log/conductor factors, so by taking spare logarithmic power the same estimate applies after the differential operator.

Conclusion reached:

`Q_N=S(N)+O_A(log^{-A}N)` for every fixed A,

hence

`T_trunc(N)=O_A(N log^{-A}N)`.

This is the main positive G768 lemma.

## 6. Reciprocal remainder

For `(a,b)=1`, with `T_a=floor((M-1)/a)`, wrote the exact finite completion

`C_M(a,b)=T_a/b + (1/b) sum_{1<=h<b} e_b(-hM inv(a)) sum_{x<=T_a}e_b(hx)`.

Kept the coefficient `mu(a)mu(b)log(ga)log(gb)` intact. The moving `T_a` is coupled to `a`; no theorem was applied before smooth localization.

## 7. Reciprocity

Proved

`inv(a)/b + inv(b)/a = 1/(ab) mod 1`

for coprime `a,b`, so

`e_b(-hM inv(a))=e_a(hM inv(b))*e(-hM/(ab))`.

Conclusion: exact symmetry/phase perturbation, but no dyadic length reduction.

## 8. Primary Bettin--Chandee source and G768 mapping

Read directly:

`outputs/G55/bettin_chandee_primary.tex`, Theorem `thm:boundTri`, Remark `ptrmk`, and proof introduction.

The theorem treats

`sum alpha_m beta_n nu_r e(theta r inv(m)/n)`

with arbitrary coefficient sequences and gives the two terms with exponents `7/20` and `3/8` quoted in RESULT.

For a smooth G768 box `a~A,b~B`, primal progression length is `X~M/A`; Poisson dual length is `H~AB/M`; theorem variables are `(m,n,r,theta)=(a,b,h,-M)`. The conductor is `1+M H/(AB)~1`. Restoring the Poisson prefactor and the three L2 norms gives

`E1 << M^(3/20)(AB)^(7/10)(A+B)^(1/4) M^eps polylog`,

`E2 << (AB)^(7/8)(A+B)^(1/8) M^eps polylog`.

Exponent audit:

- center `(1/2,1/2)`: `39/40`, `15/16`;
- root `alpha+beta=1`: first term allows both exponents in `(2/5,3/5)`;
- symmetric `alpha=beta=t`: first term binds at `t<17/33`;
- at `t=21/40`: first term is `1+13/800`.

This reproduces the relevant Route088/G165 geometry independently in the G768 variables.

## 9. Common gcd blocks

Noted that after exact descent the common sign is `mu(g)^2=1`. There is no legal hidden `mu(g)` to reuse across gcd blocks.

If a fixed-margin block bound gives `(N/g)^(1-delta)`, summing `g|N` costs only `N^{o(1)}` and preserves the fixed power saving. Conversely, gcd aggregation does not rescue a block with exponent >=1.

## 10. Divisor switching

Regrouped `ax+by=M` by `delta=(x,y)`, writing `x=delta r,y=delta s,M=delta K,(r,s)=1`. Then `ar+bs=K`, and fixed `(r,s)` gives

`b=(K-ar)/s`, `ar=K mod s`.

The physical incidence coefficient becomes a fixed-target affine correlation of `mu(a)` with `mu((K-ar)/s)`, including the inherited logarithms and coprimality. The slice `r=s=1` is the reflected correlation `sum_a mu(a)mu(K-a) ...`.

Conclusion: divisor switching is exact but, if quotient slices are estimated separately, it exposes a difficult every-target two-Möbius correlation rather than an easier divisor sum.

## 11. Current primary-source raid for that interface

Checked the live primary arXiv records on 2026-09-01:

- Jizhou Guo, `arXiv:2608.23500`, *Quantitative Logarithmic Chowla Correlations Uniformly over Growing Shifts*. The source explicitly says its result is logarithmically weighted and that ordinary Cesàro two-point Chowla remains open even for shift 1.
- Terence Tao and Joni Teräväinen, `arXiv:2512.01739v2`, *Quantitative correlations and some problems on prime factors of consecutive integers*. Current v2 dated 2026-04-25; quantitative natural-average correlation results permit exceptional outer scales.
- Anji Dong, Nicolas Robles, Dirk Zeindler, `arXiv:2601.00292`. The live record is withdrawn; its comment says a missing `L^2` changes `L^5` to `L^7` and the argument no longer gives the claimed improved bound. It is not used positively.

No claimed 2026 theorem found here supplies every-target unweighted cancellation for the divisor-switched G768 slice.

## 12. Wright fixed-factor check

Read current local primary TeX:

`literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, Theorem `BCimprovement`.

It improves a reciprocal denominator `nR` when `R` is fixed across the trilinear family and explicitly states that `R=1` recovers Bettin--Chandee. In a complete G768 denominator shell no power-sized `R` is fixed globally; exposing one creates a moving family requiring restoration. Marked as fixed-slice help only.

## 13. Exact finite diagnostics

Created only under `outputs/G768`:

- `finite_reciprocal_check.py`;
- `finite_reciprocal_check.txt`.

For `N=30,60,100,120`, checked direct `R_Lambda`, exact raw `Z+D`, and the gcd-descended physical sum. Numerical errors were at floating-point roundoff. Also checked reciprocity on 2432 tuples.

Output ends `G768_FINITE_DIAGNOSTIC=PASS`.

SHA-256:

- `finite_reciprocal_check.py`: `f71896f8bb41d0c0812b907c7d5b72cae528e20cc589c4dfe91572104f6e91b6`;
- `finite_reciprocal_check.txt`: `1c8019b350ae74256953522a1ed5a0665c6f20108d6d5224e1bbaf098940bdb2`.

Finite checks are diagnostic only.

## 14. Final classification before freeze

- G745 exact coordinate: independently reconstructed, then frozen evidence compared.
- `T_trunc=O_A(N/log^A N)`: proved lemma with primary-source-audited classical contour input.
- direct BC complete smooth-box region: literature-dependent proved application.
- reciprocity: exact but exponent-neutral.
- divisor switching: exact; exposes uncovered two-Möbius fixed-target correlations.
- Wright: only fixed-factor slices.
- Dong--Robles--Zeindler advertised improvement: inadmissible/withdrawn.
- `D(N)=o(N)`: open theorem target.
- Goldbach: OPEN.


## 15. Freeze, validation, and durable completion preparation

- `RESULT.md` frozen read-only.
- Final `RESULT.md` SHA-256: `92b163e0b475c7a8a6bbc44bb0650ca16b48e17abe3f237d335187173a646e5b`.
- `RESULT.sha256` written and independently re-read; hash match passed.
- UTF-8 strict decode and trailing-whitespace checks passed for G768 text artifacts.
- `finite_reciprocal_check.py` executed successfully after the final diagnostic extension; output ends `G768_FINITE_DIAGNOSTIC=PASS`.
- Local Shell secret scan on `outputs/G768/**/*` returned no findings after the sidecar was written.
- Scoped Git status is `?? outputs/G768/`; numerous sibling output directories are concurrently untracked in the shared workspace and were not modified by G768.
- No Lean/lake command was run. No push was performed.
- Durable LWS child `goldbach-g768-260901` was bound to logical session `s_7a68bd114a8e9056f4a9f9a9` before completion.
- Durable completion recorded successfully: status `completed`, legacy state `COMPLETED`, completion ref `outputs/G768/RESULT.md#sha256=92b163e0b475c7a8a6bbc44bb0650ca16b48e17abe3f237d335187173a646e5b`.
