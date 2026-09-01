# G859 TRACE

Date: 2026-09-01  
Durable child: `goldbach-g859-260901`  
Logical session: `s_83e28ffecd04d778155c7996`

## Scope

Task: strict-blind duplicate of the repaired `beta=4/7` endpoint. Writes restricted to `outputs/G859/`. No Lean/lake. No push.

## Chronology

1. Read `00_RESEARCH_PROTOCOL.md`, `tasks/G859.md`, and task prompt; established strict blind against G817.
2. Independently inspected Irving cached primary TeX (`23b836...4c8e`), especially fixed-numerator Type II, Type I, and Vaughan reduction.
3. Independently inspected Fouvry–Shparlinski cached primary text (`ee5185...f9bf6`), especially Lemma 2.1 and the explicit Vaughan `W1`–`W4` formulas. Confirmed the source permits unequal `U,V` (their average theorem itself uses unequal cutoffs).
4. Rechecked endpoint geometry `P=N^(4/7)`, `R=N^(1/7)`, `G=N^(5/14)` and `P^(3/2)R=N`; rechecked Route291 residual `L^-7` and Route301 linear restoration `+3`.
5. Before reading G817, wrote `PROVISIONAL.md`, SHA-256 `1cbc150eb97d760615328d82b7a4cc2771f0ecf6e289e1e27290c67492d35aec`. Provisional result: fail-to-certify under a deliberately conservative full-log surcharge on the hard weighted Type-II modulus family; identified actual Vaughan coefficient structure as the only plausible repair.
6. After provisional freeze, read frozen/hash-valid G817 (`ef6da458...13883a`) for comparison only. Its key correction agreed with the source replay: hard `Lambda(n)` costs `+1/2`, not `+1`, in Type II because it enters the modulus Cauchy factor through `sum (log p)^2`.
7. Independently closed the worst `W4` edge from the source proof: divisor second moments plus one completion logarithm give amplitude `L^(7/2+o(1))`; the short `Lambda(s)` orientation retains the physical `1/log G`, giving a genuine `-1` fixed exponent.
8. Reopened the source Vaughan identity with unequal `U=L^u`, `V=L^v`. Derived four binding exponents:
   - W2 Type I: `u-4`;
   - W3 Type I: `v-3`;
   - W4 short-Lambda Type II: `-1-u/4`;
   - W4 short-beta Type II: `<= -2-v/4`.
9. Optimized exactly: `u=12/5`, `v=4/5`, global exponent `-8/5`; therefore the prescribed `J=7`, `beta=4/7` endpoint is conditionally `N L^(-8/5+o(1)) + N^(1-c) = o(N/L)` under an independently legal Irving interface.
10. Wrote final `RESULT.md`, updated `checker.py`, ran ledger diagnostics, scope checks, secret scan, hashes, and read-only freeze.

## Evidence boundaries

- G817 was not read until after `PROVISIONAL.md` existed and was hashed.
- G824/G830 were not used positively.
- G815/G816 are interface-side evidence only; G859's assigned endpoint theorem is explicitly conditional on a legal Irving interface and does not promote that interface by itself.
- No target averaging is used.
- No Möbius/kappa/root-number sign is recreated after positivity/absolute-value steps.

## Final mathematical status

Conditional prescribed-window endpoint component: **PASS**, exponent `-8/5+o(1)`.  
Whole U1 equality: **OPEN**.  
Binary Goldbach: **OPEN**.
