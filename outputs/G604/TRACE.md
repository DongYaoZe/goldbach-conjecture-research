# G604 TRACE — blind-duplicate / normalization audit of the U1 equality prime-residual component

Date: 2026-08-31  
Durable child: `goldbach-g604-260831`  
Logical session: `s_c8206d8d1e723520c84c21c1`  
Owned write scope: `outputs/G604` only.

## T00 — task, protocol, session and durable binding

Read `tasks/G604.md` and `00_RESEARCH_PROTOCOL.md` before substantive mathematical work.

Task objective: independently duplicate G597's U1 equality prime-residual component, starting from hostile-certified Routes253/262; before a frozen provisional, do not deliberately read G597, Route265, Route274 or derived syntheses. Required audit items were the exact `k=0` and `k!=0` geometry, Selberg support, both residual prime-density factors, singular series, one-count restrictions, the raw `L^-4` claim, and whether that raw gain survives inherited equality normalization strongly enough for physical component deletion.

Started a fresh Local Shell logical session `s_c8206d8d1e723520c84c21c1` in Goal mode and bound the durable child with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g604-260831 --session-id s_c8206d8d1e723520c84c21c1
```

The binding succeeded. No Lean/lake command was run. No push was performed.

A first Goal-plan invocation failed only because the current MCP wrapper had an undocumented required `session_id` field. The plan was later started successfully with all four substantive steps represented; this infrastructure issue has no mathematical effect.

## T01 — allowed starting sources and equality geometry

Read the hostile-certified permitted inputs:

- Route253, SHA-256 `43e2a30fb44228aff8979aff6e4cc87e8f4a06928d5aa394546b524bb478c089`;
- Route262, SHA-256 `2d568a8bd77426111b0bed8f6080c09d0d3f02fdf7bed5784b129677f67f723e`.

Also read their already-certified ancestry needed to reconstruct the exact incidence and source ledger:

- G562 RESULT `eb0855136ad881c54c71aa38f0ae4196523d912f14328a26c37e96c38496dfee`;
- G575 RESULT `9b6fdc073149784138ba6c4bd7b173e239b06dba3daa07d27285d1ddbc524b43`;
- G590 RESULT `11d181f22644922f59e59010e1d6b5e0e5f179dfc03c63a18c0d7e1b2fd5007e`;
- G591 RESULT `5442ffed8ca0111cd1e8699f32968a9f980e473e4dbaf05897c0886bb8a381d0`.

On a compact strict `9/16<beta<7/12` equality cell reconstructed

```text
Q0 = N^(1/2)
P  = N^beta
H  = N^(beta-1/2)
R  = N^(2 beta-1) = H^2
G  = N^(3/2-2 beta)
R G = Q0
H R G = P
```

and the centered bounded-shift incidence

```text
h2 r1 p1 - h1 r2 p2 = k n,
```

with `n~P` prime, `p_i~G` giant primes, physical residuals `r_i~R`, and actual compact support `k=O(1)`.

## T02 — blindness defect disclosure

Before the provisional was frozen, a broad synthesis search was used to locate pre-G597 equality-normalization notes. Although filenames Route265 and Route274 were excluded, that search printed one line from Route270 which summarized the later G597 headline: prime residual gives raw centered support `P L^-4+o(1)` and literal zero-shift diagonal, with full normalization still requiring a duplicate.

No G597 file, Route265 file, Route274 file, or their mathematical derivation was deliberately opened at that point, and the one-line status summary was not used as evidence. Nevertheless this is genuine contamination of a strict-blind protocol. G604 therefore does **not** claim a perfect strict-blind certificate. The defect is explicitly preserved in `PROVISIONAL.md` and `RESULT.md` rather than silently omitted.

The detailed geometry, local sieve, density ledger and normalization threshold below were independently derived before deliberate unblinding.

## T03 — independent `k=0` prime-residual geometry

Restricted both energy copies to physical residual primes

```text
r1,r2 ~ R, prime.
```

At `k=0`, Route253's size separation `G>HR` first forces `p1=p2`. The equality becomes

```text
h2 r1 = h1 r2.
```

Because `r_i~R=H^2>H>=|h_j|`, if the two residual primes were distinct then `r1|h1`, impossible. Hence

```text
r1=r2, h1=h2, p1=p2.
```

Thus the whole proportional zero-shift Gram collapses to the literal diagonal on the prime-residual component. This was independently established before opening G597.

## T04 — independent nonzero-shift gcd collapse

For `k!=0`, put

```text
g = gcd(h2 r1, h1 r2).
```

Route262's exact argument gives `g|k`. Since each residual prime is much larger than bounded `k`, `r1=r2` is impossible. Since distinct residual primes are also larger than the material frequencies, neither can divide the opposite `h`. Therefore the full gcd is exactly

```text
g = gcd(h1,h2) | k.
```

After division by `g`, obtained

```text
A p1 - B p2 = C,
A=h2 r1/g,
B=h1 r2/g,
C=(k/g)n,
gcd(A,B)=1.
```

On nonempty giant-prime support, the standard local argument gives `gcd(AB,C)=1`; `p1=p2` is impossible for nonzero bounded shift.

## T05 — primary Selberg source and local singular factor

Read the primary source directly from

`outputs/G590/sources/vaughan_selberg_sieve_2025.pdf`

SHA-256 `8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

Directly inspected:

- Vaughan, *Math 571 Chapter 4: The Selberg Sieve*, 13 Jan 2025;
- Theorem 1 (Selberg), source page 101;
- twin-prime dimension-two calculation, pp.128--151;
- prime-in-short-interval/AP upper-bound discussion around p.121 (with `q=1` supplying the ordinary dyadic prime upper count).

For one solution of `A p1-B p2=C`, all solutions are

```text
p1=u+B t,
p2=v+A t.
```

Using the larger-slope coordinate gives a containing parameter interval of length

```text
T << G g / (R max(|h1|,|h2|)).
```

Its shortest scale is still a fixed power because

```text
G/(H R)=N^(3-5 beta) >= N^(1/12+o(1))
```

at the hostile top endpoint.

The local root count is two generically and one at primes dividing `ABC`. Hence the exact dimension-two singular factor is

```text
S(A,B,C)=2 C2 prod_{ell|ABC, ell>2} (ell-1)/(ell-2)
        << log log N.
```

The large prime residuals merely give factors `1+O(1/R)` in this product; they do not spend a density logarithm.

The resulting positive support bound for fixed `h_i,r_i,n,k` is

```text
#(p1,p2)
 << [G g/(R max(|h1|,|h2|))] * (log log N)/L^2.
```

No Möbius or root-number cancellation is used in this positive Selberg step.

## T06 — both residual prime-density factors and raw `L^-4`

For each physical residual copy,

```text
#{r~R : r prime} << R/log R ~ R/L
```

uniformly on compact beta cells because `log R=(2 beta-1)L` with fixed positive constants.

This is an exact physical one-count subfamily. A prime residual has no internal factorization multiplicity. Also `mu(r)=-1`, so after opening the positive energy the product of the two residual signs is `+1`; G604 never reuses the sign after positivity.

Using

```text
sum_{h1,h2} 1/max(|h1|,|h2|) << H
```

and `H R G=P`, the independent count gives

```text
I_{n,k}^{r-prime,neq0}
 << (G/R) * H * (R/L)^2 * (log log N)/L^2
 = P (log log N)/L^4.
```

Thus the raw four logarithms are genuine and arise as

```text
L^-2  from the two giant-prime Selberg forms,
L^-1  from residual prime copy 1,
L^-1  from residual prime copy 2.
```

No singular-series or one-count restoration in this local arithmetic count cancels either residual density factor.

## T07 — equality energy normalization and the repair condition

Recovered the inherited critical equality conversion from the pre-G597 normalization ancestry:

```text
|U| << Q0/sqrt(H) * E^(1/2),
E_baseline ~ Q0 P,
```

which returns exactly

```text
Q0/sqrt(H) * sqrt(Q0 P) = Q0^2 = N.
```

If the raw prime-residual support transfers to a completely restored centered energy with no fixed logarithmic loss beyond `L^o(1)`, then

```text
E_prime^cent << Q0 P L^-4+o(1)
```

would give

```text
|U_prime| << N L^-2+o(1) = o(N/L).
```

But Route262 and the source/restoration audit G591 explicitly classify their `L^-2` sieve gain as a raw/per-cell support gain; complete Route125 equality restoration carries finite fixed logarithmic costs that were not numerically frozen at that interface.

Introduced the exact bookkeeping parameter

```text
complete energy-level restoration overhead = L^(B_rest+o(1)).
```

Then the independently justified implication is

```text
E_prime^cent << Q0 P L^(-4+B_rest+o(1)),
|U_prime|    << N L^(-2+B_rest/2+o(1)).
```

Hence the exact fixed-margin sufficient condition is

```text
B_rest < 2.
```

Equivalently Route253's target `Q0 P L^(-2-2 eta)` is reached if `B_rest <= 2-2 eta` for some fixed eta>0.

The permitted Routes253/262 do not themselves certify a numerical `B_rest<2`. Therefore the raw `L^-4` gain is proved, while unconditional physical component deletion is not yet justified from those inputs alone.

## T08 — finite diagnostics and provisional freeze

Created `outputs/G604/CHECKER.py` and ran it before deliberate unblinding. Output:

```text
ALL G604 EXACT CHECKS PASSED
zero_shift_tuples_checked 181344
nonzero_gcd_checks 66120
raw_energy_log_exponent = -4; physical linear exponent = -2 + B_rest/2
physical little-o threshold: B_rest < 2
```

The checker verifies only finite algebraic diagnostics and the exact logarithmic algebra; it is not evidence for the infinite sieve theorem.

Wrote and froze `PROVISIONAL.md` before deliberate unblinding. SHA-256:

`2d0582537327457206986d6190f8df15e5467b1acf322a20be4b5997afd4d3de`.

`PROVISIONAL.md` was marked read-only and its digest recorded in `PROVISIONAL.sha256`.

Its provisional verdict was:

```text
raw prime-residual L^-4: PASS;
physical deletion from Routes253/262 alone: not numerically certified;
exact sufficient normalization condition: B_rest<2.
```

## T09 — deliberate unblinding and hostile comparison

Only after the provisional freeze deliberately opened:

- G597 RESULT, SHA-256 `8e1d235a6b8aa27aa40972a5338ee6eab21d3745f18f9a0f7f5408060875983e`;
- Route265, SHA-256 `b7d7070bb97fbb84d27c4589735a896716bba757f6092ce6b3bd5a101f0ecd70`;
- Route274, SHA-256 `e3af2b4e85b44af08e161d70c5473b6041d1981b812741eb5aba79f58a01f4a5`.

G597 and the independent G604 derivation agree on every requested arithmetic point:

- prime-residual `k=0` is literal diagonal;
- nonzero residual primes are distinct;
- `g=(h1,h2)|k`;
- the two giant primes lie on legal coprime linear forms;
- the Selberg factor is `L^-2` with only iterated-log singular factor;
- both residual prime-density factors survive;
- raw centered support is `P L^-4+o(1)`.

The disagreement is only the final normalization classification. G597 promotes

```text
E_{h,r-prime}^cent << Q0 P L^-4+o(1)
```

and labels the physical component deleted. Route265 itself is more cautious and explicitly leaves the result a candidate pending a full restoration/energy-to-linear audit. Route274 repeats that the complete equality log normalization has not yet been duplicated for the prime-residual component.

Accordingly G604 returns **REPAIR**, not FAIL:

```text
G597 raw/support mechanism: PASS.
Unconditional normalized deletion: requires proof B_rest<2.
```

The repair concerns normalization provenance, not the arithmetic `L^-4` mechanism.

## T10 — final artifact state before freeze

Wrote the self-contained `RESULT.md` with the final `REPAIR` verdict and the exact condition `B_rest<2`.

At this point the owned tree contains only G604 artifacts. Final checker/hash/scope/secret/durable-completion evidence is appended below after `RESULT.md` is frozen. The frozen RESULT will not be modified after hashing.

## T11 — frozen RESULT / scope / secret validation

Final diagnostics passed:

```text
ALL G604 EXACT CHECKS PASSED
zero_shift_tuples_checked 181344
nonzero_gcd_checks 66120
raw_energy_log_exponent = -4; physical linear exponent = -2 + B_rest/2
physical little-o threshold: B_rest < 2
```

UTF-8 validation found no U+FFFD replacement characters in RESULT or TRACE. `RESULT.md` was frozen read-only at SHA-256

`07eb8188a77daf797e34bd1be23e517adcb4e2ad422703c8732f0130935b8484`.

The digest is recorded in `RESULT.sha256` and was recomputed successfully after freezing.

Final pre-completion checks:

- `outputs/G604/` contains only `CHECKER.py`, `checker.txt`, `PROVISIONAL.md`, `PROVISIONAL.sha256`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`;
- both PROVISIONAL and RESULT are read-only;
- scoped `git status --short -- outputs/G604` reports only the new `outputs/G604/` tree;
- `git diff --check -- outputs/G604` is clean;
- Local Shell secret scan over `outputs/G604/**` returned no findings;
- no Lean/lake command was used;
- no push/reset/rebase/clean was performed.

The frozen RESULT is not modified after this point.

## T12 — durable completion

`lws child-complete` succeeded for `goldbach-g604-260831` with:

- durable status: `completed`;
- completion ref: `sha256:07eb8188a77daf797e34bd1be23e517adcb4e2ad422703c8732f0130935b8484`;
- generation: `0`;
- protocol revision: `1`;
- legacy state: `COMPLETED`.

The frozen `RESULT.md` was not modified by the completion append.
