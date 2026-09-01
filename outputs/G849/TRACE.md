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
