# G951 TRACE

Date: 2026-09-01  
Task: `tasks/G951.md`  
Durable session: `s_ad8f406d0e287a008e2ee5a6`

## 1. Assignment and hard fences

G951 was assigned as the I30 moving-conductor discriminant transversality task.

Hard fences enforced throughout:

- one fixed adversarial sufficiently large even Goldbach target `N`;
- no target averaging used positively;
- no Lean/lake;
- no push;
- no reuse of physical Möbius/kappa/root-number signs after inherited positivity;
- common `q` and common material base `k` retained conceptually; the already-certified DFI `Q^{-1}` resource is never counted again as conductor/discriminant support;
- writes restricted to `outputs/G951`.

The project protocol and task packet were read first:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
560bfb6f6b10cb121494e87dd0a6ae5374197ce8c82521e24a7706ca95fd70ab  tasks/G951.md
```

A durable logical session and Goal plan were created before substantive work.

## 2. Dependency reconstruction

Frozen positive inputs inspected and hash-checked:

```text
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1  outputs/G792/RESULT.md
ed5bbd9017c45e8f923481d44a94f1885e3f33bc3bc5cabf0d817ae6077607d1  outputs/G837/RESULT.md
8031405dbbefa700a07f460d5320c2698e28ef0d7dfd8dfe114365a7205e09f1  outputs/G838/RESULT.md
9efae875d4ccfa88115caee2858d2bdf25d56465189700bbd2bc49191bfdb0ef  outputs/G840/RESULT.md
b871ee884723054d42eee77839d03057051dd39e31b5e76154f3a50246b629c6  outputs/G886/RESULT.md
09d93ed8515933cb9826eae8d1a12c4f946a781b5318b032c121e8d9f888f181  outputs/G887/RESULT.md
350ee22211aebc0590471b10d0017291595dc75cb6720d8b7c1a17a94066401a  outputs/G888/RESULT.md
```

The maintained frontier was read for normalization comparison:

```text
e6122bebc7c2c32992cdbddd103c286ae3fb959a011397c13143a8a4c428349e  synthesis/PARENT_ROUTE_414_I30_wave35_frontier.md
```

Frozen sibling evidence was read only after checking read-only/hash-valid status:

```text
213240ebf4f9665805cbc98f717f073b3c60f90f5c626841c249b09fe74fd89b  outputs/G953/RESULT.md
367f272b42bf3c5498f6f4b0507a71bbc8e9d7785109c97deb485486ee2b4c56  outputs/G954/RESULT.md
```

These were treated as labeled sibling evidence, not silently promoted.

At the dependency gate:

```text
outputs/G950/RESULT.md  MISSING
```

so no positive use was made of the requested literal repaired h-weight/coherence theorem.

## 3. Main algebraic decisions

The first decisive correction was inherited from frozen G886:

- on a fixed repaired orbital cell, `Delta=4AB mod C` is independent of the DFI residues `r,r'`;
- `r,r'` live in the Gauss/product-character scalar coefficient;
- therefore G888's old pre-G886 idea of counting `q^2` residue pairs as extra discriminants is unavailable.

The G951 question was then split into two genuinely different cases.

### Case A: one common integer discriminant, moving conductors

If the orbital cells provide a source-level integer `D` with

```text
D mod C_z = Delta_z
```

and `D` is common over a conductor family, then the trace

```text
sum_h b_h chi_{C_z}(h^2-D)
```

is exactly a family of quadratic-character sums with moving primitive conductor.  This admits a quadratic-large-sieve attack.

### Case B: both conductor and integer discriminant move

If `D_z` changes with the orbital cell, the fixed-coefficient sequence in the quadratic large sieve disappears.  For coprime conductors `C1,C2`, CRT gives an exact glued discriminant `Dtilde mod C1*C2` and the cross-row product becomes one quadratic character modulo `C1*C2`.  At top scale this produces modulus `P^4` and h-length `P`, i.e. the quarter-conductor regime.

This is the sharp cross-conductor obstruction recorded in RESULT.

## 4. Primary-source literature check

The only external theorem used positively is the quadratic large sieve.

Current primary source read directly:

Zihao Liu, *Explicit quadratic large sieve inequality*, arXiv:2505.09637v2.

Primary/current status observed on 2026-09-01:

- v1 submitted 2025-05-05;
- current arXiv version v2 revised 2026-01-27;
- journal reference: *Acta Arith.* 223(3):227--252 (2026);
- no withdrawal marker on the current arXiv record.

Exact source interfaces read:

- introduction equation (2): Heath-Brown quadratic large sieve for all primitive quadratic characters with conductor <= Q;
- Theorem 1: Liu's explicit squarefree-odd quadratic large sieve;
- Corollary 1: explicit general primitive-quadratic-character version with subpower loss `exp(O(log(QN)/log_4(QN)))`.

G951 derives the polynomial specialization itself by grouping values `|h^2-D|` according to signed squarefree kernel and bounding the square-product coefficient norm by the maximum square-kernel fiber multiplicity `mu_D`.

A separate current web probe checked nearby Burgess/composite/form interfaces.  Results located included the ordinary composite-modulus Burgess bound and prime-conductor Burgess bounds for characters evaluated at forms.  None was used positively because their printed input categories do not match the one-dimensional moving composite polynomial trace at the top cross-conductor geometry.  This agrees with frozen G954's independent literature raid.

## 5. New proved statements

G951 proves the following new statements.

1. **Fixed-integer-discriminant moving-conductor large sieve.**  For odd squarefree `C<=M`, common integer `D`, polynomial-value bound `N_D`, and square-kernel multiplicity `mu_D`,
   ```text
   sum_C |sum_h b_h chi_C(h^2-D)|^2
     << (M N_D)^{o(1)} (M+N_D) mu_D ||b||_2^2.
   ```
2. **Weighted effective conductor corollary.**  At `M~N_D~P^2`, `H~P`, a `C^{-eta}` gain requires weighted effective conductor support
   ```text
   D_cond,eff >= P^(1+2 eta+o(1)).
   ```
3. **Physical split-selector bounded fiber.**  `(a,b)->(ab,(a-b)^2)` has ordered fiber <=2; retaining signed `d=a-b` makes it injective.
4. **Coprime cross-conductor CRT identity.**  If `(C1,C2)=1` and `Dtilde` glues `D1,D2`, then
   ```text
   chi_C1(h^2-D1) chi_C2(h^2-D2)
     = chi_{C1*C2}(h^2-Dtilde).
   ```
5. **Arbitrary moving h-vector saturation.**  State-dependent vectors can choose the conjugate character row and saturate pointwise Cauchy, so no universal fixed-power operator theorem is possible without actual coefficient coherence.

## 6. Important non-promotions / obstructions

The following were explicitly not claimed.

- The physical split discriminant `d^2` is **not** identified with the repaired pair-orbit discriminant `4AB`.
- The physical product modulus `ab` is **not** identified universally with the repaired pair-orbit material conductor.
- Equality of least nonnegative representatives of `Delta mod C` across different moduli is **not** treated as a source-level invariant.
- No G950 h-weight coherence is assumed.
- No `r,r'` discriminant dimension is counted after G886.
- No current Burgess/form theorem is promoted to the moving composite `P^4` modulus / `P` length cross-row trace.
- No target averaging is used.

## 7. Finite diagnostics

Created `outputs/G951/CHECKER.py` using only the Python standard library.

The checker verifies:

- split-selector ordered fiber <=2;
- fixed-d conductor injectivity;
- coprime cross-conductor CRT character identity;
- square-kernel grouping inequality;
- top exponent thresholds.

Executed with the local workbuddy Python.  Final output:

```text
G951 CHECKER PASS
split selector max ordered fibre= 2
fixed-d injectivity cases= 3714
coprime cross-conductor CRT character cases= 21920
square-kernel grouping worst mu, ratio= 3 1.2410785596419092
top threshold: D_eff >= P^(1+2 eta) for C^-eta
cross-conductor coprime top Gram: L~P^4, H~P=L^(1/4)
```

Finite diagnostics are not used as proof of asymptotic claims.

## 8. Final theorem target exposed

The remaining top I30 branch is now one of two tasks:

1. extract the actual source-level orbital map `z -> (C_z,D_z)` and prove enough fixed-`D` conductor mass plus `P^{o(1)}` h-weight coherence to satisfy
   ```text
   D_cond,eff >= P^(1+2 delta+epsilon),
   ```
   after the already-certified `Q^-1` DFI channel; or
2. prove a genuinely new weighted moving-`(C,D)` large sieve / relative-trace theorem controlling the coprime cross-conductor quarter-threshold sector.

Neither is proved in G951.

I30 remains OPEN.  Binary Goldbach remains OPEN.
