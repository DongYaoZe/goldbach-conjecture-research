# G659 TRACE — direct H4 growing-coefficient two-Mobius affine correlation attack

Date: 2026-08-31
Durable child: `goldbach-g659-260831`
Logical session: `s_6132be082b853d0902a30940`

## 0. Task setup

Read `tasks/G659.md`, `tasks/G659_PROMPT.txt`, and `00_RESEARCH_PROTOCOL.md`. Started a new durable Goal session and bound it to `goldbach-g659-260831`.

Constraints retained throughout: fixed adversarial even target; no target averaging; preserve physical Mobius/root-number signs until explicitly spent; no Lean/lake; no push; project writes only under `outputs/G659`.

## 1. Maintained H4 input

Read hostile-certified Route287, hostile-certified Route302, parent-checked Route308, and G647 RESULT. Used only Route287's unconditional nested survivor `de=Y^o(1)`; did not revive the conditional `d/e` Mobius-BV gate. Route302 removes the integrated `h_tau(1)` face. Route308/G647 give the linked fibre

`E_t=E_*+at`, `n_t=n_*-kt`, `kE_t+an_t=c_2`, length `T~Y/(dK)`, with `k~K/e`, four-Mobius off diagonal, determinant `-c_2 r`, and natural mean-square scale `(K/e)T^2=Y^2/(d^2 e K)`.

## 2. Reparametrization replay

For fixed endpoint `E` and `r!=0`, rederived the unique class `k=kappa(E)+aj`, the forms

`n=q_E-Ej`, `n'=q_E'-E'j`, `E'=E+ar`,

and determinant `E'q_E-Eq_E'=c_2 r`. Recorded the exact physical family lengths: `#E~aT`, `#r~T`, `#j~K/(ae)`, whose product is `(K/e)T^2`.

A transient finite checker sampled 2,016 populated configurations and verified the unique-residue, affine, determinant, and gcd-divisibility identities. No checker file was persisted in the project.

## 3. New structural deletions

### Small determinant
Counted `0<|r|<=R` directly. Volume is `O((K/e)TR)` up to the fixed legal log budget, hence relative `R/T`. Taking `R=T L^-B(A)` makes it arbitrary-log negligible without using a Mobius sign.

### Same-side gcd
Proved `(E,E')|r`: any common divisor divides `ar`, and coprimality with `a` follows from `(a,E)=1`. Proved `(n,n')|r`: any common divisor divides `kr`, and `(k,n)=1` follows from the inherited unit selectors (`(k,c_2)=1` plus the endpoint equation). For gcd threshold `G`, simultaneous divisibility of `r` and the first endpoint gives `O(T^2/G+T log T)` pairs per `k` after summing possible gcd divisors. Hence `G=L^B(A)` deletes both large-gcd families to arbitrary-log precision.

The hard packet can therefore impose `|r|>=T L^-B` and `(E,E'),(n,n')<=L^B`.

## 4. Methods tested

- Pair compression: exact `mu(E)mu(n)=mu(En)` on the coprime squarefree support, but `En` is reducible quadratic/product-of-affine and no applicable polynomial-Mobius theorem was found.
- E/r dispersion: the complete `(E,r,j)` family already equals the natural mean-square volume; early positivity spends endpoint signs and returns critical scale absent a new covariance theorem.
- AP/BDH orientation: fixed `E` gives a prescribed residue class, but KMT's source-level theorem is an L2 sum over all residues. Extracting one residue introduces the square-root residue-family loss.
- Pretentious/entropy-decrement/logarithmic approaches: inspected current theorem hypotheses; no ordinary-weight macroscopic-slope uniform theorem was found.
- Determinant averaging: determinant `c_2 r` varies over a long line, but it remains linked simultaneously to both endpoint pairs and the physical Fourier-overlap kernel; no printed theorem supplies the needed error uniformly in the growing data.

## 5. Direct primary-source audit

Inspected cached primary source archives directly:

- MRT arXiv:1503.05121, source SHA-256 `277c0a95020947f6a588d70af2b857ed32a2111c48a82060ede55948f5391930`. Theorem `elliott-thm` has `a_j<=A`, `b_j<=AX`, independent shift averaging, and explicit `A^2` loss.
- Tao--Teravainen arXiv:2512.01739v2, SHA-256 `d626f155f9ba59f7db84ce44380270f8f4bba8437c5a355fe7cbb0e5906337f7`. Theorem `thm:correlation` allows small `W,b,h_1,h_2=O(mathcal L^c)` outside an exceptional set of scales; the displayed affine Liouville consequence is polylogarithmic in its affine data.
- Guo arXiv:2608.23500v3, SHA-256 `9dbf542383507343814acda2b4dccb19d81cf6ea77f58c54a5767e807f843eb3`. Current source gives harmonic/logarithmic growing-shift estimates, stretched-log shift ranges and long-window moments, not the ordinary growing-slope packet here.
- Klurman--Mangerel--Teravainen arXiv:1909.12280, SHA-256 `fd7f866a7a9feb16a2341fbb62b66e1272cae6401a3b8aad963cfecc026cc7b6`. Direct source displays residue-class variance as a Parseval/character L2 sum.

No external theorem is used positively for G659's new deletions; they are elementary incidence arguments. No withdrawn/corrected result is used positively.

## 6. Successor theorem decision

Distinguished two theorem levels:

1. Weakest literal target: signed aggregate over the real physical `(E,r)` family retaining `mu(E)mu(E')` and the exact Fourier-overlap kernel, with arbitrary-log saving relative to `(K/e)T^2`.
2. Stronger reusable target: L1 average over `(E,r)` of the absolute two-Mobius affine `j` correlation. This spends the endpoint signs by triangle inequality but would still close the row.

No whole-H4 closure claimed.

## 7. Continuation / completion note

The first web turn ended after a partial `RESULT.md` draft and before freeze. The user sent `continue`. The durable session was resumed; the existing draft was read rather than recreated. The missing theorem-target, source-ledger, classification, and bottom-line sections were appended. TRACE was then created from the durable research record.

Final freeze/hash/scope/secret audit is recorded below after execution.

## 8. Final freeze / audit

Pre-freeze `git diff --no-index --check` reported no whitespace errors (only the repository line-ending warning). `git status -- outputs/G659` showed only the child-owned untracked directory. `secret_scan` returned zero findings.

Frozen RESULT SHA-256:

```text
1d590c75a93787422b729dfaa9ad00300eaaf3a4b6b076cce6d5898d3e9ac966  RESULT.md
```

`RESULT.md` was then set read-only and the digest was independently recomputed unchanged. Final intended child files are exactly `RESULT.md`, `RESULT.sha256`, and `TRACE.md`. No Lean/lake command, push, reset, clean, rebase, or destructive workspace operation was run.

Goldbach remains OPEN.
