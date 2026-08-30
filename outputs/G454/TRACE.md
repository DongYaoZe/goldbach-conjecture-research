# G454 TRACE — unequal M1 short-frequency reciprocal energy audit

Date: 2026-08-30  
Durable child: `goldbach-g454-260830`  
Logical session: `s_dfd77dbf7713f6a8f11f597c`  
Goal-mode run: `r_633bfd336809799a6b6829b7`

## 0. Scope / durable setup

User instruction interpreted from the established Goldbach-child protocol:

- durable task `goldbach-g454-260830`;
- task packet `tasks/G454.md`;
- project writes only in `outputs/G454`;
- preserve `TRACE.md` and `RESULT.md`;
- no Lean/lake;
- no push;
- freeze/hash/scope validate and durable-complete.

Started a fresh Goal-mode Local Shell logical session:

- session id `s_dfd77dbf7713f6a8f11f597c`;
- active run `r_633bfd336809799a6b6829b7`.

Bound the durable child from the LWS repository:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g454-260830 --session-id s_dfd77dbf7713f6a8f11f597c
```

Successful return:

`goldbach-g454-260830 session=s_dfd77dbf7713f6a8f11f597c`.

Created a Goal plan with steps `bind -> read -> research -> write -> complete`.

## 1. Task/protocol read

Read directly:

- `tasks/G454.md`, SHA-256 `2dbbc986d0bda1f2835ec7d03a64502df36588cde02d847ce80a72effcd9842f`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Task extracted:

- attack G419 hostile M1 fiber `u=p t1 t2`;
- keep the true short frequency `H=N^(beta-1/2)`;
- do not repeat failed old FS/BC two-block groupings absent a new joint ingredient;
- test three-factor energy, short-frequency large sieve, incidence/additive energy, hybrid Cayley;
- either delete a nonempty M1 region or isolate the weakest explicit sufficient theorem.

No `outputs/G454` directory existed before this child.

## 2. Project provenance read

Core result:

- `outputs/G419/RESULT.md`, SHA-256 `848855c35743316b7d798ed89da72813144e9eb0230131e71a98c4c9d85bbff7`;
- `outputs/G419/TRACE.md`, SHA-256 `1756b774e6e1606b6d25b56a4fd1be0941816212adcb3650c0d5b1fd764dc4ed`.

M1 geometry / whole-u anatomy:

- `outputs/G407/RESULT.md`, SHA-256 `d2dab4bfe48f6ceb849ae9343f47e07074985bc3668c0f027e3ed6ec991d5506`;
- `synthesis/PARENT_ROUTE_162_certified_selector_compressed_H5_survivor_anatomy.md`, SHA-256 `f59e827ce58928b8c8f1cd55132967beeeed5d185db73386baaccd4cc1757a5d`;
- `synthesis/PARENT_ROUTE_168_merged_global_live_obstruction_map.md`, SHA-256 `61432c9e2a3699c449a54ff4c12de47c996a3eb0988d512795e2cbb6002bd27c`.

Route125 theorem/weight interfaces:

- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`, SHA-256 `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`;
- `outputs/G381/RESULT.md`, SHA-256 `c763b78f0b62417a76e487c764120defce6be0f4d2174adeb76d75fb55ed0af9`;
- `synthesis/PARENT_ROUTE_153_certified_direct_FS_Lemma24_signed_residual.md`, SHA-256 `02dd9b8b361cc7a6b11b870a7dd49bed8679894ae67d02e0a7f67393cfb2a025`;
- `synthesis/PARENT_ROUTE_156_certified_direct_FS_nonprimitive_descent.md`, SHA-256 `6063f27aadf8689e874076f247881931bfc2f5903516e69e480faec722eda0bb`.

One initially guessed Route125 filename did not exist; it was resolved by glob to the actual `PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`. No file mutation occurred.

Adjacent G453/G455 task packets were read only to avoid duplicating neighboring work.

## 3. Exact imported M1 geometry independently rechecked

Use

`Q=N^(1/2)`, `M=N^beta`, `H=M/Q=N^(beta-1/2)`.

Strict M1:

`4/7 < beta < 7/12`.

Definitions:

`a=3 beta-3/2`,
`m_-=2-3 beta`,
`m_+=4 beta-2`,
`b=3/2-2 beta`.

Exact identities checked:

`a+m_-=1/2`,
`b-m_-=beta-1/2`,
`m_+-m_-=7beta-4`.

Hostile G407/G419 three-prime face:

`tau=log_N P in (m_-,m_+)`,
`sigma1=a-epsilon`,
`sigma2=b-tau+epsilon`,
`sigma1+sigma2=beta-tau`.

The physical coefficient is constant:

`kappa(p t1 t2)=(-2)^3=-8`.

## 4. Exact Route125 phase

From the certified Route125 Poisson formula on the primitive layer, the material nonzero phase is

`e_q(N h inverse(u))`.

For `u=p*t1*t2`, exactly

`e_q(N h inverse(p t1 t2))
 = e_q(N (h inverse(t2)) (inverse(p) inverse(t1)))`.

This immediately suggests the new grouping

`(h,t2) | (p,t1)`,

which is not one of G407/G419's old three physical two-block partitions because it keeps the Poisson frequency inside one theorem-facing block.

## 5. Primary/current literature checked during G454

### Shparlinski 2017

Primary arXiv HTML for

Igor E. Shparlinski, *On short products of primes in arithmetic progressions*, arXiv:1705.06087.

Checked Section 5 directly:

- Lemma 5.1: reciprocal product collision count;
- Lemma 5.2: arbitrary-residue-set Vinogradov bilinear inequality
  `|sum_uv phi_u psi_v e_m(a u v)| <= sqrt(Phi Psi m)`;
- Lemma 5.3: multi-prime applications by grouping.

G454 uses only Lemma 5.2 as a source theorem. Its unequal collision bounds are derived internally.

### Blomer--Risager--Shparlinski 2025

Primary arXiv HTML v3 for

Valentin Blomer, Morten S. Risager, Igor E. Shparlinski,
*Triple sums of Kloosterman sums and the discrepancy of modular inverses*, arXiv:2411.17823v3.

Checked Theorem 1.1:

`K(M,N;X) << [MNX+(MN)^(2/3)X^(7/6)](MNX)^o`,

and Theorem 1.3 second moment. Source explicitly notes the second Theorem-1.1 term disappears with smooth modulus weight.

No direct Route125 attachment: after completing a physical variable the Kloosterman parameter contains a modulus-dependent reciprocal of another physical product; the source's Kloosterman integer parameters are not such q-dependent inverse arrays.

### Milićević--Qin--Wu 2025

Primary arXiv full text for

Djordje Milićević, Xinhua Qin, Xiaosheng Wu,
*Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550.

Checked Theorem 1.1 hypotheses and kernel. It is a strong arbitrary-modulus Type-II theorem for `Kl_2(cmn;q)`, with arbitrary interval-supported coefficient sequences.

No direct attachment: Route125 has the incomplete reciprocal phase `e_q(Nh inverse(u))`; completing one physical variable puts modular inverses of the remaining Route factors inside the `Kl_2` argument and produces q-dependent/full-dual coefficient arrays. Reindexing inverse residues destroys the short interval supports required by the theorem.

### Pascadi 2025

Primary arXiv full text for

Alexandru Pascadi,
*Non-abelian amplification and bilinear forms with Kloosterman sums*, arXiv:2511.08445.

Checked the Type-II object in the introduction: arbitrary interval coefficient sequences against complete Kloosterman sums `S(am,n;c)`. The method supplies strong composite-modulus savings, including up to `c^(-1/12)` in favorable cases, but has the same complete-Kloosterman / inverse-support mismatch with Route125.

### Older sources

G419 already independently primary-audited Irving, Bourgain--Garaev, Baker, Fouvry--Shparlinski, Bettin--Chandee, Wright, and Shparlinski 2017. G454 did not re-run their already-failed two-block exponent groupings; the only reuse of Route153 is after a new exact short-frequency resonance collapse changes the theorem-facing family.

A current search also surfaced Baker--Munsch--Shparlinski's additive-energy large sieve for sparse **moduli**; this is not a large sieve for the Route125 reciprocal frequency set and is not used.

## 6. New short-frequency collision lemma

For prime `t,t'~T` and `0<|h|,|h'|<=H`, suppose

`h inverse(t) = h' inverse(t') mod q`.

Multiplying by `tt'` gives

`h t' = h' t mod q`.

In M1 every tiny factor exponent is <=`a+o(1)`, so

`log_N(H*T) <= beta-1/2+a+o(1) = m_+ + o(1) < 1/3+o(1)`.

Since `q~N^(1/2)`, for all large N on fixed cells

`4 H T < q`.

Therefore the congruence lifts to the integer equality

`h t' = h' t`.

If `t!=t'` are primes, this forces `t|h` and `t'|h'`.

Consequently:

- nonresonant pairs `t not| h` map injectively to `h inverse(t) mod q`;
- all cross-t collisions are contained in the explicit resonance `h=k t`.

This is the first genuinely new ingredient relative to G419; complete-h Parseval destroys it.

## 7. Resonance calculation

On `t2|h`, write

`h=k*t2`.

Then exactly

`e_q(N h inverse(p t1 t2)) = e_q(N k inverse(p t1))`.

Set

`X=P*T1=M/T2`,
`K=H/T2=X/Q`,
`xi=log_N X=tau+sigma1`.

The original prefactor is `1/H`. Summing the fixed dyadic `t2` family absolutely costs at most `T2`, so the net normalization is

`T2/H=1/K`,

exactly the Route125 frequency prefactor for the remaining frequency length `K`.

On the hostile face `xi=tau+a-epsilon`.

Test the certified Route153 second FS window at total exponent `xi`:

`4xi-2 < tau < 3/2-2xi`.

The exact gaps are

`d1=2-3tau-4a+4epsilon`,
`d2=3/2-3tau-2a+2epsilon`.

Both decrease with tau. At the worst `tau=m_+`:

`d1=14-24beta+4epsilon
   =24(7/12-beta)+4epsilon >0`,

`d2=21/2-18beta+2epsilon
   =18(7/12-beta)+2epsilon >0`.

Therefore resonance is direct-FS good throughout every fixed strict M1 hostile cell.

An exact rational Python checker sampled 648 hostile interior rational cells and verified:

- all M1 identities;
- `Kexp=tau-m_- -epsilon`;
- `Hexp+sigma2<1/2`;
- both Route153 branch-B inequalities on the resonance;
- source lengths below q.

Tool output included:

`checked hostile interior samples: 648`

and all assertions passed.

## 8. Nonresonant energy calculation

For a smooth tensor mode, define

`A_q(u)=sum_{h,t2 nonres: h*inv(t2)=u} alpha_h gamma_t2`.

Injectivity gives

`sum_u |A_q(u)|^2 << H*T2*N^o(1)`.

Define

`B_q(v)=sum_{p,t1: inv(p*t1)=v} beta_p delta_t1`.

Let `X=P*T1` and `K=X/Q`.

After fixing one product `p2*t12`, a congruent product in the same dyadic range has only `O(1+X/q)` integer possibilities, and each integer has `N^o(1)` divisor representations. Therefore

`sum_v |B_q(v)|^2 << X*(1+X/q)*N^o(1)`.

Apply Shparlinski Lemma 5.2:

`|S_q^nr|
 <= q^(1/2) ||A_q||_2 ||B_q||_2
 << [q*H*T2*X*(1+X/q)]^(1/2) N^o(1)`.

Using

`H=X*T2/Q`, `q~Q`, `M=X*T2`,

this simplifies exactly to

`|S_q^nr| << M*(1+K)^(1/2) N^o(1)`.

Summing Q moduli and restoring H^-1:

`|T_nr| << (Q*M/H)*(1+K)^(1/2) N^o(1)
          = N*(1+K)^(1/2) N^o(1)`.

Thus the complete-Parseval `T2` and `H` defects collapse to one occupancy parameter `K=H/T2`.

## 9. Exact hostile K ledger

On hostile face:

`Xexp=tau+a-epsilon`.

Since `a+m_-=1/2`,

`log_N K = tau-m_- -epsilon`.

Equivalently from `K=H/T2`:

`beta-1/2-(b-tau+epsilon)=tau-m_- -epsilon`.

Maximum unperturbed exponent:

`m_+-m_-=7beta-4<1/12`.

Hence remaining amplitude defect

`sqrt(K)=N^[(tau-m_- -epsilon)/2] < N^(1/24)`.

This is strictly weaker than G419's earlier request to recover a factor comparable to `H=N^(beta-1/2)`.

## 10. Positive-energy no-go

For the `V` residue occupancies `n_v`, Cauchy gives

`sum_v n_v^2 >= (#V)^2/phi(q)`.

On the prime product box `#V=X/log^O(1) N`, so the unavoidable coefficient-uniform positive energy scale includes

`X^2/[q log^O N] = X*K/log^O N`.

Therefore no theorem uniform over the relevant bounded coefficient class can make the positive `V` energy power-smaller than the K occupancy scale.

This is an architecture no-go, not a lower bound for the actual oscillatory sum. The missing theorem must use cancellation before the product multiplicities are squared.

## 11. Weakest sufficient theorem isolated

Let `S_nr` be the q-summed nonresonant unnormalized Route125 material-frequency family. The proven joint Cayley benchmark is

`S_nr << Q*M*sqrt(K)*N^o(1)`.

After the original H^-1 prefactor, to obtain `o(N/log N)` it is enough to prove an arbitrary/fixed-sufficient logarithmic bound

`S_nr <<_A Q*M/log^A N`

for the exact smooth Route125 coefficient class.

This asks for precisely `sqrt(K)` cancellation beyond the joint-energy benchmark, plus the logarithmic budget. Cellwise the new power target is

`N^[(tau-m_- -epsilon)/2]`,

never larger than `N^(1/24-o(1))` in M1.

The theorem may average over q; a fixed-q theorem is not required. It should center/exploit the product-residue occupancy rather than attempt to remove it from a positive second moment.

## 12. Research outcome

Certified/proved in G454:

- exact short-frequency collision rigidity;
- exact resonance/nonresonance decomposition;
- hostile resonance phase collapse;
- resonance lies in certified Route153 branch throughout strict M1 hostile geometry;
- fixed-power resonant subcomponent deletion;
- nonresonant joint Cayley envelope `N sqrt(1+K) N^o`;
- exact `K=N^(tau-m_- -epsilon)` hostile ledger;
- coefficient-uniform positive-energy occupancy no-go;
- new weakest theorem target: q-average removing only `sqrt(K)` beyond the joint benchmark, plus log budget.

Not proved / not claimed:

- a whole fixed-power M1 region deletion;
- actual lower bound of size `N sqrt(K)`;
- a theorem realizing the missing `sqrt(K)` cancellation;
- Goldbach closure.

No Lean/lake command was used. No push was performed.
