# G845 TRACE

Date: 2026-09-01
Durable label: `goldbach-g845-260901`
Logical session: `s_55a0f16398b822092aa58102`

## 0. Assignment and hard constraints

Read first:

- `tasks/G845.md`, SHA-256 `bc6465a856b516ae5aa2e5046e39f049e276d14d7ed267fdc0052e1bc42f7e52`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Task: strict-blind duplicate of G805's classical-BV physical bad-semiprime theorem. Fixed adversarial even `N`; preserve one-count/sign chronology; read every positive literature input from primary sources; no target averaging; no Lean/lake; no push; write only `outputs/G845`; freeze/hash final result and durable-complete.

G824 and G830 were explicitly unfinished/prohibited positive evidence at dispatch. They were never read or used positively in G845.

## 1. Durable session / plan

Started new logical Goal-mode session `s_55a0f16398b822092aa58102` with plan:

1. inspect task/protocol and blind-safe evidence;
2. derive independently and audit primary literature;
3. verify/freeze/hash/scope-scan/durable-complete.

## 2. Strict-blind phase

### 2.1 Blind-safe workspace inspection

Before opening any G805 or Route397 result, performed a broad keyword search while explicitly excluding `outputs/G805/` and `PARENT_ROUTE_397`. Returned snippets were unrelated uses of symbols such as `B_a`; no G805 coefficient or proof was exposed.

A task-title inventory for G794--G844 did print the G805 title, `Alternative independent derivation of the bad-semiprime upper bound`. The G845 packet itself already states that G845 is a duplicate of G805. No G805 result, proof, coefficient, Route397 content, or derivative theorem was read before the freeze. This small title exposure is disclosed because the packet says STRICT BLIND.

### 2.2 Physical count derived independently

Starting from Runbo Li's `D_{1,2}` physical count, define canonical semiprime complements

`m=N-p=rq`, primes `r<=q`,

and

`B_a(N)=#{N=p+rq: p,r,q prime, r<=q, r>q^(a-1)}`.

Set `b=a-1` and `beta=b/(1+b)=(a-1)/a`.

Exact algebra:

`r>q^b <=> r^(1/b)>q <=> r^(1+1/b)>rq=m <=> r>m^beta`.

Therefore `r>N^beta` is not pointwise equivalent to physical badness. If `m<N`, genuine bad points may occur with `r<N^beta`.

### 2.3 First blind geometric repair

A first blind repair split off `m<N/log^A N` deterministically and observed that on the macroscopic branch the sub-`N^beta` discrepancy is only logarithmic in exponent width. This correctly showed that the false nominal cutoff cannot simply be asserted but the missing collar is lower-order.

A stronger exact two-branch proof was later used in RESULT: for `r<=N^beta`, badness itself gives `q<r^(1/b)`, and the whole branch is `o(N/log^2N)`.

### 2.4 Blind coefficient attempt and diagnostic

The initial generic ledger incorrectly wrote a coefficient kernel with only one factor `(1-u)^(-1)`, giving

`8 int_beta^(1/2) du/[u(1-u)] = 8 log(1/(a-1))`.

Numerical diagnostic at this stage:

- `a=1.768`: 2.111724366675719;
- `a=1.770`: 2.090918113075260;
- `a=1.900`: 0.842884125262611.

This was already too large for `1.9728` at `a=1.768`, but the coefficient itself was not correct.

### 2.5 Provisional freeze before unblinding

Wrote and made read-only:

`outputs/G845/PROVISIONAL.md`

SHA-256:

`c6d52e77b71f2345b604ce077a2f06087219d3eb835c9e46f4eeef97f1b14c54`.

Wrote `PROVISIONAL.sha256`. Only after this freeze did G845 open G805 / Route397.

## 3. Post-freeze comparison

Opened:

- `outputs/G805/RESULT.md`, SHA-256 `9b34fd26b5974cebfa2844b4dd8e41f0f75e23bddd23b3224680c4ccccad2355`, read-only and hash-valid against its `RESULT.sha256`;
- `synthesis/PARENT_ROUTE_397_candidate_BV_1plus1p880577.md`, SHA-256 `87cb2f46e49e293ea9fcf2b8e449d830227fe09b90cb9d56cf994e980137518e`.

G805 had

`8 int_beta^(1/2) du/[u(1-u)^2] = 8(2-a-log(a-1))`,

not the blind provisional kernel.

This triggered a hostile re-derivation rather than copying G805.

## 4. Exact location of the blind error

For fixed `r=N^u`, the long prime variable has natural scale

`X_r=N/r=N^(1-u)`.

Classical BV at that scale supplies distribution level

`D=X_r^(1/2) log^{-B} X_r`.

The prime-indexed sequence has base density `Li(X_r)~X_r/log X_r`. The upper linear sieve contributes another reciprocal logarithm `1/log X_r`. Therefore the local prime-pair bound is

`(8+o(1)) C(N)(r-1)/(r-2) X_r/(log X_r)^2`,

not a mixed `X_r/[log N log X_r]` expression.

When summing over prime `r=N^u`, PNT contributes the measure `du/u`; hence

`X_r/(log X_r)^2 * (prime-r measure)`

becomes

`N/log^2 N * du/[u(1-u)^2]`.

The provisional lost exactly one `(1-u)^(-1)` factor.

This correction is independently derivable from the fixed-`r` sieve and does not depend on G805 once the discrepancy is noticed.

## 5. Primary-source audit

### 5.1 Runbo Li published theorem

Downloaded official journal PDF:

`outputs/G845/sources/runbo_li_2026.pdf`

SHA-256:

`bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

Extracted local text for search:

`outputs/G845/sources/runbo_li_2026.txt`

SHA-256:

`0fade8073277a75622d8cbd0de86fe027e3c2c20d0b464b194c2eace2738776c`.

The PDF states:

- definition `(1)` of `D_{1,2}(N)`;
- Theorem 1.1: `D_{1,2}(N)>=1.9728 C(N)N/(log N)^2`.

Bibliography/status:

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78) (2026), nos. 1--2, 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`.

On 2026-09-01 checked the Romanian Academy issue page, the author's current publication page, and targeted correction/erratum/withdrawal searches. No correction or withdrawal surfaced.

### 5.2 Current Li--Liu source for exact standard interfaces

Copied the current/frozen primary TeX already preserved in the project:

`outputs/G845/sources/li_liu_1plus1p9_v2.tex`

SHA-256:

`819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.

Current arXiv page for Jiamin Li--Jianya Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224, was checked on 2026-09-01; current displayed source date is 2026-08-12. Relevant statements independently read:

- equation (1.11): BV level `x^(1/2)/log^B x`, with maxima over `y<=x` and reduced residues;
- Lemma 2.2: standard linear-sieve upper function `F(s)=2e^gamma/s` for `1<=s<=3`;
- Lemma 2.3: standard linear-sieve upper/lower theorem;
- Lemma 3.1: weighted mean-value statement known through `theta<=1/2`.

Targeted search found no correction/withdrawal notice for the current arXiv manuscript.

### 5.3 Historical provenance/status checks

Checked official/current records for:

- Henryk Iwaniec, *Rosser's sieve*, Acta Arith. 36 (1980), 171--202, DOI `10.4064/aa-36-2-171-202`;
- Henryk Iwaniec, *A new form of the error term in the linear sieve*, Acta Arith. 37 (1980), 307--320, DOI `10.4064/aa-37-1-307-320`;
- Enrico Bombieri, *On the large sieve*, Mathematika 12 (1965), 201--225, DOI `10.1112/S0025579300005313`.

No correction/withdrawal affecting the standard theorem interfaces surfaced.

## 6. Correct fixed-r upper-sieve derivation

For prime `r` with `r not| N`, define

`A_r(X)={N-rq: q<=X prime}`.

For squarefree `d` with `(d,Nr)=1`,

`|A_{r,d}(X)|=pi(X;d,N r^{-1})`.

Because the residue is reduced, BV controls the full linear-sieve remainder sum up to

`D=X^(1/2) log^{-B}X`.

Set `z=D^(1/2)`, so `s=2`. The local product is

`V(z)=prod_{2<ell<z, ell not| Nr}(1-1/(ell-1))`.

Using

`(ell-2)/(ell-1)=(1-1/ell)(1-1/(ell-1)^2)`

and Mertens gives

`V(z)<=2e^{-gamma} C(N)(r-1)/(r-2)/log z * (1+o(1))`.

With `F(2)=e^gamma`, `log z=(1/4+o(1))logX`, and `Li(X)~X/logX`, the local main term is

`(8+o(1)) C(N)(r-1)/(r-2) X/log^2X`.

Changing `s` within `[1,3]` cannot improve `8`, since `F(s)=2e^gamma/s` and `log z=(1/(2s)+o(1))logX`; the product remains `8/logX`. For `s>3`, the explicit upper-sieve formula adds nonnegative terms, so no smaller leading constant appears in this standard template.

## 7. Physical endpoint repairs

### 7.1 `r|N`

Then `p=N-rq` is divisible by `r`; if prime, `p=r`. At most one `q` per prime divisor `r|N`, total `O(omega(N))`.

### 7.2 small prime `p<z`

A prime `p<z` is removed from the sifted set because it divides itself. Restore globally: fixed `p` determines `m=N-p`, whose canonical semiprime factorization is unique. Since every relevant `X<=N^(1/a+o(1))`, `z<=N^(1/(4a)+o(1))`. Hence total restored count is `o(N/log^2N)`.

### 7.3 square `r=q`

Canonical ordering counts it once. No separate multiplicity factor.

## 8. True sub-threshold branch

Let `R0=N^beta`, `eta=beta/2`.

For `r<=N^eta`, discard primality of `p`:

`sum pi(r^(1/b)) <= N^(eta(1+1/b)+o(1))=N^(1/2+o(1))`.

For `N^eta<r<=R0`, apply the fixed-r sieve with `X_r=r^(1/b)`:

main sum

`<< C(N) sum_r r^(1/b)/log^2(r^(1/b))`

`<< C(N) R0^(1+1/b)/log^3N`

`= C(N) N/log^3N`.

The BV error sum is `<< N/log^{A+1}N` for large fixed `A`.

Thus all physical bad representations with `r<N^beta` contribute only

`o(C(N)N/log^2N)`.

## 9. Main branch and integral

For `R0<r<=sqrtN`, take `X_r=N/r`.

Then

`B_main <= (8+o(1))C(N)N sum_{r prime} 1/[r log^2(N/r)] + o(C(N)N/log^2N)`.

Prime partial summation with `r=N^u` gives

`sum 1/[r log^2(N/r)]`

`=(1+o(1))/log^2N * int_beta^(1/2) du/[u(1-u)^2]`.

Antiderivative:

`log(u/(1-u))+1/(1-u)`.

Since `beta/(1-beta)=a-1` and `1/(1-beta)=a`, the integral is

`2-a-log(a-1)`.

Final coefficient:

`K_BV(a)=8(2-a-log(a-1))`.

## 10. Numerical diagnostics

Created:

- `coefficient_check.py`, SHA-256 `0076537b3c3713597687f191cda764786f95662f585cc1f7dc30670766d36015`;
- `coefficient_check.txt`, SHA-256 `0be01edbf6b152c1f0f03a0adc06b3062f729a1b900fe9b3ad912ea438f2d860`.

Output:

- `a=1.768`: `beta=0.434389140271493`, `K_BV=3.967724366675719`, margin vs `1.9728` = `-1.994924366675719`;
- `a=1.770`: `K_BV=3.930918113075260`;
- `a=1.900`: `K_BV=1.642884125262612`, positive margin `0.329915874737388`;
- crossing `K_BV=1.9728`: `a=1.880577423557391`.

Finite computation is diagnostic only; the analytic formula determines the theorem.

## 11. Final comparison conclusion

After correction, G845 independently matches frozen/hash-valid G805 and Route397 exactly on the theorem coefficient and threshold.

The blind provisional error is not hidden. It is preserved read-only and explicitly refuted in final RESULT. This strengthens the duplicate audit because the cross-check found a real normalization mistake and forced an independent repair.

No target averaging was used. No negative sign was recycled after positivity. No G824/G830 input was used. No Lean/lake. No push.

## 12. Final validation results

Completed before final freeze:

- strict UTF-8 decode passed for `RESULT.md`, `TRACE.md`, `PROVISIONAL.md`, `coefficient_check.py`, and `coefficient_check.txt`;
- trailing-whitespace count is zero in all authored text/code after removing three Markdown line-break spaces from `RESULT.md`;
- `git diff --check -- outputs/G845` passed;
- scoped Git status is exactly `?? outputs/G845/`; no G845 write occurred outside the unique output directory;
- Local Shell secret scan over `outputs/G845/**/*` returned no findings;
- preserved third-party/current-source files are `sources/runbo_li_2026.pdf`, extracted `runbo_li_2026.txt`, and `sources/li_liu_1plus1p9_v2.tex`;
- the final steps are hashing/freezing `RESULT.md`, verifying the frozen hash, durable child completion, and Goal/session finish.

Goldbach remains OPEN.
