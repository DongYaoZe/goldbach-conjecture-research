# G750 TRACE

## Session / scope

- Durable child label: `goldbach-g750-260901`.
- Local Shell logical session: `s_048c4759841c51d18ef747e2`.
- Bound with `python -m lws child-bind-session goldbach-g750-260901 --session-id s_048c4759841c51d18ef747e2`.
- Read `tasks/G750.md`, `00_RESEARCH_PROTOCOL.md`, and the Wave33 batch manifest.
- Strict-blind fence honored before RESULT freeze: did **not** read `outputs/G745` or Route378/379/380.
- No Lean/lake. No push. No writes outside `outputs/G750` except the LWS durable-session metadata maintained by the supervisor tooling.

## Independent derivation chronology

1. Started from the fixed even target convolution
   `R_Lambda(N)=sum_{1<=n<N} Lambda(n)Lambda(N-n)`.
2. Used the exact divisor identity
   `Lambda(m)=-sum_{d|m} mu(d) log d` on both factors before any positivity.
3. Defined the exact incidence count
   `C_N(d,e)=#{n:1<=n<N, d|n, e|N-n}`.
4. Descended `g=(d,e)`. Compatibility forces `g|N`; for nonzero Möbius terms, writing `d=ga,e=gb` gives squarefree `g`, `(a,b)=1`, `(ab,g)=1`, and preserves the physical signed coefficient as `mu(a)mu(b) log(ga)log(gb)`.
5. Scaled `n=gm`, `M=N/g`, obtaining one residue class modulo `q=ab` in the interval `1<=m<=M-1`.
6. Applied exact finite Fourier completion to that residue indicator. This yields the zero mode `(M-1)/(ab)` and a finite nonzero-frequency correction `E_M(a,b)` with exact discrepancy `|E_M(a,b)|<1`.
7. Summed the signed weights to obtain the exact global decomposition `R_Lambda(N)=Z(N)+F(N)` recorded in RESULT.
8. Compared the gcd-descended zero mode with completion before scaling. The two zero modes differ by `-(g-1)/(gab)` termwise, with the remainder shifting oppositely. Therefore the zero-mode/remainder split is coordinate-dependent although the total is invariant.
9. Derived the usual Goldbach local-density Euler product directly from the two forbidden residue classes mod `p` (one class when `p|N`, two when `p` does not divide `N`). No external theorem was needed positively.
10. Tested whether the exact finite `Z(N)` is that singular-series main. It is not an exact identity: the hard finite box and logarithmic coefficients prevent Euler-product factorization. `N=4` already gives the exact counterexample `Z(4)=log(2)^2+log(2)log(3)` while `R_Lambda(4)=log(2)^2`.
11. Identified the weakest one-sided finite-correction threshold. For weighted positivity, `F>-Z`. For an actual prime-prime representation, after exact proper-prime-power contamination `B(N)` is removed, the threshold is `F>B-Z`.
12. Proved the elementary contamination bound `B(N)<=2(sqrt(N)+N^(1/3)log_2 N)(log N)^2=o(N)`.
13. Observed that triangle-summing the individual `|E|<1` discrepancies gives only a crude `O(N^2 log^2 N)`-scale global bound, far above the order-`N` main scale. The missing estimate is signed global cancellation across `(g,a,b,h)`.

## Diagnostic evidence

- Wrote `FINITE_DIAGNOSTIC.py` and ran it for fixed even `N=4,6,...,50` (selected values).
- `FINITE_DIAGNOSTIC.txt` verifies numerically, up to floating error around `1e-14`, that `R_Lambda(N)=Z(N)+F(N)` for those samples.
- These checks are diagnostic only and were not used as evidence for the infinite Goldbach conjecture.

## Post-freeze comparison

After `RESULT.md` was hashed and set read-only, I read `outputs/G745/RESULT.md` (observed SHA-256 `ee1abb0a7215af41124c8576755a98bce83a6623f23d921f6b6d4d0b31019371`). The comparison is preserved separately in `POST_FREEZE_COMPARISON.md`.

The key reconciliation is that G750's literal finite Fourier `h=0` mode is not exactly `N*mathfrak S(N)`, while G745's **further analytically completed Dirichlet/Euler zero mode** does sum exactly to `N*mathfrak S(N)`. I independently rechecked that Euler-product algebra after comparison. The remaining theorem target is still the combined finite-frequency plus truncation/boundary correction. The frozen blind RESULT was not edited.

## Claim status

- Exact divisor/gcd/Fourier identities: `proved_lemma` (self-contained finite algebra).
- Singular-series exact-emergence claim: `refuted` as an exact fixed-`N` identity for this zero-mode coordinate.
- Global finite-frequency cancellation strong enough for Goldbach: `open`.
- Strong Goldbach conjecture: `open`.
