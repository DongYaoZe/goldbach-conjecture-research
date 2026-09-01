# G867 TRACE — strict-blind duplicate of one-sided Cauchy + Parseval H-repair

Date: 2026-09-01
Durable child: `goldbach-g867-260901`
Logical session: `s_c729991eeea4e446de177991`

## T0 — assignment and fences

Read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G867.md`;
- `tasks/G867_PROMPT.txt`;
- `tasks/BATCH_26_G845_G892_MANIFEST.md`.

Started a new Local Shell durable logical session in Goal mode and bound

`goldbach-g867-260901 -> s_c729991eeea4e446de177991`.

Strict-blind fence enforced before RESULT freeze:

- do not read G825;
- do not read Route401;
- G824/G830 not positive evidence;
- fixed adversarial even `N` throughout;
- no Lean/lake;
- no push;
- writes only under `outputs/G867`.

## T1 — starting packet

Read frozen/hash-valid G794 RESULT/TRACE only as the mathematical starting point.

Hash validation before use:

`b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45  outputs/G794/RESULT.md`

stored hash matched actual hash and RESULT was read-only.

Relevant G794 facts imported:

1. physical scale
   `P^2=QH`, `P=Q^beta`, `H=Q^(2beta-1)`, `4/7<beta<7/12`;
2. exact coherent primitive-character kernel
   `K_r(u)=mu(r) sum_{d|r} phi(r/d)^(-1) e_d(inv(r/d)*inv(u))`;
3. exact coefficient mass
   `sum_{d|r} 1/phi(r/d)=r/phi(r)`;
4. legal Route125 tensor separation costs only fixed logarithms;
5. small lift `q=rs`, `s<=L^B`, has harmless restoration
   `sum_s phi(s)^(-1) #{r~Q/s} << Q`;
6. previous pointwise-prime route failed globally only because positive `h` restoration cost a full `H`.

No G825 or Route401 material was consulted.

## T2 — normalized joint packet

On one tensor-separated legal cell, wrote the coherent joint packet as

`T_{r,s}=sum_{d|r} xi_d/phi(r/d) * T_d`

with

`T_d=sum_{h~H} a_h sum_{p1,p2~P} b1(p1)b2(p2) e_d(c_d h inv(p1 p2))`.

All displayed coefficients normalized 1-bounded after absorbing `L^O(1)`. The retained `h` mask is part of `a_h` and is not removed.

From the exact G794 kernel, `c_d` is a unit mod `d` on each legal cell. Prime inverse variables are also units by construction.

## T3 — choose divisor threshold

Set

`D*=8HP`.

M2 gives

`HP=Q^(3beta-1)`

and because `beta<7/12`,

`3beta-1<3/4`.

Since `r~Q/s`, `s<=L^B`, one has `D*<r` for large Q.

This threshold is chosen so that the complete Fourier collision congruence on the large branch is smaller in absolute size than its modulus.

## T4 — small-divisor branch

For `e=r/d`,

`1/phi(r/d)=(d/r)*(e/phi(e))`.

Hence

`sum_{d|r,d<=D*} 1/phi(r/d) << (HP/r) Q^o(1)`.

Using the trivial physical bound

`|T_d|<<HP^2 L^O(1)`

gives

`small << P^2 * (H^2 P/r) Q^o(1)`.

Since `r~Q/L^O(1)` and

`H^2P/Q=Q^(5beta-3)`, `5beta-3<-1/12`,

obtained

`small << P^2 Q^(-1/12+o(1))`.

This branch uses no cancellation.

## T5 — one-sided Cauchy

For fixed `d>D*`, define

`A_d(x)=sum_h a_h sum_{p1} b1(p1) e_d(c_d h inv(p1) x)`.

Then

`T_d=sum_{p2} b2(p2) A_d(inv(p2))`.

Apply Cauchy only in `p2`:

`|T_d|^2 <= (sum|b2|^2) * sum_{p2}|A_d(inv(p2))|^2`.

Since `d>8HP>2P`, distinct primes in the P-box give distinct residues and distinct inverse residues mod d. Complete positively to all additive residues:

`sum_{p2}|A_d(inv(p2))|^2 <= sum_{x mod d}|A_d(x)|^2`.

No second prime-family Cauchy is used.

## T6 — exact Parseval collision

Complete additive orthogonality gives

`sum_x |A_d(x)|^2`

`= d sum_{h,h',p1,p1': h inv(p1)=h' inv(p1') mod d}`

`a_h conj(a_h') b1(p1) conj(b1(p1'))`.

Since `c_d` is a unit, it does not change the congruence.

Multiplying by `p1 p1'`:

`h p1' = h' p1 (mod d)`.

The support gives

`|h p1'-h' p1|<4HP<d`,

so this is integer equality.

Because `P/H=Q^(1-beta)->infinity`, every `p1,p1'~P` exceeds `2H` for large Q. If the two primes differed, `p1|h'`, impossible. Therefore

`p1=p1'` and `h=h'`.

Thus the collision energy is purely diagonal:

`sum_x|A_d(x)|^2 = d(sum_h|a_h|^2)(sum_p1|b1|^2) << dHP L^O(1)`.

Together with the p2 L2 mass:

`|T_d|^2 << d H P^2 L^O(1)`,

hence

`|T_d| << P sqrt(dH) L^O(1)`.

Since `d<=Q` and `QH=P^2`:

`|T_d| << P^2 L^O(1)`.

This recovers exactly the missing H relative to the trivial `HP^2` scale.

## T7 — divisor and global restoration

Large divisors:

`sum_{d|r,d>D*}|T_d|/phi(r/d)`

`<< P^2 L^O(1) * r/phi(r)`

`<< P^2 L^O(1)`.

Together with T4:

`T_{r,s} << P^2 L^O(1)`.

Only after h and both prime families have already been consumed by this joint estimate, restore conductor/lift families:

`H^-1 * Q * P^2 L^O(1)`

`= H^-1 * Q * QH * L^O(1)`

`= Q^2 L^O(1)`.

This matches the G794 hostile critical benchmark. The former multiplicative `H` deficit is gone.

No physical Mobius/kappa/root-number sign is later reused after positivity. The only prime-family positivity is the one Cauchy in p2 plus positive completion of its inverse samples; after the critical joint estimate is obtained, remaining divisor/conductor/lift signs are allowed to be discarded because no later cancellation claim depends on them.

## T8 — exponent diagnostic

Ran a local Python arithmetic diagnostic, not used as proof.

Output:

```text
small_ratio_lower_edge= -1/7 -0.14285714285714285
small_ratio_upper_edge= -1/12 -0.08333333333333333
HP_upper_exponent= 3/4 0.75
P_over_H_lower_exponent= 5/12 0.4166666666666667
large_identity_exponents: 8/7 8/7
PASS
```

Interpretation:

- small branch ratio exponent is at most `-1/12+o(1)`;
- `HP<Q^(3/4)` so the large-divisor threshold lies far below r~Q;
- `P>>H`;
- `P sqrt(QH)=P^2` exactly.

## T9 — blind classification before comparison

Blind verdict frozen in RESULT:

- one-sided Cauchy + complete inverse-sampling Parseval repair: **PASS**;
- large divisor packet: `P sqrt(dH) <= P^2`;
- small divisor packet: power-small;
- global physical packet: `Q^2 L^O(1)` after `H^-1`;
- G794 H-power wall: crossed;
- extra negative logarithm: not obtained;
- M2 remains open at the logarithmic-refinement stage;
- Goldbach remains open.

At this point G825 and Route401 still had not been read.

## T10 — RESULT freeze gate

The RESULT was frozen before any comparison with G825/Route401, as required by the task.

Blind RESULT SHA-256:

`352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0`

At the freeze gate:

- RESULT was read-only;
- `git diff --check -- outputs/G867` was clean;
- secret scan on `outputs/G867/**` had no findings;
- G825 and Route401 had still not been read.

## T11 — post-freeze comparison with G825 and Route401

Only after T10, checked G825 status. Its RESULT was frozen/read-only and hash-valid:

`a25ffc0d1a14c0b7fc6f1fde9b1b1ad6478fdcded7b4d0eae7f0790112fa2775  outputs/G825/RESULT.md`.

Then read G825 RESULT and `synthesis/PARENT_ROUTE_401_M2_joint_h_crossed_to_log_wall.md`.

Comparison outcome:

1. The blind G867 mechanism agrees independently with G825: one Cauchy in one prime, completion of distinct inverse-prime samples to the full additive group, injectivity of `(h,p1)->h inv(p1) mod d` for `d>C HP`, and complete Parseval recover the full H factor.
2. G867's explicit threshold `8HP` is simply a concrete support-safe version of G825's generic `C_*HP`.
3. Both derive the same large-shell bound `P sqrt(Hd)` and hence `P^2` at `d<=Q` using `P^2=QH`.
4. Both derive the same small-shell relative exponent `5 beta-3`, bounded above by `-1/12` at the upper M2 edge.
5. Both restore globally to `Q^2 L^O(1)` after the physical `H^-1` factor.
6. Route401 independently records the same parent-level frontier: fixed-power H-restoration wall crossed; logarithmic/structured wall remains; M2 open.
7. Neither G824 nor G830 was needed or read positively by G867. Route401 itself still labels G824 active/excluded from frozen evidence.

The agreement is unusually exact and materially strengthens confidence that the H-repair is structural rather than an artefact of one derivation.

### Frozen-text typo note

Post-freeze review noticed one harmless label typo in frozen RESULT around (867.26): from

`h p1' = h' p1`

and `p1 != p1'`, primality implies `p1 | h` (not `p1 | h'`). Since both `h` and `h'` are `<p1`, either label gives the same intended contradiction only after correcting which side is divided. The diagonal conclusion `(p1,h)=(p1',h')` is unchanged. RESULT remains frozen exactly as required; this TRACE note is the correction.

## T12 — final classification after comparison

Post-freeze comparison does not change the blind verdict:

- H-repair: **independently reproduced / PASS**;
- critical physical scale: `Q^2 L^O(1)`;
- spare negative log: still unresolved;
- M2 OPEN;
- Goldbach OPEN.
