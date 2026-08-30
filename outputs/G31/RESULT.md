# G31 RESULT — independent serious attempt at binary Goldbach

## Executive conclusion

**[open]** This child did **not** prove or disprove the binary Goldbach conjecture. After independent attempts through exceptional-set rigidity, a rough-number/Liouville decomposition, parity-sensitive asymptotic sieve, and a pointwise circle-method formulation, every apparent route still requires a genuinely pointwise parity-breaking estimate that is not established here or in the cited literature.

The strongest reusable result from G31 is an exact reduction which isolates the prime-versus-semiprime obstruction with the Liouville function at the natural `N^(1/3)` roughness threshold.

---

## 1. Exact rough-Liouville reduction

Let `N>=4` be even and set `z=N^(1/3)`. Write `P^-(m)` for the least prime factor of `m>1`, and `lambda(m)=(-1)^Omega(m)` for the Liouville function.

### Lemma 1 [proved_lemma]
If `1<m<N` and `P^-(m)>z`, then `m` is either prime or a product of exactly two primes, counted with multiplicity.

**Proof.** If `m` had at least three prime factors counted with multiplicity, each would exceed `N^(1/3)`, hence `m>N`, contradiction. Therefore `Omega(m)` is 1 or 2. ∎

Consequently, on this rough range,

\[
1_{m\text{ prime}}
=
1_{P^-(m)>N^{1/3}}\frac{1-\lambda(m)}2.
\]

For fixed even `N`, define

\[
A_z(N)=\sum_{p<N\atop p\text{ prime}}
1_{P^-(N-p)>z},
\]

\[
L_z(N)=\sum_{p<N\atop p\text{ prime}}
\lambda(N-p)1_{P^-(N-p)>z}.
\]

The case `N-p=1` contributes zero after multiplication by `(1-lambda(1))/2`, so it causes no exception. Therefore

\[
G_{>z}(N)
:=\#\{(p,q):p+q=N,\ p,q\text{ prime},\ q>z\}
=
\frac{A_z(N)-L_z(N)}2.
\]

### Corollary 1 [conditional]
For any even `N`, the strict inequality

\[
L_z(N)<A_z(N),\qquad z=N^{1/3},
\]

implies a Goldbach representation of `N`.

This condition is exact rather than heuristic: `A_z` counts the prime-or-semiprime rough survivors, while `L_z` gives them parity sign. A strict deficit of the Liouville-weighted count forces at least one prime survivor.

---

## 2. Why ordinary sieve does not prove the needed inequality

**[open]** The unresolved step is to establish a pointwise parity imbalance such as `L_z(N)<A_z(N)` for every sufficiently large even `N`.

At the threshold `z=N^(1/3)`, ordinary Bombieri--Vinogradov distribution corresponds schematically to sieve level `D=N^(1/2-o(1))`, so the one-dimensional linear-sieve parameter is

\[
s=\frac{\log D}{\log z}\approx\frac{3}{2}.
\]

The lower linear-sieve function vanishes for `s<=2`. Thus the ordinary lower sieve does not even furnish the needed positive count at this roughness threshold. Lowering `z` enough to enter the positive lower-sieve range allows integers with three or more prime factors; then `(1-lambda)/2` no longer isolates primes.

**[literature]** Chen-type double sieves overcome enough of this obstruction to prove `prime + P2`, but not `prime + prime`. Matteo Bordignon, *An explicit version of Chen's theorem*, Bull. Aust. Math. Soc. 105 (2022), Theorem 1, DOI `10.1017/S0004972721001301`, proves every even integer greater than `exp(36)` is a prime plus an integer with at most two prime factors. Bordignon--Johnston--Starichkova, *An explicit version of Chen's theorem and the linear sieve*, Int. J. Number Theory 21 (2025), DOI `10.1142/S1793042125501192`, arXiv:2207.09452, gives a fully effective explicit version, again with a `P2` second summand.

The exact Liouville identity shows what Chen's conclusion does not decide: if all the relevant `P2` survivors were genuine semiprimes, their Liouville sign would be `+1`, and Goldbach could still fail.

---

## 3. Finite experiment and Buchstab heuristic

**[finite_verified]** The child script `rough_liouville_probe.py` checked every even `1000<=N<=30000` and verified the identity

\[
(A_z(N)-L_z(N))/2=G_{>z}(N)
\]

exactly on that range. The largest observed ratio `L_z/A_z` was approximately `-0.152542` at `N=1238`; sample ratios remained negative, including about `-0.3656` at `N=10000` and `-0.3784` at `N=30000`. This computation is evidence only and is not used as an infinite proof.

**[heuristic]** At `u=log N/log z=3`, Buchstab's function gives `3 omega(3)=1+log 2`. Globally this predicts roughly `(1+log 2)N/log N` `N^(1/3)`-rough integers up to `N`, with about `N/log N` primes and `(log 2)N/log N` semiprimes. The global model therefore predicts a constant prime majority, consistent with the negative `L_z/A_z` seen experimentally.

The missing theorem is a transfer of that parity composition to the *specific shifted-prime slice* `m=N-p`, uniformly for every even `N`. Classical sieve distribution can reproduce divisibility statistics while remaining blind to the parity of `Omega(m)`; therefore this heuristic is not promoted to a proof.

---

## 4. A second, independent parity-breaking formulation

Let

\[
\Lambda_1(m)=(\log m)1_{m\text{ prime}},
\qquad
a_N(n)=\Lambda_1(N-n),\quad 1\le n<N.
\]

Then

\[
\sum_{n<N}a_N(n)\Lambda_1(n)
=
\sum_{p+q=N}(\log p)(\log q).
\]

Thus binary Goldbach for a fixed `N` is exactly a prime-detection problem in the nonnegative sequence `a_N`.

For a divisor `d`, its Type-I sums are

\[
\sum_{n<N\atop d\mid n}a_N(n)
=
\sum_{m<N\atop m\equiv N\pmod d}\Lambda_1(m),
\]

so ordinary sieve information reduces to distribution of primes in arithmetic progressions.

**[literature]** John Friedlander and Henryk Iwaniec, *Asymptotic sieve for primes*, Ann. of Math. 148 (1998), 1041--1065, DOI `10.2307/121035`, arXiv:math/9811186, introduces an additional bilinear hypothesis `(B)` precisely to break the parity obstruction using Möbius cancellation.

For the present shifted-prime sequence, the needed new input has the schematic form

\[
\sum_m\sum_{n\asymp M}
\mu(n)\beta(n)\Lambda_1(N-mn),
\]

with sufficient cancellation in the critical Type-II ranges and with constants/ranges uniform in each fixed even target `N`.

### Conditional route [conditional]
If a parity-sensitive asymptotic-sieve theorem applicable to `a_N` can be supplied with:

1. sufficiently strong and uniform Type-I distribution for the moving residue `N mod d`, and
2. the required Möbius-bilinear cancellation in the relevant Type-II ranges,

then the resulting asymptotic prime count would give binary Goldbach for all sufficiently large even `N` (subject also to an effective finite threshold).

**[open]** Neither of these hypotheses, in the strength needed for this direct application, is established in G31. Plain Bombieri--Vinogradov supplies only level about `N^(1/2-o(1))`, while the 1998 asymptotic-sieve framework discussed here demands stronger level/bilinear input. Importing an average-over-`N` estimate would only recover an exceptional-set statement.

---

## 5. Refuted shortcuts

### Exceptional-set bound -> no exceptions [refuted]
**[literature]** Genheng Zhao, *The exceptional set of Goldbach problem and Linnik's constant*, arXiv:2511.05631v2 (2026-01-23), DOI `10.48550/arXiv.2511.05631`, proves `E(X)=O(X^(7/10))` with ineffective implicit constant. This is very strong sparsity but permits isolated exceptions.

Trying to force an exception to create a long nearby cluster fails. The difference

\[
R(N+2h)-R(N)
=
\sum_n\Lambda(n)
(\Lambda(N+2h-n)-\Lambda(N-n))
\]

has no known deterministic continuity estimate small compared with the `~N` Goldbach main term. Cauchy--Schwarz naturally lives at `N log N` scale, and stronger control probes prime-pair correlations. Therefore an exceptional-set estimate plus naive local continuity does not close the conjecture.

### Standard binary minor-arc norm bounds [refuted]
With

\[
S_N(\alpha)=\sum_{n\le N}\Lambda(n)e(\alpha n),
\qquad
R(N)=\int_0^1S_N(\alpha)^2e(-N\alpha)d\alpha,
\]

Parseval gives

\[
\int_0^1|S_N(\alpha)|^2d\alpha
=\sum_{n\le N}\Lambda(n)^2
\asymp N\log N.
\]

Taking absolute values on binary minor arcs therefore loses a logarithm relative to the positive `~N` major-arc term. The ternary `L^infty x L^2 x L^2` mechanism has no spare third factor here. Mean-square estimates over Fourier coefficients can establish “almost all” results, but they do not rule out one exceptional even integer.

### Liouville self-correlation -> Goldbach [refuted as direct implication]
**[literature]** Alexander P. Mangerel, *On a Goldbach-Type Problem for the Liouville Function*, IMRN 2024(16), DOI `10.1093/imrn/rnae149`, arXiv:2404.12117v2, Theorem 1.2 proves

\[
\left|\sum_{1\le n<N}\lambda(n)\lambda(N-n)\right|<N-1
\]

for every `N>=11` (with equality only at `2,3,5,10` in the complete classification). This demonstrates additive non-rigidity of Liouville, but it is an unconditioned `lambda*lambda` correlation. The G31 criterion requires a **prime-restricted and roughness-conditioned** `prime*lambda` correlation, so the theorem does not imply the needed parity imbalance.

---

## 6. Current literature status and finite verification

**[literature]** Gautami Bhowmik and Lasse Grimmelt, *The exceptional set of the Goldbach problem*, arXiv:2607.27282v2, revised 2026-08-13, DOI `10.48550/arXiv.2607.27282`, explicitly treats binary Goldbach as unresolved while developing new exceptional-set/major-arc tools.

**[literature]** Lasse Grimmelt and Joni Teräväinen, *The Exceptional Set in Goldbach's Problem with two Chen Primes*, arXiv:2508.16400 (2025-08-22), Theorem 1.1 proves a power-saving exceptional-set result for sums of two Chen primes in the relevant admissible congruence class. It retains `P2` structure and an exceptional set rather than giving a pointwise prime+prime theorem.

**[literature / finite_verified externally]** Tomás Oliveira e Silva, Siegfried Herzog and Silvio Pardi, *Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10^18*, Math. Comp. 83 (2014), DOI `10.1090/S0025-5718-2013-02787-1`, verifies every even integer through `4*10^18`.

An asymptotic theorem with an ineffective threshold cannot automatically be glued to this finite verification. Any future infinite argument must either be effective below a covered bound or separately eliminate the remaining finite interval.

---

## 7. Adversarial audit

- **Hidden averaging:** passed. No average exceptional-set or average-in-`N` estimate is upgraded to an every-`N` conclusion.
- **Parity:** passed. The missing prime/semiprime distinction is exposed explicitly as the sign of `lambda`, not assumed away.
- **Uniformity:** passed. The Type-I/Type-II route is stated as requiring estimates uniform in each fixed even target `N`.
- **Sign:** passed. No signed minor-arc coefficient is replaced by an unsigned bound and then claimed positive.
- **Convergence/truncation:** passed for the proved lemma; all exact identities are finite sums.
- **Prime powers:** passed. The exact prime-detection formulation uses `Lambda_1`, not the full von Mangoldt function, so prime-power positivity cannot fake a Goldbach pair.
- **Finite exceptions:** passed. No ineffective “sufficiently large” result is silently combined with the `4*10^18` computation.

---

## 8. Unresolved blockers

1. **[open] Pointwise parity breaking.** Prove, for every sufficiently large even `N`, a strict bound such as
   \[
   L_{N^{1/3}}(N)<A_{N^{1/3}}(N),
   \]
   preferably with a uniform negative proportion.
2. **[open] Uniform Möbius/Type-II cancellation.** Establish the appropriate bilinear estimate for `Lambda_1(N-mn)` uniformly in the target shift, at ranges strong enough for a parity-sensitive asymptotic sieve.
3. **[open] Pointwise binary minor arcs.** Alternatively obtain cancellation in the specific coefficient `int_minor S_N(alpha)^2 e(-N alpha) d alpha` of size `o(N)`, without averaging over `N`.
4. **[open] Effective final threshold.** Any successful asymptotic route must give an effective lower threshold or a finite reduction that can be bridged to existing computation.

## Final status

**[open]** G31 finds no valid proof or counterexample to binary Goldbach. It does produce a rigorous exact parity decomposition and a concrete parity-breaking bilinear target that may be useful to later children, while explicitly rejecting the most tempting averaging and minor-arc shortcuts.
