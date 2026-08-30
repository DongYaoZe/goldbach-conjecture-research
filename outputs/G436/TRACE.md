# G436 TRACE

## Durable execution

- Child: `goldbach-g436-260830`
- Local Shell logical session: `s_b60409f165ed24f6a7695893`
- Active run: `r_68dfc687222bee654ecf8e66`
- Goal plan: `6951e20df2944d1dad3548a1562a68d5`
- Binding command succeeded:
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g436-260830 --session-id s_b60409f165ed24f6a7695893`
- No browser spawn/replay was needed for this child.
- No Lean/lake command was run.
- No push was performed.

## Intake order and hashes

Protocol and task were read before substantive mathematical work.

- `00_RESEARCH_PROTOCOL.md`
  SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G436.md`
  SHA-256 `8ef8fb8a31d054f01531752d5a8006fb131d406e7be94eb607e5279aefbf4d0f`

G436 is not declared an independent duplicate, so there is no task-specific sibling RESULT/TRACE blackout. The mathematical argument was nevertheless reconstructed from parent synthesis and primary literature rather than imported from a sibling result.

## Project sources read independently

- `synthesis/PARENT_ROUTE_175_hostile_certified_later_U1_FS27.md`
  SHA-256 `e4ed9acf6b2355444889157f7f4c0232aa3b16080db046014926afd7b5c58303`
- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`
  SHA-256 `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`
- `synthesis/PARENT_ROUTE_170_hostile_certified_FS27_one_medium.md`
  SHA-256 `678f3928104aead584c20162f20b03266d7326bbc07f9e03a55db5807428a269`
- `synthesis/PARENT_ROUTE_162_certified_selector_compressed_H5_survivor_anatomy.md`
  SHA-256 `f59e827ce58928b8c8f1cd55132967beeeed5d185db73386baaccd4cc1757a5d`
- `synthesis/PARENT_ROUTE_156_certified_direct_FS_nonprimitive_descent.md`
  SHA-256 `6063f27aadf8689e874076f247881931bfc2f5903516e69e480faec722eda0bb`
- `synthesis/PARENT_ROUTE_181_Irving_fixed_cofactor_Route119_closure_candidate.md`
  SHA-256 `0c093103710a779aef0103ae7142c72c846662a38c543629263a62fc9f652eb2`
  This was used only as project context/precedent. Its candidate claims were not used as proof input for G436.

## Primary/current literature audit

### Fouvry--Shparlinski 2011

É. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285--314.

Primary author PDF was checked. Relevant source interfaces:

- Theorem 3.3, printed pp.301--303:
  `sum_{q~Q} max_(a,q)=1 |S_q(a;x)| << (Q^(13/10)x^(3/5)+Q^(13/12)x^(5/6))Q^eps`, uniformly `1<=x<=Q^(3/2)`.
- The underlying Vaughan proof and the arbitrary-coefficient double-sum machinery were used as background comparison.

Substitution `Q=N^(1/2), x=P=N^beta` gives the old binding exponent
`13/24+5beta/6`, equal to 1 at beta=11/20 and to 37/36 at beta=7/12.

### Baker 2012

R. C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), 351--372.

The averaged theorem was checked in the primary PDF. Its useful range is tied to prime length at most/order the modulus; the G436 residual-free atom has `P/Q=N^(beta-1/2)` growing polynomially. No legal Baker extension over the required later-U1 range was found.

### Irving 2013 — decisive source

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2 (2013).

The primary PDF was read at theorem/proof level, not only by theorem label.

Relevant exact interfaces:

1. Theorem 1.1 (opening pages):
   `sum_{q~Q} max |S_q(a;x)| << (Q^(5/4)x^(5/8)+Q x^(9/10)+Q^(7/6)x^(13/18))Q^eps`
   for `Q^(2/3)<=x<=Q^(3/2)`.

2. Lemma 3.1 (Section 3): for arbitrary bounded coefficient sequences in the reciprocal-product bilinear form, for integer `k>=1`,
   `sum_{q~Q} max |W| << Q[Q^(1/(2k)) L^((2k-1)/(2k)) M^(1/2) + L^((2k-1)/(2k)) M]Q^eps`,
   with source length conditions `L,M<=Q`.

3. Lemma 3.4: Type-I average
   `sum_{q~Q} max |W| << (LM+Q^(3/2)L)Q^eps`.

4. Section 4 proof of Theorem 1.1: pass to Lambda, remove prime powers, apply Vaughan with `U=V<=x^(1/3)`, decompose Type I/II, remove coupled hyperbolic cutoffs by Fourier/partial summation at subpower cost. The paper explicitly uses convenient uniform parameter choices rather than exhausting all fixed-power optimizations of Lemma 3.1.

5. Theorem 1.3 fixed-numerator form was also checked. Its first term is not sufficient on the G436 upper collar; after Route125 substitution it saves only below beta=6/11.

### Bourgain--Garaev

Checked primary/current records for:

- J. Bourgain and M. Z. Garaev, *Sumsets of reciprocals in prime fields and multilinear Kloosterman sums*, arXiv:1211.4184 / Izv. Math. 78 (2014).
- J. Bourgain and M. Z. Garaev, *Kloosterman sums in residue rings*, Acta Arith. 164 (2014).

These are strong reciprocal-set/multilinear pointwise tools, but no exact varying-composite-modulus prime average matching G436 was identified.

### 2025--26 bilinear Kloosterman literature

Current search included:

- A. Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman sums*, arXiv:2511.08445.
- D. Milićević, Z. Qin, and H. Wu, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550.
- É. Fouvry, E. Kowalski, P. Michel, and W. Sawin, *Bilinear forms with trace functions*, arXiv:2511.09459.
- V. Blomer and A. Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311 (July 2026).

The last paper's Theorem 1.1 was inspected in its current primary preprint: it is a fixed-modulus complete-Kloosterman bilinear theorem with arbitrary coefficient sequences and strongest gains in short/square-root-type variable ranges.

No current theorem above was attached by force. Completing G436 modulo each varying `q` creates a full dual array whose coefficients depend on `q`; applying fixed-modulus complete-Kloosterman estimates one modulus at a time loses the prime-support modulus-average structure. This is recorded as `no legal attachment found`, not a mathematical impossibility result.

## Route125 normalization re-derived

At the residual-free primitive atom:

- `A=Q=N^(1/2)`
- `M=P=N^beta`
- `r=1`, `tau=beta`
- material frequency length `H ~ AP/N = P/Q = N^(beta-1/2)`
- Poisson prefactor `H^(-1)` at power scale.

For each fixed nonzero material frequency `j`, the theorem-facing family is
`sum_{q~Q} max_(a,q)=1 |sum_{p~P} w(p/P)e_q(K_j bar(p))|` after primitive numerator descent.

Thus Irving's q-average is used at fixed adversarial `N` and fixed material `j`. Restoring all `H` frequencies and the original `H^-1` prefactor cancels exactly at power scale. No target averaging or invented frequency average is used.

## Main derivation

### Literal Irving theorem

At `Q=N^(1/2), x=N^beta`, Irving Theorem 1.1 gives N-exponents:

- `5/8+5beta/8`
- `1/2+9beta/10`
- `7/12+13beta/18`.

The middle term binds, so the literal theorem gives a first positive extension `11/20<beta<5/9`.

### Specialized Vaughan optimization

Take `U=V=x^(1/3)`.

Type I, Lemma 3.4:
`T_I << x + Q^(3/2)x^(1/3)`.

Type II has `LM~x`, with the larger factor oriented as `L`, hence `x^(1/2)<=L<=x^(2/3)` and `M=x/L`. Lemma 3.1 with `k=2` gives
`Q^(5/4)x^(1/2)L^(1/4) + Q x L^(-1/4)`.
Maximizing over the legal L interval gives
`T_II << Q^(5/4)x^(2/3) + Qx^(7/8)`.

Prime powers contribute at most `Qx^(1/2+o(1))` after the q-family restoration and are harmless.

Therefore the specialized source-derived estimate is
`Q^eps[Q^(5/4)x^(2/3)+Qx^(7/8)+Q^(3/2)x^(1/3)+x+Qx^(1/2)]`.

At `Q=N^(1/2), x=N^beta`, the binding exponent is
`5/8+2beta/3`; it is <1 exactly for `beta<9/16`.

Conclusion: new residual-free strip `11/20<beta<9/16`.

## Sharpness of this precise interface

Let `x=Q^sigma`, sigma=2beta. The mandatory Vaughan Type-II endpoint is `L_big=x^(2/3), M_small=x^(1/3)` when `U=x^(1/3)`; smaller U is more imbalanced.

Irving Lemma 3.1 with general integer k gives Q-exponents

- `A_k=1+1/(2k)+sigma(5/6-1/(3k))`
- `B_k=1+sigma(1-1/(3k))`.

Target N is `Q^2`. At sigma=9/8:

- k=2: A_2=2;
- k=3: B_3=2;
- k=1: A_1>2;
- k>=3: B_k>=B_3.

Hence no integer k makes both terms saving for sigma>9/8. Thus beta=9/16 is a genuine boundary of the exact `Irving Lemma 3.1 + standard Vaughan` interface, absent new decomposition/input.

## Numerator descent audit

For `d=(K_j,q)`, `q=dq'`, `K_j=dK'_j`, exactly
`e_q(K_j bar p)=e_{q'}(K'_j bar p)` and `(K'_j,q')=1`.

For fixed d, q->q' is injective and the family can be enlarged to `q'~Q/d`. The specialized theorem applies while `P^(2/3)<=Q'`; all its Q' powers improve with d.

When `Q'<P^(2/3)`, use the trivial bound `(Q/d)P`. It saves once `d>P/Q`. There is no gap because
`Q/P^(2/3) >= P/Q` iff `beta<=3/5`, and the entire task has beta<7/12<3/5.

Therefore exact numerator descent does not shrink the new strip.

## Top-end ledger

Old FS binding term at beta=7/12:
`N^(37/36)`; deficit `N^(1/36)=P^(1/21)`.

New Irving/Vaughan binding term:
`Q^(5/4)P^(2/3)=N^(73/72)`; deficit `N^(1/72)=P^(1/42)`.

Thus the old target is halved in exponent. Remaining top gain needed:
`N^(-1/72-eps)=P^(-1/42-eps)`.

## Classification

- FS/Irving/Baker/current paper statements: `literature`.
- Specialized Irving parameter optimization and exponent elimination: `proved_lemma` from the stated literature inputs.
- Promotion to a hostile-certified parent theorem: **not done**; independent hostile duplication is still required.
- Fixed-modulus 2025--26 completion route: `open/no legal attachment identified`, not refuted in all possible formulations.
- Complete H5: open.
- Goldbach: OPEN.

## Output/freeze record

Only `RESULT.md` and `TRACE.md` are intended to remain under `outputs/G436`.

Final validation and frozen RESULT SHA-256 are appended below after the write-scope audit.

### Freeze validation

- Exact output scope before freeze: `RESULT.md,TRACE.md` only.
- Strict UTF-8 decode: PASS; no U+FFFD.
- `git diff --check -- outputs/G436`: PASS.
- `secret_scan outputs/G436/*.md`: no findings.
- Frozen `RESULT.md` SHA-256:
  `F401EAF330DB4BDBF32FD2B52B934515EA53A4B425801B35DCDE7C3094C63CA1`
- RESULT is frozen after this hash; subsequent metadata changes are TRACE-only.

### Durable completion

Official LWS `child-complete` succeeded directly:

- child task: `goldbach-g436-260830`
- durable task status: `completed`
- protocol revision: `1`
- generation: `0`
- completion ref: `outputs/G436/RESULT.md#sha256=F401EAF330DB4BDBF32FD2B52B934515EA53A4B425801B35DCDE7C3094C63CA1`
- legacy task state: `COMPLETED`

No spawn reconciliation or browser mutation was required.
