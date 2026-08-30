# G27 RESULT — Möbius/Liouville parity interfaces for binary Goldbach

Date: 2026-08-28

Overall status: **open**. No proof of the binary Goldbach conjecture is claimed. The main output is a set of exact parity selectors and two quantitatively explicit pointwise sufficient targets, one on Chen/P2 support and one on the full reflected Möbius correlation.

## 1. Exact prime/P2 selectors

Let `Omega(q)` count prime factors with multiplicity, `lambda(q)=(-1)^Omega(q)`, and `mu` be the Möbius function.

### [proved_lemma] P2 class identities
For every integer `q>1` with `Omega(q)<=2`,

\[
1_{q\in\mathbb P}
=\frac{1-\lambda(q)}2
=\frac{\mu(q)^2-\mu(q)}2
=\Omega(q)(2-\Omega(q)).
\]

More finely, on the same support,

\[
1_{q=rs,\ r<s\text{ primes}}=\frac{\mu(q)^2+\mu(q)}2,
\qquad
1_{q=r^2,\ r\text{ prime}}=\lambda(q)-\mu(q).
\]

Proof: the three possible classes are prime `(lambda,mu)=(-1,-1)`, distinct semiprime `(+1,+1)`, and prime square `(+1,0)`. Substitution gives the formulas.

A reproducible check for `2<=q<=500` is in `parity_identity_check.py`.

### [proved_lemma] Weighted Chen-support identity
Let `w_N(p)>=0` be supported on primes `p` for which `q=N-p>1` and `Omega(q)<=2`. Define

\[
T=\sum_p w_N(p),\quad L=\sum_p w_N(p)\lambda(N-p),
\]
\[
S=\sum_p w_N(p)\mu(N-p)^2,\quad M=\sum_p w_N(p)\mu(N-p),
\]

and let `G` be the same weighted sum restricted to prime complements. Let `Q` be the weighted mass of complements `q=r^2` with `r` prime. Then exactly

\[
\boxed{G=\frac{T-L}{2}=\frac{S-M}{2}},
\qquad S=T-Q,\qquad L-M=Q.
\]

Thus the weakest exact parity condition is `L<T`, equivalently `M<S`. The Möbius form is attractive because prime squares are automatically removed from both `S` and `M`.

If `w_N(p)<= (\log N)^A`, then

\[
Q\le (\log N)^A\pi(\sqrt N)=O(\sqrt N(\log N)^{A-1}),
\]

so square-semiprime mass is negligible compared with every fixed Goldbach scale `N/(log N)^B`.

## 2. Rough-number version and exact failure threshold

Let `P(z)` be the product of primes below `z`.

### [proved_lemma] Exact rough selector above the cubic threshold
If `z>N^{1/3}`, `q<N`, `q>z`, and `(q,P(z))=1`, then `Omega(q)<=2`. Hence

\[
1_{q\in\mathbb P}1_{(q,P(z))=1}
=\frac{1-\lambda(q)}2\,1_{(q,P(z))=1}
=\frac{\mu(q)^2-\mu(q)}2\,1_{(q,P(z))=1}.
\]

Therefore the restricted Goldbach count has the exact form

\[
G_z(N)=\frac{S_z-L_z}{2}=\frac{S_{\mu,z}-M_z}{2}.
\]

Using

\[
1_{(q,P(z))=1}=\sum_{d\mid(q,P(z))}\mu(d),
\]

this becomes a reflected signed progression problem with `p ≡ N (mod d)`. Exact inclusion-exclusion reaches large `d`; truncating it is where ordinary sieve information loses parity.

### [refuted] `N^{1/4}`-roughness does not make Liouville a prime selector
At this threshold one may still have `Omega(q)=3`, and

\[
\frac{1-\lambda(q)}2=1_{\Omega(q)=1}+1_{\Omega(q)=3}
\]

on an `Omega<=3` rough set. Concrete example: `N=512`, `z=N^{1/4}≈4.7568`, and `q=385=5·7·11<N`; `q` is `z`-rough and `lambda(q)=-1`, but is not prime. Thus a genuine P2 mechanism (Chen switching/weights or stronger roughness) is indispensable before using the simple parity selector.

## 3. What parity bound is quantitatively realistic?

### [heuristic] Raw all-P2 support should not have Liouville cancellation
For an unrestricted reflected `p+P2` family, semiprimes receive a `log log N` enhancement from small prime factors. The heuristic scales are

\[
G\asymp \frac{N}{(\log N)^2},\qquad
T\asymp \frac{N\log\log N}{(\log N)^2}.
\]

Since `T-L=2G`, one expects

\[
1-\frac LT\asymp \frac1{\log\log N},
\]

not a fixed positive constant, and certainly not `L=o(T)`. Therefore the realistic raw-P2 target is an **additive** parity deficit of Goldbach size,

\[
T-L\gg \mathfrak S(N)\frac{N}{(\log N)^2},
\]

rather than cancellation relative to all P2 mass.

For power-rough semiprimes with least factor `>N^alpha`, a simple density heuristic gives

\[
\frac HG\approx\int_\alpha^{1/2}\frac{du}{u(1-u)}
=\log\frac{1-\alpha}{\alpha}.
\]

Thus fixed `alpha>0` removes the growing `log log N` bias and makes a fixed relative parity gap plausible. The sign-balance point `H/G≈1` is `alpha=1/(1+e)≈0.26894`; this is only a heuristic sign threshold, not a theorem.

### [finite_verified] Modest fixed-N probe
`rough_p2_probe.py` at `N=1,000,000` found:

- all P2 complements: `G=10804`, `H=25585`, `L/T≈0.406`;
- least factor `>N^0.25`: `G=10803`, `H=9635`, `L/T≈-0.057`;
- least factor `>N^(1/3)`: `G=10800`, `H=5833`, `L/T≈-0.299`.

This is evidence about scale only, not an infinite argument.

## 4. A quantitatively natural Chen/P2 sufficient bound

Put

\[
X_N:=\mathfrak S(N)\frac{N}{(\log N)^2}.
\]

### [proved_lemma] One-sided Möbius criterion
Suppose a nonnegative Chen-type weight as in Section 1 satisfies, uniformly for all sufficiently large even `N`,

\[
S_N\ge cX_N
\]

for some fixed `c>0`, and for some fixed `eta>0`,

\[
\boxed{M_N\le(c-\eta)X_N.}
\]

Then

\[
G_N=\frac{S_N-M_N}{2}\ge\frac\eta2X_N>0,
\]

so `N` is a sum of two primes.

The genuinely minimal target is `M_N<S_N`; the displayed margin is the robust quantitative version. Importantly, **`M_N=o(X_N)` is sufficient but not required**. This avoids imposing an artificial cancellation statement on a Chen family whose prime and semiprime components may have different fixed constants.

A Chen lower bound for total P2 mass plus a polylogarithmic weight bound gives the needed squarefree baseline `S_N` after subtracting the negligible prime-square mass `Q_N`.

### [open] Main Chen-interface blocker
No current theorem gives this one-sided Möbius inequality uniformly for every fixed even `N` on the actual thin Chen weight. Average-over-shift Möbius theorems and full-support Liouville sign theorems do not transfer to this support.

## 5. Full-support reflected Möbius route: a sharper sufficient relation

Define the von-Mangoldt Goldbach correlation and reflected Möbius correlation

\[
R(N)=\sum_{n<N}\Lambda(n)\Lambda(N-n),
\qquad
C_\mu(N)=\sum_{n<N}\Lambda(n)\mu(N-n).
\]

Let

\[
\mathcal A(N)=\prod_{\substack{p\nmid N\\p>2}}
\left(1-\frac1{p(p-1)}\right).
\]

### [literature] Huang–Li squarefree baseline
Huang–Li evaluate, using `mu^2(m)=sum_{d^2|m}mu(d)` and Bombieri–Vinogradov,

\[
U(N):=\sum_{n<N}\Lambda(n)\mu(N-n)^2
=\mathcal A(N)N+O_B\!\left(\frac{N}{(\log N)^B}\right)
\]

for arbitrarily large fixed `B` in the form needed in their proof. They also show in the proof of Corollary 2 that

\[
1-\mathcal A(N)\gg\frac1{(\log N)^2}.
\]

Since `|mu|=mu^2`,

\[
C_\mu(N)\le |C_\mu(N)|\le U(N).
\]

### [proved_lemma, literature-dependent baseline] Fixed-reflection relation sufficient for Goldbach
It is enough to prove, **pointwise for every sufficiently large even `N`**, the relation

\[
\boxed{
R(N)=\mathfrak S(N)\bigl(N-C_\mu(N)\bigr)
+o\!\left(\frac{N}{(\log N)^2}\right).
}
\tag{G27-FR}
\]

Indeed, by the preceding baseline,

\[
N-C_\mu(N)
\ge (1-\mathcal A(N))N-o(N/(\log N)^2)
\gg \frac{N}{(\log N)^2}.
\]

The binary singular series is uniformly bounded below by a positive constant on even `N`, so `(G27-FR)` gives `R(N)>0` for all sufficiently large even `N`. Prime-power representations contribute only `O(\sqrt N(\log N)^2)`, hence a lower bound of order `N/(log N)^2` forces a representation by two genuine primes for large `N`.

This criterion is stronger conceptually than asking for generic Fourier uniformity but **weaker than demanding `C_mu(N)=o(N)`**. Only an `o(N/log^2 N)` error in the signed relation is needed; the one-sided control of `C_mu` follows from the squarefree baseline.

### [literature] Huang–Li already obtain this relation conditionally
Jing-Jing Huang and Huixi Li, *On the Connection Between the Goldbach Conjecture and the Elliott-Halberstam Conjecture* (2021; arXiv preprint 2005.03811), Theorem 1 / equation (22), obtain

\[
R(N)=\mathfrak S(N)(N-C_\mu(N))+O_A(N/(\log N)^A)
\]

under a classical Elliott–Halberstam hypothesis and a Möbius-twisted Elliott–Halberstam hypothesis whose distribution exponents add to more than `1`. Corollary 2 states that, using Bombieri–Vinogradov for the classical side, a twisted level `theta_0>1/2` suffices for all sufficiently large even `N`.

Their Theorem 1 also notes, **under those distribution hypotheses**, that `R(N)~mathfrak S(N)N` is equivalent to `C_mu(N)=o(N)`. The scalar cancellation statement must not be detached from the hypotheses that justify equation (22).

## 6. Most economical current shifted-correlation conjecture

### [conditional / literature] Diagonal Möbius-twisted EH
Marco Cantarini (2026), building explicitly on Huang–Li, formulates a diagonal conjecture. For `g=mu` and also `g=mu log`, define

\[
\Delta_g(N;q)=
\sum_{\substack{n<N\\n\equiv N\pmod q}}\Lambda(n)g(N-n)
-\frac1{\varphi(q)}\sum_{n<N}\Lambda(n)g(N-n).
\]

Cantarini's Conjecture 6 (`dEH_{mu,log}(N^theta)`) requires, for every `A>0`,

\[
\boxed{
\sum_{\substack{q\le N^\theta\\(q,N)=1}}
|\Delta_g(N;q)|
\ll_A \frac{N}{(\log N)^A}
\quad(g=\mu,\ \mu\log),
}
\tag{G27-dEH}
\]

uniformly for sufficiently large `N`.

Cantarini's Theorem 7 shows that this diagonal condition, together with the corresponding diagonal classical prime-distribution estimate, yields the same Goldbach lower bound as Huang–Li. Consequently, by Bombieri–Vinogradov on the classical side, proving `(G27-dEH)` at **any exponent `theta>1/2`** pointwise in every target would be sufficient for binary Goldbach for all sufficiently large even integers.

This is a notably realistic formulation because it removes the maxima over `y` and over all residue classes: it asks only for the diagonal class `n≡N (mod q)` dictated by the fixed reflection. It still requires both `mu` and `mu log` correlations.

### [open] 2026 frontier does not prove dEH
Cantarini's actual results establish weighted **average** variants consistent with this conjectural scale under GRH and a weak Gonek–Hejhal hypothesis; they do not prove the pointwise diagonal conjecture. Thus `(G27-dEH)` remains a genuine open parity-breaking target.

## 7. Why nearby modern results do not fill the gap

- **[literature] Jared Duker Lichtman**, *Averages of the Möbius function on shifted primes*, arXiv:2009.08969 (18 Sep 2020). Theorem 1.1 proves cancellation of `sum_{p<=X}mu(p+h)` averaged over `h`; Theorem 1.3 treats higher Möbius/von-Mangoldt correlations averaged over the Möbius shifts; Remark 1.7 extends to Liouville. This does not give every fixed reflection `N-p`.
- **[literature] Alexander P. Mangerel**, *On Shusterman's Goldbach-type problem for sign patterns of the Liouville function*, arXiv:2412.17199 (23 Dec 2024). Under GRH it gives fixed-reflection Liouville sign patterns for sufficiently large targets, but on full multiplicative support. `lambda=-1` includes `Omega=3,5,...`, so this cannot distinguish a prime complement.
- **[literature] Lasse Grimmelt and Joni Teräväinen**, *The Exceptional Set in Goldbach's Problem with two Chen Primes*, arXiv:2508.16400v2 (revised 29 Jul 2026). It develops nonnegative Chen-prime/Cramér rough models and obtains a power-saving exceptional set, but still leaves exceptional targets; G27 needs a pointwise parity estimate on those targets.

## 8. Unresolved blockers and recommended next target

### [open] Blockers
1. **Pointwise target uniformity:** existing average/almost-all shifted-correlation results cannot be promoted to every even `N` by Markov/Cauchy alone.
2. **Parity on thin support:** no known estimate controls `sum w_N(p)mu(N-p)` on a genuine Chen P2 weight with the one-sided Goldbach-scale margin `S_N-M_N≫X_N`.
3. **Distribution level:** the diagonal twisted Möbius EH criterion needs level strictly above `1/2`; current work does not establish it pointwise.
4. **Two twists in the diagonal theorem:** Cantarini's economical version requires both `mu` and `mu log` diagonal discrepancy estimates.
5. **Finite exceptions/effectivity:** every sufficiently-large theorem must be paired with an effective threshold and rigorous finite verification below it before one can state the full conjecture for all even `N>=4`.

### [open] Highest-priority quantitative targets
The two cleanest targets are:

**A. Full-support fixed reflection** — prove `(G27-FR)` directly, i.e.

\[
R(N)-\mathfrak S(N)(N-C_\mu(N))
=o(N/(\log N)^2)
\]

uniformly for every even `N`. This asks only for the accuracy actually needed for positivity, not full `C_mu=o(N)` cancellation.

**B. Chen-support parity** — construct/use a nonnegative P2-supported weight with `S_N>=cX_N` and prove

\[
M_N\le S_N-\eta X_N
\]

for some uniform `eta>0`, preferably only on targets left exceptional by an existing almost-all Goldbach theorem.

Neither estimate is currently proved. They are rigorous sufficient reductions, not candidate proofs.

## 9. Bibliographic provenance

1. Jing-Run Chen, **On the representation of a larger even integer as the sum of a prime and the product of at most two primes**, *Scientia Sinica* 16 (1973), 157–176. DOI: `10.1360/YA1973-16-2-157`. https://doi.org/10.1360/YA1973-16-2-157
2. Jing-Jing Huang, Huixi Li, **On the Connection Between the Goldbach Conjecture and the Elliott-Halberstam Conjecture**, in *Combinatorial and Additive Number Theory IV*, Springer Proceedings in Mathematics & Statistics 347 (2021), 323–346. DOI: `10.1007/978-3-030-67996-5_17`. Preprint arXiv:2005.03811. https://arxiv.org/abs/2005.03811
3. Marco Cantarini, **Averages of diagonal Elliott-Halberstam problem twisted by Möbius function with Sobolev and Hölder-Zygmund weights**, arXiv:2607.09110v1, 10 Jul 2026. DOI: `10.48550/arXiv.2607.09110`. https://arxiv.org/abs/2607.09110
4. Jared Duker Lichtman, **Averages of the Möbius function on shifted primes**, arXiv:2009.08969, 18 Sep 2020. DOI: `10.48550/arXiv.2009.08969`. https://arxiv.org/abs/2009.08969
5. Alexander P. Mangerel, **On Shusterman's Goldbach-type problem for sign patterns of the Liouville function**, arXiv:2412.17199, 23 Dec 2024. DOI: `10.48550/arXiv.2412.17199`. https://arxiv.org/abs/2412.17199
6. Lasse Grimmelt, Joni Teräväinen, **The Exceptional Set in Goldbach's Problem with two Chen Primes**, arXiv:2508.16400v2, revised 29 Jul 2026. DOI: `10.48550/arXiv.2508.16400`. https://arxiv.org/abs/2508.16400

## 10. Adversarial status check

- Hidden averaging: **not used** in the proved lemmas; all sufficient hypotheses explicitly demand every fixed `N`.
- Parity: **not bypassed**; it is isolated in `lambda`/`mu` signs on P2 support or in the twisted Möbius progression discrepancy.
- Uniformity: constants/margins must be uniform in sufficiently large even `N`.
- Sign: sufficient criteria are one-sided or use absolute-value domination by `mu^2`; no favorable unproved sign is assumed.
- Convergence: Euler products used from the cited Huang–Li argument are convergent; no divergent formal rearrangement is used here.
- Prime powers: negligible at the final lower-bound scale.
- Finite exceptions: still require effective closure.
- Local Lean compilation: **not run**.

**Bottom line:** G27 does not prove Goldbach. It sharpens the parity interface in two ways: `(mu^2-mu)/2` is the exact prime selector on Chen/P2 support, and on full support one only needs the Huang–Li reflected Möbius relation to `o(N/log^2 N)` accuracy. The most concrete current analytic target is the diagonal `mu`/`mu log` Elliott–Halberstam discrepancy at any exponent above `1/2`, uniformly for every fixed target.
