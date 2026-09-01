# G808 RESULT — adversarial failure search in Bado `(1+1.768)`

Date: 2026-09-01
Task: G808
Verdict: **REPAIR**
Claim status: the Bado theorem remains **candidate_breakthrough / unverified preprint mathematics**. It is **not established by G808**.
Global status: **Goldbach remains OPEN.**

## 1. Executive conclusion

I tried deliberately to break Idriss Olivier Bado's 19-Aug-2026 preprint *Restricted almost-prime representations in the binary Goldbach problem*, which claims Proposition `(1+1.768)` for every sufficiently large even target `N`.

The hostile search found **three definite defects in the written proof and one endpoint bookkeeping defect**. None of the four presently gives a fatal counterexample to the claimed theorem, because each has a plausible local repair that does not change the advertised coefficient. Therefore the correct audit outcome is **REPAIR**, not PASS and not FAIL.

The most important distinction is:

* **as written**, several steps are false or unsupported;
* **after local repairs**, I found no contradiction in the fixed-`N` architecture, sign chronology, one-count, singular-series normalization, or final rational inequality;
* G808 does **not** supply a replacement complete proof of every analytic estimate, so the result must not be promoted to verified literature or a proved theorem.

The exact final arithmetic in the preprint has a nonzero safety gap:

`182658044/92726625 = 1.969855410999... < 1233/625 = 1.9728`,

with exact difference

`1365209/463633125 = 0.002944589000...`.

Thus a tiny rounding error is not the issue. Any fatal defect must invalidate an analytic or combinatorial transfer, not merely perturb the final decimal.

## 2. Primary sources actually inspected

### Bado 2026

Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, ResearchGate publication `412685441`, DOI `10.13140/RG.2.2.17384.64003`, author upload dated 2026-08-19.

Primary landing/full-text record:
`https://www.researchgate.net/publication/412685441_Restricted_almost-prime_representations_in_the_binary_Goldbach_problem`

The current page labels it `Preprint PDF Available`, says `Public Full-text 1`, and warns that preprints/early-stage work may not have been peer reviewed. The mathematical passages used below were read directly from the author-uploaded full text indexed on that page, especially Lemma 4.3, Proposition 4.5, Sections 5--7, Appendix A, Appendix B, and Appendix D.

### Lichtman

Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:`2309.08522`.

Primary source:
`https://arxiv.org/abs/2309.08522` and its arXiv PDF.

The exact source interfaces checked were Proposition 3.1, Lemma 4.1, Lemma 4.3, and Proposition 5.2. In particular, Proposition 5.2 is uniform in a residue satisfying `0<|a|<x^(1+epsilon)`, and its bilinear coefficient sequences are stated 1-bounded; Lichtman's proof of Proposition 3.1 explicitly first removes the divisor-function tail using Lemma 4.1 and only then invokes Lemma 4.3 to preserve the Siegel--Walfisz property of the short coefficient.

No sibling mathematical output is treated as a certified positive theorem in this result. Earlier project notes were used only to locate the audit target and candidate failure modes.

## 3. Defect F1 — Bado Lemma 4.3 uses an unjustified full linear-sieve factor

Bado's Lemma 4.3 freezes a moving Buchstab cutoff `ell` to the left endpoint `Y` of a very short multiplicative interval. Buchstab gives

`S(A_ell,Y)-S(A_ell,ell) = sum_{Y<=p<ell} S(A_{ell p},p)`.

The paper then says that an upper-bound linear sieve gives, uniformly,

`S(A_{ell p},p) << X / ((ell-1)(p-1) log N)`

up to fixed logarithmic powers.

That displayed `1/log N` sieve factor is **not justified uniformly by the proof as written**. At the hostile corner `L=1/2`, `s=19/96`, a naive residual level after fixing two primes of size `N^s` gives the illustrative sieve parameter

`u=(L-2s)/s = 10/19 < 1`.

One cannot simply appeal to the ordinary dimension-one upper-sieve main factor at the advertised full strength without stating a legal residual level and verifying its sieve parameter.

### Why this is REPAIR rather than FAIL

The freezing lemma does not actually need the extra `1/log N`. One can discard the residual sifting condition and count the congruence directly. On a dyadic prime-pair block `r~R`, `q~Q`, for fixed distinct primes `ell,p` coprime to `N`, the condition

`rq == N (mod ell p)`

fixes one residue class for `q` after `r` is fixed. Forgetting primality gives

`# {(r,q): rq==N mod ell p} << R(Q/(ell p)+1)`.

In the present ranges `Q` is a fixed positive power of `N` and `ell p <= N^(19/48+o(1))`, so the `+R` term is harmless after the same short-interval summation. The two harmonic prime sums over one interval each contribute approximately `eta_B/log Y`, while the number of intervals is `O(eta_B^{-1})`, with `eta_B=(log N)^(-B)`. Hence the total freezing error remains

`X (log N)^(-B+O(1))`

without using the unsupported residual-sieve factor. Lambda weights introduce only fixed logarithmic powers.

So the **proof sentence is wrong**, but the lemma has a straightforward congruence-count repair. The repair should be written explicitly in any revision.

Classification: **proved defect in exposition/proof; locally repairable**.

## 4. Defect F2 — Proposition 4.5 cites the wrong Lichtman lemma for divisor-tail truncation

In the Type-II branch of Bado Proposition 4.5, after the double Heath--Brown decomposition the long coefficient satisfies

`|beta_v| << tau(v)^C`.

Bado then states that "Lemma 4.3 of Lichtman permits truncation" to `|beta_v| <= (log x)^C1`, after which division reduces to the 1-bounded form of Lichtman Proposition 5.2.

This attribution is **false literally**. Lichtman's Lemma 4.3 says that truncating a divisor-bounded **Siegel--Walfisz short coefficient** by `1_{tau(n)<=(log x)^C}` preserves its Siegel--Walfisz property. It does not by itself show that the large values of a different long coefficient make a negligible contribution.

Lichtman's own proof of Proposition 3.1 shows the missing two-step argument:

1. Lemma 4.1 bounds the set/contribution for which `max(|alpha_n|,|beta_m|)>(log x)^C`;
2. after discarding that tail, divide by a logarithmic factor to make the sequences 1-bounded;
3. Lemma 4.3 is then used only to retain the Siegel--Walfisz condition on the truncated short sequence.

Thus Bado has compressed two distinct facts into a citation to the second one.

For the factorized modulus in Proposition 4.5, the same divisor-tail mechanism is compatible with the fixed-power number of dyadic/factorization pieces; these cost logarithmic/divisor powers that can be absorbed by increasing the requested `A`. I found no sign that this repair changes the exponent inequalities or the main coefficient.

Classification: **proved miscitation / missing tail argument; locally repairable**.

## 5. Defect F3 — Appendix A states a false prime-power removal lemma for an arbitrary bounded kernel

Appendix A begins with an abstract statement: let `E(u,v;d)` be **any** discrepancy kernel bounded in absolute value by 1, and suppose a logarithmically strong `Lambda(r)Lambda(q)` estimate holds after summing against `lambda_d`. It then removes prime powers and bounds all terms containing at least one prime power by

`O(R^(1/2) Q + R Q^(1/2)) (log N)^O(1)`.

As an assertion for an **arbitrary bounded kernel**, this is false: after replacing a prime variable by a prime power there is still a sum over `d`. A bounded kernel can be chosen with the same sign for every modulus, so a factor comparable to `sum_d |lambda_d|` cannot simply disappear.

This is the cleanest literal false statement found by G808.

### Why the actual Proposition 4.5 application is still repairable

The kernel actually needed is not arbitrary. It is the arithmetic-progression discrepancy

`E(u,v;d) = 1_{uv==N mod d} - 1_{(uv,d)=1}/phi(d)`

(or its factorized-modulus version).

For a fixed pair `(u,v)`, the congruence part only receives moduli dividing `uv-N`; with divisor-bounded sieve coefficients its absolute modulus sum is `N^o(1)`. The main-term part has

`sum_{d<=D} |lambda_d|/phi(d) <= (log N)^O(1)`

for the divisor-bounded/well-factorable coefficients in use. Therefore the true prime-power contribution is the displayed pair count times at most `N^o(1)` or polylogarithmic factors.

Since `R,Q >= N^c` on every relevant block,

`R^(1/2)Q + RQ^(1/2) = RQ * O(N^(-c/2))`,

which is smaller than `RQ/(log N)^A` for every fixed `A` after `N` is large. The dense diagnostic also checked the stronger exponent forms occurring after the anatomy-dependent level: the worst sampled exponents were `0.84765625` and `0.880461679...`, both strictly below 1.

So Appendix A must be rewritten with the **actual AP discrepancy structure**; the stated arbitrary-kernel lemma cannot be imported.

Classification: **proved false lemma as stated; actual application has a direct structural repair**.

## 6. Defect F4 — a small Type-II endpoint makes the prescribed first modulus factor < 1

In Proposition 4.5's Type-II branch the isolated factor has length `A=N^nu` with

`epsilon <= nu <= 1/3-epsilon`,

and the proof prescribes

`D1 = x^(nu-2epsilon)`.

For `epsilon <= nu < 2epsilon`, this gives `D1<1`, so a dyadic modulus `Q1~D1` and a well-factorability split into factors of levels at least 1 are not literally defined as claimed.

This is an endpoint bookkeeping gap, not an exponent obstruction. The preceding Heath--Brown dichotomy has a freely chosen small threshold `eta`. Re-run it with `eta=C epsilon` (for example `3epsilon` after renaming margins): variables below that threshold are absorbed into the small product in the two-large-variable alternative, while a genuine Type-II variable then has `nu` safely larger than `2epsilon`. The resulting `N^(O(epsilon))` enlargement of the small product can be absorbed by choosing the analytic epsilon margins in the correct order.

Classification: **proved endpoint gap; locally repairable by reparameterization**.

## 7. One-count and ordered-pair audit

No missing factor 2 was found.

For `Omega(N-p)=2`, unique factorization with the convention `r<=q` gives exactly one ordered semiprime factor pair for each `p`, including the square case `r=q`. Thus the bad semiprime count is compared to the same `p`-count appearing in `D_{1,2}`; there is no second copy from interchanging the factors.

There is, however, one literal omission in Bado Lemma 3.1: `Omega(1)=0`, so if `N-1` is prime then `p=N-1` is counted by the definition `Omega(N-p)<=2`, while the proof's sentence "either prime or equal to rq" omits `N-p=1`. That single representation cannot be written as `1*q` with `q` prime.

This does **not** threaten the final theorem if the analytic coefficient inequality is valid, because the final gap gives `D_{1,2}(N)-B_a(N) >> C(N)N/log^2 N`, hence eventually much larger than 1. The corrected bridge should simply remove the at-most-one `N-p=1` case before concluding.

Classification: **minor one-count repair, no factor-2 failure**.

## 8. Fixed-versus-growing residue and source uniformity

The obvious fixed-residue trap was not found at the Lichtman interface actually used.

Lichtman Proposition 5.2 contains a supremum over residues `0<|a|<x^(1+epsilon)`. Bado works on local product blocks `x~rq` with `x>=N/(log N)^K`; hence for every fixed positive margin `eta`, eventually `N<x^(1+eta)`. This permits the adversarial Goldbach target itself to be used as the residue.

Lichtman Proposition 3.1 is likewise stated with a supremum over the growing residue range. Thus G808 found no illegal substitution of a theorem whose implied constant is allowed to depend on a fixed residue.

Classification: **no failure found**.

## 9. Buchstab domains, lower-sieve signs, and sign chronology

I traced the relevant structure in Sections 4--5:

* the initial bad-count term is upper-sieved;
* Buchstab extraction produces nonnegative physical subcounts;
* the favorable Buchstab layer is estimated from below using the modified lower-sieve weight;
* these lower bounds are subtracted from the upper bound;
* discrepancy estimates are normed/absolute-valued only after the physical combinatorial sign has been fixed.

I found no place where a sign erased by an absolute value is later recreated as a favorable negative main term. The correction `Delta(L)` lowers the bad-count upper coefficient for the correct physical reason.

The lower-sieve function is used only where its sieve parameter is above the lower-sieve threshold after the stated `sigma(L)` restriction. The separate flaw in the freezing lemma is an **upper-sieve justification** issue and was handled in F1; it does not reverse the Buchstab sign.

Classification: **no sign-reuse or Buchstab-domain failure found after the F1 repair**.

## 10. Singular series and normalization

Bado defines

`C(N)=prod_{p>2}(1-1/(p-1)^2) prod_{p|N,p>2}(p-1)/(p-2)`,

and the Goldbach local density is `g(p)=1/(p-1)` for odd `p` not dividing `N`, giving

`V_N(z)=(2 e^{-gamma}+o(1)) C(N)/log z`.

The bad-count coefficient and the quoted `D_{1,2}` lower threshold are both expressed against `C(N)N/log^2 N`. Tracking the convention `r<=q` does not introduce an additional factor 2. I found no singular-series mismatch or log-weight normalization mismatch that would erase the final `0.002944589...` gap.

This statement is an adversarial consistency check, not an independent re-proof of Runbo Li's published lower bound.

Classification: **no mismatch found**.

## 11. Nonuniform `o(1)` and endpoints

Appendix B uses the correct qualitative order of limits: fix `a`, then an endpoint width `delta`; choose an analytic margin `epsilon` after removing endpoint bands; choose the freezing exponent `B` and distribution saving `A`; let `N->infinity`; only then let `delta->0`.

That order avoids using an `o(1)` uniformly on a region that is simultaneously collapsing onto a forbidden endpoint. The diagonal `rho=1/2` is separately discarded with an `O(delta)` contribution before `delta->0`.

G808 did find the small factorization endpoint F4 above, but after reparameterizing that split I found no independent nonuniform-`o(1)` contradiction.

Classification: **no fatal nonuniformity found; one repairable epsilon bookkeeping gap**.

## 12. Exact numerical check

The task-owned script `diagnostics.py` and output `diagnostics.txt` are finite/dense diagnostics only. They verify, among other scalar checks:

* exact final coefficient `182658044/92726625`;
* exact target `1233/625`;
* exact positive gap `1365209/463633125`;
* the elementary logarithmic inequalities used in the rational rectangles;
* sampled exponent margins for the AP-specific prime-power repair;
* the hostile freezing-corner value `10/19`.

These computations do not prove the distribution propositions or Goldbach.

## 13. Required failure-mode matrix

| Failure mode requested by G808 | Verdict |
|---|---|
| missing factor 2 | no failure found |
| ordered-pair multiplicity | unique under `r<=q`; no failure; one `N-p=1` exception needs removal |
| wrong Buchstab domain | no fatal failure found |
| fixed-vs-growing residue | Lichtman interface is uniform enough; no failure |
| nonuniform `o(1)` | no fatal failure found after endpoint order; F4 needs repair |
| illegal lower-sieve use | no sign/domain failure found; F1 is instead an unsupported upper-sieve step |
| sign reversal / sign recreation | no failure found |
| unsupported well-factorability | no intrinsic failure found; F2 is an incomplete divisor-tail reduction before applying the 1-bounded theorem |
| endpoint gap | **yes, F4**, repairable |
| singular-series mismatch | no failure found |
| prime-power passage | **Appendix A false as stated**, but AP-specific application repairable |

## 14. Final classification

**REPAIR.** The preprint cannot be treated as proved **as written**. At minimum a corrected version must:

1. replace the invalid residual linear-sieve sentence in Lemma 4.3 by an explicit short-interval congruence-count estimate;
2. replace the citation "Lichtman Lemma 4.3 permits truncation" by the full divisor-tail reduction (Lichtman Lemma 4.1 plus Lemma 4.3, with the factorized-modulus bookkeeping stated);
3. rewrite Appendix A for the actual arithmetic-progression discrepancy kernel rather than an arbitrary bounded kernel;
4. repair the `D1<1` Type-II epsilon endpoint;
5. remove the possible `N-p=1` exceptional count in Lemma 3.1.

After those repairs, G808 found **no adversarial contradiction** in the headline `(1+1.768)` coefficient chain. But G808 has not reproduced every analytic cell at proof-level completeness, and the source is a fresh author-uploaded preprint. Consequently the theorem remains a **high-priority candidate breakthrough, not verified mathematics**.

**Goldbach remains OPEN.**
