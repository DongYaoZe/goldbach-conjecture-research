# G11 RESULT — Vaughan / Heath-Brown identities for fixed-N binary Goldbach

**Overall status: `open`.**

**Bottom line:** Vaughan's identity gives an exact and useful decomposition of
\[
r_2(N)=\sum_{n=1}^{N-1}\Lambda(n)\Lambda(N-n)
\]
into short/Type-I pieces and a genuinely hard Type-II shifted-prime bilinear piece. Existing prime-distribution estimates plausibly control the Type-I pieces while keeping the target even integer `N` fixed. The Type-II piece, however, asks for signed cancellation in a fixed additive shift
\[
\sum_{m,k}\Lambda(m)c_V(k)\Lambda(N-mk),
\]
and the standard Vaughan Type-II exponential-sum estimates do **not** imply the pointwise asymptotic required for every even `N`. Applying Vaughan to both Lambda factors, or replacing it by Heath-Brown's generalized identity and Type-I/II/III packets, changes the shape but not this fixed-shift obstruction.

No `candidate_breakthrough` was found. In particular, **Goldbach is not proved here.**

---

## 1. Exact single-Vaughan decomposition

For parameters `U,V>1`, define
\[
c_V(k):=\sum_{d\mid k,\ d\le V}\mu(d).
\]
Use the standard four-piece Vaughan identity
\[
\Lambda(n)=a_1(n)+a_2(n)+a_3(n)+a_4(n),
\]
with
\[
a_1(n)=\Lambda(n)1_{n\le U},
\]
\[
a_2(n)=-\sum_{mdr=n\atop m\le U,d\le V}\Lambda(m)\mu(d),
\]
\[
a_3(n)=\sum_{hd=n\atop d\le V}\mu(d)\log h,
\]
\[
a_4(n)=-\sum_{mk=n\atop m>U,k>1}\Lambda(m)c_V(k).
\]
For `1<k<=V`, `c_V(k)=0`, so the last piece is effectively supported on `m>U,k>V`.

[`proved_lemma`] Substitution into `r2(N)` gives the exact finite identity
\[
r_2(N)=R_1+R_2+R_3+R_4,
\]
where
\[
R_1=\sum_{n\le U}\Lambda(n)\Lambda(N-n),
\]
\[
R_2=-\sum_{m\le U}\Lambda(m)\sum_{d\le V}\mu(d)
       \sum_{r<N/(md)}\Lambda(N-mdr),
\]
\[
R_3=\sum_{d\le V}\mu(d)\sum_{h<N/d}(\log h)\Lambda(N-dh),
\]
\[
\boxed{R_4=-\sum_{m>U}\Lambda(m)\sum_{k>V\atop mk<N}c_V(k)\Lambda(N-mk).}
\]

The identity and signs were independently sanity-checked for every `n<=500` for five small `(U,V)` pairs; all checks passed (`finite_verified`).

---

## 2. Type-I pieces: fixed N is not itself the problem

Group `q=md` in `R2`. Its inner sum has the form
\[
\sum_{r<N/q}\Lambda(N-qr),
\]
which is a prime sum in the residue class `N mod q`. The same arithmetic-progression geometry occurs in `R3`, with a logarithmic weight.

[`proved_lemma`] When `(q,N)=1`, a Bombieri–Vinogradov estimate with `max_a` can be evaluated at the specific residue `a=N mod q`. The averaging is over the internally generated modulus `q`, **not over the Goldbach target N**. Thus modulus averaging is compatible with a pointwise-in-`N` argument. When `(q,N)>1`, the class is non-reduced and must be separated; this is part of the local/singular-series bookkeeping.

[`literature` / `heuristic`] With `UV` below the classical level `N^{1/2}` by logarithmic slack, for example `U,V` near `N^{1/4}` with suitable log factors, the Type-I ranges are plausibly treatable by Bombieri–Vinogradov/weighted variants plus dyadic decomposition and partial summation. I did **not** carry out the complete singular-series recombination or explicit constants, so this is not promoted to a finished theorem here.

[`proved_lemma`] The boundary term satisfies
\[
|R_1|\le U(\log N)^2=o(N)
\]
whenever `U=N^theta` with fixed `theta<1`.

---

## 3. The exact Type-II bottleneck

Dyadically, the hard piece contains blocks
\[
T_{M,K}(N)=\sum_{m\sim M}\alpha_m
            \sum_{k\sim K}\beta_k\Lambda(N-mk),
\qquad MK\lesssim N,
\]
where `alpha_m` is essentially `Lambda(m)` and `beta_k=c_V(k)` is a signed truncated-Möbius divisor coefficient.

[`refuted`] It is **incorrect** to say: “Vaughan Type-II sums have power-saving bilinear estimates, hence `R4=o(N)` pointwise.” Classical Vaughan Type-II estimates control sums with an external oscillatory test such as `e(alpha mk)` (or another sequence for which a suitable bilinear estimate is already known). Here the test sequence is the shifted prime detector `Lambda(N-mk)`. That is a different correlation problem.

[`proved_lemma`] Cauchy–Schwarz exposes the missing information:
\[
|T_{M,K}(N)|^2
\le \left(\sum_{m\sim M}|\alpha_m|^2\right)
   \sum_{m\sim M}\left|\sum_{k\sim K}\beta_k\Lambda(N-mk)\right|^2.
\]
The expanded off-diagonal terms contain
\[
\sum_m \Lambda(N-mk_1)\Lambda(N-mk_2),\qquad k_1\ne k_2,
\]
which is simultaneous primality of two linear forms in `m`. Upper-bound sieve estimates can bound magnitudes, but taking absolute values loses the signs of `c_V(k)` and does not create the cancellation needed for a pointwise asymptotic.

[`finite_verified`] With `U=V=floor(N^{1/4})`, the exact Type-II contribution was numerically:

| N | U=V | r2(N) | R4 | R4/N |
|---:|---:|---:|---:|---:|
| 10,000 | 10 | 16855.214 | -14267.051 | -1.4267 |
| 20,000 | 11 | 36539.865 | -18827.942 | -0.9414 |
| 50,000 | 14 | 86993.424 | -35981.024 | -0.7196 |
| 100,000 | 17 | 176573.650 | -36929.745 | -0.3693 |

This is not asymptotic evidence, but it refutes the bookkeeping shortcut that `R4` is automatically a negligible remainder: at these natural parameters it is macroscopic and cancels strongly against other Vaughan pieces.

---

## 4. Fourier formulation: why the usual minor-arc estimate stops at exceptional sets

Let
\[
S(\alpha)=\sum_{n<N}\Lambda(n)e(\alpha n).
\]
Then exactly
\[
r_2(N)=\int_0^1 S(\alpha)^2e(-N\alpha)\,d\alpha.
\]

[`literature`] In the current Bhowmik–Grimmelt survey, arXiv:`2607.27282`, **Proposition 4.1 (Vinogradov–Vaughan)** gives
\[
S(\alpha)\ll
\left(Nq^{-1/2}+N^{4/5}+(Nq)^{1/2}\right)(\log N)^4
\]
when `|alpha-a/q|<q^{-2}` and `(a,q)=1`. **Lemma 4.2** combines this with Parseval to obtain a mean-square estimate for minor-arc Goldbach coefficients; **Theorem 4.3** gives the classical almost-all result, and **Theorem 5.1** records the Montgomery–Vaughan power-saving exceptional-set theorem.

[`proved_lemma`] Parseval gives
\[
\int_0^1|S(\alpha)|^2d\alpha
=\sum_{n<N}\Lambda(n)^2\asymp N\log N.
\]
For binary Goldbach, discarding the target phase `e(-N alpha)` therefore leaves a bound on the `N log N` scale, larger than the desired main scale `asymp N`. The ternary problem has an extra factor and can exploit a minor-arc supremum saving together with `L^2`; the binary problem cannot obtain the same saving from the same norm pairing.

[`open`] The missing information must retain and exploit the **specific Fourier coefficient N**, equivalently the fixed shifted-prime structure in `T_{M,K}(N)`. Mean square over target `N` is sufficient for exceptional-set theorems but not for every even `N`.

---

## 5. Decomposing both Lambda factors does not remove the obstruction

[`proved_lemma`] Applying the same Vaughan identity to both factors gives
\[
r_2(N)=\sum_{i,j=1}^4R_{ij}(N),\qquad
R_{ij}(N)=\sum_{n=1}^{N-1}a_i(n)a_j(N-n).
\]
The non-boundary packets have schematic constraints

- Type I / Type I: `q r + q' s=N`;
- Type I / Type II: `q r + m k=N`;
- Type II / Type II:
\[
mk+m'k'=N.
\]

[`refuted`] Replacing both prime weights by divisor convolutions does not make the difficult information disappear. In the II/II piece it moves the problem to cancellation in a four-variable additive equation between products, still with Möbius-derived signed coefficients. Generic divisor bounds count solutions but discard precisely the cancellation needed to reach an `o(N)` error.

Fourier-equivalently, if `A_i(alpha)=sum a_i(n)e(alpha n)`, then
\[
R_{ij}(N)=\int_0^1A_i(\alpha)A_j(\alpha)e(-N\alpha)d\alpha.
\]
Separate `L^2` or supremum bounds for the packets do not by themselves estimate this specified Fourier coefficient sharply enough.

---

## 6. Heath-Brown identity / Type III

[`literature`] A convenient exact modern form of Heath-Brown's identity is **Lemma 3.3, equation (3-3)** of D. H. J. Polymath, arXiv:`1402.0811`:
\[
\Lambda=\sum_{j=1}^K(-1)^{j-1}{K\choose j}
\mu_{\le}^{*j}*1^{*(j-1)}*L
\]
on a dyadic interval `[x,2x]`, with the Möbius factors truncated at `(2x)^{1/K}`. The same paper's **Theorem 1.1** obtains distribution beyond `1/2` for restricted smooth squarefree moduli, and its proof reduces the relevant AP-distribution problem to Type I/II/III estimates.

[`proved_lemma`] Substituting this into one Lambda factor in `r2(N)` creates packets
\[
\sum \gamma(\mathbf m,\mathbf n)\,
\Lambda\!\left(N-\prod m_i\prod n_j\right).
\]
Applying it to both factors produces the generic fixed additive constraint
\[
\prod_i x_i+\prod_j y_j=N.
\]

[`open`] The Type-III terminology does not solve the geometry mismatch. Polymath's deep Type-I/II/III theorems estimate discrepancies averaged over arithmetic-progression moduli. G11 instead needs a pointwise additive correlation for a particular `N`. No theorem located in this investigation converts the former into the latter with sufficient uniform saving.

**Conclusion for Heath-Brown:** more flexible factorization ranges, but no identified route through the fixed-N binary barrier.

---

## 7. A genuinely fixed-shift theorem exists only with extra structure

[`literature` / `conditional`] Matomäki–Merikoski, *Siegel Zeros, Twin Primes, Goldbach's Conjecture, and Primes in Short Intervals*, prove in **Theorems 1.3–1.4** asymptotic formulae for correlations
\[
\sum_{n\le X}\Lambda(n)\Lambda(\pm n+h)
\]
uniformly for large shifts `h=O(X)` in their stated ranges, under the hypothesis of a sufficiently strong real zero of a primitive quadratic Dirichlet `L`-function.

This is useful calibration: fixed-shift Lambda correlations of exactly the relevant general kind can be attacked when an exceptional character supplies strong additional structure. It is not an unconditional theorem that applies to every `N`, so it cannot close G11.

---

## 8. Stress-test ledger

| Issue | Status | Finding |
|---|---|---|
| Hidden averaging | `proved_lemma` / `open` | Modulus averaging in Type I is compatible with fixed `N`; mean square over Goldbach targets is not. |
| Parity / signed information | `open` | `mu` and `c_V` signs are essential; upper-bound sieve / absolute values erase them. Chen's `p+P2` theorem is consistent with the structural limitation but is not a formal equivalence. |
| Uniformity | `open` | Need one estimate uniform in every sufficiently large even `N` and all hard dyadic ranges. Almost-all-shift or averaged-`N` results do not suffice. |
| Sign / positivity | `proved_lemma` | Individual Vaughan pieces have no useful positivity; numerical checks show substantial cancellation among them. |
| Convergence | `proved_lemma` | Vaughan/Heath-Brown decompositions are finite identities; the classical fixed-`N` singular-series tail is absolutely convergent away from finitely many local factors. |
| Prime powers | `proved_lemma` | Non-prime prime-power representations contribute `O(N^{1/2}(log N)^2)=o(N)`. Thus a uniform positive `cN` lower bound for weighted `r2` would eventually imply a true prime+prime representation. |
| Boundary | `proved_lemma` | `R1=O(U log^2 N)=o(N)` for fixed exponent `U=N^theta`, `theta<1`. |
| Finite exceptions | `open` | Any asymptotic proof still needs an explicit threshold and finite verification below it. None is supplied here. |

---

## 9. Sharp unresolved blocker / next theorem to seek

[`open`] The best formulation found is **not** “prove `R4=o(N)`”, because `R4` may itself carry a nonzero main component that cancels with other pieces. A sufficient direct goal is instead
\[
R_4(N)=M_4(N;U,V)+o(N)
\]
uniformly for every sufficiently large even `N`, with an explicit `M4` which, after recombination with the Type-I main terms, yields the Hardy–Littlewood main term `mathfrak S(N)N`.

At packet level this requires signed asymptotics/power-saving errors for
\[
\boxed{
T_{M,K}(N)=
\sum_{m\sim M}\Lambda(m)
\sum_{k\sim K}c_V(k)\Lambda(N-mk)
}
\]
for **all** power-sized hard ranges, with total error `o(N)` after dyadic recombination and with constants uniform in every even `N`.

An equivalent spectral target is to control
\[
\boxed{
\int_{\mathfrak m}A_i(\alpha)A_j(\alpha)e(-N\alpha)d\alpha
}
\]
for every hard packet pair while retaining the carrier `e(-N alpha)` rather than replacing it by absolute values.

[`open`] This fixed-Fourier-coefficient / shifted-product estimate is the exact bottleneck identified by G11.

[`refuted`] No currently located unconditional Vaughan/Heath-Brown Type-I/II/III theorem supplies it merely by matching the words “Type II” or “Type III”.

[`candidate_breakthrough`] **None.**

---

## 10. Literature used

1. **R. C. Vaughan**, “Sommes trigonométriques sur les nombres premiers”, *C. R. Acad. Sci. Paris Sér. A-B* **285** (1977), no. 16, A981–A983, MR 498434. Author publication page: `https://personal.science.psu.edu/rcv4/personal/Publications/publications.html`; author-hosted paper: `https://personal.science.psu.edu/rcv4/personal/Publications/CR77.pdf`.
2. **R. C. Vaughan**, “An elementary method in prime number theory”, *Acta Arithmetica* **37** (1980), 111–115. Metadata confirmed on Vaughan's publication page above.
3. **D. R. Heath-Brown**, “Prime Numbers in Short Intervals and a Generalized Vaughan Identity”, *Canadian Journal of Mathematics* **34**(6) (1982), 1365–1377. DOI `10.4153/CJM-1982-095-9`; `https://doi.org/10.4153/CJM-1982-095-9`.
4. **D. H. J. Polymath**, “New equidistribution estimates of Zhang type”, *Algebra & Number Theory* **8**(9) (2014), 2067–2199. arXiv:`1402.0811`; DOI `10.2140/ant.2014.8.2067`; `https://arxiv.org/abs/1402.0811`. Relevant: Theorem 1.1; Lemma 3.3, eq. (3-3).
5. **H. L. Montgomery and R. C. Vaughan**, “The exceptional set in Goldbach's problem”, *Acta Arithmetica* **27** (1975), 353–370. DOI `10.4064/aa-27-1-353-370`; `https://doi.org/10.4064/aa-27-1-353-370`.
6. **Gautami Bhowmik and Lasse Grimmelt**, “The exceptional set of the Goldbach problem”, arXiv:`2607.27282`, first submitted 2026-07-29, consulted 2026-08-28; `https://arxiv.org/abs/2607.27282`. Relevant current HTML numbering: Proposition 4.1, Lemma 4.2, Theorems 4.3 and 5.1.
7. **Kaisa Matomäki and Jori Merikoski**, “Siegel Zeros, Twin Primes, Goldbach's Conjecture, and Primes in Short Intervals”, *International Mathematics Research Notices* **2023**(23), 20337–20384, published 2023-04-10. arXiv:`2112.11412`; DOI `10.1093/imrn/rnad069`; `https://arxiv.org/abs/2112.11412`. Relevant: Theorems 1.3–1.4.
8. **Jing-Run Chen**, “On the representation of a larger even integer as the sum of a prime and the product of at most two primes”, *Scientia Sinica* **16** (1973), 157–176. DOI `10.1360/YA1973-16-2-157`.
9. Historical Bombieri–Vinogradov anchors used for the Type-I discussion: **E. Bombieri**, “On the large sieve”, *Mathematika* **12** (1965), 201–225; **A. I. Vinogradov**, “The density hypothesis for Dirichlet L-series”, *Izv. Akad. Nauk SSSR Ser. Mat.* **29** (1965), 903–934.

---

## 11. Deliverable status

- Research trace: `outputs/G11/TRACE.md`.
- This conclusion: `outputs/G11/RESULT.md`.
- Durable Local Shell session: `s_8085616b2936bdeeb7579b1f`.
- Goal plan: `e3736a496f5e43878ca0d393b030cd7a`.
- No Lean compilation was run.
- No shared file or another child's output was edited.
- No push was performed.
