# U66 — proportional shared-giant resonance has harmless total mass

Date: 2026-09-07. Status: **proved power-saving estimate for the classified resonance block**.

U65 classifies every shared-giant resonance in the active packet as

$$
r_1=as,\quad r_2=bs,\quad h_1=ak,\quad h_2=bk,
$$
with `(a,b)=1`, and with the common giant prime `pi`. This block can be counted directly rather than included in the full shared-giant absolute ledger.

Assume the physical coefficient envelope

$$
|a_{q,h}| \le M_N w(|h|/H),\qquad
w(t)=(1+t)^{-s},\quad s>2,\quad M_N=N^{o(1)}.
$$

For fixed `a,b`, put `m=max(a,b)`. The proportional h-weight satisfies

$$
W(a,b):=\sum_{k\ne0}w(|ak|/H)w(|bk|/H)\ll H/m.
$$

The number of admissible positive `s` with `as,bs` both in the residual dyadic interval `[R,2R]` is at most `R/m+1`. Summing over all `a,b` with `m<=2R`, and overcounting the squarefree and Omega restrictions, gives

$$
\sum_{a,b}\left(R/m+1\right)W(a,b)
\ll RH\log(2R)+RH
\ll RH\log N.
$$

There are at most `G` giant primes. Since `RG=Q` and `QH=P`, the complete coefficient mass of the resonance pairs is therefore

$$
\sum_{\text{shared resonance pairs}}|a_{q_1,h_1}a_{q_2,h_2}|
\ll M_N^2\,GRH\log N
\ll P N^{o(1)}.
\tag{U66.1}
$$

On this block `A_N=0`, so the reciprocal kernel is bounded by the hard-prime length `P N^{o(1)}`. Hence the resonance contribution to the A016 quadratic form obeys

$$
|\mathcal C_{\rm res}|\ll P^2N^{o(1)}.
\tag{U66.2}
$$
Using the exact A016 weighted-Cauchy prefactor `L_P/H^2` with `L_P<<P N^{o(1)}`,

$$
|T_{\rm res}|
\ll \left(\frac{P}{H^2}\,P^2\right)^{1/2}N^{o(1)}
=\frac{P^{3/2}}{H}N^{o(1)}
=Q P^{1/2}N^{o(1)}.
\tag{U66.3}
$$

Since `Q=N^(1/2)` and `P=N^beta`, the exponent is

$$
\frac12+\frac\beta2
\in\left(\frac{25}{32},\frac{19}{24}\right)
\quad\text{for }9/16<\beta<7/12,
$$
which is a fixed power below 1. Thus the classified shared-giant resonance block is harmless on the entire strip, independently of the still-open nonresonant covariance theorem.

Goldbach remains **OPEN**.

## 1. The h-weight estimate

Let `m=max(a,b)`. Since `w` is decreasing and `m` is at least both `a` and `b`,

$$
W(a,b)\le 2\sum_{j\ge1}(1+mj/H)^{-s}\ll H/m.
$$

This remains valid for `m>H`: then the sum is even smaller, of order `(H/m)^s`.

## 2. Counting the residual proportional fibers

For fixed `a,b`, the conditions `R<=as,bs<=2R` imply `s` lies in an interval of length at most `R/m`; adding one endpoint gives at most `R/m+1` choices. The squarefree condition, `(s,ab)=1`, and `Omega(as)=Omega(bs)=7` can only reduce this count.

The number of ordered positive pairs `(a,b)` with `max(a,b)=m` is at most `2m`. Therefore

$$
\sum_{a,b}(R/m+1)H/m
\ll \sum_{m\le 2R}2m(R/m+1)H/m
\ll RH\log(2R)+RH.
$$

The sign choices `k<0` only add a factor 2. The active condition excludes `k=0`; for giant primes in the centered packet, `pi>H`, so no nonzero proportional `h_i` is divisible by `pi`.

## 3. Kernel and quadratic-form ledger

For a proportional fiber, U65 gives `A_N=0`. Thus

$$
\left|\sum_{n\asymp P}\Lambda(n)
1_{(n,[q_1,q_2])=1}e_{[q_1,q_2]}(A_N\bar n)\right|
\le P N^{o(1)}.
$$

Multiplying this by (U66.1) proves (U66.2). No target averaging and no prime-pair estimate is used.

The bound is for the exact raw resonance subset. The already established giant-prime centering may remove part of this subset earlier, but that is not needed for (U66.3).

## 4. What remains

After U62 and U65, the A016 resonance layer is completely accounted for:

- distinct giant primes: empty on the active sector;
- shared giant prime: proportional fibers, bounded by U66;
- all remaining pairs: nonresonant reciprocal kernels.

The remaining task is therefore solely the signed aggregate estimate for the nonresonant kernels. U66 removes the need to include a principal resonance term in that theorem.

## 5. Status table

| item | status |
|---|---|
| proportional resonance parametrization | inherited U65 |
| h-weight mass `W(a,b)<<H/max(a,b)` | proved |
| residual-fiber count `<<RH log N` | proved |
| resonance coefficient mass `<<P N^{o(1)}` | proved |
| resonance contribution `T_res<<P^{3/2}/H` | proved |
| nonresonant signed covariance | OPEN |
| whole U1 equality | OPEN |
| binary Goldbach | OPEN |
