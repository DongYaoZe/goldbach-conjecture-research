# G993 TRACE

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g993-260901`
Logical session: `s_a87d65cb94f0083c34623ffd`

## 1. Task and protocol

Read:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G993.md`, SHA-256 `aaa22e70a62efecf946b6b8f586fd90949a971acd12685d9b322e77010382a7f`.

Objective: take the exact high-Omega factor blocks from the physical squarefree M2 conductor and test the strongest audited arbitrary-modulus multilinear reciprocal interface, including the `gamma*k` volume condition, divisor anti-concentration, one-count, coefficient chronology, and final physical restoration. A real deletion was to be recorded if justified; otherwise the sharp parameter failure and minimal successor theorem were required.

The task is not STRICT BLIND. One fixed adversarial sufficiently large even target `N` is retained throughout. No Lean/lake and no push were used. All G993 writes are under `outputs/G993`.

## 2. Durable setup and dependency gate

Started logical session `s_a87d65cb94f0083c34623ffd`, created a Goal plan, and bound it to the authoritative Wave37 durable child

`goldbach-g993-260901`.

Positive project inputs were freeze/hash checked. The following are read-only with matching sidecars:

- G794 `b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45`;
- G867 `352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0`;
- G868 `215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a`;
- G872 `b72d161ab844a16c0d30c5838055d181b6ffc6b73acbba1b974926d2b5a24876`;
- G926 `38a68e2fd3161a88b6a3f11a679bcd53ec6da307a6470744bd7badddf8fc397f`;
- G986 `6aa667726e660e526e0b575c84d3d49a1611d2c7133cfe0c3bf900d20c3bc7d1`.

G985 existed but was writable and had no `RESULT.sha256`; it was treated only as a navigation lead and is excluded from every positive final inference. Wave37 siblings G987/G988/G990/G991/G992 had no final RESULT when checked; G989 was writable/no sidecar. None is used positively.

## 3. Exact physical starting packet

From frozen G794/G867/G868, the hard top divisor is `d=r`. On a legal separated pre-`h`-Poisson cell the local reciprocal packet has the form

`sum_{h~H} a_h sum_{p1,p2~P} b1(p1)b2(p2) e_r(C h inverse(p1 p2))`,

with

`P=Q^beta`, `H=Q^(2 beta-1)`, `P^2=QH`, `4/7<beta<7/12`,

and squarefree near-primitive conductor `r~Q/s` for a polylogarithmic inducing lift `s`. The exact top cross-level coefficient before conductor positivity is `mu(r)`. Root-number/kappa/localizer/lift data remain linear coefficients until the theorem/norm stage certified by the frozen inputs.

The exact G794 primitive-character contraction was also re-read directly. On squarefree `r` it produces the coherent divisor kernel

`mu(r) sum_{d|r} phi(r/d)^(-1) e_d(overline(r/d) * inverse(u))`,

with exact total divisor coefficient mass `r/phi(r)`; on the top divisor `d=r` this reduces to the physical reciprocal phase modulo `r`.

## 4. Additive reciprocity and factor-block coordinate

For `(r,u)=1`, exact additive reciprocity gives

`e_r(A inverse(u)) = e(A/(ru)) e_u(-A inverse(r))`.

Here the physical composite modulus is

`u=s p1 p2 ~ P^2 = Q^(2 beta+o(1))`.

Thus the signed conductor variable becomes a reciprocal variable modulo `u`. If a one-count factorization

`r=x1 ... xk * r0`

is frozen with all factors units modulo `u`, then

`inverse(r) = inverse(r0) inverse(x1)...inverse(xk) (mod u)`.

Consequently the arithmetic phase is exactly of Bourgain product form in the inverse block variables, with the remaining factors folded into the unit frequency.

The diagnostic checker verifies additive reciprocity on 2151 finite coprime cases.

## 5. Primary-source audit

Direct source downloaded into the child output:

- `outputs/G993/sources/bourgain_garaev_1309.1124.pdf`, SHA-256 `3746adb39e0a64bdbab19f49596e9623ba943ca505211b95224ed0ca04d8d785`;
- extracted text `outputs/G993/sources/bourgain_garaev_1309.1124.txt`, SHA-256 `f6b8e7ae4b6253b77f2c00a46d6f4f21cdba5f31ae4c27d93cd96beec3500270`.

Bibliography: J. Bourgain and M. Z. Garaev, *Kloosterman sums in residue rings*, Acta Arith. 164 (2014), 43-64, DOI `10.4064/aa164-1-4`, arXiv:1309.1124.

The current IMPAN publisher record was checked on 2026-09-01 and continues to list the ordinary published article and free full text. A contemporaneous search located no correction, withdrawal, corrigendum, or retraction notice for this article. This status check is bibliographic only; every positive theorem hypothesis was read in the primary paper itself.

The paper states Bourgain's arbitrary-modulus multilinear lemma: for every fixed `gamma>0` there exist `epsilon(gamma)>0`, `tau(gamma)>0` and integer `k(gamma)` such that sets `A_i subset Z_q` satisfying

- `|A_i|>q^gamma`;
- for every divisor `q1|q` with `q1>q^epsilon`, every residue fiber has size `<q1^(-gamma)|A_i|`;

obey a relative `q^(-tau)` product-phase bound. The printed theorem is existential in `k(gamma)` and `tau(gamma)`.

The same paper also gives an explicit arbitrary-weight bilinear reciprocal/Kloosterman theorem; this was used as a numerical fallback/control, not as a claimed M2 solution.

## 6. Hypothesis audit

### 6.1 Inversion and quotient fibers

If `A` consists of units modulo `u`, inversion is a bijection modulo every divisor `q1|u`. Hence for every residue `xi`, the fiber count of `A^{-1}` modulo `q1` equals the fiber count of `A` at the inverse residue. The Bourgain divisor anti-concentration condition is therefore invariant under the reciprocal change of variables.

### 6.2 Dense positive-power interval blocks

Suppose a physical block lies in an interval of length `R_i=u^(theta_i+o(1))` and has cardinality at least `R_i L^{-C}`. In a fixed residue class modulo `q1`, a raw interval has at most `R_i/q1+1` points. Therefore, when `theta_i>gamma` with fixed margin and `q1>u^epsilon`, the desired inequality

`fiber < q1^(-gamma)|A_i|`

holds for large `u` after the harmless polylogarithmic density loss. Thus quotient anti-concentration is not the principal obstruction once genuinely dense positive-power blocks exist.

### 6.3 Volume condition

If there are `k=k(gamma)` theorem blocks, each of cardinality `>u^gamma`, and a one-count physical block construction has a fixed exponent cushion `eta>0`, their physical multiplicative volume requires

`u^((gamma+eta)k) <~ Q`.

Since `u=Q^(2 beta+o(1))`, the necessary condition is

`k(gamma)(gamma+eta) < 1/(2 beta)`.

At the hostile upper M2 edge this is

`k(gamma)(gamma+eta)<6/7`.

The primary lemma does not state a quantitative relation `gamma -> k(gamma)` from which this can be verified. High `Omega(r)` alone also does not construct theorem-selected many positive-power Cartesian blocks with one-count; factor count is not factor entropy.

### 6.4 Coefficients and one-count

The Bourgain product lemma is a Cartesian set theorem. A physical decomposition must therefore be one-count, or have a rigorously bounded representation number absorbed before the theorem. One cannot freely replace the actual squarefree conductor family by all tuples of block elements and later restore permutations/factorizations as if they were new physical states.

Likewise, a coefficient depending jointly on the entire factor tuple cannot simply be inserted into the unweighted set theorem. The frozen Route125 separated tensor interface does provide bounded one-variable `h,p1,p2` coefficients on a fixed cell, but no frozen theorem proves that an unrestricted high-Omega conductor factorization yields the required fully Cartesian block coefficient. This is an independent theorem-interface obligation, not automatic algebra.

## 7. Restoration wall

This is the strongest G993 negative certificate.

Grant optimistically that the factor-block construction, one-count, all divisor anti-concentration, and coefficient interface have already succeeded, and that for each fixed physical `u=s p1 p2` Bourgain gives a relative pointwise saving `u^(-tau)` in the conductor reciprocal sum of length `Q`.

Restoring the two physical prime variables by their actual prime density and the inherited `H^-1`/Route125 normalization leaves, relative to the final `N/L=Q^2/L` boundary, an extra physical material factor

`H u^(-tau)`.

Write

`Q=u^rho`, `rho=1/(2 beta)`.

Because `H=Q^(2 beta-1)=u^(1-rho)`, a pointwise theorem can beat the physical restoration only if

`tau > 1-rho = 1-1/(2 beta)`.

Across M2:

- as `beta` approaches `4/7`, the threshold approaches `1/8`;
- at `beta=7/12`, the threshold is `1/7`.

Hence a nonempty open M2 deletion interval requires at least some certified `tau>1/8`; uniform full-strip deletion requires `tau>1/7`. The printed multilinear lemma says only `tau(gamma)>0`, so no nonempty M2 beta-range follows even after granting all combinatorial hypotheses for free.

This parameter failure is stronger than merely saying that `k(gamma)` is unquantified.

## 8. Explicit bilinear fallback

The primary Bourgain-Garaev arbitrary-weight bilinear theorem was specialized to balanced block lengths `N1=N2=u^theta`, with total physical conductor volume fixing `2 theta=rho`.

The optimized theorem factor gives relative exponent

`delta_B=(1-rho)/8`.

Therefore:

- at `beta=4/7`, `rho=7/8`, so `delta_B=1/64`;
- at `beta=7/12`, `rho=6/7`, so `delta_B=1/56`.

But physical restoration needs `1-rho`, respectively `1/8` and `1/7`. The explicit arbitrary-weight bilinear theorem is therefore exactly a factor eight short in exponent at every balanced M2 point. It is a valid primary-source attachment but does not delete M2.

## 9. Diagnostic checker

Created `outputs/G993/CHECKER.py`. Recorded output:

```text
beta=4/7 rho=7/8
beta=7/12 rho=6/7
uniform_BG_volume_requires=(gamma+eta)*k<6/7 PASS
inverse_map_preserves_divisor_fibers=PASS
additive_reciprocity=PASS 2151
dense_interval_anti_concentration_exponent_test=PASS
balanced_bilinear_rho=7/8 theta=7/16 saving_exponent=1/64
balanced_bilinear_rho=6/7 theta=3/7 saving_exponent=1/56
checks=PASS (diagnostic only)
```

The checker validates algebra and exponent bookkeeping only; it is not an infinite analytic cancellation proof.

## 10. Final mathematical classification

Positive structural facts:

1. exact reciprocity turns conductor factor blocks into a Bourgain-compatible inverse product phase modulo the physical composite modulus;
2. inversion preserves quotient-fiber anti-concentration exactly;
3. dense fixed-positive-power interval blocks satisfy the quotient anti-concentration condition with fixed exponent margin;
4. the primary arbitrary-weight bilinear theorem attaches literally and gives a quantified but insufficient exponent.

Sharp failures:

1. no certified `gamma -> k(gamma)` relation verifies the necessary volume inequality on the physical high-Omega family;
2. high factor count does not itself prove one-count positive-power Cartesian factor entropy;
3. arbitrary joint physical coefficients are not automatically accepted by the unweighted multilinear set theorem;
4. most decisively, the existential `tau(gamma)>0` is too unquantified to pay the physical `H` restoration, which requires `tau>1/8` for any open M2 range and `tau>1/7` uniformly;
5. the explicit arbitrary-weight balanced bilinear substitute supplies only one eighth of the needed exponent.

Minimal successor: a one-count factor-entropy theorem plus a joint/varying-semiprime-modulus reciprocal estimate which couples the block cancellation to the physical `h,p1,p2` energy before positivity, with a quantitatively certified saving exceeding the restoration threshold (or a vector/matrix normalization that removes the standalone `H` debit).

M2 remains OPEN. Binary Goldbach remains OPEN.

## 11. Finalization

Final acceptance checks on 2026-09-01:

- `python outputs/G993/CHECKER.py`: PASS;
- UTF-8 text-integrity scan on RESULT/TRACE: no control characters or replacement/mojibake markers;
- scoped `git status --short -- outputs/G993`: only `?? outputs/G993/`;
- scoped `git diff --check -- outputs/G993`: clean;
- Local Shell secret scan over `outputs/G993/**/*`: zero findings;
- semantic guardrails retain `M2 remains OPEN`, `Goldbach remains OPEN`, `tau>1/8`, and `tau>1/7`;
- `RESULT.md` frozen read-only;
- final `RESULT.md` SHA-256: `bdbc5be6ba6df43e21742e633063f0a23b262a8be545bc2e79c05b9024631210`;
- `RESULT.sha256` written with the same hash.

No Lean/lake was used. No push was performed. All G993 writes stayed under `outputs/G993`.
