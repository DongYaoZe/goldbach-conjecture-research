# G203 TRACE — hostile audit of ternary-product additive-convolution route

Date: 2026-08-30
Durable child: `goldbach-g203-260830`
Logical session: `s_0e0ec53bef16546daef8a52b`
Scope: only `outputs/G203/` was written. No Lean/lake command was run. No push was performed.

## 0. Task and protocol

Read independently:

- `00_RESEARCH_PROTOCOL.md`.
- `tasks/G203.md`.
- project context needed to identify the exact object: `synthesis/PARENT_ROUTE_085*`, `PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`, `PARENT_ROUTE_093*`, `PARENT_ROUTE_097*`, `PARENT_ROUTE_098_balanced_semiprime_residual.md`.

The protocol distinction that matters most here is the one between a complete/global major and a localized arithmetic-sector main. Route086 itself states the exact pre-localization identity

\[
T_N=\sum_{ab+cd=N}\mu(a)\mu(c)\log b\,G_N(d),
\]

with `G_N(1)=S(N)` and `G_N(d)=log d` for `d>1`, and warns that factor-box mains/diagonals may only be discarded after complete recombination. In the balanced semiprime cell of Route098 we are in `d>1`, so the local physical weight is `log b log d`.

## 1. Exact coefficient after grouping x=q1 q2 b

Consider a fixed smooth balanced-semiprime box

\[
q_i\asymp Q_i,\qquad p_i\asymp P_i,
\qquad b\asymp B,\quad d\asymp D,
\]

with `Q1 Q2 B` and `P1 P2 D` both fixed positive shares of `N`. In the corridor motivating the task, `Q_i,P_i\asymp N^{t/2}`, `B,D\asymp N^{1-t}`, `17/33<t<9/17`.

Let `rho_Q(q1,q2)` denote the exact prime-pair partition weight used to represent the original squarefree semiprime variable `a`. It includes:

1. the prime indicators and the prescribed dyadic/smooth factor windows;
2. `q1 != q2`, because `mu(q^2)=0` in the original Route086 coefficient;
3. the ordering normalization. If the two prime windows coincide, the unordered semiprime `a=q1q2` is otherwise represented twice, so one must either impose `q1<q2` or insert the corresponding factor `1/2`. If the windows are disjoint and ordered, this ambiguity disappears.

Define

\[
A_Q(x)
:=\sum_{q_1q_2b=x}
\rho_Q(q_1,q_2)\,w_B(b)\log b,
\]

and analogously

\[
A_P(y)
:=\sum_{p_1p_2d=y}
\rho_P(p_1,p_2)\,w_D(d)\log d.
\]

Then the exact `d>1` balanced-semiprime physical cell is

\[
\boxed{\mathcal C(N)=\sum_{x+y=N} A_Q(x)A_P(y).}
\]

This is just regrouping; no analytic estimate is used. On the support, the Möbius signs have frozen to `+1` because a squarefree product of two distinct primes has Möbius value `+1`.

### Finite exact diagnostic

I wrote `outputs/G203/coefficient_check.py` and ran it with ordinary Python. It uses separated prime boxes (so no ordering ambiguity), exact integer surrogate weights in place of logarithms, and compares the direct six-variable sum with the grouped additive convolution for every target `300 <= N < 2200`. It also tests the repeated-prime diagonal and the nonidentity with `tau_3`.

Output:

```
PASS grouped additive identity for N=300..2199
PASS repeated-prime semiprime diagonal has mu(q^2)=0
restricted coefficient nonidentity witness: 130 (3, 27) vs 195 (4, 27)
support mismatch witness A(x)=0<tau3(x): 131 3
```

This computation is diagnostic only; the grouping identity is algebraic.

## 2. Why A_Q is not tau_3

`tau_3(x)` is the number of all ordered factorizations `x=uvw` into positive integers. `A_Q(x)` counts only those factorizations for which the first two factors are distinct primes in prescribed narrow ranges, with the third factor in a prescribed `B`-range and with the weight `log b`.

Thus there is no coefficient identity

\[
A_Q(x)=c\,\tau_3(x)
\]

for any scalar `c`; the finite checker exhibits both differing ratios on positive support and points with `A_Q(x)=0<tau_3(x)`.

A crude pointwise domination is legal:

\[
A_Q(x)\ll (\log N)\tau_3(x),
\]

or even by `(log N) tau(x)` if one regards `q1q2` as one divisor and absorbs the bounded prime-factor ordering multiplicity. But this domination throws away the four prime-density logarithms that make the physical cell sparse. It is therefore useless at the target scale.

A normalized replacement such as `A_Q ~ tau_3/log^3 N` matches first moments in scale, but is not a pointwise majorant, not an identity, and is not supplied by any theorem checked here. Obtaining such a density gain rigorously is precisely a sieve/prime-coefficient problem, not a formal substitution into a divisor theorem.

The exact identity `1_P(q)=Lambda(q)/log q` on primes also does not turn this into `tau_3`: it introduces von Mangoldt factors (and prime-power bookkeeping), hence a prime-sensitive shifted convolution rather than a divisor-function one.

## 3. First-moment scale mismatch is rigorous on a fixed macroscopic box

For an unweighted rectangular prime box with `Q_1,Q_2,B` fixed powers of `N` and `Q_1Q_2B\asymp N`, PNT plus partial summation gives

\[
\sum_x A_Q(x)
\asymp
\frac{Q_1}{\log Q_1}\frac{Q_2}{\log Q_2}
\sum_{b\asymp B}\log b
\asymp \frac{N}{\log N}.
\]

When `Q_1,Q_2\asymp N^{t/2}` and `B\asymp N^{1-t}`, the leading logarithmic factor before window constants is proportional to

\[
\frac{4(1-t)}{t^2}\frac{N}{\log N}.
\]

By contrast,

\[
\sum_{n\le N}\tau_3(n)\sim \frac12N\log^2N.
\]

So the mean coefficient sizes differ by about `log^3 N` per side. This is a direct quantitative reason that an unrestricted ternary-divisor theorem cannot simply be “renormalized” to the prime-restricted cell.

## 4. Main-scale diagnostic for the positive semiprime x semiprime cell

The `d>1` cell is nonnegative. Summing its additive convolution over all targets in the natural support gives exactly

\[
\sum_M \mathcal C(M)
=\left(\sum_x A_Q(x)\right)
 \left(\sum_y A_P(y)\right)
\asymp \frac{N^2}{\log^2N},
\]

where `N` here denotes the common scale of the two supports. Since the target support has length `asymp N`, the target-average physical size is

\[
\asymp \frac{N}{\log^2 N}.
\]

The same conclusion holds after restricting to even targets, up to a fixed parity factor, because the long `b,d` boxes contain positive proportions of both parity classes.

This gives a genuine positive sector main-scale diagnostic: the cell is not a zero-mean “error term” that may be deleted without bookkeeping. But it does **not** furnish an obstruction to the requested `o(N/log N)` scale: `N/log^2 N` is already smaller. I found no rigorous fixed-even-`N` lower bound of order `N/log N` for this fully balanced semiprime-by-semiprime cell, and I do not claim one. Proving a uniform absolute `o(N/log N)` upper bound is a separate sieve problem (the neighboring G204/G205 tasks address exactly that question).

Thus the hostile conclusion is nuanced:

- “this sector has zero main” is false as a bookkeeping principle;
- “this sector cannot be `o(N/log N)`” is **not** established here and is not even suggested by its natural density scale.

## 5. Primary source audit: Assing–Blomer–Li

Primary file read: `literature/assing_blomer_li_2005.13915.tex`.
SHA-256: `5805686CB7BF581FF50DC8BA02893F41D91DE3876DF944AA01827421C3B53A7F`.

### ABL Theorem `thm1`

Lines 255-266 identify the result as a smooth shifted convolution of a ternary divisor-type product with fixed Hecke eigenvalues. The exact sum is

\[
\sum_{k,l,m}G(k,l,m)\lambda(rklm+f),
\]

with smooth dense factor variables and a fixed automorphic Hecke sequence `lambda`. For fixed automorphic parameters and comparable `X` and `|f|`, the displayed exponent is `23/24` (up to epsilon and smoothness factors), a genuine power saving.

For the Goldbach plus relation the sign/shift itself is not fatal: one can orient the affine argument as `N-x` using a negative product sign and positive shift. The fatal mismatch is the coefficient class. Our reflected coefficient is `A_P(N-x)`, another restricted prime-pair/log convolution, not a fixed Hecke sequence.

Therefore replacing `A_P` by `lambda` is illegal.

### ABL Proposition `lem9`

Lines 1407-1423 allow bounded arbitrary sequences `alpha_m,beta_n` on the product side, but the shifted coefficient remains fixed Hecke `lambda(sigma mn+f)`. The proof explicitly begins with Cauchy-Schwarz and reduces to a Hecke-Hecke shifted correlation.

So the presence of arbitrary coefficient slots does **not** authorize inserting the second restricted semiprime/log coefficient in place of the Hecke slot. Using Cauchy to manufacture such a slot also loses the sign-sensitive pre-Cauchy structure that Route085/086 is designed to preserve.

### Error versus target

If the coefficient-class match were legal, a fixed power saving like `N^(23/24+eps)` would survive any fixed polylogarithmic losses and be `o(N/log N)`. Hence the ABL obstruction here is structural, not numerical.

## 6. Primary source audit: Topacogullari d3*d and d3*Hecke

Fetched primary arXiv source `1506.02608` into `outputs/G203/sources/topa1506/`.
Archive SHA-256: `ABC2215093E9BB73CA4FD3F3E46E3BD98B52BE46D406691327D4474DEE322CAE`.

The primary TeX defines

\[
D^+(x;h)=\sum_{n\le x}d_3(n)d(n+h),\qquad
D^-(x;h)=\sum_{n\le x}d_3(n+h)d(n).
\]

For `h << x^(2/3)`, Theorem “main theorem for d(n)” gives a main plus `O(x^(8/9+eps))`; the smoothed version gives `O(x^(5/6+theta/3+eps))` (currently `7/8` with the quoted theta).

Most relevant for a fixed additive target, lines 106-129 treat the **dual sum**

\[
D(N)=\sum_{n=1}^{N-1}d_3(n)d(N-n)
=M(N)+O(N^{11/12+\varepsilon}),
\]

and explicitly record a nonzero leading main of order

\[
C_0 C(N)N\log^3N.
\]

The same paper gives a dual `d_3`-Hecke bound

\[
\sum_{n=1}^{N-1}d_3(n)a(N-n)\ll N^{11/12+\varepsilon}.
\]

This is a very useful hostile comparison:

1. the fixed-target geometry is legal;
2. the error exponent would easily beat `N/log N` after any fixed polylogarithmic losses;
3. but the coefficient is exactly `d_3` against `d` (or against a fixed Hecke sequence), not restricted prime-pair/log against restricted prime-pair/log;
4. the theorem itself has a large explicit sector main. It is an asymptotic theorem, not a theorem saying a localized divisor sector is small.

A legal crude majorization of the physical coefficient by divisor functions loses all prime-density savings. For example `A_Q(x) << log N d_3(x)` and `A_P(y) << log N d(y)` leads, through the theorem/main scale, to a bound of order at least `N log^5 N`, not `N/log N`. Thus “use Topacogullari and then restore the primes” has a fatal log-budget gap unless an additional sieve theorem supplies the missing prime densities.

## 7. Primary source audit: d3*d3 literature is shift-averaged

Fetched Baier–Browning–Marasingha–Zhao, arXiv `1101.5464`, into `outputs/G203/sources/baier_d3/`.
Archive SHA-256: `B023A1FD66504ABDC29F9A6EF79B4748087FD88502155A32E18C722FD9F48DB8`.

The primary introduction defines

\[
D_k(N,h)=\sum_{N<n\le2N}d_k(n)d_k(n+h)
\]

and states that, at the time, a fixed-shift asymptotic was not known for any `k>=3`. Their actual Theorem 1 is a first moment over the shifts:

\[
\sum_{h\le H}\Delta(N,h)
\ll (H^2+H^{1/2}N^{13/12})N^\varepsilon,
\]

and they explicitly deduce an asymptotic for the **average** `sum_{h<=H} D(N,h)` in an `H` range. This cannot be specialized to one prescribed Goldbach target/shift without a new argument.

A web literature scan on 2026-08-30 additionally checked recent search results for `d_3*d_3`, ternary-divisor shifted convolution, and GL(3)xGL(2) shifted sums. The returned modern items were automorphic/Hecke shifted sums or results averaged over shifts/weighted sets; a November 2025 PIMS seminar on two shifted ternary-divisor functions explicitly described its asymptotic as conditional on a conjectural averaged level of distribution. No unconditional pointwise fixed-target `d_3*d_3` theorem matching the present coefficient was located. This is an audit of the checked literature, not a claim that no such theorem can ever exist.

## 8. tau3/tau3 theorem-interface verdict

Even granting an ideal fixed-target theorem for

\[
\sum_{x+y=N}\tau_3(x)\tau_3(y),
\]

it would not directly control the present cell because:

- the coefficient substitution is not an identity;
- unrestricted divisor coefficients erase the four primality constraints and their logarithmic densities;
- a pointwise majorant by `tau_3` has the wrong normalization by several powers of `log N`;
- any main term of the divisor surrogate must be retained rather than declared zero locally.

The checked literature does not in fact provide the needed unconditional fixed-target `tau_3*tau_3` asymptotic anyway; the closest direct `d_3*d_3` source above is shift-averaged.

## 9. Hecke theorem-interface verdict

The ABL and Topacogullari Hecke theorems do have power-saving errors strong enough for the `N/log N` target, but the reflected coefficient in G203 is not a Hecke eigenvalue sequence. The fact that ABL later permits arbitrary sequences in some product slots does not alter the fixed Hecke nature of the shifted slot.

Therefore there is no genuine direct Hecke theorem match for the entire balanced-semiprime coefficient.

## 10. Global-main / partial-sector discipline

The exact Route086 object is globally equivalent to the coupled Route085 minor only after all factor boxes are recombined. The balanced-semiprime `d>1` cell is positive and has a nonzero average physical main scale. Consequently:

- a shifted-convolution asymptotic for an enlarged divisor surrogate must retain its main term;
- a local zero-frequency/main term cannot be deleted merely because the complete Route085 major has already been identified elsewhere;
- any future theorem covering this cell must either estimate the complete physical cell absolutely, or return an explicit local main/diagonal that is carried forward and recombined with the complementary arithmetic anatomies under Route093.

This distinction is essential. A power-saving **error** in a divisor/Hecke theorem is not by itself a proof that the original partial arithmetic sector is `o(N/log N)`.

## 11. Final classification

- Exact grouping into `A_Q * A_P` at fixed target: **proved_lemma (algebraic)**.
- Repeated-prime diagonal must be excluded because `mu(q^2)=0`: **proved_lemma**.
- `A_Q`/`A_P` are not `tau_3` and scalar/divisor replacement is not coefficientwise legal: **proved_lemma**.
- ABL/Topacogullari power-saving errors would numerically survive the target under a legal mapping: **literature**, checked from primary TeX.
- ABL/Topacogullari coefficient mapping to the full G203 cell: **refuted as a direct theorem application**.
- Checked `d_3*d_3` theorem is shift-averaged, not fixed-target: **literature**, checked from primary TeX.
- Existence of some other published theorem closing the exact full balanced-semiprime cell: **open / no match found in checked literature**.
- Uniform absolute `o(N/log N)` bound for the original positive cell: **not proved here**; natural first-moment scale is compatible with `N/log^2 N`, so this audit supplies no `N/log N` lower obstruction.
- Goldbach conjecture: **open**.


## 12. Durable completion bookkeeping

Final `RESULT.md` SHA-256 computed before LWS completion:

`a43f5751938e6366eebb7e6db07b43412bc78a57046ddc4da52ef10f03b45e9c`.

The first `lws child-complete` call was correctly rejected because an old child-spawn attempt `spawn_597d5f11d120438b` remained in `ARMED`. `child-spawn-status` showed that this attempt had no `window_handle`, `browser_pid`, `conversation_url`, or `worker_id`, so there was no durable evidence that it had reached a browser mutation. The read-only `child-spawn-reconcile` path then exposed an LWS edge-case bug: it attempted the invalid transition `ARMED -> RECONCILE_REQUIRED`, while the registry transition table permits `ARMED -> WINDOW_OPEN_SUBMITTED` or `ARMED -> FAILED`.

To avoid replaying/opening/sending a duplicate child prompt, I used the same registry-path resolver as the LWS CLI and the Registry's explicit legal `ARMED -> FAILED` transition, with assertions that all browser-side identity fields were null. The stale attempt was marked `FAILED` with a diagnostic reason. This modified only LWS durable supervisor metadata, not the Goldbach workspace outside `outputs/G203`.

No research conclusion or `RESULT.md` content changed during this bookkeeping repair.
