# G333 TRACE — open `kappa=mu*mu` inside Route125 off-zero before BC compression

Date: 2026-08-30
Durable child: `goldbach-g333-260830`
Logical session: `s_9c5a5981edb4e3be8892ab8b`
Run: `r_06383d22a6d5c38c841f4837`

## 0. Scope discipline

Task G333 is not marked as an independent duplicate, so there was no sibling RESULT/TRACE embargo. I nevertheless derived the κ-opening from the task, protocol, current parent synthesis, and primary theorem sources rather than importing another child's derivation.

No Lean/lake command was run. No push was run. All Goldbach-workspace writes were confined to `outputs/G333`. LWS registry/control-plane mutations occurred only in the separate LWS repository as explicitly required for binding/completion.

The task asks only about the Route125 **nonzero** exterior. Routes128/135 already hostile-certify the zero frequency, so I did not reopen it as a live obstruction.

## 1. Sources read independently

Project files and SHA-256:

- `tasks/G333.md`
  `64e9538374e679987afb4041974476f70e54c4e29bed77da6e5a823bad9b5b20`
- `00_RESEARCH_PROTOCOL.md`
  `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`
  `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`
- `synthesis/PARENT_ROUTE_127_derivative_actual_modulus_TypeI_deletion_candidate.md`
  `82f91b3cd33bb7124ffc5dd26d953fa45b71b61fce7af0d5e12d474db5c8ac0f`
- `synthesis/PARENT_ROUTE_128_log_lift_zero_mode_deletion_candidate.md`
  `5d3710eb983071cab6b1311675622e895c71dfc4773fc19405957738d8985918`
- `synthesis/PARENT_ROUTE_132_withdrawn_DRZ_v1_guardrail.md`
  `f3558eada47c5c735558f7977b8a29dcf9b64aba50411d6084d554563c8d7015`
- `synthesis/PARENT_ROUTE_135_complete_log_lift_BC_smooth_box_theorem.md`
  `024cd34b8d0c0bffa2161c9d5b1d18cc1ae04ae22444fe38c212a4cfdd38c153`
- `synthesis/PARENT_ROUTE_136_wave3_live_obstruction_map.md`
  `0579f15ea07f8c6af1ba8fa8795e763c97baa0d95d02f37f04f6fffaf19a501c`
- `synthesis/PARENT_ROUTE_138_prePoisson_Maynard_loglift_factorable_H5_candidate.md`
  `500f1c78afe7e50b626cf43364f5996cac2c0da1d51bdca1cab81542d2d91842`

Primary theorem sources:

1. Bettin--Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769v1 / Adv. Math. 328 (2018), 1234--1262.
   Local compressed source SHA:
   `2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`.
   Decompressed TeX copied under `outputs/G333/bettin_chandee_source.tex` for audit.
   Theorem 1 is on arXiv PDF p.2. The source also contains the reciprocity perturbation remark and the final equation labelled `unconditional`.

2. Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2 (revision 2026-08-07).
   Local source archive SHA:
   `dc6d5309d2a5cfc87e6f5fd02d1a39855683fb15e330928e46b39e053917a3e2`.
   Correctly extracted under `outputs/G333/wright_src/`; main TeX is `b-c_with_fixed_R_4.tex`.
   Theorem 2.1 is on arXiv PDF p.4 and in source lines around the `BCimprovement` theorem.
   During inspection I first gunzipped the tar archive to a file named `wright_source.tex`; after identifying the tar header, I extracted the archive correctly and deleted that mistaken child-owned blob. No file outside G333 was touched.

3. Duke--Friedlander--Iwaniec, *Bilinear forms with Kloosterman fractions*, Invent. Math. 128 (1997), 23--43.
   Primary PDF downloaded from W. Duke's UCLA page into G333:
   `outputs/G333/duke_friedlander_iwaniec_1997.pdf`, SHA
   `b56987587a54034ee441bb22fd95be8eeceaadb6e67f299b2589447c5242eb32`.
   `pdftotext` extraction is also stored under G333. Theorem 2, equation (1.5), is printed p.24; Theorem 3, equation (1.6), follows there.

The withdrawn Dong--Robles--Zeindler v1 theorem was not used.

## 2. Starting geometry

Route125 gives a lifted dyadic box
\[
\mathcal S=-\sum_{ab+mf=N}\mu(a)\kappa(m)
\frac{\log b\log f}{\log(mf)}W,
\qquad \kappa=\mu*\mu,
\]
with `A=N^alpha`, `M=N^beta`, `MF~N`. Its hostile-certified BC nonzero exponents are
\[
E_1=\frac7{10}(\alpha+\beta)+\frac14\max(\alpha,\beta)+\frac3{20},
\]
\[
E_2=\frac78(\alpha+\beta)+\frac18\max(\alpha,\beta).
\]
At `alpha=1/2`, `E_1=1/2+19 beta/20`, so the first wall is exactly `beta=10/19`; `E_2=293/304<1` there.

G333 opens
\[
\kappa(m)=\sum_{rs=m}\mu(r)\mu(s)
\]
before any coefficient norm.

## 3. Exact squarefree overlap decomposition

On nonzero Möbius support, `a,r,s` are squarefree. Let
\[
d=(r,s),\quad r=dr_1,\quad s=ds_1.
\]
Then `d,r_1,s_1` are pairwise coprime. Define
\[
u=(a,d),\quad v=(a/u,r_1),\quad w=(a/(uv),s_1),
\]
and residuals
\[
d=ud_0,\quad r_1=vr_0,\quad s_1=ws_0,\quad a=uvw a_0.
\]
All seven residual/overlap variables are pairwise coprime. Hence
\[
a=uvw a_0,\quad r=uvd_0r_0,\quad s=uwd_0s_0.
\]
The Möbius product is
\[
\mu(a)\mu(r)\mu(s)
=\mu(u)^3\mu(v)^2\mu(w)^2\mu(d_0)^2
 \mu(a_0)\mu(r_0)\mu(s_0)
=\mu(u)\mu(a_0)\mu(r_0)\mu(s_0).
\]
Thus the two new signs have not been discarded; common-overlap signs disappear by exact squaring.

Also
\[
(a,rs)=uvw=:g,
\]
and
\[
ab+rsf
=g[a_0b+u d_0^2r_0s_0f].
\]
So a populated layer forces `g|N`. With `N_0=N/g`, `U=u d_0^2`,
\[
a_0b+U r_0s_0f=N_0,\qquad (a_0,Ur_0s_0)=1.
\]

This decomposition was checked exactly in `kappa_open_checker.py` for 79,507 squarefree triples `a,r,s<70`, including the sign identity and the additive factorization for multiple `b,f` values.

## 4. Poisson and reciprocity

Let the opened factors be dyadically `r~R`, `s~S`, `RS~M`. By symmetry orient `R>=S`; only `O(log N)` factor-pair boxes occur for a fixed M-box.

In one gcd layer:
\[
A_0\asymp A/g,
\]
\[
R_0\asymp R/(uvd_0),\qquad
S_0\asymp S/(uwd_0),\qquad
U=u d_0^2.
\]
The reduced product has size `U R_0 S_0~M/g`.

For fixed `a_0,r_0,s_0`, solve the reduced equation for the smooth variable `f`:
\[
f\equiv N_0\overline{Ur_0s_0}\pmod{a_0}.
\]
Poisson gives prefactor `F/A_0` and frequency length
\[
H_g\asymp A_0/F\asymp AM/(gN).
\]
The nonzero phase is exactly
\[
e(N_0h\overline{Ur_0s_0}/a_0).
\]
Reciprocity yields
\[
e(N_0h\overline{Ur_0s_0}/a_0)
=e(-N_0h\overline{a_0}/(Ur_0s_0))
 e(N_0h/(a_0Ur_0s_0)).
\]
The correction is smooth on each dyadic box. For the negative Wright audit I grant favorable `N^{o(1)}` product separation of this smooth factor; failure persists even under that favorable assumption.

## 5. BC dichotomy

Bettin--Chandee Theorem 1 has only three varying theorem slots and accepts arbitrary `L^2` coefficients.

If `r,s` are both kept inside the denominator coefficient, then their coefficient is exactly
\[
\sum_{rs=m}\mu(r)\mu(s)=\kappa(m),
\]
which is Route125 again. This is the forbidden trivial regrouping and gives no new range.

If one factor, say `s`, is fixed outside the theorem, its `mu(s)` sign survives until the theorem is applied, but BC is pointwise in that outer factor. The sign must then be lost and the whole S-family restored. Wright's partially-fixed-modulus theorem is specifically stronger for this orientation, so I audited Wright rather than claiming a weaker BC improvement.

This gives a useful structural fork: either retain the second Möbius factor by regrouping and return to Route125, or expose it as an outer fixed-modulus factor and pay its family after the available theorem.

## 6. Wright map

Wright Theorem 2.1 is for
\[
\mathcal B(M,N,A;R)=
\sum_{a,m,n\atop(m,nR)=1}
\alpha_m\beta_n\nu_a e(\vartheta a\bar m/(nR)),
\]
under `M<<N^2` and `R<<M^C`, with arbitrary coefficient sequences. Its five parenthetical terms are exactly those copied in RESULT.md.

Fix the smaller factor `s_0`. Use
\[
A_{th}=H_g,\quad M_{th}=A_0,\quad N_{th}=R_0,
\quad R_{th}=Us_0,\quad \vartheta=-N_0.
\]
The theorem coprimality condition is exact. The conductor is
\[
1+|N_0|H_g/(A_0R_0)\asymp1+Us_0,
\]
so with the explicit `R_th^{1/4}` the fixed factor costs `R_th^{1/2}`.

On the generic gcd-free layer, write
\[
S=N^\sigma,\quad R=N^{\beta-\sigma},\quad0\le\sigma\le\beta/2.
\]
Coefficient L2 norms contribute `(A R H)^{1/2}`, Wright's length factor contributes another `(A R H)^{1/2}`, Poisson contributes `F/A`, fixed factor/conductor contributes `S^{1/2}`, and summing the pointwise theorem over all `s~S` contributes `S`. The common base is
\[
(F/A)(ARH)S^{3/2}=A M S^{1/2}.
\]
This gives the five exponents
\[
W_1=\alpha+7\beta/8+5\sigma/8,
\]
\[
W_2=3\alpha/4+9\beta/8+\sigma/2,
\]
\[
W_3=21\alpha/20+4\beta/5+\sigma/2+1/20,
\]
\[
W_4=13\alpha/20+\beta+7\sigma/20+3/20,
\]
\[
W_5=\alpha/2+11\beta/8+\sigma/8.
\]
The statement/proof discrepancy in Wright's third `A` exponent cannot help because `W_4` binds.

For `alpha=1/2`, every formula worsens as the fixed-factor exponent `sigma` grows. Therefore the most favorable possible orientation is `sigma=0`. Then
\[
W_4=19/40+\beta,
\]
so Wright reaches only `beta<21/40`. At `beta=10/19`, the exact five values are
\[
73/76,147/152,757/760,761/760,37/38.
\]
The fourth exceeds one by exactly `1/760`.

The generic theorem hypothesis `A_0<<R_0^2` is valid near the wall: `alpha<=2(beta-sigma)` follows from `sigma<=beta/2` and `beta>1/2`. Thus this is not a domain-of-validity artifact.

## 7. Wright gcd ledger

Before the five parenthetical terms, the general layer weight after restoring the s0-family is
\[
A M S^{1/2}u^{-3}v^{-2}w^{-5/2}d_0^{-3/2}N^{o(1)}.
\]
The five theorem terms modify the gcd powers to the tuples listed in RESULT.md:

1. `(-23/8,-15/8,-5/2,-11/8)`
2. `(-23/8,-15/8,-19/8,-3/2)`
3. `(-29/10,-19/10,-12/5,-3/2)`
4. `(-14/5,-9/5,-43/20,-33/20)`
5. `(-23/8,-15/8,-2,-15/8)`.

Every entry is less than `-1`, so all four gcd-family sums converge absolutely. `kappa_open_checker.py` verifies this exact rational ledger.

Some extreme gcd layers can separately violate Wright's `M_th<<N_th^2` or fixed-R size hypothesis because `A_0` collapses differently. They cannot rescue the strategy: the generic layer already lies in the theorem domain and is supercritical, while any use of cancellation *across* gcd layers would itself require a new theorem not present in BC/Wright.

## 8. DFI/spectral check

DFI Theorem 2, Invent. Math. 128 (1997), printed p.24, equation (1.5), gives
\[
B(M,N)\ll||alpha||||beta||(a+MN)^{3/8}(M+N)^{11/48+eps}.
\]
For each material `h`, group the product denominator. The fixed DFI integer parameter is `a_DFI=N_0|h|`, and `a_DFI<<AM`. The L2 norms and theorem factor give per-frequency exponent; after summing h and using `(F/A)H=1`,
\[
E_{DFI,2}=\frac78(\alpha+\beta)+\frac{11}{48}\max(\alpha,\beta).
\]
At `alpha=1/2`, `beta>=1/2`, the threshold is exactly
\[
\beta<27/53=0.509433...,
\]
inside the BC region.

I also checked DFI Theorem 3, equation (1.6), rather than stopping at Theorem 2. It gives
\[
E_{DFI,3}=\frac{57}{58}(\alpha+\beta)+\frac1{58}\max(\alpha,\beta),
\]
so at `alpha=1/2` it reaches only
\[
\beta<59/116=0.508620...,
\]
slightly worse than Theorem 2. Thus the strongest audited DFI envelope does not approach 10/19.

A generic Kuznetsov/completion proposal has the known Route125 problem that the completed dual coefficient array depends on the modulus and has full dual length. I found no primary theorem that keeps the opened Möbius signs in that resulting family with a better quantitative range. This is recorded as a theorem-interface failure, not as a proof that spectral cancellation is impossible.

## 9. Type-I comparison

No fresh Type-I theorem is imported here; I use the already hostile-certified Route127 square-root Möbius-BV interface as project input.

Before Poisson, for fixed `(a,s,f)`, the r-variable satisfies one progression modulo
\[
q_r=a/(a,sf).
\]
Likewise `q_s=a/(a,rf)`. In the generic coprime layer both are `~A`. The longest one of the two Möbius variables has length at most M, so a square-root progression theorem would need `A<=M^{1/2}L^{-B}`. At `alpha=1/2` and all central `beta<1`, this is false. Gcd-heavy layers may be Type-I, but the generic coprime layer survives.

Hence opening κ does not create a legal Type-I deletion of the complete BC exterior.

## 10. Zero mode and endpoints

The zero mode is not re-opened. The convolution opening and gcd decomposition are exact bijective reorganizations, so after summing all r,s/gcd layers the h=0 piece recombines to the Route125 zero mode already bounded by Route128/135:
\[
Z^{(0)}(N)\ll_J NL^{-J}.
\]
This does **not** permit deleting zero modes of individual s-sectors or factorable anatomy sectors. Any such sectorwise principal term must be recombined before the Route128/135 estimate is invoked.

The large h tail is controlled by the same smooth Poisson integration-by-parts mechanism as Route125. Dyadic factor splitting and smooth separation cost only `N^{o(1)}`.

## 11. Route138 caveat

Route138 was read because it is current parent context. It is a distinct pre-Poisson Maynard candidate for a factorable reduced-a subsector and records a candidate `10/19<beta<3/5` discrepancy range at alpha=1/2. It is explicitly not a complete box theorem and still needs hostile checking, modulus-anatomy completion, and principal/zero recombination. G333 neither certifies nor refutes it.

This prevents an overstatement: G333's negative certificate is about the requested κ-opening followed by the audited BC/Wright/spectral/Type-I routes. It is not a global no-go for all possible pre-Poisson factorability mechanisms.

## 12. Exact checker output

`outputs/G333/kappa_open_checker.py` produced:

- `EXACT_GCD_TUPLES_CHECKED=79507`
- `SIGN_AND_FACTORISATION=PASS`
- `BC_WALL_E1=1`, `E2=293/304`
- Wright boundary tuple `73/76, 147/152, 757/760, 761/760, 37/38`
- Wright best fourth-term beta boundary `21/40`
- BC wall `10/19`
- DFI Theorem 2 boundary `27/53`
- DFI Theorem 3 boundary `59/116`
- all restored Wright gcd powers `< -1`
- `ALL CHECKS PASS`.

The checker is finite verification of the parametrization/examples and exact rational arithmetic; the algebraic lemmas themselves are proved symbolically above.

## 13. Final classification

- κ-opening/gcd/sign algebra: `proved_lemma`.
- Poisson/reciprocity family: `proved_lemma`, up to the same standard smooth separation already used in Route125.
- Wright five-term map: `literature` + exact exponent audit.
- DFI map: `literature` + exact exponent audit.
- Type-I generic failure: `proved quantitative comparison` using certified project interface.
- New complete exponent region past beta=10/19 from these tools: **none found / negative method certificate**.
- Needed new input: a theorem that genuinely exploits the outer opened Möbius sign jointly with the reciprocal family without regrouping `rs` or paying the full fixed-factor family.
- Goldbach: **OPEN**.
