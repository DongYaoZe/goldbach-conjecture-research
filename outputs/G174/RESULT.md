# G174 RESULT — Banks–Shparlinski 2026 does not supply the full lattice-length saving required by Route090

Date: 2026-08-29  
Durable child: `goldbach-g174-260829`  
Logical session: `s_db72f6b720df3b4df54f0908`

## Executive verdict

**Classification: negative current-theorem certificate, with an exact near-match. No Goldbach closure.**

Banks–Shparlinski, *Multiple sums with the Möbius function*, QJM 77 (2026), 109–127, gives a striking family of fixed-target ternary Möbius estimates, including a third variable that can be much smaller than the other two. I mapped all of its main theorems and its strongest restricted-third-variable application to the exact Route090 lattice family.

The paper gets substantially closer to Route090 than a generic averaged-Chowla citation does, but it still does **not** cover any genuine fixed-power high-high box.

The main conclusions are:

1. For fixed short factors `(b,d)`, after the exact gcd decompositions
   \[
   g=(b,d),\qquad q=(a,c),
   \]
   every nonzero Route090 `q`-layer reduces **exactly** to a binary Banks–Shparlinski-type sum
   \[
   \sum_{b_0x+d_0y=N/(gq)} u_xv_y\,\mu(xy),
   \]
   with `b=gb_0`, `d=gd_0`, `(b_0,d_0)=1`. This is precisely the `H=1` endpoint which Banks–Shparlinski state in §7.6 remains out of reach and is a Chowla-type binary problem.

2. The Route090 off-diagonal second moment does admit a very close **ternary** embedding. If
   \[
   a_t=a_*+d_0t,\qquad c_t=c_*-b_0t,
   \]
   and `h=t-s`, then
   \[
   a_t-a_s-d_0h=0.
   \]
   Thus the paper's template can take
   \[
   n_1=a_t,\quad n_2=a_s,\quad n_3=h,
   \quad f(n_1)=n_1,\quad g(n_2)=-n_2,\quad P(h)=-d_0h.
   \]
   Its arbitrary bounded first-two-variable weights can absorb `mu(c_t)` and `mu(c_s)`. On the clean pairwise-coprime squarefree subfamily, however, the Banks–Shparlinski coefficient becomes the desired four-Möbius correlation multiplied by an **extra `mu(h)`**. Their theorems have no arbitrary weight in the third variable, so this is not the Route090 off-diagonal itself.

3. That extra `mu(h)` is not merely a formal dead end: one can try to remove it by the exact divisor-convolution identity
   \[
   1=\mu*\tau,
   \qquad
   1(h)=\sum_{kd=h}\tau(k)\mu(d).
   \]
   For each fixed `k`, the inner `d`-sum again has a valid linear Banks–Shparlinski third-variable phase. But summing the resulting theorem bounds over `k` spends the whole available one-dimensional power saving. Unconditionally one is still at `T^2` up to logarithms; even under the paper's strongest zero-free/GRH inputs this natural repair returns `T^2` up to subpower/log factors after absolute aggregation over `k`.

4. More fundamentally, Route090 needs a **full lattice-length saving**. For the dominant `g=1` layer let
   \[
   T\asymp \frac{N}{BD}=N^\delta,
   \qquad BD=N^{1-\delta},\quad \delta>0.
   \]
   There are `~BD=N/T` short-factor pairs and the trivial off-diagonal volume per pair is `T^2`; the desired second moment is only `N polylog N`, so one needs roughly `T` rather than `T^2` per pair on average.

   Banks–Shparlinski's mechanism gives cancellation principally in **one third Möbius variable**. Even in an unrealistically favorable support-sensitive clean-coprime model, if a length-`T` third-variable sum is bounded by `T^theta`, the first two injective-variable Parseval/L1 cost is still `T`, so one gets
   \[
   T^{1+\theta}
   \]
   per `(b,d)` and therefore
   \[
   N T^\theta
   \]
   after summing the `N/T` short-factor pairs. Diagonal order requires `theta=0` up to logarithms. The actual values are much larger:
   - Theorem 2.1: effectively `theta=1` with arbitrary logarithmic saving;
   - no-Siegel-zero version: `theta=1-o(1)`;
   - published GRH consequence of Theorem 2.2: `theta=7/8`;
   - even granting the raw clean-coprime GRH Fourier exponent from Lemma 3.4 gives only `theta=3/4`.

   Thus every fixed `delta>0` still leaves a positive power above `N`.

5. The paper is genuinely **fixed-target uniform**: `M` is arbitrary, and linear functions with the Route slopes are allowed. For a power box `T=N^delta`, its long-third-variable size condition is also satisfied. So the first failure is **not** “wrong target”, “wrong sign of slope”, or “third variable too short”. The first unavoidable failures are coefficient class (`mu(product)` forces a third Möbius sign and extra coprimality) and, even after granting those away, insufficient power normalization.

6. Banks–Shparlinski has no theorem that simultaneously averages the varying short factors `(b,d)` or the varying slopes `(b_0,d_0)`. If `b,d` are left variable, the Route equation `ba+dc=N` is bilinear rather than of the paper's separable form `f(n_1)+g(n_2)+P(n_3)=M`. Therefore the theorem has to be applied after fixing `(b,d)` (or a comparably thin slope family), and the necessary `b,d` aggregation remains outside the theorem.

Accordingly:

> **No unconditional or stated conditional Banks–Shparlinski theorem supplies a complete power-scale Route090 high-high box. The exact closest object is the `H=1` binary `q`-layer; the closest ternary object is a `mu(h)`-twisted Route090 off-diagonal. Even an idealized coefficient-perfect transfer has only one-dimensional cancellation and misses diagonal order by a fixed positive power whenever `T=N^delta`, `delta>0`.**

Goldbach remains open.

---

## 1. Route090 normalization to be met

Use `N` for the fixed even Goldbach target. A smooth high-high box has

\[
a\asymp A,\qquad c\asymp C,\qquad
b\asymp B,\qquad d\asymp D,
\]
with

\[
AB\asymp CD\asymp N.
\]
Write

\[
A=N^\alpha,\qquad C=N^\gamma,
\qquad AC=N^{1+\delta},\qquad BD=N^{1-\delta},
\]
so

\[
\delta=\alpha+\gamma-1.
\]
For a genuine power high-high box, `delta>0` is fixed.

The fixed-short-factor sum is

\[
M_{b,d}(N)
=\sum_{ba+dc=N}\mu(a)\mu(c)W_{b,d}(a,c).
\]

Put

\[
g=(b,d),\quad b=gb_0,\quad d=gd_0,
\quad (b_0,d_0)=1.
\]
Only `g|N` contributes. Dividing by `g`, choose one solution `(a_*,c_*)` to

\[
b_0a+d_0c=N/g.
\]
All solutions are

\[
a_t=a_*+d_0t,\qquad c_t=c_*-b_0t.
\tag{1.1}
\]
In a macroscopic smooth box the active lattice length is

\[
T_{b,d}\asymp \frac{Ng}{BD}.
\tag{1.2}
\]
The dominant `g=1` layer therefore has

\[
T\asymp \frac{N}{BD}=N^\delta.
\tag{1.3}
\]

Route090's second moment is

\[
\sum_{b\asymp B}\sum_{d\asymp D}|M_{b,d}(N)|^2.
\tag{1.4}
\]
The `t_1=t_2` diagonal sums to

\[
\ll N\log^{O(1)}N,
\]
whereas the trivial full second moment is

\[
\ll \frac{N^2}{BD}N^{o(1)}
=N^{1+\delta+o(1)}.
\tag{1.5}
\]
Thus a fixed-power box requires a full factor `N^delta`, i.e. essentially one full lattice-length factor `T`, beyond the trivial correlation volume.

This is the quantitative standard used below. A theorem which only turns `T^2` into `T^2/log^C T`, or even into `T^{2-eta}` with `eta<1`, does not meet Route090.

---

## 2. Banks–Shparlinski setup and all main theorems

The paper studies

\[
\mathbf S_\mu(\mathbf D;M)
=\sum_{\substack{n_1\in\mathcal A,\ n_2\in\mathcal B,\ n_3\in\mathcal N\\
 f(n_1)+g(n_2)+\mathcal P(n_3)=M}}
 u_{n_1}v_{n_2}\,\mu(n_1n_2n_3),
\tag{2.1}
\]
where

- `u,v` are arbitrary complex 1-bounded weights;
- `f,g` are injective on their weighted supports;
- `P` is an integer-valued bracket polynomial (or, in stronger results, an ordinary polynomial/linear polynomial);
- the target `M` is a fixed arbitrary integer.

The trivial bound is

\[
|\mathbf S_\mu|\le \min(|\mathcal A|,|\mathcal B|)|\mathcal N|.
\]

For clarity in this section write `U,V,H` for the paper's first two interval endpoints and third-variable length.

### Theorem 2.1 — long third interval

For

\[
\mathcal A=[1,U],\quad \mathcal B=[1,V],\quad \mathcal N=[1,H],
\]
with

\[
\log H\ge (\log\max(U,V))^\varepsilon
\]
for some fixed `epsilon>0`, and arbitrary fixed bracket-polynomial complexity, the theorem gives for every `C>0`

\[
\mathbf S_\mu(\mathbf D;M)
\ll (U+V)H(\log H)^{-C}
\tag{2.2}
\]
uniformly in `M`.

This is arbitrary logarithmic cancellation, not a fixed power saving from the natural ternary volume.

### Theorem 2.2 — stronger zero hypotheses, linear `P`

Under the same long-interval hypotheses and with `P` linear:

1. If Siegel zeros do not exist,
   \[
   \mathbf S_\mu\ll (U+V)H\exp(-c\sqrt{\log H}).
   \tag{2.3}
   \]
2. If all Dirichlet `L`-functions are zero-free in `sigma>=sigma_*<1`,
   \[
   |\mathbf S_\mu|
   \le (U+V)H^{c(\sigma_*)+o(1)},
   \tag{2.4}
   \]
   where the displayed piecewise exponent in the paper satisfies
   \[
   c(\sigma_*)\ge \frac78.
   \]
   Under GRH, equality at the best endpoint gives
   \[
   |\mathbf S_\mu|\le (U+V)H^{7/8+o(1)}.
   \tag{2.5}
   \]

The paper's underlying Möbius Fourier input, Lemma 3.4, is stronger before the coprimality-balancing argument: under GRH its third-variable exponential sum is `H^{3/4+o(1)}`. I will even grant that raw `3/4` exponent in a clean-coprime model below; it is still insufficient for Route090.

### Theorem 2.4 — short third interval

For

\[
\mathcal N=(X,X+H],\qquad H\ge X^{5/8+\varepsilon},
\]
with polynomial `P` and polynomially bounded first-variable endpoints, the theorem again gives

\[
\mathbf S_\mu\ll (U+V)H(\log X)^{-C}.
\tag{2.6}
\]

This extends the location/range of the third variable but does not strengthen the relative saving.

### §7.6 — one small variable, closest advertised binary approximation

For

\[
S_\mu(H,N)
=\sum_{n_1+n_2+n_3=N\atop n_3\le H}\mu(n_1n_2n_3),
\tag{2.7}
\]
the paper obtains:

- if
  \[
  H\ge \exp((\log N)^\varepsilon),
  \]
  then
  \[
  S_\mu(H,N)\ll NH(\log N)^{-C}
  \tag{2.8}
  \]
  after adjusting the requested log power;
- under no Siegel zeros, `NH exp(-c sqrt(log H))`;
- under a fixed zero-free half-plane, `NH^{c(sigma_*)+o(1)}`.

The authors explicitly state that `H=1` remains out of reach and is a variant of the Chowla problem.

For Route090, this last sentence is not merely philosophical: the exact fixed-`(b,d)` decomposition below lands precisely at an `H=1` binary object.

---

## 3. Exact fixed-`(b,d)` reduction to the Banks–Shparlinski binary endpoint

This is the cleanest exact map.

Fix `(b,d)` and `g=(b,d)`, with `g|N`. Write

\[
b=gb_0,\qquad d=gd_0,\qquad N=gN_0,
\quad (b_0,d_0)=1.
\]

A nonzero Route090 term has `mu(a)mu(c) != 0`, so `a,c` are squarefree. Put

\[
q=(a,c),\qquad a=qx,\qquad c=qy.
\]
Because `a,c` are squarefree and `q` is their gcd,

\[
(q,x)=(q,y)=(x,y)=1,
\]
and

\[
\mu(a)\mu(c)
=\mu(qx)\mu(qy)
=\mu(q)^2\mu(x)\mu(y)
=\mu(xy).
\tag{3.1}
\]
The additive equation becomes

\[
b_0x+d_0y=\frac{N_0}{q},
\tag{3.2}
\]
so necessarily `q|N_0`.

Hence, after grouping by the unique `q=(a,c)`, every fixed `(b,d)` block has the exact form

\[
M_{b,d}(N)
=\sum_{q\mid N_0}
\sum_{b_0x+d_0y=N_0/q}
\widetilde W_{q,b,d}(x,y)\,\mu(xy),
\tag{3.3}
\]
with the separate restrictions `(x,q)=(y,q)=1` and the dyadic/smooth support inherited from `(a,c)`.

The possible two-variable smooth weight causes no conceptual obstruction here. Because `b_0x+d_0y=N_0/q` and `d_0` is fixed, each admissible `x` determines at most one `y`; after normalizing logarithmic amplitudes, the joint weight may be encoded into one 1-bounded first-variable weight, with the other weight used for the remaining support restrictions.

Now compare (3.3) with Banks–Shparlinski (2.1). Take

\[
f(x)=b_0x,\qquad g(y)=d_0y,
\]
which are injective, and freeze the third variable at `n_3=1`. Then `mu(xy n_3)=mu(xy)` and the target is `N_0/q`.

Therefore (3.3) is **exactly the binary `H=1` endpoint of their framework**, up to the harmless outer divisor sum `q|N_0` and bounded smooth weights.

The outer `q`-sum cannot create a theorem that is absent at each binary layer. It has only `N^{o(1)}` layers, but there is no Banks–Shparlinski theorem to apply when the third interval is the singleton `{1}`. Their §7.6 explicitly identifies this endpoint as out of reach.

This also tracks the fixed-target issue correctly: their theorem is uniform in the fixed integer target. The obstruction is not that `N_0/q` is fixed; it is that the third Möbius averaging dimension has disappeared.

---

## 4. Exact ternary near-match for the Route090 off-diagonal

Squaring one fixed `(b,d)` lattice sum gives, with `h=t-s`, the off-diagonal coefficient

\[
\mu(a_t)\mu(c_t)\mu(a_s)\mu(c_s),
\qquad t\ne s,
\tag{4.1}
\]
where `(a_t,c_t)` is given by (1.1).

Since

\[
a_t-a_s=d_0(t-s)=d_0h,
\]
we have the exact linear equation

\[
a_t-a_s-d_0h=0.
\tag{4.2}
\]
Split positive and negative `h`; by interchanging `t,s`, it is enough to discuss `h>0`.

Equation (4.2) fits Banks–Shparlinski perfectly at the geometric level:

\[
n_1=a_t,\qquad n_2=a_s,\qquad n_3=h,
\]
\[
f(n_1)=n_1,\qquad g(n_2)=-n_2,\qquad
\mathcal P(n_3)=-d_0n_3,\qquad M=0.
\tag{4.3}
\]

Important favorable facts:

- `f` and `g` are injective;
- negative slope is allowed because `f,g` map to `Z`;
- `P` is an ordinary linear polynomial, so Theorems 2.1, 2.2 and 2.4 all meet their polynomial-type hypothesis;
- all parameters may depend on the fixed box and fixed `(b,d)`; the theorem constants do not depend on the particular linear slope;
- for a power box `h<=T=N^delta`, Theorem 2.1's condition
  \[
  \log T\ge(\log\max(U,V))^\varepsilon
  \]
  is satisfied for any fixed `delta>0` by choosing any fixed `0<epsilon<1` and taking `N` large.

Thus the theorem is not being rejected on a superficial range or sign mismatch.

### 4.1 Coefficient class: the extra third Möbius sign

Because `a_t` determines `t`, it also determines `c_t`; similarly `a_s` determines `c_s`. Therefore the arbitrary 1-bounded weights may take schematically

\[
u_{a_t}=\mu(c_t)\times(\text{smooth weight}),
\qquad
v_{a_s}=\mu(c_s)\times(\text{smooth weight}).
\tag{4.4}
\]

On the favorable subfamily where `a_t,a_s,h` are squarefree and pairwise coprime, the Banks–Shparlinski coefficient becomes

\[
u_{a_t}v_{a_s}\mu(a_ta_sh)
=
\mu(a_t)\mu(c_t)\mu(a_s)\mu(c_s)\,\mu(h)
\times(\text{smooth weight}).
\tag{4.5}
\]

The Route090 off-diagonal (4.1) has **no `mu(h)` factor**.

Moreover, outside the pairwise-coprime subfamily the discrepancy is worse: `mu(a_ta_sh)` vanishes when two arguments share a prime, while the product of the separate Möbius values in Route090 need not vanish. A complete transfer would therefore require additional gcd stratification over quantities dividing differences such as `d_0h`.

This is a genuine direct-theorem mismatch.

### 4.2 The mismatch can be attacked, but not strongly enough

It would be too quick to stop at the extra `mu(h)`. There is an exact identity

\[
1=\mu*\tau,
\qquad
1(h)=\sum_{kd=h}\tau(k)\mu(d).
\tag{4.6}
\]
Hence for any off-diagonal correlation `C(h)`,

\[
\sum_{h\le T}C(h)
=
\sum_{k\le T}\tau(k)
\sum_{d\le T/k}\mu(d)C(kd).
\tag{4.7}
\]

For each fixed `k`, equation (4.2) becomes

\[
a_t-a_s-d_0kd=0,
\tag{4.8}
\]
so `d` is now exactly a third Banks–Shparlinski Möbius variable with a linear polynomial `P(d)=-d_0kd`.

Thus the unwanted third Möbius sign is, in a clean model, **formally removable by a divisor convolution**. This is the most constructive transfer I found.

But it does not produce the required power. Suppose optimistically that an inner length `H=T/k` Banks–Shparlinski estimate had support-sensitive size

\[
\ll T\,H^\theta
\tag{4.9}
\]
for some `theta<1`, where the leading `T` is the best first-two-variable L1/Parseval scale. Then (4.7), after the only aggregation supplied by the theorem (absolute summation in `k`), gives

\[
\ll T^{1+\theta}
\sum_{k\le T}\tau(k)k^{-\theta}
\ll T^{1+\theta}T^{1-\theta}\log^{O(1)}T
=T^2\log^{O(1)}T.
\tag{4.10}
\]

So the divisor-convolution repair spends the entire one-dimensional power saving. For the unconditional `theta=1` with logarithmic saving, the same calculation gives `T^2` times only logarithmic factors/savings.

Therefore even the natural algebraic repair of the coefficient mismatch does not create the missing full `T` factor.

---

## 5. Quantitative no-box criterion: one-dimensional cancellation cannot reach diagonal order

The coefficient issue above is already enough to block a direct theorem invocation. To test whether the **technology itself** could nevertheless cover a Route090 power box after favorable repairs, grant all of the following:

1. every required gcd/coprimality decomposition costs only `N^{o(1)}`;
2. the extra `mu(h)` is somehow removed without loss;
3. the theorem is improved from interval-endpoint dependence to the actual `T`-sized sparse supports of the two lattice endpoints;
4. logarithmic weights and smooth partitions cost only `N^{o(1)}`;
5. the bound may be applied uniformly for every fixed `(b,d)`.

This is much more favorable than the published theorem.

There is also a structural reason to view the published architecture as essentially one-cancellation-dimensional. The theorem is uniform for **arbitrary** 1-bounded `u,v`; on squarefree coprime support those weights can neutralize or arbitrarily alter the first two Möbius signs. Consequently the uniform theorem cannot rely on systematic cancellation from those two signs. Its compulsory arithmetic cancellation is carried by the third Möbius variable, exactly as the proof through the third-variable exponential sum and first-two-variable Parseval bounds reflects.

For a fixed `(b,d)`, the two endpoint supports each have cardinality `~T`. Orthogonality plus injectivity gives a natural first-two-variable L1 scale `T`: this is exactly the Cauchy/Parseval mechanism visible in the Banks–Shparlinski proof. If the third Möbius variable of length `T` is bounded by `T^theta`, the optimistic block estimate is

\[
|\text{offdiag}_{b,d}|\ll T^{1+\theta}N^{o(1)}.
\tag{5.1}
\]

The number of dominant `g=1` short-factor pairs is

\[
BD\asymp \frac NT.
\tag{5.2}
\]
Thus the aggregate second-moment scale supplied by such a theorem is

\[
\frac NT\,T^{1+\theta}
=N T^\theta.
\tag{5.3}
\]

Route090 needs

\[
N\log^{O(1)}N.
\tag{5.4}
\]
For

\[
T=N^\delta,\qquad \delta>0\ \text{fixed},
\]
(5.3) has exponent

\[
1+\theta\delta.
\tag{5.5}
\]
Consequently a fixed-power Route090 box requires, from this one-third-variable architecture,

\[
\boxed{\theta=0\quad\text{up to logarithms}.}
\tag{5.6}
\]

Banks–Shparlinski is nowhere near `theta=0`:

| Input | optimistic effective third-variable exponent `theta` | aggregate Route090 scale |
|---|---:|---:|
| Theorem 2.1 | `1` with `log^{-C}` | `N T / log^C` |
| no Siegel zero | `1-o(1)` | `N T^{1-o(1)}` |
| Theorem 2.2 under GRH | `7/8` | `N T^{7/8+o(1)}` |
| even raw Lemma 3.4 under GRH, clean coprime | `3/4` | `N T^{3/4+o(1)}` |

Every row exceeds `N polylog N` by a fixed power when `delta>0`.

This is stronger than saying that the exact coefficient classes fail: even a hypothetical coefficient-perfect support-sensitive transfer of the paper's strongest analytic ingredient does not close a power box.

---

## 6. Literal theorem exponents are worse

The optimistic calculation in §5 replaced the paper's first interval endpoints by the actual number `T` of lattice points. The published theorem does **not** do this.

In the high-high exponent notation

\[
A=N^\alpha,\qquad C=N^\gamma,
\qquad \delta=\alpha+\gamma-1,
\qquad m=\min(\alpha,\gamma),
\tag{6.1}
\]
we may choose the same-coordinate embedding on whichever side is shorter: `(a_t,a_s)` has ambient endpoint `A`, while `(c_t,c_s)` has ambient endpoint `C`. Thus the **most favorable** literal theorem choice has endpoint size `N^m` with `m=min(alpha,gamma)`, even though the support occupies only an arithmetic progression of cardinality `T=N^delta`.

### 6.1 Literal Theorem 2.1

Per `(b,d)` the theorem gives at best

\[
N^m T(\log N)^{-C}.
\]
Multiplying by `BD=N/T` gives

\[
N^{1+m}(\log N)^{-C}.
\tag{6.2}
\]
No fixed log power removes the factor `N^m`.

### 6.2 Literal GRH Theorem 2.2

Per `(b,d)` the stated conditional theorem gives

\[
N^mT^{7/8+o(1)}.
\]
After all `(b,d)`,

\[
N^{1+m-\delta/8+o(1)}.
\tag{6.3}
\]
To be at most `N^{1+o(1)}` would require

\[
\boxed{m\le \delta/8.}
\tag{6.4}
\]
But in the strict high-high region

\[
m\ge\frac12,
\qquad 0<\delta\le1,
\]
so `delta/8<=1/8`. Inequality (6.4) is impossible.

This is the cleanest **literal published-theorem exponent mismatch**.

The support-sensitive calculation of §5 is much kinder to the proposed application and is therefore the more meaningful “closest inequality”; it still fails.

---

## 7. Calibration at the first post-BC collar

G168 identifies the first symmetric post-Bettin–Chandee collar at

\[
A=C=N^t,
\qquad t>\frac{17}{33},
\]
with the direct BC endpoint at

\[
t=\frac{17}{33}.
\]
There

\[
\delta=2t-1=\frac1{33}
\]
at the boundary calibration.

Grant the highly optimistic support-sensitive transfer from §5.

- Unconditional Banks–Shparlinski strength gives second-moment scale
  \[
  N^{1+1/33}/\log^C N=N^{34/33}/\log^C N.
  \]
- Published GRH Theorem 2.2 strength gives
  \[
  N^{1+(7/8)(1/33)+o(1)}
  =N^{271/264+o(1)}.
  \]
- Even the raw clean-coprime GRH Fourier exponent `3/4` would give
  \[
  N^{1+(3/4)(1/33)+o(1)}
  =N^{45/44+o(1)}.
  \]

All are still a fixed positive power above the `N polylog N` Route090 target.

So Banks–Shparlinski does not fill even the **first** relative-open high-high collar left by Route088/BC.

---

## 8. Theorem-by-theorem Route090 map

### 8.1 Theorem 2.1

**What matches:**

- fixed target `M`: yes;
- arbitrary signs in first two slots via bounded `u,v`: yes;
- large linear slopes `b_0,d_0`: allowed through injective `f,g` or linear `P`;
- a power third length `T=N^delta`: safely inside the long-interval range;
- smooth support restrictions: can be placed in `u,v` after normalization.

**First exact mismatch:** Route090's binary `q`-layer has no third variable; the off-diagonal ternary embedding acquires `mu(h)` and extra cross-coprimality.

**Even after granting the mismatch away:** only logarithmic relative saving from a `T^2` correlation volume, whereas diagonal order needs a factor `T`.

**Verdict:** no power box.

### 8.2 Theorem 2.2

The Route off-diagonal has a linear third polynomial, so this is the paper's strongest theorem structurally relevant to G174.

**No Siegel zero:** `exp(-c sqrt(log T))` is subpower and cannot erase a fixed `T=N^delta` gap.

**Fixed zero-free half-plane / GRH:** the best stated exponent is `7/8`; even after support-sensitive idealization the summed second moment is `N T^{7/8+o(1)}`. The literal published theorem is worse and would require the impossible inequality `m<=delta/8`.

**Verdict:** no power box even conditionally under the paper's strongest stated zero hypothesis.

### 8.3 Theorem 2.4

This theorem is useful when the third Möbius variable lies in a genuine short interval `(X,X+H]` with

\[
H\ge X^{5/8+\varepsilon}.
\]
A dyadic displacement packet `h~H_0` can satisfy this when its width is sufficiently large, and the Route polynomial remains linear.

But the theorem's conclusion is again only

\[
(U+V)H\log^{-C}X.
\]
Partitioning the full displacement range into shorter windows cannot manufacture the missing full lattice factor; summing the windows restores the same correlation volume up to logs.

**Verdict:** improves localization in the third variable, not the strength needed by Route090.

### 8.4 §7.6 restricted-third-variable result

This is the closest result in the paper conceptually. It proves strong logarithmic cancellation for a fixed target while a third Möbius variable ranges down to

\[
H\ge\exp((\log N)^\varepsilon).
\]
Every genuine Route090 power lattice `T=N^delta` comfortably exceeds this threshold. Thus **third-variable length is not the obstruction**.

However:

- the exact Route090 `q`-layer is the forbidden `H=1` binary endpoint;
- using the second-moment displacement as the third variable inserts `mu(h)`;
- removing that sign by the natural `mu*tau=1` convolution loses the available one-dimensional saving after the outer divisor sum;
- the result gives no average over the varying `(b,d)` slopes.

**Verdict:** exact near-match, but still no complete high-high box.

---

## 9. Gcd, congruence, coefficient, and sign ledger

The task packet asks that these not be hidden. The exact status is:

### Short-factor gcd `g=(b,d)`

- Only `g|N` contributes.
- The lattice length is `T_g~Ng/(BD)`.
- Summing the Route090 diagonal over the `g` layers costs only divisor/polylog factors.
- Banks–Shparlinski does not average `g`; one applies a theorem after fixing the slope pair.

### Möbius-divisor gcd `q=(a,c)`

- On nonzero Möbius support, `q` is squarefree.
- Writing `a=qx,c=qy` gives pairwise coprime `q,x,y` and exactly removes the repeated `mu(q)` sign:
  `mu(a)mu(c)=mu(xy)`.
- `q|N/g`.
- This yields the exact binary decomposition (3.3).

### Cross-gcds in the squared moment

- Banks–Shparlinski uses `mu(n_1n_2n_3)`, which vanishes when its variables share a prime.
- Route090 has a product of **separate** Möbius values, so shared primes between different lattice endpoints are allowed when each endpoint itself is squarefree.
- In the `a_t,a_s,h` embedding, common divisors divide quantities such as `a_t-a_s=d_0h`; a complete transfer would need an additional gcd/divisor stratification.
- No such stratification can improve the one-dimensional exponent deficit identified in §5; at best it introduces divisor losses. The negative normalization conclusion therefore survives even after granting this bookkeeping for free.

### Congruence progression of lattice endpoints

- `a_t` lies in one progression modulo `d_0`; `c_t` lies in one progression modulo `b_0`.
- The paper's Lemma 3.1 is uniform in arithmetic progressions, and its main theorem permits arbitrary support weights. Thus progression location is not the first blocker.
- However, the published theorem is stated in terms of the **ambient endpoints** `U,V`, not the cardinality of a sparse progression support. This worsens the literal exponent as in §6.

### Signs and negative slopes

- `g(n_2)=-n_2` is allowed; there is no positivity requirement on the integer-valued injective maps.
- Hence the anti-parallel nature of the two Route lattice endpoints is not itself a theorem failure here.
- The critical sign mismatch is the unavoidable third Möbius factor `mu(h)` in the direct ternary embedding.

### Logarithmic weights `w_b,w_d`

- They cost only fixed powers of `log N` after dyadic normalization.
- They are not a source of a missing power and cannot rescue one.

---

## 10. Why the theorem cannot simply average `b,d` for us

One might hope to use the broad injective-functions formulation to put the short-factor family itself into the Banks–Shparlinski variables. That does not match the theorem.

Before fixing `b,d`, Route090 is governed by

\[
ba+dc=N.
\tag{10.1}
\]
This is bilinear in `(b,a)` and `(d,c)`. Banks–Shparlinski requires one separable additive equation

\[
f(n_1)+g(n_2)+P(n_3)=M
\tag{10.2}
\]
with one natural-number variable in each slot and injective `f,g` on their supports.

Encoding a pair `(b,a)` as a single variable while taking `f=ba` loses injectivity because many factorizations have the same product. Taking the product `n_1=ba` restores injectivity of `f(n_1)=n_1` only by recombining the divisor factorization, which returns to the original Goldbach/product coefficient and discards the Route090 two-Möbius lattice structure.

Likewise putting `b` or `d` directly into the paper's third Möbius slot would incorrectly add a Möbius coefficient to a dense logarithmic short factor.

Therefore the valid direct theorem interface fixes `(b,d)` first. Banks–Shparlinski supplies no cancellation across the resulting `BD` slope family. That is exactly why the aggregation in (5.2) must be restored outside the theorem.

---

## 11. Closest exponent inequality and first mismatch

There are two useful ways to state the closest approach.

### Literal published theorem

Under the strongest published GRH specialization, after summing `(b,d)` the exponent is

\[
1+m-\frac\delta8,
\qquad m=\min(\alpha,\gamma).
\]
The Route090 target would require

\[
m\le\frac\delta8,
\]
which is impossible throughout high-high because `m>=1/2` and `delta<=1`.

### Optimistic technology-level transfer

If one grants away endpoint sparsity, coefficient mismatch and gcd bookkeeping, the paper's published GRH exponent yields

\[
\boxed{
\sum_{b,d}|M_{b,d}|^2
\lesssim N^{1+(7/8)\delta+o(1)}
}
\tag{11.1}
\]
rather than `N polylog N`.

Even granting the stronger raw clean-coprime GRH Möbius Fourier exponent gives only

\[
\boxed{
N^{1+(3/4)\delta+o(1)}.
}
\tag{11.2}
\]

Thus the **closest quantitative mismatch** is not a tiny logarithm: for every fixed `delta>0`, a positive fraction of the entire lattice-length exponent remains.

The analytic feature missing from Banks–Shparlinski is therefore not “better Möbius orthogonality in one variable”. Route090 needs cancellation that uses the **two-dimensional `(t,h)`/two-endpoint structure jointly**, or cancellation across the `(b,d)` slope family, strong enough to replace a `T^2` off-diagonal volume by `T polylog`.

---

## 12. Relation to G169 and why this audit adds information

G169 showed that standard averaged Chowla/Elliott estimates are quantitatively too weak because they give only logarithmic relative savings from an `H*T~T^2` correlation volume.

Banks–Shparlinski is a materially different theorem family:

- it is fixed-target rather than almost-all-target;
- it allows arbitrary injective affine maps and large slopes;
- it puts a genuine Möbius function in a third variable;
- under zero-free hypotheses it offers a genuine power saving in that one variable.

Therefore it deserved a separate audit.

The new conclusion is sharper:

> Even this more flexible fixed-target ternary Möbius technology remains intrinsically one-cancellation-dimension short of Route090. The exact binary `q`-layer is its forbidden `H=1` endpoint; promoting the Route displacement to the third variable gives a very close `mu(h)`-twisted ternary problem; and even an idealized coefficient-perfect version with the paper's strongest third-variable power exponent leaves `N T^theta`, not `N polylog`.

So G174 does not merely repeat “averaged Chowla is logarithmic”. It identifies exactly how a modern **multiple-Möbius fixed-target theorem** touches Route090 and exactly why the normalization still fails.

---

## 13. What kind of theorem would be enough

The Banks–Shparlinski comparison suggests a precise upgrade.

A useful new result would have to control, uniformly in the fixed target and the Route slope family, an unweighted linked autocorrelation such as

\[
\sum_{t,h}
\mu(a_*+d_0t)\mu(c_*-b_0t)
\mu(a_*+d_0(t-h))\mu(c_*-b_0(t-h))
W(t,h)
\]
by

\[
\ll T\log^{O(1)}N
\tag{13.1}
\]
per average short-factor pair, or prove the corresponding aggregate directly:

\[
\sum_{b\asymp B,d\asymp D}|M_{b,d}(N)|^2
\ll N\log^{O(1)}N.
\tag{13.2}
\]

Equivalently, a theorem could average simultaneously over the changing slopes `(b_0,d_0)` and exploit the two endpoint Möbius signs before Cauchy/absolute aggregation.

A theorem whose only genuinely cancelling input is

\[
\sum_{h\le T}\mu(h)e(P(h))\ll T^\theta
\]
with any fixed `theta>0`, while treating the two endpoint variables only by Parseval/Cauchy, cannot by itself meet (13.1) for `T=N^delta`.

This is the weakest structural lesson G174 can safely promote.

---

## 14. Source and status record

Primary source audited:

- William D. Banks and Igor E. Shparlinski, **“Multiple sums with the Möbius function”**, *The Quarterly Journal of Mathematics* **77** (2026), no. 1, 109–127, DOI `10.1093/qmath/haaf049`; arXiv:2506.08787v1 (10 Jun 2025). The full arXiv theorem/proof/application text was read, including Theorems 2.1, 2.2, 2.4, Lemmas 3.1/3.3/3.4/3.6, and §7.6.

Project sources audited:

- Routes085/086/089/090/093;
- G162/G167/G168/G169 RESULT+TRACE.

Status labels:

- **PROVED algebraically:** fixed-`(b,d)`/`q=(a,c)` binary decomposition (3.3); lattice cross-pair relation (4.2); divisor-convolution identity (4.6).
- **LITERATURE:** Banks–Shparlinski theorem statements and conditional exponents.
- **PROVED normalization comparison:** a one-third-variable bound `T^theta` combined with first-two-variable Parseval scale `T` aggregates to `N T^theta`; any fixed `theta>0` fails Route090 for fixed `delta>0`.
- **NEGATIVE CURRENT-THEOREM CERTIFICATE:** no theorem in the audited Banks–Shparlinski paper covers a complete fixed-power Route090 high-high box.
- **NOT CLAIMED:** impossibility of a future refinement of their method; lower bounds for the Route090 off-diagonal; Goldbach resolution.

Goldbach remains open.
