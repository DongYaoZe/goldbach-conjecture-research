# G166 RESULT — Route088 survives locally, with two mandatory qualifications

## Status

**Verdict:** `proved_lemma` for the smooth macroscopic fixed-share box estimate, using Bettin–Chandee as a literature input; **not** a Route085 closure and **not** a Goldbach proof.

I tried to falsify Route088's normalization, Poisson sign, gcd reduction, BC variable assignment, `vartheta` coprimality, frequency scale, separability, exponent arithmetic, divisor aggregation, determinant comparison, and local main. I found no fatal defect in the central macroscopic mechanism. The claimed root-center error `N^(39/40+eps) log(N)^{O(1)}` survives.

Two qualifications are mandatory:

1. the coupled Fourier amplitude must be separated by an explicit compact-smooth three-variable Fourier/Mellin lemma; it is not automatically a BC coefficient product, although the separation costs only `log(N)^{O(1)}` (indeed fixed `O(1)` L1 mass before bookkeeping logs) in fixed-share interior boxes;
2. Bettin–Chandee Corollary c1 is printed for a **difference** determinant with positive variables. The `ab+cd=N` use is a reflected proof variant, not a verbatim citation.

The unresolved work is now boundary/aggregation work: additive-share endpoints, exponent transition strips, the `d=1` atom, and exact recombination of all zero modes with Route085.

## 1. Exact Poisson reduction

For a smooth interior box

`T_box = sum_{ab+cd=N} mu(a)mu(c) W_A W_B W_C W_D log b log d`,

let `g=(a,c)`, `a=g a0`, `c=g c0`. On nonzero Möbius support, `a,c` are squarefree, so

`(g,a0)=(g,c0)=(a0,c0)=1`, `g|N`, and

`mu(a)mu(c)=mu(a0)mu(c0)`.

Writing `N=gN0`,

`a0 b+c0 d=N0`, hence

`d = N0 inv(c0) (mod a0)`.

With

`hat F(xi)=int F(x)e(-xi x)dx`, one has exactly

`sum_{d=r (mod a0)}F(d)
 = (1/a0) sum_h hat F(h/a0)e(hr/a0)`.

Therefore the nonzero reciprocal phase is

`e( (N/g) h inv(c0)/a0 )`,

matching BC with

`m=c0`, `n=a0`, frequency variable `h`, `vartheta=N/g`.

There is no missing `phi(a0)` factor.

The zero frequency is

`M0(a,c)
 = (g/a) int W_D(x/D) W_B((N-cx)/(aB))
            log((N-cx)/a) log x dx`,

and must be retained.

## 2. True support length and BC conductor

The effective `d`-length is

`L_d ~ min(D, a0 B/c0)`.

If the two additive shares are fixed macroscopic fractions,

`AB ~ N`, `CD ~ N`,

then `L_d~D`, so

`H_g ~ a0/D ~ A/(gD) ~ AC/(gN)`.

The opposite Poisson orientation gives the same scale.

At this scale the BC conductor is

`1 + |N/g| H_g / ((C/g)(A/g))
 = 1 + N/(CD) = O(1)`.

This calculation is correct and has no hidden gcd factor. The final BC theorem only requires `(m,n)=1` and nonzero `vartheta`; it does not require `vartheta` to be coprime to the modulus variables.

However if `AB/N=lambda ->0`, then `L_d~lambda D` and the conductor grows like `lambda^{-1}`. Thus Route088 cannot be extended uniformly to additive-share endpoints.

## 3. Separability is repairable, not free

After

`a0=(A/g)u`, `c0=(C/g)v`, `x=Dy`, `h=H'z`,

the normalized transform `D^{-1} log(N)^{-2} hat F(h/a0)` is a smooth compact function of `(u,v,z)` in every fixed-share interior box. A smooth compact extension has an absolutely summable three-variable Fourier series. Hence it is an absolutely convergent sum of products

`phi_r(u) psi_s(v) chi_t(z)`

with total coefficient mass `O(1)` for principal/lower frequency blocks. These one-variable factors are absorbed into BC's arbitrary coefficient sequences without changing their L2 sizes beyond constants.

High-frequency blocks are handled by repeated integration by parts in the original `d` integral; after taking more derivatives than are needed for the separation, their separated L1 mass decays by an arbitrary power of `H'/H_g`.

So the omitted Route088 separability step does **not** cost `N^delta` in the macroscopic interior. It should nevertheless be written as a lemma in the parent route.

## 4. Exponents: Route088 arithmetic is correct

Let

`A=N^alpha`, `C=N^gamma`, `s=alpha+gamma`, `m=max(alpha,gamma)`.

For `g=1`, `D~N^(1-gamma)`, `H~N^(s-1)`, and the Poisson prefactor is `D/A=N^(1-s)`.

Recomputing every factor in the BC theorem gives

`E1 = (7/10)s + (1/4)m + 3/20`,

`E2 = (7/8)s + (1/8)m`.

Checks:

- `(alpha,gamma)=(1/2,1/2)`: `E1=39/40`, `E2=15/16`;
- `(3/5,2/5)` and `(2/5,3/5)`: `E1=1`, `E2=19/20`;
- on `alpha+gamma=1`, the exact fixed-power region is
  `2/5<alpha,gamma<3/5`;
- for `alpha=gamma=t`, the custom Poisson/BC first term allows `t<17/33`.

The exact-rational audit is persisted as `outputs/G166/exponent_audit.py` and ran successfully.

## 5. gcd aggregation is better than Route088 stated

For fixed `g`, the two BC contributions acquire respectively

`g^(-9/5)` and `g^(-15/8)`.

Thus the principal fixed-g bounds sum over `g|N` by convergent zeta sums. Even for primorial `N`, no `tau(N)` loss is needed here. Any remaining standard divisor losses are at most `N^{o(1)}` and are absorbable only when a fixed exponent margin is present.

For `g` with `H_g<1`, the nonzero frequencies are already in the Fourier tail and should be bounded there rather than by a fictitious sub-unit BC frequency interval.

## 6. Direct BC Corollary c1 comparison

BC c1 states, for

`m1 n2-m2 n1=Delta`,

an error

`O((eta R)^(3/2) ||alpha|| ||beta||
   (N1N2)^(7/20)(N1+N2)^(1/4+eps)(M1M2)^eps)`,

with

`R=M1N2/(M2N1)+M2N1/(M1N2)`

and a main containing the exact condition `(n1,n2)|Delta` and factor `(n1,n2)/(n1n2)`.

The Route088 assignment

`M1=B`, `M2=D`, `N1=C`, `N2=A`, `Delta=N`

gives exactly

`R=BA/(DC)+DC/(BA)`.

There is no requirement that `Delta` be fixed; c1's own proof only reduces to `|Delta|<=4D_BC`, and here `D_BC=BA+DC~N`.

After normalizing the two logarithmic smooth weights and restoring their polylogarithmic amplitudes, c1 yields

`Err_c1 << log(N)^{O(1)} N^eps (AC)^(17/20)(A+C)^(1/4)`.

Thus

`E_det=(17/20)s+(1/4)m`.

Consequences:

- at the root center: `E_det=39/40`;
- on `s=1`: exactly the same open segment `2/5<alpha,gamma<3/5`;
- on `alpha=gamma=t`: only `t<20/39`, so c1 is slightly weaker than the custom Route088 estimate once `s>1`.

For historical calibration, BC explicitly records the DFI95 determinant error with `(N1N2)^(3/8)(N1+N2)^(11/48+eps)`. Under the same assignment its exponent is

`E_DFI=(7/8)s+(11/48)m`.

At `(1/2,1/2)` this is `95/96`, still a genuine root saving but weaker than BC's `39/40`. On `s=1` it only gives `max(alpha,gamma)<6/11`, i.e. `5/11<alpha,gamma<6/11`; on `alpha=gamma=t` it reaches `t<48/95`. I independently inspected the primary DFI97 bilinear paper, whose Theorem 2 exhibits the same characteristic `3/8` and `11/48` exponents. The exact DFI95 determinant formula here is cited through BC's explicit comparison because the accessible DFI95 chapter preview did not expose the body.

### Plus-sign variant

The printed c1 cannot be cited literally for `ab+cd=N`. Reflecting the second smooth determinant variable (`m2 -> -m2`) in the c1 proof changes only signs of the smooth/reciprocal phases. BC's theorem and perturbation remark use absolute conductor/derivative sizes, so the same error bound follows. Alternatively, the exact Poisson derivation above proves the needed plus case directly.

After the reflection and the change of variable `x=-ct`, the c1 main becomes

`(a,c)/a * int f((N-ct)/a) g_+(t) dt`,

under `(a,c)|N`, exactly matching the Poisson `h=0` main. No local gcd/singular factor is missing.

## 7. Aggregation and boundary failures that remain

A smooth/dyadic decomposition costs only `log(N)^{O(1)}` boxes. Therefore every fixed compact subregion with

`max(E1,E2) <= 1-delta`

for fixed `delta>0` sums to a genuine `o(N/log N)` error after choosing the BC epsilon sufficiently small.

This does **not** automatically cover:

- boxes approaching `alpha=3/5` or `2/5` with only `O(1/log N)` exponent margin;
- additive-share endpoints where `AB/N` or `CD/N` tends to zero and `R`/the true conductor grow;
- the special `d=1` atom, where `G_N(1)=S(N)` rather than `log d`;
- exact global recombination of all local zero modes with the Route085 centered major.

`b=1` is harmless because `log 1=0`.

Most importantly, **no local zero mode may be discarded**. G138's wrong-sign local mains remain a valid warning. Route088 supplies a local discrepancy estimate; Route083/085 must still perform the global main recombination.

## Final classification

- **Macroscopic fixed-share Route088 Poisson/BC box lemma:** survives hostile audit; `proved_lemma` once the explicit smooth-separation lemma above is inserted, with BC as literature input.
- **Root center `N^(39/40+eps)` saving:** survives.
- **Root line:** fixed-power saving only on the open segment `2/5<alpha,gamma<3/5`, uniformly on compact subsegments.
- **Direct determinant c1:** independently corroborates the same root segment and center exponent; its plus-sign form is a proof-stable reflected variant, not the literal printed statement.
- **Global Route085 closure / Goldbach:** `open`.

The first remaining serious tasks are not a missing root exponent. They are uniform coverage of transition/additive-share boundary boxes, the `d=1` atom, and an exact partition-level proof that all retained zero modes recombine into the Route085 major without double counting or omission.
