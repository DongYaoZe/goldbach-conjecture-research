# G869 TRACE

Task: extract one negative logarithm from the Parseval M2 architecture  
Date: 2026-09-01  
Durable child: `goldbach-g869-260901`  
Logical session: `s_cf70567fc6fb01b677bec27e`

## Chronology

1. Read `tasks/G869.md` and `00_RESEARCH_PROTOCOL.md`. Confirmed fixed adversarial even target, no target-average substitute, sign chronology, no Lean/lake, no push, and unique write scope `outputs/G869`.

2. Started a fresh Local Shell MCP durable logical session and Goal plan. Bound durable child `goldbach-g869-260901` to logical session `s_cf70567fc6fb01b677bec27e` using LWS.

3. Per the task's explicit dependency warning, checked G824 and G830 before reading them positively. At this gate G824 had become read-only and hash-valid (`728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`), so it was promoted to frozen evidence. G830's `RESULT.md` was still writable and had no `RESULT.sha256`; it remained provisional and was not used positively. I did not promote the separate blind-freeze artifact to a final G830 result.

4. Read frozen G825 in full. The certified core is the one-sided `p2` Cauchy followed by complete additive Parseval for the frequency map `(h,p1)->h inv(p1) mod d`, injective when `d>C_*HP`. The exact shell coefficient is `1/phi(r/d)`. G825 recovers the full material `H` power but records only `Q^2 L^{O(1)}` globally.

5. Read frozen G418's exact logarithmic warning. On M2, two prime supports supply only one total `1/log P` after the semiprime `L2` square root, while the physical Route125 factor `(log b log f)/log(mf)` is `asymp log N` and consumes that logarithm. Since `log P=(beta/2)log N`, this is a constant-scale cancellation, not a hidden negative log.

6. Read frozen G794 for the exact physical restoration ledger and tensor/localizer scope. Confirmed that the tensor decomposition itself is only certified with a fixed `L^{O(1)}` budget and that the hard issue after G825 is logarithmic, not a remaining power of `H`.

7. Read frozen G827. It independently rules out the standard coefficient-blind attempts to amplify the old pointwise architecture using complete `h` orthogonality, the additive large sieve, standard reciprocal-energy moments, or interpolation. I use it only as frozen no-go evidence; no new external theorem is imported positively.

8. Read frozen G828. Its exact Ramanujan baseline subtraction and centered Parseval/character-moment identities show that semiprime reduced-residue centering is legal, but the centered fixed-modulus variance remains a theorem target. This prevents treating centering itself as the missing logarithm.

9. Read frozen G844's exact centered-Kloosterman operator identity. It confirms a general warning relevant here: deleting one principal direction does not create a generic spectral gap on the remaining centered subspace. No Blomer--Pascadi theorem is imported positively into G869.

10. Re-hash-validated the frozen project inputs actually used: G418, G794, G824, G825, G827, G828 and G844. Every recomputed SHA-256 matched its stored `RESULT.sha256`, and every RESULT was read-only.

11. Revisited G825's shell restoration without the crude substitution `sqrt(d)<=sqrt(r)`. Put `v=r/d`. Since `r~Q/s`, one has `d~Q/(sv)`. The prime-normalized G825 shell becomes
    `P sqrt(Hd)/log P = P^2/(log P sqrt(sv))`.
    Multiplying by the exact G790 coefficient `1/phi(v)` gives the new factor `1/(phi(v)sqrt(v))`.

12. Proved the complementary-divisor tail lemma
    `sum_{v>=V} 1/(phi(v)sqrt(v)) << V^(-1/2)(log log(3V))^{O(1)}`
    from the elementary bound `v/phi(v)<<log log(3v)`. Therefore after the outer `r,s,H^{-1}` restoration, the large-divisor tail `v>=V` is `<<Q^2 V^{-1/2}L^{O(1)}` after the physical macroscopic log lift. Choosing `V=L^A` with large fixed `A` gives arbitrary logarithmic saving.

13. Combined this with G825's already-proved fixed-power deletion of `d<=C_*HP`. The entire unresolved G825 divisor family is therefore reduced to the near-top collar
    `d>C_*HP` and `v=r/d<=L^A`, equivalently `d=r/L^{O(1)}`.

14. Audited prime density on that collar. Each prime `L2` norm contributes `sqrt(P/log P)`; the two together contribute exactly `P/log P`, hence one negative logarithm. Frozen G418's physical Route125 factor `asymp log N` consumes it because `log P~log N`. This leaves critical scale before any further fixed tensor costs.

15. Tested reduced-frequency/input centering. On the near-top collar the occupied G825 frequency vector has at most `K<=HP` residues inside a group of size `phi(d)~Q/L^{O(1)}`. Thus
    `K/phi(d) << Q^(3 beta-2)L^{O(1)} <= Q^(-1/4+o(1))`.
    Orthogonal projection away from the uniform mean removes at most this fraction of the coefficient `L2` energy. The centered energy remains `(1-Q^{-1/4+o(1)})` of the original. The same calculation shows that deleting the additive zero Parseval mode cannot yield a logarithm.

16. Distinguished this from G828's semiprime reduced-residue centering. There the baseline is exactly removable and power-small, but the centered variance `V_d` remains open. Therefore centering simplifies the target but supplies no free multiplicative saving.

17. Wrote the precise sampled second-moment successor theorem. With
    `T_d(a)=sum_{h,p1} a_h b1(p1)e_d(a h inv(p1))`,
    `E_d=sum|a_hb1(p1)|^2`, and
    `M_d(C)=sum_{p2 prime}|T_d(C inv(p2))|^2`,
    G825 uses `M_d(C)<=dE_d`. On the top shell this produces the pre-lift `P^2/L`. Any improvement `M_d(C)<<dE_d L^{-2delta}` produces `P^2/L^(1+delta)` after the one `p2` Cauchy and hence leaves `P^2L^{-delta}` after restoring the physical `L` factor. If the remaining fixed restoration cost is `L^{C_rest}`, replace `delta` in the sampled-moment theorem by `C_rest+delta`.

18. Audited the remaining physical sign. G825's fixed-`r` Parseval proof never uses outer `mu(r)`, so that sign remains legally available until the final conductor triangle. But the coefficient depends arithmetically on the moving modulus; no scalar Mertens estimate applies. Exploiting `mu(r)` therefore requires a genuinely signed cross-level theorem before positivity, consistent with G828's alternative relative-trace target. No such theorem is frozen.

19. Wrote `checker.py` and ran it. It verifies the exponent range `3beta-2 in [-2/7,-1/4]`, the constant-scale `log N/log P` relation, and numerical dyadic decay of `1/(phi(v)sqrt(v))`. Recorded `checker_output.txt`. Finite calculations are diagnostic only.

20. Final mathematical verdict: G869 obtains a new arbitrary-log deletion for all complementary-divisor shells outside a polylog near-top collar, and proves that rank-one/reduced-frequency centering cannot supply the missing log there. The literal top collar remains exactly critical because the one prime-density logarithm is spent by the physical Route125 log lift. Closure now requires either an inverse-prime sampled-second-moment improvement beyond complete Parseval or a signed cross-level `mu(r)` theorem. M2 and binary Goldbach remain open.

## Evidence classification

- New exact/proved: retained `v=r/d` shell ledger; `1/(phi(v)sqrt(v))` tail; reduction to `d=r/L^{O(1)}`; rank-one mean-centering no-gain estimate; sampled-second-moment sufficient criterion.
- Frozen/hash-valid project evidence: G418, G794, G824, G825, G827, G828, G844.
- Provisional evidence explicitly excluded from positive use: G830.
- No new external theorem is used positively in G869; all promoted new statements are elementary algebra/inequalities built on frozen interfaces.
- Diagnostic computation only: `checker.py`, `checker_output.txt`.
- No target averaging; no sign reuse; no Lean/lake; no push.
- Goldbach remains OPEN.

## Final freeze and durable completion

21. Final RESULT SHA-256 was frozen as `408b5db7dee69b4ce8052cda5b201d367076011b3cae30938877b66db47de57b`; `RESULT.sha256` records the same digest and `RESULT.md` is read-only.

22. LWS durable completion succeeded for `goldbach-g869-260901` with completion reference `sha256:408b5db7dee69b4ce8052cda5b201d367076011b3cae30938877b66db47de57b`, returning `durable_task_status=completed` and `legacy_task_state=COMPLETED`.
