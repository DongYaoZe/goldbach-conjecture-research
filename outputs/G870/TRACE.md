# G870 TRACE — hostile source/interface audit of G828 level-d spectralization

Date: 2026-09-01 (+08:00)
Logical session: `s_0778c0bcf1c7e472830bb693`
Write boundary: `outputs/G870/` only.

No Lean/lake. No push. Fixed adversarial even target `N` throughout. No target averaging used positively.

## T00 — protocol and task

Read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G870.md`, SHA-256 `1b48415606a973df605c500944d32d6f284f4f7c63ed788115778e6b49d285ae`.

Started Local Shell durable session `s_0778c0bcf1c7e472830bb693`.

The Goal-plan call encountered a connector schema mismatch, so progress was recorded through durable `session_manage report`; this did not affect the mathematical task.

## T01 — dependency gate

Read frozen/hash-valid G828:

- `outputs/G828/RESULT.md`, actual SHA-256 `b0d6fe8a3d7028510e50b5d7b4147b1ea2d889d74777ba45e14bcc0328d6dba9`;
- sidecar matched;
- RESULT was read-only at the G870 gate.

Read frozen G790/G794/G795 as the exact pre-Poisson reciprocal/hostile-restoration ancestry.

Task-specific sibling chronology:

- G824 was unfinished at dispatch but by the G870 dependency gate had a valid `RESULT.sha256`; actual and sidecar hash both equal `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`. Used only for scale/interface cross-check (`P^2=QH`, `r=de`, top `e` collar).
- G830 had no `RESULT.sha256` at the dependency gate. It was not used positively.

## T02 — exact Kloosterman completion

Independently rederived

```text
1/d sum_{a mod d} S(m,a;d)e_d(-au) = e_d(m inv(u))
```

for unit `u`, by expanding the Kloosterman sum and using additive orthogonality.

Independently rederived for unit `C`

```text
S(C h,a;d)=S(h,Ca;d)
```

by changing the Kloosterman variable `x=C y`.

Hence G828's first transform is exact:

```text
T_d(C)=1/d sum_b B_d(C^-1 b) sum_h a_h S(h,b;d).
```

No target averaging occurs; `C` only permutes additive classes.

## T03 — unit-mask repair discovered

G828's displayed `h` packet retains `(h,s)=1` but its baseline step also uses

```text
c_d(C h)=mu(d).
```

For squarefree `d` this requires `(Ch,d)=1`, hence `(h,d)=1` because `C` is a unit.

This missing displayed hypothesis is already physical: G790/G795 have

```text
u = s p1 p2 overline(N h) mod r,
r=v d,
```

on inherited unit support. Therefore `(Nh,r)=1`, so `(h,r)=1` and `(h,d)=1`.

Repair: define the material coefficient to include both

```text
1_(h,s)=1  * 1_(h,r)=1
```

plus already-separated one-variable localizers.

This is analytically free because the spectral large sieve accepts arbitrary coefficient sequences.

The G870 checker explicitly finds many nonunit `h` for which `c_d(Ch) != mu(d)`, confirming the logical necessity of writing the mask.

## T04 — centered Ramanujan split

Rechecked exactly

```text
F_d^circ(r)=F_d(r)-T_d/phi(d),
B_d(a)=T_d/phi(d)c_d(-a)+B_d^circ(a),
B_d^circ(0)=0.
```

On repaired unit support, inversion permutes the reduced residues and the original reciprocal baseline is

```text
T_d^base(C)=mu(d)T_d/phi(d) sum_h a_h^phys.
```

Per divisor this is bounded by `P^2 H/d * L^O`.

## T05 — scale repair and aggregate baseline ledger

G828 repeatedly substitutes `P^2=dH`. This is not the global physical identity. Frozen G794 and now-frozen G824 both use

```text
P^2=QH.
```

For `r=vd`, the outer G790 divisor coefficient is `1/phi(v)`. Therefore the correct aggregate baseline is

```text
sum_{d|r} 1/phi(r/d) * P^2 H/d
 = P^2 H/r * sum_{v|r} v/phi(v)
 << P^2 H/r * N^o(1).
```

Since `P^2=QH` and `r=Q^(1-o(1))`, this is `H^2 N^o(1)`. Restoring the inherited `H^-1` normalization and level/lift family gives `QH N^o(1)`, power-small vs `Q^2`.

Thus G828's final baseline conclusion survives, but the per-`d` equality `P^2=dH` must not be propagated globally.

## T06 — primary source read: Drappeau

Read cached primary TeX directly:

`outputs/G56/drappeau_src/divtm-siegel.tex`

SHA-256:

`871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763`.

Relevant exact lines audited:

- 358–391: `Gamma_0(q)`, infinity cusp, `C(infinity,infinity)=q N`, ordinary/twisted Kloosterman sum;
- 458–473: admissible test functions and Hankel bounds;
- 479–493: Kuznetsov formula;
- 539–549: regular spectral large sieve;
- 603–615: individual-level weighted exceptional large sieve.

Current status checked on the web on 2026-09-01: PLMS Volume 114 (2017), 684–732, DOI `10.1112/plms.12022`, and live arXiv `1504.05549`; no correction or withdrawal affecting the used statements found.

## T07 — level-d geometric isolation

At level `d`, infinity/infinity geometric moduli are `d,2d,3d,...`.

Partition `b` and if necessary `h` into fixed-ratio cells, e.g. ratio `3/2`. Then the physical Bessel argument interval for `c=d` has ratio `<2`, while the `c=2d` interval is its half and lies strictly below it. A smooth compactly supported `phi_A` can therefore be `1` on the complete physical interval and vanish on all `c=kd`, `k>=2` intervals, with derivative bounds `X_A^-j`.

Hence the `c=d` isolation is exact, not an average-modulus heuristic.

## T08 — regular spectral audit

For trivial multiplier, `q0=1`; infinity is equivalent to `1/d`, so `mu(infinity)=1/d` in Drappeau's large sieve.

For coefficient length `M<d`, the regular large sieve is

```text
(T^2 + M^(1+eps)/d)||coeff||_2^2.
```

At small `X_A`, the regular Hankel transform is only `O((1+|log X_A|)/(1+t^3))`. Dyadic spectral summation converges against the `T^2` large-sieve growth.

No hidden power of `X_A`, `d/A`, or `d/H` appears in the regular spectrum.

## T09 — exceptional spectral audit

Drappeau gives exceptional Hankel growth

```text
1 + X_A^(-2|t|),
X_A ~ sqrt(AH)/d.
```

The bad factor splits exactly as

```text
X_A^(-2|t|) ~ (d/A)^|t| (d/H)^|t|
```

up to cell constants.

His individual-level exceptional large sieve has regular quality for length `M<d` when `Y<=d/M`.

Use endpoint choices

```text
b packet: M=A, Y=d/A,
h packet: M=H, Y=d/H.
```

After spectral Cauchy, the two square-root weighted large-sieve norms absorb exactly the two factors above. No Selberg/Ramanujan conjecture is inserted.

## T10 — centered Parseval and final norm

Rechecked exactly

```text
sum_a |B_d^circ(a)|^2 = d V_d.
```

For one tensor term, `||a_H^phys||_2 <= H^(1/2)L^O(1)`.

Kuznetsov + regular/exceptional Cauchy on each additive cell, followed by Cauchy over `O(log d)` cells, gives

```text
|T_d^circ(C)| <= L^O(1) sqrt(d V_d) sqrt(H)
               = L^O(1) sqrt(d H V_d).
```

This is the central G828 theorem interface and passes hostile audit.

## T11 — corrected variance target

The global physical relation is `P^2=QH`. Therefore to obtain the per-cell critical size `P^2`, it is enough that

```text
V_d <= P^4/(dH) L^O
    = P^2 (Q/d) L^O.
```

Since `d<=Q L^O`, the simpler

```text
V_d <= P^2 L^O
```

is uniformly sufficient. It is essentially sharp only on the near-primitive top collar `d~Q` and is stronger than necessary on smaller divisor levels.

For factorized prime coefficients,

```text
V_d = 1/phi(d) sum_{chi != chi0 mod d} |P1(chi)P2(chi)|^2.
```

No theorem proving the needed diagonal-scale fixed-adversarial-`d` bound is established here.

## T12 — finite diagnostics

Created `outputs/G870/CHECKER.py`.

Recorded output:

```text
G870_CHECK=PASS
finite_identity_checks= 9859
unit_ramanujan_checks= 2784
nonunit_counterexamples_to_mu_baseline= 1184
diagnostic_only=True
```

Checks cover Kloosterman inversion/scaling, unit/nonunit Ramanujan baseline, centered Parseval, cell-isolation geometry, and the repaired aggregate divisor ledger.

## T13 — final classification

Hostile verdict:

```text
finite Kloosterman completion: PASS
Ramanujan centering: PASS after explicit inherited (h,r)=1 mask
level-d infinity-cusp c=d isolation: PASS
regular spectral large sieve: PASS
exceptional weighted large sieve: PASS
centered bound sqrt(d H V_d): CERTIFIED
P^2=dH as global exact identity: FAIL / repair to P^2=QH
V_d <= P^2 L^O as sufficient target: PASS
V_d theorem itself: OPEN
M2: OPEN
Goldbach: OPEN
```

No positive use of G830. G824 used only after it became frozen/hash-valid, and only as an interface/scale cross-check.
