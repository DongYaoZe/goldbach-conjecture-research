# G529 TRACE — exact transition equality / bounded-polylog nucleus audit

Date: 2026-08-31  
Durable child: `goldbach-g529-260831`  
Logical session: `s_7b6f101a80a5577ce1569916`  
Goal-mode run: `r_f0e7ec4d7b19ec34c419efe5`

## 0. Durable setup

The user supplied the short continuation key `G529`. The controlling project packet is `tasks/G529.md`.

A fresh Local Shell MCP logical session was started in Goal mode. The task packet itself did not print the durable child id, so the initially guessed prior-batch id `goldbach-g529-260830` was tested and correctly rejected by LWS as an unknown child. No project mutation followed from that failed lookup.

`lws doctor --json` showed that LWS 0.11.0 has migrated its active registry to

`C:\Users\Administrator\AppData\Local\LocalShellWebSupervisor\registry.sqlite3`.

The active registry was inspected read-only and contained the exact assignment

`goldbach-g529-260831`, child key `g529`, parent `goldbach-main-260828`.

The session was then successfully bound with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g529-260831 --session-id s_7b6f101a80a5577ce1569916
```

which returned

`goldbach-g529-260831 session=s_7b6f101a80a5577ce1569916`.

Scope constraints obeyed throughout:

- fixed adversarial even `N`;
- only task-owned writes under `outputs/G529/`;
- preserve `TRACE.md` + `RESULT.md` and final `RESULT.sha256`;
- no Lean/lake;
- no push;
- no sectorwise zero/principal deletion.

## 1. Task target

`tasks/G529.md` asks specifically for the innermost Route216 transition regime

`r=N^lambda Z`, `1<=Z<=log^C N`, including `Z=1`,

and asks whether one extra post-Route125 logarithm can be obtained from:

- signed residual Möbius;
- prime×cofactor dispersion;
- Brun--Titchmarsh / BDH with the fixed reciprocal phase;
- prime-sensitive Irving refinements;
- exact equality reassembly.

A new fixed power is not required; a post-restoration `log^{-1-eta}` gain would suffice. The packet explicitly forbids faking closure if no source theorem matches.

## 2. Core project sources

Read directly:

- `00_RESEARCH_PROTOCOL.md`.
- `synthesis/PARENT_ROUTE_216_integrated_residual_free_U1_after_Route205.md`.
- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`.
- `synthesis/PARENT_ROUTE_205_factorable_modulus_Irving_candidate.md`.
- `synthesis/PARENT_ROUTE_198_signed_qh_U1_target.md`.
- `synthesis/PARENT_ROUTE_209_post916_structural_nogo_bundle.md`.
- G451, G464, G471, G473, G483, G484, G488, G489 results for interface cross-checks.

Hashes explicitly rechecked:

- Route216: `CE567854620653A601A4DE4D9AE4C29CE1D6C6E6D75131F5C4256B19BEBB1794`.
- Route125: `353B9BB5DB297026A632DF367FC4C7D6C4829AC9A7F8602CA799938E681BA085`.
- G464 RESULT: `E7686C0080FB87E4320E8A694DAF777C740ED6DAEE7A6202B441277ED3DDFC6B`.
- G489 RESULT: `2C8B9B153B5DE72F4830D9E46F392FB26F821A7162CE1FF6B124890A0490AC84`.

G509/Route223 were read only after the independent G529 work had identified the same transition geometry and prime-density question. Their one-child positive polylog-collar refinement is not used as a premise of G529's negative/equality verdict.

At the time of the G529 audit, dedicated G527/G528 duplicate/source outputs had not yet appeared in the workspace. G529 therefore does not wait on or silently assume their future verdicts.

## 3. Primary Irving source audit

Primary cached source:

- `outputs/G483/sources/irving1301.6372.txt`, SHA-256 `2A11E879CE470B9119A0CD1A50CE0C65E758F7D09853D261287D2139C3D10100`;
- PDF SHA-256 `E33CE581863D13081BDE2F7DA03B3E798C237DCA9C553C7710B917C96F8EB810`.

Read the literal Lemma 3.2 proof around pp. 6--9. The exact proof order relevant to G529 is:

1. outer triangle over one reciprocal variable;
2. Cauchy in the modulus / second reciprocal variable;
3. expand the second reciprocal pair;
4. diagonal pair contributes the first branch;
5. off-diagonal pair is converted by reciprocity to an incomplete Kloosterman sum;
6. Lemma 2.1 supplies a square-root term `c^(1/2)` plus gcd-dependent terms;
7. the binding square-root term is independent of the numerator `b=a(m1-m2)`;
8. remaining gcd sums use `sum_{h<=H}(h,n)<=H tau(n)` and fixed divisor-function estimates.

This source order is what makes the forced-prime density audit and the residual-Möbius no-go precise.

## 4. Independent transition anatomy

The shrinking-collar `q=pr` anatomy was proved directly by a first-crossing argument; no G509 lemma was assumed.

For collar width `w=o(1)` with fixed structural slack, choose a lower-collar divisor `d`. Every prime in its complement must be either extremely small or near-giant, otherwise multiplying it by `d` produces a forbidden interior divisor. First crossing shows all extremely small factors have total exponent at most the remaining lower-collar width. Two near-giant primes cannot fit. Hence exactly one near-giant prime exists and the complementary cofactor has exponent in the lower collar.

The converse is immediate from the divisor structure of `q=pr`. Therefore the internal factorization of `r` is arbitrary; `r` may be prime.

## 5. Equality-scale algebra

With

`H=P/Q=N^(beta-1/2)`

and

`lambda=2beta-1`,

G529 noticed and checked exactly

`N^lambda = H^2`.

For `R=N^lambda Z`, `R=H^2 Z`.

This equality was tested as a possible h-dispersion mechanism. The standard coefficient-blind h-Parseval architecture returns exactly `N` even at ideal diagonal energy, so the relation is a useful theorem coordinate but not an automatic saving.

## 6. Exact prime-sensitive Irving budget

Write `rho=lambda+delta`, `Z=N^delta`. The binding Irving branch is

`P^(1/2) R^(5/4) G^(3/2)`.

Exact exponent simplification gives

`1-delta/4`,

hence `N Z^(-1/4)`.

Because `G` is an actual prime variable in the transition anatomy, the primary Cauchy expansion runs over prime pairs. Pair cardinality `G^2/log^2 G` gives, after the final square root, exactly one `1/log G` on the critical branch. This is independent of any candidate G509 bookkeeping claim; it is visible directly in Irving's proof.

Route125's macroscopic logarithmic lift costs `+log N`. Since `log G~log N`, the forced prime density is consumed by the lift. In an intentionally optimistic zero-overhead model the restored scale is therefore `N Z^-1/4`.

Consequently the collar power alone needs

`Z^(1/4)/log N -> infinity`,

or `Z >> log^(4+o(1)) N`, to reach `o(N/log N)`. This is a necessary threshold for this architecture before all actual fixed polylog losses are restored. Equality `Z=1` is still missing one logarithm.

## 7. Requested mechanism tests

### 7.1 Signed residual Möbius

Physical squarefreeness gives `mu(q)=-mu(r)` on `q=pr`. Irving's outer triangle/Cauchy erases this sign before the critical Kloosterman branch exists. Ordinary Mertens cancellation cannot be Abel-summed through the modular inverse `bar r mod n`. Any successful use of `mu(r)` therefore requires a new signed reciprocal theorem before that triangle/Cauchy.

### 7.2 Brun--Titchmarsh / BDH

At equality `R<=G^(1/2)`, so prime distribution modulo the residual scale is formally in the BV range. But CRT leaves two simultaneous reciprocal factors, one modulo `r` and one modulo the varying prime `p`. More decisively, Irving's binding `c^(1/2)` incomplete-Kloosterman term is independent of the numerator `K(p1-p2)` and is summed over all off-diagonal prime pairs. BT/BDH can alter congruence/gcd side terms but not this binding term. A new mean-value theorem over the prime-pair Kloosterman family would be needed.

### 7.3 h-Parseval / equality `R=H^2`

Generic Parseval gives `Q/sqrt(H) * sqrt(QP)=Q^2=N` at diagonal energy. No gain.

### 7.4 Full residual tensor CRT

At `rho=lambda`, the zero-margin Bourgain--Garaev three-interval entropy condition reduces exactly to `beta<9/16`, so it fails everywhere in the strict G529 strip. Partial splitting is only a factorable-r component and fails on prime residuals.

### 7.5 Irving orientation swap

The two equality branches simply exchange roles. Both see the same unique giant prime. Two upper bounds cannot multiply the same density gain.

### 7.6 Exact Vaughan equality reassembly

Since C,D vanish and A is safe, the hard B packet may be written as safe A minus the original Lambda projector. This makes the reciprocal modulus a genuine prime `n` after restricting away proper prime powers. It was tested against the primary Fouvry--Kowalski--Michel fixed-prime Type-II trace-function theorem.

After restoring the `Lambda(n)` mass, the three exact N-exponents are

`1/2+3 beta/4`, `1`, `(9 beta-1)/4`.

The third is fixed-power above one throughout the target strip. Thus this legal reassembly is not the missing logarithmic theorem; it reconstructs a harder prime-modulus trace family.

## 8. Exact exponent checker

A transient Local Shell Python checker, writing no project file, used exact rational arithmetic at `beta=9/16`, `23/40`, and `7/12` and verified:

- `lambda=2(beta-1/2)` exactly;
- Irving `E2=1` at equality;
- FKM reassembly exponents:
  - beta=9/16: `59/64, 1, 65/64`;
  - beta=23/40: `149/160, 1, 167/160`;
  - beta=7/12: `15/16, 1, 17/16`;
- `lambda<=nu/2` throughout the closed endpoint calibration;
- the full tensor entropy edge coincides with equality only at beta=9/16 and lies strictly below it for beta>9/16.

The checker also printed the intrinsic ideal threshold `Z >> L^(4+o(1))` derived from `N Z^-1/4` versus `N/L`.

## 9. External primary/current-source checks

The Fouvry--Kowalski--Michel author-hosted primary paper was inspected directly for the fixed-prime Type-II trace-function theorem used in the negative reassembly comparison. Fouvry--Michel's earlier inverse-exponential prime paper was also inspected as a possible specialized substitute. Neither was promoted into a positive G529 theorem.

A freshness scan was made for 2025--26 complete-Kloosterman / reciprocal-fraction improvements. Current complete-sum results do not literally match the incomplete signed fixed-target family needed here after all restoration. One recent claimed reciprocal-fraction improvement also carries an author-noted missing-factor erratum and was not used. These searches support only the interface statement “no matching black box located”, not any impossibility claim.

## 10. Final theorem target

The sharp safe post-restoration successor is

`T_inner(Z) << N Z^(-1/4) / log^(1+eta) N`

for some fixed `eta>0`, uniformly for `1<=Z<=log^C N` and fixed adversarial N.

Equivalent useful mechanisms would be:

- signed reciprocal Möbius in r before outer triangle/Cauchy;
- nontrivial average cancellation of the binding incomplete Kloosterman term across prime pairs;
- a weighted h-Cayley/subdiagonal energy theorem using R=H^2;
- another cross-modulus theorem preserving the physical sign through the analytic gain.

None is proved here.

## 11. Classification discipline

Promoted in RESULT:

- independent transition anatomy;
- equality `R=H^2` identity;
- exact `N Z^-1/4` binding scale;
- one universal forced-prime logarithm and its cancellation by Route125 lift;
- ideal architectural threshold `Z>>log^(4+o(1))N`;
- precise no-gain interfaces for standard BT/BDH, h-Parseval, full tensor, orientation swap, and Lambda+FKM reassembly;
- sharp remaining signed-log theorem target.

Not promoted:

- any equality deletion;
- a proof of the whole bounded-polylog nucleus;
- G509's un-duplicated positive collar as certified parent evidence;
- any claim that all future dispersion/Kloosterman methods are impossible;
- Goldbach.

No Lean/lake command was run. No push was performed.

## 12. Pending freeze steps

After writing these artifacts: validate UTF-8 and output scope, compute/freeze RESULT SHA-256, write `RESULT.sha256`, set RESULT read-only, recheck the hash, durable-complete the LWS child, and append the immutable completion record to this TRACE only.

## Final freeze / continuation closeout

Continuation on 2026-08-31 completed the administrative freeze that remained after the mathematical audit.

- Frozen `RESULT.md` SHA-256: `D43D10E76F39A1EE8682DA9E005960B54852C26732F836F9F200284BD52A1F26`.
- `RESULT.sha256` written with that digest.
- `RESULT.md` set read-only after hashing.
- The digest was recomputed after the read-only transition and matched exactly.
- No mathematical content in `RESULT.md` was changed during continuation.

## Final freeze / continuation closeout

Continuation on 2026-08-31 completed the administrative freeze that remained after the mathematical audit.

- Frozen `RESULT.md` SHA-256: `D43D10E76F39A1EE8682DA9E005960B54852C26732F836F9F200284BD52A1F26`.
- `RESULT.sha256` written with that digest.
- `RESULT.md` set read-only after hashing.
- The digest was recomputed after the read-only transition and matched exactly.
- No mathematical content in `RESULT.md` was changed during continuation.

## Durable completion reconciliation

The first `child-complete` transport call timed out without returning a result. It was **not replayed blindly**. A direct read-only query of the active global LWS registry using `sqlite3.exe` confirmed that the mutation had committed successfully:

- durable task: `goldbach-g529-260831`;
- legacy task state: `COMPLETED`;
- worker-protocol task status: `completed`;
- revision: `1`;
- completion ref: `sha256:D43D10E76F39A1EE8682DA9E005960B54852C26732F836F9F200284BD52A1F26`;
- bound logical session: `s_7b6f101a80a5577ce1569916`.

No second `child-complete` mutation was issued after reconciliation.
