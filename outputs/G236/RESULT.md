# G236 RESULT — beta-sieve/Möbius-BV attack on the centered nonboundary correlation

Date: 2026-08-30  
Durable child: `goldbach-g236-260830`  
Logical session: `s_95bdc288023cf6766c445255`

## Verdict

**[proved_lemma] A genuinely nontrivial Route109 sector is controllable at arbitrary logarithmic strength.**  Let
\[
L=\log N,\qquad \ell=\log\log(3N),\qquad R=\exp(\ell^3),
\]
\[
\nu_R(n)=\mu(n)1_{s_R(n)\le R},
\qquad s_R(n)=\prod_{p\mid n,\ p\le R}p.
\]
On Route108's nonboundary class with exactly one distinct small prime,
\[
x=\ell_0^e u,\qquad \ell_0\le R,\quad P^-(u)>R,\quad u>1,
\]
one has exactly `Q_R(x)=-log ell_0`.  The whole signed fixed-`N` correlation from this class satisfies, for every fixed `A>0`,
\[
\boxed{
\sum_{\substack{x+y=N\\x=\ell_0^e u,\ \ell_0\le R\\P^-(u)>R,\ u>1}}
Q_R(x)\nu_R(y)
\ll_A \frac{N}{L^A}.
}
\tag{G236.1}
\]
No one-variable Davenport estimate is used in this proof.  The argument uses a deep beta-sieve approximation of the **unsigned** rough indicator only in an absolute-error step, then keeps the partner Möbius sign and applies the all-residue maximal Möbius Bombieri--Vinogradov theorem after an exact swapped-sum/gcd regrouping.

**[proved_lemma] The other nonzero nonboundary class reduces exactly to a missing reflected prime face.**  For the `R`-rough class,
\[
Q_R(x)=\Lambda(x)-\log x,
\]
and
\[
\boxed{
\sum_{\substack{x+y=N\\P^-(x)>R}}
(\Lambda(x)-\log x)\nu_R(y)
=(\Lambda\oplus\nu_R)(N)+O_A(NL^{-A})
}
\tag{G236.2}
\]
for every fixed `A`, where `(f\oplus g)(N)=\sum_{x+y=N}f(x)g(y)`.  Proper prime powers contribute only `O(N^{1/2}\log^2 N)` to the right-hand prime face, and prime powers with base `<=R` contribute `N^{o(1)}`.  Hence at the target `N/L` scale (G236.2) is equivalently the genuine-prime reflection
\[
\sum_{p<N}(\log p)\nu_R(N-p).
\tag{G236.3}
\]
No cited BV/sieve theorem controls this fixed-target prime--Möbius selector correlation.

Thus G236 gives both outcomes requested by the task:

1. the full one-small-prime nonboundary sector is **proved** `o(N/log N)` (indeed arbitrary-log small);
2. the `R`-rough sector has a precise obstruction: after the tractable logarithmic completion is removed, the exact missing `k=1` face is `(Lambda oplus nu_R)(N)`.

Goldbach remains **OPEN**.

---

## 1. Inputs used and what is new here

Route109 gives the exact factorization
\[
\nu_R=b_R*a_R,
\qquad b_R(s)=\mu(s)1_{s\le R},
\qquad a_R(u)=\mu(u)1_{P^-(u)>R}.
\tag{G236.4}
\]
Route082/G153 further gives `a_R=h_R*mu`, with
\[
h_R(h)=1_{P^+(h)\le R}.
\tag{G236.5}
\]
Hence exactly
\[
\boxed{
\nu_R(n)=\sum_{\substack{s h m=n\\s\le R\\P^+(h)\le R}}
\mu(s)\mu(m).
}
\tag{G236.6}
\]
There is no coprimality assumption in (G236.6); cancellations between multiple `(s,h,m)` representations are part of the identity.

The primary analytic input is Murty--Vatwani, Proposition 3 (Siebert--Wolke): for every fixed `C>0` there is `B=B(C)>0` such that
\[
\sum_{q\le X^{1/2}/(\log X)^B}
\max_{a\bmod q}\max_{Y\le X}
\left|\sum_{\substack{m\le Y\\m\equiv a\pmod q}}\mu(m)\right|
\ll_C \frac{X}{(\log X)^C}.
\tag{G236.7}
\]
The maximum is over **all** residue classes, so nonprimitive sectors below require no illegal reduction to `(a,q)=1`.

For the rough indicator
\[
\rho_R(n)=1_{P^-(n)>R},
\tag{G236.8}
\]
use a fixed-beta Rosser/Iwaniec beta sieve of level `D`.  The cached Grimmelt--Teräväinen source makes the required Fundamental-Lemma mechanism explicit: its normalized upper/lower beta sieves satisfy a pointwise error bounded by a divisor-square factor times a geometric tail `4^{-r}` beginning at `r\gg log D/log R`.  After undoing the normalization (and treating 2,3 exactly), one may take
\[
W_D(n)=\sum_{\substack{d\mid n\\d\le O(D)\\p\mid d\Rightarrow p\le R}}\lambda_d,
\qquad |\lambda_d|\le1,
\tag{G236.9}
\]
with
\[
|W_D(n)-\rho_R(n)|
\ll \tau(n)^2\exp\!\left(-c\frac{\log D}{\log R}\right).
\tag{G236.10}
\]
This is the key reason signed correlation is compatible with the sieve: we use (G236.10) as an **absolute approximation**, not as a lower-bound inequality against a signed partner.

---

## 2. Truncate only the smooth divisor in the partner

Choose
\[
H=N^{1/8}.
\tag{G236.11}
\]
Define
\[
a_{R,H}(v)=\sum_{\substack{h\mid v\\h\le H\\P^+(h)\le R}}\mu(v/h),
\qquad \nu_{R,H}=b_R*a_{R,H}.
\tag{G236.12}
\]
By triangle inequality before any fixed-`N` correlation,
\[
\sum_{v\le X}|a_R(v)-a_{R,H}(v)|
\le X\sum_{\substack{h>H\\P^+(h)\le R}}\frac1h.
\tag{G236.13}
\]
The same Rankin calculation audited in G153 gives
\[
\sum_{\substack{h>H\\P^+(h)\le R}}\frac1h
\ll \log(2R)
\exp\!\left(-c\frac{\log H}{\log(2R)}\right)
\ll \exp\!\left(-c'\frac{L}{\ell^3}\right).
\tag{G236.14}
\]
Therefore
\[
\boxed{
\sum_{n\le N}|\nu_R(n)-\nu_{R,H}(n)|
\ll N(\log R)^2\exp(-cL/\ell^3).
}
\tag{G236.15}
\]
This beats `N L^{-A}` even after any of the subpower counting factors appearing below.

Also, directly from (G236.12),
\[
|\nu_{R,H}(n)|\le \tau(n)^2.
\tag{G236.16}
\]

---

## 3. Parameter corridor

Let
\[
Q=N^{1/16}.
\tag{G236.17}
\]
After fixing the desired final saving exponent, choose the Murty--Vatwani exponent `B_*` with spare powers and take
\[
D=\frac{N^{3/8}}{R^{1/2}L^{B_*}}
\tag{G236.18}
\]
(up to an irrelevant fixed factor and integer rounding).

For all
\[
s\le R,\qquad h\le H,
\tag{G236.19}
\]
put `X_{s,h}=N/(sh)`.  Then
\[
X_{s,h}\ge \frac{N^{7/8}}R,
\qquad
\sqrt{X_{s,h}}\ge \frac{N^{7/16}}{R^{1/2}},
\tag{G236.20}
\]
while
\[
QD\le \frac{N^{7/16}}{R^{1/2}L^{B_*}}.
\tag{G236.21}
\]
Thus every actual progression modulus produced below lies inside the Möbius-BV range for the corresponding `X_{s,h}`.

At the same time
\[
\frac{\log D}{\log R}
=\left(\frac38+o(1)\right)\frac{L}{\ell^3}\to\infty,
\tag{G236.22}
\]
so the beta-sieve error (G236.10) is exponentially smaller than every fixed logarithmic power.  We are extremely far from the linear-sieve parity endpoint `s=2`.

---

## 4. One-small-prime class: exact reduction

Route108 gives the exact class
\[
x=q u,\qquad q=\ell_0^e,\quad \ell_0\le R,\quad P^-(u)>R,\quad u>1,
\tag{G236.23}
\]
with
\[
Q_R(x)=-\log\ell_0.
\tag{G236.24}
\]
Write its signed correlation as
\[
\mathcal C_1(N)
=-\sum_{\ell_0\le R}\log\ell_0
 \sum_{e\ge1}\sum_{u>1}\rho_R(u)\nu_R(N-\ell_0^e u).
\tag{G236.25}
\]

### Large prime-power part

For `q=ell_0^e>Q`, use only `|nu_R|<=1`:
\[
|\mathcal C_1(q>Q)|
\le N\sum_{\ell_0\le R}(\log\ell_0)
 \sum_{e:\ell_0^e>Q}\ell_0^{-e}.
\tag{G236.26}
\]
The inner geometric tail is `<<1/Q`, so even the crude `sum_{ell<=R}log ell << R log R` gives
\[
\mathcal C_1(q>Q)
\ll \frac{NR\log R}{Q}
=N^{15/16+o(1)}
=O_A(NL^{-A}).
\tag{G236.27}
\]

### Small prime powers: beta-sieve replacement

For `q<=Q`, first replace `nu_R` by `nu_{R,H}` using (G236.15).  The total prime-power weight `sum log ell_0` is only `N^{o(1)}`, so the resulting error is arbitrary-log small.

Then replace `rho_R(u)` by `W_D(u)`.  From (G236.10), (G236.16), Cauchy, and the standard fixed-moment divisor estimate `sum_{n<=X}tau(n)^4 << X(log X)^C`, the error for each `q` is exponentially small in `log D/log R`; summing all `q<=Q` still gives
\[
O_A(NL^{-A}).
\tag{G236.28}
\]
The omitted `u=1` term has total size `N^{o(1)}` and is harmless.  This explicitly handles the prime-power endpoint: Route108's coefficient is zero at `u=1`, and no prime-power term is silently inserted.

The remaining exact weighted sum is
\[
-\sum_{\substack{q=\ell_0^e\le Q\\\ell_0\le R}}\log\ell_0
\sum_{s\le R}\mu(s)
\sum_{\substack{h\le H\\P^+(h)\le R}}
\sum_{d\le O(D)}\lambda_d
\sum_{qd k+shm=N}\mu(m).
\tag{G236.29}
\]

---

## 5. Group by the *actual* Möbius progression modulus

Fix `s,h,q,d` and set
\[
t=sh,\qquad g=(qd,t).
\tag{G236.30}
\]
If `g` does not divide `N`, there are no solutions.  Otherwise divide by `g`:
\[
A k+B m=C,
\qquad A=\frac{qd}{g},\quad B=\frac{t}{g},\quad C=\frac Ng,
\quad (A,B)=1.
\tag{G236.31}
\]
Thus `m` lies in one residue class modulo `A`, with an endpoint at most `X_{s,h}=N/(sh)`.  The residue may be nonprimitive.  This is legal because (G236.7) maximizes over **all** residues.

The important point is to group `(q,d)` before applying BV.  For fixed `A,t`, define the grouped coefficient
\[
c_A(t)=
\sum_{\substack{q,d:\ qd/(qd,t)=A}}
(\log\operatorname{base}(q))\lambda_d.
\tag{G236.32}
\]
It has a uniform divisor bound
\[
\boxed{|c_A(t)|\ll L\tau(t).}
\tag{G236.33}
\]
Indeed, put `g_0=(qd,t)`.  For fixed `A` and `g_0|t`, the integer `z=A g_0=qd` is fixed.  To decompose `z` as a prime power `q=p^e` times a squarefree `d`, for each possible base prime `p|z` there are at most two choices for `e` (depending on whether `p|d`).  Hence the total `log p` weight is at most `2 sum_{p|z}log p <=2log z<<L`; finally sum over the at most `tau(t)` divisors `g_0|t`.

Therefore Murty--Vatwani gives, with arbitrary spare logarithms,
\[
\sum_A |c_A(t)|
\max_{a\bmod A}\max_{Y\le X_{s,h}}
\left|\sum_{\substack{m\le Y\\m\equiv a\pmod A}}\mu(m)\right|
\ll
L\tau(t)\frac{N}{shL^{C}}.
\tag{G236.34}
\]

The remaining aggregation is only reciprocal.  Since `tau(sh)<=tau(s)tau(h)`,
\[
\sum_{s\le R}\frac{|\mu(s)|\tau(s)}s
\le\prod_{p\le R}(1+2/p)\ll(\log R)^2,
\tag{G236.35}
\]
while
\[
\sum_{P^+(h)\le R}\frac{\tau(h)}h
=\prod_{p\le R}(1-1/p)^{-2}
\ll(\log R)^2.
\tag{G236.36}
\]
Thus (G236.29) is
\[
\ll \frac{N(\log R)^4}{L^{C-1}},
\tag{G236.37}
\]
and choosing `C` with spare powers proves (G236.1).

This is the key constructive gain of G236: the apparent cardinalities `R`, the number of prime powers, and the number of smooth divisors never survive.  After the exact modulus grouping they cost only `L tau(sh)` locally and `(log R)^4` after reciprocal aggregation.

---

## 6. The `R`-rough class: the logarithmic completion is also tractable

Define
\[
\mathcal J_R(N)
:=\sum_{x+y=N}\rho_R(x)(\log x)\nu_R(y).
\tag{G236.38}
\]
The same `H,D` truncation/sieve replacement gives a weighted main term
\[
\sum_{s,h,d}\mu(s)\lambda_d
\sum_{dk+shm=N}\mu(m)\log(dk).
\tag{G236.39}
\]
For fixed `s,h,d`, divide by `g=(d,sh)`.  The Möbius variable again lies in one arbitrary residue class modulo
\[
A=d/g\le D\le X_{s,h}^{1/2}L^{-B_*}.
\tag{G236.40}
\]
The weight `log(dk)=log(N-shm)` has total variation `O(L)` over the physical interval.  Abel summation therefore costs only one extra factor `L` against the maximal theorem (G236.7).

For fixed `A,t=sh`, the number of sieve divisors `d` giving `d/(d,t)=A` is at most `tau(t)` (write `d=A g_0`, `g_0|t`).  The same reciprocal Euler products (G236.35)--(G236.36) apply.  Hence, for every fixed `A>0`,
\[
\boxed{\mathcal J_R(N)\ll_A NL^{-A}.}
\tag{G236.41}
\]

Now Route108's first class is
\[
\mathcal C_0(N)
=\sum_{x+y=N}\rho_R(x)(\Lambda(x)-\log x)\nu_R(y).
\tag{G236.42}
\]
By (G236.41),
\[
\mathcal C_0(N)
=\sum_{x+y=N}\rho_R(x)\Lambda(x)\nu_R(y)+O_A(NL^{-A}).
\tag{G236.43}
\]
Since `Lambda` is supported on prime powers, `rho_R Lambda` differs from `Lambda` only on prime powers whose base is `<=R`.  Their total von-Mangoldt mass is at most `O(RL)=N^{o(1)}`.  Therefore
\[
\boxed{\mathcal C_0(N)=(\Lambda\oplus\nu_R)(N)+O_A(NL^{-A}).}
\tag{G236.44}
\]
This is (G236.2).

If one wants a literal genuine-prime face, the contribution of proper prime powers is
\[
\ll N^{1/2}\log^2N=o(N/L),
\tag{G236.45}
\]
so at the target scale (G236.44) is equivalent to (G236.3).

---

## 7. Why current BV does not control the missing face

Expanding only the partner in (G236.44) gives, after the harmless `h<=H` truncation,
\[
(\Lambda\oplus\nu_{R,H})(N)
=
\sum_{s\le R}\mu(s)
\sum_{\substack{h\le H\\P^+(h)\le R}}
\sum_{p+shm=N}(\log p)\mu(m)
+\text{proper-prime-power terms}.
\tag{G236.46}
\]
For fixed `s,h`:

- summing `m` leaves the quotient `(N-shm)` required to be prime;
- summing the prime variable leaves a Möbius weight on the quotient `(N-p)/(sh)`;
- Murty--Vatwani controls unweighted Möbius progression sums, not Möbius with a reflected `Lambda` quotient;
- ordinary prime BV controls primes in a progression, not primes with a Möbius weight on that quotient.

Thus the exact completion that made the `log` term easy has exposed the same kind of missing face seen in G228: here it is the `k=1` von-Mangoldt face.

A sufficient reusable missing theorem would be a pointwise reflected prime--Möbius estimate such as
\[
\boxed{
\sum_m\mu(m)\Lambda(N-qm)
\ll_A \frac{N}{qL^A}
}
\tag{G236.47}
\]
uniformly (or in a divisor-weighted averaged form) for the subfamily
\[
q=sh\le RH=N^{1/8+o(1)}.
\tag{G236.48}
\]
Indeed
\[
\sum_{s\le R}\frac1s
\sum_{P^+(h)\le R}\frac1h
\ll(\log R)^2,
\tag{G236.49}
\]
so (G236.47) with spare logarithms would close (G236.44).  An even more minimal theorem is simply
\[
(\Lambda\oplus\nu_R)(N)=o(N/L).
\tag{G236.50}
\]
No checked source supplies (G236.47) or (G236.50).

---

## 8. What happened to the sieve parity problem?

The beta sieve itself does **not** fail on the G236 roughness cutoff.  Here
\[
\frac{\log D}{\log R}\asymp\frac{L}{\ell^3}\to\infty,
\tag{G236.51}
\]
so upper and lower beta sieves approximate `rho_R` with exponentially tiny absolute error.  This is entirely different from prime detection at the linear-sieve endpoint `s=2`.

Consequently the signed partner is not a problem: use the upper/lower sieve only to build an `L^1`/pointwise approximation, take absolute values **only in the approximation error**, and retain `mu` in the main term.  This is exactly why the one-small-prime sector closes.

The parity-sensitive difficulty reappears only when the first `R`-rough coefficient is completed from `Lambda-log` to the easy logarithmic packet: the missing face is a genuine reflected prime correlation.  In that precise sense G236 localizes the parity/dispersion obstruction rather than encountering it in the roughness approximation.

---

## 9. Source audit

Primary/cached source statements independently checked:

1. Murty--Vatwani, *A remark on a conjecture of Chowla*, Proposition 3: all-residue, maximal-in-endpoint Möbius Bombieri--Vinogradov through `X^{1/2}/log^B X`.
2. Matomäki--Zuniga-Alterman, *Weighted sieves with switching*, Definition 2.4 and Lemma 2.5: the linear-sieve level and upper/lower functions, with `f(s)=0` for `s<=2`.
3. Grimmelt--Teräväinen, *The exceptional set in Goldbach's problem with two Chen primes*, sieve definitions and its fundamental-lemma lemma: beta upper/lower sieves sandwich the normalized rough indicator and their pointwise defect is a geometric tail beginning at depth proportional to `log D/log P`; the same source records an additive fundamental-lemma error of shape `exp(-log D/(10 log P))`.

No theorem was inferred from one-variable Davenport in G153.  Route082/G153 is used only for the elementary smooth-divisor Rankin tail (G236.14), which was independently rechecked.

---

## 10. Final classification

- `nu_R=b_R*a_R`, `a_R=h_R*mu`: **PROVED previously / independently rechecked**.
- beta-sieve roughness approximation compatible with a signed partner at the present `R`: **PROVED via absolute approximation; parity endpoint does not intervene**.
- smooth-factor truncation `h>N^{1/8}`: **PROVED exponentially negligible**.
- actual AP modulus after swapping sums: **EXACTLY** `qd/(qd,sh)` (class II) or `d/(d,sh)` (log-completed class I).
- nonprimitive residue sectors: **HANDLED** by the all-residue Murty--Vatwani theorem.
- aggregation over `s,h,d,ell^e`: **PROVED polylogarithmic after modulus grouping**, not cardinality-sized.
- one-small-prime Route108 class: **PROVED** `O_A(NL^{-A})` for every fixed `A`.
- `R`-rough logarithmic packet `rho_R log oplus nu_R`: **PROVED** `O_A(NL^{-A})`.
- full `R`-rough `Q_R` class: **REDUCED** to `(Lambda oplus nu_R)(N)` up to arbitrary-log error.
- proper prime powers in that missing face: **PROVED negligible at `N/L` scale**.
- current Möbius-BV / ordinary prime-BV proves the missing reflected prime face: **NO**.
- minimal missing theorem: **fixed-N reflected prime--Möbius/selector cancellation**, e.g. (G236.47) or directly (G236.50).
- Goldbach conjecture: **OPEN**.

## Bottom line

G236 produces a real positive advance over Route109: **one of its two nonzero nonboundary `Q_R` classes is now completely removed, with arbitrary logarithmic saving, by a legal fixed-`N` beta-sieve/Möbius-BV argument.**  The signed selector does not force a catastrophic triangle loss; exact gcd grouping converts all auxiliary variables to reciprocal/polylogarithmic cost.

The sole surviving nonboundary class is the `R`-rough one.  Its `-log x` component is controlled by exactly the same machinery, leaving the `+Lambda(x)` face.  Thus the remaining obstacle is no longer “roughness plus a signed selector” in general: it is the specific reflected prime--selector correlation `(Lambda oplus nu_R)(N)`, equivalently a prime--Möbius affine correlation after expanding `nu_R`.  That is the minimal next theorem target.