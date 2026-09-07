# G971 TRACE — hostile audit of G861 physical Stage-B extraction

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g971-260901`  
Logical session: `s_1581e0c91b53eb167254ed97`

## T0 — assignment, protocol, durable binding

Read `tasks/G971.md` and `00_RESEARCH_PROTOCOL.md` first.

Task: hostile-audit G861 against G914/G913 and the literal pre-black-box packet. The required question is not whether an arbitrary hard-indexed Gram can be separated; it is whether the actual physical one-count/support/target/gcd packet has been exhaustively reduced to n-independent, sparse, or smooth/BV hard-prime coordinates.

Started Local Shell logical session `s_1581e0c91b53eb167254ed97` and bound the durable child with

`python -m lws child-bind-session goldbach-g971-260901 --session-id s_1581e0c91b53eb167254ed97`.

Fixed adversarial even `N` throughout. No target averaging. No Lean/lake. No push.

## T1 — dependency gate

Read frozen/hash-valid G861, G913 and G914 in full. Rechecked hashes and read-only state.

Key logical split:

- G861 says the generic Stage-B discrete hard-n family is empty and only `1_{n|N}` can remain as a discontinuous exception.
- G913 uses G861 downstream in a Stage-B major/minor closure.
- G914, derived strict-blind, proves that pointwise rank one or low vector dimension is not enough: arbitrary hard-indexed families can have high flattening rank, phase-align on a minor arc, or alter the continuous main under shell-null perturbation.

G914 does not exhibit a physical counterexample. Its result is a no-free-inference theorem. Therefore G971 must inspect the actual ancestry rather than choose one sibling by authority.

## T2 — first hostile finding: later Gamma/w_n notation is not itself exhaustive

Read the relevant pre-Cauchy/equality ancestry in G529, G550, G562, G575, G645, G673, G706, G720, G724, G747, G752, G813, G814 and later repair records.

Repeated formulas have the shape

`H^-1 sum_h c_h sum_n eta_n sum_r mu(r) sum_p Gamma_{n,h}(r,p) e_n(-Nh inv(rp)) e(Nh/(rpn))`.

But G529 calls this the “most literal pre-Cauchy object” while still describing `Gamma` in prose. G550 calls the packet schematic and says `Gamma` denotes inherited one-count/smooth/gcd data. G562 suppresses already-audited smooth/gcd localizers. G645/G673 deliberately leave all physical weights inside an un-factorized `w_n`/`alpha_n`.

Therefore the sentence “the ancestry explicitly identifies Gamma as one-count + smooth + gcd, hence the following inventory is exhaustive” is not a sufficient proof. G914 was entitled to reject that inference.

This is the procedural/mathematical repair point of G971.

## T3 — return to the literal Route125 source

Read G273 / Route125. The first genuinely literal source is

`- sum_{ab+mf=N} mu(a) (mu*mu)(m) [log b log f/log(mf)] W(a,b,m,f)`.

Here `W` is a fixed smooth dyadic/share weight. The exact arithmetic ingredients are visible: Mobius/convolution support, the additive equation, and gcd/factor partitions introduced by later exact identities.

With `g=(a,m)`, `a=ga0`, `m=gm0`, `N=gN0`, the equation is `a0 b + m0 f=N0`, `(a0,m0)=1`. Poisson in smooth `f` creates the material frequency but no arbitrary hard-prime lookup table.

This source lets G971 classify *generators* of later discrete conditions rather than infer structure from an opaque symbol.

## T4 — concrete smooth/share class

Read G583 and G603 concrete normalization.

G583:

- uses explicit C^12 cutoffs;
- after extracting the one Route125 logarithm, the four-variable normalized weight has O(1) mixed Abel/Stieltjes variation;
- material coefficients satisfy `|c_h| << (1+|h|/H)^-12`;
- `H^-1 sum_h |c_h|(1+|h|/H)^3 <<1`;
- original/numerator gcd restorations are absolutely summable;
- deterministic factor selector is one-count.

G603:

- groups Vaughan first at the physical product, so no internal representation-dependent weight is inserted;
- treats share/smooth/reciprocity/gcd/structural localizers as external physical weights/restrictions;
- two-dimensional Abel in `(b,f)` has O(1) total variation; rectangle restrictions become intervals after `ab+mf=N`.

Conclusion: the literal physical source can generate smooth normalized hard-coordinate dependence and interval/Stieltjes atoms, but not an arbitrary bounded sequence independently chosen for each hard prime. The correct source class is “smooth/BV/Stieltjes,” slightly broader than the word “smooth” in G861.

## T5 — equality scale audit

On `9/16<beta<7/12`:

`P=N^beta`, `H=N^(beta-1/2)`, `R=N^(2beta-1)`, `G=N^(3/2-2beta)`, `D=N^(3beta-3/2)`.

Checked algebraically:

- `H,R,G,D<P`;
- `R^2>D` because `2(2beta-1)-(3beta-3/2)=beta-1/2>0`;
- `G>D` because `3-5beta>0` throughout beta<3/5.

Consequences for prime `n~P`:

- `(n,rpAB)=1` automatically;
- `n` cannot divide nonzero supported `h`;
- `n|Nh => n|N`;
- because `P>N^(1/2)`, at most one hard prime divides fixed `N`.

G673 gives the stronger nonprincipal statement: if `n|N`, the reciprocal phase is constant on units and the nonprincipal multiplicative Fourier component is zero.

## T6 — one-count extraction

Read G482 exact one-count selector: physical squarefree `q` chooses one ordered factor pair in the fixed divisor cell; every physical `q` occurs exactly once. This selector is a function of the physical factorization, not the running hard modulus.

For Stage B after material gcd descent, `A=a2 r1`, `B=a1 r2`. Since `R^2>D`, a supported slope cannot contain two distinct residual primes at scale R. Therefore populated A and B have unique residual-prime representations. Define exact side selectors `J_A(A), J_B(B)`.

These are n-independent. Any cross-side dependence left after recovering h/r labels belongs to a fixed-dimensional smooth/BV or side-weight factor, not a new hard-n discrete selector.

## T7 — hard Vaughan coordinate

Read G529 equality reassembly: the hard grouped B packet satisfies `B=A-Lambda`, with A fixed-power negligible on the hard physical box. Thus the live hard arithmetic family is the genuine von Mangoldt coordinate `Lambda(n)`, not an arbitrary `eta_n`.

G815/G817 independently use the same equality-specific hard-modulus repair.

Proper hard prime powers/safe Vaughan pieces are separate fixed-power errors.

## T8 — exhaustive arithmetic generator list

Audited every remaining discrete family named by G861/G914/G813/G752.

1. `(AB,cn)=1`: because A,B<n and n prime, exactly equivalent to `(AB,c)=1`.
2. `(A,B)=1`: n-independent; retain globally as `sum_d mu(d) 1_{d|A}1_{d|B}` before arc splitting. Do not use the on-incidence finite `d|c` shortcut off shell.
3. Original Route125 gcd g: g|N, absolutely convergent restoration, no hard-n table.
4. Irving numerator gcds: functions of fixed `Nh` and reciprocal variables with reciprocal weights; hard n only enters if n|Nh, already reduced to n|N.
5. Fixed-target residual/giant divisors: side-variable conditions or sparse fixed-target faces; not hard-n movement.
6. Root number/principal: G673 exact reassembly leaves reciprocal kernel plus scalar `1/(n-1)`. The root-number sign is spent and not reusable. `1/(n-1)` is smooth scalar hard-n dependence, not a discrete family.
7. Low conditioned Ramanujan modes: for retained d<n, gcd(d,n)=1, hence `c_d(cn)=c_d(c)` exactly.
8. Prime diagonal: on `Ap1-Bp2=cn`, p1=p2 implies p(A-B)=cn; with p<n and p>|c| this is impossible. Off-shell handling belongs to main compatibility, not extraction.
9. Affine relation itself is the detector/kernel, not a coefficient mask.

No additional Boolean/arithmetic generator occurs in the literal Route125 ancestry: later operations are fixed smooth partitions, gcd extraction, Poisson/character transforms, deterministic factorization, Vaughan convolution/reassembly, and the affine Gram change of variables.

This supplies the exhaustiveness argument absent from G861's prose.

## T9 — explicit reconciliation with G914

G914.A high flattening rank:

- retain as correct abstract lemma;
- physical packet is not an arbitrary sequence of side vectors U_n;
- after T3-T8, hard coordinate is a controlled Stieltjes superposition of scalar n interval/smooth weights times n-independent side arrays, plus explicit Lambda(n).

G914.B rank-two phase alignment:

- retain as correct source-class warning;
- adversarial `t(n)=e(-cn alpha0)` has normalized n/P derivative of size ~P|alpha0| on a genuine minor frequency and is not generated by the fixed-polylog physical smooth/BV class;
- no remaining discrete selector can manufacture it.

G914.C shell/main compatibility:

- remains fully valid;
- coefficient extraction does not prove arbitrary off-shell extension legality;
- G814 requires shell equality + theorem admissibility + physical-main compatibility + approximation control;
- G861 alone therefore does not close Stage B.
- G913 is downstream frozen evidence using G814; G971 does not independently re-promote its external analytic theorem.

## T10 — verdict

Physical G861 conclusion survives, but only after a provenance/exhaustiveness repair.

Repaired generic hard coordinate:

`Lambda(n) * controlled smooth/BV/Stieltjes scalar data`

with optional sparse/small pieces:

- `1_{n|N}` support <=1, and nonprincipal component zero;
- principal scalar `1/(n-1)`;
- fixed-power proper-power/Vaughan/target faces.

Generic nonexceptional discrete moving hard-n family: EMPTY.

Classification:

- G861 physical extraction: PASS AFTER REPAIR.
- G861 original schematic exhaustiveness sentence: insufficient by itself.
- G914 abstract obstructions: correct and retained.
- G913 whole Stage-B closure: not independently reproved by G971.
- Stage A/U1/Goldbach: open.

## T11 — diagnostics

Created `outputs/G971/CHECKER.py` only under task-owned scope.

Output:

```text
PASS scale ledger: H,R,G,D < P; R^2>D and G>D on endpoint closure
PASS hard-prime gcd simplification: gcd(AB,cn)=gcd(AB,c) at unit level
PASS low Ramanujan invariance: c_d(cn)=c_d(c) for prime n>d
ALL_G971_DIAGNOSTICS_PASSED
```

Finite checks are diagnostic only.

## T12 — external-source gate

No external analytic theorem is used positively in the G971 physical extraction. Helfgott/Irving/Fouvry-Shparlinski are downstream analytic sources and are not re-promoted here.

Therefore no new external current/corrected/withdrawn dependency enters this child result.

Final RESULT freeze/hash, scope validation, secret scan and durable completion evidence follows below in the filesystem/registry. RESULT must not be modified after freeze.

## T13 — freeze, validation and durable completion

Final frozen RESULT SHA-256:

`3507e8704bd11dbfc054c3731fb33f92e47f39e1beef38bfe73f13e6a34f6997`

Validation completed before durable completion:

- `python outputs/G971/CHECKER.py`: PASS;
- scoped `git diff --check -- outputs/G971 tasks/G971.md`: clean;
- scoped git status: only `outputs/G971/` is a new child-owned path; task packet unchanged;
- secret scan over `outputs/G971/**`: no findings;
- `RESULT.sha256` records the frozen digest;
- `RESULT.md` is read-only and a post-freeze `certutil` rehash matches the digest;
- no Lean/lake; no push/reset/rebase/clean.

`lws child-complete` succeeded for `goldbach-g971-260901` with

- durable task status: `completed`;
- completion ref: `sha256:3507e8704bd11dbfc054c3731fb33f92e47f39e1beef38bfe73f13e6a34f6997`;
- generation `0`;
- protocol revision `1`;
- legacy state `COMPLETED`.

The frozen RESULT was not modified after hashing.
