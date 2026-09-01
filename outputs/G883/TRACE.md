# G883 TRACE — hostile integration audit

Date: 2026-09-01
Durable child: `goldbach-g883-260901`
Logical session: `s_4bcfc4a4e0c5bbcd1161a9b8`

## 1. Protocol and dependency chronology

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G883.md` first. Fixed adversarial even `N`; no target averaging; preserve physical signs and one-count chronology; no Lean/lake; no push; only `outputs/G883` writable.

The task warned that G824 and G830 were unfinished at dispatch. At the G883 dependency gate:

- G824 had become frozen/read-only with matching RESULT hash `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`, but it is an M2 task and irrelevant to this H4 integration.
- G830 RESULT existed but was not read-only and had no `RESULT.sha256`. It was therefore treated only as provisional comparison and not used positively.

Positive H4 inputs were independently hash-checked against sidecars and read-only before use: G831, G832, G716, G734, G755, G783, G785 and G732. Exact hashes are in `SOURCE_HASHES.txt`.

No new external theorem is imported by G883. The analytic theorem inputs used by the unmatched deletion are inherited through hostile-certified G831, which directly primary-source audited them.

## 2. Character-label partition

Let `chi_*` be the synchronized exceptional primitive label, if it exists. For a dangerous-mask descendant use source label `xi`, moving primitive label `eta`, and rename the dangerous-mask factor `d_mask`. Frozen G716/G734 give

`cond(eta)=q_xi d_mask`, `(d_mask,q_xi)=1`.

The exact disjoint partition is:

- matched: `xi=chi_*`, `eta=chi_*`;
- projector-only: `xi=chi_*`, `eta!=chi_*`;
- outer-only: `xi!=chi_*`, `eta=chi_*`;
- nonexceptional: neither is `chi_*`.

If `d_mask>1`, then `cond(eta)>q_xi`, so a nonprincipal dangerous-mask descendant cannot be matched. Projector-only has `q_eta=q_* d_mask`; outer-only has the unique complementary factor `q_*=q_xi d_mask`. No poles from different additive mask summands may be multiplied together.

## 3. Notation firewall

A real integration hazard was found: ancestors use `d` for unrelated objects. G883 fixes canonical names:

- `d_mask`: dangerous-mask conductor factor;
- `d0=(B,C)`: target-sharing gcd datum in the short primitive-g packet;
- `f|T(z)`: optional primitive-g singleton divisor;
- `b|A1(z)`: optional shared-singleton divisor.

These are distinct coordinates and are never merged.

## 4. Sign chronology

On the exact squarefree target-sharing row `u=hv`, `g_h=h t_h`, the physical sign is

`mu(hv)mu(g_h)=mu(v)mu(t_h)`.

There is no surviving independent `mu(h)`. The legal order is: impose exact support; split labels; perform coefficientwise pole centering; retain all surviving signs; apply a positive one-variable estimate only to the isolated singular model; restore other families absolutely; never reuse an erased sign.

The checker independently verified this sign identity on 4096 disjoint squarefree prime-support assignments.

## 5. G832/G783 short physical support

For the short coherent first-residue coordinate rename `d0=(B,C)` and use

`z=hvn=un`, `R(z)=C-Bz`.

Since `u,n` are squarefree, every physical `z` is cubefree. For target primes `p|C`, `(v,C)=1` gives

`v_p(z)=1_{p|h}+1_{p|n}`.

Hence exponent 2 forces `p` into both `h,n`; only exponent 1 can remain optional.

With the G832 notation:

- `e_q(z)` is the conductor-forced singleton part;
- `D(z)` is the forced doubled nonconductor C-only part;
- `T(z)` contains only eligible singleton nonconductor C-only primes;
- `A2(z)` contains forced doubled shared-simple primes;
- `A1(z)` contains optional singleton shared-simple primes.

The exact physical state is

`e=e_q(z)D(z)f`, `f|T(z)`;

`a=A2(z)b`, `b|A1(z)`;

`h=ea`, subject to the inherited coherence, character-unit and primitive-gcd masks.

Exact zero sectors include non-squarefree `d0`, `p^3|z`, deep-shared `(z,J)>1`, doubled conductor C-only primes, doubled free C-only primes with `p^2|C`, shared-conductor character zeros, omitted forced primes, and base-mask failures.

On populated support, G755's `K(z)` splits as `K(z)=D(z)T(z)`, agreeing with G783's `K2,K1` notation. Doubled primes are not Walsh variables.

## 6. Walsh audit

For optional primitive-g singleton `p|T`, the exact bare multiplier is

`alpha_p=-chi(p)p^(1-beta_0)`.

Since `p` is outside the exceptional conductor and `beta_0<1`, `|alpha_p|>1`; neither `1+alpha_p` nor `1-alpha_p` vanishes.

For a shared-singleton direction the Walsh factor is `1+(-1)^V`, so every nontrivial shared-singleton Walsh mode vanishes exactly.

Therefore shared-singleton nonzero modes are exact zeros, but the primitive-g singleton cube has no free Walsh-zero direction. The literal physical localizer remains the unresolved input.

## 7. G831 unmatched pole-centering

G831 hostile-certifies exact coefficientwise centering of the exceptional projector and moving Möbius sequence.

Projector-only: the explicit projector pole model is arbitrary-log negligible on short and long `v`; the pole-centered fixed-reflection core survives.

Outer-only with nonprincipal source `q_xi>1`:

- short: the explicit macroscopic `n` pole model is arbitrary-log negligible; the centered `n` fixed-reflection core survives;
- completed long: every term containing the macroscopic `n` pole is arbitrary-log negligible; the exact combined survivor is `b_*(v)b_*^circ(n)Q_xi(...)`, equivalently one `v` residue plus the fully centered remainder.

The ancestry does not prove that the phrase “primitive real quadratic source projector” excludes conductor 1. A possible `q_xi=1` outer-only subtype is therefore retained because its reflected projector may carry the ordinary principal prime/zeta pole.

## 8. Exact G831/G832 overlap

Physical support restriction and coefficientwise centering are both exact, so on a short singular model represented in the Route361 `z` coordinate the G832 support can be imposed before G831's split.

But G831 deletes the entire explicit projector-only singular model to arbitrary-log precision. Restricting that already-deleted model to the smaller G832 support does not create a new survivor. This prevents double counting.

Conversely, G832's Walsh formula is certified on the Route361/G755 short coherent first-residue coordinate. G883 does not transplant it automatically into G831's outer-only centered short core or other changed projector/moving coefficients.

Canonical scope:

- G831 controls unmatched singular-model reduction;
- G832 controls the surviving coherent/matched short first-residue physical support;
- their intersection adds no extra branch.

## 9. Matched survivors and G830 gate

Matched short: nonprincipal dangerous-mask matched descendants are absent. The label-preserving finite matched short main survives and is physically narrowed by G832 to the forced/optional state above. No arbitrary-log bound for its remaining optional primitive-g localizer is proved.

Matched long: G732 remains the hostile-certified frontier. Its completed target-coprime `v` series is `G_C(s)/L(s,chi_*)` with genuine residue `G_C(beta_*)/L'(beta_*,chi_*)`, `G_C(beta_*)>0`; the globally synchronized contour is too narrow for a fixed log on the physical long length.

Because G830 was not final frozen/hash-valid at the dependency gate, G883 does not promote the later G784/G835 actual-conductor matched-long candidate.

## 10. Independent diagnostic

`check_g883.py` verifies:

- exact four-way label partition;
- nonprincipal matched exclusion;
- physical sign identity;
- target-prime valuation forcing;
- shared-singleton Walsh exact zero;
- primitive-g Walsh factor nonvanishing;
- forced/optional cube separation;
- principal-conductor convention checks.

Final line: `ALL_G883_DIAGNOSTICS_PASSED`.

Finite checks are diagnostic only.

## 11. Final classification

Promoted: G831 unmatched pole-model reduction; G832/G783 short physical primitive-g reduction; exact overlap/no-double-counting rules; canonical notation firewall and survivor list.

Still open: matched short full main; matched long; projector-only centered core; outer-only centered short core; outer-only long v-residue and fully centered core; possible principal-source subtype; whole H4; binary Goldbach.

## Final acceptance gate

- Independent checker rerun after artifact creation: `ALL_G883_DIAGNOSTICS_PASSED`.
- `RESULT.md` frozen read-only: `True`.
- Frozen RESULT SHA-256: `a4c983658cc3993610ce61d2d4ed85aee9a71f5ea420132cc3692bf8c3a2001a`.
- `RESULT.sha256` written and matched the frozen RESULT on recomputation.
- Scope validation: `git status --short -- outputs/G883` shows only `?? outputs/G883/`; this child wrote only its assigned directory.
- Secret scan of `outputs/G883`: no findings.
- No Lean/lake and no push.
- Dependency chronology retained: G824 was frozen/hash-valid at the G883 gate but irrelevant to H4; G830 lacked final RESULT.sha256/read-only freeze at the gate and was not used positively.
- H4 remains OPEN. Goldbach remains OPEN.
