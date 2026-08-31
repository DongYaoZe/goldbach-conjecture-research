# G674 TRACE — explicit U1 affine singular-series arithmetic-main compensation

Date: 2026-08-31  
Durable child: `goldbach-g674-260831`  
Logical session: `s_acebc0e1574a62bbd85ac432`  
Write scope: `outputs/G674/` only

Goldbach is treated as OPEN throughout.

## T00 — protocol, durable session, blindness discipline

Read first:

- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G674.md` — SHA-256 `35385511e0767fecd781757754413590bf03af65b81aabf13b3cd6eab4b8d41b`;
- `tasks/G674_PROMPT.txt` — SHA-256 `52b055e0e6f03198c9199d5c684d60419ac4031b9aa6b89cbaff684b00ade47e`.

Started a NEW durable Local Shell logical session, Goal mode, and bound:

`goldbach-g674-260831 -> s_acebc0e1574a62bbd85ac432`.

Hard constraints observed:

- fixed adversarial even `N`; no target averaging;
- no Lean/lake;
- no push;
- only writes under `outputs/G674`;
- physical Möbius/material/root-number/one-count coefficient retained before positivity.

G674 is not labeled a blind duplicate. Still, the compensation architecture was derived from hostile-certified Route316 and its maintained ancestry rather than importing an unpublished sibling answer. `outputs/G671/RESULT.md` was checked only after the independent derivation step; it was not yet available, so it contributed no claim.

## T01 — maintained project starting point

Read:

- Route316, SHA-256 `fc0a299bf9b65fe507226d72f6446e5e131c2f8ed27d7bd5a531ef3db5cbbbcc`;
- Route293, SHA-256 `43be62e1af798930a3ab19378b0a35e15b107200dd4c4afe74285ea9fc4345a4`;
- Route262, SHA-256 `2d568a8bd77426111b0bed8f6080c09d0d3f02fdf7bed5784b129677f67f723e`;
- Route276, SHA-256 `70686a3759e04bad942bb5b79d6fdf4cd44bde7d6d28fbf5e53316f622cd76b7`;
- G653 RESULT, SHA-256 `3b1134d1f9d85ee5ebf79254de3898cae2be3683d3ad5fd14b6b07435db8b71b`;
- G657 RESULT, SHA-256 `7b5ad5210b4d9c8cc8e47c76fdf445d574d9cd75e7e39a1ac26e2c2071ed2892`.

Also read the maintained Wave28 frontier Route328 to ensure G674 addresses the live U1 theorem front rather than a superseded route.

Certified starting facts reconstructed:

1. nonzero-shift prime residual: `q_i=r_i p_i`, with `r_i` and `p_i` prime at fixed power scales;
2. after material gcd extraction, `A p_1-B p_2=C`, `(A,B)=1`, `(AB,C)=1`, `2|ABC`;
3. full local singular series `2 C2 product_{ell|ABC, ell>2}(ell-1)/(ell-2)`;
4. uniform principal centering removes only the `n`-unit model;
5. the `k=0` geometric compensation has disjoint shift support;
6. physical pair coefficient before positivity is the joint `c_h`, Möbius, one-count/smooth/gcd, target/reciprocity coefficient described in G657;
7. prime-residual Möbius pair is `+1`, normalized root phases do not give a free negative main, swap and shift sign symmetries are even/Hermitian;
8. raw prime-residual centered energy remains at `Q0 P L^-4 (loglog N)^{O(1)}`; an additional fixed energy log is open.

## T02 — primary source read directly

The only external analytic theorem used positively in G674 is the inherited Selberg upper-bound baseline. Read the project-cached primary PDF directly:

Robert C. Vaughan, *Math 571 Chapter 4: The Selberg Sieve*, 13 January 2025.

Path:

`outputs/G584/sources/vaughan_selberg_sieve.pdf`

SHA-256:

`8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

Directly inspected:

- PDF p.101: Theorem 1 (general Selberg upper bound `A_d=f(d)X+R_d`);
- pp.145--151: dimension-two twin-prime denominator and remainder calculation, ending at the `x/(log x)^2` upper-bound scale;
- pp.46--47: Goldbach Example 5 local rule `rho(p)=1` at primes dividing the target and `rho(p)=2` generically;
- p.161: final binary-Goldbach upper-bound/singular-factor display.

No external prime-pair asymptotic is imported. In particular G674 does not assert a Hardy--Littlewood asymptotic for the growing affine U1 pair.

## T03 — conditioned local normalization

Hostile G653 identified a normalization issue: because `n|C` and `n` is also the character modulus, one must not manufacture a local gap by counting the n-factor twice.

Introduced a finite set `E` of already-conditioned odd primes. Defined `S_E` by omitting exactly those Euler factors. Recommended actual use: include `n` and every upstream local odd prime already absorbed by the principal model.

Derived the exact conditioned divisor/Ramanujan expansion:

`S_E = m_E/phi(m_E) sum_{(d,m_E P_E)=1} mu^2(d)c_d(C)/phi(d)^2`,

where `m_E` is the squarefree product of primes dividing `AB` but not `E`, and `P_E` is the product of primes in `E`.

The unique `(s,d)=(1,1)` mode equals 1. Every other mode is the conditioned arithmetic main. This explicitly prevents reusing an `E`-local factor.

## T04 — exact Stage-A compensation identity

For each legal cell `omega`, kept the physical signed/joint weight and defined:

- `I_omega`: exact affine prime-pair incidence;
- `V_{E,omega}`: matching conditioned uniform/archimedean principal model;
- `S_{E,omega}`: conditioned singular series.

Algebraically:

`sum W(I-V_E) = M_arith^E + R_SS^E`,

with

`M_arith^E = sum W(S_E-1)V_E`,

`R_SS^E = sum W(I-S_E V_E)`.

This is the main G674 Stage-A result. It legalizes singular-series-centered covariance without deleting the arithmetic main. If tensorization is not exact, `WV` is interpreted as one joint signed weighted archimedean volume.

## T05 — no-double-counting Euler compensation ladder

Derived for any ordered list of unconditioned primes:

`S_0=1`, `S_j=prod_{i<=j}sigma_i`, and

`S_J-1 = sum_{j<=J} S_{j-1}(sigma_j-1)`.

Absolute convergence yields the infinite identity.

This is superior to naive `sum(sigma_p-1)`: each Euler cross-product is assigned exactly once. The first rung at parity is `sigma_2-1=1`; later odd-prime rungs must remain and can modify the sign/size.

## T06 — finite exact local projector

For finite prime set `P`, `W_P=prod P`, CRT gives exactly:

`prod_{p in P} sigma_p = W_P/phi(W_P)^2 * #{t mod W_P : gcd(L1(t)L2(t),W_P)=1}`.

Hence finite local subtraction/restoration can be represented as a literal residue-class projector whenever the modulus is analytically legal.

A diagnostic Python calculation checked this identity, along with exact rational Euler telescoping, on several legal finite affine systems.

## T07 — new Euler-tail lemma

For fixed compact U1 cell, `|ABC|<=N^K` for fixed K.

For exceptional `p|ABC`, `log(p/(p-1))<=2/p`.
For generic `p>=5`, `|log(1-1/(p-1)^2)|<=8/p^2`.

If `p|ABC` and `p>z`, the number of such prime divisors is at most `log|ABC|/log z`, so

`sum_{p|ABC,p>z} 2/p <= 2 log|ABC|/(z log z)`.

The generic tail is at most `8/(z-1)`.

Therefore

`|log(S_E/S_{E,<=z})| <= 2K log N/(z log z)+8/(z-1)`.

At `z=L^(1+eta)`, the relative tail is `O_K(L^-eta/log L)` (with `log L=loglog N`). This means the deterministic arithmetic main can be truncated to fixed-log relative precision.

Important implementation guardrail: the literal primorial through this z is too large to use as one physical modulus in the U1 affine interval. The theorem-facing compensation should therefore be carried analytically as an Euler/divisor/Ramanujan principal term rather than one giant W-trick.

## T08 — strongest centered covariance estimate

No new signed theorem was found after the exact arithmetic centering.

Using Vaughan's primary Selberg theorem only for the inherited positive support baseline, plus the already-certified two residual-prime densities, the parent-safe current scale remains

`R_SS^E << Q0 P L^-4 (loglog N)^{O(1)}`

on one normalized bounded-shift packet, subject to the exact Route276/Route125 restoration ledger.

The desired theorem

`R_SS^E << Q0 P L^-4-delta`

for some fixed delta>0 is OPEN.

G674's truncation lemma says one may replace full `S_E` by `S_{E,<=L^(1+eta)}` at target precision if eta>delta and the deterministic tail is explicitly charged. This simplifies the theorem statement but does not prove it.

## T09 — Stage-A smallness remains open

No opposite existing physical component was found. The maintained sign ledger rules out automatic cancellation from:

- prime-residual Möbius;
- normalized root-number pairing;
- `1<->2` symmetry;
- `k<->-k` symmetry;
- the already-used principal term;
- the disjoint `k=0` compensation.

Thus `M_arith^E` remains an explicit signed main. G674 solves its legal subtraction/restoration, not its smallness.

## T10 — diagnostic checker

Created `outputs/G674/checker.py`, standard library only. It checks finite local-root, CRT projector, Euler telescoping, conditioned-prime omission, finite Ramanujan product, parity, and tail-ledger examples. Finite checks are diagnostic only.

## T11 — final status before freeze

Classification:

- Stage-A compensation normalization: **PROVED / PASS**;
- no-double-counting local Euler ladder: **PROVED**;
- finite CRT projector: **PROVED**;
- Euler-tail fixed-log approximation: **PROVED**;
- Stage-A signed cancellation/smallness: **OPEN**;
- Stage-B extra-log covariance: **OPEN**;
- U1 equality: **OPEN**;
- Goldbach: **OPEN**.

Freeze/hash/scope/secret-scan records are appended only after RESULT is finalized. RESULT is not modified after its final SHA-256 is written.

## T12 — checker execution notes

First checker run failed only because Python 3.11 `math.prod` requires its initial value as the keyword-only argument `start=`. Repaired that syntax; no mathematical formula changed. The corrected checker then passed every diagnostic assertion.

PowerShell `Tee-Object` initially emitted `checker.txt` in UTF-16; normalized it to UTF-8 before freeze.

Corrected checker output:

```text
legal affine samples: 4
finite CRT projector identities: PASS [40, 40, 40, 48]
exact Euler telescoping: PASS
parity first compensation rung +1: PASS
conditioned-prime omission: PASS
finite divisor/Ramanujan Euler split: PASS
elementary tail-ledger samples: PASS
G674 DIAGNOSTIC CHECKER: PASS
```


## T13 — RESULT freeze record

Final RESULT.md SHA-256: `7fdffcf545444de2b2aa31e52cf7c79c10e3550d294dcd2ee216926caaeecdcd`.

`RESULT.md` was set read-only immediately after hashing. The first PowerShell sidecar write attempt used the unsupported encoding label `utf8NoBOM`; it did not create the sidecar and did not modify RESULT. `RESULT.sha256` was then written with Python UTF-8 using the already-verified same hash. RESULT remained frozen throughout.


## T14 — final validation

Before durable completion:

- final diagnostic checker: PASS;
- owned file set: `RESULT.md`, `RESULT.sha256`, `TRACE.md`, `checker.py`, `checker.txt`;
- scoped workspace state: only `outputs/G674/` appears for the child scope;
- `RESULT.md`: read-only;
- RESULT SHA-256 sidecar match: PASS;
- strict UTF-8 / no NUL / no U+FFFD: PASS;
- secret scan: PASS, 0 findings;
- no Lean/lake; no push.

Durable completion is performed after this record.
