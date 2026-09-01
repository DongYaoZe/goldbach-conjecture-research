# G814 TRACE

Task: adversarial off-shell test of G776 shell-replacement lemma  
Date: 2026-09-01  
Durable child: `goldbach-g814-260901`  
Logical session: `s_a1b3f911a3c352afd25e519c`

## Chronology

1. Read `tasks/G814.md` and `00_RESEARCH_PROTOCOL.md`. Confirmed fixed adversarial even target, no target-average substitute, sign chronology, no Lean/lake, no push, and unique write scope `outputs/G814`.

2. Started a fresh Local Shell MCP logical session and Goal plan, then bound durable child `goldbach-g814-260901` to logical session `s_a1b3f911a3c352afd25e519c` through LWS.

3. Read frozen G776 RESULT/TRACE. Identified the exact vulnerable sentence in Lemma G776.A: equality of `W` and `W^sharp` on `Delta=0` certainly gives equality of the full incidence count, but G776 then calls `W^sharp` a legal theorem-facing extension and uses it before the G724 major/minor split.

4. Read frozen G724 RESULT. G724's theorem applies to a theorem-facing coefficient with a polylogarithmic projective norm, controls the minor arcs using a long-prime exponential sum, and reconstructs a conditioned singular-series/archimedean major term for separated smooth/local tensors.

5. Read frozen G671 and G706 RESULTs. G671 fixes the physical Stage-B main as the singular series times the archimedean volume obtained by integrating the actual joint physical weight along the affine solution line. It explicitly says reciprocity factors are kept in their legally reassembled form. G706 proves that this reassembled reciprocal pair factor on the physical nonzero-shift incidence is exactly `e(-Nk/(q1 q2))`.

6. Independently hash-validated G724, G776, G671 and G706. All recomputed SHA-256 values match their declared `RESULT.sha256` files exactly. Later in the audit G813 finished and froze; I then independently verified its RESULT hash `d2672bddf56e7ceb2eb3830899939c18080182d1fc3a1bf1f917c044d73d77d8`, matching `RESULT.sha256`, and verified its Windows read-only attribute. No unfinished sibling output is used positively.

7. Abstracted the circle method. For the lattice restriction `R_Z` to `Delta=0`, any perturbation `V in ker R_Z` satisfies only the full-circle identity `int_0^1 F_V(alpha)dalpha=0`. After a major/minor split one has merely `C_M(V)+C_m(V)=0`; the individual pieces need not vanish.

8. Built an exact finite cyclic Fourier model with modulus `m=101` and two G724-shaped states. One state has `Delta=0`, the other `Delta=1`. Adding weight `C` only to the off-shell state leaves the exact incidence count unchanged, but moves the zero-frequency major block by `C/101` and the complementary minor block by `-C/101`.

9. Applied finite Parseval in the same model. The Fourier `L2` norm changes from `1` to `sqrt(1+C^2)`. Thus an arbitrarily large off-shell perturbation can drastically change the norms used in major/minor estimates even though exact solutions are unchanged. The perturbation is itself one delta tensor, so low projective rank does not imply split invariance.

10. Built a second exact model for the archimedean main. Two extensions can agree on sampled integer-shell points `t=0,1` while differing by `E_C(t)=Ct(1-t)`, whose continuous-shell integral is `C/6`. Therefore integer-shell equality alone does not determine a singular-integral main.

11. Recorded the strong sufficient comparison: if an extension difference vanishes on the whole real characteristic shell, e.g. `V=Delta*U`, then any singular-integral main obtained by restriction to that shell annihilates it. Literal factorization by `Delta` is not necessary; equality of the real-shell restriction is the operative property.

12. Formulated the exact G724 legality criterion. A theorem-facing extension must satisfy (i) exact lattice-shell agreement, (ii) G724 coefficient/projective-norm admissibility, (iii) equality up to target error of the G724 main functional with the pre-existing Route342/G671 physical main, and (iv) consistent use of that same extension for both major and minor analysis. Tensor truncation must preserve both exact count and main to the restoration budget.

13. Expressed the arbitrary-extension condition as the kernel criterion `ker R_Z cap A_N subset ker J_N`, where `J_N` is the G724 main functional. The continuous-shell model disproves this condition in general. Hence G776's phrase “therefore a legal theorem-facing extension” is too broad if based only on integer-shell equality.

14. Audited exact delta-method variants. An exact delta detector introduces no new exact solutions, but any truncated/partitioned detector can give nonzero intermediate weight to `Delta != 0`; shell-null perturbations can therefore create spurious intermediate major terms canceled only by complementary pieces. This is the delta analogue of the circle split.

15. Returned to the specific G776 phase collapse rather than stopping at the generic counterexample. Replacing only the reciprocal pair by `e(-Nk/(q1q2))`, while keeping all other physical factors unchanged, matches the same legally reassembled reciprocal factor that frozen G671/G706 place on the physical affine line. Thus the **phase-only replacement** satisfies the new real-shell/main-compatibility guardrail.

16. Checked the bounded-`k` Taylor approximation of that phase. It is uniform on the whole normalized box with arbitrarily prescribed tail, hence also uniform on the real shell. Its truncation can therefore preserve both the exact shell count and the physical shell main to the required restoration error.

17. During this work sibling G813 became frozen/hash-valid. Read it only after freeze. G813 independently rejects G776's full Stage-B closure for a different reason: the complete moving hard-`n` one-count/support/target-conditioned family `w_n` has not been proved to admit the claimed source-legal polylogarithmic projective decomposition. This means G814 must distinguish “off-shell phase replacement is repairable” from “complete G776 theorem-facing `W^sharp` exists”; the latter remains open.

18. Final mathematical verdict: exact shell replacement alone does not preserve major/minor pieces, Fourier norms or theorem mains. Any future complete G724 extension must satisfy shell equality, theorem admissibility, physical-main compatibility and consistent major/minor use. The reciprocal-phase collapse itself passes this off-shell test after the wording repair, but G776's physical Stage-B closure is **not restored** because of G813's independent moving-`w_n` obstruction.

19. Wrote `outputs/G814/checker.py`, `checker_output.txt`, `RESULT.md`, and this `TRACE.md`. No files were written outside `outputs/G814` by the research child apart from LWS durable-session bookkeeping in the supervisor repository.

20. Final validation before durable completion: reran `checker.py` (`checks=PASS`); exact owned-file inventory before hashing was `checker.py`, `checker_output.txt`, `RESULT.md`, `TRACE.md`; scoped Git status showed only `?? outputs/G814/`; UTF-8 replacement-character scan returned none; Local Shell secret scan over `outputs/G814` returned no findings.

21. Froze `RESULT.md` read-only and wrote `RESULT.sha256`. Final frozen RESULT SHA-256 is `7c1e8419c993d7dc83414b101f52ce86a6390102e08ed99116bbcec33c467e11`; post-freeze recomputation matched exactly and the Windows read-only attribute was verified `True`.

22. LWS durable completion succeeded for `goldbach-g814-260901` with completion ref `sha256:7c1e8419c993d7dc83414b101f52ce86a6390102e08ed99116bbcec33c467e11`, durable status `completed`, legacy state `COMPLETED`, generation `0`, protocol revision `1`.

## Diagnostic output

`checker.py` currently returns:

```text
finite_circle_model=PASS
  m=101
  C=10000.0
  exact_count_both=1.0000000000003062
  major_shift=99.00990099009901
  minor_shift=-99.0099009900987
  fourier_l2_before=1.0
  fourier_l2_after=10000.000049999984
continuous_main_model=PASS
  C=60.0
  integer_shell_endpoint_shift=[0.0, 0.0]
  real_shell_integral_shift=10.0
strong_shell_compatibility_model=PASS
  max_real_shell_difference=0.0
  criterion=difference vanishes on whole real shell
checks=PASS
```

The finite-circle full count is exactly `1`; the printed `3e-13` discrepancy is floating-point root-of-unity roundoff. The promoted result is the exact algebraic identity, not the numerical approximation.

## Evidence classification

- Exact/proved: full-circle shell invariance; major/minor non-invariance identity; kernel criterion; extension-legality criterion; real-shell sufficient condition; delta-method analogue.
- Exact finite model: off-shell perturbation changes major/minor pieces and Fourier norms arbitrarily while preserving exact solutions.
- Frozen/hash-valid project evidence: G724, G776, G671, G706, and later-frozen G813.
- Diagnostic computation only: `checker.py`, `checker_output.txt`.
- No new external theorem used positively; no web theorem import needed.
- No target averaging; no sign reuse; no Lean/lake; no push.
- Goldbach remains OPEN.
