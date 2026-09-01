# G763 RESULT — Chen-style switching / double-sieve refinement of the Li–Liu `(1+1.9)` certificate

Date: 2026-09-01
Durable child: `goldbach-g763-260901`
Logical session: `s_49809b84ac3fa56b4790f091`

## Verdict

**RIGOROUS NO-GO FOR THE CURRENT PUBLISHED-INPUT CERTIFICATE ARCHITECTURE, WITH A QUANTIFIED EXPONENT BUDGET. NO GOLDBACH CLOSURE.**

The Li–Liu 2026 `(1+1.9)` proof can certainly be improved numerically by more elaborate parameters and Wu's double sieve; the authors explicitly state that the exponent `1.9` can be replaced by `1.894`. However, reopening the proof shows that this is a **scalar improvement of the same prime-or-semiprime certificate**, not a separation of the `r=1` branch from the `r`-prime branch.

The decisive point occurs **before any switching**. Li–Liu's fundamental weight is exactly `1` on

1. a prime complement, or
2. a selected semiprime complement `rq` whose smaller prime lies in a prescribed interval,

and is `0` on the other cases relevant to the proof. All later Buchstab decompositions and Chen-switching estimates are designed to lower-bound this union by upper-bounding unwanted higher-almost-prime terms. Improving those nonnegative upper/lower sieve constants does not change the observable from `prime + selected semiprime` to `prime`.

The numerical obstruction is also sharp. In the published `a=1.9` parameter set, the final normalized margin is only

\[
4D_{1,1.9}(N)\ge 0.00172\,C(N)\frac{N}{\log^2N}.
\]

Writing

\[
r\le q^\rho,\qquad a=1+\rho,
\]

the `G_3` term alone has the exact source kernel

\[
g_3(\rho)=8\log\frac1\rho.
\]

Since `G_3` occurs with coefficient `-4`, lowering `rho` from `0.9` costs

\[
\boxed{32\log\frac{0.9}{\rho}}
\]

in the normalized `4D` constant, before any other parameter changes.

Consequently, if every other printed constant were frozen, the current `0.00172` reserve would allow only

\[
\boxed{\rho>0.89995162630005\ldots}
\]

or

\[
\boxed{a>1.89995162630005\ldots}.
\]

Thus the existing margin by itself improves `1.900000` by only about `4.84\times10^{-5}`.

At the author-stated double-sieve target `a=1.894`, i.e. `rho=0.894`, the `G_3` change alone costs

\[
32\log(0.9/0.894)=0.21404762082549\ldots.
\]

To remain positive relative to the published `0.00172` margin, all other reoptimizations and double-sieve improvements must therefore contribute a **net gain exceeding**

\[
\boxed{0.21232762082549\ldots},
\]

about `123.45` times the current final margin. This quantifies how nontrivial the stated `1.894` refinement must be.

None of Wu's published double-sieve inequalities, Matomäki–Zuniga Alterman's weighted switching, or Li–Liu's existing Buchstab partitions supplies a positive lower bound for the `r=1` branch alone. A new branch-sensitive theorem would be required.

Goldbach remains **OPEN**.

---

## 1. Primary-source basis

The following primary sources were read directly and copied into `outputs/G763/sources/` for provenance.

### 1.1 Li–Liu 2026

Jiamin Li and Jianya Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224v2.

Preserved source bundle SHA-256:

`F183FD810DDDB5FD1AC94040B769F1D906AB16B78D7F16A68E28B7E3ACD03353`.

Primary TeX SHA-256:

`819995667A2BD1246BF489B11F398B4694323EA6FDD400C83D51A497C0E33283`.

Theorem 1.1 states that every sufficiently large fixed even `N` has quantitatively many representations

\[
N=p+rq,\qquad r\le q^{9/10},
\]

where `p,q` are prime and `r=1` or prime, with

\[
D_{1,1.9}(N)>0.0004\,C(N)\frac{N}{\log^2N}.
\]

The proof itself establishes the slightly stronger displayed numerical inequality

\[
4D_{1,1.9}(N)\ge0.00172\,C(N)\frac{N}{\log^2N}.
\]

Immediately after Theorem 1.1 the authors state that `1.9` can be improved to `1.894` using more intricate parameters and Wu's double sieve. The v2 source contains **only this remark** about `1.894`; searching the full source finds no separate `1.894` parameter table or proof. Therefore G763 treats `1.894` as an **author-stated refinement**, not as a numerical derivation independently reconstructed here.

### 1.2 Wu double sieve

J. Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, arXiv:0709.3764.

Preserved text SHA-256:

`2E6BD146E686A5F263E5A8A024DC949B33C116036843814004290A802CD218EC`.

Wu defines double-sieve correction functions `H(s)` and `h(s)` for nonnegative convolutional sieve weights `sigma` and obtains improved upper/lower estimates of the shape

\[
\Phi\le (A-H)\Theta,
\qquad
\Phi\ge (a+h)\Theta.
\]

The applications in Section 4 improve upper or lower bounds for specified **nonnegative sifted sums**. This is genuine extra structure beyond the classical linear sieve, but the object is not a signed prime-versus-semiprime branch indicator.

### 1.3 Matomäki–Zuniga Alterman weighted switching

K. Matomäki and S. Zuniga Alterman, *Weighted sieves with switching*, arXiv:2405.19063 / Math. Proc. Camb. Phil. Soc. 179 (2025).

Preserved text SHA-256:

`17A05CCB05624C8E81461C5A172CF12F3616C35C2C692EF7F54DD6C8A13CC407`.

Their switching setup explicitly replaces the bad contribution by

\[
W^+(n)=\max(W(n),0)
\]

and then by a squarefree nonnegative weight containing

\[
|\mu(n)|W^+(n).
\]

The switched term is then **upper-bounded** using the switched sequence's level of distribution and main-term comparison assumptions. Consequently, a negative coefficient introduced solely to cancel the selected semiprime branch does not survive this switching operation as a signed coefficient.

---

## 2. The prime and semiprime branches merge before switching

Li–Liu define

\[
\mathscr A=\{N-p:p<(1-\varepsilon)N\},
\]

and, for

\[
\tau=\frac{a-1}{a}-\varepsilon,
\qquad 0<\alpha<\tau<\frac12,
\]

the fundamental weight

\[
\begin{aligned}
w(n)=&\;\mathbf 1_{P^-(n)\ge N^\alpha}
-\mathbf 1_{\Omega(n)=2}\mathbf 1_{P^-(n)\ge N^\tau}\\
&+\mathbf 1_{\Omega(n)\ge3}\mathbf 1_{P^-(n)\ge N^\tau}
-\mathbf 1_{\Omega(n)\ge3}\mathbf 1_{P^-(n)\ge N^\alpha}.
\end{aligned}
\tag{2.1}
\]

Their case analysis proves exactly:

- if `P^-(n)<N^alpha`, then `w(n)=0`;
- if `N^alpha<=P^-(n)<N^tau`, then `w(n)=1` exactly when `Omega(n)=2`;
- if `P^-(n)>=N^tau`, then `w(n)=1` exactly when `n` is prime.

Define

\[
P_{\mathscr A}(N):=\#\{n\in\mathscr A:n\text{ prime}\}
\]

and

\[
E_{\alpha,\tau}(N)
:=\#\{n\in\mathscr A:n=rq,\ r\le q\text{ prime},\ N^\alpha\le r<N^\tau\}.
\]

Then the source's case split gives the exact identity

\[
\boxed{
\sum_{n\in\mathscr A}w(n)=P_{\mathscr A}(N)+E_{\alpha,\tau}(N).
}
\tag{2.2}
\]

This is the central G763 observation. The prime and admitted semiprime branches are already added with the **same positive coefficient** before Chen switching appears.

For a semiprime in (2.2), `n>epsilon N` and `r<N^tau`; hence

\[
q>\varepsilon N^{1-\tau}.
\]

Putting `rho=a-1`, so that ignoring the arbitrarily small epsilon loss

\[
\tau=\frac{\rho}{1+\rho},
\]

gives

\[
r\le q^\rho.
\]

At `rho=0.9`,

\[
\tau=\frac9{19}-\varepsilon.
\]

Thus the `9/10` exponent is already encoded in the boundary between the **kept semiprime interval** and the semiprimes removed by the weight.

---

## 3. Where Chen switching is actually used in Li–Liu

For `a>1.5`, Li–Liu first obtain a weighted inequality involving

\[
S_1,S_2,S_3,S_4,S_5,S_6.
\]

They then nest and repeatedly Buchstab-expand it. For `a=1.9` with

\[
\alpha=\frac4{53},\qquad
\beta=\frac4{33},\qquad
\gamma=\frac3{11},\qquad
\tau=\frac9{19}-\varepsilon,
\]

the final twelve-term inequality is

\[
\begin{aligned}
4D_{1,1.9}(N)\ge {}&3G_1+G_2-4G_3-G_4-G_5+G_6+G_7\\
&-2G_8-G_9-G_{10}-G_{11}-G_{12}+O(N^{49/53}).
\end{aligned}
\tag{3.1}
\]

The switched terms are used as **upper bounds for bad contributions**. For example, `G_8` is converted into a switched set `B` and upper-sieved. In the discussion section Li–Liu explicitly explain that their switching principle provides upper bounds, not lower bounds, and they point out that they had to construct the more complicated twelve-term weight because they could not obtain the needed lower bound for the simpler positive `S_6` term by switching.

This source-level architecture matters:

\[
\boxed{
\text{switching helps remove bad mass from (2.2); it does not split the two positive branches in (2.2).}
}
\tag{3.2}
\]

---

## 4. Exact numerical budget carried by `G_3`

Li–Liu define

\[
G_3
=\sum_{N^\tau\le p\le N^{1/2}}S(\mathscr A_p;\mathscr P(N),p)
\]

(up to the source's coprimality and epsilon conditions) and prove

\[
G_3\le g_3\,C(N)\frac{N}{\log^2N}(1+o(1)),
\]

with

\[
g_3=8\int_\tau^{1/2}\frac{du}{u(1-u)}.
\tag{4.1}
\]

Set

\[
\rho=a-1,
\qquad
\tau=\frac{\rho}{1+\rho}
\]

for the exponent calculation, suppressing the final arbitrarily small epsilon. Since

\[
\frac{1-\tau}{\tau}=\frac1\rho,
\]

(4.1) becomes

\[
\boxed{g_3(\rho)=8\log(1/\rho).}
\tag{4.2}
\]

At `rho=0.9`,

\[
g_3=8\log(10/9)=0.84288412526261\ldots,
\]

consistent with the source's upper bound `g_3<=0.84289`.

Because (3.1) contains `-4G_3`, replacing `rho=0.9` by a smaller `rho` changes the normalized lower-bound constant, before all other changes, by

\[
\boxed{
-32\log\frac{0.9}{\rho}.
}
\tag{4.3}
\]

This gives a clean theorem-design budget independent of the details of how the other eleven terms are reoptimized.

---

## 5. How little the published margin alone can move `0.9`

The source's printed constants are

\[
\begin{array}{c|c}
\text{term}&\text{bound constant}\\\hline
g_1&14.87710\\
g_2&9.11587\\
g_3&0.84289\\
g_4&23.60636\\
g_5&19.51976\\
g_6&1.63357\\
g_7&3.79029\\
g_8&0.60962\\
g_9&5.27231\\
g_{10}&5.40996\\
g_{11}&0.10191\\
g_{12}&0.66821
\end{array}
\]

and give

\[
3g_1+g_2-4g_3-g_4-g_5+g_6+g_7-2g_8-g_9-g_{10}-g_{11}-g_{12}\ge0.00172.
\tag{5.1}
\]

Let `J` denote the **net improvement in all non-`G_3` normalized terms** after changing parameters, applying a double sieve, or changing the Buchstab partition. Keeping the same `G_3` kernel, (4.3) gives the budget

\[
\boxed{
K(\rho,J)
=0.00172+J-32\log\frac{0.9}{\rho}.
}
\tag{5.2}
\]

A positive lower bound requires `K(rho,J)>0`.

With `J=0`,

\[
\rho>0.9\exp(-0.00172/32)
=0.8999516263000548\ldots.
\tag{5.3}
\]

Equivalently,

\[
a>1.8999516263000548\ldots.
\]

So the published reserve, by itself, pays for only

\[
0.9-\rho<4.83737\times10^{-5}.
\]

This is far smaller than the `0.006` improvement asserted in the source remark.

---

## 6. Exact cost of the stated `1.894` refinement

For the author-stated target

\[
a=1.894,
\qquad
\rho=0.894,
\]

we have the exact rational boundary

\[
\tau=\frac{0.894}{1.894}=\frac{447}{947}
=0.4720168954593453\ldots.
\]

Then

\[
g_3(0.894)=8\log(1/0.894)
=0.8963960304689833\ldots,
\]

so

\[
\Delta g_3
=0.0535119052063729\ldots.
\]

The coefficient `-4` in (3.1) turns this into the loss

\[
\boxed{
4\Delta g_3
=0.2140476208254915\ldots.
}
\tag{6.1}
\]

Therefore the other terms must collectively gain more than

\[
\boxed{
0.2140476208254915-0.00172
=0.2123276208254915\ldots
}
\tag{6.2}
\]

for the final lower bound to stay positive.

Relative to the current final reserve,

\[
\frac{0.2123276208\ldots}{0.00172}
=123.44629\ldots.
\]

Thus the primary-source remark that Wu's double sieve plus more intricate parameters can reach `1.894` is completely consistent with the proof architecture, but it cannot be interpreted as a perturbative use of the current `0.00172` margin. A substantial rebalancing of several terms is mandatory.

The reproducible computation is preserved in

- `constant_budget.py`;
- `constant_budget.txt`.

Script SHA-256:

`EBA0F0B7F7CD9815B44356AC4BE023020F0DD7E204BF359F57346924426114E1`.

Output SHA-256:

`C968CBC48148C2D2E645CB33609D82CF39DFC47559160E1ACBD916928AE8B540`.

---

## 7. Test 1 — can Wu's Chen double sieve separate `r=1`?

**Result: no, not from its published inequalities as currently inserted.**

Wu's double sieve is a real improvement over the classical linear sieve. For admissible nonnegative convolution weights `sigma`, it replaces classical bounds by

\[
A(s)\mapsto A(s)-H(s)
\]

on an upper-bound side and

\[
a(s)\mapsto a(s)+h(s)
\]

on certain lower-bound sides, with positive numerical corrections.

This can improve several constants in a Chen-style weighted inequality and is exactly the kind of mechanism that can fund the `J` in (5.2). It is therefore plausible as the mechanism behind Li–Liu's stated `1.894` refinement.

But its inputs and outputs are still bounds for **nonnegative sifted sums**. It does not attach a sign `+1` to prime complements and `-1` to the selected semiprime complements in (2.2). Replacing a linear-sieve bound for a `G_j` by a sharper Wu bound leaves the left-side target of the weighted inequality unchanged.

Hence

\[
\boxed{
\text{Wu double-sieve gain }J>0\text{ can lower }a,\text{ but does not by itself turn }P+E\text{ into }P.
}
\tag{7.1}
\]

This is an architecture statement, not an impossibility theorem for every future double-sieve construction. A new double-sieve inequality whose observable is branch-sensitive would be new mathematics beyond the cited rows.

---

## 8. Test 2 — can modern weighted switching preserve a semiprime penalty?

**Result: no for the Matomäki–Zuniga Alterman switching theorem as published.**

Suppose one tries to alter (2.1) by giving the selected semiprime branch a negative correction. The exact desired prime-only identity would be

\[
P_{\mathscr A}(N)
=\sum_{n\in\mathscr A}w(n)-E_{\alpha,\tau}(N).
\tag{8.1}
\]

A switching theorem applied to the `-E` term would have to remember that this term carries a negative coefficient in the final coupled expression.

In the modern weighted-switching framework, however, the bad contribution is deliberately replaced by

\[
W^+=\max(W,0)
\]

and then by

\[
|\mu|W^+.
\]

The switched sequence is therefore nonnegative. This is perfectly legitimate for proving upper bounds on a bad contribution, but it is not a sign-preserving transform of an arbitrary branch coefficient.

Thus a negative semiprime selector cannot be sent through that theorem and later recovered as if its original sign had survived.

The useful conclusion is more precise than simply saying “switching loses parity”:

> weighted switching remains legal for obtaining an **upper bound for `E`** in (8.1), but the published theorem supplies no reason that this upper bound is small enough to fit under the tiny prime-or-semiprime lower-bound reserve.

A successful post-hoc subtraction route would therefore require a new quantitatively tiny bound for `E_{alpha,tau}` in exactly the Li–Liu support.

---

## 9. Test 3 — alternative Buchstab partition with the branches kept distinct

There is no algebraic obstruction to labeling the branches separately. Equation (8.1) does exactly that.

More generally introduce a parameter `0<=lambda<=1` and define

\[
w_\lambda(n)
=w(n)-(1-\lambda)\mathbf1_{\Omega(n)=2}
\mathbf1_{N^\alpha\le P^-(n)<N^\tau}.
\tag{9.1}
\]

Then

\[
\sum_{n\in\mathscr A}w_\lambda(n)
=P_{\mathscr A}(N)+\lambda E_{\alpha,\tau}(N).
\tag{9.2}
\]

- `lambda=1` is Li–Liu's present observable;
- `lambda=0` is the desired prime-only observable.

Every move from `lambda=1` toward `lambda=0` introduces an additional negative term

\[
-(1-\lambda)E_{\alpha,\tau}(N).
\]

Hence a branch-separated Buchstab linear program needs an upper-bound row for `E` strong enough to pay for that subtraction. No such row appears in the audited Li–Liu, Wu, or weighted-switching sources.

This isolates the exact missing certificate entry:

\[
\boxed{
E_{\alpha,\tau}(N)
\le U_E\,C(N)\frac{N}{\log^2N}
\quad\text{with }U_E\text{ below the available positive reserve.}
}
\tag{9.3}
\]

Even granting the full theorem-level `0.0004` lower-bound constant as if it were directly available for the exact union (2.2), a naive subtraction proof would need

\[
U_E<0.0004.
\tag{9.4}
\]

The audited literature contains no such estimate. This comparison is deliberately one-sided: G763 does **not** claim a lower bound showing that `E` must exceed `0.0004`; it only records that the required tiny upper bound is absent.

---

## 10. Prime-only terminal sieve and the classical parity endpoint

There is another way to see the same obstruction.

Up to the easily isolated cases where the prime `p` defining `N-p` divides `N`, the prime branch is the terminal sift

\[
S(\mathscr A;\mathscr P(N),N^{1/2}).
\tag{10.1}
\]

Indeed, if `p\nmid N`, then `(N-p,N)=1`; any composite `N-p` has a prime factor below its square root and hence below `N^{1/2}`, so it is removed. The exceptional defining primes dividing `N` contribute at most `O(\omega(N))` elements and are negligible on the `N/log^2N` scale.

Buchstab's identity can therefore keep the prime branch literally distinct all the way to `N^{1/2}`. But the ordinary lower linear sieve reaches its parity endpoint there. Li–Liu themselves repeatedly use the property

\[
\boxed{f(s)=0\qquad(s\le2)}.
\tag{10.2}
\]

At a sieve threshold `z=N^{1/2}`, an ordinary distribution level `Q=N^theta` gives

\[
s=\frac{\log Q}{\log z}=2\theta.
\]

Thus

- Bombieri–Vinogradov `theta=1/2` gives `s=1`;
- even the source's conditional `WEH(0.999)` would give `s=1.998<2`.

The ordinary lower linear sieve is therefore still zero at the prime-only endpoint even under that near-level-one hypothesis. This is consistent with Li–Liu obtaining `(1+1.4)` under `WEH(0.999)`, not `(1+1)`.

Wu's double sieve supplies special sequence-dependent corrections to some nonnegative sifted sums, so (10.2) is **not** asserted here as a universal no-go for every double-sieve construction. What was not found in Wu's published rows is a positive terminal estimate for the exact fixed-`N` prime-only sift (10.1) strong enough to prove Goldbach.

---

## 11. Rigorous scope of the no-go certificate

G763's no-go is the following precise statement.

### No-go statement

Consider a refinement that:

1. starts from Li–Liu's fundamental weight (2.1), hence from the positive observable `P_A+E_{alpha,tau}`;
2. uses Buchstab identities to repartition nonnegative sifted sets;
3. replaces existing upper/lower linear-sieve estimates by Wu double-sieve estimates on those same nonnegative sums and/or by Matomäki–Zuniga-style switched upper bounds;
4. introduces no new independent upper bound for `E_{alpha,tau}` and no new direct lower bound for the prime-only terminal sift.

Then such a refinement can improve the numerical lower bound and can lower the allowed semiprime exponent `rho`, but it **cannot logically imply `P_A(N)>0`** merely from positivity of the resulting certificate, because the left-side positive observable still contains `E_{alpha,tau}` with nonnegative coefficient.

This follows directly from the exact branch identity (2.2): improving estimates downstream does not alter which atoms have coefficient `1` in the starting weight.

### What this does not say

It does **not** prove that:

- no future Chen double sieve can ever prove Goldbach;
- no new switching identity can preserve a branch-sensitive signed observable;
- no independent theorem can upper-bound `E_{alpha,tau}` sufficiently sharply;
- Li–Liu's stated `1.894` scalar refinement is false.

Those would be stronger claims and are not established.

---

## 12. Most useful next theorem targets

G763 isolates three concrete routes that would genuinely change the situation.

### A. A branch-sensitive switched inequality

Construct a switching theorem for a coupled observable in which the prime and selected semiprime coefficients remain distinct through the analytic estimate, rather than replacing the relevant part by `W^+` / `|mu|`.

### B. A tiny fixed-`N` upper bound for the kept semiprime branch

Prove an estimate for

\[
E_{\alpha,\tau}(N)
=\#\{N-p=rq:\ N^\alpha\le r<N^\tau,\ r\le q,\ p,r,q\text{ prime}\}
\]

that is quantitatively compatible with subtraction from a separately established lower bound for `P+E`. This is a genuine fixed-target prime-times-prime correlation problem, not just a change in Buchstab bookkeeping.

### C. A positive prime-only terminal sieve estimate

Prove a new fixed-`N` estimate for the terminal sift (10.1) that breaks the ordinary `f(s)=0` endpoint. Any positive uniform main-term lower bound here would be breakthrough-level.

---

## 13. Status table

| Statement | Status |
|---|---|
| Li–Liu `(1+1.9)` theorem and `0.0004` lower bound | **literature; primary source audited** |
| Fundamental weight equals prime branch plus selected semiprime branch | **proved_lemma from source case split** |
| `tau=rho/(1+rho)` exponent relation | **proved algebraically** |
| `g3(rho)=8 log(1/rho)` | **proved from source integral** |
| Fixed-other-terms threshold `rho>0.8999516263...` | **exact numerical consequence of certified `0.00172` margin** |
| Cost at `rho=0.894` is `0.2140476208...` | **exact numerical consequence** |
| Required non-`G3` gain for `1.894` exceeds `0.2123276208...` | **exact numerical consequence** |
| Li–Liu's `1.894` remark has a full parameter proof in v2 | **not found; source contains only the remark** |
| Wu double sieve improves nonnegative sieve constants | **literature; primary source audited** |
| Wu's published rows separate `r=1` from admitted semiprimes | **no such row found** |
| MZA switching preserves an arbitrary negative semiprime coefficient | **false for published setup; it uses `W^+` and `|mu|`** |
| Current published-input architecture implies a positive prime branch | **no** |
| Goldbach conjecture | **OPEN** |

---

## 14. Parent-facing conclusion

The best reusable conclusion is not merely “parity still blocks the proof.” It is a more exact interface:

\[
\boxed{
\text{Li–Liu's branch merger occurs in the initial weight, before switching.}
}
\]

Chen/Wu switching and double-sieve improvements can substantially improve the **cost of deleting bad higher-almost-prime regions** and can plausibly fund the stated move from `1.9` to `1.894`. They do not, in their current published form, alter the fact that the retained positive observable is

\[
P_{\mathscr A}(N)+E_{\alpha,\tau}(N).
\]

The precise next missing row is either a sufficiently strong upper bound for `E_{alpha,tau}` or a new positive lower bound for the terminal prime-only sift. Without one of those, a sharper scalar `(1+a)` constant remains an almost-prime theorem rather than binary Goldbach.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
