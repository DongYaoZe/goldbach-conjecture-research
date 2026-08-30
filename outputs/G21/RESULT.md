# G21 Result — deterministic lower bounds for Goldbach representation counts

## Status summary

- **Goldbach conjecture:** `open`. Nothing in this child proves the binary Goldbach conjecture.
- **Best new internal output:** several `proved_lemma` deterministic identities/inequalities, especially a sharp first/second-moment full-support criterion and an explicit bridge from the weighted von Mangoldt convolution to genuine prime-prime Goldbach representations.
- **Candidate breakthrough:** none. The remaining uniform pointwise step is exactly where current analytic methods still lose exceptional values.

Throughout, for a finite set \(A\subset\mathbb Z\),
\[
r_A(s)=\#\{(a,b)\in A^2:a+b=s\}=(1_A*1_A)(s).
\]
For an even integer \(N>4\), let \(P_N\) be the odd primes \(<N\). Then the ordered Goldbach count is
\[
r_G(N)=r_{P_N}(N)=\#\{(p,q):p+q=N,\ p,q\text{ prime}\}.
\]

## 1. Global convolution and energy identities

### `proved_lemma` — first moment, additive energy, Fourier coefficient

For every finite \(A\),
\[
\sum_s r_A(s)=|A|^2,
\qquad
\sum_s r_A(s)^2=E_+(A),
\]
where
\[
E_+(A)=\#\{(a,b,c,d)\in A^4:a+b=c+d\}.
\]
If \(S_A(\alpha)=\sum_{a\in A}e^{2\pi i a\alpha}\), then
\[
r_A(s)=\int_0^1 S_A(\alpha)^2e^{-2\pi i s\alpha}\,d\alpha,
\qquad
E_+(A)=\int_0^1|S_A(\alpha)|^4\,d\alpha.
\]
Cauchy-Schwarz gives
\[
|A+A|\ge \frac{|A|^4}{E_+(A)}.
\]
This is a support/average statement, not a lower bound at a prescribed target.

### `refuted` — positive global energy does not imply a positive fixed coefficient

Take
\[
A=\{1,2,6,7\},\qquad N=10.
\]
Then exact enumeration gives
\[
r_A(10)=0,\quad |A|=4,\quad |A+A|=9,\quad E_+(A)=36.
\]
Thus, for example, the tempting pointwise inequality
\[
r_A(N)\ge |A|^2/|A+A|
\]
is false: it would give \(0\ge16/9\).

This also isolates the Fourier-positivity trap. The difference correlation is encoded by 
\(|S_A|^2\), but fixed-sum representations are coefficients of \(S_A^2\). Replacing \(S_A^2\) by 
\(|S_A|^2\) silently turns a sum problem into a difference problem.

## 2. Exact target-sensitive reflection identities

Let \(U\) be a finite set invariant under \(R_Nx=N-x\), with \(A\subset U\).

### `proved_lemma` — sharp reflection/intersection bound

\[
\boxed{r_A(N)=|A\cap R_NA|\ge 2|A|-|U|.}
\]
This is sharp from cardinality data alone.

For Goldbach, take \(U\) to be the \(N/2\) odd integers in \([1,N-1]\). Then
\[
\boxed{r_G(N)\ge 2(\pi(N-1)-1)-\frac N2.}
\]
It is rigorous but asymptotically useless because prime density among odd integers tends to zero. A modest exact sieve found the last positive value through \(10^6\) at \(N=114\); the eventual failure is already implied by standard upper bounds for 
\(\pi(x)\).

### `proved_lemma` — reflection-mismatch identity

Because indicators are \(0/1\)-valued,
\[
\boxed{r_A(N)=|A|-\frac12\|1_A-1_{R_NA}\|_2^2.}
\]
Equivalently, decomposing \(1_A=s+a\) into the \(+1\) and \(-1\) eigenspaces of the reflection operator,
\[
r_A(N)=\|s\|_2^2-\|a\|_2^2.
\]
Thus the fixed-sum form is not positive semidefinite; it contains a negative antisymmetric contribution. Cauchy-Schwarz naturally gives an upper bound, not the needed lower bound.

### `proved_lemma` — complement identity

For \(C=U\setminus A\),
\[
\boxed{r_A(N)=2|A|-|U|+r_C(N).}
\]
For primes this rewrites Goldbach in terms of composite-composite reflected pairs, but does not simplify the final one-unit overlap problem: a sufficiently sharp lower bound on the complement overlap is equivalent to recovering the missing prime-prime intersection.

## 3. Sharp first/second-moment route from averages to zero exceptions

### `proved_lemma` — pointwise lower bound from \(S,Q,m\)

Let \(x_1,\dots,x_m\ge0\),
\[
S=\sum_i x_i,\qquad Q=\sum_i x_i^2.
\]
For every \(j\), Cauchy-Schwarz on the other \(m-1\) entries gives
\[
(S-x_j)^2\le(m-1)(Q-x_j^2),
\]
hence
\[
\boxed{x_j\ge
\frac{S-\sqrt{(m-1)(mQ-S^2)}}{m}.}
\]
Consequently,
\[
\boxed{\frac{S^2}{Q}>m-1\quad\Longrightarrow\quad x_j>0\text{ for every }j.}
\]
The criterion is sharp using only \(S,Q,m\): one zero and \(m-1\) equal positive values gives \(S^2/Q=m-1\).

Applied to Goldbach counts on a block of \(m\) even targets, this gives a completely deterministic route from first and second moments to *no exceptions*. But it requires relative variance of order \(<1/m\), much stronger than an ordinary mean-square estimate.

### `proved_lemma` — Hölder support criterion

For \(q>1\), with \(Q_q=\sum_i x_i^q\) and support size \(k\),
\[
\boxed{k\ge
\frac{S^{q/(q-1)}}{Q_q^{1/(q-1)}}.}
\]
Again this controls the number of represented targets, not a distinguished one; full support requires the right side to exceed \(m-1\).

### `finite_verified` — moment criterion is far from closing on raw Goldbach data

For exact ordered Goldbach counts on dyadic intervals \([X/2,X]\):

| \(X\) | \(m\) | \(S^2/Q\) as fraction of \(m\) |
|---:|---:|---:|
| 200 | 51 | 0.889 |
| 1,000 | 251 | 0.860 |
| 5,000 | 1,251 | 0.853 |
| 10,000 | 2,501 | 0.851 |

Dividing by the standard \(N\)-dependent singular-series factor improves the ratio to about \(0.970\)–\(0.976\), but full support would require \(1-1/m\), e.g. \(0.999867\) for the \(X=30000\) test. Thus structured local factors explain much variance, but even normalized second moments remain far from the zero-exception threshold.

## 4. A deterministic bridge from λ-convolution to genuine Goldbach

Define the weighted von Mangoldt convolution
\[
R_\Lambda(N)=\sum_{n=1}^{N-1}\Lambda(n)\Lambda(N-n)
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

### `proved_lemma` — prime-power contamination inequality

Every term of \(R_\Lambda-G_\theta\) has at least one proper prime power as a component. Therefore
\[
0\le R_\Lambda(N)-G_\theta(N)
\le 2(\log N)E_{\rm pp}(N).
\]
Also
\[
G_\theta(N)\le(\log N)^2r_G(N).
\]
Hence
\[
\boxed{
r_G(N)\ge
\frac{R_\Lambda(N)-2(\log N)E_{\rm pp}(N)}{(\log N)^2}.
}
\]
In particular,
\[
\boxed{
R_\Lambda(N)>2(\log N)E_{\rm pp}(N)
\Longrightarrow r_G(N)>0.
}
\]

This is the cleanest deterministic reduction found in G21. It says that one does **not** need the full Hardy-Littlewood asymptotic \(R_\Lambda(N)\asymp N\) pointwise. It would already suffice to prove a much weaker uniform pointwise lower bound that beats the proper-prime-power contamination.

Using only the trivial bound 
\(\theta(x)\le x\log x\), if \(L=\lfloor\log_2(N-1)\rfloor\), then
\[
E_{\rm pp}(N)
\le \frac12\sqrt N\log N
+N^{1/3}\log N\sum_{k=3}^{L}\frac1k,
\]
so it is enough to beat a threshold of size roughly
\[
\sqrt N(\log N)^2+O\!\left(N^{1/3}(\log N)^2\log\log N\right).
\]

### `open` — decisive missing theorem

No uniform unconditional theorem was found that proves
\[
R_\Lambda(N)>2(\log N)E_{\rm pp}(N)
\]
for every sufficiently large even \(N\). Existing analytic methods prove a main term of size 
\(\asymp N\) for almost all targets or outside sparse exceptional sets, but not at every target.

## 5. Divisor/CRT expansion: exact but signed

### `proved_lemma`

Using
\[
\Lambda(n)=-\sum_{d\mid n}\mu(d)\log d,
\]
one gets the exact finite identity
\[
R_\Lambda(N)=
\sum_{d,e\le N-1}\mu(d)\mu(e)\log d\log e\;C_N(d,e),
\]
where
\[
C_N(d,e)=\#\{1\le n<N:d\mid n,\ e\mid N-n\}.
\]
By CRT, \(C_N(d,e)=0\) unless \((d,e)\mid N\); when solvable it counts one residue class modulo \([d,e]\), so it equals \(N/[d,e]+O(1)\) with an explicit endpoint correction.

### `open`

The Möbius coefficients have both signs. Taking absolute values destroys the cancellation that produces the main term, while termwise positivity is unavailable. A new uniform cancellation theorem would be needed to turn this exact identity into a pointwise lower bound.

## 6. Modular occupancy refinement

### `proved_lemma`

If a reflection-compatible partition \(U=\bigsqcup_j C_j\) satisfies 
\(R_N(C_j)=C_{\sigma(j)}\), put
\(a_j=|A\cap C_j|\) and \(M_j=|C_j|\). Then
\[
\boxed{
r_A(N)\ge
\sum_j\max\{0,a_j+a_{\sigma(j)}-M_j\}.
}
\]
This is the best cellwise Fréchet/inclusion-exclusion lower bound obtainable from the occupancies alone.

### `literature` / `open`

For any fixed modulus, the prime number theorem in arithmetic progressions makes prime occupancy in each reduced residue class asymptotically sparse relative to the class size, so the positive parts above eventually vanish. Making the modulus grow enough to change this enters the difficult uniform sieve regime rather than supplying a free deterministic improvement.

## 7. Explicitly refuted local-shape inequalities

### `refuted` — log-concavity

Exact ordered Goldbach counts satisfy
\[
(r_G(4),r_G(6),r_G(8))=(1,1,2),
\]
so
\[
r_G(6)^2=1<2=r_G(4)r_G(8).
\]

### `refuted` — log-convexity

Also
\[
(r_G(6),r_G(8),r_G(10))=(1,2,3),
\]
so
\[
r_G(8)^2=4>3=r_G(6)r_G(10).
\]
Thus convolution positivity gives neither local log-concavity nor log-convexity from which a missing target could be interpolated from its neighbors.

## 8. Literature checked

### `literature`

1. **Gautami Bhowmik and Lasse Grimmelt**, *The exceptional set of the Goldbach problem*, arXiv:2607.27282v2 [math.NT], revised **13 Aug 2026**, arXiv DOI **10.48550/arXiv.2607.27282**.  
   URL: https://arxiv.org/abs/2607.27282
   - Weighted Goldbach convolution \(r_2(N)=\sum\Lambda(n_1)\Lambda(n_2)\).
   - **Lemma 7.3**, eq. (7.8): second-moment approximation for a smoothed Goldbach convolution, with error including an \(X^{13/5}\) term after optimization.
   - **Proposition 6.4**: records Pintz's \( |\mathcal E(X)|<X^{0.72}\) exceptional-set result for sufficiently large \(X\) (ineffective constant).
   - **Theorem 8.2**: a new sparse Hardy-Littlewood/Siegel-zero implication; it is not a proof of Goldbach.

2. **Daniel A. Goldston and Ade Irma Suriajaya**, *On an Average Goldbach Representation Formula of Fujii*, Nagoya Math. J. **250** (2023), 511–532. DOI **10.1017/nmj.2022.44**; arXiv:2110.14250v2.  
   URL: https://arxiv.org/abs/2110.14250
   - **Theorem 1**, eqs. (11)–(13): exact cumulative formula for 
     \(\sum_{n\le N}\psi_2(n)\).
   - **Theorem 2**, eqs. (18)–(19): bounds the average error via \(L^2\) prime-variance quantities.
   - **Theorem 7**, eqs. (36)–(37): separates even/odd target contributions and exhibits a 
     \(-2N\log N\) lower-order term.

3. **János Pintz**, *A new explicit formula in the additive theory of primes with applications I. The explicit formula for the Goldbach problem and the Generalized Twin Prime Problem*, Acta Arithmetica **210** (2023), 53–94. DOI **10.4064/aa220728-31-3**; arXiv:1804.05561. The Bhowmik–Grimmelt paper identifies Pintz's **Theorem 1 / Theorem A** as a major-arc explicit-formula input.

4. **János Pintz**, *A new explicit formula in the additive theory of primes with applications II. The exceptional set in Goldbach's problem*, arXiv:1804.09084 (2018).  
   URL: https://arxiv.org/abs/1804.09084  
   The abstract gives \(E(X)<X^{0.72}\) for sufficiently large \(X\).

## 9. Why current \(L^2\) technology stops at exceptional sets

### `proved_lemma`

If \(M_N\ge m_0>0\) on a finite target set \(I\), and
\[
\sum_{N\in I}|r(N)-M_N|^2\le V,
\]
then every zero contributes at least \(m_0^2\), so
\[
\boxed{
\#\{N\in I:r(N)=0\}\le V/m_0^2.
}
\]
To prove **zero** exceptions from the \(L^2\) estimate alone, one needs 
\(V<m_0^2\).

For weighted Goldbach, the expected main term is order \(X\); therefore a total squared-error budget of order \(X^{13/5}\) naturally still allows order \(X^{3/5}\) exceptional targets. This matches the scale seen in modern exceptional-set arguments. It is a quantitative form of the hidden-averaging obstruction.

## 10. Stress-test checklist

- **Hidden averaging:** explicitly checked. First/second/higher moments only control support or the number of exceptions unless their error is strong enough to rule out a single zero. Current literature is not at that threshold.
- **Parity:** explicitly checked. For even \(N>4\), prime 2 contributes no representation; the odd-prime universe was used. For 
  \(\Lambda*\Lambda\), proper prime powers were isolated rather than silently treated as primes.
- **Uniformity:** unresolved. Existing strong results hold for almost all \(N\), outside sparse exceptional sets, or under hypotheses. G21 found no theorem uniform in every sufficiently large even \(N\) at the contamination threshold.
- **Sign:** explicitly checked. The reflection operator has a negative eigenspace; the Möbius/CRT expansion has signed coefficients; Fourier \(S^2\) is not the positive object 
  \(|S|^2\).
- **Convergence:** the new deterministic identities here are finite sums. Infinite singular-series/zero statements are used only as cited literature, not as unproved internal manipulations.
- **Finite exceptions:** unresolved as a complete proof issue. If a future uniform sufficiently-large-\(N\) lower bound were obtained, a separate finite verification would still be required. G21 performed only modest diagnostic computations, not exhaustive Goldbach verification.

## 11. Final assessment

The search did not prove Goldbach. It did isolate a useful hierarchy of deterministic reductions:

1. Cardinality/Fréchet bounds are sharp but die once prime density is below one half of the relevant universe.
2. Cauchy-Schwarz/Hölder/energy methods give strong support and exceptional-set statements but require near-zero variance to certify every target.
3. Positivity of autocorrelations does not transfer to the fixed-sum coefficient because the relevant form is \(S^2\), not 
   \(|S|^2\), equivalently a reflection operator with both signs.
4. The most promising clean target is the `proved_lemma`
   \[
   R_\Lambda(N)>2(\log N)E_{\rm pp}(N)\implies N\text{ is Goldbach}.
   \]
   Its threshold is only about 
   \(\sqrt N\,\mathrm{polylog}(N)\), far below the conjectural \(\asymp N\) main term.
5. The unresolved blocker is therefore sharply stated: obtain a **uniform pointwise lower bound** for the weighted binary von Mangoldt convolution that beats the proper-prime-power contamination for every sufficiently large even target, without losing an exceptional set.

That blocker remains `open` and is consistent with the frontier described in the 2026 Bhowmik–Grimmelt preprint.
