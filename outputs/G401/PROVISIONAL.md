# G401 PROVISIONAL — blind exact symmetrized first-crossing selector deletes T0 precisely to beta<9/16

Date: 2026-08-30
Durable child: `goldbach-g401-260830`
Logical session: `s_72c845fdbf2a302a31204081`

## Blind-status declaration

This provisional result was derived **before reading** `outputs/G395/RESULT.md`, `outputs/G395/TRACE.md`, any `outputs/G400/*`, or any synthesis route derived from G395. Those materials remain unread at the time this file is frozen.

Allowed inputs independently used:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G401.md`, SHA-256 `e408451b50e95a8368cb62aac9b9ee6cc209be1bce8858e5bf59a43c2ba90e12`;
- Route153, SHA-256 `02dd9b8b361cc7a6b11b870a7dd49bed8679894ae67d02e0a7f67393cfb2a025`;
- Route162, SHA-256 `f59e827ce58928b8c8f1cd55132967beeeed5d185db73386baaccd4cc1757a5d`;
- G381 RESULT, SHA-256 `c763b78f0b62417a76e487c764120defce6be0f4d2174adeb76d75fb55ed0af9`;
- G386 RESULT, SHA-256 `470f9acf96b174a99876c6ea0cc0eee9e6e0b3d1e8d991adf773acbc5de15b3c`;
- G387 RESULT, SHA-256 `20df242af9b7fdd8e8992ec35d8be2011ac6d9e57690652778b8756808e7ca36`;
- primary Étienne Fouvry–Igor Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), cached PDF SHA-256 `dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`; extracted primary text SHA-256 `4f95dcf7284f77c7a7b933b9520500f1d08e3d661b300b6f1ed8dd03eea6d578`.

## Verdict

**Positive blind provisional theorem on the Route162 primitive-squarefree T0 core, with a sharp architecture endpoint. Goldbach remains OPEN.**

Let

\[
Q=N^{1/2},\qquad M=N^\beta,\qquad
\frac{10}{19}<\beta<\frac{9}{16}
\]

with fixed positive distance from the endpoint, and put

\[
a=3\beta-\frac32,
\qquad
b=\frac32-2\beta.
\]

Consider the Route162 primitive squarefree T0 survivor

\[
u\asymp N^\beta,\qquad \mu^2(u)=1,
\qquad P^+(u)\le N^{a+o(1)}.
\]

There is an **exact symmetrized first-crossing partition** of the coefficient `kappa(u)` into Fouvry–Shparlinski-legal one-variable coefficient products. With the fixed threshold

\[
\boxed{T=\frac34-\beta,}
\]

every selected factorization `u=de` lies, up to the inherited `o(1)` cell width, in

\[
\boxed{
N^T<d,e\le N^{T+a},
\qquad
T+a=2\beta-\frac34.
}
\]

For `beta<9/16`, this full selected interval sits strictly inside the continuous certified Route153 FS good union

\[
\boxed{a<\tau<b.}
\]

The exact distance of the selected interval from either outside boundary is

\[
\boxed{
T-a=b-(T+a)=\frac94-4\beta
=4\left(\frac9{16}-\beta\right).
}
\]

Splitting selected dyadic cells at `tau=beta/2`, the lower half is controlled by the published Corollary-2.6 / third-Lemma-2.4 orientation and the upper half by the certified companion second-Lemma-2.4 orientation. The exact Route153 source exponent margin is uniformly at least

\[
\boxed{\frac9{16}-\beta.}
\]

All selector, coprimality, smooth-weight, dyadic, and normalized Poisson-frequency restorations cost only `N^{o(1)}`. Therefore the primitive-squarefree T0 nonzero block is power-saving throughout every fixed-margin compact subset of

\[
\boxed{\frac{10}{19}<\beta<\frac9{16}.}
\]

At `beta=9/16`, the selected interval becomes exactly `(a,b]` at the two theorem boundaries, so the fixed-power margin is zero. This is not merely a defect of the symmetric threshold: for every fixed `beta>9/16` there are genuine three-nearly-equal-prime T0 fibers with no nontrivial divisor at all in `(a,b)`. Hence **no divisor-selection architecture using only the currently certified Route153 FS bilinear interfaces can delete the full T0 core beyond `9/16`**. A variable or multi-stage threshold cannot change that without either freezing a polynomial factor family (quantitatively too expensive with the certified FS bounds) or invoking a genuinely new multilinear interface.

---

## 1. Exact symmetrized first-crossing identity

Fix a real threshold

\[
Y=N^T,
\qquad 0<T<\beta.
\]

Let `u` be squarefree with prime set `P(u)` and `k=omega(u)`. For every permutation

\[
\pi=(p_{\pi(1)},\dots,p_{\pi(k)})
\]

of the prime factors, let `r(pi)` be the first index for which

\[
\prod_{i\le r(\pi)}p_{\pi(i)}>Y.
\]

This exists for all large `N` because `u~N^beta` and `T<beta`. Define

\[
d_\pi=\prod_{i\le r(\pi)}p_{\pi(i)},
\qquad e_\pi=u/d_\pi.
\]

Every such pair is a factorization of squarefree `u`, hence

\[
(d_\pi,e_\pi)=1,
\qquad
\kappa(u)=\kappa(d_\pi)\kappa(e_\pi).
\]

Averaging the identical quantity over all `k!` permutations is exact. The point is that grouping the average by its selected divisor produces a separable formula.

For any divisor `d|u`, define the one-variable crossing count

\[
\boxed{
C_Y(d):=1_{d>Y}
\#\{p\mid d:d/p\le Y\}.
}
\]

Put

\[
r=\omega(d),\qquad s=\omega(e),\qquad e=u/d.
\]

A permutation has selected divisor exactly `d` iff its last selected prime is one of the `C_Y(d)` admissible primes, the other `r-1` primes of `d` occur before it in arbitrary order, and the `s` primes of `e` occur afterwards in arbitrary order. Therefore the number of such permutations is exactly

\[
C_Y(d)(r-1)!s!.
\]

Dividing by `(r+s)!` gives the exact selector weight

\[
\boxed{
w_Y(d,e)
=C_Y(d)\frac{(r-1)!s!}{(r+s)!}.
}
\tag{1.1}
\]

Now use the beta-integral identity

\[
\frac{(r-1)!s!}{(r+s)!}
=\int_0^1 z^{r-1}(1-z)^s\,dz.
\]

Hence for every squarefree `u>Y`,

\[
\boxed{
1
=\int_0^1
\sum_{de=u}
C_Y(d)z^{\omega(d)-1}(1-z)^{\omega(e)}\,dz,
}
\tag{1.2}
\]

and, by multiplicativity of `kappa` on coprime squarefree factors,

\[
\boxed{
\kappa(u)
=\int_0^1
\sum_{de=u}
\kappa(d)C_Y(d)z^{\omega(d)-1}
\kappa(e)(1-z)^{\omega(e)}\,dz.
}
\tag{1.3}
\]

This is the decisive point: the exact canonical first-crossing selector has become a unit-interval superposition of **products of one-variable coefficients**. There is no coupled `Xi(d,e)` and no factorial/permutation family to restore.

For every `z in [0,1]`,

\[
C_Y(d)\le\omega(d),
\qquad
|\kappa(d)|,|\kappa(e)|\le\tau(d),\tau(e),
\]

so the coefficient sup norms are `N^{o(1)}`. Since the selected `d,e` below are both `>N^{T-o(1)}>1`, no `z^{-1}` endpoint singularity occurs: `omega(d),omega(e)>=1`.

The finite checker `outputs/G401/checker.py` independently verifies (1.1)–(1.2) by enumerating all prime-factor permutations for several squarefree integers and thresholds.

---

## 2. General first-crossing geometry and exact optimization of T

Assume

\[
P^+(u)\le N^{a+o(1)},
\qquad a=3\beta-\frac32.
\]

At the first crossing, the pre-crossing product is at most `N^T` and the final prime is at most `N^{a+o(1)}`. Thus every selected divisor satisfies

\[
\boxed{T<\log_Nd\le T+a+o(1).}
\tag{2.1}
\]

Since `de=u~N^beta`, the complement satisfies

\[
\boxed{
\beta-T-a-o(1)\le\log_Ne<\beta-T.
}
\tag{2.2}
\]

For `beta<4/7`, Route153's two certified asymmetric FS orientations overlap and their union is the continuous interval

\[
\boxed{a<\tau<b,
\qquad b=\frac32-2\beta.}
\tag{2.3}
\]

To guarantee that **every** first-crossing pair from (2.1)–(2.2) lies strictly in (2.3), ignoring only an absorbable `o(1)` fixed-margin collar, we need

\[
T>a,
\qquad T+a<b,
\qquad \beta-T-a>a,
\qquad \beta-T<b.
\]

But the Route153 endpoint identities give

\[
\beta-b=a,
\qquad
b-a=3-5\beta,
\qquad
\beta-2a=3-5\beta.
\]

Therefore the four conditions collapse exactly to

\[
\boxed{a<T<3-5\beta.}
\tag{2.4}
\]

This interval is nonempty iff

\[
3\beta-\frac32<3-5\beta
\iff
\boxed{\beta<\frac9{16}.}
\tag{2.5}
\]

Thus `9/16` is already the maximal beta endpoint of the **uniform one-stage first-crossing interval architecture**.

The threshold maximizing the minimum distance to the two constraints in (2.4) is their midpoint:

\[
\boxed{
T_*=\frac12\left(a+3-5\beta\right)
=\frac34-\beta.
}
\tag{2.6}
\]

For this choice,

\[
T_*+a=2\beta-\frac34,
\]

and the complement interval is identical:

\[
\beta-(T_*+a)=T_*,
\qquad
\beta-T_*=T_*+a.
\]

Hence both factors obey

\[
\boxed{
T_*<\log_Nd,\log_Ne\le T_*+a+o(1).
}
\tag{2.7}
\]

The exact outside-boundary slack is

\[
\boxed{
T_*-a=b-(T_*+a)
=\frac94-4\beta
=4\left(\frac9{16}-\beta\right).
}
\tag{2.8}
\]

This proves the threshold statement requested in G401 without assuming any formula from G395.

---

## 3. Legal split between the two certified Route153 FS orientations

The primary FS Corollary 2.6 / third Lemma-2.4 branch gives, after Route125 normalization, the certified Route153 interval

\[
I_3=\left(3\beta-\frac32,\,2-3\beta\right)
=(a,2-3\beta),
\]

with exact source exponent margin

\[
\Delta_3(\beta,\tau)
=\frac14\min\left\{
\tau-a,
(2-3\beta)-\tau
\right\}.
\]

The companion second Lemma-2.4 orientation gives

\[
I_2=\left(4\beta-2,\,\frac32-2\beta\right)
=(4\beta-2,b),
\]

with

\[
\Delta_2(\beta,\tau)
=\frac14\min\left\{
\tau-(4\beta-2),
b-\tau
\right\}.
\]

For every `beta<9/16<4/7`, split the selected dyadic `d` cells at

\[
\tau=\frac\beta2.
\]

### Lower half

For

\[
T_*\le\tau\le\beta/2,
\]
use `I_3`. The two branch margins satisfy

\[
\tau-a\ge T_*-a
=\frac94-4\beta,
\]

and

\[
(2-3\beta)-\tau
\ge 2-\frac72\beta.
\]

### Upper half

For

\[
\beta/2\le\tau\le T_*+a,
\]
use `I_2`. Then

\[
\tau-(4\beta-2)
\ge 2-\frac72\beta,
\]

and

\[
b-\tau
\ge b-(T_*+a)
=\frac94-4\beta.
\]

For every `beta>1/2`,

\[
\frac94-4\beta
<2-\frac72\beta.
\]

Therefore across **every selected cell**, after choosing the legal orientation according to its side of `beta/2`,

\[
\boxed{
\Delta_{\rm FS}
\ge\frac14\left(\frac94-4\beta\right)
=\frac9{16}-\beta.
}
\tag{3.1}
\]

The overlap around `beta/2` has its own fixed positive margin because `beta<9/16<4/7`; a dyadic cell touching the split may be subdivided with only polylogarithmic cost.

This is stronger than merely checking interval containment: it gives the exact uniform inherited power margin.

---

## 4. Primary Fouvry–Shparlinski theorem interface

Primary source independently inspected before this provisional freeze:

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285–314.

Printed pp.294–296 give:

- Lemma 2.3:
  \[
  \sum_{q\sim Q}J_K(q)
  \ll (K^2Q+K^4)K^\varepsilon;
  \]
- Lemma 2.4 for
  \[
  S(a,q,\beta,L,M,(M_\ell))
  =\sum_{\ell\le L\atop(\ell,q)=1}
  \left|
  \sum_{m\le M_\ell\atop(m,q)=1}
  \beta_m e_q(a\bar\ell\bar m)
  \right|,
  \]
  with `(a,q)=1`, `L,M<=q`, arbitrary `1<=M_ell<=M`, and **one fixed inner complex sequence `beta_m` depending only on `m`**;
- Corollary 2.6:
  \[
  \sum_{q\sim Q}\max_{(a,q)=1}S
  \ll \|\beta\|_\infty Q^\varepsilon
  \left(Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}\right).
  \]

The companion estimate

\[
Q^{5/4}L^{3/4}M^{1/2}+QL^{3/4}M
\]

follows by the same Lemma-2.3 Hölder step applied to the second branch of Lemma 2.4, as hostile-certified in G381/Route153.

The symmetrized selector (1.3) fits this coefficient architecture exactly after the following standard certified bookkeeping.

---

## 5. Coefficient and exact coprimality ledger

### 5.1 One-variable coefficient legality

For fixed `z`, the two arithmetic factors are

\[
\alpha_z(d)=\mu^2(d)1_{P^+(d)\le N^{a+o(1)}}
\kappa(d)C_Y(d)z^{\omega(d)-1},
\]

\[
\beta_z(e)=\mu^2(e)1_{P^+(e)\le N^{a+o(1)}}
\kappa(e)(1-z)^{\omega(e)}.
\]

Both are one-variable sequences. Uniformly in `z`,

\[
\|\alpha_z\|_\infty,\|\beta_z\|_\infty\le N^{o(1)}.
\]

If the selected `d` is put in the FS outer slot, its coefficient magnitude is pulled outside the inner absolute value at `N^{o(1)}` cost. If the orientation is swapped, `alpha_z(d)` itself is a legal fixed inner sequence. Thus the cellwise orientation split in Section 3 is legitimate.

The integral over `z in [0,1]` has total measure one. Applying the uniform FS estimate pointwise and integrating introduces no family-count power.

### 5.2 Exact `(d,e)=1`

Rewriting the physical squarefree `u` sum as an independent pair sum requires `(d,e)=1`. Use the exact identity

\[
1_{(d,e)=1}=\sum_{h\mid d,e}\mu(h).
\]

For fixed `h`, write

\[
d=hd_1,
\qquad e=he_1.
\]

All remaining squarefree, `h`-coprimality, tiny-prime, and crossing-count restrictions are one-variable conditions in `d_1` or `e_1` once `h` is fixed. The reciprocal phase becomes

\[
e_q(Nj\overline{h^2d_1e_1}),
\]

and `\bar h^2` is absorbed into the primitive numerator.

Both FS lengths shrink by `h`. In either certified Corollary-2.6 orientation, the first source term therefore gains `h^{-5/4}` and the second gains `h^{-7/4}`. The extra divisor-sized coefficient factors are `h^{o(1)}`. Hence

\[
\sum_h h^{-5/4+o(1)}<\infty
\]

at the required `N^{o(1)}` level. Exact coprimality therefore costs no fixed power.

### 5.3 Modulus coprimality

On the primitive reduced Route162 root, `(q,u)=1`; hence `(q,d)=(q,e)=1`. This is exactly the reciprocal invertibility required by FS. The gcd-expansion parameter `h` is also coprime to `q`.

---

## 6. Exact smooth weight, physical lengths, and frequency ledger

The primitive Route125 nonzero T0 block has the same post-Poisson analytic dependence on the product `de` as the already-audited G381 component. For fixed modulus, outer factor, and frequency, the exact transformed weight is a bounded-variation function of the inner reciprocal variable with polylogarithmic norm on every central/macroscopic smooth box. G381's Abel lemma then converts that analytic dependence into the source-permitted variable inner cutoff `M_ell` while leaving the arithmetic inner sequence fixed.

The new first-crossing factors `C_Y(d)`, `z^{omega(d)-1}`, and `(1-z)^{omega(e)}` are arithmetic coefficient factors, not differentiated smooth weights.

### Physical lengths

For `beta<9/16`,

\[
T_*+a< b<\frac12.
\]

Thus every selected factor satisfies

\[
D,E<Q=N^{1/2}
\]

with fixed power margin, exactly as required by FS Lemma 2.4 / Corollary 2.6. Also `T_*>0`, so both factors are nontrivial.

### Poisson frequencies

At the primitive root,

\[
F=N^{1-\beta+o(1)},
\qquad
H=Q/F=N^{\beta-1/2+o(1)}.
\]

The Route125 Poisson prefactor is `1/H` up to `N^{o(1)}` normalization. The material `j` family has length `H N^{o(1)}`, while the FS modulus-family estimate is uniform/maximal in the primitive numerator. Therefore the material frequency count cancels against the Poisson normalization at the power level. The smooth Fourier tail is arbitrary-power small exactly as in G381.

The Goldbach target `N` remains fixed and adversarial. On the primitive frequency layer `(Nj,q)=1`, FS's `max_{(a,q)=1}` handles the numerator uniformly. **No average over the target N is introduced.**

### Dyadic and threshold cells

Smooth dyadic factor cells, the split near `tau=beta/2`, and the inherited Route125 tensor/log cells contribute only polylogarithmically many pieces. Since (3.1) is a fixed power margin on every compact beta subrange below `9/16`, all such costs are absorbed.

Consequently, for every fixed

\[
\eta<\frac9{16}-\beta,
\]

the primitive squarefree T0 nonzero block obeys schematically

\[
\boxed{
\mathcal T_{T0}(N)\ll_{\eta}N^{1-\eta}
}
\tag{6.1}
\]

after choosing the source epsilon/frequency-tail parameters inside the remaining margin. Equivalently the raw optimized exponent is

\[
\boxed{N^{7/16+\beta+o(1)}}.
\]

This is a component/anatomy theorem at the exact Route162 primitive-squarefree T0 scope, not a statement about all H5 layers.

---

## 7. The wall beta=9/16 is genuine

At

\[
\beta=\frac9{16},
\]
we have

\[
a=\frac3{16},
\qquad
b=\frac38,
\qquad
T_*=a,
\qquad
T_*+a=b.
\]

Thus the symmetric selected interval touches both strict FS boundaries and (3.1) gives zero saving. Equality cannot be promoted by the cited source, whose result must be used with a fixed positive exponent margin after all `N^{o(1)}` families are restored.

More strongly, the wall is not an artefact of choosing `T_*`.

For every fixed

\[
\beta>\frac9{16},
\]
we have

\[
\frac\beta3<a,
\qquad
\frac{2\beta}{3}>b.
\tag{7.1}
\]

Using the prime number theorem in fixed relative intervals, for all sufficiently large `N` one can choose three distinct primes

\[
p_1,p_2,p_3=N^{\beta/3+o(1)}
\]

with

\[
u=p_1p_2p_3\asymp N^\beta.
\]

Because of (7.1), each prime is strictly below the T0 tiny-prime ceiling `N^a` by a fixed power, so this is a genuine primitive-squarefree T0 anatomy. But every nontrivial proper divisor of `u` has exponent either

\[
\frac\beta3+o(1)<a
\]

or

\[
\frac{2\beta}{3}+o(1)>b.
\]

Therefore this `u` has **no divisor whatsoever** in the continuous FS good interval `(a,b)`, and hence none in the smaller separated Route153 union when `beta>4/7` either.

This proves:

\[
\boxed{
\text{No choice of a divisor selector, first-crossing or otherwise, can cover all T0 fibers by the certified bilinear FS interfaces for }\beta>9/16.
}
\tag{7.2}
\]

At equality `beta=9/16`, the same three-equal-prime model has one-prime divisors at `a` and two-prime divisors at `b`, exactly the two no-margin theorem boundaries.

---

## 8. Why variable/multi-stage thresholding does not extend the certified architecture

### Variable threshold

A fixed threshold may be optimized arbitrarily, but Section 2 shows the full first-crossing envelope fits the FS good interval iff `beta<9/16`. Letting the threshold depend on the full product `u=de` can tailor the selected divisor, but then the crossing coefficient itself depends jointly on `d,e`, reintroducing exactly the coupled selector that the permutation/Beta identity eliminated. More importantly, the three-equal-prime obstruction of Section 7 has no good divisor at all, so **even an oracle variable threshold cannot help** beyond the wall.

### Multi-stage freezing

The only obvious way to use a three-factor T0 fiber with the currently certified bilinear FS theorem is to freeze one factor and apply FS to the other two. On the sharp three-equal-prime model, all three factor lengths are `N^{beta/3+o(1)}`. Restoring the frozen factor family gives, from the certified FS bounds:

- Corollary-2.6 third-branch terms
  \[
  E_{6,1}=\frac58+\frac34\beta,
  \qquad
  E_{6,2}=\frac12+\frac{11}{12}\beta;
  \]
- Corollary 2.5(a), after summing the modulus family,
  \[
  E_{5}=\frac12+\frac{23}{24}\beta;
  \]
- the symmetric first Lemma-2.4 / two-Cayley-energy leading term
  \[
  E_{1}=\frac9{16}+\frac56\beta.
  \]

At `beta=9/16`, these are respectively

\[
\frac{67}{64},\qquad
\frac{65}{64},\qquad
\frac{133}{128},\qquad
\frac{33}{32},
\]

all strictly larger than 1, and they only worsen as `beta` increases. Thus freezing one polynomial factor family before a single certified FS call cannot repair the wall.

An iterative claim that obtains two independent FS savings after successive absolute-value/Hölder steps is **not** an already-certified interface; it would require a new multilinear theorem. Hence no currently legal multi-stage scheme crosses `9/16` without new analytic input.

---

## 9. Exact finite/rational checker

`outputs/G401/checker.py` was run before this provisional draft and passed all checks. It verifies:

1. the exact permutation count `C_Y(d)(r-1)!s!` for selected divisors on several squarefree integers and thresholds;
2. the grouped selector weights sum exactly to one;
3. the beta-integral selector coefficient is the exact factorial ratio;
4. the general threshold feasibility reduces to `a<T<3-5beta`;
5. feasibility is equivalent to `beta<9/16`;
6. the symmetric threshold identities and equal `d/e` intervals;
7. the legal branch split at `beta/2` and uniform power margin `9/16-beta`;
8. the exact endpoint data at `beta=9/16`;
9. the three-equal-prime exponent obstruction beyond the wall;
10. the restored frozen-third FS exponents are all `>1` at and beyond the wall.

Checker output ended with:

`ALL G401 BLIND CHECKS PASSED`.

---

## 10. Provisional classification

- exact permutation first-crossing grouping: **proved lemma**;
- beta-integral separabilization of the exact selector: **proved lemma**;
- legal one-variable FS coefficient interface: **proved from primary FS Lemma 2.4 + certified G381 bounded-variation attachment**;
- general threshold optimization: **proved lemma**;
- symmetric `T=3/4-beta` interval: **proved lemma**;
- full primitive-squarefree T0 deletion for fixed-margin `10/19<beta<9/16`: **blind provisional theorem from already-certified FS interfaces**;
- exact uniform inherited source power margin `9/16-beta`: **proved exponent ledger**;
- `beta=9/16` equality: **no-margin wall, not certified**;
- no divisor-selector extension beyond `9/16`: **proved by the three-nearly-equal-prime T0 anatomy**;
- polynomial one-factor-freezing multi-stage repair: **proved method-specific no-go for the certified FS bounds**;
- arbitrary new multilinear/iterated FS theorem beyond the wall: **open / not part of existing interfaces**;
- complete H5: **OPEN**;
- Goldbach conjecture: **OPEN**.

## Blind parent takeaway

The G386/G387 selector obstruction can be removed **exactly**, without assuming a low-complexity approximation: average first-crossing over all prime-factor permutations, group by the selected divisor, and use the beta-integral identity to factor the exact selector into one-variable coefficients. The resulting theorem reaches exactly the conditional G387 frontier

\[
\boxed{\beta<9/16}
\]

for the Route162 primitive-squarefree T0 core.

The same endpoint is sharp for the entire existing bilinear divisor-selector architecture. At and beyond `9/16`, three roughly equal tiny primes give the exact extremal anatomy: the one-prime divisors lie at/below the lower FS boundary and the two-prime divisors lie at/above the upper boundary.

This provisional file is now ready to be frozen. Only after its freeze/hash may G395/G400 be read for comparison.
