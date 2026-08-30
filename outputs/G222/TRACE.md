# G222 TRACE

Date: 2026-08-30  
Durable child: `goldbach-g222-260830`  
Logical session: `s_cd65e8325847f606e7ff7f1e`  
Run: `r_e8adbc87906d73cb265d411a`

## 0. Scope / invariants

Task: hostile primary-source audit of Runbo Li 2026 v6 against symmetric Route097, with exact exponent elimination, `Z4` mapping, fixed-residue audit, and v6 correction audit.

Hard constraints followed:

- child bound to a NEW Goal-mode durable logical session;
- only writes under `outputs/G222/`;
- no reset/rebase/clean of the shared dirty workspace;
- no Lean or `lake`;
- no push;
- final `RESULT.md` must be hashed and child marked complete.

The repository had many pre-existing modified/untracked files belonging to other research children. They were treated as shared state and left untouched.

---

## 1. Durable session setup

Started new Local Shell logical session:

- session id: `s_cd65e8325847f606e7ff7f1e`
- run id: `r_e8adbc87906d73cb265d411a`
- Goal mode plan id: `68b5551e7d7145e1bfa2f31dafd6ec4d`

Bound durable child from the LWS repo with exactly the requested command pattern:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g222-260830 --session-id s_cd65e8325847f606e7ff7f1e
```

Result:

`goldbach-g222-260830 session=s_cd65e8325847f606e7ff7f1e`

---

## 2. Protocol / task / project inputs read

Read:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G222.md`
- `synthesis/PARENT_ROUTE_094_certified_symmetric_coordinate_phase_diagram.md`
- `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`
- `synthesis/PARENT_ROUTE_100_low_boundary_union_physical_parity_candidate.md`
- `synthesis/PARENT_ROUTE_101_negative_parity_mass_no_go.md`
- `outputs/G183/RESULT.md`
- `outputs/G191/RESULT.md`
- `outputs/G196/RESULT.md`
- `outputs/G197/RESULT.md`

Key comparison target recovered independently from Route097/G196:

```text
symmetric Maynard small-divisor window:
    2t - 1 < beta < (4 - 7t)/5
width = (9 - 17t)/5
endpoint t < 9/17
```

G197 confirms the complement is not sparse. G191 supplies a separate warning not to promote a theorem with fixed residue to the growing Goldbach target.

---

## 3. Required Li v6 primary source verification

Required archive:

`literature/runbo_li_2602.20917v6.tar`

Ran SHA-256 check. Result:

`B0FC912E5FA29B6D14A6D17DE487E67C703A9CAD87888AB39E9464A3D97AE392`

This exactly matches the G222 task packet.

Archive members:

- `00README.json`
- `bib.bib`
- `main.tex`

Extracted `main.tex` SHA-256:

`b4199a6ad96db87e18dc8a055a14132dc99da6532fcb2074723f0f06b3e51fd4`

### Primary-source passages isolated

`main.tex` line 141:

```text
From here, we suppose that a in Z \ {0} is fixed.
```

Theorem `t11`, source lines 206--215:

```text
Q_1^2 Q_2 < x^(1-epsilon)
Q_1^7 Q_2^12 < x^(4-epsilon)
...
for any fixed a in Z \ {0}
...
weighted prime progression discrepancy << x/(log x)^A.
```

Li's quoted Maynard prime theorem also has the third condition

```text
Q_1^19 Q_2^20 < x^(10-epsilon).
```

The `Z4` theorem starts at source line 4229. Its region is:

```text
5/11 < theta1 <= 8/17,
(10-19 theta1)/20 <= theta2 <= (4-7 theta1)/12 - epsilon,
```

or

```text
8/17 < theta1 < 10/21,
(10-19 theta1)/20 <= theta2 <= 1 - 2 theta1 - 2 epsilon.
```

The proof immediately records `theta=theta1+theta2 <= 9/17-epsilon` and uses the same two-factor large-modulus geometry.

---

## 4. Exact t11 exponent elimination

Set the symmetric Goldbach modulus exponent to `t`, and write the favorable factor orientation

```text
theta1 = t - beta
 theta2 = beta
```

where `beta` is the small complementary divisor exponent.

Li inequality 1:

```text
2 theta1 + theta2 < 1 - epsilon
2(t-beta)+beta < 1-epsilon
beta > 2t-1+epsilon.
```

Li inequality 2:

```text
7 theta1 + 12 theta2 < 4 - epsilon
7(t-beta)+12 beta < 4-epsilon
beta < (4-7t)/5 - epsilon/5.
```

Therefore epsilon-free support is exactly

```text
2t-1 < beta < (4-7t)/5.
```

This is word-for-word the exponent window already derived in G196 from Route097 Maynard Type-II.

Nonempty iff

```text
2t-1 < (4-7t)/5
17t < 9
 t < 9/17.
```

Checked the opposite factor labeling too. If `theta1=beta`, `theta2=t-beta`, Li gives

```text
beta < 1-t
beta > (12t-4)/5.
```

If the complementary exponent is renamed `beta'=t-beta`, these are again

```text
2t-1 < beta' < (4-7t)/5.
```

Conclusion: no hidden second unordered factorization cell.

---

## 5. Exact `Z4` map and comparison with Maynard's third condition

Substitute `theta1=t-beta`, `theta2=beta`.

### Z4 branch A

Source:

```text
5/11 < theta1 <= 8/17
(10-19 theta1)/20 <= theta2 <= (4-7 theta1)/12 - epsilon
```

Maps to:

```text
t - 8/17 <= beta < t - 5/11
beta >= 10 - 19t
beta <= (4-7t)/5 - (12/5)epsilon.
```

### Z4 branch B

Source:

```text
8/17 < theta1 < 10/21
(10-19 theta1)/20 <= theta2 <= 1 - 2 theta1 - 2epsilon
```

Maps to:

```text
t - 10/21 < beta < t - 8/17
beta >= 10 - 19t
beta >= 2t - 1 + 2epsilon.
```

### Old Maynard prime-theorem third condition

```text
19 theta1 + 20 theta2 < 10
19(t-beta)+20beta < 10
beta < 10 - 19t.
```

Hence `Z4` begins exactly on the opposite side:

```text
Z4: beta >= 10-19t
old Maynard prime theorem: beta < 10-19t.
```

This is the conceptual explanation of Li's improvement: it repairs the prime-counting wedge excluded by Maynard's third condition, but does not widen the two-inequality Route097 factor window.

Exact transition calculations:

```text
10-19t = 2t-1       -> t = 11/21
10-19t = (4-7t)/5   -> t = 23/44
```

Thus the old prime theorem loses all cells after `11/21`, while Li reaches `9/17`; `Z4` starts as a wedge already at `23/44`.

### Rational witness

Used Route097 witness

```text
t = 21/40
beta = 1/16
theta1 = 37/80
theta2 = 1/16.
```

Checks:

```text
2 theta1 + theta2 = 79/80 < 1
7 theta1 + 12 theta2 = 319/80 < 4
Route097 beta window = (1/20, 13/200)
old third lhs = 19 theta1 + 20 theta2 = 803/80 > 10
Z4 lower beta boundary = 10-19t = 1/40 < 1/16.
```

So this point is genuinely new for Li versus Maynard's old *prime theorem*, yet already old for Route097.

### Numerical sanity check

A pure-Python grid checked 29,994 epsilon-free `Z4` sample points. Every point lay inside

```text
2t-1 <= beta <= (4-7t)/5
```

and the sampled `t` projection was approximately

```text
[0.522727489..., 0.529411255...]
```

matching exact endpoints `[23/44,9/17)`.

One earlier check attempted to import NumPy and failed because NumPy is absent in the Local Shell Python environment. The rational calculations had already completed before that import. The grid was rerun immediately using only the Python standard library and succeeded. No conclusion depends on the failed optional import.

---

## 6. Fixed-residue proof-chain audit

The task explicitly required checking whether the source could conceivably be uniform enough to allow `a=N_G`, without assuming it.

Evidence:

1. Global source convention at line 141 fixes `a`.
2. Theorem `t11` repeats “for any fixed a”.
3. The `Z4` proof invokes `l212`, `l211`, `l216`, `l35`, `l38`.
4. `l211` is proved from `l23`--`l27`.
5. `l23` is Fouvry; `l24` is Wright. At source line 383 Li explicitly says the relevant deductions hold “when a is a fixed nonzero integer” and Wright corollaries are deduced “for a fixed nonzero integer a”.
6. `l35` is Maynard Proposition 8.2 and `l38` is Lichtman Proposition 12.2, both embedded in Li's globally fixed-residue setup.
7. `l216` reuses Maynard's Heath--Brown identity / Type-II machinery and Li's earlier inputs.

Important nuance recorded in RESULT: individual imported estimates might in fact admit stronger residue uniformity, but Li does not track the constants or a uniform `x_0` through the complete proof. Therefore published t11 cannot be invoked with the asymptotic-variable residue `a=N_G`.

Goldbach map:

```text
cd == N_G (mod a_G)
```

so a Li prime-progression application needs

```text
a_Li = N_G ~ x,
```

not a fixed integer.

Classification: **not certified**, not “proved impossible.”

---

## 7. v6 correction audit

Current arXiv metadata checked independently:

- submitted v1: 2026-02-24
- current: v6, 2026-05-27
- comment: `87 pages. Corrected an error in Section 2.5.2`

Downloaded preceding v5 source specifically for a direct diff:

`outputs/G222/sources/runbo_li_v5.tar`

SHA-256:

`9B186919A7151FDD5B00E40F9E513FA1490CA4E29182D262AF3FB3339C659A12`

v5 `main.tex` SHA-256:

`c8d8d4f288995e683979feef8468611037a3e761ccc74b5c97b5d9ea07a8bae2`

Direct v5-v6 unified diff: 14 hunks.

Substantive Section 2.5.2 changes include:

- introduce `y=x/(log x)^4` and short intervals `A,B`;
- repair localizations from schematic `d^2~x` to `d^2 in B`;
- rescale corresponding errors from `x/...` to `y/...`;
- explicitly place some claims in an “almost all q” form;
- correct the lower-bound target/bookkeeping around `C_0^*`.

Critical invariants checked:

- theorem `t11` text identical v5/v6;
- no diff hunk alters the `Z4` statement/proof opening;
- fixed-residue language remains intact.

Therefore G222 uses corrected v6 and does not inherit the known v5 Section 2.5.2 error.

---

## 8. Theorem-class mismatch

Li `t11` controls a weighted prime-counting AP discrepancy. Route097 controls a centered bilinear product AP discrepancy with the `mu(c) log d` coefficient.

The nearby exact identity is

```text
sum_{cd=n} mu(c) log d = Lambda(n).
```

But a dyadic/high-high restriction on `c`, or the strict `c>R` packet in Route100, is only a truncated divisor convolution. It cannot be silently replaced by `Lambda(n)` or a prime indicator.

Thus even after a hypothetical uniform-residue repair, Li would be an alternative tool only after a legal complete-side recombination plus low-boundary/principal-term bookkeeping. It does not directly dominate the Route097 bilinear object.

---

## 9. Final research classification reached

```text
Li t11 vs Maynard old prime theorem:
    STRICT EXTENSION (third-inequality wedge removed)

Li t11 divisor support vs Route097 Maynard Zhang Type-II:
    EXACT EQUALITY at relative-open exponent level

Z4 vs Route097:
    SUBSET / repair wedge inside the same factor window

headline 9/17 vs Route097:
    SAME ENDPOINT

fixed residue a vs Goldbach target N_G:
    THEOREM GAP; no uniform growing-residue statement certified

new usable Goldbach cell:
    NONE
```

This leaves G196/G197 complement obstruction unchanged.

---

## 10. Writes performed

Only under child-owned directory:

- `outputs/G222/sources/runbo_li_v5.tar`
- `outputs/G222/RESULT.md`
- `outputs/G222/TRACE.md`

No other file was written or modified by G222.

No Lean/lake command was used. No push was performed.

---

## 11. Final RESULT hash

Final SHA-256 of `outputs/G222/RESULT.md` before durable completion:

`D3DE6698C95F52565ED161008FFAEAA9813085C7E71F65009A53509210DF264C`

This hash is used in the LWS child completion reference.

---

## 12. LWS completion-state reconciliation

The first `child-complete` attempt was correctly blocked because spawn `spawn_d74a2b1f03014a9b` remained `WINDOW_BOUND`. A read-only `child-spawn-reconcile` positively observed the exact expected-project conversation and adopted worker `worker_6dae6b2ff985`, but then hit an LWS validator mismatch: helper `_complete_from_bound_conversation` attempted `WINDOW_BOUND -> COMPLETED` while the registry permits `WINDOW_BOUND -> PROMPT_SUBMITTED -> COMPLETED`.

No browser send/replay was performed. Using the already-adopted exact conversation as positive evidence, I normalized only this G222 registry record through the permitted intermediate `PROMPT_SUBMITTED` edge, annotated the shim in spawn metadata, then reran the standard read-only `child-spawn-reconcile`. It completed successfully and recorded the existing G222 conversation/worker. No LWS source file was edited.
