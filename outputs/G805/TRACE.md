# G805 TRACE

Date: 2026-09-01

## Task

Alternative independent derivation of an explicit upper bound for

\[
B_a(N)=\#\{N=p+rq:\ p,r,q\text{ prime},\ r\le q,\ r>q^{a-1}\}
\]

for one fixed adversarial sufficiently large even `N`. Required target: any explicit coefficient below `1.9728` for some `a<2` is valuable; do not copy Bado's decomposition; preserve one-count/signs; primary-source/status audit; write only under `outputs/G805`.

## Session / plan

Durable Local Shell logical session started:

`s_3360d1b0639b64d806be2f38`

Plan:

1. locate definitions and admissible frozen inputs;
2. derive an independent switching/sieve bound;
3. verify positive external inputs and source status;
4. write, validate, hash/freeze, secret-scan, complete.

The connector did not expose an `active_run.run_id`; calls therefore used `session_run_id=null` while retaining the durable logical session id.

## Chronology

### 1. Protocol / task read

Read `tasks/G805.md` and `00_RESEARCH_PROTOCOL.md` before writing output. Confirmed fixed-target rule, no Lean/lake, no push, output scope `outputs/G805`, external theorem provenance, final hash/read-only/secret scan requirement.

### 2. Initial workspace reconnaissance and contamination log

A broad workspace keyword search for `B_a(N)`, `1.9728`, `1.768`, and `Bado` returned snippets from sibling outputs. Before an independent proof was frozen, those snippets exposed:

- the competing baseline shape `4(2-a-log(a-1))`;
- the advertised refined endpoint near `a=1.768`.

No sibling RESULT/TRACE or Bado proof/decomposition was opened at this stage. Because the task requested comparison only after freezing, this accidental snippet exposure is a real audit caveat. G805 therefore does **not** call itself strict-blind.

To reduce anchoring, the independent route was deliberately restricted to the classical level-`1/2` Bombieri--Vinogradov plus ordinary linear upper sieve, which naturally produces a different coefficient.

### 3. False start: direct two-dimensional Selberg sieve

I first considered, for fixed `r`, applying a direct two-linear-form Selberg sieve to `q` and `N-rq`. A constant-normalization check exposed a factor-of-two/four ambiguity: the oldest Selberg twin-prime upper bound is much weaker than the modern one-dimensional prime-preserving sieve bound. A web/source check of Selberg's 1950 ICM survey confirmed that his direct sieve bound is many times the conjectural twin-prime asymptotic.

This route was discarded rather than risking a false coefficient. Key lesson: keep `q` as an actual prime and sieve only `N-rq`; then Bombieri--Vinogradov controls the progression error and the dimension is one.

### 4. Independent geometric split

Put `b=a-1`, `beta=b/(1+b)=(a-1)/a`, `R0=N^beta`.

From `r>q^b` and `p=N-rq>0`:

`q<min(r^(1/b),N/r)`.

The bounds cross at `r=R0`. This gave two branches:

- Branch I: `r<=R0`, `q<r^(1/b)`;
- Branch II: `R0<r<=sqrt(N)`, `q<N/r`.

This immediately showed that the task's true bad condition is not literally the same as imposing the smaller-factor cutoff `r>=N^beta`; the sub-threshold branch must be estimated.

### 5. Fixed-r one-dimensional sieve calculation

For prime `r\nmid N`, define

`A_r(X)={N-rq : q<=X prime}`.

For squarefree `d` composed of odd primes not dividing `Nr`, divisibility by `d` is equivalent to

`q == N*r^{-1} (mod d)`.

Thus the remainder is a prime-counting progression error and classical Bombieri--Vinogradov applies uniformly in the residue.

Take level

`D=X^(1/2)/(log X)^B`

and sieve threshold

`z=D^(1/2)`, so `s=log D/log z=2` and standard linear-sieve `F(2)=e^gamma`.

The local product is

\[
V_{N,r}(z)=\prod_{2<\ell<z,\ell\nmid Nr}(1-1/(\ell-1)).
\]

Using

`(ell-2)/(ell-1)=(1-1/ell)(1-1/(ell-1)^2)`

and Mertens gives

\[
V_{N,r}(z)\le (2e^{-\gamma}+o(1))C(N)\frac{r-1}{r-2}/\log z.
\]

Combining `pi(X)~X/logX`, `F(2)=e^gamma`, and `log z=(1/4+o(1))log X` yields the fixed-r upper bound

\[
(8+o(1))C(N)\frac{r-1}{r-2}\frac{X}{\log^2X}.
\]

This settled the earlier factor ambiguity: **8**, not 4, is the natural coefficient at the ordinary level-`1/2` interface in the project's `C(N)` units.

### 6. Small-p endpoint correction

Because a prime value `p=N-rq<z` is removed by the sifted set, those target triples were stripped globally before applying the sieve. For all relevant `X`, `z<=N^(1/(4a)+o(1))`. A fixed prime `p` determines `N-p`; if this is a semiprime it has at most one canonical factorization `r<=q`. Hence the stripped target mass is at most `pi(N^(1/(4a)+o(1)))=o(N/log^2N)`.

### 7. Exceptional r dividing N

If prime `r|N`, then `p=N-rq` is divisible by `r`. If `p` is prime, `p=r`; at most one `q` can occur. Total `O(omega(N))`, negligible.

### 8. Branch I estimate

For `r<=R0`, take `X_r=r^(1/b)`.

Very small `r<=N^(beta/2)` were bounded even without requiring `p` prime:

\[
\sum\pi(r^{1/b})\ll N^{1/2+o(1)}.
\]

On the remaining power-sized range, the fixed-r sieve main terms sum by PNT/partial summation to

\[
\ll C(N)N/\log^3N,
\]

because `R0^(1+1/b)=N`. The summed BV errors are `O_A(N/log^A N)`.

Conclusion:

\[
B_a^{(<R0)}(N)=o(C(N)N/\log^2N).
\]

This is one of G805's main independent contributions: the true bad set below the simplified `N^beta` threshold is coefficient-negligible.

### 9. Branch II estimate and integral

For `R0<r<=sqrt N`, set `X_r=N/r` and drop `q>=r` after embedding the target in a positive larger set.

Summation gives

\[
B_a^{(>=R0)}(N)
\le(8+o(1))C(N)N
\sum_{R0<r<=sqrt N\atop r\ prime}\frac{1}{r\log^2(N/r)}.
\]

PNT/partial summation, `r=N^t`, gives kernel

\[
\frac{dt}{t(1-t)^2}.
\]

The antiderivative is

`log(t/(1-t))+1/(1-t)`.

At `t=1/2` it is `2`; at `t=beta=(a-1)/a` it is `log(a-1)+a`. Therefore

\[
K_{BV}(a)=8(2-a-\log(a-1)).
\]

### 10. Diagnostic arithmetic

Python diagnostic only, not proof:

- `K_BV(1.9)=1.6428841252626118`;
- margin below `1.9728` = `0.32991587473738826`;
- unique crossing `K_BV(a)=1.9728` at `a=1.880577423557391...`;
- `K_BV(1.768)=3.9677243666757187`, so this classical route does not reach the claimed refined endpoint.

### 11. Independent freeze

Wrote `outputs/G805/INDEPENDENT_FREEZE.md` before opening sibling RESULT files.

SHA-256:

`f1a329366784fc55d58e1e549d551c56159b5e2cda32e433f0dc8daf41c74c8e`

Set the file read-only. The first PowerShell hash/read-only command failed due quoting/variable expansion; no file mutation occurred from that failed command. Re-ran with `certutil` + `attrib`, succeeded.

### 12. Post-freeze sibling comparison

Only after the independent file was frozen, opened:

- `outputs/G771/RESULT.md`;
- `outputs/G796/RESULT.md`.

Findings:

1. G796 gives `K0(a)=4(2-a-log(a-1))` from a stronger switched/well-factorable package.
2. G805 and G796 agree exactly on the geometric kernel `1/[t(1-t)^2]`, lower endpoint `beta=(a-1)/a`, singular-series normalization, and no factor-2 multiplicity.
3. The factor-of-two difference is analytic: ordinary BV level `1/2` versus switching/well-factorable improvement.
4. G796's simplified set uses `small factor >=N^beta`; G805 independently shows the portion of the actual task-defined bad set below `N^beta` is lower-order. This repairs the set-equivalence gap at main coefficient scale.
5. Bado's refined `1.768` still requires further saving; G805 does not validate it numerically.

### 13. Primary-source / status checks

Read/checked:

- Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, official Mathematical Reports 2026 PDF. Theorem 1.1 and the exact `C(N)` definition were read directly; web PDF pages 1–2 were visually/screenshotted. Current official issue and author list checked. No erratum/correction/withdrawal found in targeted searches.
- Jiamin Li--Jianya Liu, arXiv `2606.05224v2`, local cached primary text. Read equation (1.11), Lemma 2.3, Lemma 3.1 and bibliography around the standard linear sieve/BV inputs. Current arXiv v2 status checked; no withdrawal notice found.
- H. Iwaniec, *A new form of the error term in the linear sieve*, Acta Arith. 37 (1980), 307–320. Official IMPAN bibliographic/current record checked; DOI `10.4064/aa-37-1-307-320`.
- E. Bombieri, *On the large sieve*, Mathematika 12 (1965), 201–225. Publisher/MathNet version-of-record metadata checked; DOI `10.1112/S0025579300005313`.
- Bado post-freeze status: August 2026 ResearchGate preprint only in targeted search; no arXiv/journal/correction/withdrawal found. Not used positively.

No theorem depending on averaging the target `N` was used.

### 14. Corollary check

Runbo Li's published lower bound counts prime complements and semiprime complements. Prime complements are automatically good (`r=1`); each semiprime has a unique canonical factorization `r<=q`; the possible complement `1` contributes at most one and is negligible.

Thus for any fixed `a>1.880577423557391...`, the strict coefficient gap implies `B_a(N)<D_{1,2}(N)` for all sufficiently large even `N`, giving Proposition `(1+a)`. At `a=1.9` the margin is large.

This is a restricted almost-prime corollary, not binary Goldbach.

## Final claim status

- `proved_lemma`: G805 bad-semiprime bound with coefficient `8(2-a-log(a-1))`.
- `proved_lemma`: sub-`N^beta` part of the true bad set is lower-order.
- `literature`: standard BV / linear sieve; Runbo Li `1.9728` theorem.
- `comparison only`: G796 factor-4 baseline; Bado refined endpoint.
- `open`: endpoint `1.768` audit and all movement toward binary Goldbach.

Goldbach remains OPEN.
