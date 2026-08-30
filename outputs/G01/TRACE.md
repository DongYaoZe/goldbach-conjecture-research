# G01 chronological research trace

## 2026-08-28 — initialization

- Started new Local Shell durable logical session `s_ea6db6f930e87ea3cf0410c3` (active run `r_5c8fff540e157de7f35b74c8`) with Goal mode for child task `goldbach-g01-260828`.
- Bound the session to LWS from `D:\Documents\tools\localshell-web-supervisor` using `python -m lws child-bind-session goldbach-g01-260828 --session-id s_ea6db6f930e87ea3cf0410c3`; command exited 0.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G01.md`. The protocol requests shared `audit/ACTIVITY.jsonl` traces, but the child-specific instruction grants an exclusive write scope only under `outputs/G01/`; therefore this child will not edit the shared audit log and will keep the complete mathematical chronology here instead.
- Confirmed `outputs/G01/` was initially empty. No local Lean compilation will be run.
- Research objective fixed: audit 2025–2026 binary Goldbach major-arc literature, especially Bhowmik–Grimmelt and explicit/generalized singular-series formulas; extract exact theorems/hypotheses/error terms and locate the first genuinely open inequality required for pointwise positivity.

## 2026-08-28 — first source audit: Bhowmik–Grimmelt 2026

- Primary source located: Gautami Bhowmik and Lasse Grimmelt, **“The exceptional set of the Goldbach problem”**, arXiv:2607.27282v1, submitted 29 Jul 2026, math.NT. arXiv URL: https://arxiv.org/abs/2607.27282 . The abstract says the paper is mostly a survey but ends with a new fully explicit major-arc formula and a new sparse-Hardy–Littlewood consequence concerning exceptional zeros.
- Verified the paper itself still states binary Goldbach is unanswered; therefore none of its new formulas may be promoted to a proof claim.
- Classical singular series in eq. (2.10): `S(N)=prod_p(1+c_p(N)/(p-1)^2)`; for even N this is the usual positive Hardy–Littlewood Euler product, bounded away from zero. This gives a positive *major-arc main term*, not positivity of the full Goldbach representation count.
- Section 5 identifies the difficult power-saving major-arc correction `E_M(N)` (eq. 5.1) and explicitly says the q-sum is an initial segment of a **generalised singular series** for pairs of characters; the correction encodes contributions of bad Dirichlet-L zeros.
- Section 6 defines the completed generalized singular series in eq. (6.4): `S(chi1,chi2,N)=sum_{q>=1,[r1,r2]|q} tau(...)tau(...)/phi(q)^2 * c_{...}(N)` for primitive chi_i of conductors r_i. Citing Pintz's Main Lemma, Bhowmik–Grimmelt record the sharp domination (6.5) `|S(chi1,chi2,N)| <= S(N)` and the sparsity statement (6.6)–(6.7): for every sufficiently small eta there is an integer C(eta) such that `|S(chi1,chi2,N)| <= eta` unless `r1|C(eta)N`, `r2|C(eta)N`, and `cond(chi1 conjugate(chi2)) < eta^{-3}`. This is crucial structural information but is only an absolute-value upper bound; it supplies no favorable sign for a fixed N.
- Theorem 6.3 (Pintz formula as recorded there): for `0<epsilon<theta<4/9-epsilon`, `R=X^theta`, every even `N in [X/2,X]`, the major-arc error equals a finite double sum over zeros with factors `S(chi1,chi2,N) * Gamma(rho1)Gamma(rho2)/Gamma(rho1+rho2) * N^{rho1+rho2-1}` plus `O(X exp(-cH)+X/sqrt(T)+X^{1-epsilon})`; the beta factor has modulus at most `1+O(1/log X)` by (6.9).
- New Section 7 replaces the sharp major-arc cutoff by a smooth Ramanujan weight. Proposition 7.5: for `R=X^theta`, `0<theta<4/9`, `eta=R^{-1/4}`, `T_q=eta X q/R`, one has the **mean-square** fully explicit expansion `sum_{N<=X}|r_phi(N)-N S(N)-M(N;R)-Z(N;R)|^2 << (X^{3-theta}+X^{13/5})(log X)^5` (eq. 7.17), where M is the pole–zero contribution and Z the zero–zero contribution (eqs. 7.15–7.16). This is not a pointwise error term.
- Lemma 7.6 gives the archimedean factor bound (7.19) and asymptotic (7.20): `I_q^phi(N;rho1,rho2)` is bounded by `N^{Re(rho1+rho2)-1}` times rapid decay in `(abs Im rho1+abs Im rho2) T_q/N`, and in the regime `|Im(rho1+rho2)| T_q <= N` equals `B_phi(rho1,rho2)N^{rho1+rho2-1}` plus an error of relative size `O((1+|Im(rho1+rho2)|)T_q/N)`.
- Immediate warning for the pointwise-positivity objective: Proposition 7.5 averages the square of the residual over N. A mean-square bound can force a sparse exceptional set but cannot by itself prove the residual is smaller than `N S(N)` for **every** even N. Any argument that silently upgrades (7.17) to a uniform-in-N estimate commits a hidden-averaging error.

## 2026-08-28 — current-version verification and exact frontier formulas

- Re-checked the current primary arXiv record rather than relying on the initial preserved chat. The current Bhowmik–Grimmelt version is **arXiv:2607.27282v2**, revised **13 Aug 2026** (v1 submitted 29 Jul 2026), comment “Typographic errors corrected. To appear in Analysis Mathematica”, arXiv DOI `10.48550/arXiv.2607.27282`. Primary URLs: https://arxiv.org/abs/2607.27282 and https://arxiv.org/html/2607.27282v2 . All theorem/equation numbers below were checked against v2 HTML.
- Theorem 6.3 is explicitly attributed to Pintz [Part I Thm. 1; Part II Thm. A]. Hypotheses: `0<epsilon<theta<4/9-epsilon`, `R=X^theta`, every even `N in [X/2,X]`; bad-zero set `E(H,T,R,X)` consists of primitive characters of conductor at most R and zeros with `Re rho >= 1-H/log X`, `|Im rho|<=T`, with fixed sufficiently large H,T depending on epsilon. Formula (6.8):
  `E_M(N) = sum_{E x E} S(chi1,chi2,N) B(rho1,rho2) N^(rho1+rho2-1) + O(X e^{-cH}+X/sqrt(T)+X^(1-epsilon))`.
  Formula (6.9) gives `|B(rho1,rho2)| <= 1+O(1/log X)` for these near-1 zeros.
- The generalized singular series is (6.4) and obeys the **sharp absolute domination** (6.5) `|S(chi1,chi2,N)| <= S(N)`. For sufficiently small eta it also obeys (6.6) `|S(chi1,chi2,N)|<=eta` unless all of (6.7) hold: `r1|C(eta)N`, `r2|C(eta)N`, `cond(chi1 conjugate(chi2))<eta^-3`.
- After using (6.5)–(6.7), Bhowmik–Grimmelt state that Pintz’s major-arc positivity problem reduces to the explicit sufficient inequality (6.10)
  `sum' N^(Re rho1 + Re rho2 - 2) < 1-2 epsilon`,
  where the prime restricts to character pairs satisfying (6.7). For a class with common lcm modulus `q<=X^theta`, this becomes (6.11)
  `S0 = sum'' q^(-(1/theta)(delta1+delta2)) < 1-2 epsilon`, `delta_k=1-Re rho_k`,
  and then (6.12) gives `S0 <= S = sum_nu S_nu^2`, with `S_nu=sum_{rho in H_nu} q^(-(1/theta)delta)` over the character equivalence classes.
- The exact exceptional-set step is visible: classes with `q(R')=lcm(cond chi: chi in R') > X^theta` are simply discarded and contain at most `C_1(epsilon) X^(1-theta)` integers. Thus the argument is **not uniform in N** at this point. Proposition 6.4 then proves, ineffectively for sufficiently large X, `S0<1-epsilon` for `theta<0.28`, and with the minor-arc exceptional set obtains `|E(X)|<X^0.72`.
- This identifies one precise major-arc frontier inequality: a pointwise Goldbach route through Pintz would need an analogue of (6.10), with a fixed margin below 1, **for every sufficiently large even N**, including the conductor-lcm classes currently discarded. This is not supplied by the literature audited here.

## 2026-08-28 — Bhowmik–Grimmelt Section 7: what “fully explicit” does and does not mean

- Section 7 fixes nonnegative `phi in C_c^infty(1/5,4/5)` with normalization (7.1) `int phi(t)phi(1-t) dt = 1`, and defines the smoothed von-Mangoldt convolution `r_phi(N)` in (7.2). The text carefully says that if `r_phi(N)` is **large**, then a prime+prime representation follows; mere positivity would not be enough because Lambda includes higher prime powers.
- Lemma 7.2: with `T_q=eta N q/R`, `0<eta<=1`, and `10R^2<=eta N`, the Fourier transform of the smooth Ramanujan weight is `1+O(eta^2)+O_A(R^2(eta N/R^2)^-A)` on major arcs and `O(1)+...` on minor arcs (7.5).
- Lemma 7.3 is the first place where averaging enters irreversibly: for `R=X^theta`, `0<theta<1/2`, `10R^2<=eta N`, equation (7.8) bounds the **sum over N** of the squared difference between `r_phi(N)` and the smoothed major-arc integral by `(R^-1+X^-2/5+eta^4)X^3(log X)^5`. Its proof uses Parseval plus the fourth moment on the minor arcs. Optimizing `eta=R^-1/4` is valid only for `R <= (X/10)^(4/9)`, yielding (7.9).
- Lemma 7.4 is a genuine all-zero smoothed explicit formula for each primitive character and compactly supported smooth weight; equation (7.12) includes the pole term, **all trivial and nontrivial zeros**, and an `O_A(S^-A)` error. The zero sum is stated to converge absolutely.
- Proposition 7.5 combines those expansions, defining pole–zero `M(N;R)` (7.15) and zero–zero `Z(N;R)` (7.16), and states only
  `sum_{N<=X}|r_phi(N)-N S(N)-M(N;R)-Z(N;R)|^2 << (X^(3-theta)+X^(13/5))(log X)^5`
  for `0<theta<4/9` (7.17). Therefore “fully explicit formula” must not be paraphrased as a pointwise asymptotic for each N.
- Lemma 7.6 gives `|I_q^phi| <<_A N^(Re(rho1+rho2)-1)(1+(|Im rho1|+|Im rho2|)T_q/N)^-A` (7.19), and when `|Im(rho1+rho2)|T_q<=N`, equation (7.20) replaces `I_q^phi` by `B_phi(rho1,rho2)N^(rho1+rho2-1)` with error `O(N^(Re sum-1)(1+|Im sum|)T_q/N)`. This provides convergence/decay control but not a favorable sign.
- Small editorial observation: v2 normalizes the integral in (7.1) to 1, so directly from definition (7.18) one gets `B_phi(1,1)=1`; the displayed prose at Lemma 7.6 says `B_phi(1,1)=c_phi` without an evident nearby definition of `c_phi` in the HTML. This appears typographical/notational and is not used as a mathematical breakthrough.

## 2026-08-28 — sign stress-test via exceptional real zeros

- Bhowmik–Grimmelt Section 8 makes the sign obstruction concrete. Equation (8.1) states for an exceptional primitive real character `chi~` of conductor `r~` and even N:
  `|S(1,chi~,N)| << S(N) r~/phi(r~)^2`, and if `r~|N`, then `S(chi~,chi~,N)=chi~(-1) S(N)`.
  Thus a generalized singular series can equal **plus or minus** the full classical singular series. Positivity of `S(N)` and the bound `|S(chi1,chi2,N)|<=S(N)` do not control the sign of secondary terms.
- Proposition 8.1 (hypotheses: `2/5<=theta<4/9`, `R=X^theta`, `r~<=R`, exceptional zero `beta~=1-delta~` with `0<delta~<h/log X`) gives for every epsilon and **all but** `O_epsilon(X^(3/5+epsilon))` even `N in [X/2,X]`:
  `r_2(N)=S(N)N + S(chi~,chi~,N) B(beta~,beta~) N^(2beta~-1)`
  ` + O(S(N)X(delta~ log X)^{c'}) + O(S(N)N r~/phi(r~)^2) + O(X^(1-epsilon_0))` (8.3).
  The proof explicitly adds minor arcs only outside an exceptional set of size `O_epsilon(X^(1+epsilon)/R + X^(3/5+epsilon))`; at `theta>=2/5` the `X^(3/5+epsilon)` term dominates. This is a second, independent non-uniformity barrier even if the major-arc zero sum were controlled.
- Theorem 8.2 is a converse-style result: for fixed `A>5/2`, `delta in (0,1)`, `X=r~^A`, if `delta S(N)N <= r_2(N) <= (2-delta)S(N)N` holds for all but at most `X^(3/5)` even multiples of `r~` in `[X/2,X]`, then no primitive real character mod `r~` has a real zero greater than `1-c/log X`. This confirms how near-1 real zeros can produce secondary terms on the same scale as the main term rather than harmless lower-order errors.

## 2026-08-28 — 2025–2026 related frontier: Zhao preprint

- Primary source: Genheng Zhao, **“The exceptional set of Goldbach problem and Linnik's constant”**, arXiv:2511.05631v2, submitted 7 Nov 2025, revised 23 Jan 2026; arXiv DOI `10.48550/arXiv.2511.05631`; URLs https://arxiv.org/abs/2511.05631 and https://arxiv.org/html/2511.05631v2 . Current arXiv record has no journal-reference field in the material checked, so treat this as a preprint claim, not a peer-reviewed baseline.
- Theorem 1.1 claims `E(X)=O(X^(7/10))`, implicit constant ineffective, i.e. `delta=0.30`, improving Pintz's `0.28`.
- Zhao says that after Pintz’s reduction the remaining problem is zeros for a **single modulus q** in `sigma in [1-H/log q,1]`, `|t|<=H`, writing `1-rho=(lambda+i mu)/log q`.
- Theorem 1.2: for `q,H>=1`, `c0>0`, pairwise disjoint character sets `K_i` modulo q, `Z_i=Z(K_i,H)`, assuming within each class `max cond(conjugate(chi)chi')<=c0^-1` and `min_{rho in Z_i} lambda>=c0`, then for `q>=q(H,c0)` there is `c1(c0)>0` with
  `sum_i (sum_{rho in Z_i} exp(-(10/3)lambda))^2 <= 1-c1` (1.10).
  Zhao notes Pintz had exponent `25/7` in place of `10/3`. This is exactly the type of strict weighted-zero inequality that closes the surviving single-modulus major-arc classes.
- Theorem 1.3 similarly gives `sum_{rho in Z(q,H)} exp(-5 lambda) <= 1-c1` under `min lambda>=c0`, and Theorem 1.4 uses it to claim Linnik exponent 5.
- **Frontier-status discrepancy:** Bhowmik–Grimmelt v2 is later (13 Aug 2026), says it is to appear in Analysis Mathematica, and still describes Pintz's `delta=0.28` as the explicit power-saving result in Section 1/Proposition 6.4; it does not adopt Zhao's `0.30` claim. I have not independently re-proved Zhao's long numerical zero-density case analysis. Therefore the responsible status is: `literature (preprint claim; not independently validated here)` for `7/10`, while Pintz `0.72` remains the stable baseline explicitly surveyed by Bhowmik–Grimmelt.

## 2026-08-28 — foundational provenance checked

- János Pintz, **“A new explicit formula in the additive theory of primes with applications I. The explicit formula for the Goldbach problem and the Generalized Twin Prime Problem”**, arXiv:1804.05561 (submitted 16 Apr 2018), published Acta Arithmetica 210 (2023), 53–94, DOI `10.4064/aa220728-31-3`, published online 7 Jun 2023. Publisher abstract explicitly says the major-arc formula is approximative, need not be an asymptotic, and is expressed through a bounded number of generalized exceptional zeros. URLs: https://arxiv.org/abs/1804.05561 and https://doi.org/10.4064/aa220728-31-3 .
- János Pintz, **“A new explicit formula in the additive theory of primes with applications II. The exceptional set in Goldbach's problem”**, arXiv:1804.09084v2 (24 Apr 2018; revised 30 Apr 2018), arXiv DOI `10.48550/arXiv.1804.09084`. Its abstract states `E(X)<X^0.72` for sufficiently large X and that Part I's major-arc formula is crucial. URL: https://arxiv.org/abs/1804.09084 .
- Search triage also surfaced 2026 restricted-Goldbach/arithmetic-progression preprints outside the Bhowmik–Grimmelt/Pintz zero-structure line. They were not used as authoritative inputs to this audit because they do not supply the required pointwise binary-Goldbach major-arc bridge and some are explicitly non-peer-reviewed. No conclusion here depends on them.

## 2026-08-28 — related 2025–2026 Fourier-model result (Grimmelt–Teräväinen)

- Primary arXiv metadata checked: Lasse Grimmelt and Joni Teräväinen, **“The Exceptional Set in Goldbach's Problem with two Chen Primes”**, arXiv:2508.16400v2, submitted 22 Aug 2025, revised 29 Jul 2026, arXiv DOI `10.48550/arXiv.2508.16400`; https://arxiv.org/abs/2508.16400 . It is about two Chen primes, not binary Goldbach itself, but contains a relevant prime-to-Cramér Fourier approximation.
- Theorem 7.9 (v2 HTML), with `exp((log N)^(1/2)) <= R^40 <= P <= N^(1/5)` and `Lambda* in {Lambda,Lambda_{E3*}}`, constructs an arithmetic error E. In the no-exceptional-zero case (7.21), `||Lambda* - r_P - E||_infty^hat << N R^(-1/3)`, with the pointwise E bound (7.22). In the exceptional-zero case, (7.23) instead approximates by `r_P(1-n^(beta~-1)chi~)` and has Fourier error `<< N(R^(-1/3) r~^(1/2) + R^(-1+o(1))r~^(3/2))`, plus the refined E estimate (7.24) on a favorable character class.
- This does **not** close the G01 pointwise Goldbach gap. Even taking the permitted parameters aggressively, `R^40<=P<=N^(1/5)` implies `R<=N^(1/200)`, so the displayed unexceptional Fourier error is no better than about `N^(599/600)` at exponent level. A direct convolution perturbation bound against an L2 norm of size about `sqrt(N log N)` would need a Fourier discrepancy on roughly square-root scale to force an `o(N)` coefficient error. This is a useful comparison of technology, not a claimed optimal necessity: a more structured frequency argument could conceivably need less.

## 2026-08-28 — derivation: what the mean-square formulas actually imply

- Define the Section-7 residual `Delta_BG(N;R)=r_phi(N)-N S(N)-M(N;R)-Z(N;R)`. Proposition 7.5 gives
  `sum_{N<=X}|Delta_BG(N;R)|^2 << (X^(3-theta)+X^(13/5))(log X)^5`.
- By Chebyshev, for any fixed `c>0`, the number of N with `|Delta_BG(N;R)|>=cX` is at most
  `O_c((X^(1-theta)+X^(3/5))(log X)^5)`.
  Thus the exponents `1-theta` and `3/5` are structurally visible already from the L2 estimate. At `theta` near `4/9`, the second term dominates and still permits about `X^(3/5+o(1))` bad coefficients. This is quantitatively consistent with the exceptional-set logic in Proposition 8.1.
- The same L2 inequality gives no useful individual upper bound at scale X: the trivial inference for one coefficient is `|Delta_BG(N;R)| <= O(X^((3-theta)/2)+X^(13/10)) polylog`, and `13/10>1`. Therefore no pointwise `o(X)` error can be extracted from Proposition 7.5 alone.

## 2026-08-28 — derivation: Zhao's 10/3 exponent versus Pintz's 0.28

- In Bhowmik–Grimmelt (6.11), write a near-1 zero as `delta=1-beta=lambda/log q`. Then
  `q^(-(1/theta)delta) = exp(-lambda/theta)`.
  Hence the one-dimensional class sum in (6.12) is exactly of Linnik-weight type `sum exp(-lambda/theta)`.
- Pintz's threshold `theta<0.28=7/25` corresponds to `1/theta>25/7`, matching Zhao's statement that Pintz had weight exponent `25/7`.
- Zhao's Theorem 1.2 claims the strict square-sum bound with the smaller exponent `10/3`; since `theta<3/10` gives `1/theta>10/3`, this algebraically explains the claimed improvement from a Goldbach exceptional exponent `1-0.28=0.72` to `1-0.30=0.70` (subject to Zhao's full reduction and exceptional-zero cases). This derivation checks internal consistency of the claimed exponent; it is not an independent proof of Zhao's numerical case analysis.

## 2026-08-28 — stress-test: exact hierarchy of pointwise blockers

- **Major-arc main term is not the problem at logarithmic arc level.** Bhowmik–Grimmelt (4.7)–(4.8 discussion) record that for logarithmic `R`, `r_M(N)=N S(N)+O(N exp(-c sqrt(log N)))` for every individual N. The classical singular series is positive for every even N. The obstruction is what happens when power-sized arcs/zeros and the minor arcs are incorporated.
- **First open inequality inside the Pintz power-major-arc mechanism:** after the proved generalized-series sparsity, one needs a uniform strict margin version of (6.10),
  `sup_{even N in [X/2,X]} sum'_N N^(-delta1-delta2) <= 1-c`
  for some fixed `c>0` (with appropriate fixed H,T and all pairs selected by the conductor conditions), **without discarding the lcm classes**. Current Pintz/Zhao machinery proves the corresponding single-modulus zero inequalities only on classes whose conductor lcm is small enough and uses counting to discard the rest.
- **First open inequality if one starts directly from Bhowmik–Grimmelt Proposition 7.5:** because (7.17) is mean-square, a pointwise argument first needs a bound such as
  `|Delta_BG(N;R)| <= c0 N`
  for every sufficiently large even N, where `c0` must be smaller than the eventual positive margin left by `N S(N)+M(N;R)+Z(N;R)`. An `o(N)` uniform residual would be more than enough at this interface. No such result is in Proposition 7.5.
- **These are not yet sufficient for Goldbach by themselves.** The fully assembled binary representation function also contains the minor-arc coefficient. Lemma 4.2 is an L2 estimate, and Proposition 8.1 explicitly obtains a pointwise minor-arc bound only outside `O(X^(1+epsilon)/R+X^(3/5+epsilon))` exceptions. A genuine all-N proof needs a pointwise minor-arc inequality strong enough that the negative part cannot cancel the major-arc margin.
- **Sign:** generalized singular series are not nonnegative. Equation (8.1) gives an exact `chi~(-1)` sign in a salient case, so replacing them by the positive classical singular series is invalid. Triangle-inequality bounds like (6.10) are sufficient but may lose cancellation; exploiting sign cancellation would require new information and cannot be assumed.
- **Parity/local obstructions:** the classical singular series being positive removes local congruence obstructions for even N, but it does not overcome the binary parity barrier or control global Fourier cancellation. No step in this audit converts local positivity into representation positivity.
- **Uniformity/ranges:** Section 6 requires `theta<4/9-epsilon`; Section 7 has the independent smooth-weight constraint `10R^2<=eta N` and with `eta=R^-1/4` effectively `theta<4/9`. Zhao's Theorem 1.2 is for fixed H,c0 and sufficiently large q depending on them. These quantifiers cannot be silently made uniform in growing H or vanishing c0.
- **Convergence:** the classical singular-series tail in the small-major-arc argument is stated absolutely convergent. The generalized series (6.4) is imported with Pintz's Main Lemma bounds; Section 7's all-zero explicit formula is safe against uncontrolled zero summation because Lemma 7.4 explicitly states absolute convergence after smoothing, and Lemma 7.6 supplies rapid archimedean decay. I did not assume an unsmoothed infinite zero-pair series is absolutely interchangeable term-by-term beyond what the cited results state.
- **Prime powers:** `r_2` and `r_phi` use von Mangoldt weights, so positivity alone could in principle come only from a representation involving a higher prime power. A linear lower bound `r_phi(N)>=cN` does imply an actual prime+prime representation for large N because representations with at least one higher prime power contribute crudely only `O(N^(1/2)(log N)^2)` (there are `O(N^(1/2))` prime powers `p^k<=N`, `k>=2`, and each term has weight at most `O((log N)^2)`). This is why the paper correctly asks that `r_phi(N)` be “large”, not merely positive.
- **Finite exceptions/effectivity:** Pintz's `0.72` statement and Zhao's `0.70` preprint statement are asymptotic exceptional-set bounds, with ineffectivity explicitly present in the near-1-zero machinery. They do not furnish an explicit threshold beyond which zero exceptions vanish; nor does computation through `4*10^18` combine with an ineffective asymptotic to prove the remaining integers.

## 2026-08-28 — decision checkpoint

- No candidate proof of binary Goldbach has emerged. The most useful G01 output is a precise separation of (i) generalized-singular-series / bad-zero control on power major arcs, (ii) the hidden mean-square-to-pointwise gap in the 2026 fully explicit formula, and (iii) the independent pointwise minor-arc gap.
- I will state the requested “first genuinely open inequality” in two nested senses in RESULT.md: **(A)** for the new Bhowmik–Grimmelt fully explicit formula, the first missing interface is a uniform pointwise bound for `Delta_BG`; **(B)** once one works inside Pintz's finite bad-zero major-arc reduction, the first explicit arithmetic inequality is the all-N version of (6.10). I will not blur either with a full Goldbach proof, because a downstream pointwise minor-arc bound remains necessary.

## 2026-08-28 — finalization checkpoint

- Wrote and fully reread `RESULT.md`; it contains the exact audited literature statements, status labels, pointwise-obstruction hierarchy, adversarial checks, and unresolved blockers. No `candidate_breakthrough` is claimed.
- Independently computed SHA-256 of the saved final `RESULT.md` with PowerShell `Get-FileHash`: `e0ba36687a9ef0cc297189a2a90bc6287c0e9602c8a54c8f643a70cb4ef6d6e6`. This matches the Local Shell file-read hash.
- Final unresolved blockers: (1) all-N fixed-margin bad-zero weighted-pair inequality replacing the discarded conductor-lcm classes in (6.10)–(6.12); (2) pointwise rather than L2 control of the Bhowmik–Grimmelt Section-7 residual; (3) pointwise minor-arc control; (4) sign-sensitive handling of near-1 real zeros; (5) effectivity/finite-threshold closure; (6) independent validation/publication status of Zhao's claimed `X^(7/10)` improvement.
- Durable Local Shell session `s_ea6db6f930e87ea3cf0410c3`, run `r_5c8fff540e157de7f35b74c8`, remains active only for final bookkeeping. Goal plan `d603ed3c68a34d719015c663c9aa734a` has steps g01-1 through g01-5 completed and g01-6 active. Next operation is to mark the LWS child complete with completion ref `sha256:e0ba36687a9ef0cc297189a2a90bc6287c0e9602c8a54c8f643a70cb4ef6d6e6`, then finish the Goal/session. No further G01 output-file edits are planned after this checkpoint.


