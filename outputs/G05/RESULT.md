# G05 RESULT — Chen switching bottleneck

**Overall status: open.** No proof of the strong Goldbach conjecture is claimed here.

## 1. Executive conclusion

The best current Chen-type route is extraordinarily close numerically to the Hardy–Littlewood scale but still stops for a structural reason, not because one numerical constant is slightly too small.

- **[literature]** Chen's theorem proves that every sufficiently large even integer is a prime plus a number with at most two prime factors. In the notation
  \[
  D_{1,2}(N)=\#\{p\le N:p\text{ prime},\ \Omega(N-p)\le2\},
  \]
  modern work of Runbo Li proves, for sufficiently large even `N`,
  \[
  D_{1,2}(N)\ge 1.9728\,C(N)\frac{N}{(\log N)^2}.
  \]
  This is Theorem 1.1 of Li (2026).
- **[literature]** The same paper's Lemma 3.1 begins with an explicit weighted inequality whose left side is **`4 D_{1,2}(N)`**, not the prime-prime count. The rest of the proof estimates the terms in that `P2` certificate. In the difficult terms, Chen's switching principle changes which variable is sieved so that unwanted higher-factor configurations can be upper-bounded; it does not test whether a surviving `P2` has one prime factor or two.
- **[proved_lemma]** A plain lower-bound linear sieve cannot be pushed to primality just by sieving deeper. To certify that `1<a<N` is prime by roughness alone one must remove every prime factor below `sqrt(N)`. But the linear-sieve lower function satisfies `f(s)=0` for `s<=2`, where `s=log Q/log z`. With `z=sqrt(N)`, even the formal extreme `Q=N` gives only `s=2`; the lower main term is still zero. This is the classical parity boundary in a quantitative form.
- **[literature]** Wu gives the sharper conceptual obstruction: the usual linear-sieve upper/lower inequalities are best possible on the parity-model sets `B_ν={n: Ω(n)≡ν (mod 2)}`. Therefore local divisibility densities of the standard sieve type do not distinguish the parity of `Ω(n)`.
- **[conclusion]** The missing input from `prime+P2` to `prime+prime` must be **parity-sensitive**. Merely improving the numerical evaluation of the same positive/upper-lower sieve terms, or merely increasing an arithmetic-progression level of distribution and feeding it into the same parity-blind sieve, does not change the target indicator from `1_{Ω<=2}` to `1_{Ω=1}`.

The weakest useful extra statement is therefore a **localized signed correlation estimate on the Chen certificate**, equivalently a one-sided bound that separates the one-prime and two-prime branches of the weighted/pruned candidate mass. A natural analytic way to prove such a statement would be a Möbius/Liouville-sensitive Type-II or bilinear estimate in exactly the factor windows and switched modulus ranges used by Chen's method. Friedlander–Iwaniec's asymptotic sieve is the standard precedent: an extra bilinear, parity-sensitive axiom breaks the parity problem and permits prime detection.

## 2. Definitions and normalizations

Let `Ω(n)` denote the number of prime factors counted with multiplicity. Write

\[
D_{1,1}(N)=\#\{p\le N:p\text{ prime},\ N-p\text{ prime}\},
\]
\[
D_{1,2}(N)=\#\{p\le N:p\text{ prime},\ \Omega(N-p)\le2\}.
\]

The strong Goldbach conjecture is `D_{1,1}(N)>=1` for every even `N>=4`.

Li uses
\[
C(N)=\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2}
      \prod_{p>2}\left(1-\frac1{(p-1)^2}\right),
\qquad
M_N=C(N)\frac{N}{(\log N)^2}.
\]

- **[proved_lemma]** `C(N)>0`. The second product converges to a positive number because `sum_p 1/(p-1)^2` converges, and the finite local factors `(p-1)/(p-2)` are positive. Hence `M_N>0`.
- **[technical note]** Some conventions allow `Ω(1)=0`, so `p=N-1` can contribute the complement `1` to an `Ω<=2` count. This changes any asymptotic statement by at most one. For the prime/semiprime parity decomposition below, exclude this case or absorb it into `O(1)`.

Use the Liouville function
\[
\lambda(n)=(-1)^{\Omega(n)}.
\]
Unlike the Möbius function, `lambda(q^2)=+1`, so squares of primes are correctly retained in the `Ω=2` branch.

## 3. What switching and pruning actually achieve

### 3.1 Historical/current quantitative ladder

- **[literature]** Jing-Run Chen (1973), main theorem: every sufficiently large even integer is the sum of a prime and a `P2`; in normalized count form later authors quote the lower constant `0.67`.
- **[literature]** J. Wu (2004), Theorem 2: `D_{1,2}(N)>=0.836 Θ(N)` in Wu's normalization.
- **[literature]** J. Wu (2008), unnumbered main theorem: `D_{1,2}(N)>=0.899 Θ(N)`. Lemma 2.2 gives an explicit Chen weighted inequality with left side `4D_{1,2}(N)`.
- **[literature]** Runbo Li (2026), Theorem 1.1: `D_{1,2}(N)>=1.9728 M_N`. The paper combines weighted sieve, Chen switching, modern distribution estimates, Chen double sieve, and Harman sieve.

The fact that `1.9728` is close to the Hardy–Littlewood constant `2` for the prime-prime asymptotic is numerically striking but logically insufficient.

### 3.2 Exact modern stop point

- **[literature]** Li Section 3 takes
  \[
  \mathcal A=\{N-p:p\le N,\ p\text{ prime}\}
  \]
  and defines rough counts `S(A;P,z)`. Lemma 3.1 is an explicit signed combination of such counts satisfying
  \[
  4D_{1,2}(N)\ge \text{weighted sieve functional}+O(N^{10.49/11.49}).
  \]
  The exponent `10.49/11.49<1`, so this displayed error is `o(M_N)`.
- **[literature]** In the proof, Li treats difficult terms `S11` and following by switching. For `S11`, a new set
  \[
  \mathcal A'=\{N-p_1p_2m:\text{specified factor ranges}\}
  \]
  is introduced, and the paper explicitly notes that each such `m` is a prime or a `P2`. The switched sieve then upper-bounds `S11`. This is the precise operational role of switching: reorganize the factorization so an error term becomes sieveable.
- **[literature]** The proof finally obtains
  \[
  4D_{1,2}(N)\ge 7.8912M_N,
  \]
  hence Theorem 1.1.

**[proved_lemma / structural]** Sharpening only the numerical estimates of those same terms cannot, by itself, turn this argument into Goldbach. The combinatorial certificate being estimated has `D_{1,2}` on its left side. A larger positive lower bound for a count that allows semiprimes does not logically imply that any complement is prime.

### 3.3 The primality cutoff meets the parity barrier

**[proved_lemma]** If `1<a<N` has no prime divisor below `sqrt(N)`, then `a` is prime. If `a=bc` were composite with `1<b<=c`, then `b<=sqrt(a)<sqrt(N)` and `b` has a prime divisor below `sqrt(N)`.

Thus a direct roughness test for primality of `a=N-p` requires a sieve level `z` essentially `N^{1/2}`.

**[literature]** In both Wu's and Li's linear-sieve normalization,
\[
f(s)=0\qquad(0<s\le2),
\]
where `s=log Q/log z`.

**[proved_lemma]** If `z=N^{1/2}` and `Q<=N`, then `s<=2`, so the standard lower-sieve main term cannot be positive. Even the formal endpoint `Q=N` lands exactly at `s=2`. Using Li's Goldbach-side maximum structured distribution exponent `19101/32000≈0.5969` would give only `s≈1.1938` at `z=N^{1/2}`.

This explains why Chen does not simply sieve to primality. He uses a smaller `z`, gains positive rough mass, and then prunes/switches factorizations until only `P2` need remain. The last jump `P2 -> prime` is exactly where parity information is missing.

## 4. Why “more distribution” is not the same as “primality detection”

- **[literature]** Lichtman (2023), Theorem 1.7, proves beyond-square-root distribution in structured weighted settings; for the Goldbach-relevant uniform-residue range the exponent is as large as `153/256≈0.597` with the current Kim–Sarnak input. Yet Theorem 1.2 is an **upper bound**
  \[
  G(a)\lesssim3.3907\Pi_a(a),
  \]
  not a positive lower bound.
- **[literature]** Li explicitly uses separate distribution estimates before and after switching, with maximum Goldbach-side exponent `19101/32000≈0.5969`, and obtains the record `P2` lower bound, not prime-prime.
- **[literature]** Matomäki–Zuniga Alterman (2025) formulate weighted switching abstractly with separate distribution assumptions for the original and switched problems. Their framework still outputs an almost-prime (`P3`) result in the stated general application even when both sides have level at least `0.267`.

**[conclusion]** Better arithmetic-progression distribution is extremely useful for estimating the sieve functional. It does not, by itself, supply the signed information that distinguishes odd from even `Ω`. One must add a parity-sensitive correlation or otherwise leave the ordinary upper/lower-bound sieve framework.

This does **not** claim that a very strong global conjecture such as Elliott–Halberstam could never imply Goldbach by some different argument. The claim is narrower: feeding a stronger ordinary AP distribution estimate into the same parity-blind Chen/linear-sieve architecture does not automatically remove the parity obstruction.

## 5. A false bridge that must be avoided

A tempting but wrong idea is to subtract an upper bound for **all** semiprime complements from Li's `1.9728M_N` lower bound.

- **[heuristic]** The number of semiprimes up to `x` has scale `x log log x/log x`, so one expects the unrestricted count
  \[
  \#\{p:\Omega(N-p)=2\}
  \]
  to be of order `M_N log log N`, not merely `M_N`.
- **[finite_verified]** A modest exact local sieve check gave:

| `N` | prime complements `Ω=1` | semiprime complements `Ω=2` | `D2/M_N` |
|---:|---:|---:|---:|
| 100,000 | 1,620 | 3,409 | 5.133 |
| 500,000 | 6,104 | 13,769 | 5.387 |
| 1,000,000 | 10,804 | 25,585 | 5.548 |
| 2,000,000 | 19,440 | 47,104 | 5.632 |

The singular product was truncated only for this finite diagnostic normalization. This experiment is not an infinite proof.

- **[refuted]** The proposed hypothesis
  \[
  \#\{p:\Omega(N-p)=2\}<1.9728M_N
  \]
  on the **unrestricted** semiprime count has the wrong expected scale and already fails in the tested range.
- **[refuted inference]** It is invalid to reason that `1.9728` is only `0.0272` below `2`, hence semiprimes have only `0.0272` of “room.” The constants concern different quantities, and `1.9728` is only a lower bound for a much larger `P2` count. One cannot subtract two lower bounds or compare them as if both were asymptotics for the same count.

Therefore any parity-sensitive statement must be **localized to the weighted/pruned Chen witness**, not imposed on all `P2` representations.

## 6. The weakest extra statement relative to a fixed Chen certificate

The following abstract lemma cleanly isolates the missing information.

### Parity-bridge lemma

**[proved_lemma]** Suppose a Chen-type combinatorial argument for a fixed large even `N` produces a finite weighted witness supported, after its pruning error is absorbed, on complements with `Ω<=2`. Let
\[
T_1(N)=\sum_{\Omega(N-p)=1}w_N(N-p),\qquad
T_2(N)=\sum_{\Omega(N-p)=2}w_N(N-p),
\]
and assume the already-proved part of the argument yields
\[
T_1(N)+T_2(N)\ge L_N>0.
\]
Define the localized parity correlation
\[
\Lambda_W(N)
 =\sum_{\Omega(N-p)\le2}w_N(N-p)\lambda(N-p)
 =T_2(N)-T_1(N).
\]
Then
\[
T_1(N)=\frac{(T_1+T_2)-\Lambda_W(N)}2.
\]
Consequently, the **single additional inequality**
\[
\Lambda_W(N)<L_N
\]
forces `T_1(N)>0`; hence at least one actual complement with `Ω=1` exists, so `N` is a sum of two primes. A robust version is
\[
\Lambda_W(N)\le L_N-\delta M_N
\]
for some `delta>0`, giving `T_1(N)>=delta M_N/2`.

This is elementary algebra once the weighted witness and its support/pruning property are fixed.

### Why this is the “weakest” statement claimed here

**[proved_lemma]** Relative to the two aggregated quantities `T_1,T_2` of a fixed certificate, the condition
\[
\Lambda_W<T_1+T_2
\]
is exactly equivalent to `T_1>0`. Thus the missing scalar datum is precisely the parity difference `T_2-T_1`; no statement depending only on the already-known total `T_1+T_2` can decide whether `T_1` is nonzero.

This is a statement of minimality **relative to the fixed certificate and these two aggregates**, not a claim of logical minimality among every imaginable theorem in number theory.

### Numerical specialization to Li's certificate

**[conditional]** Expanding each `S(...)` in Li's Lemma 3.1 makes its right side a linear combination of pointwise factorization indicators, hence a deterministic Chen weight. If one extracts these weights and verifies explicitly that all `Ω>=3` contributions are nonpositive or absorbed into the stated `o(M_N)` pruning remainder, then Li's final `7.8912M_N` lower certificate would be upgraded to Goldbach by a localized bound of the schematic form
\[
\Lambda_{\mathrm{Chen}}(N)
 \le (7.8912-\delta)M_N
\]
uniformly for every sufficiently large even `N`.

- **[open]** This child did **not** reproduce the full pointwise coefficient table for Lemma 3.1/Wu Lemma 2.2. Therefore `7.8912` in the displayed parity-correlation condition is a literature-dependent conditional specialization, not an independently established new theorem.
- **[open]** Proving the required localized correlation remains the real analytic obstacle.

## 7. What an analytically useful extra theorem should look like

A useful theorem should target only the parity information discarded by the current proof.

**[conditional / proposed target] `PB-Chen`:** Uniformly for every sufficiently large even `N`, and with the exact factor ranges and weights generated by the Chen/Buchstab/switching decomposition, establish enough cancellation in the signed two-factor branch to imply
\[
\Lambda_{\mathrm{Chen}}(N)<L_N,
\]
where `L_N` is the already-proved positive Chen certificate lower bound.

A natural sufficient route is a Type-II/bilinear estimate, schematically controlling sums coupling the prime variable with a factorization `q_1q_2=N-p`, with Möbius/Liouville sign and the actual Chen weights:
\[
\sum_{q_1\sim Q_1}\sum_{q_2\sim Q_2}
\alpha_{q_1}\beta_{q_2}\,\lambda(q_1q_2)
\Bigl(1_{\mathbb P}(N-q_1q_2)-\text{local main term}\Bigr)
\]
with power/logarithmic saving in every factor window needed by the certificate, including the switched windows, **uniformly in `N`**.

The schematic formula is intentionally not advertised as a proved theorem; the exact coefficients/ranges must be read off from the certificate. Its significance is the sign: an ordinary estimate of divisibility densities is parity-blind, whereas a Möbius/Liouville-sensitive bilinear estimate can distinguish one from two prime factors.

- **[literature]** Friedlander–Iwaniec, *Asymptotic sieve for primes* (1998), developed exactly this general philosophy. By adding a bilinear parity-sensitive axiom to classical sieve axioms, they obtained prime detection in settings where ordinary sieve information alone suffers the parity problem.
- **[decision]** Their complete global hypotheses are stronger than what G05 calls “weakest.” For this Goldbach route one should try to verify only the localized bilinear statement needed in the Chen factor windows, leveraging the distribution information already available before and after switching.

## 8. Required stress tests

### Parity

**Status: unresolved, central blocker.** Wu's parity-model examples show standard linear-sieve density information alone cannot distinguish `Ω mod 2`. The proposed extra input explicitly targets this missing sign.

### Hidden averaging

**[proved_lemma]** A result averaged over even `N` cannot by itself prove Goldbach for **every** sufficiently large even `N`. `PB-Chen` must be pointwise/uniform in the target `N`, or any exceptional set must be eliminated separately.

### Uniformity

**Status: unresolved.** The new correlation must be uniform simultaneously in `N`, the Chen factor windows, and the structured/well-factorable modulus ranges occurring before and after switching. Li's paper explicitly needs different distribution lemmas in the non-switched and switched regimes.

### Sign

**Status: unresolved, central blocker.** Lower bounds for `D_{1,2}` cannot be subtracted from conjectural/other lower bounds. The missing theorem must give a one-sided upper or signed-correlation estimate on the localized two-factor branch.

### Convergence and normalization

**[proved_lemma]** The singular product defining `C(N)` converges positively as discussed above, so the normalization `M_N` has a stable positive sign. The displayed Li error `N^{10.49/11.49}` is `o(N/log^2 N)`.

### Finite exceptions/effectivity

**[open]** The cited Chen/Wu/Li theorems are stated for sufficiently large `N`; the sources used here do not provide an explicit final threshold suitable for closing every finite case. Even a proof of `PB-Chen` in the same asymptotic form would initially give Goldbach only for sufficiently large even integers. A complete proof of strong Goldbach would still require an effective threshold plus finite verification or another theorem covering the finite remainder.

## 9. Unresolved blockers

1. **[open] Parity-sensitive correlation:** no theorem presently verified here establishes `PB-Chen` for the shifted-prime/Chen-weight sequence.
2. **[open] Exact certificate extraction:** for a numerical `7.8912` version, the pointwise weights behind Li Lemma 3.1/Wu Lemma 2.2 should be tabulated and the treatment of every `Ω>=3` configuration checked explicitly.
3. **[open] Pointwise uniformity in `N`:** a mean result over targets is insufficient for strong Goldbach.
4. **[open] Switched-range coverage:** any new Type-II estimate must cover all factor windows in which switching is invoked, with the required structured modulus weights.
5. **[open] Effectivity/finite remainder:** “sufficiently large” is not a complete proof for all even `N>=4` without an explicit finite closure.

## 10. Literature record

### Chen

Jing-Run Chen, **“On the representation of a larger even integer as the sum of a prime and the product of at most two primes,”** *Scientia Sinica* 16 (1973), 157–176.

- Main result: prime + `P2` for every sufficiently large even integer.
- DOI indexed as: `10.1360/YA1973-16-2-157`
- DOI URL: https://doi.org/10.1360/YA1973-16-2-157
- No arXiv.
- Exact theorem number was not available in the accessible scan/index used here, so none is invented.

### Wu 2004

J. Wu, **“Chen’s double sieve, Goldbach’s conjecture and the twin prime problem,”** *Acta Arithmetica* 114 (2004), 215–273.

- DOI: `10.4064/aa114-3-2`
- DOI URL: https://doi.org/10.4064/aa114-3-2
- arXiv: `0705.1652`, https://arxiv.org/abs/0705.1652
- Relevant items: parity discussion in the introduction; Theorem 2 for the `0.836` lower bound.

### Wu 2008

J. Wu, **“Chen’s double sieve, Goldbach’s conjecture and the twin prime problem, 2,”** *Acta Arithmetica* 131 (2008), 367–387.

- DOI: `10.4064/aa131-4-5`
- DOI URL: https://doi.org/10.4064/aa131-4-5
- arXiv: `0709.3764`, https://arxiv.org/abs/0709.3764
- Relevant items: main theorem `D_{1,2}(N)>=0.899 Θ(N)`; Lemma 2.2 is the weighted `4D_{1,2}` inequality; Section 3 records `f(s)=0` for `0<s<=2`.

### Li 2026

Runbo Li, **“On Chen’s theorem, Goldbach’s conjecture and almost prime twins II,”** *Mathematical Reports* 28(78) (2026), nos. 1–2, 39–61.

- DOI: `10.59277/mrar.2026.28.78.1.2.39`
- DOI URL: https://doi.org/10.59277/mrar.2026.28.78.1.2.39
- Publisher PDF: https://imar.ro/journals/Mathematical_Reports/Pdfs/2026/1_2/3.pdf
- arXiv: `2405.05727`, https://arxiv.org/abs/2405.05727
- Relevant items: Theorem 1.1 (`1.9728`); Lemma 2.1 and distribution exponent `19101/32000`; Lemma 3.1 weighted `4D_{1,2}` certificate; equations (26)–(28) for switching of `S11`; final `7.8912` inequality after equations (9)–(34).

### Matomäki–Zuniga Alterman 2025

Kaisa Matomäki and Sebastian Zuniga Alterman, **“Weighted sieves with switching,”** *Mathematical Proceedings of the Cambridge Philosophical Society* 179 (2025), 351–372.

- DOI: `10.1017/S0305004125000258`
- DOI URL: https://doi.org/10.1017/S0305004125000258
- arXiv: `2405.19063`, https://arxiv.org/abs/2405.19063
- Relevant item: abstract framework with separate original/switched distribution assumptions; Theorem 3.2/application gives an almost-prime (`P3`) output under the stated assumptions.

### Lichtman 2023

Jared Duker Lichtman, **“Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier,”** arXiv preprint (2023).

- arXiv: `2309.08522`, https://arxiv.org/abs/2309.08522
- Relevant items: Theorem 1.2 (`G(a)\lesssim3.3907 Π_a(a)`); Corollary 1.5 and Theorem 1.7 for structured distribution beyond `1/2`.

### Pascadi 2025

Alexandru Pascadi, **“On the exponents of distribution of primes and smooth numbers,”** arXiv preprint (2025).

- arXiv: `2505.00653`, https://arxiv.org/abs/2505.00653
- Relevant background: distribution of primes/smooth numbers to larger structured moduli, used in current almost-prime refinements.

### Friedlander–Iwaniec 1998

John Friedlander and Henryk Iwaniec, **“Asymptotic sieve for primes,”** *Annals of Mathematics* 148 (1998), 1041–1065.

- DOI: `10.2307/121035`
- DOI URL: https://doi.org/10.2307/121035
- arXiv: `math/9811186`, https://arxiv.org/abs/math/9811186
- Relevant point: adds a bilinear parity-sensitive axiom to classical sieve hypotheses to break the parity problem and detect primes.

## 11. Bottom line for the parent synthesis

**[open]** Chen + all refinements verified here do not prove Goldbach.

**[proved_lemma]** The precise information missing from a fixed Chen `P2` certificate is the sign separating its one-prime and two-prime branches. A localized Liouville/Möbius-sensitive correlation supplies exactly that datum.

**[conditional]** If a uniform parity-sensitive Type-II/bilinear estimate proves the corresponding one-sided `PB-Chen` correlation with enough margin to dominate the certificate's analytic/pruning errors for every sufficiently large even `N`, then the Chen route upgrades to prime + prime for all sufficiently large even `N`.

**[open]** Establishing such a correlation is currently the blocker; closing finite exceptions would remain afterward.

## 12. Session record

Durable Local Shell session: `s_b3a21bf89d277280e2f74fb5`  
Active research run during synthesis: `r_4b6afb4e8c259650cef38554`  
Goal plan: `4375967dec8145b19db29071851b740f`
