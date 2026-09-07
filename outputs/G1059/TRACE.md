# G1059 TRACE — strict-blind matched quarter-power H4 endpoint

Date: 2026-09-01  
Durable child: `goldbach-g1059-260901`  
Logical session: `s_de043f3b3fd38b6ff3bbebf5`

## 0. Task and hard fences

Task packet: `tasks/G1059.md`, SHA-256

`7b4e0118aeda75d53e81a222ce76adc0adfb6231edce1d08a2b87bb133609f22`.

Protocol: `00_RESEARCH_PROTOCOL.md`, SHA-256

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

The task required a STRICT-BLIND phase before any provisional conclusion:

- forbidden before provisional: G1000, G1001, Route430, Route433, broad repository search;
- allowed direct-open inputs: protocol, G939, G940, G999, primary character-sum sources;
- one fixed adversarial sufficiently large even target `N`;
- no target averaging;
- preserve one-count and all sign chronology;
- write only under `outputs/G1059`;
- no Lean/lake; no push.

These fences were followed.

## 1. Durable session setup

Started Local Shell durable logical session

`s_de043f3b3fd38b6ff3bbebf5`

with objective to execute G1059 under the task packet and protocol.

Started Goal plan with three stages: whitelist reading, mathematical work, verification/completion.

Bound the durable software child from the LWS repository using

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g1059-260901 --session-id s_de043f3b3fd38b6ff3bbebf5
```

Result:

```text
goldbach-g1059-260901 session=s_de043f3b3fd38b6ff3bbebf5
```

## 2. STRICT-BLIND whitelist reading

Direct-opened before provisional:

```text
832adb8c2e81178ca6baec776d9213c8b5a6f4b1efe41f743723b89e528b6364  outputs/G939/RESULT.md
819a707d74b3e72ec1702235de1f5aa4a811be0d2da2929e07ce1144da3219d6  outputs/G940/RESULT.md
fa7678d06c9ad455ef606eeb1d1a805ea0d0b69641b37017a19c7ba7a537d034  outputs/G999/RESULT.md
```

All three were later confirmed read-only.

### G939 facts retained

G939 supplies the chronology-repaired full-line exceptional residue, where the numerator derivative becomes a literal physical factor sum with live sign `chi_*(k)`. It gives the smooth weight variation

\[
\|A\|_\infty+\int|A'|
\ll K^{-\beta_*}(1+\log K)(\log N)^{C_F}.
\]

It also gives on the matched actual-conductor corridor

\[
1-\beta_*\ll_A(\log N)^{-73/100},
\qquad
\log q_*\ll_A(\log\log N)^4.
\]

### G940/G999 facts retained

G940 proves source-legal Burgess deletion for every fixed `eta>0` when

\[
K\ge q_*^{1/4+\eta}.
\]

G999 hostile-certifies that theorem with only a wording repair. The standard Burgess exponent used there is

\[
H^{1-1/r}q^{(r+1)/(4r^2)+\varepsilon}.
\]

G940/G999 also retain the synchronized exceptional-conductor lower bound

\[
q_*\gg_C(\log N)^C
\]

for every fixed `C`.

## 3. STRICT-BLIND primary source reading

### 3.1 Heath-Brown

Read the preserved current primary text

`outputs/G940/sources/heath_brown_1203.5219v2.txt`, SHA-256

`fb80051d07ff02159861285107e8367f81db6de7f46b3a2f261ce99bfc42813d`.

Primary source: D. R. Heath-Brown, *Burgess's Bounds for Character Sums*, arXiv:1203.5219v2.

The J=1 maximal theorem and standard Burgess bound confirm the fixed-`r` endpoint calculation. At `H=q^{1/4}` the relative conductor exponent is exactly

\[
-\frac1{4r}+\frac{r+1}{4r^2}=\frac1{4r^2}>0.
\]

This established that ordinary fixed-`r` Burgess has no endpoint saving.

### 3.2 Granville--Soundararajan

Primary/current source checked directly on arXiv: A. Granville and K. Soundararajan, *Large character sums: Burgess's theorem and zeros of L-functions*, arXiv:1501.01804v2.

The current record on 2026-09-01 lists v2, last revised 2017-06-20.

Theorem 1.4 was read with all critical hypotheses:

- primitive character of order `k`;
- `exp(sqrt(log q)) <= x <= sqrt(q)`;
- `|S(x,chi)|=x/mathcal N`;
- `1 <= mathcal N <= (log x)^(1/100)`;
- for `(log x)/2 >= mathcal M >= (c mathcal N)^(2k^2)`, a disk centered at `1` of radius `mathcal M log q/(log x)^2` contains at least `mathcal M/400` zeros.

For order two the lower exponent is `8` and there is no phase shift.

### 3.3 Benli--Goel--Twiss--Zaman

Primary/current source checked directly on arXiv HTML: K. Benli, S. Goel, H. Twiss, A. Zaman, *Explicit Deuring--Heilbronn phenomenon for Dirichlet L-functions*, arXiv:2410.06082v3.

The current record on 2026-09-01 lists v3, last revised 2026-01-08, with related Proc. AMS DOI `10.1090/proc/17450`.

Corollary 1.1 was read directly. For `T>=4`, `q>400000`, and exceptional zero `beta_1>1-1/(10 log q)`, every other low-height zero satisfies

\[
1-\beta
>
\frac{\log\left(\frac{1/16}{(1-\beta_1)(10\log q+\log T+107)}\right)}{10\log q+\log T+107}.
\]

No correction/withdrawal affecting this source was found.

## 4. STRICT-BLIND derivation

Put

\[
\mathcal L=\log N,\qquad \ell=\log\mathcal L,\qquad q=q_*,\qquad \delta=1-\beta_*.
\]

From G939,

\[
\delta\ll\mathcal L^{-73/100},\qquad \log q\ll\ell^4.
\]

With `T=4`, BGTZ gives for every zero other than `beta_*`

\[
1-\Re\rho
\gg \frac{\ell}{\log q}
\gg (\log q)^{-3/4}.
\]

Suppose `x\asymp q^(1/4)` and

\[
|S(x,\chi_*)|\ge x/(\log x)^{1/100}.
\]

Write `|S|=x/mathcal N`. This is exactly inside the GS amplitude range `mathcal N<=(log x)^(1/100)`. Choose `mathcal M=C_0 max(1,mathcal N^8)` with fixed `C_0` large enough. Then

\[
\mathcal M\ll(\log x)^{8/100}
\]

and the forced zero disk has radius

\[
R_{GS}\ll(\log q)^{-23/25}.
\]

Since `23/25>3/4`, this disk lies strictly inside the BGTZ disk containing only the simple exceptional zero, while GS forces more than one zero. Contradiction.

Therefore

\[
S(x,\chi_*)\ll x(\log q_*)^{-1/100}
\]

uniformly at fixed-factor quarter-power points.

Differences of prefixes give the same relative bound on every physical interval inside a dyadic quarter-power cell. Abel summation with the G939 variation norm then yields the weighted physical row saving `(log q_*)^-1/100`.

No target average appears anywhere. The only cancellation sign spent is `chi_*(k)`. After Abel summation it is not reused.

## 5. Provisional boundary

Before any forbidden repository read or broad search, wrote

`outputs/G1059/PROVISIONAL.md`

with SHA-256

`63671b97f89f4fa172560e5a96490ad211cc073a57e803d3e686d3fe6e5d5339`.

The provisional conclusion already contained:

- exact Burgess endpoint failure;
- special `(log q_*)^-1/100` cancellation via GS+BGTZ;
- failure of that logarithmic gain to pay the H4 physical restoration;
- fixed conductor-power as a clean sufficient successor.

This file marks the STRICT-BLIND boundary.

## 6. Post-blind repository comparison

Only after the provisional file existed did G1059 search/open the formerly forbidden comparison material.

Read-only post-blind results:

```text
4e99c7b6914df761ab16e405ec3aba37e0b0491439e2a24351e034a254d3911f  outputs/G1000/RESULT.md
c5974e7e4cb1dfacffed5fe48e843a17086e61e8e30c73ec12ebe343ad6439f5  outputs/G1001/RESULT.md
```

Also read:

```text
synthesis/PARENT_ROUTE_430_H4_wave37_polylog_prime_collar.md
synthesis/PARENT_ROUTE_433_wave37_maintained_frontier.md
```

### 6.1 G1000 comparison

G1000 independently confirms the exact Burgess relative defect `1/(4r^2)` and studies special prime-conductor moving-`r` subpower collars. Its generic no-arbitrary-log-deletion conclusion remains correct.

G1059 repairs one overbroad qualitative sentence: exceptional-zero information **does** create a fixed conductor-log saving for the special synchronized H4 character, though not a fixed conductor power and not enough for full H4 restoration.

### 6.2 Initial apparent G1001 strengthening, then hostile correction

G1001 uses the same BGTZ + GS mechanism and claims a stronger

\[
(\log\log N)^{-1/8}
\]
partial-sum gain by taking the GS zero-count parameter `mathcal M\asymp loglog N` and using `mathcal M\gg mathcal N^8`.

At first this looked like it would strengthen G1059. On re-reading the **full** GS theorem statement, the independent audit caught the missing hypothesis

\[
\mathcal N\le(\log x)^{1/100}.
\]

G1001 says `(loglog N)^(1/8)` is below that ceiling, but the maintained assumptions do not imply this. In the actual G939 corridor

\[
\log q_*\ll(\log\log N)^4,
\]
so at `x\asymp q_*^(1/4)`

\[
(\log x)^{1/100}\ll(\log\log N)^{1/25},
\]
which is **smaller**, not larger, than `(loglog N)^(1/8)`.

Thus G1001's `1/8` theorem exceeds the source range and is not promotable from GS Theorem 1.4.

This correction was communicated immediately in the live progress update and incorporated into RESULT.md.

## 7. Post-blind newer-source audit

Read Kerr--Klurman--Thorner, *Zeros of L-functions and large partial sums of Dirichlet coefficients*, arXiv:2408.03938v1, current record checked 2026-09-01.

Its character Corollary 1.1 improves the geometry/zero count forced by a large partial sum, but it still explicitly assumes

\[
\mathcal N\le(\log x)^{1/100}.
\]

For a quadratic character the no-phase condition again uses an `N^8` lower scale. At fixed `x\asymp q^(1/4)`, the improved localization does not remove the amplitude ceiling. It therefore does not justify G1001's `1/8` gain and does not improve G1059's certified uniform endpoint exponent.

The arXiv record currently lists only v1, submitted 2024-08-07.

## 8. Why the new saving is insufficient

The row gain is

\[
E(q_*)=(\log q_*)^{-1/100}.
\]

The complete legal matched restoration costs a fixed power `(log N)^C`. Since

\[
\log q_*\ll(\log\log N)^4,
\]
`E(q_*)` is only a fixed power of an iterated logarithm and cannot dominate `(log N)^C`.

Thus the endpoint row is improved but the H4 endpoint component remains open.

The exact abstract sufficient condition for a future relative gain `E` is

\[
E(q_*,N)(\log N)^{A+C_{rest}(A)+2}\to0
\]

for every requested fixed `A`. A convenient uniform formulation is

\[
-\log E(q_*,N) / \log\log N\to\infty.
\]

A fixed `q_*^-delta` satisfies this because the synchronized exceptional conductor grows faster than every fixed power of `log N`.

## 9. Diagnostics

Created `outputs/G1059/CHECKER.py`, SHA-256 initially

`7964f25e194b7616f44c3f5b8b799ffac73d871aea0694350d039119eb62f72b`.

Executed it with standard Python and recorded `checker.txt`:

```text
G1059 DIAGNOSTIC CHECK PASS
burgess_endpoint_defect_checks 99
g1001_source_range_counterchecks 6
gs_vs_dh_exponent_check 1
finite checks are diagnostic only
```

The diagnostics are finite bookkeeping checks only.

## 10. Final claim classification

- Exact physical full-line starting row: frozen proved G939 input.
- Fixed-`r` Burgess quarter endpoint defect: proved algebra from primary theorem.
- BGTZ exceptional zero repulsion: current-primary literature + proved H4 scale attachment.
- GS order-two large-sum zero forcing: current-primary literature.
- Quarter-power prefix `(log q_*)^-1/100` saving: new proved lemma.
- Weighted physical cell saving: new proved component estimate.
- Fixed `q_*^-delta` endpoint saving: open.
- Full arbitrary-log endpoint deletion: open.
- G1001 `(loglog N)^-1/8` theorem: source-range gap; not promoted.
- H4: open.
- Binary Goldbach: open.

## 11. Forbidden operations audit

- No target averaging.
- No Lean/lake command.
- No push.
- No reset/rebase/clean.
- No modification outside `outputs/G1059` for task artifacts.
- Pre-provisional strict-blind repository fence preserved.

## 12. Completion state before freeze

At the time this TRACE was written, the intended final task artifacts were:

```text
outputs/G1059/PROVISIONAL.md
outputs/G1059/RESULT.md
outputs/G1059/TRACE.md
outputs/G1059/CHECKER.py
outputs/G1059/checker.txt
```

The remaining administrative steps are to run scope/diff/secret checks, compute the final RESULT SHA-256, write `RESULT.sha256`, set RESULT read-only, and mark the durable child complete.

## 13. Final administrative completion

Final frozen `RESULT.md` SHA-256:

`b516380dab59c63e3a9742e0d10d8c1ca8091d0d84c276693b742a4838f7b213`.

`RESULT.sha256` was written with that value and `RESULT.md` was set read-only. Scoped `git diff --check -- outputs/G1059` returned clean, and the Local Shell secret scan of `outputs/G1059` returned no findings.

The durable child was marked complete with:

```text
goldbach-g1059-260901 status=completed
completion_ref=b516380dab59c63e3a9742e0d10d8c1ca8091d0d84c276693b742a4838f7b213
```
