# G928 TRACE

Date: 2026-09-01 (+08:00)
Logical session: `s_3d87bda519c50fe4eee922fd`

## 1. Intake and protocol

Read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G928.md`.

Task: hostile-audit G874's composite-`D` coherence transfer, specifically the exact hard/coherent/small projection identity, heredity of the G789 small-active theorem under shell restriction, restoration scales, sign/one-count chronology, and hidden divisor-count losses.

Constraints retained throughout: one fixed sufficiently large adversarial even `N`; no target averaging; no Lean/lake; no push; writes confined to `outputs/G928`.

## 2. Controlling inputs

Read and compared:

- `outputs/G874/RESULT.md` and `TRACE.md`;
- `outputs/G826/RESULT.md` and `TRACE.md`;
- `outputs/G789/RESULT.md`;
- `outputs/G790/RESULT.md` and `SOURCE_AUDIT.md`;
- `outputs/G794/RESULT.md`;
- existing `outputs/G874/CHECKER.py`.

The core hashes read were recorded in `RESULT.md`.

## 3. Exact projection audit

Re-derived the squarefree active-subset identity

`mu(D)(1_{D|M}-1/phi(D)) = sum_{xy=D,x>1} mu(x) Delta_x(M) mu(y)/phi(y)`.

Defined the full physical active descendant `A_omega(x)` with all common outer weights retained exactly once.

For any shell-defined family `F`, split the active divisors into

- small: `Gamma x <= J L^-B`;
- hard: `Gamma x > J L^-B`.

Because this is a literal partition before positivity,

`C^circ(F)=S_B(F)+H_B(F)`

and hence

`H_B(F)=C^circ(F)-S_B(F)`.

This part passed exactly. No sum of absolute values over `x|D` is introduced.

## 4. Heredity audit of G789

Re-read G789's proof around the reduced-frequency mean-zero and global restoration.

The analytic chronology is:

1. exact reduced-residue mean zero in `ell mod x`;
2. endpoint discrepancy bounded by `2^omega(x) tau(wy)`;
3. positive restoration over `x,y,A,t,c,v,g,w` using divisor/harmonic/Euler majorants.

The restoration step does not use cancellation between distinct outer shell labels. Therefore inserting an arbitrary outer shell indicator only deletes terms from a positive majorant.

Conclusion: G789's `Gamma x <= J L^-B` arbitrary-fixed-log estimate is hereditary under restriction to the G826 shell family.

## 5. Composite-D shell restriction audit

Checked the G826/G790 bridge again. The coherent shell modulus is the whole true incidence modulus `D`, not the later active divisor `x`.

The G790/G794 prime-Kloosterman theorem is applied at shell level and is valid for arbitrary integer modulus. Primality of `D` enters G826 only later to make the active split unique (`x=D,y=1`).

Therefore restricting the coherent shell family to squarefree composite `D` is legal at shell level. It does not justify a termwise bound for any selected active `x`.

## 6. Restoration-scale hostile check

Separated two layers that G874's wording could otherwise blur.

- New G874 projection layer: `H=C-S` introduces no active-divisor `tau(D)` loss because it never forms `sum_{x|D}|A_D(x)|`.
- Existing coherent-shell layer: G790/G826 still carries its certified exact shell coefficient mass `r/phi(r)` and standard fixed-log / `Q^{o(1)}` restoration factors.

Resulting repair: promote “no new active-divisor `tau(D)` loss from the projection,” not “no divisor loss anywhere.”

Also checked the clean G826 exponent ledger. Replacing `phi(v)` by `v` costs a standard `Q^{o(1)}` factor, so the final clean gain is best stated as `Q^{-eta0+o(1)}`. This still contains a fixed power `Q^{-delta}` for any fixed `delta<eta0` at sufficiently large `Q`, and therefore remains more than enough for G874's arbitrary-fixed-log conclusion.

## 7. Sign and one-count chronology

Verified:

- pre-Poisson shell carries `mu(v)mu(D)` with inherited target/numerator signs;
- mask-aware `h`-Poisson creates the new Ramanujan sign `mu(w)`;
- active expansion spends `mu(D)` exactly once as `mu(x)mu(y)`;
- G826 uses shell coherence only for the whole shell;
- G789 uses reduced-frequency mean zero only for the small projection;
- G874/G928 subtract the two signed aggregates and use one final triangle inequality;
- no product of the two savings is claimed and no sign is reused after positivity.

This passed.

## 8. Primary-source status check

Rechecked on 2026-09-01 the current MathNet primary record and full-text PDF of:

M. A. Korolev and M. E. Changa, `New Estimate for Kloosterman Sums with Primes`, Mat. Zametki 108:1 (2020), 94--101; Math. Notes 108:1 (2020), 87--93, DOI `10.4213/mzm12693`.

The current record presents the ordinary published article and did not display a withdrawal/erratum notice. The full-text Theorem 1 states the arbitrary-integer-modulus range `q^(1/2+epsilon) <= X <= q^(3/2)` and the printed alpha `(29-5 sqrt(33))/8`, agreeing with the G790/G794 source interface.

## 9. Diagnostics

Existing diagnostics rerun during the audit:

- `outputs/G874/CHECKER.py`: PASS, including 15,368 exact signed projection cases;
- `outputs/G826/CHECKER.py`: PASS, including the recorded kappa and clean exponent margins.

A later attempt to rerun `outputs/G789/CHECKER.py` received Local Shell connector HTTP 502 before execution. This was recorded as transport failure only. The controlling G789 result is frozen/hash-valid and its relevant proof architecture was directly inspected.

Created independent `outputs/G928/CHECKER.py` using exact `Fraction` arithmetic to test the active-subset identity, composite fanout, the literal `hard=centered-small` projection, and the clean passive-complement identity.

## 10. Final mathematical status

Verdict: `PASS WITH TWO LEDGER/WORDING REPAIRS`.

Promoted statement: if a shell-defined family has a certified G826 coherent fixed-power bound, then the complementary G789 hard-active aggregate is arbitrary-fixed-log negligible after subtracting the hereditary G789 small-active projection. This produces a genuine aggregate squarefree composite-`D` hard-collar deletion on the clean G826 range.

Not promoted:

- any termwise estimate for one active `x`;
- any statement that all divisor/subpower restoration factors disappear;
- deletion of composite shells outside the coherent-saving region;
- closure of M2 or binary Goldbach.

Goldbach remains OPEN.

## 11. Administrative completion

Ran `outputs/G928/CHECKER.py` after writing the result. Final output:

```text
PASS active-subset identity cases=4254
PASS composite fanout cases=26
PASS hard=centered-small projection cases=81088
PASS clean passive-complement cases=6180
G928 exact diagnostics PASS (analytic heredity is proved in RESULT, not by finite computation)
```

Final `RESULT.md` SHA-256:

```text
6ff67d81cca6e343797387e7ded92f4b1dad067805a5d84bd6302f4801e19b93
```

Wrote `RESULT.sha256`, set `RESULT.md` read-only, and rechecked that the declared hash matches the frozen file.

Scope check showed G928's task-owned changes only under `outputs/G928/`; other untracked `outputs/Gxxx/` directories were pre-existing/concurrent project children and were not modified by G928. `git diff --check`/no-index whitespace checks passed; only the expected Windows LF-to-CRLF warnings were emitted. `secret_scan` over `outputs/G928` returned no findings.
