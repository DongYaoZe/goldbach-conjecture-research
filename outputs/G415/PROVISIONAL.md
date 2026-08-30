# G415 PROVISIONAL — blind audit of Baker Type-II residual absorption

Date: 2026-08-30
Durable child: `goldbach-g415-260830`

## Blind verdict

**INDEPENDENT POSITIVE RESULT, WITH ONE NECESSARY ORIENTATION QUALIFIER. Goldbach remains OPEN.**

Without reading G404, Route172, or any G404-derived synthesis, G415 independently finds that the post-Route170 primitive-squarefree one-medium collar can be deleted by reopening Baker's 2012 Heath–Brown proof rather than using Baker Theorem 2 as a prime-only black box.

The key point is directional:

- the signed residual `r` must be convolved with the **smaller Heath–Brown Type-II factor**;
- convolving it with the larger Type-II factor is source-legal but gives no uniform residual gain at the `P^(1/3)` HB boundary.

With the correct orientation, Baker Lemmas 9–10 give an exact four-term reciprocal-energy average whose whole contribution is bounded by

\[
\boxed{
\mathcal T_{II}^{\rm abs}
\ll N^{o(1)}R^{-11/48}\,Q P^{11/12}R.
}
\]

This is a genuine signed-residual gain. Together with Baker's pre-envelope Type-I bounds, prime-power subtraction, the Route125 frequency normalization, exact nonprimitive descent and Route158 selector legality, it is power-saving throughout every fixed-margin cell

\[
\boxed{
\frac7{13}<\beta<\frac{13}{24},
\qquad
1-\beta\le\tau\le12\beta-6.
}
\]

Thus the entire inherited primitive-squarefree one-medium collar is deleted, subject to the already inherited transition collars and scope restrictions.

## 1. Primary source and exact Heath–Brown ranges

Primary source:

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. **156** (2012), 351–372, DOI `10.4064/aa156-4-4`.

Exact source locations checked from the IMPAN PDF:

- Theorem 2, printed p.352;
- Heath–Brown decomposition (2.24)–(2.25), printed p.361;
- Baker's choice `lambda=1/3` for Theorem 2, printed p.362;
- Lemmas 9–11, printed p.363;
- pre-envelope Type-I proof, printed pp.363–364.

Baker's decomposition writes the `Lambda` sum as `O((log P)^6)` Type I / Type I' / Type II blocks. With `lambda=1/3`, a Type-II block can be ordered as

\[
M L\asymp P,
\qquad
P^{1/3}\ll M\le P^{1/2},
\qquad
P^{1/2}\le L\ll P^{2/3}.
\]

The HB coefficients are divisor-bounded up to polylogarithms; Baker records the weaker but sufficient `P^epsilon` bound.

## 2. Geometry and theorem-facing sum

Write

\[
Q=N^{1/2},
\qquad P=N^\tau,
\qquad R=N^\rho,
\qquad \rho=\beta-\tau,
\qquad PR=N^\beta.
\]

The inherited one-medium collar is

\[
\frac7{13}<\beta<\frac{13}{24},
\qquad
1-\beta\le\tau\le c:=12\beta-6.
\]

The Route125 material nonzero-frequency reciprocal phase is

\[
e_q(K_j\overline{pr}),
\]

with fixed adversarial target `N` inside `K_j`. The complete residual coefficient may be kept signed:

\[
\gamma_r
=\mu^2(r)\kappa(r)\times(\text{selector/support weights}),
\qquad
|\gamma_r|\le N^{o(1)}.
\]

## 3. Coefficient-collision lemma

Let a Type-II HB block have smaller factor `m~M` and larger factor `n~L`. Absorb the residual into the smaller factor:

\[
u=rm,
\qquad U=RM,
\qquad V=L.
\]

After separating the smooth `p=mn` localization by Mellin inversion and keeping total-product smooth dependence as a bounded-variation function of `un=pr`, the new one-variable coefficient is

\[
\boxed{
 c_u(t)=
 \sum_{rm=u}
 \gamma_r a_m\,\omega_{r,m,t},
}
\]

where all twists have modulus/polylogarithmic size `N^{o(1)}`. Therefore

\[
|c_u(t)|
\le
\sum_{r\mid u}|\gamma_r a_{u/r}|N^{o(1)}
\le \tau(u)^C N^{o(1)}
=N^{o(1)}.
\]

The coefficient remains independent of the other HB variable `n`. This is the critical legality check: multiple representations `u=rm`, exact selector factors and smooth weights do not create an `n`-dependent coefficient array.

In the one-medium anatomy the selected medium prime is unique, so Route158's equal-weight selector contributes no hidden multiplicity; equivalently its residual multiplier is bounded by `1` and is absorbed in `gamma_r`.

## 4. Baker Lemmas 9–10 re-expanded exactly

Baker Lemma 9 gives, for an individual primitive numerator and both reciprocal variables not exceeding the modulus,

\[
S_{II}(q,a)
\ll
q^{1/8+o(1)}(UV)^{1/2}
J_U(q)^{1/8}J_V(q)^{1/8}.
\]

Lemma 10 gives

\[
\sum_{q\sim Q}J_K(q)
\ll(K^2Q+K^4)K^{o(1)}.
\]

Hölder, without Baker's later `M<=N` simplification, yields the exact symmetric four-term average

\[
\boxed{
\begin{aligned}
\sum_{q\sim Q}\max_{(a,q)=1}|S_{II}(q,a)|
\ll N^{o(1)}(&Q^{9/8}(UV)^{3/4}
+Q U^{3/4}V\\
&+Q UV^{3/4}
+Q^{7/8}UV).
\end{aligned}
}
\]

Since `UV=PR=N^beta`, the two non-cross exponents are

\[
E_1=\frac9{16}+\frac34\beta<\frac{31}{32},
\qquad
E_4=\frac7{16}+\beta<\frac{47}{48}.
\]

## 5. Optimize the HB factor receiving r

Put

\[
M=P^\theta,
\qquad
L=P^{1-\theta},
\qquad
\frac13\le\theta\le\frac12.
\]

For the correct absorption,

\[
\log_NU=\rho+\theta\tau,
\qquad
\log_NV=(1-\theta)\tau.
\]

The worse cross term is

\[
Q(PR)N^{-s(\theta)/4},
\qquad
s(\theta)=\min\{\rho+\theta\tau,(1-\theta)\tau\}.
\]

Over the full HB interval,

\[
\boxed{
s_*=\min\left\{\frac\tau2,\rho+\frac\tau3\right\}.}
\]

The crossover is `rho=tau/6`.

By contrast, if `r` is convolved with the larger HB factor, the smaller reciprocal-energy variable remains `P^theta`. At `theta=1/3`, the cross term is exactly

\[
Q P^{11/12}R,
\]

which is the original critical Baker second term with the residual restored absolutely. Thus that orientation supplies **no** uniform `R` saving.

## 6. Exact R^{-11/48} gain

Let

\[
B_2:=Q P^{11/12}R.
\]

### Case A: `rho >= tau/6`

Then `s_*=tau/2` and

\[
\frac{T_\times}{B_2}=P^{-1/24}
=R^{-\tau/(24\rho)}.
\]

On the G415 collar,

\[
\frac\tau\rho
\ge
\frac{1-\beta}{2\beta-1}
>rac{11}{2},
\]

with limiting equality at

\[
(\beta,\tau,\rho)
=\left(\frac{13}{24},\frac{11}{24},\frac1{12}\right).
\]

Therefore

\[
T_\times\le B_2R^{-11/48+o(1)}.
\]

### Case B: `rho <= tau/6`

Then `s_*=rho+tau/3`, and exactly

\[
\frac{T_\times}{B_2}=R^{-1/4},
\]

which is stronger.

### Remaining two four-term contributions

After extracting `R^{-11/48}` from `B_2`, their residual exponent margins are

\[
\frac{\beta+7\tau-3}{48}>0,
\]

and

\[
\frac{-11\beta+7\tau+3}{48}>0
\]

throughout the inherited polygon. For the weakest cross branch the remaining margin is

\[
\frac{-11\beta+13\tau}{48}\ge0,
\]

with equality only at the limiting corner `beta=13/24`, `tau=11/24`.

Hence

\[
\boxed{
\mathcal T_{II}^{\rm abs}
\ll N^{o(1)} R^{-11/48}Q P^{11/12}R.
}
\]

The `11/48` is sharp for this uniform comparison on the stated limiting polygon.

## 7. Type I must be audited before Baker's final envelope

Baker's pp.363–364 proof gives the actual Type-I terms

\[
Q^{11/10}P^{4/5}
\qquad\text{and}\qquad
Q^{9/8}P^{3/4},
\]

before he dominates them by the final Theorem-2 envelope.

Summing the residual absolutely gives

\[
\boxed{
\mathcal T_I
\ll N^{o(1)}R
\left(Q^{11/10}P^{4/5}+Q^{9/8}P^{3/4}\right).
}
\]

The physical exponents are

\[
E_{I,1}=\frac{11}{20}+\beta-\frac\tau5,
\qquad
E_{I,2}=\frac9{16}+\beta-\frac\tau4.
\]

Since `tau>=1-beta`,

\[
E_{I,1}\le\frac7{20}+\frac65\beta<1
\quad\Longleftrightarrow\quad
\beta<\frac{13}{24},
\]

while

\[
E_{I,2}\le\frac5{16}+\frac54\beta<\frac{95}{96}
\]

at the upper limiting beta. Thus Type I is fully saving on every fixed-margin G415 cell.

The first Type-I term becomes exactly `N^{1+o(1)}` at the limiting corner

\[
\left(\beta,\tau\right)=\left(\frac{13}{24},\frac{11}{24}\right),
\]

so the inherited strict upper-beta boundary is real in this architecture even though the absorbed Type-II estimate itself still saves there.

Type-I' is reduced to Type I by Baker's partial summation; logarithms are harmless.

## 8. Prime powers

Passing from the prime sum to `Lambda` introduces proper prime powers. Their total absolute contribution over `q~Q` and `r~R` is

\[
\ll Q R P^{1/2}N^{o(1)},
\]

with exponent

\[
\frac12+\beta-\frac\tau2
\le\frac32\beta<\frac{13}{16}.
\]

Thus prime-power subtraction is safely power-saving.

## 9. Literal source lengths

For correct absorption,

\[
\log_NU
\le\rho+\frac\tau2
=\beta-\frac\tau2
\le\frac{3\beta-1}{2}<\frac5{16},
\]

and

\[
\log_NV\le\frac{2\tau}{3}<\frac13.
\]

Thus `U,V<Q=N^(1/2)` by large fixed margins. The reverse orientation is also source-legal; its failure is solely the missing residual gain.

## 10. Nonprimitive numerator descent

For each material frequency let

\[
D=(K_j,q),
\qquad q=Dq',
\qquad K_j=DK'_j.
\]

Then exactly

\[
e_q(K_j\overline{uv})=e_{q'}(K'_j\overline{uv}),
\qquad(K'_j,q')=1.
\]

On source-legal descended layers the four terms improve respectively by

\[
D^{-9/8},\quad D^{-1},\quad D^{-1},\quad D^{-7/8}.
\]

If descent is deep enough that one absorbed variable exceeds `q'`, use the trivial full descended-family bound

\[
(Q/D)UVN^{o(1)}.
\]

Writing `s` for the smaller absorbed-variable exponent, source failure gives

\[
\log_ND>\frac12-\beta+s.
\]

The G415 absorbed HB geometry has

\[
s>4\beta-2>2\beta-1,
\]

so every such deep layer satisfies `log_ND>beta-1/2`, which makes the trivial family exponent

\[
\frac12-\log_ND+\beta<1.
\]

Only `N^{o(1)}` exact gcd values occur for each frequency, and the original Poisson frequency/prefactor normalization is unchanged by descent.

## 11. Material frequencies and fixed N

The material nonzero-frequency length is

\[
H=N^{\beta-1/2+o(1)},
\]

and the original Poisson prefactor is `H^{-1}` at power scale. A cutoff `|j|<=HN^eta` therefore costs only `N^eta`; the tail is summable by smooth Fourier decay.

All Baker/Garaev energy estimates are uniform in the primitive numerator after exact descent. The fixed Goldbach target remains fixed inside `K'_j`; no average over `N` is introduced.

The inherited `j=0` layer is a separate parent zero-mode interface and is not silently folded into this reciprocal estimate.

## 12. Whole one-medium selector promotion

The absorbed Type-II theorem allows any divisor-bounded residual sequence. Therefore Route158's theorem-good-prime selector remains legal: replacing `gamma_r` by

\[
\frac{\gamma_r}{1+\Omega_G(r)}
\]

only decreases its size and does not change the coefficient-collision argument.

In the inherited one-medium anatomy the medium prime is unique and the residual contains no second medium prime, so the selected decomposition has selector weight exactly one. Hence the new tagged-cell estimate upgrades to the whole primitive-squarefree one-medium fiber.

## 13. Boundary ledger

- `beta=7/13`: inherited Route170 transition; the surviving collar has zero width. No new endpoint claim is needed.
- `tau=1-beta`: included at a fixed beta strictly below `13/24`; absorbed Type II saves. This is the weakest residual-gain edge.
- `tau=12beta-6`: Baker's old second term is exactly critical, but absorbed Type II gains a fixed power of `R`.
- `beta=13/24`: absorbed Type II still saves, but Baker's first pre-envelope Type-I term is critical at `tau=11/24`; no full endpoint promotion.
- all theorem statements are understood with inherited smooth/dyadic fixed margins and `N^{o(1)}` losses.

## 14. Finite exact validation

`check_g415.py` passes:

- 36,982 rational exponent cells;
- 20,000 coefficient-collision divisor tests;
- exact source-length inequalities;
- all four Type-II terms;
- the `R^{-11/48}` extraction;
- Type-I and prime-power exponents;
- deep-descent overlap;
- exact limiting sharpness;
- reverse-absorption no-gain.

The sampled worst residual-gain exponent is `2201/9552 > 11/48`, while the exact limiting corner gives equality `11/48`.

## Reusable statement

### Lemma G415-A — Baker Type-II signed-residual absorption

On the post-Route170 primitive-squarefree one-medium geometry, let an HB Type-II block have factors `M<=L`, `ML~P`, `P^(1/3)<<M<=P^(1/2)`, and let `gamma_r` be any divisor-bounded residual sequence on `r~R`. After convolving `r` with the smaller HB factor, all exact selector/smooth-weight collisions can be represented by a divisor-bounded one-variable coefficient `c_u`. Baker Lemmas 9–10 then give

\[
\sum_{q\sim Q}\max_{(a,q)=1}|T_q|
\ll N^{o(1)}
\left(
Q^{9/8}(PR)^{3/4}
+QU^{3/4}V
+QUV^{3/4}
+Q^{7/8}PR
\right),
\]

where `U=RM`, `V=L`. On

\[
7/13<\beta<13/24,
\qquad1-\beta\le\tau\le12\beta-6,
\]

this is

\[
\boxed{
\ll N^{o(1)}R^{-11/48}Q P^{11/12}R.
}
\]

The same statement is false with a uniform positive residual exponent if `r` is always convolved with the larger HB factor.

## Blind classification

Before comparison with G404, G415 classifies the **mechanism itself** as:

\[
\boxed{\text{POSITIVE, with the necessary “absorb into the smaller HB factor” qualifier.}}
\]

The final requested PASS / CORRECTED POSITIVE / PARTIAL / REFUTED label must be assigned only after this provisional is frozen and G404 is opened.

**Goldbach remains OPEN.**
