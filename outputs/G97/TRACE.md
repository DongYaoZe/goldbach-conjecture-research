# G97 TRACE — hostile source-level audit of Route059 fixed-power alpha

Date: 2026-08-29
Durable child: `goldbach-g97-260829`
Logical session: `s_d9856aef158cf6a3014933ca`
Active run: `r_0bb33d18a4fc3803e0a17676`

Scope discipline: only `outputs/G97` is written. No Lean/lake command was run. No push was performed.

## 0. Initialization and protocol

- Started a new Local Shell durable logical session in Goal mode.
- Bound it from the LWS repository with
  `python -m lws child-bind-session goldbach-g97-260829 --session-id s_d9856aef158cf6a3014933ca`; exit code 0.
- Read `00_RESEARCH_PROTOCOL.md` (SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`) and `tasks/G97.md` (SHA-256 `1ef42d0072cc95d7a7d307039a885cc73b4df61e287aed412ac4123c4ef62f0e`).

## 1. Inputs read

Parent routes:

- `PARENT_ROUTE_005_huang_li_eq18_repair.md`
- both Route006 notes: `PARENT_ROUTE_006_BV_signed_scalar_criterion.md` and `PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
- `PARENT_ROUTE_008_joint_margin.md`
- `PARENT_ROUTE_011_high_k_BV_wedge.md`
- `PARENT_ROUTE_059_variable_alpha_rough_composite_reduction.md`

Prior hostile audits:

- G33 RESULT/TRACE: exact wedge, tails, noncoprime support, two-endpoint distribution, and the necessary choice `B=log^(A+4)N`.
- G34 RESULT/TRACE: Euler product, weighted Abel summation, Huang–Li Lemma 2 uniformity, and the corrected cubic small-range logarithm.
- G41 RESULT/TRACE: joint Route008 margin and dyadic counterexample localization.
- G44 RESULT/TRACE: corrected coprime Route011 main term and per-block maximal-BV proof.
- G91 RESULT/TRACE: exact physical composite excision, prime/prime-power exceptions, gcd ordering, and centered-sector warning.

Primary source:

- Jing-Jing Huang and Huixi Li, arXiv:2005.03811v2 source
  `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`,
  SHA-256 `9b9a204484ea053eac27eca53ff515075fb6c48bf29f7550711cfb2983f8ee4f`.
- Checked the exact statements/proofs of Lemma 1 (Goldston–Yıldırım coefficient sums), Lemma 2 (`serieslemma`), Lemma 3 (`S11`), and the Section 3.1 `S_1(alpha)` calculation.
- The source hypothesis in Lemmas 1–2 is `log N << log R`. Lemma 3 is stated at `R=N^theta`, `0<theta<1`, with `B=(log N)^(A+4)`. The source `S_1` error groups moduli `q=[b^2,d]<=N^theta(log N)^(2A+8)` with multiplicity at most `tau_3(q)`.

## 2. Independent S1 audit

Set `alpha=N^eta`, `B=(log N)^(A+4)`. Expanding
`mu^2(N-n)=sum_{b^2|N-n}mu(b)` gives moduli
`q=[b^2,d]`, `d<=alpha`.

- Large `b`: Huang–Li's absolute calculation is
  `O(N(log N)^4/B)`; after retuning the internal exponent this is any requested `O_A(N/log^A N)`.
- Noncoprime `(bd,N)>1`: for a fixed pair `(b,d)`, a nonzero von Mangoldt progression can involve at most one underlying prime dividing `N`; this repairs the too-loose displayed overcount and gives
  `O(alpha B(log N)^2)`.
  For fixed `eta<1`, this is power-negligible.
- Truncated moduli:
  `q<=N^eta(log N)^(2A+8)`.
  For every fixed `eta<1/2`, this is at most
  `sqrt(N)/log^beta N` for any prescribed fixed `beta`, once `N` is sufficiently large depending on `A,eta`.
- Maximal classical BV with an internally larger saving exponent, followed by Huang–Li's `tau_3`/Cauchy step, gives the AP error `O_{A,eta}(N/log^A N)`.
- Huang–Li Lemma 3 evaluates the AP main coefficient as
  `mathfrak S(N)+O_{A,eta}(log^{-A}N)`, because `log alpha=eta log N`.

Strict endpoint replacement `n<N` versus a `psi(N-1)` convention costs at most `N^eta polylog(N)`, hence is absorbed for fixed `eta<1`.

Conclusion: the claimed `S_1` asymptotic is proved from classical BV plus the cited coefficient lemmas for every fixed `0<eta<1/2`. It is not uniform as `eta->0` or `eta->1/2`.

## 3. Independent triangular-mean audit

For
`x_m=ceil(m/alpha)-1`, the swapped mean is
[
M_triangle=sum_{alpha<m<N} Lambda(N-m)mu(m)J_N(m),
]
where
[
J_N(m)=sum_{k<=x_m,(k,N)=1} mu(k)/phi(k) log(k/m).
]

Choose a fixed `delta` with `0<delta<1-eta`.

- If `x_m>=N^delta`, Huang–Li Lemma 1 applies uniformly because
  `log N <= delta^{-1}log x_m`. It yields
  `J_N(m)=-mathfrak S(N)+O_{eta,delta}(log N exp(-c sqrt(log N)))`.
- If `x_m<N^delta`, then
  `m<=alpha(x_m+1)<<N^(eta+delta)`.
  The elementary bound `sum_{k<=x}1/phi(k)<<log(2x)` gives
  `J_N(m)<<log^2 N`; after the von Mangoldt and singular-series factors, this whole range is `N^(eta+delta)polylog(N)`, hence smaller than `N/log^A N` for every fixed `A`.
- The omitted `m<=alpha` portion of `C_mu(N)` is likewise
  `N^eta polylog(N)`.

Therefore
[
M_triangle(N;N^eta)
=-mathfrak S(N)C_mu(N)+O_{A,eta}(N/log^A N).
]
The mean argument alone works in a wider fixed-power range `0<eta<1`; the joint Route059 infrastructure is restricted by S1/BV to `eta<1/2`.

## 4. Independent high-k Route011 audit

For one block `I_H=[H,2H)cap[2,K)`, `K=N^(1-eta+o(1))`, assume
`H>=sqrt(N)(log N)^R`.

- The block mean is a difference of two Huang–Li Lemma-1 initial sums. Both nonempty cutoffs are comparable with `H`, so their common `-mathfrak S(N)` constants cancel, including partial top blocks.
- In the physical expansion, `alpha<d<D=N/H`, and after `b=gc`, `k=gc^2 ell), the exact prime modulus is `q=dgc^2`.
- Truncate `g,c` at fixed log powers. Then
  `q<=DGC^2`; choosing `R=R(A)` puts every modulus inside maximal classical BV. The `tau_3(q)` multiplicity and Cauchy estimate are per block, so the large global size of `K` causes no summation loss.
- G44's coprimality repair is essential. After removing `(q,N)>1`, the main term retains `(d,N)=(c,N)=1`. Its corrected coefficient involves
  [
  U_N(R)=A(N)sum_{d<=R,(d,N)=1}mu(d)h(d)log d
  ]
  and
  [
  V_N(R)=A(N)sum_{d<=R,(d,N)=1}mu(d)h(d)log d/d.
  ]
  The first is zero-free-region small; Huang–Li Lemma 2 gives
  `V_N(R)=-mathfrak S(N)+O(exp(-c sqrt(log R)))`.
  The two constant terms cancel between physical interval endpoints.
- With `alpha=N^eta`, every nonempty endpoint among
  `alpha,D/2,D` is at least a constant multiple of `N^eta`; hence
  `log R_endpoint asymp_eta log N`. This is exactly what allows the source coefficient lemmas to be used.
- The raw noncoprime block is `O(D log^3N)<=O(sqrt(N)log^3N)`.

Thus, for fixed `eta in (0,1/2)`,
[
E_{triangle,H}(N;N^eta)=O_{A,eta}(N/log^A N)
]
whenever `H>=sqrt(N)log^{R(A)}N`. If `H>=K`, the block is empty. The constant must not be advertised as uniform in `eta`.

## 5. Exact rough-composite coefficient

For `m>1`,
[
W_low(m)+W_high(m)
=-sum_{d|m}mu(d)log d=Lambda(m).
]

If `m` is squarefree composite and `P^-(m)>alpha`, the only divisor `d<=alpha` is `1`, whose logarithm is zero. Hence `W_low(m)=0`; since `Lambda(m)=0`, also `W_high(m)=0`. This is exact and pointwise.

Hostile qualifications:

- a prime complement has total coefficient `log p`, not zero;
- a proper prime power has raw total `log p`, not zero, but is killed by the prefactor `mu^2(m)=0`;
- the zero is physical, not a zero of a separately recentered sector;
- `gcd(m,N)>1` does not spoil raw low/high cancellation, but excision after deleting nonprimitive `k` requires the deleted error to be restored.

## 6. Prime, prime-power, and gcd bookkeeping

- Replacing the reflected `Lambda(m)` by `mu^2(m)Lambda(m)` loses only proper prime powers `m=p^a`, `a>=2`; their weighted total is
  `O(sqrt(N)polylog(N))`.
- On a Goldbach counterexample, a prime complement `m` with `Lambda(N-m)!=0` forces `N-m` to be a proper prime power, so the surviving prime-complement physical contribution is power-negligible.
- In the global triangular high side, `(k,N)>1` and `k|N-n` force a nonzero `Lambda(n)` onto powers of the unique common prime dividing `N). The crude bound is
  `O(K(log N)^2 polyloglog N)=O(N^(1-eta)polylog(N))`, arbitrary-log negligible only because fixed `eta>0`.
- In S1 the analogous `(bd,N)>1` sector is
  `O(N^eta polylog(N))`.
- In one high-H block the nonprimitive sector is
  `O((N/H)polylog(N))<=O(sqrt(N)polylog(N))`.

These errors are all `O_{A,eta}(N/log^A N)` for fixed `eta>0`.

## 7. Exact eta range and polylog stress

For the full package requested in G97, the method-admissible range is exactly
[
0<eta<1/2.
]

- `eta=0` gives `alpha=1`; then the low divisor coefficient contains only `d=1` and `log1=0`, so `S_1(1)=0`, directly contradicting the claimed singular-series main term. The global nonprimitive error also has `K~N` and is no longer negligible by the cited bound.
- `eta=1/2` makes the truncated S1 moduli as large as
  `sqrt(N)log^{2A+8}N`, outside classical BV. A polylogarithmic `b` cutoff is compulsory for arbitrary log-saving tails, so this endpoint cannot be recovered by merely choosing smaller fixed truncations.
- For `eta>1/2`, the same BV obstruction is worse. This does not prove the S1 asymptotic false; it proves it is not available from the stipulated classical-BV inputs.
- Uniformity is valid only with `eta` fixed (or on compact subintervals of `(0,1/2)`). Constants and asymptotic thresholds deteriorate at both endpoints.

For `alpha=(log N)^C` with one fixed `C`:

1. Huang–Li Lemmas 1–2 require `log N<<log R`; at `R=alpha`, `log R=C loglog N`, so the hypothesis fails.
2. Even a formal error `exp(-c sqrt(log alpha))` would be much larger than every `log^{-A}N`.
3. The corrected Route011 main term explicitly needs `U_N(alpha)` and `V_N(alpha)`, so its endpoint cancellation is not justified from the source lemmas.
4. `K=N/alpha` makes the global nonprimitive bound only
   `N log^{O(1)-C}N`, a fixed saving rather than arbitrary logarithmic saving.

Therefore polylogarithmic alpha does preserve the exact rough-composite physical zero and leaves the S1 moduli inside BV, but it is not enough for the complete Route059 analytic infrastructure.

## 8. Final hostile verdict

All five scoped fixed-power claims survive for every fixed
`0<eta<1/2`, with the following mandatory wording:

- all analytic constants are `eta`-dependent;
- Route011 uses G44's coprimality-aware corrected main term;
- rough-composite zero is physical, not centered;
- prime powers and nonprimitive gcd sectors are separate power-negligible errors;
- no claim extends to a fixed polylogarithmic alpha from the cited Huang–Li lemmas;
- Goldbach remains open.

## 9. Finalization

- Frozen `RESULT.md` SHA-256: `702c28fd6cf949f4a3e43f1959d7786bf42537517e1899591ff9fd661df46fb1`.
- Persisted the digest in `RESULT.sha256`.
- `git status --short -- outputs/G97` showed only the new G97 directory.
- Local Shell secret scan over `outputs/G97` returned no findings.
- LWS `child-complete` returned `durable_task_status=completed`, `generation=1`, `protocol_revision=4`, and `legacy_task_state=COMPLETED`.
- No Lean/lake command was run. No push was performed.
