# G791 TRACE — corrected cross-Omega hard-divisor covariance extra-log search

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g791-260901`  
Logical session: `s_74306dc13cdb723a8d1b31f7`  
Closeout continuation timestamp: 2026-09-01 10:07:39 +0800

## T1 — task/protocol fence

Read `00_RESEARCH_PROTOCOL.md`, `tasks/G791.md`, `tasks/G791_PROMPT.txt`, and the repository policy before substantive work.

Hard constraints applied throughout:

- fixed adversarial even `N`; no target averaging used;
- preserve physical Möbius/Ramanujan/root-number signs until explicitly consumed;
- no sign was reused after a positive norm;
- no Lean/lake command;
- no push;
- writes confined to `outputs/G791`;
- finite/exponent checkers are diagnostic, not proof of an infinite theorem;
- Goldbach remains OPEN unless independently audited complete proof exists.

The Local Shell durable logical session was started and bound to child id `goldbach-g791-260901`.

## T2 — frozen corrected starting point

Read hostile repair Route371 and frozen/hash-valid G718/G740. G740's `RESULT.md` was independently checked read-only with matching SHA-256 before use.

Maintained corrected state at fixed physical `(q,j)`:

```text
G=(q,j), R0=q/G,
v|G, w|R0, d=R0/w,
omega_{v,w}=mu(R0)/G * mu(v)v/[w phi(v)phi(w)].
```

G740's exact cross-Omega compression gives, for composite incidence `d`,

```text
S_G(d)=F(G)=mu(G)/phi(G),
```

with a distinct explicit correction on prime `d`, and `d=1` centered away. The fixed-`q` apparent `mu(w)mu(d)` has already reassembled to the constant `mu(R0)` and therefore is not a second reusable sign.

## T3 — delete only the source-legal principal/boundary pieces

Used G740 exactly within its certified scope:

1. smooth conductor-only `mu/phi` principal baseline may be made arbitrary-log small;
2. composite restriction leaves an explicit prime-boundary `O(1/log)` component;
3. neither statement controls the discontinuous hard selector `1_{d|N-jp1p2}` by itself.

G791 therefore separates the prime-`d` boundary explicitly and attacks only the remaining composite hard incidence. It does **not** re-promote the smooth Mertens lemma to the hard selector.

## T4 — exact post-boundary Möbius coefficient

On a clean corrected cross-conductor slice with fixed `(G,w)` and varying squarefree composite `d`, G740's coefficient is

```text
mu(R0)/G * F(G) / [w phi(w)],  R0=wd.
```

Using squarefree coprimality and `F(G)=mu(G)/phi(G)`, this is exactly

```text
C(G,w) * mu(d),
C(G,w)=mu(G)mu(w)/[G phi(G) w phi(w)].
```

This is a genuine surviving cross-conductor Möbius sign because here the physical conductor changes with `d`; it is not the forbidden fixed-`q` reuse of `mu(w)`.

`checker.py` verifies this identity exhaustively for small squarefree coprime triples `(G,w,d)`.

Classification: `proved_lemma` by algebraic factorization, with the checker only diagnostic.

## T5 — exact centered character covariance

On the clean unit face `(d,Nx)=1`, `x=jp1p2`, orthogonality gives

```text
1_{d|N-x} - 1/phi(d)
 = 1/phi(d) * sum_{chi mod d, chi != chi0} chi(x) conjugate(chi(N)).
```

Thus the hard signed shell is exactly

```text
sum_d mu(d) W(d/D) [1_{d|N-x}-1/phi(d)]
 = sum_d mu(d)/phi(d) W(d/D)
   sum_{chi != chi0 mod d} chi(x) conjugate(chi(N)).
```

No absolute values or positive character norms were taken in this step.

Classification: `proved_lemma` on the stated unit face.

## T6 — new primitive-character-conductor lift

Group each nonprincipal character modulo squarefree `d` by its unique primitive conductor `r>1`, writing

```text
d=r b, (r,b)=1.
```

Because `d` is squarefree,

```text
mu(d)/phi(d) = [mu(r)/phi(r)] [mu(b)/phi(b)].
```

Hence, with the inherited unit masks retained,

```text
sum_d mu(d) W(d/D) Delta_d(x;N)
 = sum_{r>1} mu(r)/phi(r)
   sum_{chi* primitive mod r} chi*(x) conjugate(chi*(N))
   sum_b mu(b)/phi(b) W(rb/D),
```

where the precise inner `b` support also carries `(b,rNx)=1` and any exact descendant/localizer masks inherited from the physical packet.

This `b=d/r` is a **character-induction lift**, not G718's physical inducing lift. Conflating them would violate the one-count ledger.

`checker.py` verifies the exact coefficient factorization `mu(d)/phi(d)=mu(r)mu(b)/[phi(r)phi(b)]` for small squarefree `d`.

Classification: `proved_lemma` / exact re-indexing.

## T7 — what the new factorization does and does not buy

If `b` is genuinely long and its remaining dependence is smooth, the inner `mu(b)/phi(b)` direction resembles G740's source-legal smooth Mertens coordinate. But G791 does not prove arbitrary-log deletion uniformly through every `b`-dependent target/unit/descendant mask.

The literal near-primitive character collar has `r~d`, hence `b=N^{o(1)}` (often bounded/polylogarithmic). That collar has no long Möbius direction and remains a fixed-target non-positive character covariance.

Therefore the new factorization localizes the remaining obstruction but does not prove the requested `L^-delta` gain.

## T8 — divisor switching hostile check

For the hard shell let

```text
M=N-jp1p2.
```

On the critical M2 geometry there is a legitimate subrange with

```text
|M| ~ Q^2, d ~ Q.
```

Writing `M=de`, divisor switching gives `e=M/d ~ Q`. Thus the central hard shell is self-dual: switching does not uniformly shorten the divisor variable.

The exact full-tail Möbius identity

```text
sum_{d|M,d>U} mu(d) = - sum_{d|M,d<=U} mu(d)
```

is recorded only as algebra; it supplies no analytic saving by itself. `checker.py` verifies this complement identity and model `M=D^2,d~D => e~D` scale geometry.

Classification: `proved no-free-lunch scale lemma`.

## T9 — Ramaré one-count audit

For squarefree `d>1`, used only the exact identities

```text
mu(d) = -(1/omega(d)) sum_{p|d} mu(d/p),
mu(d) log d = -sum_{p|d} mu(d/p) log p.
```

The apparent factor `1/log d` in the second form is exactly paid by

```text
sum_{p|d} log p/log d = 1.
```

Therefore triangle inequality, Cauchy, or any positive norm over the designated prime `p|d` gives no free negative logarithm. A gain would require a genuinely signed bilinear cancellation across `d=pe` before positivity.

`checker.py` verifies the unweighted one-count identity on small squarefree `d`.

Classification: exact algebra / no-free-lunch.

## T10 — direct primary-source audit: Assing–Blomer–Li

Directly inspected the primary PDF:

```text
Edgar Assing, Valentin Blomer, Junxian Li,
"Uniform Titchmarsh divisor problems",
arXiv:2005.13915.
```

Theorem 1.1 gives a Titchmarsh divisor asymptotic with error `O_A(X(log X)^(-A))` uniformly for long positive/negative shift `f` under the printed scale hypotheses. The paper's introductory discussion explicitly emphasizes uniformity in the shift.

This is relevant evidence that long fixed shifts are not themselves fatal. It does **not** directly match G791: its basic arithmetic input is one von Mangoldt variable against a divisor-type shifted function, while G791 retains a sparse product `x=j p1 p2` together with a signed modulus shell `mu(d)` and corrected descendant masks. No theorem number from this source is claimed to cover the G791 triple-product shell.

Classification: primary-source comparison / no direct attachment.

## T11 — direct primary-source audit: Maynard

Directly inspected the primary PDF:

```text
James Maynard,
"Primes in arithmetic progressions to large moduli II: Well-factorable estimates",
arXiv:2006.07088.
```

Definition 2 requires a weight to be **triply well factorable** for every factorization of its level. Theorem 1.1 then gives prime-AP distribution for moduli up to `x^(3/5-epsilon)` with such weights.

G791 does not possess a proof that the exact localized Möbius modulus weight `mu(d)W(d/Q)` together with its corrected masks is triply well factorable in Maynard's sense. Ramaré's one-count decomposition is not such a proof.

Therefore Maynard's theorem is not imported positively for the hard shell.

Classification: primary-source hypothesis mismatch / no direct attachment.

## T12 — direct primary-source audit: Blomer–Pascadi 2026

Directly inspected the primary PDF:

```text
Valentin Blomer, Alexandru Pascadi,
"Bilinear forms with Kloosterman sums via quadratic characters",
arXiv:2607.24311v1, 27 Jul 2026.
```

Theorem 1.1 states, for arbitrary modulus `c`, equal interval lengths at most `P`, a bound with factors

```text
P^(1/8)/c^(3/32),
P^(5/16)/c^(3/16),
P^(2/3)/c^(7/18).
```

Taking the potential M2 interface `c~Q`, `P=Q^beta`, the three saving exponents are

```text
3/32 - beta/8,
3/16 - 5 beta/16,
7/18 - 2 beta/3.
```

They are all positive on every compact substrip `4/7 < beta < 7/12`; the third reaches zero exactly at `beta=7/12`. The paper also states its all-modulus nontrivial range extending up to `P<c^(7/12-epsilon)`.

`checker.py` verifies these exponent inequalities exactly with rational arithmetic.

This is **not** claimed as a theorem for G791. A missing coherent transformation must still convert the full corrected signed hard divisor/character covariance to the bilinear Kloosterman form while preserving the full prime Fourier vector, unit masks, descendants, and cross-conductor sign before positivity.

Classification: literature-dependent conditional successor endpoint only.

## T13 — resulting theorem target

After the exact reductions, the remaining useful theorem can be phrased as a fixed-target signed covariance estimate for the near-primitive character collar:

```text
sum_{r~Q} mu(r)/phi(r)
  sum_{chi* primitive mod r} chi*(j p1 p2) conjugate(chi*(N))
  B_r(chi*)
```

with the literal corrected state/descendant/localizer coefficients, obtaining at least one fixed negative logarithm before any positive norm erases `mu(r)` or the coherent character phases.

Equivalent strategic endpoint: construct a sign-preserving coherent transform to the Blomer–Pascadi bilinear Kloosterman geometry. The exponent budget there has fixed-power room on compact M2 strips, but the transform itself is OPEN.

## T14 — diagnostics before protocol closeout

Created only under `outputs/G791/`:

- `RESULT.md`;
- `TRACE.md`;
- `checker.py`.

Current exact/exponent checker output:

```text
PASS post-G740 composite hard coefficient = constant * mu(d)
PASS mu(d)/phi(d) primitive-conductor lift factorization
PASS Ramare one-count Mobius identity
PASS exact full-tail divisor switching identity
PASS model self-dual D-shell complement geometry for M=D^2
PASS BP Theorem 1.1 has power room for P=Q^beta on compact beta<7/12
ALL G791 EXACT/EXPONENT DIAGNOSTICS PASS
```

Finite checks are diagnostic only. The character identities and sign/factorization statements are proved algebraically in `RESULT.md`.

## T15 — input provenance

```text
7B59BF3A4B26C1AD2BCBCA1F40FE027CF912E7ECFC9349693A0CC871ADA1B542  tasks/G791.md
A428B193E14A9B6613C635369AE455A0D90BACFE05AE5C8BEE68A0C386D6E73A  tasks/G791_PROMPT.txt
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
13932C1B362D311156036537A44523213006537D391A0319A515038F140A354C  Route371 synthesis
56C500EF238421DA614BBEC9B87CA2EC7D64A234FAB2DFFC4D6E2F09A53DF485  G718 RESULT
CEC7C6AE13EB112132B0C478A5D8257E8E3D39A4704C77D885CC73CECF1D3A72  G740 RESULT
B559886FCB9B9B5B479F0961633E08CA2E9B5AB56BDC440225FB666B1AD69624  G571 RESULT
28299184BF3433BD08EF1CA9F6CAACF7791670A7ADFF25EE997928A14A0B1D76  G711 RESULT
```

Primary literature was re-opened directly from the arXiv PDFs during closeout continuation; no withdrawn/corrected result was used positively.

## T16 — mathematical conclusion before freeze

No source-legal unrestricted `L^-delta` theorem was found.

New exact content:

- post-G740 composite hard coefficient on fixed `(G,w)` cross-conductor slices is `C(G,w)mu(d)`;
- centered congruence admits an exact non-positive character covariance;
- grouping by primitive character conductor creates a second exact Möbius factorization `d=rb`;
- long character-induction lifts are a possible smooth-cancellation interface, but the near-primitive character collar has no long lift;
- central divisor switching is self-dual;
- Ramaré's apparent log is exactly spent by one-count normalization;
- Blomer–Pascadi 2026 has ample exponent room **if** a coherent sign-preserving transfer is constructed.

The requested unrestricted corrected hard covariance estimate remains OPEN. M2 remains OPEN. Binary Goldbach remains OPEN.

## T17 — closeout ledger

Final closeout timestamp: 2026-09-01 10:09:22 +0800

Pre-freeze validation passed:

```text
checker.py: ALL G791 EXACT/EXPONENT DIAGNOSTICS PASS
template-token scan: PASS
git diff --check: PASS
UTF-8 decode / U+FFFD scan: PASS
secret_scan(outputs/G791): zero findings
```

`RESULT.md` was then frozen read-only. Final SHA-256:

```text
f122fe5ec4fa21cbfa57915a46a20974c6ef50e68126e166c63e656264c3e453  RESULT.md
```

A final post-freeze re-read/hash check, checker rerun, scope check, and secret scan are performed after this TRACE update before durable completion.

No Lean/lake. No push. No shared synthesis file edited. Goldbach remains OPEN.
