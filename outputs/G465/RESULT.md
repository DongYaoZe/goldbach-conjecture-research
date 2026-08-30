# G465 RESULT — balanced Type-III reciprocal attack beyond 9/16

Date: 2026-08-30
Durable child: `goldbach-g465-260830`

## Verdict

**NEGATIVE CERTIFICATE, WITH A SHARPER THEOREM TARGET. No fixed-power substrip beyond `beta=9/16` is certified by the audited current theorems. Goldbach remains OPEN.**

Starting from G451's asymmetric Vaughan decomposition, the obstruction is the genuine balanced weighted Type-III reciprocal cell

\[
T_q(K)=\sum_{d,\ell,k\asymp X}
 a_d b_\ell c_k\,
 e_q\!\left(K\overline{d\ell k}\right),
\qquad
X=P^{1/3},
\]

on the actual primitive squarefree-composite family

\[
Q=N^{1/2},\qquad P=N^\beta,\qquad
\frac9{16}<\beta<\frac7{12},
\]

with fixed primitive numerator/frequency layer `K` and divisor/log-bounded coefficients.

No audited Bourgain–Garaev, Bettin–Chandee/Wright, dense-divisibility, or 2026 complete-Kloosterman theorem opens any nonempty new interval.

The useful new information is that several apparent interface obstructions can be sharpened:

1. Bourgain's arbitrary-modulus projection/non-concentration hypothesis is **not** the real obstruction for inverse images of balanced intervals; it can be met. The fatal gaps are the theorem-selected factor count `k=k(gamma)`, the weighted three-factor interface, and the lack of a quantitative saving large enough for this application.
2. A genuinely legal additive-reciprocity use of Wright's **fixed denominator factor** theorem can keep one balanced factor as `R`; it still fails numerically, with its best term already
   \[
   \boxed{N^{67/64+o(1)}}
   \]
   at `beta=9/16`.
3. Blomer–Pascadi's 2026 all-modulus complete-Kloosterman theorem can be reached after a legal completion of one balanced factor, but the resulting coefficient lives on a modular inverse image rather than an ordinary interval. Even if that interface is granted for free, the best general bound is still worse than the original Type-III trivial size by
   \[
   \boxed{q^{(5-8\beta)/18+o(1)}},
   \]
   namely `q^(1/36)` at the wall and `q^(1/54)` at the hostile top.

Thus the `9/16` wall survives this attack.

---

## 1. Starting geometry

G451 uses the asymmetric Vaughan choice

\[
U=P^{2/5},\qquad V=P^{5/8}
\]

to remove the old mandatory symmetric Type-II endpoint. The remaining term

\[
\mu_{\le U}*\Lambda_{\le V}*1
\]

contains the unavoidable balanced cell

\[
d\asymp\ell\asymp k\asymp X=P^{1/3}.
\]

Every bipartition of the three factors is

\[
P^{1/3}\times P^{2/3}.
\]

The existing Irving bilinear shadow is

\[
\boxed{Q^{5/4}P^{2/3}}.
\]

Its global `N` exponent is

\[
\frac58+\frac{2\beta}{3},
\]

which is exactly `1` at `beta=9/16` and equals `73/72` at `beta=7/12`.

Therefore any theorem that merely regroups two of the three inverse factors cannot cross the wall without extracting an additional genuinely three-factor gain.

---

## 2. Bourgain–Garaev multilinear inverse sums

### Prime-field theorem

Bourgain–Garaev's prime-field theorem `thm:Kloost 1/2` has exactly the desired multiplicative-inverse phase and arbitrary bounded individual coefficients. For three intervals it gives a saving

\[
p^{-\delta(\varepsilon,3)}
\]

when the product of their lengths exceeds `p^(1/2+epsilon)`.

Our product length is

\[
P=Q^{2\beta},
\]

so the size hypothesis is easy. The fatal hypotheses are instead:

- the modulus must be **prime**, while G465 needs the full squarefree-composite `q~Q` family;
- the saving is only existential.

A direct pointwise three-factor estimate of the form

\[
|T_q(K)|\ll Pq^{-\delta}
\]

would need

\[
\boxed{\delta>2\beta-1}
\]

after summing the complete `q` family. Hence one would need at least `1/8` at `beta=9/16` and `1/6` at `beta=7/12`; the source states no such quantitative value.

### Arbitrary modulus

The residue-ring paper quotes Bourgain's arbitrary-modulus multilinear lemma. For each `gamma>0` it produces some

\[
\varepsilon(\gamma),\quad \tau(\gamma)>0,
\quad k=k(\gamma),
\]

for `k` unweighted sets satisfying size and projection non-concentration conditions.

A useful correction to the previous obstruction ledger is:

\[
\boxed{\text{the projection hypothesis itself is compatible with the balanced inverse intervals.}}
\]

Indeed, if `I` has length

\[
X=Q^\theta,\qquad \theta=\frac{2\beta}{3}\in\left(\frac38,\frac7{18}\right),
\]

then inversion is a bijection on units, and any projection fiber modulo a divisor `q_1|q` contains at most

\[
\frac{X}{q_1}+1
\]

points. After the standard `Q^{o(1)}` coprimality loss, this satisfies the source condition for any fixed `gamma<theta` on sufficiently large divisor scales.

So the genuine blockers are:

1. the theorem chooses an unspecified number `k(\gamma)` rather than certifying the required **three** factors;
2. the exact cell is weighted by `mu`, `Lambda`, and a third coefficient;
3. the saving `tau(gamma)` is existential and is not known to exceed the required `2beta-1` in a direct pointwise use.

The explicit arbitrary-modulus Bourgain–Garaev **bilinear** theorem, after grouping two factors, gives only

\[
N^{1/2+11\beta/12+o(1)},
\]

which is nontrivial only for

\[
\beta<\frac6{11}<\frac9{16}.
\]

Thus Bourgain–Garaev supplies no certified new strip.

---

## 3. Dense-divisibility cannot cover the actual q-family

Squarefree composite does not imply dense divisibility. The family

\[
q=p_1p_2,\qquad p_1,p_2\asymp Q^{1/2}
\]

is squarefree and has divisors only at exponent scales approximately

\[
0,\quad \frac12,\quad 1.
\]

It therefore has no generic `Q^(1/3)`-scale divisor. Such semiprimes form a polynomial-sized family up to logarithmic loss, so they cannot be discarded in a fixed-power estimate.

Even if one restricts to a densely-divisible subfamily, the available Polymath/Zhang Type-III distribution theorem has the wrong modulus scale. With convolution length `P`, our modulus is

\[
Q=P^{1/(2\beta)}\in(P^{6/7},P^{8/9}),
\]

while the cited Type-III theorem reaches only

\[
P^{2/3+o(1)}
\]

and additionally requires special modulus support. Hence dense divisibility does not bridge the wall.

---

## 4. Strongest Wright fixed-R regrouping still fails

G451 already checked the `R=1` Bettin–Chandee collapse, giving after material-frequency restoration

\[
P^{19/20}Q+PQ^{7/8},
\]

with the second term critical exactly at `beta=9/16`.

G465 tested a stronger use that genuinely keeps the third balanced factor.

For `x=d\ell k`, additive reciprocity gives exactly

\[
e_q(Nh\overline{x})
=
 e\!\left(-\frac{Nh\overline q}{d\ell k}\right)
 e\!\left(\frac{Nh}{qd\ell k}\right).
\]

The second factor is a smooth bounded-variation correction on the dyadic box and can be tensor-separated at `N^{o(1)}` cost.

Fix `k\asymp P^{1/3}` and apply Wright's theorem with

\[
M_W=Q,\qquad
N_W=P^{2/3},\qquad
A_W=H=P/Q,\qquad
R_W=k\asymp P^{1/3},\qquad
\vartheta=-N.
\]

Here the arbitrary `m`-coefficient is the actual signed squarefree `q` sequence, so the theorem mapping does not require erasing `mu(q)` before the estimate. The exact coprimality and length hypotheses are satisfied.

After taking the L2 norms, summing the fixed-`k` estimate over `k`, and restoring the Poisson factor `H^{-1}`, Wright's five displayed terms become

\[
\boxed{
Q P^{13/12},\quad
Q^{3/4}P^{31/24},\quad
Q^{23/20}P^{29/30},\quad
Q^{19/20}P^{67/60},\quad
Q^{1/2}P^{17/12}.
}
\]

Their `N` exponents are

\[
\frac12+\frac{13\beta}{12},\quad
\frac38+\frac{31\beta}{24},\quad
\frac{23}{40}+\frac{29\beta}{30},\quad
\frac{19}{40}+\frac{67\beta}{60},\quad
\frac14+\frac{17\beta}{12}.
\]

At `beta=9/16` they are

\[
\frac{71}{64},\quad
\frac{141}{128},\quad
\frac{179}{160},\quad
\frac{353}{320},\quad
\boxed{\frac{67}{64}}.
\]

So every term is already supercritical at the old wall. At `beta=7/12` even the best term is `155/144`.

The alternative assignment with a `P^(2/3)` fixed denominator factor is worse. Hence Wright does not open a strip.

---

## 5. Blomer–Pascadi 2026 after legal completion

Blomer–Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311, proves all-modulus complete-Kloosterman bilinear bounds. At balanced square-root length it saves `c^{-1/32}`, and its general theorem treats unequal ordinary interval lengths.

Complete one smooth balanced factor `k~X` modulo a fixed `q`. Schematically,

\[
\sum_{k\asymp X}c(k)e_q(A\overline k)
=
\frac1q\sum_h \widehat c(h/q)S(h,A;q),
\]

with effective dual length

\[
Z=\frac qX.
\]

For G465,

\[
A=K\overline{d\ell}\pmod q.
\]

This exposes a first literal mismatch: after collapsing `n=d\ell\asymp X^2`, the Kloosterman argument is supported on

\[
K\overline n\pmod q,
\]

which is a modular inverse image of the short product interval, not an ordinary integer interval of the kind in the Blomer–Pascadi theorem.

This is not merely a technicality. Even if one **grants the interval interface for free**, the exponent still fails.

Put

\[
X=q^\theta,\qquad \theta=\frac{2\beta}{3},
\]

and optimistically apply the general theorem with

\[
M=X^2=q^{2\theta},\qquad
N=Z=q^{1-\theta}.
\]

After the completion prefactor and L2 normalization, the ratio to the original `X^3` trivial Type-III size is

\[
q^{1/2-3\theta/2}H(X^2,q/X,q).
\]

The binding term in the source's exact function `H` yields

\[
\boxed{
q^{5/18-2\theta/3+o(1)}
=q^{(5-8\beta)/18+o(1)}.
}
\]

This is a **loss**, not a saving, throughout the entire target range. In particular:

\[
\beta=\frac9{16}\quad\Rightarrow\quad q^{1/36},
\]

\[
\beta=\frac7{12}\quad\Rightarrow\quad q^{1/54}.
\]

Thus the newest all-modulus complete-Kloosterman bilinear technology does not solve the balanced Type-III cell even under an unrealistically favorable interval replacement.

---

## 6. Weakest clean new Type-III theorem target

No current audited theorem gives a nonempty interval beyond `9/16`.

A clean sufficient new theorem is the following weighted, q-averaged three-factor estimate on the actual modulus family:

\[
\boxed{
\sum_{\substack{q\asymp Q\\q\ \mathrm{squarefree\ composite}}}
|T_q(K)|
\ll
N^{o(1)}Q^{5/4}P^{2/3}P^{-\eta},
\qquad \eta>0,
}
\]

uniformly for primitive fixed `K` and the required divisor/log-bounded balanced coefficients.

The resulting condition is

\[
\frac58+\beta\left(\frac23-\eta\right)<1,
\]

i.e.

\[
\boxed{\beta<\frac9{16-24\eta}.}
\]

Consequences:

- **any** fixed `eta>0` opens a genuine strip immediately above `9/16`;
- `eta=1/100` reaches `beta<225/394`;
- `eta=1/84` reaches `beta<63/110`;
- `eta>1/42` reaches the full target `beta<7/12`.

This is much weaker than demanding a fresh pointwise `q^{-delta}` trilinear theorem, which would require `delta>1/8` at the wall and `delta>1/6` at the top.

A genuinely signed `q`-average or a joint `q x h` Type-III theorem could be weaker still, but no audited source supplies one; that is a separate Route198-style target.

---

## 7. Source / validation record

Primary/source files are preserved under `outputs/G465/sources/`. Representative SHA-256 values:

- Bourgain–Garaev prime-field source:
  `47e6937d6b75d7ed5a0652929af65a87d37d9f667b67939a097c58cc95d76b82`.
- Bourgain–Garaev residue-ring source:
  `f357df07ff019761adbbe971a72851c8c6059eccf3f8b2967fb0bfa0273e0eac`.
- Wright current source theorem file:
  `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`.
- Blomer–Pascadi arXiv:2607.24311 `main.tex`:
  `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

`checker.py` passes exact rational checks for all Wright exponents, the Blomer–Pascadi optimistic-completion losses, and the theorem-target thresholds.

## Final classification

| Item | G465 verdict |
|---|---|
| balanced Type-III cell beyond 9/16 | **still open** |
| BG prime-field three-inverse theorem | right phase, wrong modulus + nonquantitative |
| BG arbitrary-modulus projection condition | **not fatal** |
| BG arbitrary-modulus factor-count/quantitative interface | **fatal with current theorem** |
| dense divisibility | not available on full q-family; scale still wrong |
| Bettin–Chandee | no new strip |
| Wright fixed-R mapping | legal, but fails already at 9/16 |
| Blomer–Pascadi 2026 completion route | legal completion; literal support mismatch; optimistic exponent still fails |
| fixed-power substrip beyond 9/16 | **not certified** |
| weakest clean new theorem | q-averaged weighted three-factor `P^{-eta}` gain over Irving shadow |
| Goldbach | **OPEN** |

No Lean/lake was run. No push was performed.
