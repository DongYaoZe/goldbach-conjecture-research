# G855 TRACE — end-to-end repaired Bado `(1+1.768)` proof gate

Date: 2026-09-01
Durable session: `goldbach-g855-260901`
Logical session: `s_415201d4e235eb153705e42f`
Task SHA-256: `e816a1ca5c42ce08ea00db57878d87dd53cc4c301179be2c38c30ea54409fdc2`

## Objective

Execute `tasks/G855.md`: using only repaired modules that have actually passed their audits, assemble the fixed-adversarial-`N` Bado implication at `a=221/125`, recompute source substitutions, supports, signs, normalization, exact rational numerical gap and error hierarchy, and return exactly one of VERIFIED/REPAIR/FAIL.

## Dependency chronology

The dependency gate was closed before the end-to-end derivation was written.

Frozen/hash-valid Bado-axis inputs available at that gate:

- G796 SHA `33b96003b023326fba3c3c0e47064c0f1fa5bd44cb62923cc0ca9605e77d6200`.
- G797 SHA `b2bd37cf77b1855996f64328327e76a855b60fe47346530608209ee567b5b250`.
- G798 SHA `e4cba68cab215c864cf55637cce992abc1ff921121762d80f58bf4ed299442fd`.
- G799 SHA `008309f922ac73f2e2647e9f5f3be5e824c7e72f182e231238e28ec71a458b03`.
- G800 SHA `3b6bccab19a9b760ac8be755f33f4c6b63b65a90f7cbef859dd0751da2d81ac5`.
- G801 SHA `38352019420c6c5837286a8692ed228de181c33de5bbaf64e1865f80e622b289`.
- G802 SHA `e6535774dd57ab973894e5416cbdd3306cd30704e1e1c1e45c8aafb47220d7c1`.
- G803 SHA `1888019c85b1d582687239af7a9aaf6effe1367ab404ffbdcf9739a5d76511f8`.
- G804 SHA `59bfff1075c1686ff2ffa1ea9428495abe86aa7fe8f1d47cdd7428d43e90b446`.
- G805 SHA `9b34fd26b5974cebfa2844b4dd8e41f0f75e23bddd23b3224680c4ccccad2355`.
- G806 SHA `0d6ed2dfd8fe9c4889eb60778fdb1ea609b0f417217f789bbe5a2a9da00d23cf`.
- G808 SHA `50badacfbd3087acf7d1dfa2c612b591abfee07ca4ad923e6d5c920f2236e5a1`.
- G809 SHA `a37edfbcaaa8c73b6dece1c38d9db98e714a126bafef46a3943c9c241d271b98`.

Critical negative gate result:

- G850: no `RESULT.md` at gate.
- G851: no `RESULT.md` at gate.
- G852: no `RESULT.md` at gate.
- G853: no `RESULT.md` at gate.
- G854: no `RESULT.md` at gate.

These five tasks are precisely the intended proof-construction/repair closures. They were not read provisionally and were not used positively.

Task-required chronology for unrelated siblings:

- G824 was unfinished at dispatch but had later become frozen/hash-valid by the G855 gate, SHA `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`; it is an H4/M2 task and was not used.
- G830 remained non-sidecar-valid and non-read-only at the G855 gate; it was not used. It is also an H4 task.

## Frozen findings imported only within their certified scopes

### G801 sign/one-count

Imported the exact repair ledger:

- canonical semiprime orientation `r<=q` gives one count;
- `Omega(1)=0` requires deleting at most `N-p=1`;
- terminal composite survivor under the sieve product omitting primes dividing `N` forces `r|N` or `q|N` and must be excised;
- Buchstab sign is `initial - positive layers`;
- moving-cutoff freeze has `-S(A_l,l)=-S(A_l,Y)+E`, `E>=0`;
- HB/Mobius signs are not reused after an absolute discrepancy norm.

### G802 normalization

Imported only the certified normalization facts:

- Bado bad semiprimes and Li `D_{1,2}` are unweighted physical counts on the same one-count scale;
- same `C(N)` convention;
- no ordered/unordered factor 2;
- baseline `K0(a)=4(2-a-log(a-1))`;
- generic Appendix-A prime-power removal remains a repair obligation.

### G803 exact arithmetic

Recomputed all rational certificates in task-owned `check_g855.py`, including:

- `a=221/125`, `tau=96/221`;
- bad-range margin `96/221-21/50=159/11050`;
- correction-region margins;
- exact logarithm certificates via rational exponential-series inequalities;
- `E1=4/615`, `E2=1152/150775`;
- `U=182658044/92726625`;
- final gap `1233/625-U=1365209/463633125>0`.

### G798/G799/G800/G808/G809 repair frontier

Retained the following as known defects/repair targets, not as silently closed lemmas:

1. small-`nu` Type-II factor `D1=x^(nu-2eps)<1` on `nu<2eps`;
2. two logarithmic factors from two HB expansions;
3. long divisor-bounded tail requires Lichtman divisor-function estimate before normalization;
4. coupled parent-prime range constraints require explicit separation;
5. moving-cutoff freeze must use a legal elementary/AP estimate and retain the positive error sign;
6. coprimality with target must come from physical sieve support, not from the false claim that an empty congruence annihilates the expected discrepancy term;
7. generic bounded-kernel prime-power lemma is false; actual AP discrepancy needs divisor/reciprocal-phi ledger;
8. terminal count exceptions must be physically cleaned.

No frozen audit found a fatal exponent contradiction; therefore FAIL was not justified.

## Primary sources re-read directly by G855

### Runbo Li

Preserved source:
`outputs/G806/sources/arxiv_v4/main.tex`
SHA-256 `15ba8738602051e6916d772e92b225755fa8448f2eb7974e11d38fe5d6c328b1`.

Directly re-read the introduction/theorem lines:

- fixed sufficiently large even `N`;
- `P_r` = integer with at most `r` prime factors counted with multiplicity;
- `D_{1,2}(N)=#{p<=N: N-p=P_2}`;
- exact formula for `C(N)`;
- theorem `D_{1,2}(N)>=1.9728 C(N)N/log^2N`.

Official published PDF:
`outputs/G806/sources/li_2026_published.pdf`
SHA-256 `bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

Current web status was rechecked: the Romanian Academy issue and official PDF still list the 2026 publication; no correction/retraction surfaced in the targeted search. Used only as published literature.

### Jared Duker Lichtman

Preserved source:
`outputs/G806/sources/lichtman_2309.08522/src/primesAPGold2.tex`
SHA-256 `8567ad5b272d8e2fbad07db6bccacd6629905f3934d3a5ac03c39fb61abf270e`.

Directly re-read:

- the “Well-factorable estimate for convolutions” with the exact `Q1,Q2,Q3` inequalities, 1-bounded/SW/rough coefficient hypotheses, `(q_i,a)=1`, and uniform `sup_{0<|a|<x^(1+eps)}`;
- the “Divisor function in progressions” proposition with `Q<=(x/M)^(2/3-3eps)`, divisor-bounded small coefficient, uniform `sup_{a!=0}`, and optional one-log factor;
- the source's triply well-factorable definition and factor scales around the relevant propositions.

Current arXiv status was rechecked; the search still resolves to arXiv:2309.08522 and no later correction/withdrawal surfaced.

### Bado

Current status search again identified:
Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, ResearchGate preprint, Aug 2026, DOI `10.13140/RG.2.2.17384.64003`.

No revised/journal/correction/withdrawal version surfaced in the targeted current search. The preprint is not treated as established mathematics in G855.

## End-to-end derivation

1. Define cleaned `D^*_{1,2}` removing the `N-p=1` endpoint; `D^*>=D-1`.
2. Define physical bad count with canonical `r<=q`; every bad semiprime maps injectively to one `p` in `D^*`.
3. Therefore `B_a<D^*` implies a good `(1+a)` representation.
4. Li gives the lower coefficient `1233/625` on exactly the common `C(N)N/log^2N` scale.
5. The independently reconstructed baseline is `K0(a)=4(2-a-log(a-1))`.
6. At `a=221/125`, G803's exact rational correction rectangles imply the conditional bad coefficient `K(a)<U=182658044/92726625`.
7. Exact difference is `g=1365209/463633125>0`.
8. If the missing repaired analytic theorem gives `B_a<=(U+o(1)) main`, then `D^*-B_a>=(g+o(1))main-O(1)>0` for sufficiently large fixed even `N`.
9. Hence the scalar implication is closed conditionally.
10. Because the repaired analytic theorem itself was not an audited/frozen dependency, the overall verdict is REPAIR.

## Error hierarchy checked

The final repaired theorem must simultaneously control:

- arbitrary-log source discrepancy errors after polylog/dyadic restoration;
- moving-cutoff freeze with correct positive sign;
- divisor tails;
- proper prime powers using actual AP discrepancy structure;
- small-product deletion;
- terminal `r|N`/`q|N` survivors;
- diagonal `O(delta)` band with order `N->infinity`, then `delta->0`;
- `N-p=1` as `O(1)`.

Because the exact coefficient gap is fixed positive and `C(N)` is uniformly bounded below by its positive base Euler product, every genuinely `o(C(N)N/log^2N)` term and every `O(1)` endpoint can be absorbed for sufficiently large `N`. This verifies the asymptotic budget **conditional on proving the individual repairs**.

## Final classification

- fixed-N source quantifiers: VERIFIED;
- normalization: VERIFIED;
- sign direction: VERIFIED after explicit local sign repair;
- support arithmetic: VERIFIED;
- exact numerical gap: VERIFIED;
- fully repaired Proposition 4.5: NOT AVAILABLE / REPAIR;
- hostile duplicate of repaired Proposition 4.5: NOT AVAILABLE / REPAIR;
- whole Bado `(1+1.768)` gate: **REPAIR**;
- binary Goldbach: OPEN.

No Lean/lake command was run. No push was performed. All task-owned writes are under `outputs/G855`.

## Final audit / freeze

- `python outputs/G855/check_g855.py`: PASS.
- `git diff --check -- outputs/G855`: PASS.
- scoped secret scan of `outputs/G855`: 0 findings.
- task-owned files before sidecar: `check_g855.py`, `RESULT.md`, `TRACE.md`; final sidecar added as `RESULT.sha256`.
- final `RESULT.md` SHA-256: `57156d42c5f68d70481eac6ead89021f2fedba90b2f261d4d090981b1d57be9a`.
- `RESULT.sha256` matches exactly.
- `RESULT.md` read-only attribute verified.
