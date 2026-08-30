# G419 TRACE — unequal three-factor reciprocal attack on M1

Date: 2026-08-30
Durable child: `goldbach-g419-260830`
Logical session: `s_954f6b98df33563307c7806e`
Session run: `r_b51409164b190cd2bff3e2fb`

## 0. Scope and discipline

- Read `tasks/G419.md` and `00_RESEARCH_PROTOCOL.md` first.
- Fresh Goal-mode durable session was bound with
  `python -m lws child-bind-session goldbach-g419-260830 --session-id s_954f6b98df33563307c7806e`.
- Project writes are confined to `outputs/G419/`.
- No Lean/lake command was run. No push.
- Goldbach target `N` remains fixed and adversarial throughout.
- G419 is not marked as an independent duplicate, so G407 and the certified parent routes defining M1 were read as required provenance.

## 1. Project sources read independently

Core current project state:
- `outputs/G407/RESULT.md` and `TRACE.md`;
- `synthesis/PARENT_ROUTE_162_certified_selector_compressed_H5_survivor_anatomy.md`;
- `synthesis/PARENT_ROUTE_168_merged_global_live_obstruction_map.md`;
- `synthesis/PARENT_ROUTE_172_wave10_live_obstruction_map.md`;
- `outputs/G365/RESULT.md`;
- `outputs/G381/RESULT.md`;
- `synthesis/PARENT_ROUTE_153_certified_direct_FS_Lemma24_signed_residual.md`;
- `synthesis/PARENT_ROUTE_156_certified_direct_FS_nonprimitive_descent.md`.

Primary sources independently inspected:

1. E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), printed pp. 294--296. Cached project PDF `outputs/G355/sources/fouvry_shparlinski_2011.pdf`. Checked Lemmas 2.3, 2.4, Corollary 2.6, Lemma 2.7.
2. R. C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), Theorem 2, printed p.352. Checked from `outputs/G206/sources/baker_2012.txt`.
3. S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769, Theorem 1 (`thm:boundTri`) and Remark 1, checked directly from `literature/bettin_chandee_1502.00769_source`.
4. T. Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177, Theorem 2.1 (`BCimprovement`), checked directly from `literature/wright_2604.25177_source`.
5. A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372. Child-cached PDF `sources/irving_1301.6372.pdf`, SHA-256 `e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`. Checked Theorems 1.1/1.3, Lemma 2.3, Lemma 3.1.
6. J. Bourgain and M. Z. Garaev, *Sumsets of reciprocals in prime fields and multilinear Kloosterman sums*, arXiv:1211.4184. Child-cached PDF SHA-256 `937f881bd7de4bd5937618543a3516ea876232a1ea87e44f89e16d5fe711474d`. Checked Theorems 7--13, especially general unequal-interval prime-modulus Theorem 13.
7. J. Bourgain and M. Z. Garaev, *Kloosterman sums in residue rings*, arXiv:1309.1124. Child-cached PDF SHA-256 `3746adb39e0a64bdbab19f49596e9623ba943ca505211b95224ed0ca04d8d785`. Checked Theorems 1--3, Corollary 1, general-modulus multilinear Lemma 1, and the prime/almost-prime discussion.
8. I. E. Shparlinski, *On short products of primes in arithmetic progressions*, arXiv:1705.06087. Child-cached PDF SHA-256 `ead3a77cc6080c811b1845f10b0520b06df559788b463161f695db95ff421336`. Checked Section 5, Lemmas 5.1--5.4.

A current literature search on 2026-08-30 found no later literal theorem matching the required general-composite-modulus average, three strongly unequal physical factors, arbitrary/bounded Route125 coefficient class, fixed target, and quantitative saving recorded below. The withdrawn/corrected Dong--Robles--Zeindler v1 result is not used.

## 2. Exact M1 three-factor polytope

Write

`Q=N^(1/2)`, `M=N^beta`, `H=M/Q=N^(beta-1/2)`.

For the certified Route162 M1 anatomy,

`4/7 < beta < 7/12`,

and define

`a = 3 beta - 3/2`,
`m_- = 2 - 3 beta`,
`m_+ = 4 beta - 2`,
`b = 3/2 - 2 beta`.

The middle prime has exponent

`m_- <= tau=log_N p <= m_+`.

If the legal two-tiny residual is written `r=t1*t2`, put

`sigma_i = log_N t_i`.

The exact support polytope is

`P_M1 = { (beta,tau,sigma1,sigma2):
  4/7<beta<7/12,
  m_-<=tau<=m_+,
  sigma1,sigma2>0,
  sigma1+sigma2=beta-tau,
  sigma_i<=a }`.

All three physical factor lengths are below `Q` by a fixed power on strict cells.

G407's robust hostile face is

`sigma1 = a-epsilon`,
`sigma2 = b-tau+epsilon`,

for sufficiently small fixed `epsilon>0`. The identities

`b-m_+ = 7/2-6beta >0`,
`b-m_- = beta-1/2`,

show that `0<sigma2<a` and `0<sigma1<a` on every strict M1 cell.

### Constant coefficient on the hostile face

This fiber is squarefree with exactly three prime factors. Since for a prime `ell`,

`kappa(ell)=(mu*mu)(ell)=-2`,

multiplicativity gives

`kappa(p*t1*t2)=(-2)^3=-8`.

Thus the explicit hostile three-prime fiber has constant arithmetic sign. Any successful theorem on this face cannot be explained as merely recovering hidden oscillation of `kappa`; the required cancellation must come from the reciprocal phase / joint modulus-frequency geometry.

## 3. Exact theorem-facing family

After the already-certified Route125 Poisson and G381 bounded-variation/Abel treatment, a primitive material-frequency block has the schematic form

`T = H^(-1) sum_{q~Q} mu(q) sum_{1<=|h|<<H} c_h
       sum_{p~P} sum_{t1~T1} sum_{t2~T2}
       c(p,t1,t2) e_q(K_q h * inverse(p t1 t2))`,

where

`P=N^tau`, `T_i=N^sigma_i`, `P*T1*T2=M=N^beta`.

The exact analytic weight has bounded variation after the G381 reduction; terminal cutoffs can vary as in the relevant FS source. High Fourier frequencies are arbitrary-power small. The material `h` count and `H^(-1)` Poisson prefactor cancel at power scale only after a theorem has been applied.

The target is `o(N/log N)`, so every proposed theorem must ultimately beat the `N` scale with a fixed margin.

## 4. Higher Cayley moments: exact Irving polytope

Irving Lemma 2.3 proves for every fixed `k`

`sum_{q~Q} J_M^(k)(q) << (Q M^k + M^(2k)) M^epsilon`.

His Lemma 3.1 turns this into a family of q-averaged bilinear reciprocal bounds. If the three physical factors are first compressed into a two-block split with exponents

`x` and `beta-x`,

then after the Route125 frequency/prefactor ledger the two N-exponents from Irving Lemma 3.1 are

`I1_k(beta,x) = 1/2 + beta/2 + x/2 + (1-2x)/(4k)`,

`I2_k(beta,x) = 1/2 + beta - x/(2k)`.

This family completely answers the task's proposed “higher Cayley-energy moments” within the same two-block theorem architecture.

### k=1

`I1_1 = 3/4 + beta/2 >1`

throughout M1. No split can save it.

### k=2

The two strict inequalities are exactly

`m_+ < x < b`.

This is precisely the second old FS Corollary-2.6 branch. Under `x -> beta-x` it becomes the complementary `(a,m_-)` branch. Thus the first higher moment does not enlarge the certified split polygon at all.

On the hostile face, take the grouping `p*t2 | t1`. The larger grouped exponent is

`x=tau+sigma2=b+epsilon`.

Then exactly

`I1_2(beta,b+epsilon)=1+epsilon/4`.

The unperturbed face is critical at `x=b`; the robust hostile perturbation is strictly supercritical.

### k>=3

The formal strict window is

`k(2beta-1) < x < [2k(1-beta)-1]/[2(k-1)]`.

It is nonempty only if

`beta < (2k^2-1)/(2k(2k-1))`.

For `k=3` this threshold is `17/30 < 4/7`, and it decreases thereafter. Therefore every `k>=3` window is empty throughout the entire M1 strip.

Conclusion: arbitrary fixed higher Cayley moments in Irving's published q-average do not create a three-factor M1 region. `k=2` is exactly the old FS wall, not an extension.

## 5. Stronger general-modulus Bourgain--Garaev bilinear grouping

Bourgain--Garaev, *Kloosterman sums in residue rings*, Theorem 3, gives an explicit individual general-modulus bilinear inverse-product bound with arbitrary bounded coefficients and independent moment parameters `k1,k2`.

Let a grouped factor have N-exponent `x`; relative to `q~Q=N^(1/2)` its exponent is `lambda=2x`. For one moment parameter `k`, write

`d_k(lambda)=max((k-1)lambda-1/2, 1/2-k lambda)`.

For a split `x | beta-x`, the theorem saves a q-power

`delta_BG = -(d_k1(2x)+d_k2(2(beta-x)))/(2 k1 k2)`

when the right side is positive.

Because `2beta>1`, at least one grouped q-exponent exceeds `1/2`; any positive choice on that large side must use `k=1`. Optimizing the other side gives the exact continuous envelope

`delta_BG,max(beta)=beta/2-1/6`,

achieved ideally at the split

`x=1/6`, `beta-x`,

with moment pair `(2,1)` (or swapped).

For `k>=3`, the best corresponding envelope is

`delta_k=beta/k - 1/[2(2k-1)]`,

and at `beta=4/7`

`delta_2-delta_k = (k-2)(5k-6)/(21k(2k-1)) >0`.

The difference only grows with beta, so `k=2` is globally optimal on M1.

### Required saving after the q,h ledger

A per-frequency q-average theorem is triangle-restored over the `H` material frequencies and multiplied by `H^(-1)`, so those two factors cancel. The raw q-by-triple mass is

`Q*M = N^(beta+1/2)=N*H`.

Thus a q-power saving must satisfy

`delta_req = log_Q H = 2beta-1`

before there is even an N-scale gain.

But

`delta_req-delta_BG,max = (9beta-5)/6`.

Across strict M1 this lies in

`1/42 < delta_req-delta_BG,max < 1/24`

as a q-exponent, or

`1/84 < deficit_N < 1/48`

as an N-exponent.

This is a stronger negative certificate than simply saying that the three physical factors have no FS-good partition: **even if one grants an arbitrary continuous two-block regrouping at the optimal exponent, the strongest explicit general-modulus Bourgain--Garaev bilinear moment bound still misses the Route125 target by a fixed power.**

## 6. Genuine multilinear Bourgain--Garaev near-miss

The prime-modulus paper *Sumsets of reciprocals in prime fields and multilinear Kloosterman sums* contains the closest literal theorem to the requested unequal three-factor object.

Theorem 13: for prime modulus `p`, arbitrary intervals `I1,...,In`, arbitrary bounded coefficients, and

`|I1|...|In| > p^(1/2+epsilon)`,

the n-linear inverse-product sum has a `p^(-delta)` saving for some `delta=delta(epsilon,n)>0`.

For `n=3`, the M1 hostile product has total size

`P*T1*T2=N^beta=q^(2beta)`,

so its raw length condition is more than satisfied. However this does not attach to G419 for two separate reasons:

1. Route125 averages over the full squarefree/composite `q~Q` family, not prime moduli. Restricting to prime q does not bound the original signed q-family.
2. The theorem asserts an unspecified positive `delta`; after restoring the Route125 q/h normalization, one needs the quantitative inequality `delta>2beta-1`, i.e. a q-saving between `1/7` and `1/6` across M1. The source does not provide such a margin.

The general-modulus Bourgain--Garaev paper imports a powerful multilinear Lemma 1, but it requires a number `k=k(gamma)` of sets satisfying anti-concentration modulo every large divisor. The source gives no literal `k=3` theorem with the required quantitative saving and no theorem averaging the exact Route125 composite q family with these three unequal weighted physical factors. Their published explicit general-modulus theorem directly applicable with arbitrary coefficients is the bilinear Theorem 3 audited above.

Thus Bourgain--Garaev identifies the correct qualitative phenomenon, but not a legal published theorem for the G419 ledger.

## 7. Shparlinski multi-prime sums do not match the unequal cell

Shparlinski 2017 Section 5 studies

`S_k(a;x)=sum_{p1,...,pk<=x} e_m(a inverse(p1...pk))`.

Lemma 5.3 gives useful bounds for `k=2,3,4`, in its displayed form under `x>=m^(1/2)`. These sums have a common prime cutoff and no arbitrary independent coefficient sequences on three unequal dyadic intervals.

The M1 hostile scales are strongly unequal: the middle prime has q-exponent `2tau>1/2`, while both tiny primes are below the square-root threshold and one can be much smaller. One cannot enlarge a complex exponential sum from the restricted tiny ranges to the common middle-prime range by positivity. The displayed theorem is therefore not a legal attachment to the exact M1 weighted family.

## 8. Prime-only nested routes

### Baker Theorem 2

Baker Theorem 2 gives

`sum_{q~Q} max_(a,q)=1 |S_q(a;P)|
 << Q^(11/10)P^(4/5)+Q P^(11/12)`

for `Q^(1/2)<=P<=2Q`.

If one fixes/restores the full residual `t1*t2` positively, G365's exact physical exponents are

`E_B1=beta+11/20-tau/5`,
`E_B2=beta+1/2-tau/12`.

Even the best M1 choice `tau=m_+` leaves

`E_B2 >= beta+1/2-m_+/12 = (2/3)(beta+1) >1`,

with minimum deficit

`E_B2-1=(2beta-1)/3`.

So Baker plus absolute residual restoration is uniformly supercritical.

### Irving Theorem 1.1 on the middle prime

Irving Theorem 1.1 requires `P>=Q^(2/3)`, i.e. `tau>=1/3`. But throughout strict M1

`tau<=m_+=4beta-2<1/3`,

with equality only at the excluded upper endpoint `beta=7/12`. Thus it is not source-legal on any fixed-margin M1 cell.

Irving Theorem 1.3 has no maximum over the numerator and is stronger for a fixed integer numerator, but after fixing `t1,t2` the effective numerator contains `inverse(t1*t2 mod q)` and varies with q. Hence its fixed-a hypothesis cannot be used to avoid residual restoration.

### Nested FS/Baker without an absolute third family

To avoid the fatal positive restoration one must retain the third factor inside a joint mean square or higher moment over the changing numerator. No audited Baker/FS/Irving theorem supplies this exact extra variable. Applying their published max-over-numerator bounds before summing that third family loses precisely the polynomial family that G407 prohibited paying absolutely.

## 9. Bettin--Chandee / Wright and additive reciprocity

Compressing `n=p*t1*t2` into a single coefficient variable gives exactly the old Route125 Bettin--Chandee family. At `A=Q=N^(1/2)` its exponents are

`E1=1/2+19beta/20`,
`E2=7/16+beta`

on the large-M side, already supercritical throughout M1.

Additive reciprocity

`e_q(Kh inverse(n)) = e_n(-Kh inverse(q)) * smooth_phase`

only exchanges which of `q,n` is the reciprocal denominator; the total n-length remains `M` and Bettin--Chandee sees the same compressed arbitrary coefficient. This is the same rank-one orientation phenomenon already quantified earlier in Route125 work, and it does not expose the three factors jointly.

Wright Theorem 2.1 permits a **fixed** denominator factor `R`. Freezing one of `t1,t2` into this role does not average that physical family. Restoring the frozen tiny factor by absolute values returns the same forbidden third-family loss; the theorem contains no signed average over `R`.

Completing modulo q before spectral/Kuznetsov treatment produces modulus-dependent full dual coefficient arrays. The three-factor arithmetic is lost under the completion/Cauchy norm, returning the critical product-residue energy architecture rather than a subcritical new theorem.

## 10. Cauchy in one tiny factor: exact missing energy theorem

This is the most useful positive target extracted by G419.

Take `t2` to be the smaller hostile tiny factor, with

`T2=N^sigma2`,
`X=P*T1=N^(beta-sigma2)`.

Define the short-frequency three-factor energy

`E3 = sum_{q~Q} sum_{1<=|h|<<H} sum_{t2~T2}
      | sum_{p~P,t1~T1} c_{p,t1}
        e_q(K_q h inverse(p t1 t2)) |^2`.

Global Cauchy gives exactly

`|T| <= H^(-1) (Q H T2)^(1/2) E3^(1/2) N^o(1)`.

Therefore the sufficient fixed-power theorem is

`E3 << N^(1+beta-sigma2-2delta)`

for some fixed `delta>0` on the cell.

This is the weakest clean energy target found here. It is notably **weaker than demanding diagonal-scale product energy**.

### What complete-h Parseval gives

For fixed `(q,t2)`, complete the h-sum to all residues. If `B_q(s)` is the coefficient of the product residue `p*t1=s mod q`, divisor multiplicity gives

`sum_s |B_q(s)|^2 << (X+X^2/Q)N^o(1)`.

Complete additive Parseval therefore yields only

`E3 << N^o(1) [ Q^2 M + Q T2 X^2 ]`

or, in N-exponents,

`E3 << N^o(1) [ N^(1+beta) + N^(1/2+2beta-sigma2) ]`.

The sufficient target exponent is

`1+beta-sigma2`.

Hence the two complete-Parseval terms miss it by the exact factors

`N^sigma2 = T2`

and

`N^(beta-1/2) = H`,

respectively.

On G407's hostile face, before the small robustness perturbation,

`0<sigma2=b-tau<=beta-1/2`.

Thus the genuinely new theorem need only recover, at worst, about the short-frequency factor `H` beyond complete-frequency Parseval; it does **not** need a fantastical full square-root saving in the whole M1 product mass.

For comparison, an ideal diagonal-size energy `Q H M=N^(2beta)` is much smaller than the sufficient threshold because

`(1+beta-sigma2)-2beta = 1-beta-sigma2 >0`

on M1. So the target permits substantial off-diagonal mass.

### Equivalent direct three-factor theorem target

Before Cauchy, a direct theorem could instead prove

`sum_{q~Q} | sum_{h~H} c_h sum_{p,t1,t2} c_{p,t1,t2}
              e_q(K_q h inverse(p t1 t2)) |
 << Q M N^(-delta)`.

The trivial left side has size `Q H M`; the theorem therefore needs to save one full factor `H=N^(beta-1/2)` (plus a fixed margin). After the Poisson prefactor `H^(-1)`, this gives `N^(1-delta)` because `Q M/H=Q^2=N`.

This target naturally exploits all three physical factors and the short h family before positive compression.

## 11. Why “signed kappa energy” is not the right minimal wording

On the explicit hostile prime triple `kappa=-8` is constant. Therefore a proposed theorem whose only source of sub-diagonal behavior is cancellation of the `kappa` signs cannot treat this face.

The useful missing theorem should instead be described as a **three-factor reciprocal-phase / short-frequency energy estimate**, uniform for bounded prime/dyadic coefficients and compatible with the exact Route125 BV weight class. It may use arithmetic structure of primes and reciprocal products, but it cannot rely on kappa changing sign on the hostile fiber.

## 12. Fixed N and nonprimitive descent

The primitive phase has numerator `K_q h`, with fixed adversarial N contained in `K_q`; q-averaged max-over-primitive-numerator theorems are therefore pointwise in N.

For a nonprimitive material frequency define exactly

`D=(K_q h,q)`, `q=D q'`, `K_q h=D a'`.

Then

`e_q(K_q h inverse(u)) = e_{q'}(a' inverse(u))`, `(a',q')=1`.

As in certified Route156, this algebra is performed **after** the original Poisson formula: the physical `P,T1,T2,H` and the original `H^(-1)` prefactor do not shrink merely because q descends. Exact D-values form only a divisor family.

G419's obstruction already occurs on the primitive layer, so descent cannot rescue any of the negative theorem attachments above. A future positive three-factor theorem must either be stable under replacing `Q` by `Q/D` with the original frequency ledger retained, or be supplemented by a Route156-style large-D absolute argument.

## 13. Exact checker

`outputs/G419/checker.py` uses exact rational arithmetic and verifies:

- the complete M1 ordering and hostile-face legality;
- `kappa=-8` is the relevant squarefree three-prime coefficient fact (used analytically; the checker focuses on exponents);
- Irving `k=1` fatal term;
- Irving `k=2` window exactly `(m_+,b)`;
- Irving `k>=3` formal windows empty throughout M1;
- hostile `b+epsilon` face gives `I1_2=1+epsilon/4`;
- exact Bourgain--Garaev general-modulus bilinear optimum `beta/2-1/6`;
- its q-exponent deficit from the required `2beta-1` lies between `1/42` and `1/24`;
- nested Baker's best second term remains above one;
- Irving prime Theorem 1.1 source range misses strict M1;
- the Cauchy-in-t2 complete-Parseval energy excesses are exactly `sigma2` and `beta-1/2`.

Current checker output:

```text
G419 exact rational cells checked: 462
Irving k=2 = old FS window; k>=3 empty in M1: PASS
Best explicit general-modulus BG bilinear saving misses by q^(1/42..1/24): PASS
Hostile three-prime face and short-frequency energy ledger: PASS
```

## 14. Research classification

- M1 unequal three-factor exponent polytope: **PROVED EXACT GEOMETRY**.
- constant `kappa=-8` on explicit hostile squarefree three-prime fiber: **PROVED ELEMENTARY FACT**.
- Irving arbitrary fixed higher Cayley moments enlarge FS split geometry: **NO; k=2 equals old FS, k>=3 empty in M1**.
- Bourgain--Garaev explicit general-modulus bilinear grouping crosses the Route125 normalization: **NO; optimal fixed-power deficit quantified**.
- Bourgain--Garaev prime-modulus Theorem 13 is a qualitative three-factor analogue: **YES NEAR-MISS, but wrong modulus family and no sufficient quantitative delta stated**.
- Shparlinski displayed multi-prime theorem matches unequal weighted M1: **NO**.
- Baker / Irving prime nested route with third family restored: **NO**.
- BC/Wright after product compression exposes all three factors: **NO**.
- ordinary complete-h Parseval after Cauchy in one tiny factor: **NO; misses by T2 and H**.
- a weaker-than-diagonal short-frequency three-factor energy threshold sufficient for M1: **PROVED REDUCTION / OPEN THEOREM TARGET**.
- nonempty whole-M1 `(beta,tau)` deletion by audited published theorems: **NONE FOUND**.
- G407 cap `gamma<7/2-6beta` improved by these methods: **NO**.
- complete M1: **OPEN**.
- Goldbach conjecture: **OPEN**.
