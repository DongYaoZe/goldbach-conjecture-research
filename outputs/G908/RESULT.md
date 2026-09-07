# G908 RESULT — generalized-von-Mangoldt weighted wildcard toward the restricted-Goldbach parity wall

Date: 2026-09-01  
Target regime: one adversarial sufficiently large fixed even integer `N` throughout.  
Status: **proved exact positive semiprime projector + quantified successor theorem target + current-theorem nonattachment. No unconditional improvement of the maintained restricted-Goldbach frontier. Goldbach remains OPEN.**

## 1. Executive verdict

G908 deliberately left the current bad-semiprime coefficient decomposition and searched for a different observable starting from the positive Runbo-Li `D_{1,2}` certificate.

The useful new coordinate is the second generalized von Mangoldt function

\[
\Lambda_2(n):=\sum_{d\mid n}\mu(d)\log^2(n/d).
\]

It satisfies the exact identity

\[
\boxed{\Lambda_2(n)-\Lambda(n)\log n=(\Lambda*\Lambda)(n).}
\tag{1.1}
\]

On the physical `P_2` state space this is a **positive branch-sensitive projector**:

- if `m` is prime, `(Lambda*Lambda)(m)=0`;
- if `m=rq` with distinct primes `r<q`,
  \[
  (\Lambda*\Lambda)(m)=2\log r\log q;
  \]
- if `m=r^2`,
  \[
  (\Lambda*\Lambda)(m)=\log^2r.
  \]

Thus, unlike the residual Möbius/Liouville selectors of G762/G767/G902, this observable introduces **no negative arithmetic sign at all**. It kills the prime-complement branch and positively weights the semiprime branch before any analytic inequality is applied.

This does **not** by itself solve the parity problem. Its value is that it converts the desired restricted-Goldbach improvement into a concrete fixed-target weighted prime-product upper theorem with an explicit constant threshold.

For `0<sigma<1/2`, define the semiprime shape

\[
\rho(r,q):=\frac{\log r}{\log(rq)},\qquad r<q,
\]

and put

\[
a(\sigma):=\frac1{1-\sigma},
\qquad a(\sigma)-1=\frac{\sigma}{1-\sigma}.
\tag{1.2}
\]

Then

\[
\rho(r,q)>\sigma
\iff r>q^{a(\sigma)-1}.
\tag{1.3}
\]

Let `L=log N`, fix any `A>3`, and define the central weighted bad-semiprime sum

\[
\boxed{
\mathcal T_\sigma(N)
:=2\!\sum_{\substack{N=p+rq\\p,r,q\ {m prime},\ r<q\\
\rho(r,q)\ge\sigma\\
p\ge N/L^A,\ rq\ge N/L^A}}
\log p\,\log r\,\log q.
}
\tag{1.4}
\]

The exact reduction proved below is:

> **Theorem G908-A — weighted projector criterion.**  
> Suppose that for some fixed `sigma in (0,1/2)` and some fixed `kappa` one has, for every sufficiently large fixed even `N`,
> \[
> \mathcal T_\sigma(N)
> \le (\kappa+o(1))C(N)N\log N,
> \tag{1.5}
> \]
> with
> \[
> \boxed{\kappa<3.9456\,\sigma(1-\sigma).}
> \tag{1.6}
> \]
> Then for every sufficiently large even `N` there is a representation
> \[
> N=p+rq,
> \]
> with `p,q` prime and `r=1` or prime, such that
> \[
> r\le q^{a(\sigma)-1},
> \qquad a(\sigma)=\frac1{1-\sigma}.
> \tag{1.7}
> \]
> In other words, Proposition `(1+a(sigma))` follows.

The constant `3.9456` is exactly `2*1.9728`, where `1.9728` is Runbo Li's published fixed-`N` lower constant for `D_{1,2}`.

This is the sharpest rigorous output of G908. No current theorem audited here supplies (1.5) with (1.6) in the new range.

A Hardy--Littlewood density calibration, **heuristic only**, predicts

\[
\kappa_{\rm HL}(\sigma)=4\left(\frac12-\sigma\right)=2-4\sigma.
\tag{1.8}
\]

Equating (1.8) with the exact required constant in (1.6) gives

\[
\boxed{
\sigma_{\rm HL}=0.294895665936749\ldots,
\qquad
a_{\rm HL}=1.418229830239982\ldots .
}
\tag{1.9}
\]

This number is **not a theorem threshold**. It is only a scale diagnostic showing that a genuinely sharp fixed-target weighted prime-product theorem could, in principle, penetrate far below the maintained `a≈1.7510558` repaired-sieve frontier.

By contrast, transferring the leading classical Bombieri--Vinogradov fixed-`r` upper-sieve kernel to the same logarithmic weight gives the diagnostic coefficient

\[
\kappa_{\rm BV,w}(\sigma)
=16\log(2(1-\sigma)),
\tag{1.10}
\]

whose crossing with (1.6) is

\[
\boxed{
\sigma_{\rm BV,w}=0.468336451249030\ldots,
\qquad
a_{\rm BV,w}=1.880888773265133\ldots .
}
\tag{1.11}
\]

This is slightly **worse** than the already frozen raw classical-BV restricted threshold `a_BV≈1.880577423557`. Therefore merely inserting the new weight into the old positive upper-sieve architecture gives no free gain.

The missing theorem is genuinely new: a fixed-`N`, shape-localized, logarithmically weighted prime-product estimate for `p+rq=N`, not another scalar optimization of the existing repaired bad-semiprime coefficient.

---

## 2. Frozen inputs and evidence boundary

G908 used the following project results only after re-hashing their read-only finals:

- G856, SHA-256 `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`: repaired bad-semiprime theorem and maintained candidate threshold `1.7510558011<a_*<1.7510558012`;
- G902, SHA-256 `ba8852ca0285e9e0ee40897bbc1b33ba16919f9b10b084052381f951b9a1d5f5`: repaired-source signed perturbation cone and exact blind core `rho<=21/50`;
- G762, SHA-256 `f3add781918f91585b729176bdf9ba8e2ffb16bd021fea0adf3919b3ef7f446c`: exact physical Möbius branch split;
- G767, SHA-256 `96b38a0b38b23e55d5b91465697f3bb432f8908effa6799b3b071cfecff6d8e3`: exact residual parity/divisor selectors and direct selector level wall.

The only external theorem used **positively** in G908 is Runbo Li's published lower bound

\[
D_{1,2}(N)\ge1.9728\,C(N)\frac{N}{(\log N)^2}
\tag{2.1}
\]

for all sufficiently large even `N`.

Primary source read directly:

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, **Mathematical Reports 28(78) (2026), no. 1--2, 39--61**, DOI `10.59277/mrar.2026.28.78.1.2.39`, Theorem 1.1. Local primary-text SHA-256:

`0fade8073277a75622d8cbd0de86fe027e3c2c20d0b464b194c2eace2738776c`.

A current-status check on 2026-09-01 found the article on the official Romanian Academy issue page and on the author's current publication list; targeted searches found no correction, erratum, or withdrawal notice affecting Theorem 1.1.

No target averaging is used in any positive step of G908.

---

## 3. Exact generalized-von-Mangoldt identity

For `Re(s)>1`,

\[
\sum_{n\ge1}\frac{\Lambda_2(n)}{n^s}
=\frac{\zeta''(s)}{\zeta(s)}.
\tag{3.1}
\]

Also

\[
\sum_{n\ge1}\frac{\Lambda(n)\log n}{n^s}
=\frac{\zeta''(s)}{\zeta(s)}
-\left(\frac{\zeta'(s)}{\zeta(s)}\right)^2,
\tag{3.2}
\]

while

\[
\sum_{n\ge1}\frac{(\Lambda*\Lambda)(n)}{n^s}
=\left(\frac{\zeta'(s)}{\zeta(s)}\right)^2.
\tag{3.3}
\]

Adding (3.2) and (3.3) and comparing Dirichlet coefficients proves (1.1).

The branch values now follow immediately.

For a prime `q`, no factorization `q=uv` has both `Lambda(u)` and `Lambda(v)` nonzero, hence

\[
(\Lambda*\Lambda)(q)=0.
\tag{3.4}
\]

For distinct primes `r,q`, the only contributing ordered divisors are `r` and `q`, hence

\[
(\Lambda*\Lambda)(rq)
=\Lambda(r)\Lambda(q)+\Lambda(q)\Lambda(r)
=2\log r\log q.
\tag{3.5}
\]

For a square prime semiprime `r^2`, only the divisor `r` contributes, so

\[
(\Lambda*\Lambda)(r^2)=\log^2r.
\tag{3.6}
\]

Equations (3.4)--(3.6) are exact. They are not heuristic density statements.

### Important scope guardrail

`Lambda*Lambda` is not globally an exact indicator of `Omega(n)=2`; it also has support on products of prime powers outside the physical `P_2` state space. G908 never replaces a global convolution by a semiprime indicator. It uses (3.4)--(3.6) only on the already certified `D_{1,2}` physical states, or explicitly writes the prime triple sum (1.4).

---

## 4. One-count and endpoint cleanup

Write

\[
X_N:=C(N)\frac{N}{L^2},\qquad L=\log N.
\tag{4.1}
\]

After removing the possible complement `1`, every `D_{1,2}` state is either

1. a prime complement; or
2. a semiprime complement `rq` with the canonical ordering `r<=q`.

Thus one-count is preserved exactly.

### 4.1 Small `p` or small complement

Fix `A>3`. States with

\[
p<N/L^A
\]

are at most `N/L^A`; states with

\[
N-p<N/L^A
\]

are also at most `N/L^A`, since one variable determines the other.

The singular factor `C(N)` is uniformly bounded below by the positive twin-prime Euler product, because its additional factors at odd primes dividing `N` are `>1`. Hence

\[
N/L^A=o(X_N).
\tag{4.2}
\]

Therefore deleting both endpoint families costs `o(X_N)` representations.

On the remaining central family,

\[
\log p=(1+o(1))L,
\qquad
\log(rq)=(1+o(1))L
\tag{4.3}
\]

uniformly.

### 4.2 Square semiprimes

The number of states with complement `r^2` is at most

\[
\pi(\sqrt N)\ll N^{1/2},
\]

hence

\[
\#\{N-p=r^2\}=o(X_N).
\tag{4.4}
\]

So the factor-of-two difference between (3.5) and (3.6) is safely isolated rather than hidden in the main coefficient.

---

## 5. Proof of the weighted projector criterion

Let `B_sigma(N)` be the physical canonical semiprime count with

\[
\rho(r,q)\ge\sigma.
\]

After the endpoint and square deletions of Section 4, every remaining state has `r<q` and contributes to (1.4).

Because `rho in [sigma,1/2]`, the function `rho(1-rho)` is increasing up to `1/2`, so

\[
\log r\log q
=\rho(1-\rho)\log^2(rq)
\ge\sigma(1-\sigma)\log^2(rq).
\tag{5.1}
\]

Using (4.3), every such state has weight

\[
2\log p\log r\log q
\ge
\bigl(2\sigma(1-\sigma)-o(1)\bigr)L^3.
\tag{5.2}
\]

Therefore

\[
B_\sigma(N)
\le
\frac{\mathcal T_\sigma(N)}{(2\sigma(1-\sigma)-o(1))L^3}
+o(X_N).
\tag{5.3}
\]

Assuming (1.5),

\[
B_\sigma(N)
\le
\left(
\frac{\kappa}{2\sigma(1-\sigma)}+o(1)
\right)X_N.
\tag{5.4}
\]

If (1.6) holds, choose a fixed `delta>0` such that

\[
\frac{\kappa}{2\sigma(1-\sigma)}
\le1.9728-\delta.
\tag{5.5}
\]

Then for all sufficiently large `N`,

\[
B_\sigma(N)<1.9728X_N\le D_{1,2}(N).
\tag{5.6}
\]

Hence at least one `D_{1,2}` representation is not in `B_sigma`. It is either a prime complement, or a canonical semiprime with

\[
\rho(r,q)<\sigma.
\]

By (1.2)--(1.3), the latter implies

\[
r\le q^{a(\sigma)-1}
\]

(up to the irrelevant strict/equality endpoint convention). This proves Theorem G908-A.

### Interpretation

The difficult analytic object has been compressed to the positive weighted triple incidence

\[
\sum_{N=p+rq}\log p\log r\log q
\]

localized by the **relative factor shape** `rho`, not by an absolute cutoff `r>N^sigma`. This distinction matters when `N-p` is not literally equal to `N`; the endpoint cleanup makes the scale conversion legal without replacing the physical condition by a false hard cutoff.

---

## 6. Hardy--Littlewood calibration — heuristic only

This section is not used in the proof of Theorem G908-A.

The familiar Hardy--Littlewood model for the raw canonical semiprime branch gives differential normalized density

\[
2\,\frac{d\rho}{\rho(1-\rho)}
\tag{6.1}
\]

on the `X_N=C(N)N/L^2` scale.

A distinct semiprime state at shape `rho` receives weight

\[
2\log p\log r\log q
=(2\rho(1-\rho)+o(1))L^3.
\tag{6.2}
\]

Multiplying (6.1) by (6.2) cancels the shape denominator and predicts the constant density

\[
4\,C(N)N L\,d\rho.
\tag{6.3}
\]

Therefore

\[
\mathcal T_\sigma(N)
\sim
4\left(\frac12-\sigma\right)C(N)N L,
\tag{6.4}
\]

which is (1.8).

Solving

\[
4(1/2-\sigma)=3.9456\sigma(1-\sigma)
\tag{6.5}
\]

inside `(0,1/2)` gives the diagnostic values (1.9).

The checker independently reproduces these decimals by bisection.

Again: (6.4) is **not proved** in G908 and is not imported from any source as a theorem.

---

## 7. Why the old positive upper-sieve architecture does not unlock the weight

Frozen G845/G805 gives the classical fixed-`r`, BV-level raw leading kernel

\[
8\,\frac{d\rho}{\rho(1-\rho)^2}
\tag{7.1}
\]

for the bad semiprime count.

At leading scale, weighting a central state by (6.2) transforms (7.1) into

\[
16\,\frac{d\rho}{1-\rho}
\tag{7.2}
\]

on the `C(N)NL` scale. Thus the corresponding diagnostic accumulated coefficient is

\[
\kappa_{\rm BV,w}(\sigma)
=16\int_\sigma^{1/2}\frac{d\rho}{1-\rho}
=16\log(2(1-\sigma)).
\tag{7.3}
\]

Its equality with the required constant is

\[
16\log(2(1-\sigma))
=3.9456\sigma(1-\sigma),
\tag{7.4}
\]

whose unique root is (1.11).

This calculation is a **leading-kernel architecture diagnostic**, not promoted as a new standalone theorem. Its purpose is to reject a false optimism:

> replacing the raw semiprime indicator by `(Lambda*Lambda)` while otherwise keeping the same classical positive upper sieve does not create a new parity gain.

The new route needs an estimate closer to the prime-weighted density (6.3), or at least a coefficient below (1.6), rather than the old sieve-loss kernel (7.1).

---

## 8. Current theorem-interface audit

### 8.1 Fouvry--Shparlinski 2011 is not the required fixed equation

Primary text inspected directly:

É. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150 (2011), 285--314. Local text SHA-256:

`ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

Its Theorem 3.3 is an average bound for prime exponential sums `S_q(a;x)` over moduli. Its main application treats the ternary quadratic congruence

\[
p_1p_2+p_2p_3+p_1p_3\equiv0\pmod q.
\]

This does not provide a fixed-target asymptotic or sufficiently sharp upper bound for

\[
p+rq=N
\]

with the relative-factor cutoff in (1.4). No positive attachment is claimed.

### 8.2 Banks--Shparlinski 2025 does not supply the binary fixed-target theorem

Primary TeX inspected directly:

William D. Banks and Igor E. Shparlinski, *Multiple sums with the Möbius function*, arXiv:2506.08787. Local primary TeX SHA-256:

`4079a3adb195e9e610056813b6e893151bbab53ee55f3addff7da8c084433fdb`.

The paper proves strong ternary Möbius sums over equations of the shape

\[
f(n_1)+g(n_2)+\wp(n_3)=M,
\]

but explicitly states that binary analogues remain out of reach, similar to binary Goldbach. Its printed theorem is therefore not (1.5), and no Möbius theorem from that source is reused after positivity.

### 8.3 Relation to G902's blind core

G902 proved that arbitrary nonnegative combinations of the **current repaired bad-set rows** are coefficientwise blind on

\[
\rho\le21/50.
\]

The G908 observable is genuinely outside that source cone: `(Lambda*Lambda)(m)` is not a nonnegative combination of those repaired threshold rows. It sees every distinct semiprime shape, including the G902 blind core.

But seeing the core algebraically is not the same as estimating it analytically. The entire missing content is exactly (1.5)--(1.6).

---

## 9. Sign chronology and one-count audit

1. Runbo Li's input is a positive raw `D_{1,2}` lower count.
2. The new weight `(Lambda*Lambda)(N-p)` is introduced as a fresh positive arithmetic observable. No old Möbius, Heath--Brown, `kappa`, root-number, or lower-sieve sign is revived.
3. The negative operation needed in the final comparison is only the legal subtraction of a **proved future upper bound** for the nonnegative quantity `T_sigma`; G908 does not claim that upper bound already exists.
4. Every nonsquare semiprime is canonically oriented once by `r<q`.
5. Square semiprimes are counted once and removed by the explicit `O(sqrt N)` cleanup.
6. Small-`p` and small-complement states are removed before logarithms are normalized to `log N`.
7. No target average appears in a positive implication.

So the reduction is sign-legal and fixed-target.

---

## 10. Finite diagnostic

`outputs/G908/checker.py` is dependency-free and checks:

- identity (1.1) for every `2<=n<=5000`;
- exact prime, distinct-semiprime, and square-semiprime branch values;
- the shape/`a` conversion;
- the Hardy--Littlewood diagnostic crossing;
- the classical weighted-kernel diagnostic crossing.

Recorded output:

```text
identity_cases=4999 max_identity_error=4.619e-14
distinct_semiprime_cases=1346 square_cases=19
HL_sigma=0.294895665936749 HL_a=1.418229830239982
BV_sigma=0.468336451249030 BV_a=1.880888773265133
HL_kappa=0.820417336253005 requirement=0.820417336253004
BV_kappa=0.982444219091362 requirement=0.982444219091361
checks=PASS
```

These computations are diagnostic only; no infinite claim depends on finite checking.

---

## 11. Claim-status ledger

| Statement | Status |
|---|---|
| `Lambda_2-Lambda log = Lambda*Lambda` | **proved_lemma** |
| branch values on prime / distinct semiprime / prime square | **proved_lemma** |
| endpoint deletion `p<N/L^A` or `N-p<N/L^A` is `o(X_N)` | **proved_lemma** |
| prime-square complements are `o(X_N)` | **proved_lemma** |
| weighted projector criterion (1.5)--(1.7) | **proved_lemma / conditional on the explicitly stated new upper theorem** |
| exact required coefficient `kappa<3.9456 sigma(1-sigma)` | **proved_lemma** |
| Hardy--Littlewood coefficient `2-4sigma` | **heuristic calibration only** |
| diagnostic `a_HL≈1.41822983024` | **finite arithmetic applied to heuristic coefficient; NOT a theorem** |
| classical weighted-kernel crossing `a≈1.88088877327` | **architecture diagnostic from frozen classical kernel** |
| Fouvry--Shparlinski 2011 supplies (1.5) | **NO / theorem-interface mismatch** |
| Banks--Shparlinski 2025 supplies (1.5) | **NO / binary analogue explicitly out of reach** |
| unconditional improvement below maintained `a_*≈1.7510558` | **OPEN / not obtained by G908** |
| binary Goldbach | **OPEN** |

---

## 12. Parent-facing successor target

G908 recommends one sharply formulated successor rather than more coefficient optimization on the same repaired support:

> **Balanced weighted prime-product theorem target.**  
> For fixed `0<sigma<21/50`, prove uniformly for every sufficiently large fixed even `N`
> \[
> 2\!\sum_{\substack{N=p+rq\\p,r,q\ {m prime},\ r<q\\
> \log r/\log(rq)\ge\sigma\\p,rq\ge N/(\log N)^A}}
> \log p\log r\log q
> \le(\kappa_\sigma+o(1))C(N)N\log N
> \]
> with
> \[
> \boxed{\kappa_\sigma<3.9456\sigma(1-\sigma).}
> \]

Any such theorem immediately gives Proposition `(1+1/(1-sigma))` by Theorem G908-A. It directly penetrates the G902 blind core without requiring an exact signed Möbius selector.

The heuristic target `sigma≈0.2949` / `a≈1.41823` shows the potential scale, but it must not be promoted until the weighted fixed-target theorem itself is proved and independently audited.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
