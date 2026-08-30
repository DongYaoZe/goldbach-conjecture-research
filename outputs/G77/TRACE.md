# G77 TRACE — hostile audit of derivative/Abel Wu cancellation

Status: analysis complete; completion bookkeeping pending.

Durable logical session: `s_8151cfdf48b57300b800f117`; active run `r_08cdc5340bf372120df076b9`; bound to LWS child `goldbach-g77-260829`.

Constraints observed: this child writes only under `outputs/G77/`; no Lean/lake; no push.

## 1. Inputs read

Read in full:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G77.md`
- `outputs/G54/RESULT.md`, `outputs/G54/TRACE.md`
- `outputs/G57/RESULT.md`, `outputs/G57/TRACE.md`
- `synthesis/PARENT_ROUTE_006_BV_signed_scalar_criterion.md`
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
- `synthesis/PARENT_ROUTE_018_unique_divisor_shell_obstruction.md`
- `synthesis/PARENT_ROUTE_035_canonical_omega4_two_dimensional_upper_sieve.md`
- `synthesis/PARENT_ROUTE_052_dual_modulus_local_prime_detector.md`
- for the moving-`H` and physical/mean interfaces, also Routes011 and 019.

Primary sources independently inspected:

1. Jie Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, arXiv:0709.3764 / Acta Arith. 131 (2008), especially Lemma 2.2 and equations (2.3)–(2.6).
2. Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78) (2026), especially the `S11` switching discussion and equations (26)–(29).

Primary-source facts rechecked rather than inherited from G54:

- Wu Lemma 2.2 has the signed combination
  `3U1+U2-U3-U4+U5+U6-2U7-U8-U9-U10-U11`.
- `U7` is the ordered two-factor term with
  `N^(1/2-3kappa1) <= p1 < p2 < (N/p1)^(1/2)` and residual sieve threshold `p2`.
- `-2U7` is already present in Wu equation (2.3). The displayed four-factor `U10,U11` arise later from the treatment of a different residual term; they are not an exact pointwise Buchstab expansion of `U7`.
- Li specializes `kappa1=1/11.49`, `kappa2=1/6.18`, switches `S11=U7`, and notes that its ordered residual is `P1` or `P2`; the primed Buchstab factors in Li (27) divide the switched variable, not the original complement.

## 2. Pointwise canonical Omega=3 Wu zero

Let a squarefree complement have ordered factors

`m=q1 q2 q3`, `q1<q2<q3`,

in the balanced canonical cell where `q1,q2` are in the `U7` range, both lie in the `U3` singleton range, and `q3>N^(1/3)`.

The local Wu indicators are

- `U1=1`,
- `U2=1`,
- `U3=2`,
- `U7=1`,
- the other displayed terms vanish.

Hence the full point coefficient is exactly

`3+1-2-2=0`.

This part of G54 is correct.

## 3. The zero is not uniform under a native extracted-product cutoff

Introduce a cutoff `T` according to the product of the factors natively extracted in each Wu term. For the same point:

- `U1,U2` have extracted product `1`;
- the two `U3` occurrences have products `q1` and `q2`;
- the `U7` occurrence has product `q1q2`.

The coefficient contributed by terms with extracted product `<=T` is therefore the staircase

- `4` for `1<=T<q1`;
- `3` for `q1<=T<q2`;
- `2` for `q2<=T<q1q2`;
- `0` for `T>=q1q2`.

Equivalently, the high-tail coefficient for extracted product `>T` is

- `-4` before `q1`;
- `-3` between `q1,q2`;
- `-2` between `q2,q1q2`;
- `0` above `q1q2`.

In the Route006 root-adjacent quarter shell, for every fixed `L` and sufficiently large `N`,

`q1,q2 ~ N^(1/4) << alpha=sqrt(N)/(log N)^L < q1q2 ~ sqrt(N)`.

Thus the relevant asymptotic region is exactly the stable interval

`q2 < alpha < q1q2`,

where the full Wu zero has been split into a **low-side coefficient `+2` and a high-side coefficient `-2`**. The canonical `U7` pair survives the high cutoff while the base/singleton compensators do not.

Therefore the statement “the canonical Omega=3 Wu zero is cutoff-uniform in the native extracted-product variable” is refuted pointwise.

## 4. Exact finite Route006 cutoff witness

A dependency-free Python diagnostic, run read-only from the workspace, used

`q1=101`, `q2=103`, `q3=1009`,

`m=101*103*1009=10496627`,

`N=m+3=10496630`.

The reflected value is the prime `3`. With Li/Wu's

`g=1/2-3/11.49=0.2389033942558747...`,

one has

- `N^g = 47.572... < 101 < 103`,
- `103 < N^(1/3)=218.952...`,
- `103 < sqrt(N/101)=322.377...`,
- `1009 > N^(1/3)`.

So this is an exact finite instance of the canonical `Omega=3` `U7/U3` geometry.

For the diagnostic choice `L=1`,

`alpha=sqrt(N)/log N=200.404374...`,

so

`101,103 < alpha < 101*103=10403`,

while `1009>alpha`.

The Route006 high divisors of `m` contribute via `-mu(d)log d`:

- singleton `1009`: `+log 1009`;
- the three pair divisors: negative logs;
- the triple `m`: `+log m`.

Their exact aggregate is

`-log(101*103) = -log 10403 = -9.249849505...`.

Thus even after summing **all Route006 high divisors of this fixed complement**, the derivative logarithm of the canonical quarter-pair survives exactly.

The exact moving triangular endpoint makes the same geometric split visible. For the canonical pair `d=10403`, the complementary modulus is `k=1009` and

`Y_k=N-alpha*k=10294421.986...`,

so the reflected prime `n=3` is included. If instead one tries to use the singleton compensators `d=101` or `103`, their complementary moduli are about `10^5`, and the corresponding `Y_k` are negative; the point is excluded from those high-side orientations.

This is a finite counterexample to any purported pointwise identity asserting that Route006's moving high-divisor cutoff preserves the full Wu `Omega=3` zero.

The finite value `L=1` is only diagnostic. The obstruction is asymptotic for every fixed `L`, because the quarter factors are a fixed power below `alpha` while their product is only a logarithmic factor above it in the root-adjacent transition shell.

## 5. Residual-threshold mismatch

The `U7` condition is not `p1p2>alpha`. It is an ordered-factor condition plus the residual sieve

`S(A_{p1p2};P(Np1),p2)`.

On squarefree coprime support this forces the extracted pair to be the first two ordered prime factors and the remaining cofactor to have no smaller unextracted prime below `p2`.

The Route006 condition `d>alpha` is only a product-size cutoff. The two notions are independent:

- a canonical Wu `U7` pair may satisfy `p1p2<alpha`;
- a Route006 semiprime divisor `d=pr>alpha` may fail to be `U7` because the residual contains a prime `<=r`.

Moreover, the `U3` residual sieve is at the fixed `N^kappa1` threshold, not at `p2`. To assign an `U3` singleton occurrence to the canonical pair product `p1p2`, one must first inspect/extract another ordered prime. That is a new Buchstab refinement, not a consequence of the native `U3` estimate.

One can artificially label every `U1/U2/U3/U7` occurrence of a fixed `Omega=3` point by the same canonical pair `d_*(m)=q1q2`. Then the coefficient remains zero after multiplying by any function of `d_*`, including `1_{d_*>alpha}` or `log d_*`. But this relabeling is exactly the missing nonlocal ordered-factor transport theorem: the published Wu/Li estimates are not formulated for these relabeled pieces.

## 6. Linear-functional obstruction to “differentiate the Wu zero”

For the canonical `Omega=3` point, write the relevant indicator vector as

`v=(U1,U2,U3,U7)=(1,1,2,1)`.

The Wu annihilating functional is

`w=(3,1,-1,-2)`,

so `w.v=0`.

The Route006 canonical semiprime selector is instead a functional supported on the pair coordinate, schematically

`r=(0,0,0,-1)`,

and `r.v=-1` before the logarithmic weight.

Abel summation, differentiation in a cutoff, or multiplication by `log d` does not turn the functional `r` into `w`. To exploit `w.v=0`, one must first transport the `U1/U2/U3` pieces to the same canonical-pair label and the same Route006 physical/centered object. That is the missing theorem.

## 7. Moving-H mismatch

The same point also shows why a fixed Route011 dyadic `H` block cannot see the Wu zero.

For the canonical pair `d=q1q2`, the complementary Route006 modulus is

`k=q3 ~ N^(1/2)`,

so the term lies in a root-adjacent `H~sqrt(N)` block.

For a singleton `d=q1`, the complementary modulus would be

`k=q2q3 ~ N^(3/4)`,

and similarly for `d=q2`. These exceed

`K~sqrt(N)(log N)^L`

for large `N`, so the singleton compensators lie outside the Route006 high-side `k` family entirely. The unextracted/base pieces are still farther away.

Thus `3+1-2-2=0` is cross-hyperbola/cross-scale from the Route006 viewpoint. It is not a within-one-`H` cancellation.

Restoring all divisor shells until the complete convolutional identity appears is not free: Route052 shows that full shell recombination of the localized `Lambda*mu` detector reconstructs `Lambda(m)` and hence the Goldbach convolution itself.

## 8. Centering does not restore the pointwise zero

Route011's **global** block mean `M_H` is zero-free-region small in the root-adjacent range, so one may leave it global, as Route035 does for the canonical `Omega=4` deletion.

But there is no native cellwise centered Wu identity. The `U1/U2/U3/U7` terms live at different extracted-factor scales, progression moduli, and moving endpoints. Centering them separately produces different local main terms and does not preserve the point coefficient zero automatically.

The moving endpoint

`Y_k=N-alpha*k`

is exactly the hyperbolic condition `d>alpha` written in complementary variables. Changing from the pair representation to a singleton representation changes `k` from `q3` to `q2q3` or `q1q3`, so the same physical point can cross from included to excluded. This is the geometric obstruction, not an endpoint-convention error.

Consequently a legitimate transport would have to be performed at the physical signed level before destructive absolute values/Cauchy, while retaining enough information to center the resulting common object afterwards.

## 9. Abel summation: what would actually suffice

Suppose a new ordered-factor transport has already produced, for one root-adjacent block, an **unweighted centered high-side coefficient** `a_H(d)` on `alpha<d<D_H=N/H`. Put

`F_H(T)=sum_{alpha<d<=T} a_H(d)`.

Then discrete Abel summation gives

`sum_{alpha<d<D_H} a_H(d) log d`

`= F_H(D_H^-) log D_H - integral_alpha^D_H F_H(t) dt/t`,

up to the harmless strict-endpoint convention.

It is more revealing to write

`log d = log alpha + log(d/alpha)`.

Then the weighted sum equals

`log alpha * F_H(D_H^-)`

`+ F_H(D_H^-) log(D_H/alpha) - integral_alpha^D_H F_H(t) dt/t`.

In the canonical root-adjacent range, `D_H/alpha` is at most a fixed power of `log N`; hence

`log(D_H/alpha)=O_L(log log N)`.

The natural unweighted reflected-prime scale for the canonical `Omega=3` cell is `N/log^3 N`; multiplying by `log d~(1/2)log N` returns the critical `N/log^2 N` scale.

Therefore a sufficient cutoff-uniform estimate is:

1. **terminal cancellation**
   `F_H(D_H^-)=o(N/log^3 N)`;
2. **uniform prefix control**
   `sup_{alpha<=T<D_H}|F_H(T)|=O(N/log^3 N)`.

Then:

- the dangerous constant-log boundary term is
  `log alpha * o(N/log^3 N)=o(N/log^2 N)`;
- the variable-log endpoint and integral cost only an additional `O(log log N)`, hence
  `O(N loglog N/log^3 N)=o(N/log^2 N)`.

If one wants to sum `J=O_L(log log N)` such `H` blocks by the triangle inequality, a safe per-block formulation divides the right-hand scales by `J`, or else one proves the two estimates after summing the root-adjacent `H` packet before absolute values.

If `D_H/alpha` were polynomial rather than polylogarithmic, Abel would cost `O(log N)` rather than `O(log log N)`, and uniform prefixes would also need a little-o saving at the `N/log^3 N` scale.

An endpoint-only/full-certificate zero is not enough: even the toy sequence `a(d1)=1`, `a(d2)=-1` has total sum zero but logarithmically weighted sum `log(d1/d2)`. Uniform prefix information is the correct derivative hypothesis.

## 10. Decision

The hoped-for mechanism separates into two statements:

- **Calculus statement:** if a genuinely cutoff-uniform unweighted ordered cancellation is available, Abel summation can absorb the `log d` at exactly the required logarithmic budget in the root-adjacent band. This is valid.
- **Mathematical input statement:** the published/full Wu `Omega=3` zero supplies that cutoff-uniform cancellation for Route006. This is false as stated. The native cutoff leaves coefficient `-2`, and the exact Route006 high-divisor lattice leaves `-log(q1q2)`.

Hence Abel summation does not repair the missing Wu-to-Route006 transport. It only converts a **new uniform-in-cutoff transport theorem** into the desired log-weighted estimate.


## 11. Completion record

`RESULT.md` SHA-256:

`7A08C9ED5B27CB5517ADAFEFEF13BCBB3DF7B8DCDA68D81C417E1BCBB25807D9`

Final scoped validation before completion: `outputs/G77/` contains exactly `TRACE.md` and `RESULT.md`; both had zero NUL bytes and zero trailing-whitespace lines. No Lean/lake and no push were run.

LWS durable completion succeeded with:

- child task: `goldbach-g77-260829`
- durable status: `completed`
- legacy state: `COMPLETED`
- generation: `1`
- completion ref: `sha256:7A08C9ED5B27CB5517ADAFEFEF13BCBB3DF7B8DCDA68D81C417E1BCBB25807D9`
