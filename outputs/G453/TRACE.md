# G453 TRACE — blind H4 signed conductor-lift attack beyond residual square root

Date: 2026-08-30
Task: G453
Status vocabulary: proved_lemma / literature / open as marked below.
Blindness: I did not read `outputs/G443` and did not read any G434 scratch. The only project starting point used was hostile-certified Route183 plus the G453 task packet and primary literature.

## 0. Starting point and scope

Route183 gives the exact normalized H4 equation
\[
Ek+A_0nJu=C,
\]
with
\[
X\asymp \frac{V}{HJ},\qquad
Y\asymp \frac{N}{gAV},\qquad
XY\asymp \frac{N}{gAHJ},
\]
and exact sign factorization
\[
\mu(v)\mu(d)\mu(m)=\mu(F)\mu(E)\mu(J)\mu(n)\mu(u).
\]
For fixed outer data and `u`, Route183 certifies the reduced residue class
\[
n\equiv C(A_0Ju)^{-1}\pmod E.
\]
Thus, after fixing the outer signs `mu(F)mu(J)` and writing
\[
a\equiv C(A_0J)^{-1}\pmod E,
\]
the live core can be written in product form
\[
nu\equiv a\pmod E,
\]
with all variables in reduced classes. The first live region inherited from Route183 is
\[
\boxed{E>\max\{X,Y^{1/2}L^{-C_0}\}},\qquad L=\log N.
\]
The task is to preserve `mu(E)` and `mu(n)` (and `mu(u)` where it is present) rather than majorize them away.

I work on a standard smooth dyadic H4 packet. All harmless fixed-share/divisor weights are assumed to have the usual `L^{O(1)}` mean-square and derivative costs. Smooth dependence on `(E,n,u,k)` can be separated into `L^{O(1)}` factorable pieces by Fourier/Mellin expansion in logarithmic dyadic coordinates. This is the only weight-separation used below.

## 1. Exact conductor-lift decomposition

Because `mu(E)` occurs, only squarefree `E` contributes. Let `chi (mod E)` have primitive conductor `r`, and put
\[
E=rs.
\]
For squarefree `E`, `(r,s)=1` (with the harmless local fact that the prime `2` can only lie in the principal lift part when appropriate). Every character modulo `E` is the lift of a unique primitive character `chi* (mod r)`, and
\[
\chi(m)=\chi^*(m)\,1_{(m,s)=1}.
\]
Since the residue `a` is a unit modulo `E`, the phase of the lifted character depends only on the primitive conductor:
\[
\chi(\bar a)=\chi^*(\bar a).
\]
Most importantly,
\[
\boxed{\mu(E)=\mu(r)\mu(s).}
\]
Hence multiplicative character orthogonality gives the exact schematic identity
\[
\begin{aligned}
\mathcal C(R;X,Y)
={}&\sum_{rs\asymp R}\frac{\mu(r)\mu(s)}{\varphi(r)\varphi(s)}
\sum_{\chi\ (\bmod r)}^{*}\chi(\bar a)\\
&\quad\times\sum_{u\asymp X}\alpha_u\chi(u)1_{(u,s)=1}
\sum_{n\asymp Y}\beta_n\mu(n)\chi(n)1_{(n,s)=1},
\end{aligned}
\tag{1}
\]
for each factorable smooth piece. Here `alpha_u` contains `mu(u)` when the physical H4 packet retains it; otherwise it is merely divisor-bounded. Equation (1) is the basic object of G453.

The crucial structural fact is now visible: the imprimitive repetition quotient `s=E/r` is not unsigned. It carries `mu(s)`.

## 2. Primary large-sieve input

The primitive multiplicative large sieve used is the Bombieri–Davenport / Montgomery–Vaughan inequality
\[
\sum_{q\le Q}\frac{q}{\varphi(q)}
\sum_{\chi\ (\bmod q)}^*
\left|\sum_{M<m\le M+Z}a_m\chi(m)\right|^2
\le (Z+Q^2)\sum |a_m|^2,
\tag{2}
\]
up to the immaterial endpoint `-1` in the sharp form.

Primary sources checked independently:

1. E. Bombieri and H. Davenport, *On the Large Sieve Method*, in **Number Theory and Analysis** (1969), pp. 9–22, DOI 10.1007/978-1-4615-4819-5_1.
2. H. L. Montgomery and R. C. Vaughan, *The large sieve*, **Mathematika** 20 (1973), 119–134, DOI 10.1112/S0025579300004708.
3. J. Friedlander and H. Iwaniec, *On the Bombieri–Davenport large sieve inequalities*, **Rend. Lincei Mat. Appl.** 36 (2025), 485–499, DOI 10.4171/RLM/1079. This recent primary paper explicitly records the modern primitive-character normalization `(N+Q^2)` and stresses that the general inequality is best possible.

For a fixed lift `s` and a dyadic primitive-conductor block `r\asymp Q`, Cauchy plus (2) yields
\[
\begin{aligned}
B(Q)
&\ll L^{C_1}
\left(\frac{(Q^2+X)X}{Q}\right)^{1/2}
\left(\frac{(Q^2+Y)Y}{Q}\right)^{1/2}\\
&=L^{C_1}\frac{\sqrt{XY(Q^2+X)(Q^2+Y)}}{Q}.
\end{aligned}
\tag{3}
\]
Using `sqrt(A+B+C+D) <= sqrt A+sqrt B+sqrt C+sqrt D`, this has the convenient relative form
\[
\boxed{
\frac{B(Q)}{XY}
\ll L^{C_1}
\left(
\frac1Q+\frac1{\sqrt X}+\frac1{\sqrt Y}+\frac{Q}{\sqrt{XY}}
\right).}
\tag{4}
\]
The lift restriction `(un,s)=1` is absorbed into the coefficient sequences for fixed `s`; it can only decrease their `l^2` norms.

Also, on a dyadic lift interval,
\[
\sum_{s\asymp S}\frac1{\varphi(s)}\ll 1.
\tag{5}
\]
Thus for conductors `Q` bounded away from `1` by a sufficiently large power of `L`, the lift can be summed absolutely without a power loss.

## 3. The small-conductor repetition and the Mobius lift sign

Formula (4) explains exactly where ordinary conductor energy fails: for `Q=O(1)`, the term `1/Q` gives no saving. These are the repeatedly lifted imprimitive characters. The principal-conductor sector `r=1` is the extreme example.

Here `mu(s)` is useful.

For fixed `r,chi*,u,n`, the lift sum has the shape
\[
H_{r,u,n}(S)=
\sum_{\substack{s\asymp S\\(s,M)=1}}
\frac{\mu(s)}{\varphi(s)}F_{r,u,n}(s/S),
\qquad
M\mid rA_0JCun,
\tag{6}
\]
where `F` is a smooth compactly supported weight with derivative bounds `L^{O(1)}`.

The relevant Dirichlet series is
\[
\mathcal F_M(z)
=\sum_{(s,M)=1}\frac{\mu(s)}{\varphi(s)}s^{-z}
=\prod_{p\nmid M}\left(1-\frac{p^{-z}}{p-1}\right).
\tag{7}
\]
It factors near `Re z=0` as
\[
\boxed{\mathcal F_M(z)=\zeta(1+z)^{-1}G_M(z),}
\tag{8}
\]
where the local quotient differs from `1` by `O(p^{-2-Re z})` and the primes dividing `M` contribute only a factor bounded by a fixed power of `M/phi(M)`, hence by `L^{O(1)}` for `M\le N^{O(1)}`.

The Vinogradov–Korobov zero-free region for zeta therefore gives, by the standard Perron/partial-summation contour argument, the weighted Mertens estimate
\[
H_{r,u,n}(S)
\ll L^{C_2}
\exp\{-c(\log S)^{3/5}(\log\log S)^{-1/5}\}.
\tag{9}
\]
In particular, for every fixed `A`,
\[
\boxed{S\ge \exp((\log L)^2)\quad\Longrightarrow\quad
H_{r,u,n}(S)\ll_A L^{-A}.}
\tag{10}
\]

Primary zero-free-region sources checked independently:

- I. M. Vinogradov, *A new estimate of the function zeta(1+it)*, **Izv. Akad. Nauk SSSR Ser. Mat.** 22 (1958), 161–164.
- N. M. Korobov, *On zeros of the zeta(s) function*, **Dokl. Akad. Nauk SSSR** 118 (1958), 431–432; and *Estimates of trigonometric sums and their applications*, **Uspekhi Mat. Nauk** 13:4(82) (1958), 185–192.

This proves a genuine signed-lift lemma:

> **Lemma 1 (proved_lemma, literature-dependent through Vinogradov–Korobov).**
> Fix `D`. If `r<=L^D` and `R/L^D >= exp((log L)^2)`, then the total contribution of all primitive conductors `r<=L^D` to (1) is `O_A(XY L^{-A})` for every `A`, after the standard `L^{O(1)}` H4 weights are restored.

Proof ledger: use (10) pointwise after interchanging the `s` sum with `u,n`; then sum absolutely over `u,n`, over at most `L^D` conductor values, and over primitive characters. The factor `1/phi(r)` cancels the number `<=phi(r)` of characters. Choose the saving exponent in (10) larger than the fixed logarithmic restoration loss.

This is the precise place where the sign `mu(E)` creates new information: if `mu(s)` is replaced by `|mu(s)|`, the small-conductor sector does not receive (10).

## 4. Medium and large conductors need no lift cancellation

Let `Q>=L^D` be a dyadic conductor block and `S\asymp R/Q` the corresponding lift scale. Discard both `mu(r)` and `mu(s)` in absolute value. By (3) and (5), the whole lift family for this conductor block is bounded by `B(Q)`.

If
\[
X,Y\ge L^{2D},
\qquad
L^D\le Q\le R,
\qquad
R\le \sqrt{XY}L^{-D},
\tag{11}
\]
then every term in the parenthesis in (4) is `O(L^{-D})`. Taking `D` larger than `A+C_1+O(1)` and summing the `O(L)` dyadic conductor blocks gives
\[
\boxed{\mathcal C_{r>L^D}(R;X,Y)\ll_A XYL^{-A}.}
\tag{12}
\]
No cancellation in the lift is needed in this range.

## 5. Positive theorem: a full signed-conductor corridor

Combining Lemma 1 and (12) gives the main G453 result.

> **Theorem G453-A (proved_lemma at the normalized Route183 H4 core).**
> For every `A>0` there is `D=D(A,C_1)>0` such that the full conductor decomposition (1) satisfies
> \[
> \boxed{\mathcal C(R;X,Y)\ll_A XYL^{-A}}
> \]
> provided
> \[
> \boxed{
> X,Y\ge L^{2D},\qquad
> R\le \sqrt{XY}L^{-D},\qquad
> R/L^D\ge \exp((\log L)^2).}
> \tag{13}
> \]
> The theorem retains `mu(E)` exactly; `mu(n)` and `mu(u)` may also be retained, but the proof does not need to spend them.

Intersecting (13) with the hostile-certified Route183 live complement gives the new deletion corridor
\[
\boxed{
\max\{X,Y^{1/2}L^{-C_0}\}<E=R
\le \sqrt{XY}L^{-D},}
\tag{14}
\]
subject only to the mild lower-size conditions in (13).

On fixed-power scales
\[
X=N^x,\qquad Y=N^y,\qquad R=N^\rho,
\]
all logarithmic side conditions are automatic, and (14) is simply
\[
\boxed{\max\{x,y/2\}<\rho<(x+y)/2.}
\tag{15}
\]
This interval is nonempty exactly when
\[
\boxed{0<x<y.}
\]
Indeed, if `x<=y/2` its width is `x/2`; if `y/2<x<y` its width is `(y-x)/2`.

Thus G453 gives a genuine beyond-residual-square-root deletion whenever the normalized H4 block has a fixed-power short-long separation `1<<X<Y`. This is exactly the qualitative `u`-short / `n`-long orientation recorded in Route183. If the parent has additional occupancy inequalities not restated in Route183, it should intersect them with (14) before declaring a physical polygon.

Using Route183's identity `XY ~ N/(gAHJ)`, the fixed-outer-data saving in Theorem G453-A has exactly the same normalized mass scale as the certified pre-square-root result. All new losses are logarithmic, so the existing Route183 fixed-share restoration promotes the core bound to the corresponding `N L^{-S}` deletion after choosing `A` sufficiently large.

## 6. Why sqrt(XY) is a real barrier of this architecture

Now isolate the primitive-conductor sector `s=1`, so `r=E`. There is no lift quotient and therefore no `mu(s)` cancellation to exploit. Its exact character form is
\[
\mathcal P(R)
=\sum_{r\asymp R}\frac{\mu(r)}{\varphi(r)}
\sum_{\chi\ (\bmod r)}^*\chi(\bar a)
U_r(\chi)N_r(\chi).
\tag{16}
\]
The same primitive large sieve gives
\[
\boxed{
|\mathcal P(R)|
\ll L^{C_1}\frac{\sqrt{XY(R^2+X)(R^2+Y)}}{R}.}
\tag{17}
\]
In the true beyond-square-root range `R>X` and `R\gtrsim Y^{1/2}`, this becomes, up to logarithms,
\[
|\mathcal P(R)|\ll R\sqrt{XY}.
\tag{18}
\]
Relative to the natural `XY` mass, the loss is
\[
\boxed{\frac{R}{\sqrt{XY}}.}
\tag{19}
\]
Therefore, once
\[
R>\sqrt{XY}L^{B},
\]
the standard large sieve cannot prove the required deletion even if every imprimitive lift were cancelled perfectly. This is not a bookkeeping artifact: the obstruction is already present in the primitive `s=1` family.

The only signs left in (16) are the modulus sign `mu(r)` and the physical `mu(n)` sign (plus `mu(u)` where present). Standard quadratic large-sieve energy squares them away.

## 7. Sharp theorem target beyond sqrt(XY)

The next genuinely new input can be frozen in either of two equivalent forms.

### Target H4-2M-char

Uniformly for the Route183 smooth packets in a range `R>sqrt(XY)L^B`, prove
\[
\boxed{
\sum_{r\asymp R}\frac{\mu(r)}{\varphi(r)}
\sum_{\chi\ (\bmod r)}^*\chi(\bar a)
U_r(\chi)N_r(\chi)
\ll_A XYL^{-A}.}
\tag{T-char}
\]
Compared with (18), this theorem must save the explicit factor
\[
\boxed{R/\sqrt{XY}.}
\]
On exponent scales this is `N^{rho-(x+y)/2}`.

### Target H4-2M-congruence

Equivalently, for fixed reduced `a` and the exact smooth H4 weights, prove
\[
\boxed{
\sum_{r\asymp R}\mu(r)
\sum_{u\asymp X}\alpha_u
\sum_{n\asymp Y}\mu(n)\beta_n
W(r,n,u)
1_{nu\equiv a\ (\bmod r)}
\ll_A XYL^{-A},}
\tag{T-cong}
\]
with `mu(u)` retained inside `alpha_u` when applicable.

This is the sharp signed varying-modulus / two-Mobius product-congruence theorem target. A theorem which only improves imprimitive conductor bookkeeping cannot cross the barrier, because `s=1` is already primitive.

## 8. Source-match audit

- **Bombieri–Davenport / Montgomery–Vaughan large sieve:** exact coefficient/modulus type match for each fixed lift `s`; primitive characters and arbitrary complex coefficient sequences are allowed. This is used only after factorable smooth separation.
- **Vinogradov–Korobov:** used only for the one-dimensional lift coefficient `mu(s)/phi(s)` at polylogarithmically small primitive conductor. No target averaging is introduced; `N` stays fixed.
- **No theorem located** in the checked primary large-sieve literature that keeps a signed `mu(s)` lift across a polynomial family of conductors *after* conductor-dependent coprimality and then beats (2). This turns out not to be needed for Theorem G453-A because only `r<=L^D` requires the lift sign.
- **No theorem located** that provides (T-char)/(T-cong) for arbitrary fixed target `a` with a `mu(r)` modulus sign and a `mu(n)` physical sign. Generic large-sieve improvements do not qualify because Cauchy removes these signs.

## 9. Final classification

1. `proved_lemma` (literature-dependent inputs): exact conductor-lift decomposition (1).
2. `proved_lemma` (literature-dependent through Vinogradov–Korobov): small-conductor signed-lift deletion.
3. `proved_lemma` (literature-dependent through Bombieri–Davenport / Montgomery–Vaughan): medium/high conductor bound (4).
4. `proved_lemma`: full normalized corridor (13), yielding the beyond-square-root region (14).
5. `open`: continuation past `E~sqrt(XY)`; sharp target is (T-char)/(T-cong).

Goldbach remains OPEN.
