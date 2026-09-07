# G908 TRACE — Restricted-Goldbach wildcard toward the parity wall

Date: 2026-09-01

## 0. Task / protocol gate

Task packet: `tasks/G908.md`, SHA-256 `dc5bf75e6af928215d61c4a822223bee2581d226bd7329f14f0a912d371446c6`.

Protocol: `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Constraints followed:

- one fixed adversarial sufficiently large even `N` in every positive implication;
- no target averaging used positively;
- one canonical semiprime orientation;
- no sign reused after positivity;
- no Lean/lake;
- no push;
- writes confined to `outputs/G908`;
- external theorem used positively read from a primary/current source;
- finite computation labeled diagnostic only.

Durable logical session: `s_924a64aceeeacf48f7e81a04`.
Durable child: `goldbach-g908-260901`.

The child was initially queued in LWS and later bound to the durable logical session with `lws child-bind-session`.

## 1. Frozen project inputs read and independently re-hashed

### G856

`outputs/G856/RESULT.md`

SHA-256:
`a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`

Read-only: yes.

Used for:
- maintained repaired bad-semiprime support `21/50<rho<1/2`;
- repaired coefficient threshold `1.7510558011<a_*<1.7510558012`;
- distinction between coefficient crossing and support wall.

### G902

`outputs/G902/RESULT.md`

SHA-256:
`ba8852ca0285e9e0ee40897bbc1b33ba16919f9b10b084052381f951b9a1d5f5`

Read-only: yes.

Used for:
- exact repaired-source blind core `rho<=21/50`;
- source-cone obstruction;
- reminder that a successful wildcard should preferably live outside the existing threshold-row cone.

### G762

SHA-256:
`f3add781918f91585b729176bdf9ba8e2ffb16bd021fea0adf3919b3ef7f446c`

Read-only: yes.

Used for comparison with signed physical Möbius branch selectors.

### G767

SHA-256:
`96b38a0b38b23e55d5b91465697f3bb432f8908effa6799b3b071cfecff6d8e3`

Read-only: yes.

Used for comparison with exact residual divisor/Liouville selectors and their direct well-factorable level wall.

## 2. Positive external theorem gate

The only external theorem used positively is Runbo Li's published fixed-target lower bound.

Primary local text:
`outputs/G845/sources/runbo_li_2026.txt`

SHA-256:
`0fade8073277a75622d8cbd0de86fe027e3c2c20d0b464b194c2eace2738776c`

Bibliographic source:
Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78) (2026), no. 1--2, 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`.

Directly read in primary text:
- definition of `D_{1,2}(N)` as prime `p` with `N-p=P_2`, where prime factors are counted with multiplicity;
- normalization `C(N)`;
- Theorem 1.1:
  `D_{1,2}(N) >= 1.9728 C(N)N/(log N)^2`.

Current-status audit on 2026-09-01:
- official Romanian Academy Mathematical Reports issue page lists the article;
- official publisher PDF remains online;
- author's current publication page lists the journal article;
- targeted web searches for correction / erratum / withdrawal found no notice affecting Theorem 1.1.

No other external theorem is used positively in the final reduction.

## 3. Wildcard search chronology

### 3.1 Rejected continuation: more raw bad-semiprime coefficient optimization

G902 already shows that arbitrary nonnegative combinations of current repaired bad-set rows are blind on `rho<=21/50`. Therefore simply optimizing `K(a)` on its existing support cannot attack the core.

The task explicitly allowed ignoring the current coefficient decomposition, so the search was redirected toward a new observable on the positive `D_{1,2}` state space.

### 3.2 Candidate observable: generalized von Mangoldt weight

Consider

`Lambda_2(n)=sum_{d|n} mu(d) log^2(n/d)`.

A standard Dirichlet-series calculation gives

`Lambda_2 = Lambda log + Lambda*Lambda`.

This suggested using

`Lambda_2(n)-Lambda(n)log n = Lambda*Lambda(n)`

because it vanishes on prime `n` but is positive on semiprimes.

This is fundamentally different from the G762/G767 residual Möbius sign:
- no negative physical coefficient is introduced;
- no earlier sign is resurrected after Cauchy/positivity;
- the new object is a positive convolution weight.

### 3.3 First hostile correction: square semiprimes

A preliminary mental shortcut treated all semiprimes as if

`(Lambda*Lambda)(rq)=2 log r log q`.

This is true only for distinct `r,q`.

For `r=q`, convolution has only the divisor `d=r`, hence

`(Lambda*Lambda)(r^2)=log^2 r`.

Repair:
- retain exact square weight in the algebra;
- remove square-complement states in the count comparison;
- number of square complements is at most `pi(sqrt N)=N^{1/2+o(1)}`;
- this is `o(C(N)N/log^2 N)`.

The final RESULT does not hide this factor-of-two diagonal issue.

### 3.4 Second hostile correction: logarithms are not uniformly `log N`

The weighted-to-unweighted conversion needs lower bounds for `log p` and `log(N-p)`.

A raw statement over all `D_{1,2}` states is invalid because `p` or `N-p` can be small.

Repair:
fix `A>3` and remove

`p<N/(log N)^A`

or

`N-p<N/(log N)^A`.

Each removed family has at most `N/(log N)^A` states. Since `C(N)` is uniformly bounded below by the positive twin-prime Euler product,

`N/(log N)^A = o(C(N)N/log^2 N)`.

On the remaining central states,

`log p=(1+o(1))log N`

and

`log(N-p)=(1+o(1))log N`

uniformly.

This is the scale repair used in Theorem G908-A.

### 3.5 Third hostile correction: global convolution contamination

`Lambda*Lambda(n)` is not globally supported only on `Omega(n)=2`; products of prime powers outside the Runbo `P_2` state space can contribute.

Repair:
- never equate the full global convolution with a semiprime indicator;
- use the convolution identity only on already-certified physical `D_{1,2}` states;
- define the theorem-facing weighted object explicitly as a prime triple sum `p+rq=N`.

## 4. Exact theorem reduction

Let

`rho=log r/log(rq)`

with canonical distinct semiprime `r<q`.

For fixed `0<sigma<1/2`, define

`a=1/(1-sigma)`.

Then

`a-1=sigma/(1-sigma)`

and exactly

`rho>sigma <=> r>q^(a-1)`.

Define the central weighted bad sum

`T_sigma=2 sum log p log r log q`

over prime triples `p+r q=N` with `r<q`, `rho>=sigma`, and both `p` and `rq` central.

On every retained state,

`log r log q = rho(1-rho) log^2(rq)`.

Since `rho(1-rho)` is increasing on `[0,1/2]`,

`>=sigma(1-sigma)log^2(rq)`.

Thus each bad state contributes at least

`(2 sigma(1-sigma)-o(1))(log N)^3`.

Consequently

`B_sigma <= T_sigma / [(2sigma(1-sigma)-o(1))log^3 N] + o(CN/log^2N)`.

If a future theorem gives

`T_sigma <= (kappa+o(1)) C(N)N log N`,

then

`B_sigma <= [kappa/(2sigma(1-sigma))+o(1)] C(N)N/log^2N`.

Runbo gives total count coefficient `1.9728`. Therefore it is sufficient that

`kappa < 2*1.9728*sigma(1-sigma)`

or

`kappa < 3.9456 sigma(1-sigma)`.

This is the exact successor theorem constant.

## 5. Hardy--Littlewood calibration

Classification: heuristic only.

The standard raw semiprime density model on the `C(N)N/log^2N` scale has differential shape

`2 d rho/[rho(1-rho)]`.

The new logarithmic weight on a central distinct semiprime is

`2 rho(1-rho)(log N)^3`.

The shape factors cancel, predicting weighted density

`4 C(N)N log N d rho`.

Hence heuristic

`kappa_HL(sigma)=4(1/2-sigma)=2-4sigma`.

Solving

`4(1/2-sigma)=3.9456sigma(1-sigma)`

gives

`sigma=0.294895665936749...`

and

`a=1/(1-sigma)=1.418229830239982...`.

Important: this is not a proved restricted-Goldbach threshold.

## 6. Classical positive-sieve sanity check

Frozen G845/G805's classical fixed-`r` upper sieve has raw leading kernel

`8 d rho/[rho(1-rho)^2]`.

Multiplying by the same central logarithmic state weight gives leading weighted kernel

`16 d rho/(1-rho)`

on the `C(N)N log N` scale.

Thus the architecture diagnostic is

`kappa_BV,w(sigma)=16 log(2(1-sigma))`.

Solving

`16 log(2(1-sigma))=3.9456sigma(1-sigma)`

gives

`sigma=0.468336451249030...`

and

`a=1.880888773265133...`.

This is slightly worse than the frozen raw classical threshold

`a_BV=1.880577423557...`.

Therefore the generalized-von-Mangoldt weight supplies no free improvement if inserted into the same positive upper-sieve architecture.

This comparison is recorded as an architecture diagnostic, not promoted as a new independent theorem.

## 7. Primary-source nonattachment audits

### Fouvry--Shparlinski 2011

Local text:
`outputs/G720/sources/fouvry_shparlinski_2011.txt`

SHA-256:
`ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

Read Theorem 3.3 and main application.

The theorem averages prime exponential sums over moduli; the paper's ternary quadratic form is

`p1 p2 + p2 p3 + p1 p3 == 0 mod q`.

No literal theorem for fixed equality `p+rq=N` with relative factor localization was found.

Classification: nonattachment.

### Banks--Shparlinski 2025

Primary TeX:
`outputs/G664/sources/banks_shparlinski_2506.08787/GoldbachMobius.tex`

SHA-256:
`4079a3adb195e9e610056813b6e893151bbab53ee55f3addff7da8c084433fdb`.

The paper's main long-interval framework treats ternary equations

`f(n1)+g(n2)+wp(n3)=M`

with Möbius weights.

Its introduction explicitly states that binary analogues remain out of reach, similar to binary Goldbach.

Therefore no theorem in that source supplies the fixed-target weighted binary/prime-product estimate needed by G908.

Classification: nonattachment.

## 8. Diagnostic checker

Created `outputs/G908/checker.py`.

Dependency-free standard Python only.

Checks:
- generalized von Mangoldt identity for all `2<=n<=5000`;
- exact branch values on primes, distinct semiprimes, and prime squares;
- conversion between `sigma` and `a`;
- bisection for HL diagnostic root;
- bisection for classical weighted-kernel diagnostic root.

Output saved to `outputs/G908/checker_output.txt`:

`identity_cases=4999 max_identity_error=4.619e-14`

`distinct_semiprime_cases=1346 square_cases=19`

`HL_sigma=0.294895665936749 HL_a=1.418229830239982`

`BV_sigma=0.468336451249030 BV_a=1.880888773265133`

`HL_kappa=0.820417336253005 requirement=0.820417336253004`

`BV_kappa=0.982444219091362 requirement=0.982444219091361`

`checks=PASS`

Finite checks are evidence only.

## 9. Final mathematical classification

Proved:
- exact identity `Lambda_2-Lambda log=Lambda*Lambda`;
- exact branch values;
- one-count cleanup;
- endpoint cleanup;
- square cleanup;
- exact shape relation;
- weighted projector implication and required coefficient `3.9456sigma(1-sigma)`.

Heuristic:
- Hardy--Littlewood weighted coefficient `2-4sigma`;
- diagnostic potential threshold `a≈1.41822983024`.

Open:
- a fixed-target theorem establishing the needed bound for `T_sigma` with sufficient constant in any materially new range;
- any unconditional restricted-Goldbach improvement from this wildcard;
- binary Goldbach.

## 10. Completion notes

The protocol asks every substantive step to leave a trace. Because the child is restricted to writes under `outputs/G908`, this TRACE is the task-local activity record; no shared `audit/ACTIVITY.jsonl` mutation was made by this child.

No files outside `outputs/G908` were created or edited.
