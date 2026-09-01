# G884 TRACE — aggregate C4 swapped-target two-Möbius theorem attack

Date: 2026-09-01
Task: `tasks/G884.md`
Durable child: `goldbach-g884-260901`
Logical session: `s_c9dcca19d3db8b022d795c52`

## T01 — assignment and protocol gate

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G884.md` first.

Guardrails kept throughout:

- fixed adversarial even Goldbach target;
- no target averaging as a positive substitute;
- preserve physical Möbius/kappa/root-number signs and one-count chronology;
- no Lean/lake and no push;
- write only under `outputs/G884`;
- finite computation diagnostic only;
- freeze/hash/scope/secret/durable-complete required.

Started durable logical session `goldbach-g884-260901` in Goal mode and bound LWS child id `goldbach-g884-260901` to session `s_c9dcca19d3db8b022d795c52`.

## T02 — dependency chronology

Direct structural target is frozen/hash-valid G836:

```text
584933a5d4bffcf3143151f40d6cc53a30b77f2a960fcdd92b5d9338c6764e61  outputs/G836/RESULT.md
```

Also read frozen H4 ancestry G647, G672, G685, G729, G731, G834 and G164.

Special G884 dispatch rule checked explicitly:

- G824 had become read-only and its `RESULT.sha256` matched its current RESULT before the G884 dependency gate, so it was eligible if needed; it was not used positively.
- G830 still had no `RESULT.sha256` and was not read-only, so it remained unfinished and was excluded from positive evidence.

## T03 — exact G836 packet restated

Use

```text
alpha = k g
beta  = a h
```

and exact C4 equations

```text
alpha p A + beta q C = c2
alpha q B + beta p D = c2.
```

The complete four-Möbius sign is

```text
mu(A) mu(C) mu(B) mu(D),
```

because the inherited `g,h,p,q` factors each occur twice and square out.

C4 target-line residues give

```text
s = sigma_pq + pq (u-t)
z = zeta_pq  + alpha beta pq (t+u).
```

G884's goal is to exploit the outer coefficient family before positivity, not to prove pointwise cancellation for each fixed line.

## T04 — first aggregate attempt: complete the alpha/common-k side

Fix `a,h,g,p,q,C,D` and write

```text
R1 = (c2 - a h q C)/(g p)
R2 = (c2 - a h p D)/(g q).
```

The two endpoint equations become

```text
k A = R1
k B = R2.
```

A tempting but illegal step would complete the two endpoints independently. The physical `k` is common. The correct all-k completion is therefore

```text
K(R1,R2) = sum_{k | gcd(R1,R2)} mu(R1/k) mu(R2/k).
```

This is the first new exact G884 object.

## T05 — exact Euler factors of the common-quotient kernel

For one prime ell with exponents `r,s`,

```text
K_ell(r,s)
 = sum_{j=0}^{min(r,s)} mu(ell^(r-j)) mu(ell^(s-j)).
```

Since Mobius vanishes on powers `ell^m`, `m>=2`, direct case analysis gives

```text
1   if r=s=0
2   if r=s>=1
-1  if |r-s|=1
0   if |r-s|>=2.
```

Hence the pair kernel is multiplicative and

```text
K(R,R)=2^omega(R).
```

So complete common-k aggregation can reinforce, rather than cancel, the diagonal common-quotient layers.

With an actual same-endpoint `log k` weight, the diagonal common completion contains

```text
sum_{k|R} mu(R/k)^2 (log k)^2 >= 0.
```

This kills the idea that an endpointwise divisor completion secretly supplies the required signed saving.

## T06 — common-a side

Symmetrically, fix `k,g,h,p,q,A,B` and define

```text
S1 = (c2 - k g p A)/(h q)
S2 = (c2 - k g q B)/(h p).
```

Then

```text
a C = S1
a D = S2,
```

and complete common-a summation of `mu(C)mu(D)` gives the same pair kernel `K(S1,S2)`.

Thus both outer factors `alpha=kg` and `beta=ah` are coupled two-end variables. Neither can be split into two independent Möbius inversions without breaking physical one-count.

## T07 — light-cone determinant as a counting condition

From

```text
s = sigma + pq(u-t),
```

on a `J x J` box, for fixed `t` the inequality `|s|<=Hs` permits at most `2Hs/(pq)+3` values of `u`. Therefore

```text
# small determinant pairs <= J(2Hs/(pq)+3).
```

For `Hs=o(pq J)`, the complement contains `J^2-o(J^2)` pairs. So the cleaned large-determinant condition is dense in the physical target-line square. It cannot by positive counting give a fixed-log saving.

## T08 — coefficient-average normalization lemma

Suppose an ambient coefficient theorem gives

```text
sum_{theta in C} |T_theta|^2 <= M X^2 L^{-A},  M=#C.
```

For a physical subset `P` and unit-bounded weights,

```text
|sum_{theta in P} w_theta T_theta|
 <= sqrt(#P) sqrt(M) X L^{-A/2}.
```

Relative to the physical trivial scale `#P X`, the loss is

```text
sqrt(M/#P) L^{-A/2}.
```

Therefore restricting an ambient `D`-dimensional coefficient box `H^D` to a codimension-`r` physical family `H^(D-r+o(1))` costs `H^(r/2-o(1))`. On polynomial coefficient cells this defeats every fixed logarithmic saving.

This is not an impossibility theorem for coefficient averaging; it says a useful theorem must be normalized directly by the physical/determinant measure or provide a genuine restriction inequality.

## T09 — determinant-slice specialization

The G647 reverse-order affine pair has a fixed-target determinant relation of the shape

```text
a2 b1 - a1 b2 = c2 r.
```

Inside an ambient coefficient box of side `H`, fixing three coefficients determines the fourth, so one fixed determinant slice has at most `O(H^3)` quadruples inside `O(H^4)` ambient quadruples.

Thus even an ideal ambient four-coefficient second moment loses `H^(1/2)` under Cauchy when restricted to the fixed determinant slice. This is the determinant-specific version of T08.

## T10 — direct primary-source comparison

Read preserved primary source

```text
outputs/G731/sources/2506.18065/Rational_Hasse.tex
```

for Yujiao Diao, arXiv:2506.18065.

The source's Theorem `thm-Chowla` assumes a combinatorial coefficient cube of dimension at least two. Its proof reduces to an ambient two-free-coefficient second moment `g=0-2`.

G884 does not use this theorem positively. Even before addressing the different homogeneous-binary-form geometry, restricting the ambient coefficient average to the sparse fixed-determinant/physical coefficient measure pays the T08 codimension loss.

G731 and G164 were retained only as literature-comparison certificates for other current fixed-target/Chowla interfaces. No new external theorem is promoted.

## T11 — p,q sign chronology

G836 already proves the C4 sign tensorization. The `p,q` Möbius signs each occur twice and square to `1`, as do `g,h`. Therefore there is no unused Möbius sign attached merely to swapping or averaging `p,q`.

The cleaned `p,q` ranges are logarithmically small and can be restored at fixed-log bookkeeping cost, but a genuine cancellation in them would have to come from additional physical kernel/root-number structure, not from a hidden arithmetic antisymmetry. Populated diagonal layers also rule out a universal `p<->q` minus sign.

## T12 — diagnostic checker

Created `outputs/G884/checker.py` and ran it successfully.

It verifies:

- pair-kernel Euler formula for all `R,S<=240`;
- `K(R,R)=2^omega(R)` for `R<1000`;
- nonnegative diagonal `log^2 k` completion;
- light-cone small-difference pair-count bound;
- codimension-one Cauchy loss `H^(1/2)`.

Output:

```text
PASS pair-kernel Euler formula up to 240x240
PASS diagonal K(R,R)=2^omega(R) up to 999
PASS diagonal log^2-weighted completion is nonnegative
PASS light-cone small-difference counting bound
PASS codimension-one Cauchy loss = H^(1/2)
ALL_G884_DIAGNOSTIC_CHECKS_PASSED
```

## T13 — theorem target after G884

G884 does not close the aggregate. The sharpened successor is a fixed-target determinant-slice restriction/cancellation theorem normalized by the actual C4 physical measure:

```text
sum_{omega,p,q,t,u}
  F_{omega;p,q}(t) F_{omega;q,p}(u)
  Kphys_{omega;p,q}(t,u)
  << Y^2/(d^2 e K) * L^{-delta}
```

for some fixed `delta>0`, with all physical one-count, Möbius/kappa/root-number and localizer data retained until legally spent.

A useful intermediate form could estimate the ratio-localized common-quotient kernels from T04/T06 after explicitly centering any true main term, directly on the fixed determinant slice.

Status: OPEN.

## T14 — provenance hashes

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
99e89f116b6f97f6980523b799775f60a68c9f0541a6d8d0171f2a806c27dbb3  tasks/G884.md
584933a5d4bffcf3143151f40d6cc53a30b77f2a960fcdd92b5d9338c6764e61  outputs/G836/RESULT.md
0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b  outputs/G647/RESULT.md
60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966  outputs/G672/RESULT.md
b8e386ca3ad1c1644e97aa4ce9c7d4a1ef0b451792cbee59b96f83b38b271963  outputs/G685/RESULT.md
61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370  outputs/G729/RESULT.md
1819d293b4e2eb86446c01cceb36429a42fc124daee7a5e60b3ac717c7d8d006  outputs/G731/RESULT.md
48ab1c7801a7caa15163e9402d5e3c1a96621b7551fb22ac5c8e11459eff251b  outputs/G834/RESULT.md
04a455c542e9e415219b27964c6b73ac3b330954e3f6b922baaecc926918ea7b  outputs/G164/RESULT.md
03365bd01b3d3d69af4b74355e1547f829637bd9e38f5f61d450d3b4c68d9089  outputs/G731/sources/2506.18065/Rational_Hasse.tex
```

No Lean/lake. No push. Goldbach remains OPEN.

Final freeze/hash/scope/secret/durable completion is recorded after RESULT validation; RESULT is not edited after freeze.

## T15 — final freeze and durable completion

Final RESULT was frozen read-only with SHA-256:

```text
c7357c9ca7913102f26e1dcc4796ed1646c02e45d66518d7cb6dfaa37e789c49  RESULT.md
```

Post-freeze hash verification and `git diff --check` passed. LWS durable completion succeeded for `goldbach-g884-260901` with the same digest as completion reference and status `COMPLETED`.

Goldbach remains OPEN.
