# G1060 TRACE

Date: 2026-09-01
Task: hostile audit of G1004 polylog-prime tail deletion
Durable logical session: `s_54f067dde55247d4e969828f`
LWS child: `goldbach-g1060-260901`

## Protocol and reads

- Read `tasks/G1060.md` first.
- Read `00_RESEARCH_PROTOCOL.md`.
- G1060 is not marked STRICT BLIND.
- Read the explicit audited claim and provenance in `tasks/G1004.md`, `outputs/G1004/RESULT.md`, and `outputs/G1004/TRACE.md`.
- Read `outputs/G948/RESULT.md` for the complete restored positive envelope and subpower tail theorem.
- Read `outputs/G672/RESULT.md` for the deterministic `(d,e)` partition, squarefree/coprime selectors, exact reciprocal `1/(de)` state mass, and fixed-log restoration chronology.
- No new external theorem is invoked positively.
- Bound durable child `goldbach-g1060-260901` to the active Local Shell logical session.

## Audit target

G1004 Section 9 claims that for every requested final precision `A`, prime target-gcd states

`q=de=p >= (log N)^(B_A)`

are `O_A(XY log^-A N)` after choosing a sufficiently large fixed `B_A`, using only G948/G672 positive state mass and the elementary number of large prime divisors of one polynomial-size row target.

The hostile checks requested by G1060 were:

1. count of large target prime divisors;
2. multiplicity of `(d,e)` assignments;
3. fixed-log restoration;
4. boundary states;
5. quantifier meaning of “arbitrary-log negligible”.

## Exact state multiplicity

From G672, legal states satisfy squarefree support, `(d,e)=1`, and `de | rad(c)`. If `de=p` is prime, the only possible positive coprime assignments are `(p,1)` and `(1,p)`. Physical selectors may remove assignments but cannot create further ones. Therefore the prime-layer multiplicity is at most two per target prime divisor.

This validates G1004's factor `2`.

## Large-prime divisor count

For `r_P(c)=#{p|c:p>=P}`, distinctness gives

`P^r <= product_{p|c,p>=P} p <= rad(|c|) <= |c|`,

so

`r_P(c) <= log|c|/log P`.

Hence

`sum_{prime states, p>=P} 1/p <= 2 log|c|/(P log P)`.

This remains valid when `c` has repeated prime powers because the state prime set is squarefree.

## Restoration audit

G948's complete positive envelope is already of the form

`|H(Q)| <= XY L^(C_phys) sum_{(d,e) in Q} 1/(de) + O_A(XY L^-A)`.

G672 is the reason the state restoration is reciprocal-mass weighted rather than a raw divisor count. G948 states that `C_phys` pays the fixed factor/tensor/localizer/material-frequency/outer-one-count/logarithmic restoration costs. Therefore after restricting to the prime tail there is no second divisor multiplicity to pay.

With `|c|<=N^(C_c)`, `L=log N`, and `P=L^B`, the main term is

`<< XY L^(C_phys+1-B)/(B log L)`.

Thus after fixing requested `A` and the corresponding fixed restoration budget, any `B_A>A+C_phys(A)+3` is sufficient.

## Boundary-state audit

The large-prime tail proof is not a transfer-pairing argument. It does not subtract a state from its `T_p` partner. It applies the absolute G948 envelope to the complete arithmetic subfamily `q=p>=P`.

Therefore:

- both assignments present -> both counted;
- one assignment absent at a support boundary -> the populated assignment is counted once and majorized;
- no zero-extension or transfer saturation is required;
- factor/localizer boundary restoration is already contained in `C_phys`.

Boundary states remain a serious issue only for the complementary small-prime signed commutator.

## Quantifier check

Precise theorem verified:

`for every A there exists B_A` such that `p>=L^(B_A)` is `O_A(XY L^-A)`.

Not verified and not implied:

`there exists one fixed B for every A`.

For fixed `B`, the positive envelope has only a fixed logarithmic power `L^(C_phys+1-B)/log L`. Therefore all parent-facing statements must retain `B=B_A` dependence.

## Final classification

- G1004 Section 9 precise theorem: PASS.
- Unindexed slogan with one universal fixed `B`: REPAIR wording / not proved.
- Count of large target primes: PASS.
- At-most-two assignment multiplicity: PASS.
- Fixed-log restoration: PASS.
- Boundary-state concern for the tail deletion: no obstruction.
- Small-prime collar `p<L^(B_A)`: OPEN.
- H4: OPEN.
- Binary Goldbach: OPEN.

## Validation and seal

- `python outputs/G1060/CHECKER.py` -> `G1060_CHECKER=PASS`;
- 15 prime assignment cases checked;
- 45,000 reciprocal-tail finite checks passed;
- 930 fixed-log exponent-budget checks passed;
- `git diff --check -- outputs/G1060` clean;
- scoped status before seal: `?? outputs/G1060/` only;
- Local Shell secret scan on `outputs/G1060/**`: no findings;
- frozen `RESULT.md` SHA-256: `6f1bf9f51a2c192d2c63e2ebb784116c47cdd7026f33d2e3eb4ef5a1f8719049`;
- wrote `outputs/G1060/RESULT.sha256` with that digest;
- set `RESULT.md` read-only and rehashed unchanged;
- post-seal `git diff --check -- outputs/G1060` clean;
- post-seal secret scan: no findings;
- durable completion command succeeded:
  `python -m lws child-complete goldbach-g1060-260901 --completion-ref sha256:6f1bf9f51a2c192d2c63e2ebb784116c47cdd7026f33d2e3eb4ef5a1f8719049 --json`;
- durable task status: `completed`; legacy task state: `COMPLETED`; generation `0`; protocol revision `1`.

`RESULT.md` is not modified after freeze.
