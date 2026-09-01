# G818 TRACE — unrestricted Ω(r)=7 rebuild and hard-modulus Irving audit

Date: 2026-09-01
Session: `s_534d1c69684cc814f5ce8b28`

## 0. Task and protocol

Read first:

- `tasks/G818.md`, SHA-256 `5919e8cf190546c7278121033d567bdd60e901714022e478aaf5a9eedd710489`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Task objective: rebuild G775's unrestricted squarefree `Ω(r)=7` U1 equality extension **without assuming G721's missing Irving interface**, incorporating any actually proved hard-modulus separation, canonical scale partition, subpower prime factors, one-count and scale entropy; return either a certified beta range or a blocking cell.

Guardrails followed:

- fixed adversarial even `N` throughout;
- no target average;
- no Lean/lake;
- no push;
- all G818 writes only under `outputs/G818/`;
- provisional sibling work not promoted as evidence.

---

## 1. Initial parent reconstruction

Read:

- G775 RESULT — `4cccbb22bc7ab27fb5b7932af30e2865084793de836b971b8602ebba32d5c329`;
- G721 RESULT;
- G747 RESULT — `aeb72105248476edf0e7797958b521a4145756a0c97fca6692184ef8b71fa371`;
- G482 RESULT — `282cf9c1ddd9a51c9baae911e9cb4a4c4ba21cc9c8f938a0956425f8d267cc34`;
- G720 RESULT — `ef1308095a32a1b2b6a8fa9cad88e1d7b40ce2a25137410e8d84e10275494248`;
- G529 RESULT — `d43d10e76f39a1ee8682da9e005960b54852c26732f836f9f200284bd52a1f26`;
- hostile Route301 — `a4ab7bbfc7d9932fccb6975177ac4d176247ec023b1a7c6227792cc0123ebf38`.

Immediate finding:

- G775's *internal-scale* argument is plausibly independent of G721's defect.
- G775's *Irving attachment* is not: it explicitly imports the G721 hard-modulus separation.
- G747 already identifies that import as a blocking interface issue.

Therefore split G818 into two independent questions:

1. Is the unrestricted seven-prime canonical partition itself correct uniformly, including `N^{o(1)}` residual primes?
2. Is there now a **frozen, proved equality-specific** mechanism that makes the exact Irving-facing coefficient independent of the running hard modulus `n`, or otherwise proves a weighted Irving theorem?

---

## 2. Canonical Ω=7 partition rebuilt independently

For squarefree `r` with `Ω(r)=7`, write uniquely

`r = pi_1 ... pi_7`, `pi_1 < ... < pi_7`.

Set `k_j=floor(log_2 pi_j)`.

This is an exact one-count coordinate system even if several primes lie in the same dyadic interval; the strict prime ordering prevents permutation multiplicity.

Because `r~R`,

`k_1+...+k_7 = log_2 R + O(1)`.

The number of 7-tuples of nonnegative integers with a prescribed total `S=O(log N)` is `O(S^6)`, hence

`# canonical cells = O((log N)^6)`.

No condition `k_j >> log N` was used. Thus cells with `pi_j=N^{o(1)}` are included automatically.

Key structural point: after fixing one cell, compress the residual back to the aggregate coefficient in `r~R`. The Irving lengths depend on `R`, not the seven individual dyadic lengths. Thus the internal prime scales do not alter the conditional power ledger.

This part of G775 survives.

---

## 3. Equality packet and chronology

From G720/G562/G529, the exact pre-positive equality packet has schematic shape

`(1/H) sum_h c_h sum_{n~P} eta_n sum_{r~R} mu(r) sum_{p~G prime}`

`    Gamma_{n,h}(r,p) e_n(-Nh inv(rp)) e(Nh/(rpn))`,

with the exact one-count/smooth/gcd/target-conditioned physical data retained.

Frozen equality typing used later is

`alpha_n(h,r,p)=c_h mu(r) w_n(h,r,p)`.

Important chronology distinction:

- G529 supplies the algebraic hard-`n` Vaughan reassembly: the grouped hard variable can be rebuilt as genuine `Lambda(n)` plus a fixed-power-negligible safe piece.
- This removes the artificial *outer* hard-prime coefficient `eta_n`.
- It does **not** prove that the remaining *inner* physical coefficient `w_n(h,r,p)` is independent of `n`.

This distinction is central to the G818 verdict.

---

## 4. Primary Irving theorem check

Read the primary cached TeX directly:

`outputs/G483/sources/irving-src/kloost_paper2.tex`

SHA-256 `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Relevant source chronology:

- §3 starts with fixed bounded sequences `alpha_l,beta_m` and
  `W_{a,q}=sum alpha_l beta_m e(a inv(lm)/q)`.
- Lemma 3.2 is the fixed-positive-`a` average
  `sum_{q~Q}|W_{a,q}|`.
- In the proof, for fixed `l`, Cauchy is taken over the modulus `q`; after opening the `m`-square, the fixed product `beta_{m1} conjugate(beta_{m2})` is outside the `q` reciprocal sum.
- Type I has long coefficient literally `1` before source-safe partial summation.
- Irving later applies Vaughan to `Lambda` and absorbs divisor-function coefficient envelopes into the usual epsilon factor.

Therefore the proof does **not** accept an arbitrary coefficient `gamma_{q,l,m}` moving with the averaged modulus.

Rechecked G482: its useful proof-level extension to a bounded joint pair mask `gamma_{l,m}` remains valid precisely because `gamma` is independent of the theorem modulus. It does not repair `gamma_{q,l,m}`.

Fresh current-status check on arXiv on 2026-09-01:

- arXiv:1301.6372 remains the live record;
- current record says v2, last revised 2013-01-29;
- no withdrawal marker surfaced.

Thus the issue is theorem attachment, not source disappearance/correction.

---

## 5. Search for a newer frozen hard-modulus separation

Inspected nearby task wave. At first G815/G816/G817 had task packets but no completed outputs. G815 and G816 are exactly the direct repair tasks:

- G815: projective hard-modulus separation for G721;
- G816: weighted Irving theorem for the moving coefficient array.

A tempting completed result was G776, which claimed a polylog projective decomposition for a related physical Stage-B Gram after exact on-shell phase collapse. I read it and isolated the potentially reusable smooth tensor lemma.

However, while G818 was running, G813 completed and became frozen read-only with sidecar hash:

G813 RESULT SHA-256
`d2672bddf56e7ceb2eb3830899939c18080182d1fc3a1bf1f917c044d73d77d8`.

G813 is a hostile audit of G776 and its verdict is negative for promotion:

- reciprocal hard-`n` phase collapse: PASS;
- genuinely smooth tensor factors: PASS in their true scope;
- complete physical moving `w_n` has polylog projective rank: OPEN;
- hard-prime-dependent one-count/support/target-conditioned family: still unseparated;
- hence G776 does not provide the frozen equality-specific separation G818 needs.

G813 explicitly points back to the same G747 modulus-independence guardrail.

At freeze time G815/G816 still do not provide frozen RESULTs, so G818 cannot use them.

This resolved the main fork: **do not promote G775; construct a blocking cell instead.**

---

## 6. Why the unrestricted selector cannot repair the interface

For one canonical seven-prime cell `C`, multiplying by

`1_C(r) 1_{Omega(r)=7} 1_{r squarefree}`

is harmless and independent of `n`.

But the exact coefficient becomes only

`1_C(r) w_n(h,r,p)`.

An `n`-independent residual selector does not imply that this product is `n`-independent.

After giant-prime Vaughan, a Type-II theorem-facing object has the form

`sum_{n~P} | sum_{l,m} gamma_{n,h,C}(l,m) e_n(a inv(lm)) |`.

If `gamma` were independent of `n`, G482 + Irving would attach after the usual grouping. With the exact moving coefficient, Cauchy creates

`gamma_{n,h,C}(l,m1) conjugate(gamma_{n,h,C}(l,m2))`

inside the reciprocal `n`-sum. No frozen theorem controls that weighted family with the required power.

Canonical scale partitioning simply produces `O(L^6)` copies of this same problem.

---

## 7. Conditional exponent envelope replay

Even though the theorem attachment fails, replayed the exact G721/G775 powers to determine what range would survive if the interface were repaired.

Definitions:

`lambda=2 beta-1`, `nu=3/2-2 beta`, `lambda+nu=1/2`.

### Type II

Let the smaller synthetic Vaughan factor have exponent `delta`, with

`eta <= delta <= nu/2`.

Then `theta=lambda+delta`, and

`E1=beta+1/4+theta/2`,

`E2=beta/2+3/4-theta/4`.

Exact margins:

`1-E1=(nu-theta)/2`,

`1-E2=(theta-lambda)/4=delta/4`.

The availability inequality is

`nu/2-lambda = 7/4 - 3 beta >0`

throughout `beta<7/12`.

### Type I

For `d<=N^eta`, group `l=rd`. Then

`E_I <= 3 beta/2 + lambda + eta = 7 beta/2 - 1 + eta`.

Thus every compact `KSubset(9/16,4/7)` admits a fixed positive `eta` with fixed-power Type-I and Type-II margins.

At `beta>4/7`, even `eta->0` leaves excess

`E_I-1=(7 beta-4)/2>0`.

At `beta=4/7`, every fixed `eta>0` is supercritical, so a separate log/subpower Vaughan argument is needed.

Conclusion: the **conditional envelope** remains `KSubset(9/16,4/7)` and is uniform across every internal seven-prime scale cell.

---

## 8. Explicit interior blocking cell

Chose

`beta=17/30`.

Then exactly:

`lambda=2/15`, `nu=11/30`, `H=N^(1/15)`, `R=N^(2/15)`, `G=N^(11/30)`.

Choose a completely balanced positive-power residual cell

`pi_j ~ N^(2/105)`, `j=1,...,7`.

Thus no subpower prime is involved.

Take `eta=1/120`.

Exact margins computed symbolically:

- Type-II first branch worst margin `1/40`;
- Type-II second branch worst margin `1/480`;
- Type-I margin `1/120`;
- proper-power exponent `53/60`.

Wrote `outputs/G818/CHECKER.py` using `fractions.Fraction` and ran it. Persisted output in `CHECKER.txt`; final line:

`G818 rational diagnostics: PASS`.

Therefore this is a clean blocker: all ordinary power inequalities are favorable, residual primes are balanced positive powers, and scale entropy is irrelevant, yet Irving cannot be invoked because the exact theorem-facing coefficient still moves with `n`.

---

## 9. Endpoint comparison with G772

Read G772 earlier in the audit. It is not imported positively.

Reason:

- G772 is a candidate endpoint calculation for a prescribed-seven-window residual packet;
- it remains conditional on the G721 interface;
- its endpoint log ledger explicitly uses the prescribed seven prime-window density.

The unrestricted `Omega(r)=7` canonical decomposition controls arbitrary internal scales but gives a polylogarithmic **number of cells**. That is not the same as seven fixed density gains. Therefore no legal path was found from G772 to an unrestricted `beta=4/7` theorem.

G818 leaves the endpoint open rather than guessing a density ledger.

---

## 10. Final conclusion reached

The G818 answer is intentionally asymmetric:

### Proven here

- unrestricted squarefree seven-prime one-count partition;
- `O((log N)^6)` scale entropy;
- subpower residual factors included uniformly;
- internal scales do not affect the conditional Irving exponents after aggregate-r compression;
- conditional range remains every compact `KSubset(9/16,4/7)`;
- explicit balanced blocking cell at `beta=17/30`;
- exact source reason Irving cannot currently attach to the moving physical coefficient.

### Not proved / not promoted

- no legal projective separation of the complete equality `w_n`;
- no weighted Irving theorem accepting the exact moving array;
- no unconditional unrestricted `Omega(r)=7` deletion range from this route;
- no unrestricted `beta=4/7` endpoint;
- no Goldbach proof.

Final mathematical verdict:

`BLOCKING CELL; G775 cannot be promoted through the present Irving interface.`

Goldbach remains OPEN.

---

## Final freeze / validation

- Exact-rational checker rerun: `G818 rational diagnostics: PASS`.
- Text hygiene check: UTF-8/LF, no disallowed control characters or trailing whitespace.
- `git diff --check -- outputs/G818 tasks/G818.md`: PASS.
- Task scope: this child wrote only under `outputs/G818/`; `tasks/G818.md` was not modified.
- Local Shell secret scan over `outputs/G818/**/*`: zero findings before freeze.
- Final `RESULT.md` SHA-256: `2ae7f5193d800badd6132d4a39e58b899e73d06c9f0031e0d19a399215e1c709`.
- `RESULT.sha256` uses standard `sha256sum`-style format and matches a post-freeze recomputation.
- `RESULT.md` Windows read-only attribute verified `True`; RESULT is not modified after this checkpoint.
- Durable completion reference: `sha256:2ae7f5193d800badd6132d4a39e58b899e73d06c9f0031e0d19a399215e1c709`.

## Durable completion receipt

LWS `child-complete` succeeded for `goldbach-g818-260901` with status `completed` and completion reference

`sha256:2ae7f5193d800badd6132d4a39e58b899e73d06c9f0031e0d19a399215e1c709`.
