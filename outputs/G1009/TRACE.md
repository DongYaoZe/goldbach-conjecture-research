# G1009 TRACE

Date: 2026-09-01
Durable child: `goldbach-g1009-260901`
Logical session: `s_380446462bfe25568496d2b0`

## Task

Extract a canonical ordinary-integer lift/invariant for the repaired I30 cellwise discriminant `4AB mod C` on large physical subfamilies, quantify fibers, and test attachment to frozen G951's moving-conductor quadratic large sieve. Fixed adversarial even `N`; no target averaging; no sign reuse after the inherited positive norm.

## Dependency gate / provenance

Read `tasks/G1009.md` and `00_RESEARCH_PROTOCOL.md` first.

Frozen/read-only project inputs checked directly:

- `outputs/G886/RESULT.md`: SHA-256 `b871ee884723054d42eee77839d03057051dd39e31b5e76154f3a50246b629c6`.
- `outputs/G951/RESULT.md`: SHA-256 `c2506e6645501819f123bfe910927d5d2716b08f3862b28d4e40b87daec26439`, with `RESULT.sha256` present.
- `outputs/G953/RESULT.md`: SHA-256 `213240ebf4f9665805cbc98f717f073b3c60f90f5c626841c249b09fe74fd89b`.
- `outputs/G838/RESULT.md`, `outputs/G792/RESULT.md`, and `outputs/G649/RESULT.md` were inspected for the underlying common-`k` / physical selector geometry.

Unfinished sibling evidence only:

- `outputs/G950/RESULT.md` currently has SHA-256 `9bd48bee632b1ad35bacb2fc77de6b00a7dde1f70c4ca0aa31d72db88d27d305`, is writable, and has no `RESULT.sha256`. Its low-complexity `h`-weight claim is therefore NOT promoted as a frozen theorem in G1009.

Current parent synthesis `synthesis/PARENT_ROUTE_423_I30_wave36_quantitative_repair.md` was read for frontier bookkeeping. In particular its correction that the q-channel is not yet physically calibrated is respected; G1009 does not spend a `Q^{-1}` factor.

## External primary-source audit

Frozen G951 is used as a project theorem. Its only positive literature input was independently current-checked:

Zihao Liu, *Explicit quadratic large sieve inequality*, arXiv:2505.09637v2, last revised 27 Jan 2026; journal reference *Acta Arithmetica* 223(3) (2026), 227--252, DOI `10.4064/aa250722-27-1`; publisher records online publication 19 May 2026. Current arXiv HTML states Heath-Brown's primitive quadratic-character inequality in introduction equation (2), Theorem 1 for odd squarefree moduli, and Corollary 1 for primitive quadratic characters. No withdrawal/correction marker was found on the current arXiv/publisher records.

## Exact repaired starting point

Frozen G886 gives, on a fixed clean repaired `O x O` orbital cell,

`Delta_z = 4 A_z B_z (mod C_z)`,

with odd squarefree clean corridor `(2 A_z B_z,C_z)=1` after coherent cusp recombination. DFI residues `r,r'` are coefficient variables only; they do not move the orbital discriminant. Individual cusp numerators are restricted affine root selectors and cannot be counted as independent full-conductor discriminants before coherent recombination.

Crucial source limitation: G792 deliberately leaves the one-side test operators abstract, and G886 explicitly says the frozen ancestry does not provide a universal physical-variable formula for `(A_z,B_z,C_z)` on every convolution orbit.

## New exact observation A: only a residue class is intrinsic on a general cell

A classical Kloosterman orbit `S(Ak,Bk;C)` depends on `A,B` only modulo `C`. Replacing `A` by `A+tC` or `B` by `B+uC` does not change the orbit, while the ordinary integer `4AB` changes by a multiple of `C`. Therefore the source-independent invariant attached to the orbit is the residue class

`delta_z := 4 A_z B_z in Z/C_z Z`,

not a distinguished ordinary integer.

For a finite family `Z`, a common integer `D` satisfying `D = delta_z (mod C_z)` for all `z` exists iff the generalized CRT compatibility conditions

`delta_z = delta_w (mod gcd(C_z,C_w))`

hold for every pair. If compatible, the solutions form exactly one class modulo

`L_Z = lcm_z C_z`.

Thus the canonical object obtained from congruence data alone is a CRT class in `Z/L_Z Z` (and, over a compatible directed family, a profinite class), not a source-canonical ordinary integer. A least nonnegative/least-absolute representative is block-dependent and changes when the block is enlarged.

## New exact observation B: CRT gluing has a small-lift obstruction

G951-A depends quantitatively on `N_D >= max_h |h^2-D|`. At the top I30 scale `C<=M=P^(2+o(1))`, `H=P^(1+o(1))`. If a common lift has `|D|=P^(rho+o(1))`, then one may take `N_D=O(P^(max(2,rho)+o(1)))`; moreover, if `rho>2`, necessarily `N_D>=P^(rho-o(1))` because `|h|=P^(1+o(1))`. Thus the theorem-facing exponent is `max(2,rho)` absent a separately proved localization. With effective conductor support `E` and even optimistically `mu_D=1`, G951's relative factor against pointwise Cauchy is

`P^(max(2,rho)-1+o(1)) / E`.

A desired `P^(-2 eta)` therefore requires

`E >= P^(max(2,rho)-1+2 eta-o(1))`.

Since `C<=P^(2+o(1))`, one always has `E<=P^(2+o(1))`. Consequently a generic two-conductor CRT lift of natural size `L=C1*C2=P^(4+o(1))` would require `E>=P^(3+2eta-o(1))`, impossible even before weight/fiber losses. This gives an exact analytic reason that arbitrary CRT representatives cannot substitute for a genuine small source-level integer lift.

The obstruction is sharp at the information level: for coprime `C1,C2`, residue pairs are in bijection with `D mod C1*C2`, so congruence data alone can encode representatives anywhere in a complete interval of length `C1*C2`. No `o(C1*C2)` uniform lift-size bound follows without additional arithmetic structure.

## New exact observation C: favorable equal-slope CRT corridor

G886's finite checker contains a synthetic clean coprime pair-orbit corridor

`S(k,k;M1) S(k,k;M2) = S(Uk,Uk;C)`, `C=M1*M2`, `(M1,M2)=1`,

with `U = M2 (mod M1)` and `U = M1 (mod M2)`.

But `M1+M2` satisfies the same two congruences. Hence exactly

`U = M1+M2 (mod C)`.

For positive balanced `M1,M2>2`, `0<M1+M2<C`, so the canonical least positive lift is literally

`U=M1+M2`, and the clean discriminant admits the small ordinary lift

`D = 4(M1+M2)^2`.

This is a genuine new exact algebraic extraction on that corridor, not merely a residue-class statement.

Fiber quantification is also exact. Put `S=M1+M2`, `C=M1M2`. Given `(C,D)` with positive `M_i`, `S=sqrt(D)/2` is fixed and `M1,M2` are the roots of

`X^2-SX+C=0`.

Therefore the ordered map

`(M1,M2) -> (C, 4(M1+M2)^2)`

has fiber size at most 2 (one unordered pair, two possible orders).

However, on a fixed-`D` block, `S` is fixed. In a balanced dyadic interval `M_i ~ P`, the number of possible `M1` is `O(P)`, and `C=M1(S-M1)` is two-to-one under `M1 <-> M2`. Thus the number of distinct conductors on a fixed-`D` block is at most `O(P)`.

This is exactly the critical G951 conductor dimension. Even with perfectly flat weights and `mu_D=1`, `E<=P^(1+o(1))`, whereas any fixed `C^{-eta}=P^{-2eta}` gain requires `E>=P^(1+2eta-o(1))`. Hence this favorable canonical-lift corridor cannot by itself yield any fixed conductor-transverse power.

Moreover, the frozen I30 ancestry does NOT certify that this synthetic equal-slope corridor is a positive-mass actual physical subfamily. G886's checker constructs it as a diagnostic from arbitrary coprime `M1,M2`; G792/G886 explicitly leave the physical convolution-orbit map abstract. Therefore G1009 records this as an exact model/candidate attachment, not as a physical I30 theorem.

## Fiber directions that do NOT help G951

- `r,r'`: exact fiber directions of `(C,delta)` on a fixed repaired cell; they change only the Gauss/product-character coefficient. They cannot be counted as new conductors/discriminants.
- cusp numerator `u`: must be recombined coherently; individual `u` is a restricted affine selector, not an independent quadratic-character row.
- width/character repair labels: generalized source width does not inflate the material conductor. On a fixed coherent orbit they change representation/coefficients, not the theorem-facing `delta` in a way that creates conductor support.
- genuine `d`/orbital/conductor motion: may change `(C,delta)`, but no frozen source-level map or fixed-small-`D` fiber lower bound is known.

## Interim verdict

No large actual I30 physical subfamily satisfying G951's fixed-small-integer-`D` attachment is certified by the frozen repaired orbital map.

The sharp positive result is the exact equal-slope CRT lift `D=4(M1+M2)^2` with fiber <=2 in `(C,D)`, but its fixed-`D` conductor dimension is only `O(P)`, hence G951-critical and powerless even under ideal weights. The sharp general obstruction is that congruence-only gluing gives a block-dependent CRT/profinite class whose generic ordinary lift is too large (`P^4` already for two top coprime conductors) for G951.

Next: encode finite diagnostics, formulate the minimal successor theorem, write self-contained RESULT, then hash/freeze/complete.

## Finite diagnostics

`outputs/G1009/CHECKER.py` uses only the Python standard library and checks:

1. `4AB mod C` is invariant under changing integer representatives of `A,B`;
2. on 832 coprime equal-slope samples, the CRT slope is exactly `U=M1+M2` and hence `D=4(M1+M2)^2`;
3. the ordered `(C,D)` fiber is at most 2 on a finite box;
4. a fixed-`D` (= fixed-sum) dyadic sample has only `O(P)` distinct conductors;
5. clean coprime residue data can force a least-absolute CRT lift arbitrarily close to half the product modulus;
6. the G951 exponent ledger makes a `rho=4` two-conductor generic lift require effective support exponent `>3`, impossible when all conductors are `<=P^2`.

Final output:

```text
PASS residue-class invariance cases= 37696
PASS equal-slope canonical lift cases= 832
PASS (C,D) ordered fiber max= 2
PASS fixed-D support: pairs= 52 distinct conductors= 26 <= O(P)
PASS CRT large-lift witness: L= 1022117 least_abs= 511058 ratio= 0.4999995108192115
PASS exponent ledger: rho=2 requires E exponent 1.06
PASS exponent ledger: rho=4 requires E exponent 3.06 > 2 impossible
G1009 CHECKER PASS
```

Diagnostics support the exact arguments but do not replace them.


## Final freeze

Final RESULT.md SHA-256: `fb30b9da172f7022b6484194eec3b3472e240f220df03d5f80780941d48458a9`.
RESULT.md set read-only after checker/scope/secret validation. No push.


## Durable completion

LWS child `goldbach-g1009-260901` marked `completed` with completion reference `sha256:fb30b9da172f7022b6484194eec3b3472e240f220df03d5f80780941d48458a9`.
Legacy task state: `COMPLETED`.
