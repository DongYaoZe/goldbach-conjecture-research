# G758 TRACE

Date: 2026-09-01
Task: hostile source audit of G719/G737 M1 Burgess and product-conductor collar
Logical session: `s_fffa7d28496c606cac68c113`

## Constraints obeyed

- Fixed adversarial even `N` throughout.
- No target averaging used positively.
- No Lean/lake.
- No push.
- Writes confined to `outputs/G758`.
- No physical Möbius/centered-semiprime sign was reused after positivity.
- Fresh detector characters kept distinct from inherited primitive-conductor characters.
- Finite computations used only as diagnostics.

## Read / provenance log

1. `00_RESEARCH_PROTOCOL.md`
   - SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
2. `tasks/G758.md`
   - SHA-256 `f28cb95855c3b82ddedc75147dc9b1e71cd9ba3301d59517ad142642aa735a51`.
3. `tasks/G719.md`, `outputs/G719/RESULT.md`
   - G719 RESULT SHA-256 `e1c154fffc1db0e092a47ade0c7decbc313bbe8db1cf61c8d2cf3b47518d8d6d`.
   - Checked filesystem read-only and stored `RESULT.sha256`; match.
4. `tasks/G737.md`, `outputs/G737/RESULT.md`
   - G737 RESULT SHA-256 `9a7fa05cca7ea971cafcff53fc16ec3649e30641cc56d4b29b031c582694777c`.
   - Checked filesystem read-only and stored `RESULT.sha256`; match.
5. `outputs/G710/RESULT.md`
   - SHA-256 `9fda57dd2033d4921c86d3923e12d2255ce8932a94191eb2b17de00aaa895a4b`.
   - Checked read-only.
6. `outputs/G719/SOURCE_HASHES.txt`.
7. `synthesis/PARENT_ROUTE_277_hostile_certified_M1_high_shared_conductor_graph.md`
   - current SHA-256 `414786ea68f74155bcb7e24ec88a52181aa80c62cf22a4fdf6df5146d669dc44`.
   - Hash matches G719/G737 provenance, but file is not read-only; classified as hash-validated current hostile-certified synthesis, not frozen immutable evidence.
8. `outputs/G606/RESULT.md`, `outputs/G607/RESULT.md`
   - Used to hostile-check Route277 scope and the fixed-power-cell caveat.
9. `synthesis/PARENT_ROUTE_289_hostile_certified_M1_large_separation_cross_unit_cleanup.md`.
10. `synthesis/PARENT_ROUTE_304_hostile_certified_M1_common_k_determinant_selector.md`.
11. Primary source: `outputs/G450/sources/heath_brown_burgess_1203.5219.pdf`
    - SHA-256 `6c97675278fa084b75741481c0e959b5926661a09d977a466afa0d84bd46e22f`.
12. Primary extracted text: `outputs/G450/sources/heath_brown_burgess_1203.5219.txt`
    - SHA-256 `fb80051d07ff02159861285107e8367f81db6de7f46b3a2f261ce99bfc42813d`.
    - Read the introduction and theorem statements directly. Standard Burgess formula explicitly covers a nonprincipal character modulo `q`, with cube-free `q` or `r<=3`.
13. Current arXiv record for `1203.5219`
    - Checked 2026-09-01.
    - Current version remains v2, last revised 2012-05-08; comments say minor changes/addition of reference. No withdrawal/correction marker found.

## Independent reconstruction

### A. Fixed-modulus Burgess arithmetic

Recomputed for `A=N^(1/2-kappa)`, `L=N^(1+o(1))/g`:

- `r=3`: normalized exponent `-1/18+kappa/3`, endpoint `-1/36` at `kappa=1/12`, with `g^-1/9`.
- `r=2`: endpoint `-1/48`, with `g^-3/16`.
- principal-density comparison at `r=3`: gap `N^(35/36+o(1)) g^(-10/9)`.

No exponent arithmetic error found.

### B. Fresh detector character family

Reconstructed the local character-group map prime-by-prime.

For squarefree `q1,q2`, `g=(q1,q2)`, `L=[q1,q2]`:

- product map is surjective;
- kernel has exact size `phi(g)`;
- exact product conductor `d|L` has `phi(g) phi*(d)` detector pairs;
- normalized conductor mass is `phi*(d)/phi(L)`;
- principal mass is exactly `1/phi(L)`.

No hidden factor from overlapping moduli or the prime `2`.

### C. Low product-conductor collar

Reproved

`M_{<=D}(L) <= (D/L) tau(L)^2`.

Hence `D=LK^-rho` gives `K^-rho N^o(1)`.

Hostile scope note: this becomes a genuine fixed `N^-delta` only on compact fixed-power cells `K=N^(kappa+o(1))`, `kappa>=kappa0>0`. This matches G607's earlier clarification. If `K` is subpower, do not rewrite `N^o(1)` as `K^o(1)`.

### D. Physical attachment / varying modulus

Reconstructed `q2-q1=a0 Delta`.

- Fixed `q1,q2` => `a0 | q2-q1`, at most divisor-many states.
- Length-`A` variation of `a0` necessarily varies the detector moduli/characters.
- Heath-Brown's fixed-character standard Burgess theorem and his mean-value theorem do not cover this varying-modulus affine family.

No source-legal way to reinterpret the formal Burgess interval as an actual M1 physical interval was found.

### E. High-projector equivalence

On exact physical support `a0 b_i N0^{-1}=1 mod q_i`, so every detector character equals one. Therefore the low/high projectors equal their normalized character counts coefficientwise:

`P_low = M_low(L)`, `P_high = 1-M_low(L)`.

This is exact. Thus the fully restored high projector is not lower-dimensional and any fixed-power bound for it is essentially the original hard M1 theorem.

### F. Inherited primitive-conductor interaction

Reconstructed local conductor product:

`cond(psi1 overline{psi2}) >= d1 d2 / h^2`, `h=(d1,d2)`.

Any fixed-power product-conductor deficit forces fixed-power shared conductor. Route277/G606/G607 deletes this on compact fixed-power cells.

Fresh detector and inherited primitive characters are distinct resources. Their component deletions can be composed, but their savings cannot be multiplied without a new proof. The inherited primitive characters may not be reopened after scalarization and reused as a Burgess family.

## Independent diagnostic

Created `outputs/G758/check_g758.py` without reusing the sibling G719/G737 checker implementation.

The diagnostic explicitly enumerates local character exponent states for sample squarefree moduli, including examples with prime `2`; checks exact conductor-pair counts, principal mass, all integer low-collar bounds on sample moduli, inherited conductor floors over 4705 primitive local-character pairs, Burgess rational exponents, and fixed-modulus divisor fibres.

Output preserved in `outputs/G758/CHECKER.txt`:

```text
fresh q1=15 q2=21 g=3 L=105 total=96 principal_mass=0.0208333333333 PASS
fresh q1=35 q2=55 g=5 L=385 total=960 principal_mass=0.00416666666667 PASS
fresh q1=33 q2=65 g=1 L=2145 total=960 principal_mass=0.00104166666667 PASS
fresh q1=77 q2=91 g=7 L=1001 total=4320 principal_mass=0.00138888888889 PASS
fresh q1=30 q2=42 g=6 L=210 total=96 principal_mass=0.0208333333333 PASS
fresh q1=10 q2=15 g=5 L=30 total=32 principal_mass=0.125 PASS
low_collar_bound=PASS
inherited_conductor_floor_states=4705 PASS
burgess_endpoint_r2=-1/48 r3=-1/36 selector_gap=35/36 PASS
fixed_modulus_a0_divisor_fibre=PASS
ALL_G758_DIAGNOSTICS_PASSED
```

Finite diagnostics are not used as proof of an asymptotic Goldbach statement.

## Final hostile disposition

- No source theorem misuse found in the fixed-modulus Burgess formula.
- No hidden detector-family count loss found.
- Low collar proof passes, with fixed-power-cell scope repair.
- Varying-modulus obstruction passes and remains decisive.
- Exact high-projector equivalence passes.
- Inherited conductor interaction passes; no legal sign/character reuse was introduced.
- Route277 provenance wording repaired from implicit “frozen” to hash-validated current hostile-certified synthesis.
- Complete high/nonresonant physical M1 estimate remains open.
- Goldbach remains OPEN.

## Final acceptance gate

- Child scope status: `git status --short -- outputs/G758` reports only `?? outputs/G758/`; all G758 writes performed by this child are inside its unique output directory.
- Frozen RESULT SHA-256: `5303d81753b34268f73a388bad559a7061607f28646d075448e4242239e27c27`; stored hash matches recomputation.
- `RESULT.md` filesystem read-only: `True`.
- Secret scan of `outputs/G758`: no findings.
- Independent diagnostic: `ALL_G758_DIAGNOSTICS_PASSED`.
- No Lean/lake. No push. Goldbach remains OPEN.
