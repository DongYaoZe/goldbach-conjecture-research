# G03 TRACE — Pintz exceptional-set / structural audit

Chronological record for durable child `goldbach-g03-260828`.

## 2026-08-28 initialization

- Started new durable Local Shell logical session `s_a7b97a3a4dd0cae1ce287cea`, active run `r_6ded2df1ba727934c5ccca37`.
- Bound session to LWS child `goldbach-g03-260828` from `D:\Documents\tools\localshell-web-supervisor` using `python -m lws child-bind-session ...`.
- Started Goal plan with six steps: protocol/task read; trace initialization; literature audit; structural/singular-series analysis; final result; verification/hash/LWS completion.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G03.md`. Write scope is only `outputs/G03/`; local Lean compilation and push are forbidden.
- Protocol conflict resolved conservatively: shared protocol asks substantive work to appear in shared `audit/ACTIVITY.jsonl`, but the child-specific task and user instruction explicitly forbid editing shared audit. Therefore all child research provenance is recorded here in `TRACE.md`; shared audit is left untouched.
- Attempted a workspace-local markdown grep for `Pintz|exceptional set|...` through Local Shell. The file-grep operation returned Windows `FileNotFoundError`; no mathematical conclusion was drawn. Used targeted file reads and primary-web searches instead.

## 2026-08-28 primary-literature audit

### Pintz 2018 exceptional-set theorem

- Located János Pintz, **“A new explicit formula in the additive theory of primes with applications II. The exceptional set in Goldbach's problem”**, arXiv:1804.09084v2, originally submitted 24 Apr 2018. URL: https://arxiv.org/abs/1804.09084 ; HTML checked at https://arxiv.org/html/1804.09084v2 ; arXiv DOI: https://doi.org/10.48550/arXiv.1804.09084 .
- [literature] Theorem 1 states that there is an ineffective constant \(X_2\) such that, for \(X>X_2\), \(E(X)<X^{0.72}\).
- [literature] Section 2, equation (2.6): with major-arc cutoff \(P\le X^{2/5}\), the minor-arc term obeys 
  \[
  |R_2(m)|\le X/\sqrt{\log X}
  \]
  apart from at most \(C(X/P)\log^{10}X\) exceptional values \(m\). This is an **almost-all** bound, not a pointwise estimate for each specified even \(m\).
- [literature] Theorem A / equations (2.10)–(2.13) express the major-arc contribution as the pole term plus finitely many terms from generalized exceptional zeros. The generalized singular series satisfies
  \[
  |\mathfrak S(\chi_i,\chi_j,m)|\le \mathfrak S(m),
  \]
  and, for small \(\eta\), is at most \(\eta\) unless both conductors divide \(C(\eta)m\) and the product/quotient character has bounded conductor. (Pintz writes `cond χ_i χ_j`; the 2026 Bhowmik–Grimmelt exposition uses the invariant convention `cond(χ_i \overline{χ_j})`; for structural use below I follow the latter.)
- [literature] Pintz explicitly warns after (2.13) that in a Siegel-zero case one may have
  \[
  \mathfrak S(\chi_1,\chi_1,m)=-\mathfrak S(m),
  \]
  so the desired positive lower bound for the full major-arc contribution cannot be inferred from positivity of the classical singular series alone.
- [literature] Equations (2.26)–(2.34) partition \(m\in[X/2,X]\) according to which generalized-exceptional character conductors \(r_i\) divide \(C_1(\varepsilon)m\). For a class \(\mathcal M(\mathcal R')\), Pintz sets
  \[
  q(\mathcal R')=\operatorname{lcm}(r_i:r_i\in\mathcal R').
  \]
  Classes with \(q(\mathcal R')>X^\vartheta\) are **deleted/discarded** and only counted: (2.29) gives at most \(C_1(\varepsilon)X^{1-\vartheta}\) members per class; the number of classes is bounded because the number \(K\) of relevant zeros is bounded in terms of \(\varepsilon\). Remaining classes have \(q\le X^\vartheta\) and reduce to a single-modulus weighted-zero problem with \(A=1/\vartheta\).

### Pintz Part I publication

- Located János Pintz, **“A new explicit formula in the additive theory of primes with applications I. The explicit formula for the Goldbach problem and the Generalized Twin Prime Problem”**, *Acta Arithmetica* 210 (2023), 53–94, published online 7 Jun 2023. DOI: https://doi.org/10.4064/aa220728-31-3 . Publisher URL: https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/210//115148/a-new-explicit-formula-in-the-additive-theory-of-primes-with-applications-i-the-explicit-formula-for-the-goldbach-problem-and-the-generalized-twin-prime-problem . Preprint arXiv:1804.05561.
- [literature] Publisher abstract confirms the role used by Part II: an approximate major-arc formula retaining a bounded number of possible generalized exceptional zeros near \(\Re s=1\), specifically intended for applications to possible exceptional Goldbach numbers.

### Zhao 2026 improvement: current primary arXiv record located

- Located Genheng Zhao, **“The exceptional set of Goldbach problem and Linnik’s constant”**, arXiv:2511.05631v2 [math.NT], revised 23 Jan 2026 (v1 submitted 7 Nov 2025). URL: https://arxiv.org/abs/2511.05631 ; current HTML: https://arxiv.org/html/2511.05631v2 ; arXiv DOI: https://doi.org/10.48550/arXiv.2511.05631 .
- Search-result caution recorded: a stale abstract/index hit still showed the v1 exponent \(0.709\). I opened the versioned v2 primary HTML; v2 is the source used below.
- [literature] Theorem 1.1 (v2, lines 61–63 in the checked HTML):
  \[
  E(X)=O(X^{7/10}),
  \]
  with ineffective implied constant.
- [literature] Theorem 1.2: after Pintz's reduction to character classes modulo a single \(q\), under the stated small quotient-conductor and lower-\(\lambda\) hypotheses,
  \[
  \sum_i\left(\sum_{\rho\in\mathcal Z_i}e^{-(10/3)\lambda}\right)^2\le 1-c_1.
  \]
  Zhao states explicitly that Pintz had \(25/7\) in place of \(10/3\).
- [proved_lemma] The exponent correspondence is elementary once Pintz's reduction is imported: the weighted-zero exponent is \(A=1/\vartheta\). Pintz's \(A=25/7\) means \(\vartheta=7/25=0.28\), so the discarded/minor-arc count is \(X^{1-\vartheta}=X^{0.72}\). Zhao's \(A=10/3\) means \(\vartheta=3/10\), giving \(X^{1-\vartheta}=X^{7/10}\). This agrees exactly with Zhao Theorem 1.1.
- [decision] As of this audit, Zhao v2 is the strongest **scholarly primary arXiv theorem/preprint** located for the ordinary binary-Goldbach exceptional set. I did not find evidence in the searched primary literature of a peer-reviewed publication of this v2 result, so `current primary-preprint record` is safer wording than `current published record`.

### Bhowmik–Grimmelt 2026 current structural exposition

- Located Gautami Bhowmik and Lasse Grimmelt, **“The exceptional set of the Goldbach problem”**, arXiv:2607.27282v2 [math.NT], v2 dated 13 Aug 2026 (v1 29 Jul 2026), stated on arXiv as to appear in *Analysis Mathematica*. URL: https://arxiv.org/abs/2607.27282 ; HTML: https://arxiv.org/html/2607.27282v2 ; arXiv DOI: https://doi.org/10.48550/arXiv.2607.27282 .
- [literature] Section 6, equations (6.6)–(6.7), gives a clean statement of the arithmetic sparsity condition:
  \[
  |\mathfrak S(\chi_1,\chi_2,N)|\le\eta
  \]
  unless
  \[
  r_1\mid C(\eta)N,\qquad r_2\mid C(\eta)N,\qquad \operatorname{cond}(\chi_1\overline{\chi_2})<\eta^{-3}.
  \]
  Thus any **non-negligible generalized-singular-series pair** is tied to character conductors dividing a bounded multiple of \(N\), and the two characters must differ only by a bounded-conductor twist.
- [literature] Theorem 6.3 restates Pintz's major-arc explicit formula and cites Part I Theorem 1 and Part II Theorem A.
- [literature] Section 6 then makes the partition explicit. For the subset \(R'\) of generalized exceptional characters whose conductors divide \(C_1(\varepsilon)N\), let \(q(R')\) be their conductor lcm. Classes with \(q(R')>X^\vartheta\) have at most \(C_1(\varepsilon)X^{1-\vartheta}\) integers and are *discarded as part of the exceptional set*. Remaining \(q\le X^\vartheta\) classes reduce to zero sums for a single modulus \(q\).
- [literature] An equivalence relation joins characters through chains of bounded-conductor quotients. The two-dimensional dangerous-zero contribution is bounded by a sum of squares of one-dimensional Linnik-type weighted zero sums. Proposition 6.4 records Pintz's \(\vartheta<0.28\), hence \(E(X)<X^{0.72}\).
- [literature] Section 4/6 makes the other averaging bottleneck explicit: a standard minor-arc argument leaves \(O(X/R+X^{3/5})\) exceptional values in the presentation used there. In Pintz's own sharp setup the quoted equation (2.6) is \(O((X/P)\log^{10}X)\).

### Explicit sign stress test from the Siegel-zero formula

- [literature] Bhowmik–Grimmelt equation (8.1), for a primitive real exceptional character \(\widetilde\chi\) of conductor \(\widetilde r\), states in particular
  \[
  \mathfrak S(\widetilde\chi,\widetilde\chi,N)=\widetilde\chi(-1)\mathfrak S(N)\quad\text{when }\widetilde r\mid N.
  \]
- [literature] Proposition 8.1 gives an exceptional-zero Goldbach formula (outside an explicitly counted exceptional set). The pole-pole term is \(\mathfrak S(N)N\), while the \(\widetilde\chi,\widetilde\chi\) secondary term is proportional to the above signed generalized singular series and \(N^{2\widetilde\beta-1}\).
- [proved_lemma] If \(\widetilde\chi(-1)=-1\) and \(\widetilde\beta\) is extremely close to 1, then \(N^{2\widetilde\beta-1}\) is of order \(N\), so this secondary term is of the **same scale and opposite sign** as the positive classical pole-pole term. Therefore the statement `\(\mathfrak S(N)>0\)` cannot by itself imply that the full major-arc contribution is positive. This is not merely a speculative sign objection: both Pintz 2018 and Bhowmik–Grimmelt 2026 write the negative-sign scenario explicitly.
- [literature] The same Proposition 8.1 proof adds minor arcs only for all but \(O_\varepsilon(X^{1+\varepsilon}/R+X^{3/5+\varepsilon})\) even \(N\). Theorem 8.2 derives absence of an exceptional zero under a sparse Hardy–Littlewood-type hypothesis on *almost all multiples* of its conductor; this is not an unconditional individual-Goldbach theorem.

### Non-scholarly stronger 2026 claim found and quarantined

- Located Lorenzo Schiavone, **“A computer-assisted 23/33 + ε bound for the exceptional set in the binary Goldbach problem”**, dated 18 Jul 2026, website https://goldbach-nine.vercel.app/ .
- [candidate_breakthrough] The site claims
  \[
  E(X)\ll_\varepsilon X^{23/33+\varepsilon},\qquad 23/33\approx0.696969,
  \]
  which would improve \(7/10\) by \(1/330\).
- [decision] Do **not** promote this to a literature theorem/current accepted record. The site itself labels the manuscript `Unrefereed preprint` and states that the analytic correspondence with Zhao and Pintz still requires independent specialist verification. Searches in this audit did not locate an arXiv record or independent scholarly validation. It is therefore retained only as an unverified candidate claim.

## 2026-08-28 structural analysis for a hypothetical individual exception

### What structure is actually forced, and under which qualification?

- [decision] Avoid the overclaim `every Goldbach exception must be divisible by a bad modulus`. Pintz/Zhao have a separate minor-arc exceptional bucket. The correct statement is conditional on being outside the minor-arc exceptional set, or more narrowly describes the **major-arc obstruction**.
- [proved_lemma] Fix one Pintz conductor class \(R'\). If every \(r_i\in R'\) divides the same integer \(C_1N\), then their least common multiple
  \[
  q=q(R')=\operatorname{lcm}(r_i:r_i\in R')
  \]
  also divides \(C_1N\). Hence
  \[
  q/\gcd(q,C_1)\mid N.
  \]
  If \(q>X^\vartheta\), then \(N\) is constrained to a progression of multiples of a divisor at least \(q/C_1>X^\vartheta/C_1\). Consequently the number of such \(N\le X\) is at most \(C_1X/q\ll X^{1-\vartheta}\). This elementary divisibility count is exactly the mechanism behind Pintz's class deletion.
- [literature + proved_lemma] At Zhao's \(\vartheta=3/10\), the dangerous large-lcm major-arc classes satisfy
  \[
  q>X^{3/10},\qquad q\mid C_1N,
  \]
  and each fixed class contains \(O(X^{7/10})\) values. Because only boundedly many generalized exceptional characters/classes occur (after fixing the small parameters), the total remains \(O(X^{7/10})\).
- [literature] For \(q\le X^{3/10}\), Zhao's Theorem 1.2 supplies a uniform weighted-zero gap \(1-c_1\) under the reduction's hypotheses, which is precisely what prevents the dangerous zero terms from consuming the full pole-pole main term in those retained classes.
- [open] This does **not** determine a concrete modulus \(q\) for a hypothetical specified \(N\). The generalized exceptional characters depend on the scale/cutoffs and possible near-1 zeros. The constants are ineffective, and the framework gives a bounded family of possible conductors, not an explicit computable obstruction list valid at all \(N\).

### Can this structure + classical singular-series positivity eliminate each individual exception?

- Candidate shortcut tested: `For even N, \mathfrak S(N)>0. Dangerous conductors divide C N. Therefore the major term is positive and N must have a Goldbach representation.`
- [refuted] The shortcut fails at the **sign** step. The explicit formula contains generalized-zero secondary terms, not merely the positive pole-pole term. A real exceptional character with \(\widetilde r\mid N\) can have \(\mathfrak S(\widetilde\chi,\widetilde\chi,N)=-\mathfrak S(N)\), producing cancellation on the same order as the main term when its zero is close to 1.
- [refuted] It also fails at the **uniformity/individuality** step. Zhao/Pintz prove a weighted-zero margin for retained \(q\le X^{3/10}\) classes but explicitly throw away \(q>X^{3/10}\) classes by a cardinality argument. Small cardinality is not emptiness.
- [refuted] It further fails at the **minor-arc** step. The minor-arc estimate is pointwise only after removing \(O(X/P\,\mathrm{polylog}\,X)\) (or analogous) exceptional \(N\). An individual Goldbach exception could lie in that discarded set without satisfying the major-arc bad-modulus structure.
- [proved_lemma] Therefore the Pintz/Zhao structural information plus the positivity of the *classical* singular series is insufficient, with current inputs, to deduce `no individual exceptions`. To close the gap one would need at least one genuinely new pointwise ingredient: e.g. pointwise minor-arc control strong enough for every \(N\), or a theorem eliminating all large-\(q\) bad-modulus classes rather than counting them, together with signed control of all generalized-singular-series secondary terms.

## 2026-08-28 adversarial stress tests

- **Hidden averaging:** [open/blocker] present twice: minor-arc exceptional values and deletion of large-lcm conductor classes. These are the decisive barriers from an exceptional-set theorem to an individual theorem.
- **Parity:** [checked] all singular-series positivity statements used are for even \(N\), matching binary Goldbach. No inference is made for odd \(N\).
- **Uniformity:** [open/blocker] Zhao's Theorem 1.1 has an ineffective constant; Theorem 1.2 applies for \(q\ge q(H,c_0)\). This does not supply an explicit finite cutoff permitting a finite-computation closure.
- **Sign:** [checked/refutation] generalized singular-series terms are signed/complex in general; the exceptional-real-character identity gives an explicit \(\pm\mathfrak S(N)\) case. Positivity of \(\mathfrak S(N)\) is therefore not positivity of the full explicit formula.
- **Convergence:** [checked as literature dependency] the classical singular series for even \(N\) has the standard convergent Euler product and is bounded away from zero in the 2026 survey. The generalized series/formula are imported from Pintz Part I/II rather than rederived here.
- **Finite exceptions:** [open/blocker] all asymptotic exceptional-set results still permit finitely many (indeed potentially infinitely many sparse) exceptions. Ineffectivity prevents extracting a finite threshold from the cited theorems alone.
- **Prime versus von Mangoldt/prime powers:** [checked conceptually] the exceptional-set papers formulate the relevant Goldbach count in prime-weighted form or control prime-power contamination in the analytic setup. No new conversion claiming an individual prime representation is made here.
- **Endpoint/exponent arithmetic:** [checked] \(10/3=1/(3/10)\), hence \(1-3/10=7/10\); \(25/7=1/(7/25)\), hence \(1-7/25=18/25=0.72\). Zhao v2 itself states the exact \(O(X^{7/10})\) endpoint, so this audit does not infer the endpoint merely by taking a limit from Pintz's strict \(\vartheta<0.28\).
- **Potential stronger claim:** [open/candidate] the website-hosted \(23/33+\varepsilon\) manuscript has not passed the source-level analytic verification it itself says is required, so it cannot alter the dependable conclusion of this audit.

## Working conclusion before RESULT.md

- [literature] Best dependable current primary-preprint exponent located: Zhao 2026 v2, \(E(X)=O(X^{7/10})\), ineffective.
- [literature] Pintz-style major-arc obstructions are arithmetically sparse: significant generalized-singular-series pairs require bad character conductors dividing a bounded multiple of \(N\), with bounded quotient conductor; after classing, their lcm \(q\) divides \(C_1N\).
- [proved_lemma] At the \(3/10\) cutoff, retained \(q\le X^{3/10}\) classes are handled by Zhao's weighted-zero theorem; large \(q>X^{3/10}\) classes are only shown to contain \(O(X^{7/10})\) integers, not zero integers.
- [refuted] Classical singular-series positivity does not rule out individual exceptions because secondary zero terms can cancel it, and because minor-arc / large-\(q\) exceptional buckets remain only cardinality-controlled.
- [open] No proof or disproof of binary Goldbach emerged from this route.

## 2026-08-28 finalization checks

- Wrote `RESULT.md` as the self-contained synthesis with exact source metadata, theorem/equation pointers, claim-status labels, arithmetic-structure analysis, failure modes, and unresolved blockers.
- Ran a lightweight status-label audit on `RESULT.md`. The first draft exposed a few descriptive composite tags (`checked`, `open/blocker`, etc.); these were normalized to the task's allowed vocabulary. A second audit found only `candidate_breakthrough`, `literature`, `open`, `proved_lemma`, and `refuted` among bold claim-status tags.
- Inspected `lws child-complete --help`; exact completion syntax is `lws child-complete <child_task_id> --completion-ref <ref>`. Completion will be invoked only after the final `RESULT.md` hash is computed.
- No local Lean command was run. No push was performed. All explicit research-output file-write/edit calls in this child targeted only `outputs/G03/TRACE.md` or `outputs/G03/RESULT.md`; the separately required LWS bind/complete operations mutate only LWS task state.
- Verified the output directory contains `TRACE.md` and `RESULT.md`. The first PowerShell verification command displayed file metadata but formatting suppressed the hash rows, so I reran it with explicit string output rather than guessing.
- Final `RESULT.md` SHA-256 before LWS completion: `17a5e74e444fee63a38ee6ec762cd42d6d572cdcef536002c026055c2e1b6edc`. This is the completion reference to use.
- Marked LWS child `goldbach-g03-260828` complete successfully. LWS returned `durable_task_status=completed`, `legacy_task_state=COMPLETED`, generation 1, with completion ref `sha256:17a5e74e444fee63a38ee6ec762cd42d6d572cdcef536002c026055c2e1b6edc`.
