# G875 TRACE

Date: 2026-09-01 (+08:00)
Durable child: goldbach-g875-260901
Logical session: s_e7571d6255d12bd87938d909

## Chronology

1. Read `tasks/G875.md` and `00_RESEARCH_PROTOCOL.md`.  Task: hostile global restoration of frozen G829 through all Gamma/target/lift/descendant families; map the deleted part of corrected Route390; separate overlaps with G789 and G826; G824/G830 subject to a dependency gate.
2. Started durable Local Shell logical session `s_e7571d6255d12bd87938d909` in Goal mode and bound LWS child `goldbach-g875-260901`.
3. Dependency gate:
   - G789 RESULT read-only/hash-valid: PASS.
   - G826 RESULT read-only/hash-valid: PASS.
   - G829 RESULT read-only/hash-valid: PASS.
   - G824, unfinished at dispatch, had become read-only/hash-valid before this gate: eligible frozen evidence.
   - G830, unfinished at dispatch, had RESULT.md but no RESULT.sha256 and was not read-only: provisional only.  It was not used positively.
4. Read Route390 and reconstructed the exact state `q=A t c v g w x y`, `Gamma=A v g`, `s=gw`, `j=Gamma ell`, with centered active coefficient and passive identity `tcwy=q/(Gamma x)`.
5. Re-read G789's hostile restoration ledger.  Confirmed that the crucial uniformity mechanism is the reciprocal `1/Gamma`: after the active cutoff is inserted, target divisors cost `sum_{A|N}1/A`, v/g/w are absolutely summable, and t/c/y cost fixed logs.
6. Inserted frozen G829's local theorem.  On `x~X>=X_KC`, its only global change is `X -> X^(1-delta_K)` after coherent ell/p1 restoration and trivial p2 restoration.
7. Derived the G875 dyadic majorant
   `P^2 X^(1-delta_K)/(tc s phi(v)phi(w)) * sum_y tau(wy)/phi(y) * L^C`.
   Using `Gamma X^(1-delta_K)<=J L^-B`, `P^2J=Q^2`, `Gamma=Avg`, `s=gw`, this becomes
   `Q^2 L^(-B+C) tau(w)/(A t c v g^2 w phi(v)phi(w))`.
   Therefore the complete Gamma/target/lift/descendant restoration is fixed-log/absolute and the full source-legal G829 union is arbitrary-log negligible after increasing B for the O(log Q) dyadic shells.
8. Established the non-overlap priority with G789.  On source-legal X, G789's condition implies G829's because `X^(1-delta_K)<=X`.  Assign all old small-active states to G789 and only the strict difference `J L^-B<Gamma X` but `Gamma X^(1-delta_K)<=J L^-B` to G829.
9. Derived the strengthened survivor.  For `x>=X_KC`, failure of the G829 cutoff gives `Gamma x^(1-delta_K)>J L^-B`; combining with `q~Q` yields `tcwy<<H L^B x^-delta_K`.  For `x<X_KC`, only the old G789 `tcwy<<HL^B` remains.
10. Mapped the power-scale width.  For `Gamma=Q^gamma`, `x=Q^theta`, old deletion is `gamma+theta<=2-2beta`; new source-legal deletion is `gamma+(1-delta_K)theta<=2-2beta`.  On Gamma=1 the cutoff exponent grows by 0.000361--0.000371 across M2.  The G829 extension is nonempty for gamma up to about 0.444--0.476 depending on beta.
11. Compared with frozen G826.  On its clean prime-D component `Gamma x=vD=q~Q`.  This is outside G789.  G829 would imply `H<=x^delta_K L^-B<=Q^delta_K L^-B`, contradicting `H>Q^(1/7)` by fixed exponent `1/7-delta_K=0.142424...`.  Hence the G826 prime component is asymptotically disjoint from both G789 and G829 and may be counted separately.
12. Examined newly frozen G824.  It is a parallel pre-h joint reciprocal theorem.  G875 does not multiply G824's BC power by G829's post-h active power because no theorem proves these are independent cancellations on one physical packet; doing so risks coherence/sign reuse.  G824 is therefore not a dependency of the new global G829 theorem.
13. Built `CHECKER.py`.  It verifies endpoint exponents, source threshold versus J, clean cutoff enlargement, Gamma reach, passive fixed-power gain, deletion-set partition on a dense exponent grid, and G826 disjointness.  Successful output preserved in `CHECKER.out`.
14. Wrote self-contained `RESULT.md` and this `TRACE.md` only under `outputs/G875`.

## Mathematical status

- G829 global descendant restoration: PROVED from frozen G829 + exact G789 state ledger.
- Full source-legal G829 deleted union: arbitrary-fixed-log negligible.
- G789/G829 overlap removal: exact set partition.
- Strengthened source-legal passive collar `tcwy<<HL^B x^-delta_K`: PROVED.
- G826 prime-D overlap with G789/G829: NONE asymptotically; proved by fixed-power contradiction.
- G824×G829 multiplicative saving: not proved and not used.
- Full active/composite Route390 collar: OPEN.
- M2: OPEN.
- Goldbach: OPEN.

## Sign and one-count rules

- Exact G789 parameterization is retained; no state family is recreated.
- G789 has first deletion priority; G829 is applied only to the set difference, so an active state is not bounded twice.
- G829 has already spent the active/coherent phase in its positive theorem; G875 never reuses `mu(x)` or root-number ancestry afterward.
- G826 prime-D component is genuinely disjoint, not merely priority-separated.
- G824's pre-h and G829's post-h gains are not multiplied.
- Fixed adversarial N throughout; no target averaging.

Final freeze/hash/scope/secret-scan and durable completion are appended after verification.

## Final verification and freeze

- Re-ran CHECKER.py under UTF-8: PASS.
- Dependency SHA-256 checks for frozen G789/G826/G829/G824: PASS.
- Scope validation: only outputs/G875/** written by this child; expected inventory only.
- Secret scan: PASS.
- Placeholder/TODO scan: PASS.
- Final RESULT SHA-256: 3e053cca908fe3ecd3f822ce504b68bb1ce8a3633c98a25b5883584299b962af.
- RESULT.md frozen read-only; RESULT.sha256 written.

## Durable completion

LWS completion returned:

```text
child_task_id: goldbach-g875-260901
durable_task_status: completed
legacy_task_state: COMPLETED
completion_ref: sha256:3e053cca908fe3ecd3f822ce504b68bb1ce8a3633c98a25b5883584299b962af
```
