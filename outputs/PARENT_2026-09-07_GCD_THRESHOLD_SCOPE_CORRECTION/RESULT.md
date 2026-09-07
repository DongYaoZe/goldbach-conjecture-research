# U68 — scope correction for the old large-gcd deletion claim

Date: 2026-09-07. Status: **proved scope correction; no nonempty large-gcd saving is obtained**.

Consider the actual distinct-giant physical moduli

$$
q_i=r_i\pi_i,
\qquad r_i\asymp R=H^2,
\qquad \pi_1\ne\pi_2,
\qquad \pi_i>r_i.
$$

Because each giant prime is larger than every residual factor and the two giants are distinct,

$$
(q_1,q_2)=(r_1,r_2)=:g.
\tag{U68.1}
$$
In particular, with the dyadic residual support `r_i in [R,2R]`,

$$
1\le g\le 2R=2H^2.
\tag{U68.2}
$$

Therefore a proposed pair-count deletion at the threshold

$$
G=H^{2+2\theta+\delta},
\qquad \theta>0,\quad\delta>0,
$$
contains no physical pairs for sufficiently large `N`, because `G/(2R)=H^{2\theta+\delta}/2` tends to infinity. The same is true for `G=H^2(log N)^C` with any fixed `C>0`.

This corrects the scope of the old A036-style ledger: its algebraic bound for pairs with `g>=G` is formally valid as an upper bound, but the claimed region is empty for the present `q=r pi` packet when the threshold is above `R`. It cannot be counted as an actual fixed-power deletion.

A nonempty gcd split must use `G<=2R`. For example, at `G=R/(log N)^C`, the same crude estimate gives only

$$
|T_{g\ge G}|\ll \frac{NH}{\sqrt G}N^{o(1)}
\asymp N(\log N)^{C/2}N^{o(1)},
$$
which is not a saving below the `N` line. More generally, the pair-count bound `NH/sqrt(G)` would require `G>>H^2` to produce a fixed `H^{-theta}` gain, but the physical gcd never exceeds `2H^2`.

Consequently the current proof cannot obtain the missing nonresonant covariance by a nonempty large-gcd deletion. The exact U62 conductor formula and the physical signed aggregate remain the legitimate interfaces.

Goldbach remains **OPEN**.

## 1. Proof of the physical gcd identity

If a prime divides both `q_1` and `q_2`, it divides `r_1 pi_1` and `r_2 pi_2`. Since `pi_1` and `pi_2` are distinct and each is larger than all residual prime factors, `pi_1` cannot divide `q_2` and `pi_2` cannot divide `q_1`. Thus the common divisor is supported entirely on the common residual factors, giving (U68.1). The upper bound in (U68.2) follows from the dyadic residual support.

## 2. Consequence for the A016 ledger

The effective conductor in U62 is

$$
C_{\rm eff}=\pi_1\pi_2\frac{[r_1,r_2]}{(N\Delta,[r_1,r_2])}.
$$
The factor `g=(r_1,r_2)` affects the residual lcm, but it cannot be forced into a super-`R` range. The fact that `C_eff>P` comes instead from the two giant primes,

$$
\frac{\pi_1\pi_2}{P}\asymp \frac{G^2}{P}=N^{3-5\beta+o(1)}>1,
$$
not from a large-common-factor counting deletion.

Thus U68 strengthens the interpretation of U62: the long-conductor statement is structural and local at the giant primes, while the remaining aggregate saving must be analytic and signed.

## 3. Status table

| item | status |
|---|---|
| physical gcd identity (U68.1) | **proved** |
| `g<=2R` | **proved** |
| threshold `H^(2+2 theta+delta)` gives nonempty deletion | **refuted / empty** |
| threshold `H^2 log^C N` gives nonempty deletion | **refuted / empty eventually** |
| pair-count-only gcd route closes U1 | **ruled out in this scope** |
| U62 giant-prime conductor reduction | **valid and unaffected** |
| nonresonant signed covariance | **OPEN** |
