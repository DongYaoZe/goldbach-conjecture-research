# G644 RESULT — target-sieved Möbius BV repairs the Route287 ratio gate

Date: 2026-08-31
Durable child: `goldbach-g644-260831`
Logical session: `s_f975aece7fe1ef4cf5d92afb`

## Verdict

**POSITIVE CANDIDATE COMPONENT THEOREM / Route287 source repair.**

The missing H4 interface isolated by G619 can be repaired without averaging the Goldbach target and without paying `tau(c)` or a generic `N^{o(1)}` loss.

For

\[
f_c(n):=\mu(n)1_{(n,c)=1},
\]

with one fixed adversarial target satisfying `1 <= |c| <= x^K` for fixed `K`, G644 proves a reduced-residue, target-uniform Bombieri--Vinogradov theorem of root-minus-fixed-logarithms strength. The proof uses the **uniform-in-an-x-dependent-multiplicative-function** Theorem 2.1 of Granville--Shao (Forum Math. Sigma 6 (2018), e15), not the nonuniform Siebert--Wolke Satz 1 formulation that caused the G619 citation failure.

The core theorem is:

### Theorem G644.A — target-sieved Möbius BV with maximal endpoints

Fix `A,K>0`. There exists a fixed `B=B(A,K)>0` such that, uniformly for all sufficiently large `x` and all nonzero integers `c` with

\[
|c|\le x^K,
\]

one has

\[
\boxed{
\sum_{\substack{q\le x^{1/2}(\log x)^{-B}\\(q,c)=1}}
\max_{\substack{r\pmod q\\(r,q)=1}}
\max_{z\le x}
\left|
\sum_{\substack{n\le z\\n\equiv r\pmod q\\(n,c)=1}}
\mu(n)
\right|
\ll_{A,K}
\frac{x}{(\log x)^A}.
}
\tag{644.1}
\]

Moreover, if a `q`-dependent family of complex weights `W_q`, supported in `[1,x]`, satisfies

\[
\|W_q\|_\infty+\operatorname{Var}(W_q)\le (\log x)^C
\]

uniformly, then after increasing the requested exponent by the fixed amount `C+2`, the same theorem gives

\[
\boxed{
\sum_{\substack{q\le x^{1/2}(\log x)^{-B}\\(q,c)=1}}
\max_{(r,q)=1}
\left|
\sum_{\substack{n\equiv r\pmod q\\(n,c)=1}}
\mu(n)W_q(n)
\right|
\ll_{A,K,C}
\frac{x}{(\log x)^A}.
}
\tag{644.2}
\]

This is exactly the theorem shape needed by the descended H4 packet, because G619 already proved that the physical modulus `E_1` is coprime to the original target `c` and that the descended residue is reduced.

Consequently the G619/Route287 ratio condition

\[
\frac{E_0}{d}
\le
\left(\frac{Y}{de}\right)^{1/2}
\left(\log\frac{Y}{de}\right)^{-B}
\tag{644.3}
\]

is now an **unconditional component deletion**, equivalently

\[
\boxed{
\frac d e
\ge
\frac{E_0^2}{Y}
\left(\log\frac{Y}{de}\right)^{2B}.
}
\tag{644.4}
\]

On the maintained `de<Y^eta` macroscopic H4 survivor, this may be written with a changed fixed exponent as

\[
\frac d e\gtrsim \frac{E_0^2}{Y}(\log N)^{2B'}.
\]

This repairs the exact source gap in Route287. It does **not** delete the states failing (644.3), does not close punctured H4, and does not prove Goldbach.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

---

## 1. Why the old Siebert--Wolke citation was genuinely insufficient

G619 was correct to reject the direct citation of Siebert--Wolke Satz 1 / Corollary 1 for a growing target.

On printed p.329, Siebert--Wolke prove an intermediate target-sieved theorem `Satz 1a`. In their notation

\[
f_m(n)=
\begin{cases}
f(n),&(n,m)=1,\\0,&(n,m)>1,
\end{cases}
\]

and the estimate is uniform only under

\[
\nu(m)=\omega(m)\le A_1\log\log x.
\tag{644.5}
\]

Printed p.330 shows exactly where this enters. The target Euler-product factor is bounded by

\[
G_m^{(2)}(s,\chi)
\ll
\prod_{p\mid m}(1+C p^{-\sigma})
\ll d(m)
\ll (\log x)^{C_7}.
\tag{644.6}
\]

For an arbitrary polynomial-size target this is not uniform. For example, if

\[
c=\prod_{p\le \log x}p,
\]

then `log c ~ log x` while

\[
\omega(c)\asymp\frac{\log x}{\log\log x}
\gg\log\log x,
\]

and

\[
d(c)=2^{\omega(c)}=x^{o(1)}
\]

exceeds every fixed power of `log x`. Thus the old theorem cannot simply be re-labelled as a theorem uniform in polynomial-size `c`.

**Classification:** G619 source objection `PASS`.

---

## 2. The overlooked uniform theorem: Granville--Shao Theorem 2.1

The published Granville--Shao primary source explicitly says that Theorem 1.1 is inconvenient when `f` depends on the current `x`, and then gives uniform versions.

Their Theorem 2.1 states the following. Fix

\[
A_0\ge0,
\qquad B_0>A_0+5,
\qquad \gamma>2A_0+6,
\]

put

\[
Q=x^{1/2}(\log x)^{-B_0},
\qquad y=x(\log x)^{-\gamma},
\]

and let `f` belong to their multiplicative class `C`. If

1. the prime-supported sequence `f 1_P` satisfies the required BV estimate uniformly for every `X in [y,x]`, and
2. `f` satisfies a Siegel--Walfisz estimate of exponent `A_0+2B_0` for **every reduced residue and every modulus `q`**, uniformly for `X in [x^{1/2},x]`,

then

\[
\sum_{q\le Q}\max_{(a,q)=1}|\Delta(f,x;q,a)|
\ll x(\log x)^{-(A_0-1)}.
\tag{644.7}
\]

Crucially, this theorem is formulated for the **given `f` at the given `x`**. Its constants do not carry a hidden dependence on an entire fixed function across all scales.

This is the correct modern interface for `f=f_c`.

**Classification:** `literature`, primary-source verified.

---

## 3. `f_c` lies in the Granville--Shao class `C`

The twisted Dirichlet series of `f_c` is

\[
F_c(s,\chi)
=
\frac1{L(s,\chi)}
\prod_{\substack{p\mid c\\p\nmid q}}
(1-\chi(p)p^{-s})^{-1}.
\tag{644.8}
\]

At primes not dividing `c`, `f_c(p)=-1`; at primes dividing `c`, `f_c(p)=0`. Hence its generalized von Mangoldt coefficients satisfy

\[
|\Lambda_{f_c}(n)|\le\Lambda(n)
\]

for every `n`. Therefore

\[
\boxed{f_c\in\mathcal C.}
\tag{644.9}
\]

Its convolution inverse is

\[
g_c(n)=1_{(n,c)=1},
\]

which also belongs to `C`, although Theorem 2.1(b) only needs the stated hypotheses for `f_c` itself.

**Classification:** `proved_lemma`.

---

## 4. Uniform target-Mertens and Siegel--Walfisz via an exact convolution

The local hypothesis in Granville--Shao Theorem 2.1 is a genuine Siegel--Walfisz condition for **all** moduli `q`, not merely polylogarithmic moduli. The safest way to prove it uniformly in the growing target is not to re-run the target Euler product through the full Siebert--Wolke contour. Instead use an exact convolution and the already printed maximal Bombieri--Vinogradov theorem for bare Möbius.

Define

\[
h_c(d):=
1_{\{\text{every prime divisor of }d\text{ divides }c\}}.
\tag{644.B1}
\]

Then

\[
\sum_{d\ge1}\frac{h_c(d)}{d^s}
=\prod_{p\mid c}(1-p^{-s})^{-1},
\]

and therefore

\[
\boxed{f_c=\mu*h_c.}
\tag{644.B2}
\]

This identity keeps the target dependence in a positive reciprocal-weight family while all cancellation remains in the fixed sequence `mu`.

### Lemma G644.B — target-uniform Mertens and Siegel--Walfisz

Fix `K,R>0`. Uniformly for every nonzero `c` with `|c|<=X^K` one has

\[
\boxed{
\left|\sum_{n\le X}\mu(n)1_{(n,c)=1}\right|
\ll_{K,R}X(\log X)^{-R}.
}
\tag{644.B3}
\]

Moreover, uniformly for every reduced residue `(a,q)=1` and every `q>=1`,

\[
\boxed{
|\Delta(f_c,X;q,a)|
\ll_{K,R}X(\log X)^{-R}.
}
\tag{644.B4}
\]

The second statement is exactly the Siegel--Walfisz hypothesis needed by Granville--Shao after choosing `R=A_0+2B_0`.

### 4.1 Reciprocal target mass and a super-logarithmic tail

The complete reciprocal mass is bounded by a fixed logarithmic power without using any prime-distribution theorem. If the distinct target primes are `p_1<...<p_r`, then `p_j>=j+1` and `r<=log|c|/log 2<<_K log X`; hence

\[
\log\prod_{p\mid c}(1-p^{-1})^{-1}
\ll 1+\sum_{j\le r}\frac1{p_j}
\ll 1+\log(r+1).
\]

Thus, with a deliberately crude fixed power,

\[
\boxed{
\sum_{d\ge1}\frac{h_c(d)}d
=\prod_{p\mid c}(1-p^{-1})^{-1}
\ll_K (\log X)^2.
}
\tag{644.B5}
\]

For the large-`d` tail put

\[
\delta=\frac1{\log\log X},
\qquad P_0=(\log X)^2.
\]

Rankin's trick gives

\[
\sum_{d>X^{1/2}}\frac{h_c(d)}d
\le
X^{-\delta/2}
\prod_{p\mid c}(1-p^{-1+\delta})^{-1}.
\tag{644.B6}
\]

For `p<=P_0`, one has `p^delta<=e^2`; after absorbing finitely many tiny primes, the elementary harmonic bound is already enough:

\[
\log\prod_{\substack{p\mid c\\p\le P_0}}
(1-p^{-1+\delta})^{-1}
\ll
1+\sum_{p\le P_0}\frac1p
\le
1+\sum_{2\le n\le P_0}\frac1n
\ll \log\log X.
\]

Hence this part of the product is at most a fixed power of `log X`.

For `p>P_0`, polynomial target size implies

\[
\#\{p\mid c:p>P_0\}
\le \frac{\log|c|}{\log P_0}
\ll_K\frac{\log X}{\log\log X},
\]

while each `p^(-1+delta)<=e^2/(log X)^2`; hence the logarithm of the large-prime product is `o_K(1)`. Consequently

\[
\boxed{
\sum_{d>X^{1/2}}\frac{h_c(d)}d
\ll_K
\exp\!\left(-\frac{\log X}{2\log\log X}\right)
(\log X)^{O(1)},
}
\tag{644.B7}
\]

which beats every prescribed fixed negative power of `log X`.

### 4.2 Raw target-Mertens estimate

Murty--Vatwani Proposition 3, directly checked in the primary paper, gives for every requested exponent a maximal-endpoint, all-residue root-minus-logarithms BV theorem for the **bare** Möbius function. In particular it gives arbitrary-log Mertens cancellation at modulus `1` at every scale.

From (644.B2),

\[
\sum_{n\le X}f_c(n)
=
\sum_{d\le X}h_c(d)
\sum_{m\le X/d}\mu(m).
\tag{644.B8}
\]

For `d<=X^(1/2)`, the inner length `Y=X/d` satisfies `Y>=X^(1/2)`, so Proposition 3 at modulus `1`, requested with `R+5` logarithms, gives

\[
\sum_{d\le X^{1/2}}h_c(d)
\left|\sum_{m\le X/d}\mu(m)\right|
\ll
X(\log X)^{-R-5}
\sum_d\frac{h_c(d)}d
\ll X(\log X)^{-R-3}.
\]

For `d>X^(1/2)`, use the trivial inner bound `<=X/d` and (644.B7). This proves (644.B3). Notice that this is a **raw** Mertens statement; it is not obtained by setting `q=1` in a centered discrepancy, which would be identically zero.

### 4.3 Siegel--Walfisz for small moduli

First suppose `(q,c)=1`. Since every `d` with `h_c(d)=1` is then invertible modulo `q`, convolution gives the exact centered identity

\[
\Delta(f_c,X;q,a)
=
\sum_{d\le X}h_c(d)
\Delta\!\left(\mu,X/d;q,a\bar d\right).
\tag{644.B9}
\]

Let `q<=(log X)^D`, where `D` is fixed later. For `d<=X^(1/2)`, the inner length is again `Y>=X^(1/2)`, while a polylogarithmic `q` lies far inside the root-minus-log range of Murty--Vatwani Proposition 3 at scale `Y`. Its all-residue raw bound, together with the same bound averaged over reduced residues, yields

\[
|\Delta(\mu,Y;q,b)|
\ll_{R,D}Y(\log X)^{-R-4}
\]

for arbitrary requested `R`. Summing with (644.B5) costs only a fixed logarithm. The `d>X^(1/2)` tail is bounded trivially by `O(X/d)` and then by (644.B7). Hence (644.B4) holds for every `q<=(log X)^D` coprime to `c`.

If `(q,c)>1`, delete from `c` every prime factor dividing `q`, obtaining `c^(q)`. On the support relevant to a reduced residue and to the principal reduced-residue average one always has `(n,q)=1`, so

\[
\Delta(f_c,X;q,a)
=
\Delta(f_{c^{(q)}},X;q,a),
\tag{644.B10}
\]

with `(q,c^(q))=1` and `|c^(q)|<=|c|`. Thus the preceding bound covers all small moduli.

### 4.4 Large moduli in the full Siegel--Walfisz criterion

For `q>(log X)^D`, no cancellation is needed. Since `|f_c(n)|<=1`,

\[
|\Delta(f_c,X;q,a)|
\ll \frac Xq+1+\frac X{\varphi(q)}.
\tag{644.B11}
\]

The elementary bound

\[
\varphi(q)\ge\sqrt{q/2}
\tag{644.B12}
\]

follows from

\[
\frac{\varphi(q)^2}{q}
=
\prod_{p^v\Vert q}p^{v-2}(p-1)^2,
\]

whose local factors are at least `1` except for `p=2,v=1`, where the factor is `1/2`. Choosing `D>2R+6` makes (644.B11) `O(X(log X)^(-R))`; the `+1` is negligible for large `X`.

This proves the full target-uniform Siegel--Walfisz statement (644.B4), with no exceptional-zero argument, no `tau(c)`, and no generic `X^o(1)` loss.

**Classification:** `proved_lemma`, literature-dependent only through the primary bare-Möbius Proposition 3 and standard elementary prime-reciprocal estimates.

---

## 5. Prime-supported BV is uniform in `c`

On primes,

\[
f_c(p)
=-1+1_{p\mid c}.
\]

Therefore

\[
f_c1_{\mathbb P}
=-1_{\mathbb P}+e_c,
\qquad
e_c(p):=1_{p\mid c}.
\tag{644.15}
\]

Granville--Shao themselves identify the classical Bombieri--Vinogradov theorem with the BV hypothesis for `1_P`. The only target-dependent part is `e_c`.

For `Q<=x^{1/2}` and every `X<=x`,

\[
\sum_{q\le Q}\max_{(a,q)=1}|\Delta(e_c,X;q,a)|
\ll
Q\omega(c)
+\omega(c)\sum_{q\le Q}\frac1{\varphi(q)}.
\tag{644.16}
\]

Since

\[
\omega(c)\le \frac{\log|c|}{\log2}\ll_K\log x,
\]

and even the crude bound

\[
\sum_{q\le Q}\frac1{\varphi(q)}
\ll (\log Q)^2
\]

is enough, (644.16) is

\[
\ll_K x^{1/2}(\log x)^{O(1)},
\]

which is smaller than `X(log x)^(-M)` for every fixed `M` uniformly on the Granville--Shao range

\[
X\ge x(\log x)^{-\gamma}.
\]

To use the same `Q` at the shortest such `X`, simply choose the final fixed `B_0` large enough that

\[
x^{1/2}(\log x)^{-B_0}
\le
X^{1/2}(\log X)^{-B_{\rm prime}}
\]

for the classical prime-BV exponent `B_prime` at the requested accuracy. Since `X>=xL^{-\gamma}`, this costs only the fixed shift `gamma/2` in the logarithmic modulus exponent.

Thus Granville--Shao hypothesis (2.1) holds uniformly in polynomial-size `c`.

**Classification:** `proved reduction + classical literature input`.

---

## 6. Fixed-endpoint centered BV, then raw BV

Apply Granville--Shao Theorem 2.1 with an internal requested exponent larger than the final one. Its Siegel--Walfisz hypothesis ranges over `x^(1/2)<=X<=x`. If the master target satisfies `|c|<=x^K`, then throughout that range `|c|<=X^(2K)` and `log X asy log x`, so Lemma G644.B applies uniformly after replacing `K` by the fixed exponent `2K`. Sections 4 and 5 therefore verify both hypotheses uniformly for the x-dependent family `f_c`, and hence

\[
\sum_{q\le x^{1/2}L^{-B_0}}
\max_{(a,q)=1}
|\Delta(f_c,x;q,a)|
\ll_{A,K}xL^{-A}.
\tag{644.C1}
\]

The H4 packet requires the **raw** progression sum. We only need this conversion on `(q,c)=1`, exactly the physical H4 situation.

For such `q`,

\[
\sum_{\substack{n\le x\\(n,q)=1}}f_c(n)
=
\sum_{n\le x}\mu(n)1_{(n,cq)=1}.
\tag{644.C2}
\]

The enlarged target obeys

\[
|cq|\le x^{K+1/2}.
\]

Therefore the raw target-Mertens estimate (644.B3), requested with an arbitrarily larger fixed exponent, gives uniformly for every `q` in the BV family

\[
\left|
\sum_{\substack{n\le x\\(n,q)=1}}f_c(n)
\right|
\ll_{A,K}xL^{-R}.
\tag{644.C3}
\]

Consequently

\[
\sum_{\substack{q\le Q\\(q,c)=1}}
\frac1{\varphi(q)}
\left|
\sum_{\substack{n\le x\\(n,q)=1}}f_c(n)
\right|
\ll xL^{-R+2},
\tag{644.C4}
\]

where the crude fixed-log bound `sum_(q<=Q)1/phi(q)<<L^2` is more than sufficient. Choosing `R` larger by a fixed number of logs converts (644.C1) into the corresponding **raw fixed-endpoint** BV theorem on `(q,c)=1`.

No target average is used, and the principal term is controlled by the separately proved raw target-Mertens lemma rather than by the centered discrepancy at modulus `1`.

---

## 7. Endpoint maximum costs only a fixed logarithmic amount

Granville--Shao Theorem 2.1 is a fixed-endpoint theorem. The H4 application needs smooth partial summation, and G644 also supplies a true endpoint maximum without changing the root exponent.

Fix a desired final exponent `A`. Choose a fixed integer

\[
M>A+6
\]

and put

\[
y_0=xL^{-M},
\qquad H=xL^{-M}.
\]

### Small endpoints

For `z<=y_0`, trivially

\[
\sum_{q\le Q}
\max_r
\left|
\sum_{\substack{n\le z\\n\equiv r(q)}}f_c(n)
\right|
\ll
\sum_{q\le Q}\left(\frac{y_0}{q}+1\right)
\ll xL^{-M+1}+x^{1/2}.
\tag{644.21}
\]

This is `O(xL^(-A-4))`.

### Large endpoints

Grid `[y_0,x]` with spacing `H`. There are at most `L^M` gridpoints. At every gridpoint `t`,

\[
t\ge xL^{-M},
\]

so the same physical modulus range

\[
Q=x^{1/2}L^{-B}
\]

lies inside the Granville--Shao range at scale `t` after increasing `B` by the fixed amount `M/2+2`. Also `|c|<=x^K<=t^{2K}` for sufficiently large `x`, so target polynomiality is uniform.

Apply the raw fixed-endpoint theorem at each gridpoint with requested exponent `A+M+6`; summing the at most `L^M` gridpoints still gives `O(xL^(-A-6))`.

Between a point `z` and its preceding gridpoint, the interval has length at most `H`, so its total contribution to the sum over moduli is again bounded by

\[
\sum_{q\le Q}(H/q+1)
\ll xL^{-M+1}+x^{1/2}.
\]

This proves the maximal statement (644.1).

The maximalization therefore costs a **fixed, explicitly budgeted logarithmic shift**, not a moving epsilon.

---

## 8. Smooth-weight compatibility

For one modulus/residue write

\[
S_{q,r}(z)
=
\sum_{\substack{n\le z\\n\equiv r(q)}}f_c(n).
\]

Abel summation gives, for any compactly supported weight `W_q`,

\[
\left|
\sum_{n\equiv r(q)}f_c(n)W_q(n)
\right|
\le
\max_z|S_{q,r}(z)|
\left(2\|W_q\|_\infty+\operatorname{Var}(W_q)\right).
\tag{644.22}
\]

Thus if the actual descended H4 weight has fixed budget

\[
2\|W_q\|_\infty+\operatorname{Var}(W_q)
\le L^C,
\]

invoke (644.1) with source exponent `A+C+2`. This proves (644.2).

G619 already audited that the descended logarithmic factor, material Mellin phase with `|tau|<=L^D`, and physical localizer have exactly this fixed-polylog variation. Therefore no new smoothness hypothesis is being inserted.

---

## 9. Exact Route287 attachment

G619 proves on every populated descended state

\[
k_2E_1+an_2=c_2,
\qquad
(E_1,c)=1,
\qquad
(a,E_1)=1,
\qquad
(n_2,c)=1.
\tag{644.23}
\]

The progression residue is

\[
n_2\equiv c_2\bar a\pmod{E_1}.
\tag{644.24}
\]

Because `c_2|c` and `(E_1,c)=1`,

\[
(c_2\bar a,E_1)=1.
\tag{644.25}
\]

Thus the **reduced-residue** theorem G644.A is exactly sufficient; no all-residue strengthening is needed.

The state scales are

\[
q\asymp E_0/d,
\qquad
x_{d,e}\asymp Y/(de).
\tag{644.26}
\]

The dyadic relation `q\asymp E_0/d` carries only fixed constants. Enlarging the final logarithmic modulus exponent by one absorbs those constants for sufficiently large `N`. Therefore G644.A applies whenever

\[
\frac{E_0}{d}
\le
\left(\frac{Y}{de}\right)^{1/2}
\left(\log\frac{Y}{de}\right)^{-B}.
\]

This is exactly (644.3), whose square is (644.4).

For each state the theorem gives a natural error of scale

\[
\frac{Y}{de}L^{-R}
\]

after the fixed smooth budget is charged. The complete deterministic target-gcd state restoration satisfies

\[
\sum_{d\mid c}\sum_{e\mid c/d}\frac1{de}
\le
\left(\sum_{r\mid c}\frac1r\right)^2
\le (1+\log|c|)^2.
\tag{644.27}
\]

Thus only **two fixed positive logarithms** are needed even under the crude project bound. Asking G644.A for two additional logs restores every `(d,e)` state without `tau(c)`.

On the unconditional Route287 survivor `de<Y^eta`,

\[
\log(Y/(de))\asymp\log Y\asymp\log N
\]

on every strict macroscopic H4 cell. The exact threshold can therefore be transported to the parent `log N` notation by changing one fixed `B`.

There is also no hidden mismatch in the hypothesis `|c|<=x^K` when the theorem is applied at the descended scale. On a strict macroscopic H4 cell write `Y=N^(delta+o(1))` with fixed `delta>0`. The H4 balance gives `c\asymp aY`, while the slope `a=N^o(1)`. Hence, for every fixed small `epsilon>0` and all sufficiently large `N`,

\[
|c|\ll Y^{1+\epsilon}.
\]

Since `de<Y^eta`, the descended Möbius length satisfies

\[
x_{d,e}=Y/(de)>Y^{1-\eta}.
\]

Therefore

\[
\boxed{
|c|\ll x_{d,e}^{(1+\epsilon)/(1-\eta)},
}
\tag{644.H1}
\]

so one fixed polynomiality exponent `K` works uniformly for every retained `(d,e)` state on the fixed strict cell. The inherited `N^o(1)` slope is used only to establish this fixed polynomial exponent; it is **not multiplied into the logarithmic error term**.

### Parent-safe promotion statement

Route287 may replace its conditional paragraph by:

> On each fixed macroscopic H4 cell and each fixed `eta>0`, after the already-certified deletion `de>=Y^eta`, every descended state satisfying
> \[
> E_0/d\le(Y/(de))^{1/2}(\log(Y/(de)))^{-B}
> \]
> has arbitrary-log negligible complete contribution. Equivalently the state family satisfying
> \[
> d/e\ge(E_0^2/Y)(\log(Y/(de)))^{2B}
> \]
> is unconditionally deleted. The theorem uses the exact target selector `(n_2,c)=1`; no target average and no `N^{o(1)}` divisor loss occur.

This is a **component theorem**, not a whole-H4 theorem.

---

## 10. Why naive inclusion--exclusion still fails

The positive proof above does **not** validate the naive inclusion--exclusion idea rejected by G619.

The exact convolution used above is

\[
f_c=\mu*h_c,
\qquad
h_c(d)=1_{\text{every prime factor of }d\text{ divides }c}.
\tag{644.N1}
\]

If one truncates this convolution at a fixed polylogarithmic level `d<=L^J` and treats the rest absolutely, an adversarial polynomial target gives only iterated-log decay.

Take

\[
c=\prod_{L/2<p\le L}p,
\qquad L=\log x.
\tag{644.29}
\]

The classical Chebyshev bounds give both `log c=Theta(L)` and `#\{p in (L/2,L]\}>>L/log L`, so `c=x^{Theta(1)}` is an admissible polynomial target. Products of `J+1` distinct target primes all exceed `L^J` for large `L`, and the reciprocal mass of those products is bounded below by

\[
\gg_J
\binom{\gg L/\log L}{J+1}L^{-(J+1)}
\gg_J
(\log L)^{-(J+1)}.
\tag{644.30}
\]

This is only

\[
(\log\log x)^{-(J+1)},
\]

not `(log x)^(-A)` for arbitrary fixed `A`.

Likewise, expanding `1_(n,c)=1` over all divisors and truncating the divisor product at fixed `L^J` leaves the same obstruction. A fixed-depth Bonferroni or fixed-level beta-sieve truncation cannot by itself supply the required arbitrary logarithm while keeping the combined modulus inside a root-minus-fixed-log theorem.

Thus the correct repair is **not** naive target-divisor expansion. The Granville--Shao uniform multiplicative-function theorem is doing real analytic work.

**Classification:** `proved no-go for the naive absolute truncation architecture`.

---

## 11. Logarithmic ledger

No moving epsilon is used in the positive theorem.

| Layer | Cost |
|---|---:|
| target reciprocal mass in convolution | crude elementary `O_K((log x)^2)`; fixed-log only |
| target-prime spike in prime-supported BV | fixed-power smaller, no positive log in final scale |
| Granville--Shao theorem | fixed condition `B_0>A_0+5`, output loses one requested log |
| shortest `X=xL^-gamma` prime-BV compatibility | fixed `gamma/2` shift in modulus-log exponent |
| Rankin tail for target convolution | `exp(-log x/(2 log log x))(log x)^O(1)`; super-log small |
| centered-to-raw principal term | raw target-Mertens + at most `L^2` from crude `sum 1/phi(q)` |
| maximal endpoint grid | `L^M` with fixed `M`, absorbed by requesting more logs |
| interval remainder between gridpoints | `xL^(-M+1)+x^(1/2)` |
| H4 smooth/Mellin/localizer variation | fixed `L^C`, inherited from G619 |
| complete `(d,e)` restoration | at most `L^2` by (644.27) |
| `tau(c)` / generic divisor count | **not used** |
| generic `N^epsilon` or `N^o(1)` | **not used in the logarithmic deletion** |

A safe construction of the final modulus exponent is algorithmic: choose the internal Granville--Shao accuracy large enough to cover the desired final `A`, the endpoint-grid exponent `M`, the H4 smooth budget, the two principal/restoration logs, and the fixed target-convolution reciprocal-mass cost; then choose `B_0` larger than both `A_0+5` and the classical-prime-BV compatibility threshold, and finally add the fixed `M/2+2` endpoint-scale shift. Every quantity is fixed once `A,K` and the physical smooth seminorm budget are fixed.

---

## 12. Classification ledger

| Item | G644 status |
|---|---|
| G619 hidden selector `(n_2,c)=1` | **inherited proved lemma** |
| old Murty--Vatwani / SW Cor.1 directly covers it | **NO** |
| SW Satz 1a target-sieved intermediate | **primary-verified, but only sparse target `omega(m)=O(loglog x)`** |
| naive fixed-polylog inclusion--exclusion | **NO-GO for arbitrary-log uniformity** |
| `f_c in C` | **PROVED** |
| target-uniform raw Mertens + full SW for polynomial `c` | **PROVED by exact convolution + bare-Möbius maximal BV + Rankin tail** |
| prime-supported BV for `f_c` | **PROVED from classical prime BV + sparse target spikes** |
| Granville--Shao uniform Theorem 2.1 attachment | **PRIMARY PASS** |
| centered target-sieved BV | **PROVED / literature-dependent** |
| raw target-sieved BV | **PROVED after the separate raw target-Mertens bound** |
| endpoint maximum | **PROVED with fixed-log grid** |
| smooth-weight compatibility | **PROVED by Abel summation** |
| complete `(d,e)` restoration | **PROVED with `L^2`, no `tau(c)`** |
| Route287 ratio deletion | **CANDIDATE POSITIVE REPAIR: unconditional component theorem** |
| states failing ratio gate | **OPEN** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

Because this is a new positive theorem attachment that changes Route287's frontier, it should receive an independent hostile duplicate before parent promotion from candidate to hostile-certified status.

---

## 13. Primary-source provenance

Primary sources directly inspected and cached under `outputs/G644/sources/`:

1. Andrew Granville and Xuancheng Shao, *When Does the Bombieri--Vinogradov Theorem Hold for a Given Multiplicative Function?*, Forum of Mathematics, Sigma 6 (2018), e15, DOI 10.1017/fms.2018.14. Published PDF SHA-256:
   `c4a8ee0b92dd8e8071148369c4cd2b7223b0a43770dccb951e03007cf0d57f58`.
   Theorem 2.1 is the positive uniform theorem used.
2. Hartmut Siebert and Dieter Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. 122 (1971), 327--341. Relevant primary scan pages copied locally. In particular p.329 states Satz 1a, p.330 displays the target Euler-product bound, and p.331 begins the Perron/zero-free contour argument.
3. M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111--123. PDF SHA-256:
   `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`.
   Proposition 3 and the surrounding discussion were checked as the inherited bare-Möbius source interface.

Controlling project inputs:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G644.md`, SHA-256 `5fd7ac3406f31aa76bc277d3cc7d67bd1e0f2dd0a1d8227eed4e6e635ba3a238`;
- `outputs/G619/RESULT.md`, SHA-256 `3d4ac2fff7a1a21e1fdbac6501ee77a0703079526ca140e4e468207510d5ac67`;
- `synthesis/PARENT_ROUTE_287_hostile_certified_repaired_H4_target_gcd_descent.md`, SHA-256 `dccb9b6be0a7a388bc705dc5f7a994d015877acdf9842264e341b52304e6aab5`.

No withdrawn/corrected result is used positively. No Lean/lake command was run. No push was performed. All G644 writes are under `outputs/G644`.

---

## Final bottom line

G619 correctly identified that the old bare-Möbius citation did not justify the exact descended target-sieved packet. G644 repairs that gap by switching to a theorem explicitly designed to be uniform for multiplicative functions depending on the current scale.

The resulting source-legal theorem is

\[
\boxed{
\sum_{q\le x^{1/2}L^{-B},\ (q,c)=1}
\max_{(r,q)=1}\max_{z\le x}
\left|
\sum_{n\le z,\ n\equiv r(q),\ (n,c)=1}\mu(n)
\right|
\ll_{A,K}xL^{-A}
}
\]

uniformly for every polynomial-size adversarial target `|c|<=x^K`, with fixed-log smooth-weight compatibility.

Therefore the Route287 ratio gate is no longer merely conditional: the states satisfying the root-minus-log condition (644.3), equivalently (644.4), are unconditionally negligible as a **candidate repaired H4 component theorem**.

The complementary H4 survivor remains open.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
