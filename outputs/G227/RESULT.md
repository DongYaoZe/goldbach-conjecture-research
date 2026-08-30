# G227 RESULT — hostile audit of Route103 `M_R` first moment and reduced-AP uniformity

Date: 2026-08-30  
Durable child: `goldbach-g227-260830`  
Logical session: `s_4aeded66fcfedf8a53a05cd0`

## Verdict

**PASS WITH REPAIRS, ONE STRENGTHENING, AND A SHARP NONPRIMITIVE COUNTEREXAMPLE.**

For
\[
M_R(m)=\sum_{\substack{d\mid m\\d\le R}}\mu(d),
\qquad
R=\exp((\log\log(3N))^3),
\]
Route103's complete first moment, smooth-weight formula, reduced-residue progression formula, and the claimed polynomial-modulus coefficient estimate all survive hostile audit. In particular, if
\[
L=\log N,\qquad \ell=\log\log(3N),\qquad q\le N^C,
\]
then for every fixed `A,C>0`, uniformly in `q`,
\[
\boxed{
A_q(R):=\sum_{\substack{d\le R\\(d,q)=1}}\frac{\mu(d)}d
\ll_{A,C}L^{-A}.
}
\]
The missing proof detail is the finite Euler product on the **actual shrinking contour**. It is indeed only poly-`loglog N` after a product-constraint split. Prime factors `p|q` with `p>R` may be discarded **exactly** before Perron, because they cannot divide any `d<=R`.

Route103's root-size AP range is valid but far from maximal for this elementary argument. For a requested final exponent `A`, the literal `O(R)` progression error is absorbable precisely in the regime
\[
\boxed{qR L^A\ll X,}
\]
so the natural safe endpoint from this formula is
\[
q\ll X/(R L^A),
\]
subject also to the polynomial-`q` coefficient lemma. Thus `q<=X^{1/2}L^B` is a convenient but very conservative corollary.

The reduced-residue hypothesis is essential. For nonprimitive classes the correct main coefficient changes. In fact, if `p` is any prime with
\[
R/2<p\le R,
\]
and one takes `q=p`, `a=0`, then the progression sum has a main term asymptotic to `-X/p`, not arbitrary-log cancellation. Hence there is **no** uniform extension of (103.16) to all residues.

Finally, none of these one-variable lemmas controls Route102's fixed-`N` prime--prime or prime--Möbius kernels. A decisive sanity check is
\[
M_R(p^k)=
\begin{cases}
0,&p\le R,\\
1,&p>R,
\end{cases}
\]
so
\[
\sum_{m\le X}M_R(m)\Lambda(m)
=\sum_{\substack{p>R\\p^k\le X}}\log p
\sim X
\]
for macroscopic `X`. Thus excellent unweighted first-moment cancellation can disappear completely under a natural prime weight. Goldbach remains **OPEN**.

---

## 1. Complete first moment: exact

Interchanging finite sums gives
\[
\sum_{m\le X}M_R(m)
=\sum_{d\le R}\mu(d)\Big\lfloor\frac Xd\Big\rfloor.
\]
Hence, with
\[
A(R)=\sum_{d\le R}\frac{\mu(d)}d,
\]
\[
\boxed{
\sum_{m\le X}M_R(m)=XA(R)+E(X,R),
\qquad |E(X,R)|\le\sum_{d\le R}|\mu(d)|\le R.
}
\]
This is valid even without `X>=R`; Route103's macroscopic applications have `X>>R` anyway.

For
\[
F(s)=\sum_{d\ge1}\frac{\mu(d)}{d^{1+s}}=\zeta(1+s)^{-1},
\]
finite Perron from `sigma0=1/log R`, shifted to
\[
\sigma=-\delta,
\qquad
T=\exp(c\sqrt{\log R}),
\qquad
\delta\asymp(\log R)^{-1/2},
\]
has no residue at `s=0`, because `1/zeta(1+s)=s+O(s^2)`. The Huang--Li primary-source contour gives the needed zero-free bounds; treating bounded height with `Z(s)=1/zeta(1+s)` avoids the spurious `zeta'/zeta` pole issue already identified in G106.

The sharp-Perron truncation for coefficients `|mu(d)|/d<=1/d` is only polylogarithmic times `T^{-1}` (plus an `O(R^{-1})` integer-endpoint term if needed), not `R/T`. Thus
\[
A(R)\ll (\log R)^K e^{-c\sqrt{\log R}}.
\]
At `log R=ell^3`,
\[
e^{-c\sqrt{\log R}}=e^{-c\ell^{3/2}}
\ll_A e^{-A\ell}=L^{-A},
\]
so
\[
\boxed{
\sum_{m\le X}M_R(m)\ll_A X L^{-A}
}
\]
whenever `log X asymp log N`, because also `R=o_A(XL^{-A})`.

---

## 2. Smooth macroscopic weights: exact BV remainder

Let `w` be absolutely continuous, compactly supported in a fixed bounded subinterval of `(0,infinity)`, and put
\[
\|w\|_{BV}=\|w\|_\infty+\int|w'(u)|\,du.
\]
For every `d`, one-dimensional Euler/Riemann summation gives uniformly
\[
\sum_{k\ge1}w(dk/X)
=\frac Xd\int_0^\infty w(u)\,du+O(\|w\|_{BV}).
\]
Therefore
\[
\boxed{
\sum_mM_R(m)w(m/X)
=XA(R)\int w+O(R\|w\|_{BV}).
}
\]
No Fourier theorem is involved. If the BV norm is fixed or polylogarithmic and `log X asymp L`, the remainder is `O_A(XL^{-A})` after taking spare logarithms.

---

## 3. Reduced-residue AP formula: exact

Assume `(a,q)=1`. In
\[
dk\equiv a\pmod q,
\]
there are no solutions if `(d,q)>1`; if `(d,q)=1`, then `k` lies in exactly one class modulo `q`. Hence
\[
\#\{k\le X/d:dk\equiv a\pmod q\}
=\frac X{dq}+O(1)
\]
uniformly in `a,d,q`. Summing gives
\[
\boxed{
\sum_{\substack{m\le X\\m\equiv a\ (q)}}M_R(m)
=\frac Xq A_q(R)+O(R),
\quad
A_q(R)=\sum_{\substack{d\le R\\(d,q)=1}}\frac{\mu(d)}d.
}
\]
The same calculation with a fixed smooth weight gives remainder `O(R||w||_{BV})`.

---

## 4. Polynomial-`q` uniformity for `A_q(R)`: certified

### 4.1 Remove primes above `R` exactly

Let
\[
q_R=\prod_{\substack{p\mid q\\p\le R}}p.
\]
For every `d<=R`,
\[
(d,q)=1\iff(d,q_R)=1,
\]
so
\[
A_q(R)=A_{q_R}(R).
\]
Thus primes `p|q` above `R` do not need to be estimated as a tail at all; they are invisible to the truncated coefficient.

### 4.2 Dirichlet series and shrinking-contour finite product

For `q` now squarefree-supported below `R`,
\[
F_q(s)
:=\sum_{(d,q)=1}\frac{\mu(d)}{d^{1+s}}
=\frac1{\zeta(1+s)}P_q(s),
\qquad
P_q(s)=\prod_{p\mid q}(1-p^{-1-s})^{-1}.
\]
Take the same contour as above with `sigma>=-delta` and
\[
\delta\asymp(\log R)^{-1/2}=O(\ell^{-3/2}).
\]
Then
\[
\log|P_q(s)|
\ll\sum_{p\mid q}p^{-1+\delta}.
\]
If `q<=N^C`, split its prime divisors at `Y=2(C+1)L`.

For `p<=Y`, since `delta log Y=O(ell^{-1/2})`,
\[
\sum_{\substack{p\mid q\\p\le Y}}p^{-1+\delta}
\ll_C\sum_{p\le Y}\frac1p
\ll\log\log Y
\ll\log\ell.
\]
For `p>Y`, the product constraint
\[
\sum_{p\mid q}\log p\le\log q\le CL
\]
gives at most `CL/log Y` such primes, while `x^{-1+delta}` is decreasing there. Hence
\[
\sum_{\substack{p\mid q\\p>Y}}p^{-1+\delta}
\ll_C \frac{L}{\log L}(CL)^{-1+\delta}
\ll_C\frac{L^\delta}{\log L}
=O_C(1),
\]
because `delta log L=delta ell=o(1)`.

Therefore
\[
\boxed{|P_q(s)|\ll_C\ell^{K_C}}
\]
uniformly on the actual shrinking contour.

### 4.3 Perron and no residue

Use finite Perron for `F_q(s)R^s/s`. Its coefficients satisfy `|mu(d)|1_{(d,q)=1}/d<=1/d`, so the truncation is uniform in `q` and costs only polylogarithms times `T^{-1}`. At `s=0`,
\[
F_q(s)=\left(s+O(s^2)\right)P_q(0),
\]
so `F_q(s)/s` is analytic: **there is no residue**.

The vertical line contributes
\[
\ll_C \ell^{K}(\log T)^K R^{-\delta},
\]
and horizontal/truncation pieces contribute the same exponential scale (up to powers of logs). Consequently
\[
\boxed{
A_q(R)
\ll_C \ell^K(\log R)^K e^{-c\sqrt{\log R}}
\ll_{A,C}L^{-A}
}
\]
for every fixed `A,C`.

Thus Route103 (103.14) is correct. The proof should explicitly include the product-constraint split above and preferably discard `p>R` first.

---

## 5. Largest safe AP range from the elementary `O(R)` error

Combining the certified coefficient bound with the exact AP formula gives
\[
\sum_{\substack{m\le X\\m\equiv a\ (q)}}M_R(m)
\ll_{A,C}\frac{X}{qL^A}+R,
\qquad (a,q)=1,\ q\le N^C.
\]
For the literal `R` term to be absorbed into the target `X/(qL^A)`, one needs and, at the level of this error estimate, essentially cannot improve upon
\[
\boxed{qRL^A\ll X.}
\]
Therefore for a requested exponent `A`, the natural safe range is
\[
\boxed{q\ll X/(RL^A).}
\]
Since `R=N^{o(1)}` and `X` is macroscopic, this remains polynomial-size and is much larger than `X^{1/2}`.

Route103's stated corollary
\[
q\le X^{1/2}L^B
\]
is valid for every fixed `A,B`, because
\[
R L^{A+B}=o(X^{1/2}).
\]
It is simply not the largest range supplied by the displayed `O(R)` formula.

---

## 6. Nonprimitive residues: exact formula and explicit failure

Let now `a` be arbitrary. Put
\[
h=(d,q).
\]
The congruence `dk=a (mod q)` is solvable iff `h|a`; in that case, after dividing by `h`, there is one class modulo `q/h`. Thus
\[
\#\{k\le X/d:dk\equiv a\pmod q\}
=\frac{Xh}{dq}+O(1).
\]
Hence the correct general formula is
\[
\boxed{
\sum_{\substack{m\le X\\m\equiv a\ (q)}}M_R(m)
=\frac Xq B_{a,q}(R)+O(R),
}
\]
where
\[
\boxed{
B_{a,q}(R)
:=\sum_{\substack{d\le R\\(d,q)\mid a}}
\mu(d)\frac{(d,q)}d.
}
\]
For `(a,q)=1`, this reduces to `A_q(R)`.

Writing `g=(a,q)`, the corresponding infinite Dirichlet series is
\[
\frac1{\zeta(1+s)}
\prod_{p\mid q}(1-p^{-1-s})^{-1}
\prod_{p\mid g}(1-p^{-s}).
\]
The extra factors at `p|g` are not harmless uniformly when a common prime sits near the cutoff. This is not merely a contour-proof defect; the arithmetic statement itself can fail badly.

### Boundary-prime counterexample

By Bertrand, for all sufficiently large `R` there is a prime
\[
R/2<p\le R.
\]
Take `q=p`, `a=0`. Then
\[
B_{0,p}(R)
=A_p(R)-A_p(R/p).
\]
Because `R/p<2`, `A_p(R/p)=1`, while
\[
A_p(R)=A(R)+1/p.
\]
Therefore
\[
\boxed{B_{0,p}(R)=A(R)+1/p-1=-1+o(1).}
\]
Consequently, for macroscopic `X`,
\[
\boxed{
\sum_{\substack{m\le X\\p\mid m}}M_R(m)
=-\frac Xp+o(X/p),
}
\]
because `R=o(X/p)` when `p~R` and `R^2=o(X)`.

There is also a direct coefficient identity. For `p in (R/2,R]`,
\[
M_R(pk)=M_R(k)-1_{p\nmid k},
\]
so, with `Y=floor(X/p)`,
\[
\sum_{k\le Y}M_R(pk)
=\sum_{k\le Y}M_R(k)-Y+\lfloor Y/p\rfloor,
\]
again exposing the `-Y` main term.

Thus **uniform nonprimitive arbitrary-log cancellation is false**.

Two safe recoveries are worth recording:

1. If `(a,q)` has no prime factor `<=R`, then every `d<=R` sees the same coprimality condition as in the reduced case, so `B_{a,q}(R)=A_q(R)` and the reduced coefficient theorem survives.
2. For special fixed/sufficiently small common factors one may express `B_{a,q}` as finite differences of reduced coefficients at smaller cutoffs and recover cancellation if every resulting cutoff remains in the zero-free regime. This is a separate lemma, not a uniform all-nonprimitive statement.

---

## 7. Route102 coupled prime kernels are not controlled by these lemmas

Route102's ordinary kernel is
\[
\mathcal H_R^{(0)}(N)
=\sum_{m_1,m_2>1}M_R(m_1)M_R(m_2)
\sum_{m_1r+m_2s=N}\Lambda(r)\Lambda(s),
\]
and the centered term is
\[
\mathcal E_R(N)
=-\sum_{m>1}M_R(m)
\sum_{mr+y=N}\Lambda(r)\mu(y).
\]
The weight seen by `M_R(m_1)` is not a fixed smooth function or a fixed unweighted residue-class indicator. It contains a reflected prime or prime--Möbius condition depending on other live variables. The one-variable lemmas therefore cannot be inserted by summation by parts or by a pointwise AP estimate.

A simple exact warning is stronger than an abstract functional-analysis objection. Since `Lambda` is supported on prime powers,
\[
M_R(p^k)=0\quad(p\le R),
\qquad
M_R(p^k)=1\quad(p>R).
\]
Hence
\[
\sum_{m\le X}M_R(m)\Lambda(m)
=\sum_{\substack{p>R\\p^k\le X}}\log p
=X+o(X)
\]
by the prime number theorem for macroscopic `X`; the contribution from bases `p<=R` removed from `psi(X)` is only `N^{o(1)}` at the present cutoff.

So a natural prime weight destroys the complete first-moment cancellation completely. Any legal use inside Route102 must preserve the `M_R` sign **before** prime conditioning and needs a genuinely coupled dispersion / bilinear theorem. Route103's own caution on this point is correct.

---

## 8. Cauchy warning

Every `R`-rough integer has `M_R(m)=1`. Standard sieve estimates on macroscopic intervals with this subpower `R` give
\[
\#\{m\le X:P^-(m)>R\}\asymp X/\log R.
\]
Therefore
\[
\sum_{m\le X}|M_R(m)|^2\gg X/\log R.
\]
This is vastly larger than `X/L^A`, so Route103's warning that an early Cauchy step can erase the first-moment saving is mathematically sound.

---

## 9. Final classification

| Route103 claim | G227 verdict |
|---|---|
| complete first moment `XA(R)+O(R)` | **EXACT / certified** |
| `A(R)<<poly(log R)e^{-c sqrt(log R)}` | **certified from standard zero-free/Perron contour** |
| arbitrary-log complete cancellation at `R=e^{ell^3}` | **certified** |
| smooth Euler/BV formula | **EXACT / certified** |
| reduced-residue AP formula `X A_q(R)/q+O(R)` | **EXACT / certified** |
| polynomial-`q` bound `A_q(R)<<_{A,C}L^{-A}` | **certified after explicit finite-product audit** |
| primes `p|q` above `R` need an analytic tail estimate | **unnecessary; they can be discarded exactly** |
| root-size range `q<=X^{1/2}L^B` | **correct but nonoptimal** |
| largest range supplied by elementary `O(R)` error | **`qRL^A<<X` for target exponent `A`** |
| same cancellation for arbitrary nonprimitive residues | **FALSE**; boundary-prime counterexample gives `~-X/p` |
| exact general nonprimitive coefficient `B_{a,q}(R)` | **proved** |
| some nonprimitive large-gcd-prime sectors can be recovered | **yes, with explicit extra hypotheses** |
| one-variable lemmas control Route102 coupled prime kernels | **NO / illegal without a new coupled theorem** |
| early Cauchy preserves the saving | **NO** |
| Goldbach conjecture | **OPEN** |

## Parent-safe statement

> For `R=exp((loglog(3N))^3)` and macroscopic `X`, `M_R` has arbitrary-log cancellation in complete sums, fixed-BV smooth sums, and reduced residue classes. Uniformly for fixed `C` and `q<=N^C`, the coefficient `A_q(R)` is `O_{A,C}(log^{-A}N)`; the proof uses the zeta zero-free contour plus a product-constraint estimate showing the `p|q` Euler factor is only poly-`loglog N` on the actual shrinking line. The progression lattice error is `O(R)`, so for a target exponent `A` it is absorbable up to `qR log^A N << X`, considerably beyond the root-size corollary. For general nonprimitive residues the main coefficient changes to `B_{a,q}(R)`, and uniform cancellation is false: if `q=p`, `a=0`, and `R/2<p<=R`, then the sum is `~-X/p`. These one-variable facts do not control the Route102 fixed-`N` prime kernels; indeed `sum M_R(n)Lambda(n)~X`. Goldbach remains open.
