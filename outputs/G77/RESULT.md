# G77 RESULT — Abel summation is viable only after a new cutoff-uniform Wu transport; native Wu cancellation fails at the Route006 boundary

**Status: refutation of the proposed automatic cutoff/Abel mechanism; conditional positive Abel lemma; Goldbach remains open.**

No Lean/lake compilation was run. No push was performed. This child wrote only under `outputs/G77/`.

## 1. Executive verdict

The full Wu signed certificate really does annihilate the canonical balanced `Omega=3` point:

`3U1+U2-U3-2U7 = 3+1-2-2 = 0`.

But this zero is **not cutoff-uniform in the factor scale relevant to Route006**. At the root-adjacent hyperbola

`alpha=sqrt(N)/(log N)^L`,

with ordered factors

`q1,q2~N^(1/4)`, `q3~N^(1/2)`,

one has asymptotically

`q1,q2 < alpha < q1q2`.

The Route006 high side therefore retains the canonical pair `q1q2` while the Wu base/singleton terms that cancel it lie below the cutoff or outside the complementary-modulus range. Under the native extracted-product cutoff, the full coefficient zero splits into

`low side = +2`, `high side = -2`.

Even worse for a derivative argument, the exact Route006 high-divisor sum over the same squarefree `Omega=3` complement does not erase the logarithm. It equals

`-log(q1q2)`

in the critical geometry. A finite exact example is given below.

Therefore the proposal

> first use Wu's canonical `Omega=3` cancellation uniformly up to a cutoff, then recover `log d` by Abel/partial summation

fails at its first premise if “Wu cancellation” means the published/native Wu terms.

There is, however, a precise conditional statement that survives the audit. If one proves a **new ordered-factor transport theorem** producing uniform prefix cancellation for the actual Route006 high-side centered object at the unweighted `N/log^3 N` scale, then Abel summation costs only `log log N` across the root-adjacent polylogarithmic shell and recovers the desired `o(N/log^2 N)` weighted bound. So Abel is sound bookkeeping; it is not the missing theorem.

## 2. Primary-source checkpoint

Wu's Lemma 2.2 has the signed combination

`3U1+U2-U3-U4+U5+U6-2U7-U8-U9-U10-U11`.

The critical `U7` term extracts an ordered pair

`N^(1/2-3kappa1) <= p1<p2<(N/p1)^(1/2)`

and sieves the residual cofactor below `p2`. The coefficient `-2U7` is already present before the later four-factor terms `U10,U11` are introduced. Thus `U10/U11` are not pointwise compensators for the quarter-size `U7` pair.

Li's 2026 treatment specializes Wu's parameters to

`kappa1=1/11.49`, `kappa2=1/6.18`,

switches the corresponding `S11=U7`, and notes that the ordered residual is prime or `P2`. His later primed Buchstab factors divide the **switched Goldbach-side variable**, not the original complement. Li then estimates `S11` separately. That procedure does not retain the local `3+1-2-2` zero as a cutoff-uniform error cancellation.

These primary-source checks agree with G54 but are independently reverified here.

## 3. Exact pointwise cutoff failure

Fix a squarefree canonical `Omega=3` complement

`m=q1 q2 q3`, `q1<q2<q3`,

with `q1,q2` in the balanced `U7` region and `q3>N^(1/3)`. Its relevant Wu indicators are

`(U1,U2,U3,U7)=(1,1,2,1)`.

Hence the full coefficient is zero.

Now truncate the certificate according to the product natively extracted by each term. The extraction scales are

- `1` for `U1,U2`;
- `q1` and `q2` for the two `U3` occurrences;
- `q1q2` for `U7`.

The coefficient of the prefix with extracted product `<=T` is therefore

| cutoff range | prefix coefficient |
|---|---:|
| `1<=T<q1` | `4` |
| `q1<=T<q2` | `3` |
| `q2<=T<q1q2` | `2` |
| `T>=q1q2` | `0` |

Equivalently, in the critical interval

`q2<T<q1q2`,

the **high-tail coefficient is `-2`**, not zero.

For Route006,

`T=alpha=sqrt(N)/(log N)^L`.

On the root-adjacent quarter shell, `q1,q2=N^(1/4+o(1))` whereas `q1q2=N^(1/2+o(1))`. For every fixed `L`, the transition region relevant to a high divisor has

`q1,q2 < alpha < q1q2`

with an asymptotically stable power separation on the singleton side. Hence the boundary defect is not a finite-size curiosity.

This directly refutes any claimed identity of the form

> “the canonical Wu `Omega=3` zero remains zero after imposing the Route006 high-divisor cutoff on the native extracted factors.”

## 4. Exact Route006 finite counterexample

Take

`q1=101`, `q2=103`, `q3=1009`,

`m=10496627`, `N=m+3=10496630`.

The reflected value `N-m=3` is prime. With

`g=1/2-3/11.49=0.238903394...`,

we have

`N^g=47.572... <101<103<N^(1/3)=218.952...`,

and

`103<sqrt(N/101)=322.377...`,

while `1009>N^(1/3)`. Thus the point lies exactly in the intended ordered `Omega=3` Wu geometry.

For the diagnostic cutoff `L=1`,

`alpha=sqrt(N)/log N=200.404...`,

so

`101,103<alpha<101*103=10403`.

Summing the Route006 coefficient `-mu(d)log d` over **all high divisors `d|m`, `d>alpha`** gives exactly

`-log(10403)=-log(q1q2)`.

The moving triangular endpoint confirms the split. For the canonical pair `d=q1q2`, the complementary modulus is `k=q3=1009` and the reflected prime `3` lies below

`Y_k=N-alpha*k`.

For the singleton representations `d=q1` or `q2`, the complementary modulus is about `N^(3/4)`; the corresponding moving endpoint is already negative in this example, so those representations are absent from the high side.

This finite calculation is diagnostic rather than an asymptotic proof, but the same scale separation persists for every fixed `L` in the quarter/half configuration.

## 5. Why the Wu residual condition does not match `d>alpha`

Wu `U7` is an **ordered residual-roughness condition**, not a size condition on the product `p1p2`.

On squarefree coprime support, its residual sieve forces `p1,p2` to be the first two ordered prime factors. Route006 instead sums every squarefree high divisor `d>alpha`.

Consequently:

1. a genuine canonical `U7` pair can lie below `alpha`;
2. a Route006 semiprime divisor `d=pr>alpha` can fail to be a `U7` pair because the residual contains a smaller prime;
3. `U3` is sieved at the fixed `N^kappa1` threshold, not at the second ordered prime `p2`.

Thus a cutoff-uniform cancellation cannot be obtained by simply placing the same `1_{d>alpha}` on the published Wu terms. The terms do not carry a common `d` variable.

There is one algebraic escape, but it only restates the missing work. For each complete squarefree point, define the canonical label

`d_*(m)=q1q2`

and attach this same label to the `U1,U2,U3,U7` occurrences. Then the point coefficient remains zero after multiplication by **any** function of `d_*`, including `1_{d_*>alpha}` and `log d_*`.

That relabeling is not the published Wu decomposition. Producing analytically estimable relabeled terms requires exposing the ordered second prime inside `U1/U2/U3` and transporting all four pieces to one common Route006 physical/centered functional. This is exactly a new ordered pre-Cauchy transport theorem.

## 6. Why Abel cannot manufacture the missing functional identity

At the canonical point, write

`v=(U1,U2,U3,U7)=(1,1,2,1)`.

Wu uses the annihilator

`w=(3,1,-1,-2)`,

for which `w.v=0`.

The Route006 canonical semiprime high-divisor functional instead selects the pair coordinate, schematically

`r=(0,0,0,-1)`,

so `r.v=-1` before weighting by `log(q1q2)`.

Partial summation can change a scalar **weight as the cutoff moves**. It cannot change the underlying linear functional from `r` to `w`. Therefore “differentiate the Wu identity” is invalid unless a prior transport has put all compensating Wu terms into the same cutoff variable and the same centered physical object.

## 7. Moving `H` makes the failure structural

For the canonical pair `d=q1q2`, Route006's complementary modulus is

`k=q3~sqrt(N)`.

So the dangerous pair lies in a root-adjacent dyadic block `H~sqrt(N)`.

For a singleton compensator `d=q1`, the complementary divisor would be

`k=q2q3~N^(3/4)`,

and similarly for `d=q2`. These exceed the global Route006 limit

`K~sqrt(N)(log N)^L`

for sufficiently large `N`.

Hence a fixed root-adjacent `H` block contains the `U7`-type pair but not its `U3` singleton compensators. The full Wu zero is intrinsically **cross-hyperbola/cross-scale** from Route006's viewpoint.

One cannot repair this by freely recombining every divisor shell: Route052's exact convolutional identity shows that sufficiently complete shell recombination reconstructs `Lambda(m)` and hence the original Goldbach convolution. That is a circularity boundary, not a cancellation theorem.

## 8. Centering does not cure the mismatch

The Route011 global block mean is extremely small in the root-adjacent range by the Huang–Li initial-sum cancellation, so it may be retained globally. But there is no reason for separately centered `U1/U2/U3/U7` subterms to inherit the pointwise Wu zero: they have different extracted moduli and different moving endpoints.

Indeed, the moving endpoint

`Y_k=N-alpha*k`

is exactly the condition `d>alpha` in complementary variables. Replacing the pair representation by a singleton representation changes `k` by a factor of about `N^(1/4)`, and the same physical point can move from inside the triangle to outside it. The finite example above exhibits this explicitly.

Thus the useful cancellation, if it exists, must be organized on the **physical signed object before centering/absolute values**, and only afterwards compared with a common main term.

## 9. The minimal uniform-in-cutoff estimate that would make Abel work

Assume a new transport theorem has produced, in one root-adjacent `H` block, an unweighted centered ordered high-side coefficient `a_H(d)` for

`alpha<d<D_H=N/H`.

Define the prefix function

`F_H(T)=sum_{alpha<d<=T} a_H(d)`.

Abel summation gives

`sum a_H(d) log d`

`= F_H(D_H^-) log D_H - integral_alpha^D_H F_H(t) dt/t`.

Writing `log d=log alpha+log(d/alpha)` isolates the dangerous boundary term:

`log alpha * F_H(D_H^-)`

plus a variable-log term whose total variation is

`log(D_H/alpha)`.

In the root-adjacent band, `D_H/alpha` is only polylogarithmic, so

`log(D_H/alpha)=O_L(log log N)`.

The unweighted canonical `Omega=3` reflected-prime scale is `N/log^3 N`. Therefore the following are sufficient:

\[
\boxed{F_H(D_H^-)=o(N/\log^3 N)}
\]

and

\[
\boxed{\sup_{\alpha\le T<D_H}|F_H(T)|=O(N/\log^3 N).}
\]

Then the constant-log boundary contributes

`o(N/log^2 N)`,

and the variable-log Abel contribution is at most

`O(N loglog N/log^3 N)=o(N/log^2 N)`.

If `J=O_L(log log N)` root-adjacent dyadic `H` blocks are summed by absolute values, one should divide these per-block scales by `J`, or prove the estimates for the signed `H` packet before taking absolute values.

This displays the exact log budget:

- **no extra full logarithm is needed in every prefix** in the root-adjacent polylog shell;
- but the **terminal unweighted total must already have a little-o cancellation** at scale `N/log^3 N` so that multiplication by `log alpha~(1/2)log N` is safe;
- an endpoint/full-certificate identity alone is insufficient without prefix control.

For example, the two-point sequence `a(d1)=1`, `a(d2)=-1` has total zero but logarithmically weighted sum `log(d1/d2)`. This is the elementary reason Abel requires a uniform cutoff estimate rather than a single terminal cancellation.

## 10. Relation to Route035

G57/Route035 proves that, once the canonical ordered `Omega=4` physical sector is isolated, it is absolutely

`o(N/log^2 N)`

by a two-linear-form upper sieve.

That result survives this audit. The obstruction here is the preceding canonical `Omega=3` branch. It is the branch whose full Wu point coefficient is zero but whose Route006 high-side cutoff retains the pair contribution. A two-dimensional upper sieve leaves it at the critical weighted scale, so the missing transport cannot be bypassed by reusing the `Omega=4` deletion.

## 11. Classification

- full canonical balanced `Omega=3` Wu coefficient `3+1-2-2=0`: **verified**;
- the same zero after a native extracted-product cutoff at `alpha`: **refuted**; the high-tail coefficient is `-2` when `q2<alpha<q1q2`;
- Route006 same-complement high-divisor summation removes the derivative logarithm: **refuted**; the critical coefficient is exactly `-log(q1q2)`;
- Wu's residual-sieve threshold is equivalent to `d>alpha`: **false**;
- one root-adjacent Route011 `H` block contains all Wu compensators: **false**; singleton compensators live beyond the high-side complementary-modulus range;
- Li's published `S11` switching supplies the needed cutoff-uniform Route006 cancellation: **false/not found**; it estimates a different switched object;
- an artificial common canonical-pair label would preserve the local zero under arbitrary weights: **true algebraically, but analytically this is exactly a new transport theorem**;
- Abel summation recovers the `log d` weight once terminal plus uniform-prefix unweighted estimates at the stated scale are supplied: **proved conditional bookkeeping lemma**;
- existing Wu/Li results provide those terminal/prefix Route006 estimates: **not established / open**;
- binary Goldbach conjecture: **open**.

## 12. Parent-facing decision

The proposed derivative/Abel route should **not** be promoted as a consequence of Wu cancellation. The boundary defect is explicit and stable: the Route006 hyperbola separates the `U7` pair from the terms responsible for the canonical Wu zero.

A viable research target remains, but it must be stated honestly as a new theorem:

> Construct a common canonical-pair-labeled, pre-Cauchy, fixed-target centered decomposition whose unweighted high-side prefixes obey the `N/log^3 N` bounds of Section 9 uniformly across the root-adjacent cutoff family.

If that theorem were proved, Abel would then dispose of `log d` with only a `log log N` variation cost. Without it, partial summation merely repackages the missing Wu-to-Route006 transport.

