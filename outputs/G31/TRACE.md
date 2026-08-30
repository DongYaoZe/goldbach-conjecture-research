# G31 TRACE — independent binary Goldbach attempt

All timestamps are local workspace chronology on 2026-08-28 unless otherwise noted. Claim labels follow `00_RESEARCH_PROTOCOL.md`.

## 00. Session/bootstrap

- Started NEW durable Local Shell logical session `s_639e296b17a048e0b6dcc731`, active run `r_5921ae17fcb91751428e1ed7`, in Goal mode.
- Bound it to LWS child `goldbach-g31-260828` via `python -m lws child-bind-session ...` from the LWS repo; command succeeded.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G31.md` only. No shared output/synthesis/audit file was edited because child write scope is strictly `outputs/G31/`.
- Hard constraints acknowledged: no local Lean compilation; finite computation is only evidence; literature provenance must be exact where relied upon; any apparent proof must be stress-tested for averaging/parity/uniformity/sign/convergence/finite exceptions.

## 01. Initial strategy selection

**Decision.** Start from the exact Goldbach correlation rather than the parent's preferred route, and ask whether a known “almost all” theorem can be upgraded to a pointwise theorem by a local stability/translation argument. This is attractive because binary Goldbach failures, if any, are known/expected to form an extremely sparse exceptional set, but a proof needs a mechanism that forbids even one isolated exception.

Define the weighted correlation
\[
R(N)=\sum_{n=1}^{N-1}\Lambda(n)\Lambda(N-n).
\]
For even `N`, positivity of a contribution from two primes (up to prime-power contamination, which can be separately bounded) would imply a Goldbach representation. Circle-method heuristics predict `R(N) ~ \mathfrak S(N)N` with positive singular series.

**Primary obstruction to test.** Known mean-square / almost-all estimates can leave isolated `N`; perhaps an averaging identity plus local continuity in `N` could rule those out. Need to determine whether any rigorous Lipschitz/stability bound on `R(N+2)-R(N)` is strong enough relative to the main term. Suspicion: no, because shifting the second von Mangoldt factor by 2 probes prime-pair correlations and can fluctuate on order comparable to the target.

## 02. Current literature checkpoint: how sparse can exceptions be?

**[literature]** Genheng Zhao, *The exceptional set of Goldbach problem and Linnik's constant*, arXiv:2511.05631v2, revised 2026-01-23, URL https://arxiv.org/abs/2511.05631 , arXiv DOI https://doi.org/10.48550/arXiv.2511.05631. The abstract states `E(X)=O(X^{7/10})`, with ineffective implicit constant, for the number of even integers below X not representable as two primes. This improves the older explicit-power exceptional-set line but still permits isolated exceptions.

**[literature]** Gautami Bhowmik and Lasse Grimmelt, *The exceptional set of the Goldbach problem*, arXiv:2607.27282v2, revised 2026-08-13, to appear in *Analysis Mathematica*, URL https://arxiv.org/abs/2607.27282 , arXiv DOI https://doi.org/10.48550/arXiv.2607.27282. Introduction explicitly says binary Goldbach remains unanswered; §1 reviews the exceptional-set route, including Montgomery–Vaughan and Pintz, and notes empirical verification to `4·10^18`. The paper's new contributions are an explicit major-arc formula and a connection from a sparse Hardy–Littlewood hypothesis to non-existence of exceptional zeros; it does not close the binary conjecture.

**Decision from literature.** Any attempt to deduce Goldbach solely from a global bound `E(X)=O(X^theta)` with fixed `theta>0` is logically insufficient unless one separately proves a *clustering/repulsion* principle saying that one exception forces more than `X^theta` exceptions in a comparable range. No such principle is imported from the cited literature.

## 03. Attempt A — local stability / exception clustering

Try to prove: if `R(N)=0` (no Goldbach pair), then `R(N+2h)` is abnormally small for many `|h|<=H`, forcing a cluster of exceptions.

Write
\[
R(N+2h)-R(N)=\sum_n \Lambda(n)\bigl(\Lambda(N+2h-n)-\Lambda(N-n)\bigr)
\]
(up to harmless endpoint conventions). A deterministic triangle/Cauchy bound gives
\[
|R(N+2h)-R(N)|\le \|\Lambda\|_2\,\|\tau_{2h}\Lambda-\Lambda\|_2.
\]
Since `||Λ||_2^2 ~ N log N`, and for a generic nonzero shift the second factor also has square norm of order at most/about `(N log N)^{1/2}` without a strong prime-pair cancellation theorem, the resulting scale is `N log N`, larger than the desired Goldbach main term `~N`. Thus no useful continuity follows from L2.

More fundamentally, the difference contains the two-point prime structure at shift `2h`; controlling it pointwise strongly enough is itself twin-prime/prime-pair strength. Therefore the desired cluster lemma is not a free consequence of exceptional-set bounds.

**[refuted route]** “One exception must force a long interval of exceptions by continuity of the Goldbach representation function” fails: the representation function has no proven Lipschitz control on a scale `o(N)` strong enough to preserve zero/nonzero status.

## 04. Attempt B — parity-sensitive rough decomposition

A useful exact observation emerged.

### Lemma B1 [proved_lemma]
Let `N>=4`, let `z=N^(1/3)` (strict inequalities interpreted literally), and let `m` be an integer with `1<m<N` whose least prime factor satisfies `P^-(m)>z`. Then `m` is either prime or the product of exactly two primes counted with multiplicity. Consequently
\[
1_{m\ \mathrm{prime}}=1_{P^-(m)>z}\frac{1-\lambda(m)}2
\]
for every `m` in this rough range.

**Proof.** If such an `m` had at least three prime factors counted with multiplicity, then `m>(N^{1/3})^3=N`, contradiction. On a prime, `lambda=-1`; on a product of two primes, `lambda=+1`. QED.

For a fixed even `N`, define over primes `p<N`
\[
A_z(N)=\sum_p 1_{P^-(N-p)>z},\qquad
L_z(N)=\sum_p \lambda(N-p)1_{P^-(N-p)>z}.
\]
Ignoring `N-p=1` (which has lambda +1 and contributes zero to `(1-lambda)/2` anyway), Lemma B1 gives the exact identity
\[
G_{>z}(N)=\#\{p+q=N:\ p,q\text{ prime},\ q>z\}=\frac{A_z(N)-L_z(N)}2.
\]
Thus a sufficient condition for Goldbach is the *strict parity imbalance* `L_z(N)<A_z(N)`.

This reframes the task cleanly: `A_z` is a sifted prime sequence and `L_z` is its parity-signed version. If all survivors were semiprimes, then `L_z=A_z`; any strict deficit forces a prime survivor.

### Stress check against the sieve level
For the sequence `N-p`, ordinary Bombieri–Vinogradov gives distribution to moduli roughly `D=N^{1/2-o(1)}`. A one-dimensional lower-bound linear sieve at sifting threshold `z=N^{1/3}` has parameter
\[
s=\frac{\log D}{\log z}\approx\frac{1/2}{1/3}=3/2.
\]
The lower sieve function is zero for `s<=2`; hence ordinary linear sieve cannot even prove the needed positive lower bound for `A_z` at this threshold. Lowering `z` enough to make `s>2` admits integers with 3 or more prime factors, at which point `(1-lambda)/2` no longer isolates primes. This is an explicit form of the parity barrier.

Chen's double sieve circumvents enough of this to prove `prime + P2`, but it does not supply the sign inequality `L_z<A_z`: if Goldbach failed, its P2 representations could all be semiprime and have lambda `+1`.

**Candidate bridge [open].** Combine a Chen-type positive lower bound for a carefully weighted P2 set with a parity-sensitive estimate showing that the Liouville-weighted part is at most `(1-delta)` of the unsigned part. This would yield an actual prime. No such estimate is currently proved here.

## 05. Relevant Liouville literature and why it does not close B

**[literature]** Alexander P. Mangerel, *On a Goldbach-Type Problem for the Liouville Function*, International Mathematics Research Notices 2024(16), 11865–11877, published 2024-07-03, DOI https://doi.org/10.1093/imrn/rnae149 ; arXiv:2404.12117v2, URL https://arxiv.org/abs/2404.12117. Theorem 1.2 in the published version proves for every `N>=11`
\[
\left|\sum_{1\le n<N}\lambda(n)\lambda(N-n)\right|<N-1,
\]
with equality only for `N in {2,3,5,10}`. Remark 2 explicitly discusses the weaker “Liouville Goldbach” question of finding `a+b=N` with both lambda values `-1`, and says the paper's rigidity method is too weak to address it directly.

This is highly relevant conceptually but not enough for Lemma B1's signed sifted sum: Mangerel controls `lambda*lambda`, while B needs a prime-restricted, roughness-conditioned `prime*lambda` correlation at the Goldbach scale.

**[literature]** Lasse Grimmelt and Joni Teräväinen, *The Exceptional Set in Goldbach's Problem with two Chen Primes*, arXiv:2508.16400 (submitted 2025-08-22), URL https://arxiv.org/abs/2508.16400. Theorem 1.1 proves a power-saving exceptional-set result for sums of two Chen primes in the admissible class `n ≡ 4 (mod 6)`; the paper develops non-negative approximants and a power-saving Bombieri–Vinogradov input, and explicitly approximates primes in additive problems by a power-level Cramér/rough-number model. However, the result still has an exceptional set and retains Chen-prime/P2 structure rather than isolating primes pointwise.

## 06. Finite probe attempt (resource-disciplined)

A first naive Python probe up to `N=200,000` recomputed the prime sum for every even `N` and hit the 30-second local timeout. No mathematical conclusion was drawn from the timeout. Decision: reduce/optimize the probe rather than increase resource usage.

### Finite probe result [finite_verified / heuristic only]
The reduced script `rough_liouville_probe.py` checked every even `N` from 1000 to 30000. It verified exactly that `(A_z-L_z)/2` equals the number of Goldbach pairs whose complementary prime exceeds `N^(1/3)`. The most dangerous observed ratio was
`L_z/A_z = -0.152542...` at `N=1238` (`A=59, L=-9, G=34`), and the smallest observed `G_{>z}` was 31 at `N=1112`. Sample ratios were negative as well (e.g. about `-0.3656` at 10000 and `-0.3784` at 30000).

This finite pattern **does not prove** any uniform inequality, but it motivates asking for a constant negative bound `L_z <= -c A_z` rather than merely `L_z<A_z`.

A rough-number heuristic supports the sign. For `u=log N/log z=3`, Buchstab's function satisfies `3 omega(3)=1+log 2`, so the total count of `N^(1/3)`-rough integers up to `N` is heuristically/asymptotically on the scale `(1+log 2)N/log N`. The prime portion is on scale `N/log N`, leaving a semiprime portion on scale `(log 2)N/log N`; hence prime rough numbers outnumber semiprime rough numbers by the constant factor predicted from `1-log 2>0`. In an ideal pseudorandom additive model this would make `L_z/A_z` negative by a fixed constant. The issue is transferring this *global rough-number composition* to the specific shifted-prime slice `m=N-p` pointwise in every even N.

**Adversarial note.** This is precisely where parity can hide: sieve information about divisibility of `N-p` can match the rough-number model while the parity of the number of prime factors is adversarially biased. Therefore the Buchstab constant advantage cannot be promoted to a proof without an additional parity-breaking input.

## 07. Attempt C — recast Goldbach as a parity-sensitive asymptotic sieve

A second structural reduction uses Friedlander–Iwaniec's asymptotic sieve rather than Chen's P2 sieve.

For fixed even `N`, define a nonnegative sequence on `1<=n<N`
\[
a_N(n):=\Lambda_1(N-n),\qquad \Lambda_1(m)=(\log m)1_{m\text{ prime}}.
\]
Then the target weighted Goldbach count is exactly
\[
\sum_{n<N} a_N(n)\Lambda_1(n)
 =\sum_{p+q=N}(\log p)(\log q).
\]
Thus binary Goldbach for `N` is equivalent to detecting a prime in the sequence `a_N`.

The ordinary sieve axioms for divisibility of `n` translate into primes in progressions:
\[
\sum_{d\mid n}a_N(n)=\sum_{m\equiv N\ (d)}\Lambda_1(m)
\]
(after `m=N-n`), so Type-I information is essentially prime distribution in APs. This is precisely the part where Bombieri–Vinogradov supplies average modulus control.

**[literature]** John Friedlander and Henryk Iwaniec, *Asymptotic sieve for primes*, Annals of Mathematics 148 (1998), 1041–1065, DOI https://doi.org/10.2307/121035 , arXiv:math/9811186, URL https://arxiv.org/abs/math/9811186. The paper explicitly introduces an additional bilinear hypothesis `(B)` to break the parity problem. The published discussion states that the cancellation comes from Möbius sign changes in a special bilinear form and explains that classical sieve remainder information alone cannot distinguish Selberg's Liouville parity examples.

For our sequence, the new bilinear object has the schematic form
\[
\sum_{m}\sum_{n\asymp M}\mu(n)\beta(n)\,a_N(mn)
 =\sum_{m}\sum_{n\asymp M}\mu(n)\beta(n)\Lambda_1(N-mn),
\]
possibly after a preliminary sieve and with the exact Friedlander–Iwaniec coefficient restrictions. Therefore a viable parity-breaking route to Goldbach is:

1. verify the Type-I/AP axioms uniformly in the fixed shift `N`;
2. prove the special Möbius-bilinear cancellation for `Lambda(N-mn)` in the critical ranges;
3. invoke the asymptotic sieve to obtain the expected positive prime count in `a_N`.

This is not a proof because Step 2 is open here. But it identifies a concrete parity-breaking analytic estimate rather than a generic appeal to “better sieve”.

### Why Step 2 is genuinely new and not hidden averaging
For fixed `m`, `N-mn` runs through one residue class modulo `m`, so an unweighted `n`-sum is an AP prime-counting problem. The required coefficient `mu(n) beta(n)` is oscillatory and depends on the factorization variable; ordinary Bombieri–Vinogradov does not provide this bilinear cancellation. Replacing the bilinear form by absolute values or by a mean over `N` would lose the pointwise statement and return to an exceptional-set theorem.

**Status:** [conditional] If the Friedlander–Iwaniec asymptotic-sieve hypotheses, including its parity-breaking bilinear axiom with power savings strong enough for the sequence `a_N(n)=Lambda_1(N-n)`, can be verified uniformly for every sufficiently large even `N`, then binary Goldbach follows for all sufficiently large `N`; finite verification would handle the rest. The missing bilinear axiom is the unresolved blocker.

### Additional stress test on Attempt C: available Type-I level is also insufficient
The Friedlander–Iwaniec discussion of hypothesis `(B)` notes that its parity-breaking framework is realistic only when the sieve level `D` is somewhat larger than `x^{2/3+epsilon}` in the relevant setup. For the shifted-prime sequence `a_N(n)=Lambda_1(N-n)`, plain Bombieri–Vinogradov supplies only about `D=N^{1/2-o(1)}`. Even the classical beyond-1/2 fixed-residue improvements are not automatically uniform in the moving residue `N mod d` and in any event do not by themselves supply the special bilinear axiom.

So Attempt C currently has two independent analytic deficits: (i) insufficient uniform Type-I level for a direct application of the 1998 asymptotic-sieve theorem as stated, and (ii) the genuinely parity-sensitive bilinear estimate. Any future use of this route must name a modern sieve variant whose hypotheses fit the available ranges rather than silently importing the Friedlander–Iwaniec conclusion.

## 08. Attempt D — pointwise circle-method minor arcs

Let
\[
S_N(\alpha)=\sum_{n\le N}\Lambda(n)e(\alpha n),\qquad
R(N)=\int_0^1 S_N(\alpha)^2e(-N\alpha)\,d\alpha.
\]
Major arcs produce the positive singular-series main term `~ S(N) N` for even `N`. The binary problem is therefore reduced to proving a **pointwise signed** minor-arc estimate `o(N)`.

A tempting import from ternary Goldbach is to use a minor-arc supremum bound for `S_N`. This fails quantitatively in two variables. Parseval gives
\[
\int_0^1|S_N(\alpha)|^2d\alpha=\sum_{n\le N}\Lambda(n)^2\asymp N\log N.
\]
Hence replacing the signed minor integral by its absolute value loses at least the scale `N log N`, already larger than the main term `~N`. A bound on `sup_{minor}|S_N|` does not fix this in the binary case: the useful ternary estimate has one factor placed in `L^infty` and two in `L^2`, but there is no spare third factor here.

Similarly, a mean-square estimate for the minor-arc Fourier coefficients can prove that *most* even `N` have the predicted representation count, but Bessel/Markov permits isolated large coefficients and therefore yields only an exceptional-set theorem. This exactly matches the literature trajectory.

**[refuted route]** Standard minor-arc norm bounds plus the major-arc asymptotic do not prove pointwise binary Goldbach. Any claimed proof that takes absolute values on the binary minor arcs and compares with an `O(N)` major term must account for the `N log N` Parseval scale.

**Potential escape [open].** One needs cancellation in the specific Fourier coefficient
\[
\int_{\mathfrak m}S_N(\alpha)^2e(-N\alpha)d\alpha,
\]
not merely a norm bound on `S_N`. Such cancellation is another formulation of the same two-prime correlation difficulty; averaging over `N` is not allowed in a proof for every even integer.

## 09. Explicit near-miss results and finite range

**[literature]** Matteo Bordignon, *An explicit version of Chen's theorem*, Bulletin of the Australian Mathematical Society 105 (2022), 344–346, DOI https://doi.org/10.1017/S0004972721001301. Theorem 1 states that every even number larger than `exp(36)` is the sum of a prime and an integer that is a product of at most two primes. This is an explicit prime+P2 theorem, not prime+prime.

**[literature]** Matteo Bordignon, Daniel R. Johnston, Valeriia Starichkova, *An explicit version of Chen's theorem and the linear sieve*, International Journal of Number Theory 21 (2025), 2497–2572, DOI https://doi.org/10.1142/S1793042125501192 , arXiv:2207.09452. The published abstract gives an effective explicit Chen theorem (threshold `exp(exp(32.7))`) and an explicit linear sieve. Again the second summand is only known to have at most two prime factors.

**[literature / finite_verified externally]** Tomás Oliveira e Silva, Siegfried Herzog, Silvio Pardi, *Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10^18*, Mathematics of Computation 83 (2014), 2033–2060, DOI https://doi.org/10.1090/S0025-5718-2013-02787-1. The paper verifies binary Goldbach for all even `N <= 4·10^18`.

**Finite-exception check.** Any asymptotic proof obtained here would still need an *effective* threshold no larger than, or explicitly bridgeable to, the verified finite range. Zhao's `E(X)=O(X^{7/10})` has an ineffective constant and cannot supply such a threshold. A statement “all sufficiently large N” with an ineffective lower bound is not enough by itself to combine with the `4·10^18` computation.

## 10. Adversarial self-check before final conclusion

### Hidden averaging
- **Check:** Zhao's `E(X)=O(X^{7/10})`, mean-square circle-method bounds, Bombieri--Vinogradov, and any average-over-moduli statement do not imply a statement for each even `N` unless the dependence on `N` is controlled pointwise.
- **Outcome:** No step in the claimed internal lemmas uses such an upgrade. All routes that would require it are marked `open` or `refuted`.

### Parity
- **Check:** Ordinary sieve information cannot distinguish an odd from an even number of prime factors among sifted survivors. At `z=N^{1/3}`, the exact Liouville identity makes the parity issue visible rather than hiding it.
- **Outcome:** The missing inequality `L_z(N)<A_z(N)` is explicitly parity-sensitive and is not asserted. Chen's prime+P2 theorem is not silently promoted to prime+prime.

### Uniformity in the target N
- **Check:** A Type-I or Type-II estimate that holds on average over target shifts, or for most residue classes, is not enough for binary Goldbach for every even `N`.
- **Outcome:** Attempt C requires uniform estimates for every sufficiently large fixed even `N`; this is listed as an unresolved hypothesis.

### Sign
- **Check:** In the circle method, replacing the signed minor-arc Fourier coefficient by an absolute-value integral gives the `N log N` Parseval scale and destroys the comparison with the `~N` main term.
- **Outcome:** No positivity claim is inferred from an unsigned minor-arc bound. In the rough-Liouville route the sign of `lambda` is retained exactly.

### Convergence / truncation / prime powers
- **Check:** Lemma B1 and its identity are finite sums, so no convergence exchange is present. The circle-method expression using von Mangoldt `Lambda` includes prime powers; positivity of that weighted correlation alone could in principle come from prime-power terms unless they are separately removed or bounded.
- **Outcome:** The exact sieve reformulation uses `Lambda_1(m)=(log m)1_{m prime}` and therefore contains no prime-power contamination. No claim from `Lambda` positivity is used to conclude Goldbach.

### Finite exceptions and effectiveness
- **Check:** An ineffective theorem saying “all sufficiently large even N” cannot simply be glued to verification through `4*10^18` unless its threshold is effective and below/covered by the verified range.
- **Outcome:** Zhao's exceptional-set estimate has an ineffective constant and is not used for such a finite bridge. Any future asymptotic proof must provide an effective threshold or an independent finite reduction.

## 11. Final research decision

After four distinct approaches (exception clustering, rough-Liouville/Chen, parity-sensitive asymptotic sieve, and pointwise circle method), no rigorous infinite step was found that breaks the binary parity/pointwise-correlation obstruction. The strongest internally proved contribution is Lemma B1 and the exact identity `G_{>z}=(A_z-L_z)/2`, which packages the prime-vs-semiprime obstruction into a single signed shifted-prime statistic. The most concrete future analytic target is a uniform parity-breaking Type-II/Mobius-bilinear estimate for the shifted-prime sequence; proving such an estimate at sufficient ranges would be genuinely new and potentially decisive, but it remains open here.

**Final claim status:** `open` — binary Goldbach is not proved or disproved by G31.

## 12. Finalization checkpoint

- Final `RESULT.md` saved successfully.
- SHA-256 computed as `eab4fdd27ee5ab715ce4064d778c32e60ed244c146510aea9862d129e02b666e`.
- Operational mistake: the first attempt to query `python -m lws child-complete --help` was run from the Goldbach research workspace rather than the LWS repository, so Python returned `No module named lws`. This did not modify any research output or LWS state. Decision: retry only from the designated LWS repo with `PYTHONPATH=src`.
- Pre-completion Local Shell status: durable session `s_639e296b17a048e0b6dcc731`, active run `r_5921ae17fcb91751428e1ed7`; Goal mode active; all research/stress/result steps completed and only finalization remains active.

## 13. LWS completion

- LWS child `goldbach-g31-260828` marked `completed` successfully.
- Completion reference: `sha256:eab4fdd27ee5ab715ce4064d778c32e60ed244c146510aea9862d129e02b666e`.
- LWS returned generation `1`, protocol revision `4`, legacy task state `COMPLETED`.
- No push was performed. No shared Goldbach protocol, task index, audit log, synthesis file, or another child's output was edited.
