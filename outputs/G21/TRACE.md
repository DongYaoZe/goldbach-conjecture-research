# G21 Research Trace

## 2026-08-28 — session initialization

- Durable LSM session: `s_d9964d11ff0455e05631eab1`; active run: `r_d70b8b1b8fae8a4f9f174071`.
- LWS child: `goldbach-g21-260828`; binding command succeeded from the LWS repo.
- Goal mode enabled with a 7-step plan.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G21.md` before substantive research.
- Write scope is strictly `outputs/G21/`. The shared protocol asks for `audit/ACTIVITY.jsonl`, while the G21-specific user instruction explicitly forbids editing the shared audit log. Therefore this child records every substantive step here in `TRACE.md` and does not edit shared audit files.
- Objective: deterministic identities/inequalities for Goldbach representation counts, especially via convolution, energies, averages, Cauchy-Schwarz/Holder/positivity; false candidate inequalities must receive explicit counterexamples.
- No local Lean compilation will be run.


## 2026-08-28 — first deterministic identities and density-barrier check

### Setup
For a finite set \(A\subset\mathbb Z\), define the ordered sum-representation function
\[
r_A(s)=\#\{(a,b)\in A^2:a+b=s\}=(1_A*1_A)(s).
\]
For Goldbach at an even integer \(N>4\), let \(P_N=\{p<N:p\text{ prime and odd}\}\). Then the ordered Goldbach count is exactly
\[
r_G(N)=r_{P_N}(N)=|P_N\cap(N-P_N)|.
\]
(The prime 2 contributes only to \(N=4\), because for even \(N>4\), \(N-2\) is even \(>2\).)

### Exact/global identities
1. \(\sum_s r_A(s)=|A|^2\). This is just counting all ordered pairs in \(A^2\).
2. \(\sum_s r_A(s)^2=E_+(A)\), the additive energy \(\#\{a+b=c+d:a,b,c,d\in A\}\).
3. If \(S_A(\alpha)=\sum_{a\in A}e^{2\pi i a\alpha}\), then
   \[
   r_A(s)=\int_0^1 S_A(\alpha)^2e^{-2\pi i s\alpha}\,d\alpha,
   \qquad
   E_+(A)=\int_0^1|S_A(\alpha)|^4\,d\alpha.
   \]
4. Cauchy-Schwarz gives the support lower bound
   \[
   |A+A|\ge \frac{|A|^4}{E_+(A)}.
   \]
   This controls only how many sums occur; it does not force any prescribed target \(N\) to occur.

### Sharp reflection/intersection lower bound
Let \(U\) be a finite set invariant under reflection \(x\mapsto N-x\), and \(A\subset U\). Then
\[
r_A(N)=|A\cap(N-A)|\ge 2|A|-|U|,
\]
by inclusion-exclusion, since \(|N-A|=|A|\). The inequality is sharp: if \(|A|\le |U|/2\), one may choose at most one element from each reflection pair and make the intersection empty.

For Goldbach, take \(U\) to be the \(N/2\) odd integers in \([1,N-1]\). Then for even \(N>4\),
\[
r_G(N)\ge 2(\pi(N-1)-1)-\frac N2.
\]
This is rigorous but asymptotically useless, because the odd-prime density tends to 0, so eventually \(2(\pi(N-1)-1)<N/2\).

### Finite experiment on this bound
A first local script attempted to import `sympy` and failed with `ModuleNotFoundError: No module named 'sympy'`; this failed tool attempt is recorded because the task requires chronological traceability. I then reran with a self-contained Eratosthenes sieve.

Exact results through 500 included:
- \(N=6\): lower bound 1, actual ordered count 1.
- \(N=10\): lower bound 1, actual 3.
- \(N=50\): lower bound 3, actual 8.
- \(N=90\): lower bound 1, actual 18.
- \(N=100\): lower bound -2, actual 12.
- \(N=120\): lower bound -2, actual 24.
The last even \(N\le 500\) with a positive bound was \(N=114\), where the bound is 1 and the actual ordered count is 20. A second exact sieve through \(10^6\) found no positive value after 114. This finite fact is only diagnostic; the eventual failure is already proved by the prime number theorem (or much weaker upper bounds for \(\pi(x)\)).

### Explicit counterexample to a common Cauchy/energy misuse
Take \(A=\{1,2,6,7\}\) and target \(N=10\). Exact enumeration gives
\[
r_A(10)=0,\quad |A|=4,\quad |A+A|=9,\quad E_+(A)=36,\quad \sum_s r_A(s)=16.
\]
The nonzero convolution counts are
\[
(2,1),(3,2),(4,1),(7,2),(8,4),(9,2),(12,1),(13,2),(14,1).
\]
Thus any argument that tries to turn the positive global quantities \(|A|\), \(|A+A|\), \(\|r_A\|_1\), or \(E_+(A)=\|r_A\|_2^2\) into a strictly positive lower bound for every individual \(r_A(N)\) is false without extra target-specific structure. In particular the tempting but invalid pointwise inference \(r_A(N)\ge |A|^2/|A+A|\) would predict \(0\ge16/9\).

Decision: global Cauchy-Schwarz/Hölder identities are useful for support or average statements, but by themselves cannot bridge to a fixed even target. The next step is to search for target-sensitive identities and to test whether positivity, congruence sieving, cumulative averages, or weighted prime convolutions can add enough structure.

## 2026-08-28 — target-sensitive identities, moment criterion, and weighted von Mangoldt bridge

### Reflection mismatch identity (proved_lemma)
Let \(R_Nx=N-x\) on a finite reflection-stable universe \(U\), and \(A\subset U\). Since both \(1_A\) and \(1_{R_NA}\) are \(0/1\)-valued,
\[
\|1_A-1_{R_NA}\|_2^2=|A\triangle R_NA|=2|A|-2|A\cap R_NA|.
\]
Therefore
\[
\boxed{r_A(N)=|A|-\tfrac12\|1_A-1_{R_NA}\|_2^2.}
\]
Equivalently, if \(1_A=s+a\) is decomposed into the \(+1\) and \(-1\) eigenspaces of the reflection operator \(R_N\), then
\[
r_A(N)=\langle1_A,R_N1_A\rangle=\|s\|_2^2-\|a\|_2^2.
\]
This explains a positivity trap: autocorrelation kernels and \(|S(\alpha)|^2\) are positive-semidefinite objects, but the fixed-sum Goldbach form is a reflection quadratic form with both \(+1\) and \(-1\) eigenspaces. Cauchy-Schwarz yields only
\(|r_A(N)|\le |A|\), an upper bound. A lower bound requires control of the antisymmetric/reflection-mismatch energy, which for primes is essentially the target-specific problem itself.

### Complement identity (proved_lemma)
Writing \(C=U\setminus A\), direct expansion of \(1_C=1-1_A\) gives
\[
\boxed{r_A(N)=2|A|-|U|+r_C(N).}
\]
For Goldbach in the odd universe this reads
\[
r_G(N)=2(\pi(N-1)-1)-N/2+r_{\mathrm{odd\ nonprimes}}(N).
\]
This is exact, but it does not evade Goldbach: to improve the crude inclusion-exclusion bound one must lower-bound the composite-composite reflection overlap almost to its maximal possible value. The missing amount is exactly the union/intersection information containing the prime-prime overlap.

### Optimal first/second-moment pointwise inequality (proved_lemma)
Let \(x_1,\dots,x_m\ge0\), with \(S=\sum_i x_i\) and \(Q=\sum_i x_i^2\). Fix \(j\). Cauchy-Schwarz on the other \(m-1\) coordinates gives
\[
(S-x_j)^2\le(m-1)(Q-x_j^2).
\]
Solving the quadratic inequality yields, for every \(j\),
\[
\boxed{x_j\ge \frac{S-\sqrt{(m-1)(mQ-S^2)}}{m}.}
\]
Hence all \(x_j>0\) whenever
\[
\boxed{\frac{S^2}{Q}>m-1.}
\]
For integer-valued \(x_j\), the same criterion follows from the support estimate
\(|\operatorname{supp}x|\ge S^2/Q\): since support size is an integer at most \(m\), \(S^2/Q>m-1\) forces full support. This criterion is sharp as a statement based only on \(S,Q,m\): one zero and \(m-1\) equal positive entries has \(S^2/Q=m-1\).

Applied to Goldbach counts over any finite block \(I\) of \(m\) even targets, this gives a rigorous route from first and second moments to *zero exceptions*, but the required accuracy is much stronger than an ordinary mean-square/asymptotic statement: the coefficient of variation must be so small that \(S^2/Q>m-1\), i.e. relative variance \(<1/(m-1)\).

### Finite diagnostic of the moment criterion
Using exact prime sieving and ordered Goldbach counts on dyadic intervals \([X/2,X]\):
- \(X=200\): \(m=51\), \(S^2/Q=45.35=0.889m\).
- \(X=1000\): \(m=251\), \(S^2/Q=215.76=0.860m\).
- \(X=5000\): \(m=1251\), \(S^2/Q=1067.33=0.853m\).
- \(X=10000\): \(m=2501\), \(S^2/Q=2128.22=0.851m\).
Thus raw Goldbach counts have far too much deterministic variation for the global second-moment full-support criterion.

I then divided \(r_G(N)\) by the usual \(N\)-dependent Hardy-Littlewood local factor \(K(N)=\prod_{p\mid N,p>2}(p-1)/(p-2)\) (the constant Twin-Prime factor cancels in \(S^2/Q\)). This substantially improves uniformity but is still nowhere near the threshold:
- \(X=1000\): normalized \(S^2/Q=0.9702m\), required \(>0.9960m\).
- \(X=5000\): normalized \(0.9752m\), required \(>0.99920m\).
- \(X=10000\): normalized \(0.9755m\), required \(>0.99960m\).
- \(X=30000\): normalized \(0.9761m\), required \(>0.999867m\).
Decision: singular-series normalization removes much structured variance, but a blockwise Cauchy criterion still demands variance shrinking like \(1/m\), vastly stronger than the observed residual variation. This route can bound exceptional sets, but global moments are structurally ill-suited to proving zero exceptions unless one obtains near-pointwise information.

### Hölder generalization (proved_lemma)
For \(q>1\), if \(Q_q=\sum_i x_i^q\) and \(k=|\operatorname{supp}x|\), Hölder gives
\[
S\le k^{1-1/q}Q_q^{1/q},\qquad
k\ge \frac{S^{q/(q-1)}}{Q_q^{1/(q-1)}}.
\]
Thus higher moments also yield support/exception-count information, not a distinguished target. They force full support only if the displayed lower bound exceeds \(m-1\). Large representation peaks make higher moments larger and often worsen this criterion.

### Weighted von Mangoldt bridge to genuine prime-prime Goldbach (proved_lemma)
Define
\[
R_\Lambda(N)=\sum_{n=1}^{N-1}\Lambda(n)\Lambda(N-n),
\]
and the prime-only weighted count
\[
G_\theta(N)=\sum_{p+q=N}\log p\log q.
\]
Let
\[
E_{\rm pp}(N)=\sum_{\substack{p^k<N\\k\ge2}}\log p
=\sum_{k=2}^{\lfloor\log_2(N-1)\rfloor}\theta((N-1)^{1/k}).
\]
Every term of \(R_\Lambda-G_\theta\) has at least one proper prime power as a component. Union-bounding according to which component is the proper prime power and using \(\Lambda(m)\le\log N\) gives
\[
0\le R_\Lambda(N)-G_\theta(N)\le 2(\log N)E_{\rm pp}(N).
\]
Also \(G_\theta(N)\le (\log N)^2r_G(N)\). Therefore
\[
\boxed{r_G(N)\ge\frac{R_\Lambda(N)-2(\log N)E_{\rm pp}(N)}{(\log N)^2}.}
\]
In particular,
\[
\boxed{R_\Lambda(N)>2(\log N)E_{\rm pp}(N)\implies r_G(N)>0.}
\]
This is a genuine deterministic reduction from an easier analytic convolution to Goldbach, with an explicit prime-power contamination threshold.

A completely elementary coarse bound follows from \(\theta(x)\le x\log x\). Writing \(L=\lfloor\log_2(N-1)\rfloor\),
\[
E_{\rm pp}(N)\le \frac12\sqrt N\log N+N^{1/3}\log N\sum_{k=3}^{L}\frac1k,
\]
so the contamination is
\[
2\log N\,E_{\rm pp}(N)
\le \sqrt N(\log N)^2+2N^{1/3}(\log N)^2\sum_{k=3}^{L}\frac1k.
\]
Thus a uniform pointwise lower bound for \(R_\Lambda(N)\) merely exceeding roughly \(\sqrt N\,\mathrm{polylog}(N)\) would already imply Goldbach for sufficiently large even \(N\), after finite verification. This is dramatically weaker than the Hardy-Littlewood expected scale \(\asymp N\), but obtaining such a lower bound for *every* even \(N\) remains the unresolved core.

A local exact check for \(N=20,50,100,200,500,1000,2000\) verified the decomposition numerically. Example \(N=1000\): \(r_G=56\), \(R_\Lambda=1880.07\), \(G_\theta=1823.05\), actual prime-power contamination \(57.03\), while the simple exact upper bound \(2\log N\,E_{\rm pp}=558.64\). The derived lower bound gives \(r_G\ge27.69\), consistent with the exact integer count. This experiment checked signs/constants only; the lemma itself is algebraic.

### Exact divisor/CRT expansion and sign obstruction
Using the exact identity
\[
\Lambda(n)=-\sum_{d\mid n}\mu(d)\log d,
\]
one obtains
\[
R_\Lambda(N)=\sum_{d,e\le N-1}\mu(d)\mu(e)\log d\log e\;C_N(d,e),
\]
where
\[
C_N(d,e)=\#\{1\le n<N:d\mid n,\ e\mid N-n\}.
\]
By the Chinese remainder theorem, \(C_N(d,e)=0\) unless \((d,e)\mid N\); when solvable it counts one residue class modulo \([d,e]\), hence equals \(N/[d,e]+O(1)\) with an explicitly computable endpoint correction. This is a deterministic conversion of the Goldbach convolution to congruence counts, but the coefficients \(\mu(d)\mu(e)\) have both signs. Taking absolute values destroys the main cancellation, while termwise positivity is unavailable. Decision: this identity is structurally informative but not presently a lower-bound proof route without a new cancellation theorem.

## 2026-08-28 — modular refinements, local-shape counterexamples, and literature comparison

### Partitioned/refined Fréchet lower bound (proved_lemma)
The sharp set-intersection bound can be refined by any reflection-compatible partition. Let
\(U=\bigsqcup_j C_j\) and let reflection \(R_N:x\mapsto N-x\) permute the cells, \(R_N(C_j)=C_{\sigma(j)}\). Put \(a_j=|A\cap C_j|\) and \(M_j=|C_j|=|C_{\sigma(j)}|\). Inside \(C_j\), the sets \(A\cap C_j\) and \(R_N(A\cap C_{\sigma(j)})\) have sizes \(a_j\) and \(a_{\sigma(j)}\), so
\[
\boxed{r_A(N)\ge\sum_j\max\{0,a_j+a_{\sigma(j)}-M_j\}.}
\]
This is the strongest cellwise inclusion-exclusion lower bound obtainable from only the cell occupancies.

For a fixed even modulus \(q\), partition the odd universe by residue classes modulo \(q\). Prime-number-theorem-in-arithmetic-progressions heuristics/theorems give, in reduced classes, prime occupancy of order \(N/(\varphi(q)\log N)\) while each cell has order \(N/q\). Thus for fixed \(q\), paired prime occupancies are eventually far below cell capacity and every positive-part term becomes zero. Decision: knowing prime counts in finitely many fixed congruence classes still does not force a target sum by deterministic intersection alone. To make cells dense enough one needs moduli growing so aggressively that the argument turns into a genuinely difficult sieve/uniformity problem; this is another manifestation of the parity/local-density obstruction rather than a bypass.

### Explicit positivity/local-smoothing failures
1. **Fourier positivity mismatch.** For \(A=\{1,2,6,7\}\), \(r_A(10)=0\). The difference-autocorrelation object 
   \(|S_A(\alpha)|^2\) has nonnegative/positive-semidefinite Toeplitz structure and total energy, but the sum representation is the coefficient of \(S_A(\alpha)^2\), not 
   \(|S_A(\alpha)|^2\). Replacing one by the other silently changes a sum problem into a difference problem.
2. **Neither log-concavity nor log-convexity holds even for actual Goldbach counts.** Exact ordered counts give at \(N=6\):
   \(r(4),r(6),r(8)=(1,1,2)\), so \(r(6)^2=1<2=r(4)r(8)\): log-concavity fails. At \(N=8\): 
   \((r(6),r(8),r(10))=(1,2,3)\), so \(r(8)^2=4>3=r(6)r(10)\): log-convexity fails. Therefore there is no generic interpolation inequality from neighboring even targets based on convolution positivity.

### Generic L2 exceptional-set lemma (proved_lemma)
Suppose on a finite target set \(I\), an approximation \(M_N\ge m_0>0\) is available and
\[
\sum_{N\in I}|r(N)-M_N|^2\le V.
\]
Every zero of \(r(N)\) contributes at least \(m_0^2\) to the left-hand side, hence
\[
\boxed{\#\{N\in I:r(N)=0\}\le V/m_0^2.}
\]
To prove **zero exceptions** from such an \(L^2\) estimate alone, one needs \(V<m_0^2\). If the expected weighted Goldbach main term is \(m_0\asymp X\), an \(L^2\) error of size \(X^{2+\delta}\) can at best permit \(X^\delta\) exceptional targets. This is the exact averaging barrier behind many successful exceptional-set theorems.

### Current primary literature checked
1. **Gautami Bhowmik and Lasse Grimmelt, “The exceptional set of the Goldbach problem,” arXiv:2607.27282v2 [math.NT], revised 13 Aug 2026; arXiv DOI 10.48550/arXiv.2607.27282; https://arxiv.org/abs/2607.27282.**
   - Their weighted binary function is \(r_2(N)=\sum_{n_1+n_2=N}\Lambda(n_1)\Lambda(n_2)\) (Section 2, equation around (2.1)); this matches the \(R_\Lambda\) bridge used above.
   - **Lemma 7.3**, equation (7.8), proves a second-moment approximation for a smoothed Goldbach convolution:
     \[
     \sum_{N\le X}\left|r_\phi(N)-\int S_\phi(\alpha)^2\widehat b_R(\alpha)e(-N\alpha)d\alpha\right|^2
     \ll (R^{-1}+X^{-2/5}+\eta^4)X^3(\log X)^5.
     \]
     With their optimization this includes an \(X^{13/5}\) term. Since one missing representation against a positive main term of order \(X\) costs order \(X^2\) in squared error, an \(X^{13/5}\) budget naturally still permits order \(X^{3/5}\) exceptional values. This is consistent with the exceptional-set scale appearing later (e.g. Proposition 8.1). It is not remotely a zero-exception \(L^2\) bound.
   - **Proposition 6.4** records Pintz’s result that for sufficiently large \(X\), with an ineffective constant, 
     \(|\mathcal E(X)|<X^{0.72}\). The paper emphasizes that this comes from an explicit major-arc formula plus minor-arc exceptional-set control, not a pointwise lower bound for every even \(N\).
   - **Theorem 8.2** is a new result connecting a sparse two-sided Hardy-Littlewood-type estimate to the nonexistence of a Siegel zero; it does not provide Goldbach for all even integers.

2. **Daniel A. Goldston and Ade Irma Suriajaya, “On an Average Goldbach Representation Formula of Fujii,” Nagoya Math. J. 250 (2023), 511–532; DOI 10.1017/nmj.2022.44; arXiv:2110.14250v2; https://arxiv.org/abs/2110.14250.**
   - They define 
     \(\psi_2(n)=\sum_{m+m'=n}\Lambda(m)\Lambda(m')\) in equation (1).
   - **Theorem 1**, equations (11)–(13), gives an exact cumulative/average formula for 
     \(\sum_{n\le N}\psi_2(n)\) with an explicitly represented error \(E(N)\).
   - **Theorem 2**, equations (18)–(19), bounds this average error through \(L^2\)-type prime-distribution quantities \(H(x)\) and \(J(x,h)\), again illustrating how convolution averages are controlled by prime variances.
   - **Theorem 7**, equations (36)–(37), separates odd/even targets and shows that filtering the support introduces a \(-2N\log N\) lower-order main term. This is a warning that apparently small support changes (here powers of 2 / odd-target contributions) matter at the precision needed for pointwise questions.

3. **János Pintz, “A new explicit formula in the additive theory of primes with applications I. The explicit formula for the Goldbach problem and the Generalized Twin Prime Problem,” Acta Arithmetica 210 (2023), 53–94; DOI 10.4064/aa220728-31-3; arXiv:1804.05561.**
   The 2026 Bhowmik–Grimmelt paper identifies Pintz’s original **Theorem 1 / Theorem A** as the major-arc explicit-formula input behind their Theorem 6.3.

4. **János Pintz, “A new explicit formula in the additive theory of primes with applications II. The exceptional set in Goldbach’s problem,” arXiv:1804.09084 (2018), https://arxiv.org/abs/1804.09084.**
   The abstract states \(E(X)<X^{0.72}\) for sufficiently large \(X\), and the 2026 survey identifies this together with Part I as the explicit 
   \(\delta=0.28\) exceptional-set result.

Literature decision: the most directly relevant modern work confirms the structural diagnosis reached independently above. \(L^2\), circle-method, and explicit-formula machinery can make the exceptional set very sparse, but the available error scale is still polynomially too large to certify that *no single* even target is exceptional. No literature theorem found supplies the uniform pointwise lower bound \(R_\Lambda(N)>2\log N\,E_{\rm pp}(N)\) for every sufficiently large even \(N\).

## 2026-08-28 — final file audit and pre-completion checkpoint

- Verified `TRACE.md` exists (19215 bytes before this entry) and `RESULT.md` exists (14707 bytes).
- SHA-256 of the actual saved `RESULT.md`: `e718ded624b5cf44643f7ea7bbdc2ebb336aef184fea036906f478c77c5ec22b`.
- A verification script successfully computed the hash and checked that RESULT contains the `open` status and stress-test section, but then its optional attempt to print the Unicode tail failed with `UnicodeEncodeError` because the local subprocess stdout codec was GBK and the file contains a non-GBK character. This did not alter either research file and did not invalidate the already computed digest. The failure is recorded here as required.
- Unresolved blocker: no unconditional uniform pointwise theorem was found proving `R_Lambda(N) > 2 log(N) E_pp(N)` for every sufficiently large even N. Existing average/second-moment/exceptional-set results do not reach the zero-exception threshold.
- No local Lean command was run. No shared file was edited and nothing was pushed.
- LSM session remains active in Goal mode; all mathematical/literature/result steps are complete, with only LWS child completion and session/Goal closure remaining.

## 2026-08-28 — LWS completion

- Ran `lws child-complete` only after both required files were saved and RESULT.md was hashed.
- LWS returned `durable_task_status: completed`, `legacy_task_state: COMPLETED`, generation 1, protocol revision 4.
- Completion ref: `sha256:e718ded624b5cf44643f7ea7bbdc2ebb336aef184fea036906f478c77c5ec22b`.
- RESULT.md was not modified after hashing, so the completion ref remains valid.
