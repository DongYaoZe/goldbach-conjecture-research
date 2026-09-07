# G1063 TRACE

Task: `G1063 - Small-composite two-prime H4 commutator theorem`

## 1. Protocol / session

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G1063.md` directly.
- Task is not STRICT BLIND.
- Started durable logical session `s_9bdfb4e89f6e377076137c3f` in Goal mode.
- Bound durable LWS child `goldbach-g1063-260901` to that session.
- Fixed one adversarial sufficiently large even target `N`; no target averaging.
- No Lean/lake; no push; only `outputs/G1063` written.

Protocol SHA-256:
`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`

Task SHA-256:
`690e08e4af6d60a881e449d14154cdf303603f27a7ca8ccb705ccfe9d36cdb59`

## 2. Frozen dependency gate

Read and checked frozen/read-only results and sidecars:

- G609 `40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364`
- G672 `60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966`
- G681 `2403bf398d40d3713ae31e738cc6ab6f55ab36795d1a603735b65c7c58c44a4d`
- G708 `d76b1e6d9966d6664f689048d2e0ff0d8448c9305d2b0b7df06528b2c2419994`
- G729 `61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370`
- G834 `48ab1c7801a7caa15163e9402d5e3c1a96621b7551fb22ac5c8e11459eff251b`
- G885 `6dc6e32c27c72abc02fa7e762165662afc12f8b802ef39ddef6a3dfcc161b449`
- G947 `d8fd2d669c142441a0fe7781342d75150599a6f487b8a641598976d902235f27`
- G948 `e6b7ae90a1d4cfaac19f3b7b34b9adb65fb3486e6ad69fb8fd8aaababc1db450`
- G1004 `3443b1b73ba597fa6dd467b9b5c0309221291067c2dae86d1a9ea881af335f14`
- G1005 `60f51fa67027e3085d95455aca3da6780f802e1f1d9b14fac3de452af3ca11db`

No unfinished sibling theorem was used positively. G1061/G1062/G1064 task packets were inspected only to understand wave separation, not as mathematical inputs.

No external theorem is used positively in the new G1063 arguments. New content is exact algebra/dependency transport/elementary divisor bookkeeping, so no new primary-source correction or withdrawal audit is required.

## 3. Starting obstruction from G1005

G1005 proves for every squarefree composite `q` and any two distinct `p,r|q`:

`H_q = sum_U (-1)^|U| Delta_p Delta_r A_q(U)`

with missing physical corners represented by zero. Thus the whole small-composite family reduces to a background-stable two-prime theorem.

G1005 also proves that the ratio-frequency center zero alone is not enough: fixed `q=6` has a nonzero multiplier at fixed material frequency.

## 4. Correction imported from G1004 and extended to arbitrary background

G1004 re-audits the exact variable chronology for a matched prime toggle and shows that G947's earlier warning was too broad: once the G672 reduced tuple is fixed, the later determinant/reflection variables are built from that tuple and hence are transfer-covariant.

For G1063, fix `q` and a background assignment. Toggling `p,r` between `d` and `e` preserves `q`, and by definition every corner has the same `k_2,E_1,n_2,c_2`. Therefore the G1004 covariance proof iterates/background-stabilizes without a new hypothesis. In particular the downstream `g,h,s,M,P`, descended reflection target/root step and G834 master target/root step are common on matched four-corner states.

Guardrail: this does not prove the complete physical coefficient is invariant. Support/localizer/one-count/kappa/root-number information not already a function of the reduced tuple remains inside the coefficient.

## 5. New exact four-corner logarithmic identity

Orient toggles so adjoining `p`/`r` moves that prime to the `e` side. Let `K_00,K_10,K_01,K_11` be the complete integrated non-logarithmic physical coefficients and set

`L_U=log(e_U k_2)`, `a=log p`, `b=log r`.

Then direct expansion gives

`L_U K00 - (L_U+a)K10 - (L_U+b)K01 + (L_U+a+b)K11`

`= L_U(K00-K10-K01+K11) + a(K11-K10) + b(K11-K01)`.

This is exact, keeps all signs/selectors inside K, and proves:

- no standalone second-order logarithmic defect;
- exact vanishing when complete K is transfer-covariant;
- actual difficulty is first/mixed differences of the physical coefficient.

A checker independently tests this identity on random numerical four-corner data.

## 6. Ratio/cell boundaries

G1004 proves one-toggle invariance of G672's ratio-survivor gate under natural state/scale transport. The proof is algebraic and background-independent, so applying it successively to p and r yields four-corner invariance.

Restoring a smooth factor-cell partition cancels internal cell boundaries exactly; remaining boundary is the parent physical support translated by fixed shifts. Fixed shifts `2 log 2`, `2 log 3` do not shrink as N grows, so G609 smoothness/BV cannot alone produce `L^-delta`.

This is a theorem-interface obstruction, not a counterexample to the actual H4 arithmetic.

## 7. New large-prime-factor tail deletion

For complete squarefree assignment states use G948/G1005 absolute mass `2^omega(q)/q` up to fixed logarithmic factors.

For `P>=2`, union over a large prime `p|q`, `p>=P`:

`sum_{q|rad(c), P+(q)>=P} 2^omega(q)/q`

`<= 2 prod_{l|c}(1+2/l) sum_{p|c,p>=P} 1/p`.

G1005 gives `prod(1+2/l) <= (1+log|c|)^2 << L^2`.

G1004's fixed-target divisor count gives

`sum_{p|c,p>=P} 1/p <= log|c|/(P log P) << L/(P log P)`.

Therefore the complete mass is `<< L^3/(P log P)`. Taking `P=L^B` with B larger than the fixed restoration exponent plus desired precision deletes all small-composite q containing a prime >= L^B to arbitrary fixed log precision, without spending a sign.

A checker tests the finite Euler-product/union inequality on many random squarefree prime sets.

## 8. Final verdict

Requested theorem remains OPEN. The sharp surviving theorem target is narrower:

- `q` squarefree composite, `1<q<H_A`;
- every prime divisor of q is polylog-small;
- choose any p,r|q and any legal background assignment;
- retain complete zero-extended physical coefficient/sign chronology;
- prove `Delta_p Delta_r A_q(U) << (Y/q)L^-A*` uniformly.

G1005 then deletes the whole remaining composite family after fixed-log restoration.

H4 remains OPEN. Binary Goldbach remains OPEN.
