# G755 TRACE — hostile audit of G733 H4 short exceptional primitive-g compression

Date: 2026-09-01  
Durable child: `goldbach-g755-260901`  
Local Shell logical session: `s_b4f95152a6b38b06ab788834`

## 0. Session / protocol

Started a new Local Shell durable logical session in Goal mode and bound it to the pre-registered LWS child:

`goldbach-g755-260901 session=s_b4f95152a6b38b06ab788834`.

Hard constraints obeyed: fixed adversarial target; no target averaging promoted as proof; no Lean/lake; no push; no destructive workspace operation; all writes confined to `outputs/G755`.

At task start, `outputs/G755` did not exist. The only unrelated Git status entries observed were `outputs/G687/` and `outputs/G696/`; they were not touched.

## 1. Inputs read and provenance

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G755.md`;
- `tasks/G755_PROMPT.txt` and the Wave33 batch manifest;
- hostile-certified `synthesis/PARENT_ROUTE_361_hostile_certified_H4_short_exceptional_z.md`;
- frozen G733 `RESULT.md`, `TRACE.md`, checker and hash;
- frozen ancestors G677, G693, G705, plus the earlier G661/G669 exact short-branch interfaces where needed to locate the external `H_coh` / one-count / zero-extension semantics.

G733's final RESULT hash was independently recomputed as

`67005348cdbfec684419e2852448a1071288b439deafac23eb6d52d1c80ba1a6`,

matching `outputs/G733/RESULT.sha256`; the result file is read-only.

No unfinished sibling output was used.

Primary cached source text read directly for inherited exceptional-character facts:

- `outputs/G610/sources/kmt_linnik.tex`, especially the smooth-modulus zero-free alternative stating at most one exceptional zero, real and simple, attached to a unique real character;
- `outputs/G610/sources/kmt_mainthms.tex`, including the retained most-correlated character direction and the Landau--Page organization in the Moebius corollary;
- `outputs/G610/sources/guo_exceptional_modulus.tex`, only for the inherited one-global-conductor organization.

No new literature theorem is used in the G755 reductions.

## 2. Hostile reconstruction of G733

Reconstructed from G705/Route361 the exact fixed-z coefficient

`lambda(z) * sum_h sigma(r_h) mu(g_h) g_h^(1-beta0) chi(-B/t_h) chi(z/h) * primitive_mask * A_h(z/h)`

with every short-v, squarefree split, factor/product/ratio, affine, frequency and one-count selector retained physically.

Checked prime-by-prime:

1. `d=(B,C)` divides every `g_h`, hence non-squarefree `d` deletes all squarefree-g primitive rows.
2. For squarefree `d`, the exact good-h state is `h=e a`, where `e` uses primes of C absent from B and `a` uses shared primes with `v_p(C)=1`; then `g_h=d e`, `t_h=d/a`.
3. The character product collapses to `chi(-Bz/(de))` including the zero convention.
4. The repaired sign, primitive-g Moebius sign, density power and gcd mask depend only on `de` at fixed z.

Conclusion: G733 Sections 2--4 are correct, but the `a` aggregation must absorb every inherited selector by zero extension. The earlier exact interface confirms that one-count and transformed localizers are genuinely physical and cannot be dropped.

## 3. Hostile support analysis beyond G733

Started from G733's exact support set `E(z)` and factored it prime-by-prime.

Derived two cell-global necessary conditions for any populated state:

- `r_d=q0/(q0,C/d) in {1,2}`;
- `(B/d,q0)=1`.

Together with squarefree `d`, failure of either is an exact whole-cell deletion.

Then set `Q=rad(q0)` and `e_q(z)=gcd(z,P_perp,Q)`. Proved every `e in E(z)` has exactly the same conductor support `(e,Q)=e_q(z)`, and every conductor prime forced into `e_q(z)` must occur in z with valuation exactly one.

Removed conductor primes by defining `P_free=prod_{p|C,p not|Bq0}p` and

`K(z)=prod_{p|gcd(z,P_free), v_p(C-Bz)=1} p`.

Proved the exact set identity:

`E(z)={ e_q(z) f : f|K(z) }`

when the base state `g_*=d e_q(z)` passes the inherited coherence, character-unit and primitive-gcd masks, and `E(z)=empty` otherwise.

This gives `#E(z)=tau(K(z))` on base-admissible z.

## 4. Refined coefficient

Using reality of the exceptional character, for every optional `f|K(z)`:

- `mu(g_* f)=mu(g_*)mu(f)`;
- `(g_* f)^(1-beta0)=g_*^(1-beta0) f^(1-beta0)`;
- `sigma(r_{g_* f})=sigma(r_*)` because `f` is coprime to `q0`;
- `chi(-Bz/(g_* f))=chi(-Bz/g_*) chi(f)`.

Thus the only unresolved primitive-g divisor cube is

`sum_{f|K(z)} mu(f) chi(f) f^(1-beta0) B_{e_q f}(z)`.

This is strictly smaller than G733's raw `e in E(z)` sum. It does not provide a new analytic cancellation theorem because the exact physical `B_{e_q f}(z)` varies with f.

## 5. Reindex / no-go audit

Verified G733's switch

`lambda(e y) mu(d e) chi(-B e y/(d e)) = mu(d) lambda(y) chi(-B y/d)`.

Hostile scope note: this removes explicit e parity/character only after reindexing the global `(z,e)` family. At fixed z, the refined optional f cube still has `mu(f)chi(f)`. This is consistent because the quotient y, reflected geometry and localizers change under `z=e y`.

No overclaim was promoted from this no-go.

## 6. Deterministic complexity audit

Rechecked G733's exact row count `tau(gcd(z,P_perp S))`, harmonic average `<= Z H_Z`, raw split average `<= Z H_Z^2`, and Markov collar. All are correct deterministic envelopes.

The refined support gives the stronger pointwise primitive-g count `tau(K(z))` and arithmetic h-row count `tau(K(z))*tau(gcd(z,S))` on base-admissible z, but this still gives no arbitrary-log weighted deletion without a new amplitude theorem.

## 7. Diagnostics

Created `check_g755.py` and `check_g755.txt`.

The first run of the new checker passed. A later attempt to add explicit global-gate counters introduced a transient literal-newline Python syntax error in the child-owned checker only; it was immediately repaired and the full suite rerun successfully. No project/shared file was affected.

Final output:

```text
G755 parametrization cases: 7506
G755 non-squarefree-d empty cells: 159
G755 exact E(z) factorization cases: 51426
G755 forced conductor-state rows: 8582
G755 nonempty states satisfying global conductor gates: 7662
G755 arbitrary-localizer coefficient identities: 51426
G755 HOSTILE CHECK PASS
```

The coefficient diagnostic assigns arbitrary signed stand-in physical weights per `(h,z/h)` and checks exact equality of:

1. the original G705 fixed-z h-sum;
2. G733's e/a compression;
3. G755's forced-conductor/nonconductor-f refinement.

Finite checks are diagnostic only.

## 8. Final classification before freeze

`G733 CORE PASS + ZERO-EXTENSION INTERFACE CAVEAT + STRICTER CONDUCTOR/FREE-PRIME SUPPORT FACTORIZATION.`

New exact results suitable for parent integration:

- additional whole-cell zero gates `r_d notin {1,2}` and `(B/d,q0)>1`;
- conductor part of e is forced by z;
- exact support factorization `E(z)=e_q(z)*Div(K(z))` on a base-admissible state;
- exact primitive-g state count `#E(z)=tau(K(z))`;
- strictly smaller residual finite functional with only the nonconductor f cube left inside the physical coefficient.

No arbitrary-log closure of H4. Goldbach remains OPEN.

## 9. Freeze / hash / scope closeout

Final hostile checker rerun: PASS.

`git diff --check -- outputs/G755`: clean.

`Local_Shell_MCP secret_scan` over `outputs/G755/**`: no findings before freeze; rerun after this final TRACE append is required below.

`RESULT.md` was frozen read-only. Final SHA-256:

`19a64f8a4b280e4c168f80b3e8eec3574c65cbf27ecbc9f989133d2c4bcd338e`

persisted in `outputs/G755/RESULT.sha256`.

Unrelated concurrent output directories exist elsewhere in the workspace; G755 did not modify them. G755-owned files are exactly the files under `outputs/G755`.

Final post-TRACE `secret_scan(outputs/G755/**)`: **PASS, no findings**. No G755 file is modified after the subsequent verification scan.
