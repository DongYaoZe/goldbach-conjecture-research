# G849 TRACE

## Assignment / durable session

- Task: `G849 — Independent Selberg/upper-bound-sieve reproduction of G805 coefficient`.
- Logical session: `s_1f435e6790c83b931d1aeac4` (`Goldbach G849`).
- LWS child: `goldbach-g849-260901`.
- Protocol SHA-256: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- Task SHA-256: `d4e6769ec5a97b3349452b9fc98d225732ad9f0f5eaa5f15a0d73de9c5ba35f7`.
- Hard rules applied: fixed adversarial even N; no target averaging; no Lean/lake; no push; only `outputs/G849`; no sign reuse after positivity.

## Chronology

1. Read `tasks/G849.md` and `00_RESEARCH_PROTOCOL.md`; confirmed `outputs/G849` was initially absent.
2. Bound durable logical session to `goldbach-g849-260901` and started Goal plan.
3. A broad repository keyword search excluding `outputs/G805` accidentally returned the parent summary `PARENT_ROUTE_397...` and displayed the target coefficient `8(2-a-log(a-1))`.  This coefficient was already in the G849 task packet.  No G805 proof was opened.  This is logged as a **pre-freeze summary contamination**; thereafter G805/Route397 proof material was not read before the independent freeze.
4. Inspected G771 only to recover the physical definition `B_a(N)=#{N=p+rq: p,r,q prime, r<=q, r>q^(a-1)}` and one-count convention.  Inspected frozen G796 as an older baseline contrast; its coefficient is `4(2-a-log(a-1))` from a modified-linear-sieve/switching route, not the route used here.
5. Found the independent architecture: keep `q` prime as the base sequence and apply a **one-dimensional Selberg lambda-square upper sieve only to `p=N-rq`**.  This avoids the weaker dimension-two sieve of both forms.
6. Derived the exact branch threshold `beta=(a-1)/a`: for fixed smaller prime `r`, the true bad upper range is `q<min(N/r,r^(1/(a-1)))`.  Crucially, `r<N^beta` is not empty.
7. Derived the fixed-r sieve density.  For squarefree `(d,2Nr)=1`, `q` lies in the single reduced class `N r^{-1} (mod d)`, so `rho(d)/d=1/phi(d)`, `rho(l)=l/(l-1)`, and Selberg's transformed local density is `h(l)=1/(l-2)`.
8. Re-derived the Selberg quadratic optimizer and remainder structure: `S <= Li(Y)/G(z) + sum_{k<z^2} 3^omega(k)|R_k|`.  The local Euler identity yields the project singular factor `C(N)` and reciprocal denominator constant `2 C(N)`.
9. Used ordinary Bombieri--Vinogradov at `D=Y^(1/2)/log^B Y`, choosing `z=sqrt(D)=Y^(1/4-o(1))`.  A Cauchy argument pays the `3^omega(k)` Selberg remainder from unweighted BV, so no weighted-EH theorem is required.  This gives fixed-r constant `8` in `C(N) Y/log^2Y` units.
10. Repaired the true bad region below `N^beta`: with `c=1/(a-1)`, PNT gives `sum_{r<N^beta} r^c/log^2 r << N/log^3N` because `beta(c+1)=1`.
11. Main range summation gives the Stieltjes integral `int_beta^(1/2) dt/[t(1-t)^2]=2-a-log(a-1)`, hence independent coefficient `8(2-a-log(a-1))`.
12. Primary-source audit:
    - Enrico Bombieri, *On the large sieve*, Mathematika 12 (1965), 201--225; primary MathNet full text read, Theorem 5A at square-root/log level.  Web PDF page containing Theorem 5A was visually inspected.
    - Yoichi Motohashi (1976) primary research paper locally checked as an independent generalization/source chain; cached under `sources/` SHA-256 `c07db13f6ae4750e8fff4fb7122f2a44374669ca484cafd1151b4b3e370f096c`.
    - Atle Selberg, *The general sieve-method and its place in prime number theory*, Proc. ICM 1950, primary OCR/source checked for the lambda-square setup.  The actual quadratic inequality used in G849 was rederived rather than imported as a black box.
    - Atle Selberg, *An Elementary Proof of the Prime-Number Theorem*, Ann. Math. 50 (1949), 305--313, primary article checked for `theta(x)/x -> 1`.
    - Li--Liu arXiv:2606.05224 current source is v2 dated 2026-08-08; cached TeX SHA-256 `819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`; used only as compatibility/status cross-check, not a positive theorem in the derivation.
13. Dependency status immediately before precomparison write: G805 read-only/hash-valid `9b34...2355` but unopened; G824 read-only/hash-valid `728d...e045` but unused; G830 not hash/freeze-valid and unused.
14. Wrote `INDEPENDENT_RESULT.md` and `CHECKER.py`.  Next mandatory gate: run diagnostics, freeze/hash `INDEPENDENT_RESULT.md`, **then and only then** open G805 for comparison.

## Current mathematical verdict before comparison

`PASS` for independent classical reproduction: one-dimensional Selberg `lambda^2` on prime q plus ordinary BV yields

`B_a(N) <= (8(2-a-log(a-1))+o(1)) C(N) N/log^2 N`

for fixed `1<a<2`, fixed sufficiently large even `N`.  True-bad `r<N^beta` contributes only `O_a(C(N)N/log^3N)`.  This is not binary Goldbach; Goldbach remains OPEN.

15. **PRECOMPARISON FREEZE GATE PASSED.** Frozen INDEPENDENT_RESULT.md read-only before opening G805; SHA-256: $h.  CHECKER.py passed all threshold/Euler/integral diagnostics.  All subsequent G805 reading is post-freeze comparison only.

## Post-freeze comparison and finalization

16. After the independent freeze hash `20adb76f979c3ea7049d4047e7b3356357c3800ada2e7bbfa32c8cec9bbfc43c`, opened frozen G805.  Exact agreement: same physical B_a, same threshold beta=(a-1)/a, same lower-order true-bad sub-threshold branch, same local factor, same kernel 1/[t(1-t)^2], same coefficient `8(2-a-log(a-1))`.
17. Read frozen hostile G846.  Verdict `REPAIR — coefficient survives unchanged`.  Its substantive source repair is to use Iwaniec's original Omega_1 product condition instead of a stronger convenient density-equality statement for G805.  This does not alter the coefficient.  G849's direct Selberg denominator handles the deleted-prime dependence explicitly instead.
18. Read frozen strict-blind G845 selected comparison.  Its own provisional coefficient was corrected after freeze; corrected final coefficient is again `8(2-a-log(a-1))`.
19. Strengthened the final G849 writeup's Selberg-denominator uniformity by factoring the Dirichlet series as a deleted-prime zeta factor times an absolutely convergent Euler product, and by recording the coprime harmonic inclusion-exclusion estimate.  This is a proof clarification, not a change to the frozen coefficient or route.
20. Detected that the attempted local Bombieri 1965 PDF snapshot was truncated (`pdfinfo` could not read xref/trailer).  Removed it from the final packet and explicitly declared it inadmissible.  The direct primary MathNet full text read earlier is the source actually used.
21. Wrote final self-contained `RESULT.md`.  Next: rerun checker, scope validation, secret scan, freeze/hash RESULT, complete Goal plan and durable child.
22. Re-checked primary source status/current access on 2026-09-01. MathNet current record identifies Bombieri, *On the large sieve*, Mathematika 12 (1965), 201--225; opened the full primary PDF and visually inspected the page containing Theorem 5A, whose statement has arbitrary fixed A and modulus cutoff `sqrt(z)/(log z)^B` with maximum over reduced residues. JSTOR's current Annals issue record identifies Selberg's 1949 PNT paper, and a JSTOR scan was opened/visually inspected at its first theorem statement `theta(x)/x -> 1`. No correction/withdrawal notice was found for these standard sources.
23. Strengthened `CHECKER.py` with exact Fraction-based finite diagnostics for the Selberg quadratic diagonalization, exact optimizer `Q_min=1/L`, `|lambda_d|<=1`, and the `3^omega(m)` lcm pair count. All checks passed.
24. Final RESULT freeze completed. `RESULT.md` set read-only. SHA-256 `1abd115f4060411dd32ccdcd91310bb983396ea2a09da6b693a3c0e1855703c5`; sidecar `RESULT.sha256` written in project format.
25. Final secret scan over `outputs/G849/**`: no findings.
26. Official LWS durable completion succeeded: child `goldbach-g849-260901`, durable status `completed`, generation 0, protocol revision 1, legacy state `COMPLETED`, completion ref `sha256:1abd115f4060411dd32ccdcd91310bb983396ea2a09da6b693a3c0e1855703c5`.
