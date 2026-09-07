# G1065 TRACE

Date: 2026-09-03  
Authoritative logical session: `s_5169109458bdd23b7642b87a`

## 1. Task and discipline

Task: `G1065 - Sub-quarter exceptional matched theorem`.

Objective: for `K<q_*^(1/4)`, exploit synchronized exceptional-zero / fixed-target / target-sharing structure rather than generic scalar character sums, seeking a fixed conductor-power gain on any nonempty sub-quarter corridor.

Discipline maintained:

- one fixed adversarial sufficiently large even target `N`;
- no target averaging;
- preserve exact physical one-count and Möbius/kappa/root-number/Buchstab chronology;
- no sign reused after positivity;
- distinguish exact algebra, frozen project input, current primary-source literature, candidate reasoning and diagnostics;
- no Lean/lake;
- no push/reset/rebase/clean;
- task artifacts written only under `outputs/G1065`.

G1065 is not marked STRICT BLIND, so comparison with existing sibling finals was legal provided unfinished artifacts were explicitly classified by provenance.

## 2. Durable-session recovery

The original G1065 worker had already created and bound logical session

` s_5169109458bdd23b7642b87a `.

On the 2026-09-03 continuation, a duplicate logical session `s_1409034695a26ea54b3d6077` was initially created before the existing binding was discovered. The command

```text
python -m lws child-bind-session goldbach-g1065-260901 --session-id s_1409034695a26ea54b3d6077
```

was correctly rejected by LWS because the durable child already belonged to a different session. No file was written from that duplicate session. The active per-user LWS registry was then inspected read-only and showed

```text
goldbach-g1065-260901 -> lsm_session_id=s_5169109458bdd23b7642b87a
```

The original session was resumed with takeover. The duplicate session was subsequently cancelled. All final G1065 work belongs to the original authoritative session.

## 3. Protocol and dependency audit

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G1065.md`.

On 2026-09-03 the following positive project inputs were recomputed against their `RESULT.sha256` sidecars and checked read-only:

```text
G716  c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371
G939  832adb8c2e81178ca6baec776d9213c8b5a6f4b1efe41f743723b89e528b6364
G940  819a707d74b3e72ec1702235de1f5aa4a811be0d2da2929e07ce1144da3219d6
G999  fa7678d06c9ad455ef606eeb1d1a805ea0d0b69641b37017a19c7ba7a537d034
G1059 b516380dab59c63e3a9742e0d10d8c1ca8091d0d84c276693b742a4838f7b213
G879  b530a15626751b5fa60eaf65ef86f88480d143271d31ff9a3e5e9ae742ebb5bc
G882  d853d388c7b24617ea2ae92995e5858fa9037b1ec8ebc72c584e5a8ea9107311
```

All matched.

`outputs/G942/RESULT.md` was inspected for scope comparison. It had no `RESULT.sha256` and was not read-only, so it was treated as an unfinished/current sibling artifact and was not used positively.

`G1001` was read as historical/frozen context only. Its claimed `(log log N)^(-1/8)` quantitative sub-quarter theorem is not used: frozen G1059 already proved that its use of Granville--Soundararajan Theorem 1.4 exceeds the theorem's explicit amplitude ceiling.

## 4. Current primary-source audit

Two external theorems are used positively in the new G1065 theorem and were rechecked from current primary sources.

### Granville--Soundararajan

A. Granville, K. Soundararajan, *Large character sums: Burgess's theorem and zeros of L-functions*, arXiv:1501.01804v2.

Current arXiv record checked 2026-09-03:

- submitted v1 2015-01-08;
- current v2 last revised 2017-06-20;
- no later arXiv version or withdrawal shown.

Theorem 1.4 was read with the exact source range inherited from Theorem 1.3:

```text
exp(sqrt(log q)) <= x <= sqrt(q)
1 <= N <= (log x)^(1/100)
```

and, for a character of order `k`, zero-count parameter lower condition `(cN)^(2k^2)`. For the quadratic case `k=2`, this is `(cN)^8`. The theorem forces at least `M/400` zeros in its printed near-1 region.

### Benli--Goel--Twiss--Zaman

K. Benli, S. Goel, H. Twiss, A. Zaman, *Explicit Deuring--Heilbronn phenomenon for Dirichlet L-functions*, arXiv:2410.06082v3.

Current arXiv record checked 2026-09-03:

- current v3 last revised 2026-01-08;
- related DOI `10.1090/proc/17450`;
- no later version or withdrawal shown.

Corollary 1.1 was read directly. For `T>=4`, `q>400000`, and exceptional zero `beta_1>1-1/(10 log q)`, every other low-height zero has explicit repulsion with constants

```text
c1=10, c2=1, c3=107, c4=1/16.
```

The source formula is reproduced in RESULT.md.

The previous worker also checked Granville--Mangerel and the Kerr--Klurman--Thorner line as audit sources. They are not positive premises of the final G1065 theorem.

## 5. Physical starting row and sign chronology

Frozen G939 supplies the repaired literal physical factor cell

```text
S_A(K;m) = sum_{k~K} chi_*(k) (log k) k^(-beta_*) F(log(k^2/m)).
```

The full ratio Fourier line has already been restored before this expression is treated as a physical `k` sum.

The factor-side Möbius sign that generated the exceptional denominator pole is spent. G1065 uses only the still-live `chi_*(k)` sign in the scalar prefix/Abel estimate. After the estimate, all external state is restored positively. No sign is reused.

## 6. New fixed-subquarter zero-forcing derivation

Fix constants

```text
0 < theta0 < theta1 < 1/4.
```

Take a prefix endpoint `x` in any fixed bounded-multiple enlargement of

```text
q_*^theta0 <= x <= q_*^theta1.
```

For sufficiently large `q_*`, all such endpoints lie in a buffered compact exponent corridor still contained in `(0,1/4)`. Thus

```text
exp(sqrt(log q_*)) <= x <= sqrt(q_*).
```

Suppose a prefix is larger than the desired conductor-log scale and define

```text
Namp = x / |sum_{n<=x} chi_*(n)|.
```

Within the GS source range `Namp <= (log x)^(1/100)`, choose zero-count parameter

```text
M ~ max(large absolute constant, Namp^8).
```

Then

```text
M << (log x)^(8/100) << (log q_*)^(2/25),
```

and `M <= (log x)/2` for sufficiently large conductor.

On `x=q_*^(theta+o(1))`, the GS forced-zero radius is

```text
R_GS << M log q_* / (log x)^2
     << (log q_*)^(2/25 - 1)
     =  (log q_*)^(-23/25).
```

Frozen G1059 gives synchronized scale

```text
1-beta_* << (log N)^(-73/100),
log q_* << (log log N)^4.
```

BGTZ then gives for every other low-height zero

```text
1-Re(rho) >> (log log N)/log q_* >> (log q_*)^(-3/4).
```

Since

```text
23/25 > 3/4,
```

`R_GS=o(R_DH)`. For sufficiently large `N`, the GS disk lies inside a region containing at most the one simple exceptional zero, but GS forces more than one zero. Contradiction.

Therefore uniformly on every fixed compact sub-quarter corridor

```text
sum_{n<=x} chi_*(n) << x/(log q_*)^(1/100).
```

This is the new positive G1065 theorem.

## 7. Abel transfer

Because dyadic cell endpoints are fixed multiples of `K`, the buffered corridor supplies the same prefix bound at every endpoint needed for interval differencing.

Frozen G939 gives the physical weight variation bound

```text
||A||_infty + integral |A'|
  << K^(-beta_*) (1+log K) (log N)^C_F.
```

Abel summation then gives the RESULT estimate

```text
|S_A(K;m)|
 << (log q_*)^(-1/100)
    K^(1-beta_*) (1+log K) (log N)^C_F.
```

No target average or conductor average is introduced.

## 8. Why no fixed conductor power follows

The exact GS source ceiling is

```text
Namp <= (log x)^(1/100).
```

A relative conductor-power saving `q_*^-delta` would require using the zero-forcing contradiction at amplitude denominator comparable with `q_*^delta`, which is far outside that hypothesis. Thus this source interface cannot produce the requested fixed conductor power.

This is a source-interface obstruction, not a theorem that no future method can work.

## 9. Generic Burgess sub-quarter exponent check

For fixed `r`, the standard relative Burgess conductor exponent at interval scale `H=q_*^theta` is

```text
E(theta,r) = -theta/r + (r+1)/(4r^2)
           = ((1/4-theta)r + 1/4)/r^2.
```

For every `theta<1/4` and finite `r`, `E(theta,r)>0`. So scalar fixed-`r` Burgess has the wrong conductor-power sign throughout the strict sub-quarter range.

## 10. Exact synchronized-factor resonance

To avoid relying on the defective G1001 quantitative theorem, the factor-coupling identity was independently reconstructed from frozen G716.

G716 gives on nonzero matched support

```text
M_h = c_h - a_h v n,
chi_*(M_h) = sigma(r_h^*) chi_*(-a_h) chi_*(v) chi_*(n).
```

The physical factorization is

```text
M_h = k E'.
```

Multiplicativity gives

```text
chi_*(M_h)=chi_*(k)chi_*(E').
```

Hence

```text
chi_*(k) chi_*(E') chi_*(v) chi_*(n)
  = sigma(r_h^*) chi_*(-a_h).
```

All visible exceptional character values therefore collapse to a fixed row orientation. They cannot be treated as independent bilinear amplifiers.

## 11. Remaining live pre-third packet

Frozen G716's honest pre-third interface retains

```text
mu(v) chi_*(v)
```

before the third contour. Expanding the numerator derivative exposes `chi_*(k)`, so the live signed pair is

```text
mu(v) chi_*(v) chi_*(k).
```

This is the remaining genuinely new joint object.

The one-dimensional Dirichlet series of `mu(v)chi_*(v)` is `1/L(s,chi_*)`; the exceptional zero is therefore a pole in that direction. Completing the usual third contour recreates the exceptional main term rather than giving a free cancellation factor. A successful theorem must act jointly on `(v,k)` before that pole is taken and before positivity.

## 12. Target-sharing interpretation

Frozen G716 gives

```text
q_*/(q_*,2) | c_h,
r_h^* = q_*/(q_*,c_h) in {1,2}.
```

This is exact support sparsity, but at one fixed target it does not provide a proved `q_*^-delta` density factor. Synchronization leaves one conductor `q_*`; `h,t_h,g_h,r_h^*` are selectors of the same one-count tuple rather than independent averaging variables.

Frozen G879 shows their legal restoration is fixed-polylogarithmic and reciprocal. No target-sharing sign or divisor-family cancellation is credited here.

## 13. Successor theorem

The sharp clean successor is a theorem for the full zero-extended pre-third packet, on some fixed

```text
0<theta0<theta1<1/4,
```

of the form

```text
|P_{theta0,theta1}|
  << q_*^-delta * (natural physical absolute envelope)
```

for one fixed `delta>0`, uniformly over all legal fixed-target matched states while retaining the complete one-count/localizer/affine/primitive-g structure.

Frozen G882 gives `q_* >>_C (log N)^C` for every fixed `C`, so any such conductor power would absorb every fixed-polylog restoration cost. More generally the weaker sufficient asymptotic condition is

```text
-log E(q_*,N) / log log N -> +infinity.
```

No theorem of this strength is established.

## 14. Diagnostics

Created `CHECKER.py` under `outputs/G1065`. It is standard-library only and checks:

- positivity of the fixed-r Burgess defect on many rational sub-quarter test exponents and `2<=r<=200`;
- `8/100=2/25` and resulting forced-disk exponent `23/25`;
- strict separation `23/25>3/4`;
- finite sign-model instances of the multiplicative resonance identity.

Diagnostics are finite/algebraic only.

## 15. Final mathematical classification before administrative freeze

- fixed compact sub-quarter prefix `(log q_*)^-1/100` gain: **new proved lemma**;
- literal weighted physical `k` cell same relative gain: **new proved component estimate**;
- fixed conductor-power scalar or full matched gain: **not established / open**;
- G1001 `(log log N)^(-1/8)` theorem: **not used; source-range defect per frozen G1059**;
- full matched character factors as independent oscillations: **refuted by exact resonance**;
- pre-third `mu(v)chi(v)chi(k)` packet fixed-power theorem: **open**;
- H4: **open**;
- binary Goldbach: **open**.

Administrative completion steps after this TRACE draft: execute checker, scope/diff validation, secret scan, compute/freeze `RESULT.md`, write `RESULT.sha256`, then durable-complete the child and finish the logical session.

## 16. Administrative validation and freeze

Final checker output:

```text
G1065 DIAGNOSTIC CHECK PASS
burgess_subquarter_defect_checks 1194
zero_disk_exponent_checks 3
resonance_sign_model_checks 32
finite checks are diagnostic only
```

Scoped validation before freeze:

- `git diff --check -- outputs/G1065`: clean;
- `git status --short -- outputs/G1065`: only the new task-owned `outputs/G1065/` directory;
- Local Shell secret scan on `outputs/G1065/**`: zero findings.

Final frozen `RESULT.md` SHA-256:

```text
642d0ac8e122f095e9eacc17573d857b817ab1504ba9938e47980f66b8e18a02
```

`RESULT.sha256` was written with that value and `RESULT.md` was set read-only. A final sidecar/hash/read-only check passed immediately before durable child completion.

## 17. Durable completion

LWS durable child completion succeeded:

```text
child_task_id=goldbach-g1065-260901
durable_task_status=completed
legacy_task_state=COMPLETED
completion_ref=642d0ac8e122f095e9eacc17573d857b817ab1504ba9938e47980f66b8e18a02
```

The completion reference is exactly the frozen `RESULT.md` SHA-256 above.
