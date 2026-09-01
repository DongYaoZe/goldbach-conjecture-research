# G808 TRACE — adversarial failure search in Bado `(1+1.768)`

Date: 2026-09-01
Logical session: `s_c0137bb9ebc28f52d083cbdd`
Authorized project write scope: `outputs/G808/**` only.

## T00 — protocol and task packet

Read `tasks/G808.md` and `00_RESEARCH_PROTOCOL.md` before substantive work. Enforced:

* fixed adversarial even `N` throughout;
* target averaging never substituted for a fixed-target theorem;
* physical Möbius/kappa/sieve signs preserved until positivity/absolute values legitimately erase them;
* no Lean/lake;
* no push;
* finite computations diagnostic only;
* Goldbach remains open absent a complete independently audited proof.

Started durable Local Shell session `s_c0137bb9ebc28f52d083cbdd`, plan id `0ff268e6818041c09452cda6a3fd0808`, and bound LWS child label `goldbach-g808-260901` to that session.

## T01 — source location and maturity

Located the exact author-uploaded preprint:

* Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*;
* ResearchGate publication `412685441`;
* DOI `10.13140/RG.2.2.17384.64003`;
* author upload / document date 2026-08-19;
* current ResearchGate record: `Preprint PDF Available`, `Public Full-text 1`, with the platform warning that preprints/early-stage research may not have been peer reviewed.

The full mathematical text was read from the primary author-uploaded record, not from a sibling summary.

Primary Lichtman source read directly:

* Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522;
* exact interfaces inspected in the arXiv PDF: Proposition 3.1, Lemma 4.1, Lemma 4.3, Proposition 5.2.

No unfinished sibling output was imported as certified mathematics.

## T02 — reconstructed claimed chain

Bado defines `B_a(N)` as the bad semiprime representations `N=p+rq` with primes `r<=q` but `r>q^(a-1)`. The claimed chain is:

1. quote the fixed-target lower threshold `D_{1,2}(N) >= 1.9728 C(N)N/log^2 N`;
2. upper-bound only `B_a(N)`;
3. baseline coefficient `K0(a)=4(2-a-log(a-1))`;
4. use a favorable Buchstab layer with anatomy-dependent modulus level to lower the upper coefficient;
5. for `a=221/125`, prove `K(a)<182658044/92726625<1233/625=1.9728`;
6. infer `B_a<D_{1,2}` and hence one good representation.

The subtraction architecture itself respects fixed target `N`; the residue in the hard congruence is literally the growing target `N`.

## T03 — factor-2 / one-count hostile audit

Checked the map from `p` counted by `D_{1,2}` to the semiprime pair.

* If `Omega(N-p)=2`, the convention `r<=q` makes the prime factor pair unique. There is no factor 2 from swapping `r,q`.
* If `N-p` is prime, writing it as `1*q` is unique.
* Literal exception found: `Omega(1)=0`; when `p=N-1` is prime the definition of `D_{1,2}` includes it, but `1` cannot be written `1*q` with prime `q`. This is at most one count. The final positive asymptotic coefficient gap is much larger than one, so the main theorem can discard it explicitly.

Classification: minor repair, no multiplicity failure.

## T04 — freezing lemma attack

Read Bado Lemma 4.3 line by line. It applies Buchstab to the change from cutoff `ell` to short-interval left endpoint `Y`, then states an upper linear-sieve estimate for `S(A_{ell p},p)` containing a full `1/log N` factor.

Hostile corner:

`L=1/2`, `s=19/96` gives illustrative residual sieve parameter

`(L-2s)/s = 10/19 < 1`.

Therefore that line is not justified by the ordinary linear-sieve regime as written.

Repair developed independently: discard residual sifting and count `rq == N mod ell p` directly. For fixed `r` the congruence fixes one class for `q` mod `ell p`, giving `R(Q/(ell p)+1)`. The short multiplicative intervals have relative width `eta_B=(log N)^(-B)`; two harmonic prime sums contribute two powers of `eta_B`, while only one inverse `eta_B` is lost from the number of intervals. This retains arbitrary logarithmic saving without the unsupported sieve factor.

Classification: explicit proof defect, repairable.

## T05 — Lichtman coefficient-class attack

Bado Proposition 4.5 says its long coefficient is divisor-bounded, then claims "Lemma 4.3 of Lichtman permits truncation" to a polylogarithmically bounded sequence before normalizing to the 1-bounded Proposition 5.2.

Primary Lichtman PDF check:

* Proposition 5.2 states 1-bounded bilinear coefficients and uniform residue `0<|a|<x^(1+epsilon)`.
* Lemma 4.3 only preserves the Siegel--Walfisz property of a divisor-bounded short sequence after a divisor-function truncation.
* Lichtman's proof of Proposition 3.1 explicitly uses Lemma 4.1 first to show the large divisor-tail contributes negligibly, then divides by a polylogarithm, and only then cites Lemma 4.3 for the short sequence's SW property.

Thus Bado's citation is incomplete/wrong literally. The omitted tail mechanism exists in the primary source and is compatible with a fixed number/power of factorization boxes, so no exponent obstruction was found.

Classification: citation/proof omission, repairable.

## T06 — Type-II endpoint attack

Bado Type-II branch allows `epsilon<=nu<=1/3-epsilon` and sets `D1=x^(nu-2epsilon)`.

For `nu<2epsilon`, `D1<1`, so the asserted dyadic factorization `Q1~D1` is not literally meaningful. This is an actual endpoint gap.

The Heath--Brown dichotomy has a free small threshold `eta`; choosing it as a larger fixed multiple of the analytic epsilon moves `nu=O(epsilon)` variables into the small-product alternative. Renaming/shrinking the analytic margins absorbs the changed `N^(O(epsilon))` product.

Classification: repairable endpoint bookkeeping.

## T07 — Appendix A prime-power attack

Bado Appendix A states a passage from Lambda weights to prime indicators for **any discrepancy kernel bounded by 1**. It then counts prime powers by `O(R^(1/2)Q+RQ^(1/2))` and omits the modulus sum.

This abstract lemma is false: an arbitrary bounded kernel may align all modulus terms, giving an unavoidable `sum_d |lambda_d|` factor.

For the actual AP discrepancy kernel, however:

* congruence terms have `d | uv-N`, hence divisor-bounded total modulus multiplicity `N^o(1)`;
* main terms have `sum |lambda_d|/phi(d)` only polylogarithmic for the coefficients in use;
* `R,Q>=N^c`, so prime-power pairs already save a fixed power of `N`.

Dense exponent diagnostics over the advertised transfer region found worst values below 1 (`0.84765625`, `0.880461679...`). These are diagnostic, not an analytic proof.

Classification: false lemma as stated; actual structured application repairable.

## T08 — fixed target / residue audit

Primary Lichtman source confirms the needed uniformity is not a fixed-residue-only theorem:

* Proposition 5.2 has `sup_{0<|a|<x^(1+epsilon)}`;
* Proposition 3.1 likewise has a growing-residue supremum.

Bado's local product block has `x>=N/(log N)^K`; for every fixed eta>0 and sufficiently large N, `N<x^(1+eta)`. Thus literal substitution of the adversarial target `N` is legal at this interface.

No target-average substitute used.

## T09 — Buchstab/sign chronology

Traced Section 5's upper-bound term and subtracted Buchstab layer.

* physical Buchstab subcounts are nonnegative;
* the favorable layer is lower-sieved before being subtracted;
* discrepancy absolute values are applied to remainders, not used to manufacture a main-term sign later;
* no Möbius/lower-sieve sign is reused after positivity erases it.

No fatal sign reversal found.

## T10 — singular series and normalization

Checked Bado's displayed local density `g(p)=1/(p-1)` and `V_N(z)` evaluation against the same `C(N)` normalization used in its quoted total lower threshold. No extra factor 2 appears under `r<=q`; no log-weight mismatch was found in the stated Abel/partial-summation passage after replacing Appendix A by the structured version.

This is a consistency audit only; G808 does not independently certify Runbo Li's theorem.

## T11 — nonuniform o(1) / endpoint order

Read Appendix B. Order of parameters is qualitatively correct:

`a` fixed -> `delta` fixed -> `epsilon` fixed on compact shrunken regions -> `B,A` fixed -> `N->infinity` -> `delta->0`.

The final diagonal band is handled separately. No independent nonuniform-o(1) contradiction found. The only epsilon endpoint issue found is T06.

## T12 — numerical diagnostics

Task-owned `diagnostics.py` uses only `fractions` and `math`. It checks scalar identities and a dense grid. Output is `diagnostics.txt` and is explicitly marked NON-PROOF.

Exact final arithmetic:

* upper `182658044/92726625 = 1.969855410999...`;
* target `1233/625 = 1.9728`;
* gap `1365209/463633125 = 0.002944589000...`.

The diagnostic also verifies the elementary logarithmic inequalities used in the rational comparison and records the hostile freezing value `10/19`.

## T13 — mathematical verdict before freeze

Verdict fixed as **REPAIR**.

Definite defects:

1. Lemma 4.3 residual upper-sieve sentence unsupported in part of the claimed range;
2. Proposition 4.5 miscites Lichtman Lemma 4.3 as a divisor-tail estimate;
3. Appendix A arbitrary-kernel prime-power lemma is false as stated;
4. Type-II split has `D1<1` for a small allowed epsilon endpoint;
5. Lemma 3.1 omits the at-most-one `N-p=1` case.

Each has a local repair that does not obviously change the main coefficient. No fatal factor-2, growing-residue, singular-series, sign-reuse, or final-numerical failure was found.

Therefore Bado `(1+1.768)` remains an unverified candidate breakthrough, not a theorem imported by this project. Goldbach remains OPEN.

## T14 — final integrity operations

After content finalization:

* run `diagnostics.py` and capture `diagnostics.txt`;
* check UTF-8/trailing whitespace;
* `git diff --check -- outputs/G808`;
* scoped Git status for `outputs/G808`;
* Local Shell task-scoped secret scan;
* compute SHA-256 of `RESULT.md` and write `RESULT.sha256`;
* set `RESULT.md` read-only;
* recompute hash and verify sidecar/read-only state;
* complete LWS child `goldbach-g808-260901` using the frozen RESULT hash;
* finish the durable logical session/plan.

Exact closeout outputs are appended after those operations.

### T14 closeout record

Pre-freeze/freeze gates passed:

* trailing-whitespace scan: PASS;
* scoped `git diff --check -- outputs/G808`: clean;
* scoped Git status: only `?? outputs/G808/`;
* task-scoped Local Shell secret scan: zero findings before freeze;
* frozen RESULT SHA-256: `50badacfbd3087acf7d1dfa2c612b591abfee07ca4ad923e6d5c920f2236e5a1`;
* `RESULT.sha256` records the same digest;
* post-freeze rehash matched exactly;
* `RESULT.md` attributes: `ReadOnly, Archive`.

The final secret scan and durable child completion follow after this TRACE append. `RESULT.md` is not modified after freeze.

Final closeout:

* post-append Local Shell secret scan: zero findings;
* LWS `child-complete goldbach-g808-260901` returned `status=completed`;
* completion ref: `sha256:50badacfbd3087acf7d1dfa2c612b591abfee07ca4ad923e6d5c920f2236e5a1`.
