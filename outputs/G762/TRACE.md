# G762 TRACE — parity-sensitive signed perturbation of Li–Liu

Date: 2026-09-01
Durable task label: `goldbach-g762-260901`
Logical session: `s_710eb0222824898cc52efe5c`

## 0. Protocol / durable setup

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G762.md` before substantive work.
- Started a new Local Shell durable logical session in Goal mode and bound it to `goldbach-g762-260901` with LWS.
- Goal plan steps: read primary material; analyze the parity perturbation; write child-only artifacts; verify/freeze/hash; durable-complete.
- No Lean/lake. No push. Writes confined to `outputs/G762`.
- Fixed adversarial even `N` throughout the mathematical argument. No target average is used.

## 1. Planning context and source genealogy

Read nearby Wave33 task packets only as planning context, especially G751/G759/G760/G761/G763–G771. No unfinished sibling RESULT/TRACE was promoted as evidence.

Read frozen/hash-validated `outputs/G745/TRACE.md` and `RESULT.sha256` only as corroborating provenance. G745 had independently preserved the current Li–Liu v2 source; this did not replace direct primary-source inspection for G762.

## 2. Primary source audit

Primary source inspected directly:

Jiamin Li and Jianya Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224v2 (2026).

Current v2 primary TeX preserved in the workspace at

`outputs/G745/sources/li_liu_src/1+1.9v2.tex`

was independently hashed during G762:

`819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.

Important source anchors in that TeX:

- line ~855: Proposition 4.1 / `Goldbachbasic`;
- line ~906: Proposition 4.2 / `Goldbachbig`;
- line ~1023: Proposition 4.3 / `Goldbachweight1`;
- line ~2327: final `0.00172` numerical calculation.

The arXiv current page/PDF were also checked directly on 2026-09-01; current v2 was present and no withdrawal marker was observed.

## 3. Source-local weight inconsistency found

A direct comparison of Proposition 4.1, its displayed proof weight, its case analysis, and the later `Goldbachw1` revealed a local typo in v2:

- Proposition 4.1 subtracts the `P^-(n)>=N^tau, Omega(n)>=2` count.
- The displayed `w(n)` inside the proof writes `Omega(n)=2` in that subtraction.
- The immediately following Case 3 computes the subtraction as present also for `Omega(n)>=3`.
- The later fundamental inequality `Goldbachw1` again uses `Omega(n)>=2`.

Therefore the intended pointwise weight for G762 is taken from the proposition statement plus case analysis, not the isolated `=2` display. In the unconditional `(1+1.9)` regime `tau>1/3`, the `Omega>=3, P^->=N^tau` set is empty, so the typo does not alter the theorem's actual unconditional support, but it matters for an exact reconstruction and is recorded in RESULT.

## 4. Exact branch algebra derived

For a source scale `c<tau`, define the corrected Proposition-4.1 weight `w_c`.

The source case analysis gives exact accepted support:

- prime complement `n=q`;
- semiprime complement `n=rq` with primes `N^c<=r<N^tau` and `q>eps N^(1-tau)`.

Under the source hypotheses, accepted semiprimes have distinct prime factors. The admissibility condition has `r<=q^(a-1)` with `a<2`; if `r=q>1`, this would force `r<=r^(a-1)`, impossible. Hence physical `mu(n)` equals `+1` on the semiprime branch and `-1` on the prime branch.

Defined

`W_c = sum_A w_c = P + S_c`

and the sign-preserving physical Möbius functional

`M_c = sum_A mu(n) w_c = -P + S_c`.

Exact inversion:

`P=(W_c-M_c)/2`, `S_c=(W_c+M_c)/2`.

No absolute value, Cauchy, or positive norm is used before introducing `M_c`.

## 5. Residual Liouville formulation

On accepted support define canonical residual factor

- `r_c=1` on the prime branch;
- `r_c=P^-(n)=r` on the accepted semiprime branch.

Then `lambda(r_c)=+1` vs `-1`, and `lambda(r_c)=-mu(n)` on this support.

Thus the exact selectors are

`prime = w_c(1-mu(n))/2 = w_c(1+lambda(r_c))/2`,

`semi  = w_c(1+mu(n))/2 = w_c(1-lambda(r_c))/2`.

This directly answers the task's request to test a residual-factor parity sign.

## 6. One-parameter perturbation

For `0<=theta<=1`, derived

`w_{c,theta}=w_c[(1+theta)/2 + (theta-1)mu(n)/2]`.

Pointwise coefficients:

- prime: 1;
- accepted semiprime: theta;
- outside support: 0.

Therefore

`W_{c,theta}=P+theta S_c=((1+theta)/2)W_c+((theta-1)/2)M_c`.

At `theta=0` the semiprime branch cancels exactly. For every strict shrinkage `theta<1`, a negative coefficient multiplies `M_c`, exposing the exact new upper-bound problem.

## 7. Propagation through Proposition 4.2 / 4.3

Inspected Proposition 4.2 proof line by line. Its first two inequalities are separately the Proposition-4.1 accepted weights at `c=kappa` and `c=sigma`, then all subsequent work is Buchstab algebra, trivial `O(N^(1-kappa))` boundary estimates, and nonnegative deletions.

Therefore the proof can be replayed with `W_kappa+W_sigma` on the left rather than replacing each `W` immediately by `D`.

Proposition 4.3 applies Proposition 4.2 at

- `(kappa,sigma)=(alpha,1/3)`;
- `(kappa,sigma)=(beta,gamma)`.

Accordingly defined

`mathcal W=W_alpha+W_{1/3}+W_beta+W_gamma`,

`mathcal M=M_alpha+M_{1/3}+M_beta+M_gamma`.

Exact branch identity:

`mathcal W-mathcal M=8P`.

Replaying the source proof gives

`mathcal W >= F_G - O(N^(1-alpha))`,

where

`F_G=3G1+G2-4G3-G4-G5+G6+G7-2G8-G9-G10-G11-G12`.

The source's Section 5 term estimates are estimates of these same `G_j`; the final numerical calculation gives the positive `0.00172 C(N)N/log^2N` margin after asymptotic errors are absorbed.

This yields the exact signed theorem interface

`8P >= F_G - mathcal M - O(N^(1-alpha))`.

A fixed-target estimate

`mathcal M <= (0.00172-eta) C(N)N/log^2N`

for some fixed `eta>0` would imply a Goldbach representation. No such estimate is proved in G762.

## 8. Exact no-go for a small-divisor-only Selberg correction

For `z=N^c`, every accepted `n` is `z`-rough. Hence every divisibility indicator by a nontrivial squarefree `d` supported on primes `<z` is zero on both accepted branches.

Therefore any linear/quadratic/polynomial Selberg correction that only depends on the original small-divisor indicator vector has identical value on prime and accepted-semiprime branches. It cannot produce different branch coefficients.

To distinguish them, the correction must either open a genuine residual factor `r>=z` or use a global parity sign such as `mu(n)`/`lambda(r)`. The former becomes actual semiprime-mass control; the latter becomes the signed functional `M_c`.

## 9. Residual subtraction equivalence

Defined a residual-factor count `R_c(n)` over prime divisors `r` in `[N^c,N^tau)`. On accepted support, for sufficiently large `N`, the prime branch has `R_c=0` and the accepted semiprime branch has `R_c=1`; its second prime is larger than `N^tau` from `q>eps N^(1-tau)` and `tau<1/2`.

Thus `w_c(1-R_c)` is the prime selector and `w_c R_c` is the semiprime selector. Any useful lower bound after such subtraction is exactly an upper bound for the actual accepted semiprime mass; this is not a free parity bypass.

## 10. Finite diagnostic, including a useful failed first run

Created `finite_signed_selector_check.py`.

First run used `N=200000`, `eps=0.02`. It failed at the assertion that an accepted semiprime has distinct prime factors: below Proposition 4.1's stated large-`N` threshold the raw weight can admit a square `r^2`, giving `mu=0`. This was retained as a diagnostic warning and led to making the source threshold explicit in RESULT.

Adjusted the diagnostic to `eps=0.10`, `a=1.9`, `N=200000`, for which Proposition 4.1's explicit threshold is satisfied and `tau>1/3`. Also corrected the script to use the proposition/case-analysis `Omega>=2` subtraction rather than the local proof typo.

Final output:

```
N=200000 eps=0.1 a=1.9 tau=0.373684210526
c=0.075471698113 P=2508 S=4630 W=7138 M=2122 sampleP=199933 sampleS=199997 small_primes=1
c=0.333333333333 P=2508 S=440 W=2948 M=-2068 sampleP=199933 sampleS=199627 small_primes=16
c=0.121212121212 P=2508 S=2792 W=5300 M=284 sampleP=199933 sampleS=199997 small_primes=2
c=0.272727272727 P=2508 S=1104 W=3612 M=-1404 sampleP=199933 sampleS=199993 small_primes=9
sumW=18998 sumM=-1066 sumW-sumM=20064 8P=20064
SIGNED_SELECTOR_DIAGNOSTIC=PASS
```

Final diagnostic hashes:

- `finite_signed_selector_check.py`: `a7512ab9be6d662f36d48df6507b2180d0d1eccfd46bfccab5381c090142ad32`
- `finite_signed_selector_check.txt`: `f5639fe7cfe152d7ef90632c00e55635b2dff4391dca5e6c328b7c950748315c`

Finite checks are diagnostic only.

## 11. Final mathematical status

G762 found a genuine exact signed perturbation and propagated it into the actual four-weight Li–Liu certificate. It does **not** obtain the new fixed-target Möbius upper bound required to make the perturbation positive at `theta<1`.

The remaining theorem wall is sharply compressed to the single physical signed functional

`mathcal M=M_alpha+M_{1/3}+M_beta+M_gamma`.

Goldbach remains OPEN.
