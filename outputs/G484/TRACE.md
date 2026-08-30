# G484 TRACE — end-to-end U1 integration of Route205

Date: 2026-08-30
Durable child: `goldbach-g484-260830`
Logical session: `s_73496c8356b50ee47d587d14`

## Constraints and independence

Task: audit Route205 end to end inside the complete post-`9/16` residual-free U1 anatomy, restore every theorem/family/zero/nonprimitive gate, determine the exact deleted physical-modulus family and the honest survivor, and avoid promoting whole U1 without full support.

Hard constraints followed:

- fixed adversarial even target `N` throughout;
- only `outputs/G484` is writable;
- no Lean/lake;
- no push;
- preserve signs, exact family counts, theorem margins, zero/principal modes, and component-vs-whole distinctions;
- G482/G483 RESULT/TRACE were not read during the G484 audit. Their task definitions were read only to understand the independent audit allocation.

## Session setup

Fresh LWS logical session:
`s_73496c8356b50ee47d587d14`

Run:
`r_cd2e6dfac2cbb2177f8cf6c4`

Bound durable child with the required command from the LWS repo:

`$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g484-260830 --session-id s_73496c8356b50ee47d587d14`

A Goal-mode plan was started with bind/read/analyze/write/freeze/complete steps.

## Task packet decoding

`tasks/G484.md` was detected as binary because of an encoding/control-byte anomaly. Its bytes begin with a UTF-8 BOM and were decoded directly with UTF-8. The actual task is:

- integrate Route205 into the complete post-`9/16` residual-free U1 anatomy;
- determine exact deleted modulus subfamilies;
- represent transition collars honestly;
- audit Route188/198 interaction;
- decide whether the whole survivor really becomes giant-prime times tiny residual;
- restore every component/zero/nonprimitive/family gate before any whole-U1 claim.

## Project sources read

Parent/synthesis routes read directly:

- Route125 — log-lift off-zero Bettin--Chandee setup;
- Route135 — complete Route125 smooth-box theorem and zero-mode closure;
- Route158 — theorem-good-prime selector promotion;
- Route162 — certified high-beta H5 survivor anatomy;
- Route175 — hostile-certified later-U1 FS Lemma-2.7 map;
- Route186 — hostile-certified reopened Baker upper-collar component;
- Route188 — hostile-certified residual-free U1 to `beta<9/16`;
- Route191 — Wave14 live map;
- Route198 — signed `q x h` U1 open target;
- Route199 — Wave15 acceptance map;
- Route200 — certified post-`9/16` Type-III geometry;
- Route203 — Wave16 postacceptance map;
- Route205 — factorable-modulus Irving candidate;
- Route209 — post-`9/16` structural no-go bundle;
- Route210 — Wave17 live map;
- Route213 — giant-prime/tiny-residual deficit map.

Supporting project results read after reconstructing the main Route205 orientation:

- G442 RESULT — exact numerical balance target beyond `9/16`;
- G451 RESULT — asymmetric Vaughan decomposition and balanced Type-III obstruction;
- G471 RESULT — original Route205 construction, used for comparison only after the core mechanism had been independently audited;
- G323 RESULT — direct verification that the Route125 zero theorem is uniform enough for the large-M residual-free U1 regime.

## Primary source audit

Primary source:
A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2.

The independently inspected local primary PDF was:
`outputs/G482/sources/irving_1301.6372.pdf`

SHA-256:
`e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`

Only the primary source copy was used; G482 RESULT/TRACE was not opened.

Audit focus:

1. literal Lemma 3.2 ranges and numerator/conductor factor;
2. proof dependence on separated coefficients `alpha_l beta_m`;
3. gcd-removal steps with a nonprimitive numerator;
4. whether an arbitrary bounded physical pair mask can replace the separated coefficient.

Finding: after fixing one reciprocal variable, the proof applies Cauchy. On expansion, the pair coefficient occurs only as a product bounded in modulus. Subsequent energy/Kloosterman estimates do not use factorization of the coefficient. In the gcd-removal stage, pulling a pair array back under the variable changes preserves its pointwise bound. This proves the proof-level bounded-pair extension used in RESULT Lemma G484.A.

## Mathematical reconstruction

### A. Certified post-9/16 residual-free packet

Work at
\[
Q=N^{1/2},
\qquad
P=N^\beta,
\qquad
r_{U1}=1,
\qquad
\tau=\beta,
\qquad
9/16<\beta<7/12.
\]

Route188 stops at the lower endpoint. Route200 certifies that a different decomposition exposes a balanced Type-III packet rather than a numerical Irving insufficiency.

### B. Asymmetric Vaughan decomposition

Use
\[
U=P^{2/5},
\qquad
V=P^{5/8}
\]
in the two-parameter Vaughan identity.

From G451:

- Type-I `A` term is fixed-power small throughout the strip;
- high-high `C` is empty because `UV=P^{41/40}>2P`;
- small-prime `D` is empty because `V=o(P)` on `n~P`;
- all difficulty lies in `B=Lambda_{<=V}*mu_{<=U}*1`.

New integration observation: the Route205 orientation does not need to localize to only the exactly balanced `P^{1/3}` triple. Group every B representation at fixed product
\[
n=d\ell k\asymp P.
\]
The resulting coefficient is bounded by
\[
\tau_3(n)(\log N)^{O(1)}=N^{o(1)}.
\]
The reciprocal phase depends only on `n`. Thus Route205 controls all dyadic faces of B once its physical-q factor theorem is legal.

### C. Physical q factorization and reciprocity

Choose one factorization per selected physical squarefree q:
\[
q=ab,
\quad
A_0=N^\theta,
\quad
B_0=N^{1/2-\theta}.
\]

Exact additive reciprocity:
\[
e_{ab}(K\bar n)
=e_n(-K\overline{ab})e(K/(abn)).
\]

The theorem orientation becomes:

- Irving modulus: `n~P`;
- Irving reciprocal lengths: `A_0,B_0`;
- numerator: physical material-frequency numerator `K`.

The material-frequency scale is
\[
H\asymp QP/N,
\qquad
|K|\ll QP=A_0B_0P.
\]
Thus Irving's conductor factor is bounded.

The Archimedean reciprocity factor has bounded normalized variation. Standard Route125 smooth separation / partial summation pays only subpower factors.

### D. One-count pair mask

For selected q choose one admissible divisor deterministically. Put the exact physical `mu(q)` sign and q-localizer into a bounded pair coefficient `Gamma(a,b)`.

Because of the primary-source pair-mask lemma, no factorization `Gamma=alpha_a beta_b` is needed.

Each physical q appears exactly once. Hence no divisor multiplicity is paid.

### E. Irving exponent ledger

Set
\[
\lambda=2\beta-1,
\qquad
\nu=3/2-2\beta.
\]

The two restored exponents are
\[
E_1=\beta+1/4+\theta/2,
\qquad
E_2=\beta/2+3/4-\theta/4.
\]

Their margins are
\[
1-E_1=(\nu-\theta)/2,
\qquad
1-E_2=(\theta-\lambda)/4.
\]

Thus the strict factorable window is exactly
\[
\lambda<\theta<\nu.
\]

Optimal balance:
\[
\theta_*=2(1-\beta)/3,
\qquad
\delta_*=(5-8\beta)/12.
\]
At the upper limit this tends to `1/36`.

For fixed margin `eta`, restricting to
\[
\lambda+\eta\le\theta\le\nu-\eta
\]
gives at least `N^{-eta/4+o(1)}` from the B theorem.

## Restoration audit

### Zero mode

Critical legal ordering:

1. first remove the complete h=0 Route125 zero mode by G323/Route135;
2. only then split h!=0 by physical-q factorability.

G323 explicitly covers central/macroscopic boxes with large M / short f and proves arbitrary-log zero deletion. Thus no local q-selected zero theorem is needed or claimed.

### Nonprimitive numerator

No primitive-numerator restriction is inserted. Additive reciprocity needs `(n,q)=1`, not `(K,q)=1`. Irving Lemma 3.2 permits arbitrary numerator and its proof handles gcd states internally. Hence the full exact numerator family survives the attachment without a new polynomial cost.

### Frequency family

The O(H) material frequencies cancel the inherited Poisson factor H^{-1}. The theorem exponents are therefore already on the restored physical scale. Large smooth frequencies are rapidly negligible.

### Prime powers

Inherited subtraction remains fixed-power small. A crude `QP^{1/2}` scale is below `N^{19/24+o(1)}` at the hostile top.

### q squarefreeness and signs

Physical q is squarefree on `mu(q)` support. `mu(q)` is preserved in the pair mask. The Irving bound itself is coefficient-blind, so no signed cross-q improvement is claimed.

### Family counts

All restored dyadic, smooth, selected-divisor, Vaughan and gcd families cost at most `log^{O(1)}N` or `N^{o(1)}`. No polynomial representation count is introduced after the grouped-n theorem.

## Complement anatomy derivation

For strict beta<7/12,
\[
2\lambda<\nu,
\qquad
2\nu>1/2.
\]

Suppose squarefree q~N^{1/2} has no divisor exponent in `(lambda,nu)`.

- If no prime factor has exponent >=nu, every prime factor has exponent <=lambda.
- Multiply prime factors until the product first exceeds lambda.
- Its exponent is at most 2lambda<nu, contradiction.
- Therefore a prime pi>=N^{nu-o(1)} exists.
- It is unique because two such primes would exceed total exponent 1/2.
- Its cofactor exponent is <=1/2-nu=lambda.

So the exact strict complement is giant prime × tiny cofactor.

However this is not the whole fixed-margin survivor. A theorem with fixed eta deletes only divisors in `[lambda+eta,nu-eta]`. There are also moduli with a divisor in the open structural interval but only inside endpoint eta-neighborhoods. These are the transition factorization collars.

This is the main repair to an overcompressed reading of Route205.

## Route188/198/213 interaction

### Route188

Certified all-q residual-free deletion:
`11/20<beta<9/16`.

Route205/G484:
strict `9/16<beta<7/12`, only selected factorable q after global zero removal.

No endpoint gluing at `beta=9/16`.

### Route198

Open sufficient theorem target only. No deletion may be imported from it. Route205 is not a proof of a positive q×h exponent; it preserves q sign but then invokes a coefficient-blind average. Route198 can only be viewed as a future theorem target on the reduced survivor.

### Route213

Its local deficit formula applies to the giant-prime core after Route205. It does not automatically include transition moduli that may lack a structural giant prime.

## Sectorwise-completion audit

Route209 no-free-lunch is respected because:

- zero is removed globally;
- physical q selection is made before Vaughan decomposition and depends only on q;
- A is directly estimated;
- C,D are empty;
- B is estimated before any exact recombination back to Lambda;
- no selected sector is replaced by a completed global Lambda packet.

## Finite checks

A transient exact Python checker performed:

1. exponent-complement test at a representative discretized `beta=23/40`: 5,604 integer partitions, 97 structural no-middle cases, zero mismatches with giant-plus-tiny criterion;
2. exact additive reciprocity test for q,n<80, `(q,n)=1`, and five signed numerators: 18,550 checks, zero failures;
3. rational exponent checks near `9/16`, at `23/40`, and near `7/12`, confirming `theta_*` lies strictly inside `(lambda,nu)` and `E1=E2=1-delta_*`.

A first larger partition enumeration hit the short shell timeout. It was discarded and no mathematical inference was drawn from it.

## Classification

- Pair-mask extension of Irving Lemma 3.2: **proved_lemma at proof-audit level, literature-dependent on Irving's remaining analytic proof**.
- Additive reciprocity orientation and exponent ledger: **proved_lemma**.
- Whole-B grouping coefficient bound: **proved_lemma**.
- Complete selected off-zero Vaughan packet deletion on fixed-margin factorable q: **candidate_breakthrough / literature-dependent attachment**.
- Structural no-open-divisor complement = giant prime × tiny cofactor: **proved_lemma**.
- Whole fixed-margin survivor = only giant×tiny: **refuted as stated; transition collars must be retained**.
- Whole residual-free U1 for `9/16<beta<7/12`: **open**.
- Goldbach: **open**.

## Finalization ledger

Before freeze, G484 must verify:

- exact file set under child directory is only `RESULT.md` and `TRACE.md`;
- required RESULT sections exist;
- no trailing whitespace;
- `git diff --check -- outputs/G484` passes;
- secret scan finds nothing;
- RESULT SHA-256 is recorded and file is made read-only;
- durable child completion reference uses the frozen RESULT hash.

Pre-freeze validation completed:

- exact child file set: `outputs/G484/RESULT.md`, `outputs/G484/TRACE.md`;
- required RESULT sections present;
- trailing-whitespace check passed on both files;
- `git diff --check -- outputs/G484` passed;
- secret scan on `outputs/G484/**` returned no findings;
- pre-freeze RESULT SHA-256: `f72713219939ecde20ae0f505fb4fe4473541bede8e0f5cb47dbf62903a5c17e`.
