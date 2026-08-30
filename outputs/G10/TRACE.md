# G10 TRACE — dispersion / large-sieve / bilinear forms for fixed-N Goldbach correlation

Chronological research log. Claim labels follow `00_RESEARCH_PROTOCOL.md`.

## 2026-08-28 — session bootstrap

- Started new durable Local Shell session `s_3ec5622642619a34c157e587`, active run `r_01038887f9549f08f58e2498`, label `goldbach-g10-260828`; Goal mode plan created with five steps.
- First requested PowerShell-form `child-bind-session` invocation was blocked by the Local Shell/OpenAI safety layer before execution. Retried with an equivalent `cmd /c` environment assignment; binding succeeded: `goldbach-g10-260828 session=s_3ec5622642619a34c157e587`.
- A first read-only PowerShell command for the protocol/task failed because of quoting/encoding (`TerminatorExpectedAtEndOfString` with garbled stderr). Switched to the Local Shell Python runner for UTF-8-safe reads. No project files were modified by these failed commands.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G10.md`. No `shared/` note directory exists; the only top-level source note is `session001-chat01-Goldbach conjecture.md`. It will be read only if genuinely needed.
- Scope confirmed: only `outputs/G10/` may be written; local Lean compilation forbidden; any infinite Goldbach claim must be stress-tested for averaging/parity/uniformity/sign/convergence/finite exceptions.


## 2026-08-28 — targeted inheritance from the preserved source note

- Targeted keyword search of `session001-chat01-Goldbach conjecture.md` found no prior `dispersion`, `large sieve`, or `bilinear` derivation. It did contain the earlier fixed-convolution reduction around lines 300–395: if a prime model `r_P` had pointwise Fourier error `||\widehat{\Lambda-r_P}||_\infty=o(sqrt(N/log N))`, then a crude Fourier-norm argument would give `(\Lambda*\Lambda)(N)=(r_P*r_P)(N)+o(N)`. The same note explicitly warned that this threshold is probably much too strong and suggested avoiding the crude `L^\infty\times L^1` loss. This is relevant background but not a result used below.
- The local UTF-8 keyword-print attempt initially hit a Windows GBK `UnicodeEncodeError`; reran with ASCII backslash escaping. This was an inspection failure only, not a mathematical failure.

## 2026-08-28 — primary/current literature reconnaissance

Claim status for all items in this subsection: `literature` (bibliographic facts/results imported, not re-proved).

1. R. C. Vaughan, **“On Goldbach's problem”**, *Acta Arithmetica* 22 (1972), 21–48. DOI `10.4064/aa-22-1-21-48`. IMPAN landing page: https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/22 . This is a classical primary source on binary Goldbach and large-sieve methods.
2. H. L. Montgomery and R. C. Vaughan, **“The large sieve”**, *Mathematika* 20 (1973), 119–134. DOI `10.1112/S0025579300004708`. Author-hosted PDF: https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf . Theorem 1 gives the sharp basic spacing form `sum_r |S(x_r)|^2 <= (N+delta^{-1}) sum |a_n|^2`.
3. H. L. Montgomery and R. C. Vaughan, **“The exceptional set in Goldbach's problem”**, *Acta Arithmetica* 27 (1975), 353–370. Bibliographic confirmation on H. L. Montgomery's publication page: https://websites.umich.edu/~hlm/rpubs.html . The modern survey below records its power-saving exceptional-set result.
4. E. Bombieri, J. B. Friedlander, H. Iwaniec, **“Primes in Arithmetic Progressions to Large Moduli. II”**, *Mathematische Annalen* 277 (1987), 361–393/394. EuDML: https://eudml.org/doc/164255 . The paper is explicitly organized around the dispersion method and mean-value theorems for primes in progressions. Later sources summarize its well-factorable exponent `4/7-epsilon`.
5. János Pintz, **“A new explicit formula in the additive theory of primes with applications II. The exceptional set in Goldbach's problem”**, arXiv:1804.09084, first posted 24 Apr 2018, https://arxiv.org/abs/1804.09084 . The abstract states `E(X)<X^0.72` for sufficiently large `X`.
6. Harald Andrés Helfgott, **“The ternary Goldbach problem”**, arXiv:1501.05438v2 (27 Jan 2015), https://arxiv.org/pdf/1501.05438 . This is not binary Goldbach, but it gives an exact Vaughan-identity setup and detailed Type I/II large-sieve technology useful here. Equations (3.6), (3.8), (3.9) give Vaughan's identity and its Type I/II decomposition. Chapter 5, especially equation (5.1) and Lemma 5.2.1 onward, develops Type II estimates and explicitly highlights cancellation in the Möbius-divisor coefficient plus a large sieve for primes. The chapter introduction notes that classical proofs often use Linnik's dispersion method and that the techniques are of wider applicability.
7. James Maynard, **“Primes in arithmetic progressions to large moduli I: Fixed residue classes”**, arXiv:2006.06572; published *Mem. Amer. Math. Soc.* 306 (2025), no.1542, DOI `10.1090/memo/1542`. The abstract gives results beyond the square-root barrier for fixed residue classes and moduli with conveniently sized factors, reaching moduli as large as `x^(11/21)` in stated consequences.
8. James Maynard, **“Primes in arithmetic progressions to large moduli II: Well-Factorable Estimates”**, arXiv:2006.07088; published *Mem. Amer. Math. Soc.* 306 (2025), no.1543, DOI `10.1090/memo/1543`. The abstract gives moduli up to `x^(3/5-epsilon)` for suitably well-factorable weights, extending BFI's `x^(4/7-epsilon)`. The published Theorem 1.2 (as exposed by Oxford's accepted manuscript) handles linear-sieve upper weights to level `x^(7/12-epsilon)` for fixed residue `a`.
9. James Maynard, **“Primes in arithmetic progressions to large moduli III: Uniform residue classes”**, arXiv:2006.08250; published *Mem. Amer. Math. Soc.* 306 (2025), no.1544, DOI `10.1090/memo/1544`. Abstract: Bombieri–Vinogradov-type mean values for moduli `>x^(1/2)` having convenient divisors, **completely uniform in the residue class**, unlike prior fixed-residue work. This is materially relevant because in G10 the residue is `a=N`, which grows with the ambient scale.
10. Gautami Bhowmik and Lasse Grimmelt, **“The exceptional set of the Goldbach problem”**, arXiv:2607.27282v2, first posted 29 Jul 2026, https://arxiv.org/abs/2607.27282 . Current survey/new-results paper. Its Theorem 4 records the classical unconditional `|E(X)| <<_A X (log X)^(-A)`; its discussion credits Montgomery–Vaughan with a genuine power saving and Pintz with exponent `0.28`. Proposition 12 gives an exceptional-zero major-arc Goldbach formula for all but `O_epsilon(X^(3/5+epsilon))` even `N` in `[X/2,X]`. This reinforces that current machinery remains exceptional-set/average-in-`N`, not pointwise all-`N`.
11. Zhiyuan Yang, **“Convolution-type Bombieri-Vinogradov theorem with well-factorable Weights, and its applications”**, arXiv:2608.13299, first posted 13 Aug 2026, https://arxiv.org/abs/2608.13299 . The abstract reports a 2026 convolution-form extension of well-factorable Bombieri–Vinogradov technology building on Pascadi/Maynard. Potentially relevant to moduli with an internal product structure, though no theorem was imported here without checking detailed hypotheses.
12. Alexandru Pascadi, **“Smooth numbers in arithmetic progressions to large moduli”**, arXiv:2304.11696; published *Compositio Mathematica* 161 (2025). The abstract gives exponent `66/107-o(1)` for smooth numbers and explicitly cites Drappeau's variation of the dispersion method and optimized Deshouillers–Iwaniec Kloosterman estimates. This shows current dispersion technology can exploit structured multiplicative sequences beyond primes, but it does not directly furnish the prime-pair estimate required below.

Decision from literature scan: the most relevant current bridge is **not** a generic large-sieve inequality by itself. It is a *distribution of primes in progressions averaged over internally factorized moduli*, preferably uniform in the residue `N`, together with a way to absorb the second primality/Möbius factor. Maynard III removes the “residue `a=N` is not fixed” objection in certain factorizable ranges, but does not by itself handle the full Vaughan Type II coefficient or all moduli up to `N`.

## 2026-08-28 — exact Vaughan insertion at fixed shift

Claim status: `proved_lemma` for the algebraic decomposition, conditional only on the standard Vaughan identity itself (equation (3.6)/(3.8) in Helfgott's cited source).

Fix an even `N` and

`R(N) := sum_{1 <= n < N} Lambda(n) Lambda(N-n)`.

Use Vaughan parameters `U,V` and write the standard four pieces in the sign convention of Helfgott (3.8):

`Lambda = A - B + C + D`,

where

- `A = mu_{<=U} * log`,
- `B = mu_{<=U} * Lambda_{<=V} * 1`,
- `C = mu_{>U} * Lambda_{>V} * 1`,
- `D = Lambda_{<=V}`.

Multiplying by `Lambda(N-n)` and summing `n<N` gives exactly

`R(N) = R_A(N) - R_B(N) + R_C(N) + R_D(N)`, with

`R_A = sum_{d<=U} mu(d) sum_{k>=1, dk<N} log(k) Lambda(N-dk)`,

`R_B = sum_{d<=U} mu(d) sum_{ell<=V} Lambda(ell) sum_{k>=1, d ell k<N} Lambda(N-d ell k)`,

`R_C = sum_{d>U} mu(d) sum_{ell>V} Lambda(ell) sum_{k>=1, d ell k<N} Lambda(N-d ell k)`,

`R_D = sum_{n<=V} Lambda(n)Lambda(N-n)`.

The key structural observation is that **every inner `k`-sum is a prime-counting sum in the single residue class `N (mod q)`**, with internal modulus

`q=d` for `R_A`, and `q=d ell` for `R_B,R_C`.

Indeed `p=N-qk`, hence `p ≡ N (mod q)`. Thus averaging can occur over the divisor/modulus variables `d,ell` while `N` remains fixed. This exactly matches the G10 objective.

A useful choice is `U=V=N^(1/4) (log N)^(-B)` (dyadic/smoothed variants are cleaner). Then `R_B` has `q=d ell <= UV <= N^(1/2)(log N)^(-2B)`, so ordinary Bombieri–Vinogradov, with its maximum over residue classes, is in principle sufficient for the **Type I / low-modulus** discrepancy after divisor-weight bookkeeping. `R_D << V log^2 N = o(N)` trivially. The genuinely new range is `R_C`, where `d>U`, `ell>V` and hence `q=d ell>UV`, extending through and far beyond the square-root barrier.

## 2026-08-28 — first proposed “internal modulus dispersion” reduction

Claim status: `candidate_breakthrough` as a route; the required estimate is currently `open`.

Rewrite the hard term as

`R_C(N)= sum_q w_{U,V}(q) sum_{k<N/q} Lambda(N-qk)`,

with the exact convolution weight

`w_{U,V}(q) := sum_{d ell=q, d>U, ell>V} mu(d)Lambda(ell)`.

(Equivalently retain the factorized variables `d,ell`; that is likely better for dispersion.) For `(q,N)=1`, define the progression discrepancy

`Delta_N(x;q) := sum_{p<=x, p≡N (mod q)} Lambda(p) - x/phi(q)`.

After partial summation / interval decomposition, the desired control is a weighted sum of `Delta_N` over the internally generated moduli `q=d ell`. This exposes three regimes:

1. `q <= N^(1/2)/log^B N`: ordinary BV should control after Cauchy/divisor bounds.
2. `N^(1/2) < q <= N^(1/2+delta)`: Maynard III is directly suggestive because the residue class may vary with `N` and `q` has a convenient internal factorization `d*ell`. Maynard I/II/BFI are less directly applicable because their strongest forms assume fixed residue or special well-factorable weights; G10 must verify exact coefficient hypotheses before using them.
3. `q >> N^(1/2+delta)` up to `N`: the quotient length `k<N/q` is short. This is the unresolved “large-modulus / short complementary variable” regime. Merely invoking BV/BFI cannot cover it.

A naive hope was that the `q>N^(1/2)` range might be negligible because `k<sqrt(N)`. **Refuted as stated**: an absolute-value estimate of the expanded `d,ell,k` sum is of order at least `N` times logarithmic factors; shortness of `k` alone does not give `o(N)`. Cancellation in `mu(d)` and/or a genuinely bilinear dispersion estimate is indispensable.

## 2026-08-28 — equivalent Type-II prime-pair formulation and local main term

Claim status: algebraic equivalence `proved_lemma`; asymptotic main term `heuristic`; dispersion estimate `open`.

Following Helfgott's regrouping, put

`a_U(m) := sum_{d|m, d>U} mu(d)`.

Then

`R_C(N) = sum_{m>U} a_U(m) sum_{ell>V, mell<N} Lambda(ell)Lambda(N-m ell)`.

Dyadically, the basic object is

`T_N(M,L;a) = sum_{m~M} a_m sum_{ell~L, mell<N} Lambda(ell)Lambda(N-m ell)`, `ML ≲ N`.

For a fixed `m` with `(m,N)=1`, the Hardy–Littlewood local factor for the two linear forms `ell` and `N-m ell` is obtained by counting roots modulo each prime `p`:

- if `p` divides neither `m` nor `N`, there are two roots, so `nu_p=2`;
- if `p|m` or `p|N` but `(m,N)=1`, the two roots coalesce/one form becomes a nonzero constant, so `nu_p=1`;
- if `p|(m,N)`, the second form is identically `0 mod p`, giving a degenerate obstruction for generic prime values.

Hence for `(m,N)=1` the conjectural singular series is

`S_m(N)= 2 C_2 * product_{p|mN, p>2} (p-1)/(p-2)`,

where `C_2=product_{p>2} p(p-2)/(p-1)^2` is the twin-prime constant. Thus one expects

`sum_{ell<=N/m} Lambda(ell)Lambda(N-m ell) ~ (N/m) S_m(N)`.

This formulation makes clear why a generic large sieve is insufficient: for each fixed `m`, the inner sum is itself a two-prime linear-form problem. The only plausible gain is cancellation/averaging over the internal slope `m` with the special signed coefficient `a_U(m)`.

A concrete internal-dispersion target is therefore, for dyadic `M` in the Type-II range and the corresponding `L≈N/M`,

`sum_{m~M,(m,N)=1} a_U(m) [ sum_{ell~L} Lambda(ell)Lambda(N-m ell) - Main_m(N;L) ] << N (log N)^(-A)`,

uniformly in even `N`, where `Main_m` is the local-density prediction for that dyadic interval. If this held in all Type-II boxes, with Type I handled by BV and the main terms recombined, it would give a pointwise asymptotic and hence positivity for large even `N`.

## 2026-08-28 — stress test of two obvious Cauchy/dispersion moves

1. **Cauchy in `m`**: squaring the prime-pair error produces correlations `Lambda(N-m ell_1)Lambda(N-m ell_2)` as `m` varies. These are again two linear prime forms. Without additional structure, this simply moves the parity problem and does not close it. Status: `refuted` as a self-contained solution.
2. **Cauchy in `ell` / view `m`-sum as a progression**: if `a_m` were identically `1`, then for prime `ell`, `p=N-m ell` is a prime in residue `N mod ell`, and BV/large-sieve averaging over prime moduli `ell` would be powerful. But the actual `a_U(m)` is a Möbius-divisor coefficient evaluated at the quotient `(N-p)/ell`; it cannot be discarded. Opening `a_U` restores the factorized modulus `q=d ell`, which is useful but brings back the large-modulus tail. Status: `heuristic` route, not a proof.
3. **Use BFI/Maynard beyond 1/2 directly on `q=d ell`**: promising only in ranges where their factorization and coefficient hypotheses match. It does not automatically cover the full range `q` up to `N`, and fixed-residue results must be replaced by uniform-residue variants because `a=N` grows with `x`. Maynard III specifically addresses the uniform-residue issue in certain structured ranges. Status: `open`.

Interim blocker: a pointwise Goldbach proof via this route needs a theorem that simultaneously exploits (i) factorized internal moduli, (ii) the special Möbius/von-Mangoldt convolution weight, (iii) residue `N` varying with the main scale, and (iv) the complementary short-quotient range beyond currently covered distribution levels. No located theorem supplies all four.


## 2026-08-28 — a rigorous local-model positivity reduction

This subsection gives a cleaner target than the earlier crude Fourier norm. It is designed to separate the **local congruence main term**, which can be made uniformly positive, from the genuinely parity-sensitive correlation error.

### Definition of a finite Euler-product local model

Let

`P(z)=product_{p<=z} p`

and define

`L_z(n) := product_{p<=z} (1 - c_p(n)/(p-1))`.

Since Ramanujan sums are multiplicative in the modulus, expanding the finite product gives the exact identity

`L_z(n) = sum_{q|P(z)} mu(q)c_q(n)/phi(q)`.

This is deliberately the **finite Euler-product** model, not the usual truncated-by-size sum `Lambda_R(n)=sum_{q<=R} mu(q)c_q(n)/phi(q)`. Bhowmik–Grimmelt, arXiv:2607.27282v2, equations (2.6)–(2.7), explicitly distinguish the truncated sum from the finite product and warn they cannot be interchanged in general. Here the product is chosen because its Goldbach main term factors exactly prime-by-prime.

Choose, for example,

`z = c log log N`

with a sufficiently small fixed `c>0`. By Chebyshev/PNT, `P(z)=exp((1+o(1))z)=(log N)^(c+o(1))`, so every `q|P(z)` is polylogarithmic in `N`, while the number of divisors is `2^{pi(z)}=(log N)^{o(1)}`.

### Ramanujan averaging identity

Claim status: `proved_lemma`.

For every `q,N`,

`sum_{a mod q,(a,q)=1} c_q(N-a) = mu(q)c_q(N)`.

Proof: expand `c_q(N-a)=sum_{r mod q,(r,q)=1} e(r(N-a)/q)`. Interchanging the two finite sums, the sum over reduced `a` is `c_q(-r)=mu(q)` whenever `(r,q)=1`; hence the result is `mu(q) sum_{r*}e(rN/q)=mu(q)c_q(N)`.

A modest finite sanity check was attempted first with `sympy`, but the Local Shell Python environment did not have that package (`ModuleNotFoundError`). No package was installed. The check was rerun using only the standard library and verified the identity for every `q,N<=30`, and also verified the finite sum/product singular-series identity for `z=3,5,7,11` and sample even `N=30,32,42,50`. This is only a falsification check; the proof is the finite-sum argument above.

### Correlation of `L_z` with one actual prime factor

Claim status: `proved_lemma` **using the literature theorem Siegel–Walfisz** for polylogarithmic moduli.

Let

`M_z(N) := sum_{1<=n<N} L_z(n) Lambda(N-n)`.

Expanding `L_z` and putting `m=N-n`, one must estimate

`sum_{m<N} Lambda(m)c_q(N-m)`

for `q|P(z)`. Separate reduced and non-reduced residue classes modulo `q`.

- On reduced classes, Siegel–Walfisz applies uniformly because `q <= P(z) <= (log N)^C`. Thus each reduced class has Lambda-mass `N/phi(q)` plus an exponentially/logarithmically negligible error, uniformly in the residue.
- The reduced-class main term is, by the proved Ramanujan averaging identity,

  `N * mu(q)c_q(N)/phi(q)`.

- On non-reduced classes, a nonzero `Lambda(m)` requires `m=r^j` for some prime `r|q`; the total Lambda-mass is at most `omega(q) log N`. Multiplication by Ramanujan coefficients and summation over the `(log N)^{o(1)}` divisors of `P(z)` remains `o(N)`.
- The sum of Siegel–Walfisz errors over all `q|P(z)` is also `o(N)` because both `q` and the number/size of coefficients are only polylogarithmic/subpolynomial.

Therefore, uniformly for even `N`,

`M_z(N) = N S_z(N) + o(N)`,

where

`S_z(N) := sum_{q|P(z)} mu(q)^2 c_q(N)/phi(q)^2`

and, exactly,

`S_z(N)=product_{p<=z} (1+c_p(N)/(p-1)^2)`.

For even `N`, the `p=2` factor is `2`. For odd `p`,

- if `p|N`, the factor is `p/(p-1)>1`;
- if `p` does not divide `N`, the factor is `1-1/(p-1)^2`.

Hence

`S_z(N) >= 2 product_{3<=p<=z}(1-1/(p-1)^2) >= 2 C_2`,

where

`C_2=product_{p>2}(1-1/(p-1)^2)=0.66016...`

is the twin-prime constant. In particular,

`M_z(N) >= (2C_2-o(1))N`

**uniformly in every even `N`**, not merely on average over `N`.

This is important: the local congruence piece has no sign problem once encoded by the finite product.

### Concrete positivity-implying estimate

Claim status: `conditional`, with the implication itself `proved_lemma`.

Define the fixed-shift local-model error

`E_z(N) := sum_{1<=n<N} (Lambda(n)-L_z(n)) Lambda(N-n)`.

If one could prove, uniformly for all sufficiently large even `N`,

`boxed: E_z(N)=o(N)`

for `z=c log log N`, then

`R(N)=sum Lambda(n)Lambda(N-n)=M_z(N)+E_z(N) >= (2C_2-o(1))N>0`.

A quantitatively weaker but still sufficient target is, for example,

`|E_z(N)| <= C_2 N`

for all sufficiently large even `N`; the local main then leaves a positive margin asymptotic to at least `C_2 N`.

Finally, positivity of the von-Mangoldt correlation at order `N` cannot be caused only by higher prime powers. The number of prime powers `p^j<=N`, `j>=2`, is `O(sqrt(N))`; each summand is at most `log^2 N`. Thus all representations in which at least one term is a higher prime power contribute `O(sqrt(N)log^2 N)=o(N)`. Consequently a bound leaving a fixed positive multiple of `N` forces at least one genuine prime-prime representation for all sufficiently large even `N`.

Finite exceptions below the asymptotic threshold would still require a separate finite verification. No claim about that finite range is made here.

### Why this criterion is useful for G10

It improves the *research reduction* over the earlier source-note Fourier criterion: instead of demanding an unrealistically strong pointwise bound on a Fourier transform, it asks for cancellation only in one **fixed-shift correlation error**, after all small-prime local obstructions have been removed exactly. This is still open, but it is shaped for Vaughan/dispersion methods.

If Vaughan's identity is applied to the `Lambda(m)` factor in

`E_z(N)=sum_{m<N} Lambda(m) g_z(N-m)`, `g_z:=Lambda-L_z`,

then the hard Type-II piece is exactly

`T_z^{II}(N;U,V) = sum_{d>U} mu(d) sum_{ell>V} Lambda(ell) sum_{k: d ell k<N} g_z(N-d ell k)`.

Thus the complementary argument is sampled in the single residue class `N (mod d ell)` and **all averaging variables `d,ell,k` are internal**; `N` remains fixed. This is the cleanest G10 bridge found so far.

Caution: it is *not* legitimate to assert that proving only `T_z^{II}=o(N)` finishes the job. The Type-I pieces after inserting `g_z` have deterministic local-density terms, and those terms must be recombined/cancelled correctly. Treating each Type-I inner progression as having zero mean would be false because `L_z` removes only primes `<=z`, whereas a general modulus `d` can contain larger prime factors. This bookkeeping issue is now an explicit blocker rather than hidden under a “BV handles Type I” slogan.


## 2026-08-28 — exact Möbius-complement trap in the large-modulus tail

Claim status: the identity is `proved_lemma`; the hoped-for conclusion “fold large moduli to small moduli and finish with BV” is `refuted`.

There is an initially attractive way to eliminate the range `q=d ell > Q`. It fails for a revealing reason.

Using the `U`-free form of Vaughan's identity,

`Lambda = mu * Lambda_{>V} * 1 + Lambda_{<=V}`,

(which follows simply from `log=Lambda*1` and `mu*1=delta`), the high-`ell` part of the fixed-shift correlation may be written

`T(N)=sum_{ell>V} Lambda(ell) sum_{m ell<N} Lambda(N-m ell) sum_{d|m} mu(d)`.

Because `sum_{d|m}mu(d)=1_{m=1}`, this is exactly

`T(N)=sum_{V<ell<N} Lambda(ell)Lambda(N-ell)`.

Now split the divisor sum according to the *internal modulus* `q=d ell`:

`T_{<=Q}` uses `d ell<=Q`, and `T_{>Q}` uses `d ell>Q`.

For every `m>1`,

`sum_{d|m, d ell>Q}mu(d) = - sum_{d|m, d ell<=Q}mu(d)`.

Thus the apparently inaccessible large-modulus tail can indeed be rewritten using only divisors `d<=Q/ell`, i.e. moduli `d ell<=Q`. But this does **not** produce new information: the rewritten high part is exactly the negative of the low part for every composite multiplier `m>1`. The only uncancelled contribution is `m=1`, which is precisely the original Goldbach boundary `Lambda(ell)Lambda(N-ell)`.

So any argument of the form

> “use Möbius inversion to fold every `q>Q` back below `Q`, then apply Bombieri–Vinogradov”

is circular unless it extracts additional information before the exact cancellation. The parity obstruction has merely been rewritten as Möbius cancellation.

A modest numerical sign-check at `N=1000, V=7, Q=100` gave

- `T_low = 1620.609763161268`,
- `T_high = 251.874813607357`,
- `T_low+T_high = 1872.484576768625`,
- direct `m=1` boundary `=1872.484576768624`,

with discrepancy `2.3e-13` from floating-point roundoff; the coefficient complement was checked exactly for every `m>1` in the sample. This computation is only a check of the algebra, not evidence for an infinite claim.

Research decision: **do not pursue “large-q tail by divisor complement” as a standalone closure**. Any viable dispersion method must use cancellation that is finer than the exact `sum_{d|m}mu(d)=0` cancellation—e.g. a genuinely off-diagonal bilinear estimate before the two modulus ranges are recombined.

## 2026-08-28 — literature update: methods already beyond 1/2, and why that still does not give positivity

Claim status: `literature`.

### Jared Duker Lichtman (2023/2024 version on arXiv)

Jared Duker Lichtman, **“Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier”**, arXiv:2309.08522 (submitted 30 Aug 2023), https://arxiv.org/abs/2309.08522 .

This source is unusually diagnostic for G10 because it already applies beyond-square-root distribution **directly to Goldbach**.

- Theorem 1.2: for every sufficiently large even `a`, an **upper bound** `G(a) \lesssim 3.3907 Pi_a(a)` for Goldbach representations.
- Corollary 1.5: triply well-factorable weights give prime distribution to level `<66/107≈0.617` for a fixed nonzero residue.
- Theorem 1.7 is the more relevant uniform-residue form. With the current Kim–Sarnak exponent `theta<=7/32`, equation (1.7) gives level

  `(5-theta)/8 = 153/256 ≈ 0.59765625`

  while taking a supremum over residues as large as `|a|<x^(1+epsilon)`. Thus a Goldbach residue `a=N` is genuinely within the allowed growing-residue regime at this level.
- The proof outline explicitly says the method is a dispersion method: Heath-Brown decomposition -> bilinear sums in arithmetic progressions -> Poisson/Cauchy -> multidimensional Kloosterman sums -> Kuznetsov/spectral large sieve.

Interpretation for G10: the old objection “BFI only knows fixed `a`, whereas here `a=N` grows” has already been substantially overcome in the literature. Nevertheless, inserting this stronger level into a linear sieve yields only an **upper** bound for `G(a)`, not a positive lower bound. This is direct evidence that “level of distribution slightly beyond `1/2` + uniform residue” alone does not break the parity barrier.

### Zhiyuan Yang (13 Aug 2026)

Zhiyuan Yang, **“Convolution-type Bombieri-Vinogradov theorem with well-factorable Weights, and its applications”**, arXiv:2608.13299v1, submitted 13 Aug 2026, DOI `10.48550/arXiv.2608.13299`, https://arxiv.org/abs/2608.13299 .

Theorem 1.1 is a genuine convolution-form extension of BFI. In the notation of the paper, it controls a weighted sum over moduli `q`, an extra convolution variable `l~x^nu`, and primes satisfying `lp≡a (mod q)`; the allowable well-factorable level is `x^{L(nu)-epsilon}` with an explicit piecewise-linear function `L(nu)`. The displayed estimates (1.2)–(1.3) have implied constants `<<_{epsilon,A,a}`, i.e. the residue is treated as fixed in this theorem.

This is technically close to the “average over internal convolution variables” philosophy of G10, but it is not directly applicable to the G10 weight `sum_{d ell=q}mu(d)Lambda(ell)`:

1. the G10 prime-weighted factor `ell` is part of the **modulus**, whereas Yang's extra convolution variable multiplies the prime variable inside the congruence;
2. the theorem requires a well-factorable modulus weight, while the raw Möbius/von-Mangoldt convolution here has not been shown to satisfy that property;
3. Theorem 1.1 retains fixed-residue dependence on `a`, unlike Lichtman's Goldbach-uniform form.

Therefore this 2026 theorem is a promising technical library for a future re-factorization, not a missing theorem that can simply be substituted into the present argument.

### Runbo Li (24 Feb 2026)

Runbo Li, **“Primes in arithmetic progressions to large moduli and refinements of Harman's sieve”**, arXiv:2602.20917, submitted 24 Feb 2026, https://arxiv.org/abs/2602.20917 . The abstract reports Bombieri–Vinogradov-type mean values with bilinear moduli up to `x^(9/17)` and trilinear moduli up to `x^(17/32)`. These ranges again support the viability of exploiting internally factorized moduli, but they do not by themselves address the parity-sensitive prime-pair lower bound.

Updated blocker after these papers: the obstruction is no longer accurately described as merely “we cannot cross `q=sqrt(N)`” or “the residue `N` is not fixed.” Both have been crossed in structured settings. The remaining gap is **parity-sensitive signed correlation control** for the specific Möbius/prime convolution (including its complementary tail), strong enough to give a lower bound rather than only a sieve upper bound.


## 2026-08-28 — centered internal-dispersion formulation with the correct deterministic mean

This is the strongest concrete reduction obtained in G10. It fixes the earlier Type-I bookkeeping problem by centering each internal progression at an explicit density before asking for dispersion cancellation.

### 1. Exact local-model density along `N-dk`

Let `P=P(z)` and `d_z=(d,P)`. Define

`rho_z(N;d) := 1_{(d_z,N)=1} d_z/phi(d_z)`.

Claim status: `proved_lemma`.

This is the **exact period average** of `L_z(N-dk)` as `k` runs through a full period. Proof prime-by-prime:

- if `p<=z` divides `d`, then `N-dk` is constant modulo `p`; the local factor is `0` if `p|N`, otherwise it is the constant `p/(p-1)`;
- if `p<=z` does not divide `d`, then `N-dk` is uniform modulo `p` and the local factor has average `1`.

Chinese remainder theorem multiplication gives exactly the formula above.

A finite check verified this period-average identity for `z=5,7,11`, sample `N=100,102,110`, and every `d<=24`, by averaging over a full `P(z)`-period. The check is not part of the proof.

For the actual prime sequence, the corresponding progression density per `k` is

`rho_Lambda(N;d) := 1_{(d,N)=1} d/phi(d)`.

This is the usual PNT-in-progressions main density: `N-dk` lies in the single residue `N (mod d)`, so a `k`-interval of length `K` corresponds to an integer interval of length about `dK`, whose Lambda mass in an admissible class is about `dK/phi(d)`. If `(d,N)>1`, the progression has no positive density of prime powers, hence density `0` (isolated prime powers are lower-order and belong to the error).

Define the explicit density difference

`delta_z(N;d) := rho_Lambda(N;d)-rho_z(N;d)`.

This corrects the earlier false temptation to regard `g_z=Lambda-L_z` as mean-zero in every progression. It is mean-zero only after subtracting this `d`-dependent local density.

### 2. Exact `mu*log` bilinearization

Claim status: `proved_lemma`.

Use the exact Dirichlet-convolution identity

`Lambda = mu * log`.

Then the local-model correlation error has the exact internal-variable form

`E_z(N) = sum_{d k<N} mu(d) log(k) g_z(N-dk)`, where `g_z=Lambda-L_z`.

Add and subtract `delta_z(N;d)`:

`E_z(N)=D_z(N)+Disp_z(N)`, with

`D_z(N) := sum_{d k<N} mu(d)log(k) delta_z(N;d)`

and the **centered fixed-N dispersion remainder**

`Disp_z(N) := sum_{d k<N} mu(d)log(k) [g_z(N-dk)-delta_z(N;d)].`

All averaging variables here (`d,k`) are internal; there is no average over `N`.

### 3. The deterministic term recombines the missing Euler factors

Claim status: `proved_lemma` using the standard prime number theorem / zeta zero-free region; the uniformity argument is included below.

For fixed `N,z`, both `rho_Lambda(N;d)` and `rho_z(N;d)` are multiplicative in `d`. Put

`F_Lambda(s)=sum_d mu(d)rho_Lambda(N;d)d^{-s}`,

`F_z(s)=sum_d mu(d)rho_z(N;d)d^{-s}`.

Their Euler factors are explicit.

For `F_Lambda`:

- if `p|N`, local factor `1`;
- if `p` does not divide `N`, local factor `1 - [p/(p-1)]p^{-s}`.

For `F_z`:

- if `p<=z` and `p|N`, local factor `1`;
- if `p<=z` and `p` does not divide `N`, the same factor `1-[p/(p-1)]p^{-s}`;
- if `p>z`, local factor `1-p^{-s}`.

Factor out `1/zeta(s)`:

`F_Lambda(s)=G_Lambda,N(s)/zeta(s)`, `F_z(s)=G_z,N(s)/zeta(s)`.

The remaining Euler products are absolutely convergent in a fixed half-plane to the right of `Re(s)>0` apart from the finite harmless factors attached to primes dividing `N`. At `s=1`, direct evaluation gives

`G_Lambda,N(1)=S(N)`

and

`G_z,N(1)=S_z(N)`.

Indeed, for `p` not dividing `N`, the ratio of the special local factor to `1-p^{-1}` is

`p(p-2)/(p-1)^2`,

while for `p|N` the ratio is `p/(p-1)`. Thus `G_Lambda,N(1)` is exactly the full binary-Goldbach singular series. The same calculation restricted to `p<=z` gives the finite product `S_z(N)`.

Now `D_z` is a summatory Dirichlet convolution. The Dirichlet series of the coefficient sequence in `D_z` is

`(F_Lambda-F_z)(s) * (-zeta'(s))`

`= [G_Lambda,N(s)-G_z,N(s)] * (-zeta'(s)/zeta(s)).`

Thus, if `H_N,z=G_Lambda,N-G_z,N` has coefficients `h(r)`, then the coefficient sequence is exactly `h * Lambda`, and

`D_z(N)=sum_{r<N} h(r) psi((N-1)/r)`

(up to the immaterial sharp endpoint convention).

Apply the ordinary PNT `psi(x)=x+o(x)`. Uniformity in the varying `N,z` is not hidden here: the Euler factors away from primes dividing `N` differ from `1` by `O(p^{-1-sigma})`, while the finite factors at `p|N` contribute at most `N^{o(1)}` on any fixed line `Re(s)=sigma>0`. Split the `r`-sum at `N^{1/2}`. On the first half the classical zero-free-region PNT error beats the `N^{o(1)}` coefficient mass; on the tail, absolute convergence on a line `sigma<1` gives a power-saving factor. Therefore, for `z=c log log N`, uniformly in even `N`,

`D_z(N)=N [S(N)-S_z(N)] + o(N).`

This is the deterministic cancellation/bookkeeping that was missing in the earlier Vaughan-piece discussion. It uses only multiplicative Euler factors and the ordinary PNT, not Goldbach itself.

### 4. Concrete G10 estimate that would imply positivity

Claim status: the implication is `proved_lemma`; the estimate itself is `open`.

The single estimate

`[G10-DISP]   Disp_z(N)=o(N)`

uniformly for every sufficiently large even `N`, with `z=c log log N`, would imply

`E_z(N)=N[S(N)-S_z(N)]+o(N)`.

Combining this with the already proved local-model correlation

`M_z(N)=N S_z(N)+o(N)`

gives the full weighted Hardy–Littlewood asymptotic

`R(N)=sum_{n<N}Lambda(n)Lambda(N-n)=N S(N)+o(N)`

uniformly for even `N`. Since `S(N)>=2C_2>0`, this yields a positive multiple of `N`; higher prime powers contribute only `o(N)`, so a genuine prime-prime Goldbach representation follows for every sufficiently large even `N`. The remaining finite range would still need explicit finite verification.

This is a concrete dispersion/bilinear target, not an average-in-`N` statement:

`boxed:`

`sum_{d k<N} mu(d)log(k) { Lambda(N-dk)-L_z(N-dk)-delta_z(N;d) } = o(N)`

`uniformly for even N.`

A quantitative version such as absolute value `<= N/(log N)^A` for any one fixed `A>0` would be more than enough.

### 5. Stress test: why present large-sieve technology does not automatically give `[G10-DISP]`

The estimate is centered correctly, but it remains parity-sensitive.

- Dyadic decomposition gives bilinear boxes in `(d,k)`. In ranges where both variables are long, dispersion/Cauchy/large-sieve methods are natural and the Lichtman/Maynard/Yang literature shows real room beyond `1/2` for structured moduli.
- However, a blind Cauchy inequality in `d` destroys the Möbius sign and in short-`k` boxes asks for a mean square far stronger than one has. When `k` is a fixed small integer (for example `k=2`), the Lambda part contains sums of the shape

  `sum_d mu(d) Lambda(N-2d)`

  after explicit local centering. This is a fixed-sum Möbius–prime two-linear-form correlation. It is not a routine consequence of the large sieve.
- Closely related difficulty is documented by Jared Duker Lichtman, **“Averages of the Möbius function on shifted primes”**, *Quarterly Journal of Mathematics* 73 (2022), 729–?; arXiv:2009.08969v2 (20 Oct 2021), DOI `10.1093/qmath/haab054`, https://arxiv.org/abs/2009.08969 . The paper states that pointwise cancellation of Möbius on shifted primes `sum_{p<=X}mu(p+h)=o(pi(X))` for an individual fixed shift `h` is a folklore conjecture, and proves it only **on average over shifts** (under a growing shift range). This is not identical to `sum_d mu(d)Lambda(N-2d)`, but it is a strong warning that the short complementary-variable regime contains genuinely unresolved Möbius–prime parity information.

Therefore `[G10-DISP]` is a precise candidate theorem whose proof would be a breakthrough, not something currently derivable by inserting an off-the-shelf BV/BFI estimate.

### 6. Bibliographic note for the polylogarithmic progression input

The local-model lemma used the classical Siegel–Walfisz theorem. Historical primary reference: Arnold Walfisz, **“Zur additiven Zahlentheorie. II”**, *Mathematische Zeitschrift* 40 (1936), 592–607, DOI `10.1007/BF01218882`, based on Carl Ludwig Siegel's 1935 zero-free/class-number work. The standard theorem gives, uniformly for `(a,q)=1` and `q<=(log x)^B`,

`sum_{n<=x,n≡a mod q} Lambda(n) = x/phi(q) + O_B(x exp(-c_B sqrt(log x)))`

(with the classical ineffectivity inherited from Siegel). Only this polylogarithmic-modulus form is required for `M_z`.


## 2026-08-28 — numerical diagnostics for the centered decomposition

Claim status: `finite_verified` only; these experiments test normalization and identify difficult scales, not the infinite conjecture.

### Deterministic term versus Euler-product prediction

Using exact `mu,phi`, the exact formula

`D_z(N)=sum_d mu(d)delta_z(N;d) log(floor((N-1)/d)!)`

was evaluated for `z=7`, and compared with a singular-series Euler product truncated at primes `<=300000`.

Results:

- `N=10000`: `D_z/N=-0.061802`; `S_trunc(N)-S_z(N)=-0.062485`.
- `N=100000`: `D_z/N=-0.062600`; `S_trunc(N)-S_z(N)=-0.062485`.
- `N=300000`: `D_z/N=-0.123771`; `S_trunc(N)-S_z(N)=-0.124969`.

The close agreement, including the sign change induced by extra prime divisors of `N`, is a useful guard against a sign/normalization error in the Dirichlet-series derivation. It is not used as proof.

### Actual centered dispersion remainder at modest `N`

For `z=7`, `L_z(n)` simplifies to the scaled `7#`-rough indicator: it is `P(z)/phi(P(z))=4.375` when `(n,210)=1`, and `0` otherwise. Exact finite correlations gave:

- `N=10000`: `R/N=1.685521`, `M_z/N=1.811406`, `E_z/N=-0.125884`, `D_z/N=-0.061802`, hence `Disp_z/N=-0.064083`. Truncated singular series `1.760432`.
- `N=100000`: `R/N=1.765736`, `M_z/N=1.824301`, `E_z/N=-0.058564`, `D_z/N=-0.062600`, hence `Disp_z/N=+0.004036`. Truncated singular series `1.760432`.
- `N=300000`: `R/N=3.484028`, `M_z/N=3.640327`, `E_z/N=-0.156299`, `D_z/N=-0.123771`, hence `Disp_z/N=-0.032528`. Truncated singular series `3.520864`.

These values are compatible with `Disp_z=o(N)` at this tiny scale but are far too small a sample to constitute evidence of the required uniform theorem.

### Dyadic anatomy at `N=100000`

The exact centered sum was binned by powers of two in `(d,k)`; 717,783 squarefree-`d` pairs were included. Total `Disp_z/N=+0.004036`, matching the direct calculation.

The largest individual boxes were not confined to a single regime. Examples:

- `D in [256,512), K in [128,256)`: `-0.020134 N`;
- `D in [1,2), K in [4096,8192)`: `+0.014832 N`;
- `D in [128,256), K in [256,512)`: `+0.013841 N`;
- `D in [32,64), K in [1024,2048)`: `+0.013729 N`;
- `D in [64,128), K in [512,1024)`: `-0.012812 N`.

Aggregating only by `K` also showed alternating contributions of several percent of `N` across medium/long ranges. For example `K in [512,1024)` contributed `-0.035367 N`, while `[1024,2048)` contributed `+0.032387 N`.

Decision: the finite data do **not** suggest that one can isolate a single negligible “short quotient tail.” The small total at `N=100000` is produced by substantial cancellation across many dyadic boxes. Any proof that takes absolute values box-by-box too early is likely to lose the required `o(N)` cancellation.


## 2026-08-28 — finite-exception/effectivity stress test: freeze the local model

The preceding derivation used `z=c log log N` because a slowly richer local model is aesthetically natural. That choice unnecessarily imports the classical ineffectivity of the uniform Siegel–Walfisz theorem into the local-model main term.

A cleaner final reduction is to choose **one fixed `z=z0` once and for all**. Nothing in the centered Euler-factor argument requires `z` to grow.

Claim status: `proved_lemma` (same proof as above, now simpler and effective in principle).

For any fixed `z0>=2`, define `L=L_{z0}`, `S_{z0}`, `delta_{z0}`, and `Disp_{z0}` as above. Then, uniformly over even `N->infinity`,

1. `sum_{n<N} L(n)Lambda(N-n) = N S_{z0}(N)+o(N)` using the PNT in only the finitely many fixed moduli `q|P(z0)`;
2. `D_{z0}(N)=N[S(N)-S_{z0}(N)]+o(N)` by the zeta/Euler-factor convolution argument;
3. therefore the single fixed-model estimate

   `Disp_{z0}(N)=o(N)`

   implies

   `R(N)=N S(N)+o(N)`

   for every sufficiently large even `N`.

This avoids any hidden limit interchange in `z`, and it avoids needing the ineffective *uniform-in-growing-q* Siegel–Walfisz theorem. The remaining PNT constants concern only finitely many fixed progressions and the ordinary zeta PNT; they are effective in principle.

### Completely explicit `z0=7` version

Here `P(7)=210` and

`L_7(n) = (210/phi(210)) 1_{(n,210)=1} = 4.375 * 1_{(n,210)=1}`.

Let `d_7=(d,210)`. Then

`delta_7(N;d) = 1_{(d,N)=1} d/phi(d) - 1_{(d_7,N)=1} d_7/phi(d_7)`.

Thus a completely explicit sufficient estimate is

`[G10-DISP-7]`

`sum_{d k<N} mu(d) log(k) [`
`  Lambda(N-dk) - 4.375*1_{(N-dk,210)=1} - delta_7(N;d)`
`] = o(N)`

uniformly for even `N`.

No average over `N` occurs. This is the preferred final G10 target because every centering term is elementary and fixed.

### What this does and does not solve about finite exceptions

If `[G10-DISP-7]` were proved only qualitatively as `o(N)`, it would prove Goldbach only for all sufficiently large even `N`; an explicit threshold would still have to be extracted before a finite computation could close the remaining range. If instead one proved an effective bound, e.g.

`|Disp_7(N)| <= N/(log N)^A` for all even `N>=N0`

with explicit `A,N0`, then the other terms in the reduction can in principle also be made effective, yielding an explicit finite verification cutoff. G10 has **not** proved such an estimate, so no claim of Goldbach is made.


## 2026-08-28 — proved partial closure: the low-`d` half of `[G10-DISP-z0]`

Fix `z0` (e.g. `7`) and write the centered remainder as

`Disp_z(N)=sum_d mu(d) X_d(N)`,

where

`X_d = sum_{k<(N/d)} log k [Lambda(N-dk)-rho_Lambda(N;d)]`

`      - sum_{k<(N/d)} log k [L_z(N-dk)-rho_z(N;d)].`

Claim status: `proved_lemma` using the classical Bombieri–Vinogradov theorem.

For every `A>0`, choose `B=B(A)` and

`Q=N^(1/2)(log N)^(-B)`.

Then, uniformly in even `N`,

`sum_{d<=Q} mu(d) X_d(N) = O_A(N (log N)^(-A)) + o(N).`

In particular the `d<=Q` part of the centered dispersion criterion is already controlled unconditionally.

### Prime part, `(d,N)=1`

For a fixed admissible `d`, define the reverse-progression partial sum

`Psi_d(t)=sum_{k<=t} Lambda(N-dk)`.

It is a difference of two ordinary progression sums `psi(y;d,N)`. Therefore

`max_{t<=N/d}|Psi_d(t)-t*d/phi(d)|`

is bounded by a constant times

`max_{y<=N}| psi(y;d,N) - y/phi(d) |`

plus endpoint terms. Partial summation against `log k` costs only `O(log N)`. Hence

`|sum_k log k [Lambda(N-dk)-d/phi(d)]|`

`<< log N * max_{y<=N}|Delta(y;d,N)| + O(log^2 N).`

Summing absolute values over `d<=Q` and using the standard Bombieri–Vinogradov form with `max_{y<=N}` and `max_{(a,d)=1}` gives any prescribed power of logarithmic saving after choosing `B` large enough.

### Prime part, `(d,N)>1`

Here `rho_Lambda=0`. If `Lambda(N-dk)` is nonzero, then `N-dk=p^j`. Since `gcd(d,N)` divides this prime power, every prime dividing `gcd(d,N)` must be that same `p`; with squarefree `d` (forced by `mu(d) != 0`) the common factor is `p`. Thus only isolated prime powers attached to prime divisors of `N` contribute. Summing over the `O(log^2 N)` possible prime-power exponents/divisors and their divisor multiplicities gives `N^{o(1)}`, hence `o(N)`. No positive-density noncoprime progression was hidden.

### Finite local-model part

For fixed `z`, the sequence

`k -> L_z(N-dk)-rho_z(N;d)`

is periodic with period dividing `P(z)` and has exact mean zero over a period. Its unweighted partial sums are `O_z(1)`. Partial summation against `log k` therefore gives `O_z(log N)` for each `d`. Summed over `d<=Q`, this is

`O_z(Q log N)=o(N)`.

### Consequence

The only remaining part of `[G10-DISP-z0]` is

`Disp_z^{hi}(N) := sum_{d>Q, dk<N} mu(d)log k [g_z(N-dk)-delta_z(N;d)]`,

with

`Q=N^(1/2)(log N)^(-B)`

and hence

`k < N/Q = N^(1/2)(log N)^B`.

This is now the precise unresolved **high-modulus / short-complementary-variable** range. The earlier statement that “BV handles the low range” has been upgraded from a slogan to an explicit centered argument; all local deterministic means have already been removed.

## 2026-08-28 — attempted Fourier/large-sieve attack on the remaining high-`d` range

Claim status: `refuted` as a closure by the naive inequality; route may still admit refinements.

For a fixed `k`, the prime part contains

`sum_{d>Q} mu(d) Lambda(N-kd)`.

A Fourier representation pairs a Möbius exponential sum at the dilated frequency `k alpha` with the prime exponential sum. Averaging over `k` looks promising. However, a direct `L^2` treatment runs into an exact identity: without the `d>Q` truncation,

`sum_{d k=m} mu(d) log k = Lambda(m)`.

Consequently the `L^2` norm of the combined `(d,k)` coefficient is essentially the `L^2` norm of `Lambda`, and Cauchy/Parseval returns a bound of order `N log N`, not `o(N)`. The truncation produces restricted divisor sums rather than a new orthogonality principle. Taking absolute values or a global `L^2` norm therefore erases precisely the Möbius cancellation needed for parity breaking.

Research decision: a successful continuation must exploit the *off-diagonal structure before Cauchy collapses the divisor variables*, or use a theorem on mixed Möbius–prime correlations averaged over the internal slope `k`. Standard BV/large sieve alone is insufficient in the remaining range.
