# G1004 TRACE

Date: 2026-09-01
Task: G1004 — H4 small-prime q commutator theorem
Durable logical session: s_30ab9be3ee0115789ed66e5a
LWS child: goldbach-g1004-260901

## Protocol / chronology
- Read `tasks/G1004.md` and `00_RESEARCH_PROTOCOL.md` first.
- Task is not marked STRICT BLIND; explicit predecessor results may be read with provenance.
- Bound the durable child to logical session `s_30ab9be3ee0115789ed66e5a` via `python -m lws child-bind-session goldbach-g1004-260901 --session-id ...`.
- Local Shell MCP created the logical session but did not expose an `active_run.run_id` in the connector response; subsequent shell calls therefore carry null `session_run_id`. This harness anomaly is recorded rather than hidden.
- Read `tasks/G947.md`, `outputs/G947/RESULT.md`, `tasks/G948.md`, `outputs/G948/RESULT.md` as the explicit predecessor chain.

## Initial predecessor facts (not yet independently promoted beyond their stated status)
- G947 gives the exact prime transfer `T_p:(k,E,n)->(pk,E/p,n)` (and inverse), preserving `kE`, `q=de`, reduced core `(k_2,E_1,n_2,c_2)` while shifting `z=log(k/E)` by `2 log p`.
- G947 isolates the prime-q Walsh coefficient as a first-order physical commutator plus hard-cell boundary states; no generic Walsh/state-mass contraction exists.
- G948 proves an absolute reciprocal-mass tail deletion, reducing the live prime layer to `p<exp(D_A(loglog N)^2)` without spending any physical sign.
- G948 leaves the small-prime commutator explicitly OPEN.

## Current goal
Recover the complete pre-positivity H4 scalar and integrated ratio/localizer representation, then test whether the small shift `2 log p = O((loglog N)^2)` is actually small relative to the restored smooth ratio scale after summing all cells and boundary contributions. Any fixed-log saving must be pointwise in the fixed adversarial target and sign-chronology safe.

## Checkpoint — exact transfer-covariant core and surviving defect

### Notation audit
`outputs/G681/RESULT.md` explicitly starts Route345 ancestry *after* one surviving target-gcd state and writes the descended equation as `kE+an=c_2`, with `k~K/e`. Hence its `k,E,n` are G672's reduced `k_2,E_1,n_2` (notation suppressed). Therefore an exact G947 prime transfer between `(d,e)=(p,1)` and `(1,p)` with the same reduced core leaves the later Route331/345/G708/G729 arithmetic inputs fixed: `k,E,n,c_2`, the Plancherel-shifted endpoints, `g,h,s,M`, and `P=akgh` whenever the same reduced state is physically represented. The master lift uses the same `q=p` on both sides. Thus the *arithmetic reflection core* is transfer-covariant on matched reduced states. General state-dependence of `P_omega` remains true across unrelated H4 states but is not itself a prime-transfer defect.

### Exact zero-extended coefficient decomposition
For one reduced internal state `eta` and prime `p`, let `K_p^-(eta)` be the complete integrated physical coefficient for `(d,e)=(p,1)` after removing only the surviving outer Walsh sign `mu(e)=+1` and the explicit logarithm `log k`; let `K_p^+(eta)` be the zero-extended complete integrated physical coefficient for `(d,e)=(1,p)` after removing `mu(e)=-1` and the explicit logarithm `log(pk)`. Each `K` retains all ratio-Fourier integration, support/localizer, one-count, kappa/root-number, and later reflection data. Missing/boundary states have `K=0` by exact zero extension.

Then the physical prime-q block is exactly

    C_p = sum_eta sigma_eta [ log k * K_p^-(eta) - log(pk) * K_p^+(eta) ]
        = sum_eta sigma_eta log k [K_p^-(eta)-K_p^+(eta)]
          - (log p) sum_eta sigma_eta K_p^+(eta),

where `sigma_eta` is the retained reduced arithmetic sign (or its exact later Liouville compression). This is just algebra and spends no sign. It includes hard-cell boundaries automatically.

The first term is the true coefficient-transport commutator. The second is G947's exact prime logarithmic defect. Neither term is known to have a fixed-log bound from the frozen packet.

### Ratio-localizer specialization
If the two assignments differ only by evaluating one common physical ratio profile `F_m` under the transfer and every other coefficient is identical, with `a=log p` and `z'=log(k/E)`, then pointwise in the reduced core

    C_p(F;z') = log k [F_m(z'-a)-F_m(z'+a)] - a F_m(z'+a).

Equivalently the Fourier multiplier is

    log k (p^{-i tau}-p^{i tau}) - (log p) p^{i tau},

which is the q=p specialization of G947's Walsh factorization.

Crucial scale check: G609's physical ratio cell has O(1) support width in z. Even p=2 moves z by `2 log 2 ~ 1.386`; smoothness/Taylor estimates alone therefore do not yield any N-decaying factor. For `p<exp(D(loglog N)^2)` the shift can grow like `(loglog N)^2`, not shrink.

### Exact cell-restoration identity and boundary localization
For any collection of common ratio profiles `{F_j}` let `W=sum_j F_j`. Summing the preceding identity over all restored cells gives exactly

    sum_j C_p(F_j;z')
      = log k [W(z'-a)-W(z'+a)] - a W(z'+a).

Thus cell boundaries do not disappear by wishful smoothness: the full-size translation term is supported on the failure of the restored parent weight W to be invariant under the shift. If W is exactly constant on a transfer-saturated interior, the translation term cancels there, leaving the `-log p` defect. At the outer parent boundary it remains an explicit boundary commutator. No frozen theorem gives fixed-log mass for this symmetric-difference boundary. Reassembling *all* factor pairs so W is globally unlocalized invokes the G836 identity and reconstructs Lambda rather than producing a new small term.

### New absolute prime-tail reduction
G948's reciprocal-mass envelope sharpens on the prime layer. For any P>=2,

    sum_{prime assignment states, q=p>=P} 1/q
      <= 2 sum_{p|c, p>=P} 1/p
      <= 2 #\{p|c:p>=P\}/P
      <= 2 log|c|/(P log P).

The factor 2 allows both assignments `(d,e)=(p,1)` and `(1,p)`. For polynomial-size row target `|c|<=N^{C_c}`, this is `<= 2 C_c L/(P log P)`. Combining with G948's absolute physical envelope `XY L^{C_phys}` shows that for any requested A, choosing a fixed `B_A>A+C_phys+3` and `P_A=L^{B_A}` makes all prime target-gcd states `p>=P_A` arbitrary-log negligible before using `mu(e)` or any other physical sign. Hence G1004 rigorously narrows G948's live prime interval from `p<exp(D_A(loglog N)^2)` to a polylogarithmic prime collar `p<L^{B_A}` (with B_A depending on the requested final precision/budget).

This positive reduction still leaves p=2 and therefore does not solve the commutator theorem.

## Final mathematical classification before sealing
- New exact scope correction: matched `T_p` preserves the reduced Route331/345/G708/G729 determinant/reflection arithmetic core; the genuine defect is in physical coefficient transport/support/boundary data plus the explicit logarithmic change.
- New exact zero-extended prime-block identity: `C_p = sum sigma log k_2 (K^- - K^+) - (log p) sum sigma K^+`.
- New exact integrated ratio specialization and parent-cell restoration identity; `O(1)` ratio width rules out a Taylor/smoothness fixed-log gain even at `p=2`.
- New proved component theorem: using G948's positive reciprocal envelope, all prime target-gcd states `p >= (log N)^{B_A}` are arbitrary-log negligible for sufficiently large fixed `B_A` depending on the requested final precision and fixed physical log budget.
- Remaining open theorem: complete physical zero-extended commutator on `p < (log N)^{B_A}`, especially the legal `p=2` layer.
- No new external theorem was used positively; no new source-correction/withdrawal dependency arises.
- H4 remains OPEN; binary Goldbach remains OPEN.

## Pre-seal diagnostics / scope
- `outputs/G1004/CHECKER.py` rerun successfully with `G1004_CHECKER=PASS`.
- Diagnostic counts: 53,372 reduced-core cases; 63,025 prime toggles; 5,000 formal commutator checks; 2,000 Fourier-multiplier checks; 3,000 cell-restoration checks; 40,000 prime-tail checks; 1,055 reduced root-core checks.
- `git diff --check -- outputs/G1004` clean.
- `git status --short -- outputs/G1004` showed only `?? outputs/G1004/`.
- Local secret scan on `outputs/G1004/**` returned no findings.
- Owned artifacts before sealing: `CHECKER.py`, `RESULT.md`, `TRACE.md` only.


## Final seal / durable completion
- Final frozen `RESULT.md` SHA-256: `3443b1b73ba597fa6dd467b9b5c0309221291067c2dae86d1a9ea881af335f14`.
- Wrote `outputs/G1004/RESULT.sha256` with the same digest.
- Set `RESULT.md` read-only and rehashed it unchanged; `IsReadOnly=True`.
- Re-ran `git diff --check -- outputs/G1004`: clean.
- Scoped status remained `?? outputs/G1004/`; no G1004 write outside the owned directory was made.
- Re-ran local secret scan on `outputs/G1004/**`: no findings.
- Official LWS durable completion command succeeded:
  `python -m lws child-complete goldbach-g1004-260901 --completion-ref sha256:3443b1b73ba597fa6dd467b9b5c0309221291067c2dae86d1a9ea881af335f14 --json`.
- Returned durable status `completed`, legacy task state `COMPLETED`, generation `0`, protocol revision `1`.
- RESULT is not modified after this freeze.
