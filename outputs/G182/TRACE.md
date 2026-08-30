# G182 TRACE — constructive double-Mobius reciprocal-fraction research

Date: 2026-08-30
Durable child: `goldbach-g182-260829`
Logical session: `s_b548580a12a9a6a02f02f5a6`

## Scope / invariants

- Read `00_RESEARCH_PROTOCOL.md`, `tasks/G182.md`, Routes 082/084/088--094, and G152/G153/G165--G169/G178.
- Only G182-owned writes are made here.
- No Lean/lake. No push.
- The target below is only the smooth fixed-additive-share `d>1` Route088 **off-zero** packet. Every Poisson zero mode and the exact `d=1` centered atom remain in the parent main-term ledger.

## T0. Exact inherited normalization

After `g=(a,c)`, write `a=g a0`, `c=g c0`, `N=g N0`. On nonzero Mobius support, `g,a0,c0` are pairwise coprime and

`mu(a)mu(c)=mu(a0)mu(c0)`.

For a fixed-share box `AB~N`, `CD~N`, Poisson in `d` gives the off-zero schematic

`E_g = (g D/A) sum_{0<|h|~H_g} nu_h sum_{a0~A/g} mu(a0) sum_{c0~C/g} mu(c0) e((N/g) h inv(c0)/a0)`

with

`H_g ~ AC/(gN)`.

For `g=1`, put `A=N^alpha`, `C=N^gamma`, `s=alpha+gamma`, `m=max(alpha,gamma)`. Arbitrary-coefficient Bettin--Chandee gives

`E_BC,1 = 3/20 + 7s/10 + m/4`,
`E_BC,2 = 7s/8 + m/8`.

The certified Route094 region is equivalently

`14s+5m<17`

(the second BC inequality is nonbinding on the first post-root symmetric collar). On `alpha=gamma=t`, this stops at `t<17/33`.

## T1. Where BC destroys coefficient structure

Primary source checked: Bettin--Chandee, *Trilinear forms with Kloosterman fractions*, local primary TeX `outputs/G55/bettin_chandee_primary.tex`.

The theorem is stated for three arbitrary coefficient sequences. In the proof, the first decisive operation is already

`B(M,N,A) << ||alpha|| * C_1(M,N,A;beta,nu)^(1/2)`,

obtained by Cauchy in the reciprocal numerator variable `m`. The amplified square is expanded, and a later Cauchy is applied over another group of long variables. Thus the final theorem sees the two long coefficients only through L2 norms. This pinpoints the only plausible place for a double-Mobius gain: before the first (or, at latest, before the second) Cauchy.

## T2. Direct single-Mobius reciprocal theorems do not solve the requested packet

G178 was rechecked rather than reused blindly. Deng 1999, Gong--Jia, Fouvry--Michel / Fouvry--Kowalski--Michel, Korolev, and Korolev--Shparlinski either

- give a raw asymmetric gain only when one Mobius exponent is below `1/2` (the BV side),
- are prime-modulus only,
- give only logarithmic savings, or
- have fully restored polygons inside BC.

Therefore spending only `mu(c)` through a pointwise fixed-modulus trace-function theorem is not enough.

## T3. Conrey 1989 / DI 1984: promising structural analogue

Primary sources checked:

- J. B. Conrey, *More than two fifths of the zeros of the Riemann zeta function are on the critical line*, J. reine angew. Math. 399 (1989), 1--26.
- J.-M. Deshouillers and H. Iwaniec, *Power mean-values for Dirichlet's polynomials and the Riemann zeta-function, II*, Acta Arith. 43 (1984), 305--312.

Conrey's Kloosterman packet is structurally very close. His equation (71) contains two mollifier coefficients `b(ug) b(vg)` with Mobius content and a reciprocal phase `e(n inv(u)/v)`. In the proof he applies the exact Vaughan identity for `1/zeta` to `mu(u)` **before** the Kloosterman Cauchy step. The identity is generated from

`1/zeta = (1/zeta)(1-zeta M)^2 + 2M - zeta M^2`,

with `M(s)=sum_{n<=W} mu(n)n^{-s}` and `W=U^(1/4)`. This decomposes `mu(u)` into Type-I/II pieces, one of which contains a factor in the useful interval roughly `[U^(1/4),U^(1/2)]`. Conrey then attaches a Deshouillers--Iwaniec Kloosterman-average lemma. This is the arithmetic mechanism behind the classical `4/7` mollifier length.

If one *incorrectly* treats the Goldbach fixed multiplier `N/g` as cost-free, Conrey's raw estimate would formally give, with `y=max(A,C)`,

`E << N^(1/2) y^(7/8) + y^(7/4)`,

and hence the tempting rectangle `max(alpha,gamma)<4/7`, far beyond Route094. This is NOT promoted: the next check shows why that transfer is illegal.

## T4. Fixed-target multiplier audit kills the naive 4/7 transfer

The original DI 1984 Lemma 1 is for a phase of the form

`e(u inv(v d)/c)`

inside an average over `c,d`. A later explicit adapted form (checked in primary/derivative literature, with the same DI proof) allows fixed pairwise-coprime parameters `h,f,w` and phase

`e(u w inv(v d) h/(c f))`,

with bound

`(CDUV)^(1/2+eps) * [ (CD)^(1/2)
 + (U+V)^(1/4) { fCD(wU+hV)(fC+hV^2) + h w D^2 U V^2 }^(1/4) ]`.

The term

`h w D^2 U V^2`

is the key fixed-multiplier/spectral diagonal cost. For a generic Goldbach modulus no fixed denominator factor `f>1` is available uniformly. The numerator factor `N/g` must therefore be placed in `h w` (after the standard gcd extraction). It cannot be silently discarded or reduced to size 1 uniformly as the modulus varies.

This is exactly the detail omitted by the seductive `4/7` analogy.

## T5. One-sided Vaughan + generalized DI: explicit failure ledger

Test the most favorable one-sided factorization of the `c`-Mobius variable in the primitive symmetric packet

`A=C=N^t`, `H=N^(2t-1)`.

Write a Type-II piece `c=v d`, with `V=N^v`, `D_c=N^(t-v)`. Apply the adapted DI lemma with

`C_DI=A`, `D_DI=D_c`, `U_DI=H`, `V_DI=V`, `f=1`, and split the fixed target as `h_DI*w_DI=N`.

The lemma's last interior term is independent of how `N` is split between `h_DI,w_DI`:

`h_DI w_DI D_c^2 H V^2 = N * D_c^2 * H * V^2 = N^(4t)`.

The outer square-root prefactor has exponent `2t-1/2`, and the Route088 Poisson prefactor is `N^(1-2t)`. Even before the other positive terms are included, the DI second contribution therefore has exponent at least

`1/2 + t + v/4 > 1`

for every strict high-high `t>1/2`, `v>0`.

So a one-sided Vaughan decomposition attached through this DI absolute-value interface cannot cross Route094. The first unavoidable loss is the fixed-target Kloosterman diagonal `h w D^2 U V^2`, not the easy Type-I term.

## T6. Why simply factorizing the other Mobius variable does not automatically remove T5

To exploit `mu(a)` as well, one would like `a=r s`, `c=v d` with both factorizations inserted before Cauchy. Two immediate interfaces were tested.

1. **Put one factor of `a` into a fixed DI denominator factor `f`.** This fails as a full-shell move because `f` is fixed in the theorem, whereas the factor of `a` varies. Summing fixed-factor slices after taking absolute values is the same varying-factor loss isolated in G168/Wright.

2. **CRT split of the reciprocal phase modulo `rs`.** For `(r,s)=1`, CRT writes the full reciprocal exponential as a product of reciprocal phases modulo `r` and `s`, but the two factors remain coupled through the same `c` and frequency. Applying Cauchy to decouple them squares away at least one Mobius sequence and recreates a product-modulus family. No power gain has appeared at that point; this is the G167/G168 normalization in another presentation.

Thus a second Vaughan identity is not by itself a theorem. What is missing is a Kloosterman-average statement that accepts *two varying factorized modulus variables simultaneously before absolute values/Cauchy*.

## T7. Current theorem-shape search

Checked/current comparison points:

- Pascadi 2026 and Blomer--Pascadi: strong complete-Kloosterman bounds, but they attach after completion/Cauchy; G167/G168's restored pair-family normalization stays above `N`.
- Wright 2026: a genuinely useful fixed denominator factor can improve thin fixed-factor slices, but the generic Route088 denominator has `R=1`; varying `R` aggregation loses the gain.
- Dong--Robles--Zeindler 2026: current corrected status does not supply a stronger direct complete-shell reciprocal-fraction theorem with Mobius coefficients.
- Modern trace-function/Mobius theorems are fixed prime modulus or pointwise-in-modulus and therefore do not exploit the outer `mu(a)` before Cauchy.

The exact new theorem shape suggested by T5--T6 is recorded in the final result after the remaining exponent normalization is checked.

## T8. Pre-Poisson progression/BDH attempt

Before Poisson, for fixed `a,c` the `d`-sum is one progression modulo `a`, and alternatively for fixed `a,d` the `c`-variable lies in one reduced residue class modulo `a`. This suggests spending `mu(c)` by a Barban--Davenport--Halberstam theorem for Mobius before producing a reciprocal fraction.

The normalization blocks this route. In the symmetric root/collar one has `A~C`, so the progression length and modulus are of the same order. A variance theorem controls a positive square over residue classes/moduli. Applying Cauchy to attach it to the signed `mu(a)` outer average removes the second Mobius sign and restores the diagonal energy. This is the same structural loss seen in Route090. Existing Mobius BDH/Davenport--Halberstam results therefore do not produce a signed two-Mobius modulus average at the required scale.

The useful distinction is:

- ordinary BDH controls `sum_q sum_r |M(x;q,r)|^2`;
- G182 needs a **signed** modulus correlation in which `mu(q)` (or a factorized Mobius coefficient of `q`) survives until after the progression discrepancy has been averaged.

No checked theorem supplies that signed modulus interface in the Route088 high-high range.

## T9. Multiplicative-character and finite-Fourier completions

Two exact identities were tested for fixed modulus `a`.

### Multiplicative characters

The function `c -> e_a(K inv(c))` on units can be expanded in multiplicative characters, with Gauss sums of square-root size. This converts the inner sum to `sum_c mu(c) chi(c)` pieces. However the hybrid/character large sieve over `a~A` has conductor term of size `A^2` in the balanced case `C~A`; after Cauchy it returns essentially the full L2 energy and has again lost `mu(a)`. There is no power gain outside BC.

### Finite additive Fourier completion

Exactly,

`e_a(K inv(c)) = (1/a) sum_{r mod a} S(K,r;a) e_a(r c)`

(on units, with the standard Kloosterman normalization). Davenport makes every linear-phase Mobius sum `sum_c mu(c)e_a(rc)` arbitrarily logarithmically small, but summing the `r`-modes with Weil/Parseval costs the complementary square-root/full energy. This is another explicit manifestation of G168's completion loss: linear Fourier pseudorandomness of Mobius is too weak once all `a` Fourier modes are restored.

Reciprocity

`e(K inv(c)/a)=e(-K inv(a)/c)e(K/(ac))`

only swaps the two long Mobius roles (the last factor is smooth in a fixed box); it creates no independent cancellation.

## T10. Exact missing theorem and exponent payoff

Define the primitive smooth double-Mobius fraction form

`K_mu(A,C,H;Theta)
 = sum_{h~H} nu_h
   sum_{a~A} mu(a) W_A(a/A)
   sum_{c~C,(a,c)=1} mu(c) W_C(c/C)
   e(Theta h inv(c)/a)`,

with `|Theta|H/(AC)~1` and `H~AC/N` in Route088.

The weakest global improvement needed just beyond Route094 is not a new prime theorem; it is any **coefficient-sensitive saving over the arbitrary-coefficient BC norm bound before Cauchy**. A convenient quantitative target is

`|K_mu| << H^(-delta) * B_BC(A,C,H;Theta) * log(N)^O(1)`

for some fixed `delta>0`, uniformly on one relative-open high-high collar, where `B_BC` denotes the complete Bettin--Chandee RHS with the actual Mobius L2 norms inserted. This factor must apply to the whole BC RHS (or both terms must receive corresponding savings).

Because the Route088 prefactor has already been included in the inherited exponents, this would replace

`E1 = 3/20 + 7s/10 + m/4`,
`E2 = 7s/8 + m/8`

by

`E1_delta = 3/20 + 7s/10 + m/4 - delta(s-1)`,
`E2_delta = 7s/8 + m/8 - delta(s-1)`,

where `s=alpha+gamma`, `m=max(alpha,gamma)`.

Hence the conditional covered region is

`(14-20 delta)s + 5m < 17-20 delta`,
`(7-8 delta)s + m < 8-8 delta`,

with `min(alpha,gamma)>1/2` and fixed-share interior hypotheses.

On the symmetric line `alpha=gamma=t`, the two boundaries are

`t < (17-20 delta)/(33-40 delta)`

and

`t < (8-8 delta)/(15-16 delta)`.

For every sufficiently small fixed `delta>0`, the first threshold is strictly larger than `17/33`, so **any genuine power of the long frequency gained from the two Mobius coefficients opens a relative-open post-BC collar**.

A particularly transparent benchmark is `delta=1/2`. Then

`4s+5m<7`, `3s+m<4`.

On the diagonal this permits

`t<7/13`,

with the second inequality only imposing `t<4/7`. Thus, for example, the full box

`0.520 < alpha,gamma < 0.525`

would lie outside Route094's BC polygon but inside this conditional double-Mobius region. This is only a theorem target, not an established estimate.

There is also a decomposition-specific threshold from T5. With the favorable fixed-target split `h_DI=1,w_DI=N`, the first generalized-DI term gives normalized symmetric exponent

`1/2 + 5t/4`

before any cancellation in the outer Mobius modulus. If a future signed-modulus version of that DI lemma retained `mu(a)` and gained `A^(-rho)` at this stage, then at the BC endpoint `t0=17/33` one would need

`rho > 5/4 - 1/(2t0) = 19/68`.

Thus a square-root signed-modulus gain `rho=1/2` would be more than sufficient; the existing absolute-value DI statement corresponds to `rho=0` and fails. This `19/68` number is not a universal necessity; it is the exact threshold for the explicit Vaughan--DI attachment audited in T5.

## T11. Constructive verdict

No relative-open exponent box outside Route094 has been proved from currently available theorems. The strongest constructive result is instead a sharpened interface diagnosis:

1. the obvious Conrey/DI `4/7` analogy is real at the level of proof architecture (Vaughan before Cauchy) but fails quantitatively for fixed Goldbach `N` because the generalized Kloosterman average contains a fixed-multiplier diagonal/spectral term;
2. one-sided Mobius factorization fails already with exponent `>1` throughout strict high-high;
3. a second factorization is useful only if a theorem averages the **varying factor/modulus with its Mobius sign still present**; existing fixed-factor or post-Cauchy theorems do not;
4. any genuine pre-Cauchy double-Mobius gain `H^(-delta)`, `delta>0`, over the entire BC RHS would immediately enlarge the certified polygon, with explicit inequalities above.

So G182 identifies the first unavoidable loss and converts the vague request “use both Mobius signs” into a quantitative new-theorem target. Goldbach remains open.
