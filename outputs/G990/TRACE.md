# G990 TRACE

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g990-260901`  
Logical session: `s_226b03f584f0e19ebcc980bd`

## T0 — dispatch / protocol

Read `tasks/G990.md` and `00_RESEARCH_PROTOCOL.md` before substantive work.

Task objective: spectralize G933's centered inverse-prime sampling matrix, seek a large-sieve/restriction theorem whose normalization reflects the actual prime sample density, and determine whether it recovers the missing logarithm at `d~Q`.

Constraints retained:

- one fixed adversarial sufficiently large even target `N`;
- no target average substituted for a pointwise theorem;
- no reuse of Möbius/kappa/root-number signs after positivity;
- no Lean/lake;
- no push;
- writes only under `outputs/G990`.

G990 is not STRICT BLIND.

## T1 — dependency gate

Read frozen/hash-valid G933 as the positive starting point.

G933 SHA-256:

`4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4`.

Also audited frozen G828/G870/G871/G872/G935/G936 for chronology and spectral guardrails. At the initial gate G989/G988/G987 outputs were absent and were not used.

Core inherited exact identity:

`M_d = n_2 E_d + D_d`, with the centered discrepancy carried by the inverse-prime sample Fourier transform.

## T2 — exact partial-Fourier matrix

Defined row set

`S_d={inv(p2) mod d}`

and injective physical column set

`U_d={C_d h inv(p1) mod d}`.

Defined

`K_d(s,u)=e_d(us)`.

For physical factorable columns `c_u=a_h b_1(p1)` obtained exactly

`M_d=||K_d c||_2^2`, `E_d=||c||_2^2`,

and

`D_d=c^*(K_d^*K_d-nI)c`.

This is the exact centered sampling matrix requested by G990.

## T3 — trace/rank normalization obstruction

Let `n=|S_d|`, `m=|U_d|`.

Every row of `K_d` has squared norm `m`, so

`tr(K_d K_d^*)=nm`.

Since rank is at most `n`,

`||K_d||_op^2 >= m`.

For the centered Gram matrix `G=K^*K-nI`, rank deficiency gives at least `m-n` eigenvalues `-n`; trace zero forces a positive eigenvalue at least `m-n`. Hence

`||G||_op >= max(n,m-n)`.

On the physical flat scale

`n~P/log P`, `m~HP/log P=Hn`, `H=d^(2 beta-1+o(1))`.

Conclusion: a coefficient-uniform `n L^C` normalization is impossible. This is a precise no-go, not a no-go for the actual factorized vector.

## T4 — calibrated against the actual G933 target

G933 needs only

`M_d << d E_d/log^2 P`,

so the clean uniform sufficient target is

`||K_d||_op^2 << d/log^2 P`.

Compared the trace floor:

`m / (d/log^2 P) ~ H P log P / d = d^(3 beta-2+o(1))`.

At beta `4/7` and `7/12`, exponents are `-2/7` and `-1/4`.

Therefore the actual target remains dimensionally possible with fixed-power room. Corrected the interpretation: literal row-count normalization is too optimistic, but the needed logarithmic restriction theorem is not ruled out.

## T5 — exact Kloosterman completion

Defined

`B_2(b)=sum_{p2} e_d(-b p2)`.

Verified algebraically

`muhat_d(k)=sum_{p2} e_d(k inv(p2)) = d^{-1} sum_b S(k,b;d) B_2(b)`

for `k!=0`.

With

`C_d(k)=sum_{u-v=k} c_u conj(c_v)`, obtained

`D_d=d^{-1} sum_{k!=0} C_d(k) sum_b S(k,b;d)B_2(b)`.

Exact Parseval norms:

`sum_b |B_2(b)|^2=dn`,

`sum_{k!=0}|muhat_d(k)|^2=dn-n^2`.

Therefore a formal spectral change of basis followed by ordinary positive Cauchy gives back

`|D_d| <= sqrt(dn-n^2) ||C_d||_2`.

No free logarithm is created by Kloostermanization itself.

## T6 — primary/current literature audit

Read task-local cached primary TeX for Blomer--Pascadi 2026:

V. Blomer, A. Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1.

Cached `main.tex` SHA-256:

`77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

The paper's exceptional-spectrum large sieve keeps the base norm `(1+N/q)||alpha||_2^2`; its improvement is the admissible exceptional weight `X`.

Independently checked the current Cambridge publisher record and Theorem 5.2 of:

Alexandru Pascadi, *Large sieve inequalities for exceptional Maass forms and the greatest prime factor of n^2+1*, Forum Math. Pi 14 (2026), e8, DOI `10.1017/fmp.2026.10025`, published online 24 Feb 2026.

Theorem 5.2 accepts coefficients represented by a frequency measure and controls exceptional Maaß forms with RHS based on a parameter `A` satisfying in particular `A >= ||a||_2`.

For the exact G990 prime-Fourier vector over one full period `N=q=d`, use

`mu=sum_{p2} delta_{-p2/d}`,

so `|mu|=n` and `||B_2||_2^2=dn`. Therefore the theorem's natural RHS remains at least `dn`; it improves exceptional spectral weighting, not the base restriction normalization needed for `||K_d||_op^2 << d/log^2 P`.

Current publisher/arXiv records were checked on 2026-09-01; no correction/withdrawal notice affecting these statements was located. These sources are used only as no-match/interface comparisons, not as positive M2 savings.

## T7 — finite diagnostics

Created `outputs/G990/CHECKER.py` and ran it, recording `CHECKER.txt`.

Recorded output:

```text
d P H n m = 101 16 3 5 15
M_minus_nE_minus_D = 3.552713678800501e-15
D_difference_spectrum_error = 5.7742271515097e-15
Kloosterman_completion_max_error = 4.040605564090546e-15
sum_nonzero_mhat_sq = 479.99999999999994  expected= 480
trace_RRstar = 75  lambda_power_iter = 26.854171322895798  exact_lower_bound= 15
centered_generic_operator_floor = 10
m_over_n = 3.0
G990_SAMPLING_SPECTRAL_CHECK_PASS
```

Diagnostics are finite checks only. Promoted claims are the exact algebraic identities and symbolic inequalities in RESULT.

## T8 — post-dispatch frozen sibling cross-check

After the independent G990 matrix derivation was already established, G994 and G996 became frozen/hash-valid and were read as cross-checks.

G994 SHA-256:

`783e936ae429ceeb8bb10c8819b1532579c010d58e9c1391612f436864212a46`.

G996 SHA-256:

`5c1c2d9bc9fbe0362b4267d75498b6065612ee4eff742f65c3484ceaabece626`.

G994 independently reaches the same partial-Fourier matrix and proves a sharper moment-order calibration: diagonal-scale Schatten-4 is insufficient, while

`tr((K K*)^3) << n m^3 L^C`

would imply the desired restriction norm uniformly, with fixed-power exponent margin `-2/21` to `-1/18`.

G996's current-source raid independently reports no black-box restricted-Parseval matrix theorem and confirms that strong local Kloosterman theorems still face the full Fourier-vector reconstruction interface.

These late frozen siblings are consistency checks and successor sharpening, not silently retroactive premises for the earlier G990 derivation.

## T9 — final classification before validation

Promote:

- exact partial-Fourier matrix formulation;
- coefficient-uniform literal `n_2` normalization is impossible by trace/rank;
- the required `d/log^2 P` operator target is not dimensionally obstructed;
- exact Kloosterman spectralization of the centered sample coefficient;
- ordinary positive spectral Cauchy returns the same G933 covariance norm;
- Pascadi/Blomer--Pascadi exceptional spectral large sieves do not lower the base `L^2` normalization;
- the physical-vector restriction theorem `G990.PHYS` is sufficient;
- the coefficient-uniform `d/log^2` theorem `G990.OP` is sufficient;
- frozen G994 six-cycle/Schatten-6 theorem is a sharp coefficient-uniform sufficient successor.

Do not promote:

- any `n_2`-normalized uniform operator theorem;
- any positive logarithmic saving from the cited spectral literature;
- the six-cycle theorem itself;
- M2 deletion;
- binary Goldbach.

Final mathematical status before filesystem validation: exact spectralization + normalization barrier + sharp successor theorem; M2 and Goldbach remain open.


## T10 — validation, freeze, and durable completion

Final validation sequence:

- reran `outputs/G990/CHECKER.py`; terminal line `G990_SAMPLING_SPECTRAL_CHECK_PASS`;
- `git diff --check -- outputs/G990` returned clean;
- child-owned output enumeration showed only `CHECKER.py`, `CHECKER.txt`, `RESULT.md`, `TRACE.md` before the sidecar was created;
- a manual secret-pattern sanity scan returned no hits;
- dedicated Local Shell `secret_scan` on `outputs/G990/**` returned zero findings.

Final RESULT SHA-256:

`417ef684151c9eb79cdf1c854a100b9fc5302c8c400addde834297899d297c40`.

Wrote `RESULT.sha256`, independently recomputed the hash, verified an exact match, and set `RESULT.md` read-only. No RESULT edit occurred after hashing.

Then ran from the LWS repo:

`python -m lws child-complete goldbach-g990-260901 --completion-ref sha256:417ef684151c9eb79cdf1c854a100b9fc5302c8c400addde834297899d297c40 --json`.

LWS returned:

- `durable_task_status=completed`;
- `legacy_task_state=COMPLETED`;
- generation `0`;
- protocol revision `1`;
- the same SHA-256 completion reference.

G990 is frozen/hash-valid and durably complete. M2 and binary Goldbach remain OPEN.
