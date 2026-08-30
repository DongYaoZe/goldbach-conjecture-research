# Parent Route 105 — exact small-prime-radical boundary decomposition of M_R

Date: 2026-08-30
Status: **exact structural decomposition + reciprocal Rankin tail; fixed-N prime coupling still open.**

Let
\[
M_R(m)=\sum_{\substack{d\mid m\\d\le R}}\mu(d),
\qquad R=\exp((\log\log(3N))^3).
\tag{105.1}
\]
Define the squarefree `R`-small radical
\[
\boxed{
s_R(m):=\prod_{\substack{p\mid m\\p\le R}}p.
}
\tag{105.2}
\]
Then every nonzero-Mobius divisor `d<=R` of `m` uses only primes `<=R`, and conversely every divisor of `s_R(m)` is a squarefree divisor of `m`. Therefore
\[
\boxed{
M_R(m)=B_R(s_R(m)),
\qquad
B_R(s):=\sum_{\substack{d\mid s\\d\le R}}\mu(d).
}
\tag{105.3}
\]
This is exact for all `m` and shows that `M_R` depends only on the set of small prime divisors of `m`, not on their exponents or on any prime factor `>R`.

---

## 1. Exact support trichotomy

Because `s=s_R(m)` is squarefree and `R`-smooth:

### Rough case
If `s=1`, i.e. `P^-(m)>R`, the only allowed divisor is 1, so
\[
\boxed{M_R(m)=1.}
\tag{105.4}
\]

### Complete small-radical case
If
\[
1<s\le R,
\]
then **all** divisors of `s` are included in (105.3), hence
\[
\boxed{M_R(m)=\sum_{d\mid s}\mu(d)=0.}
\tag{105.5}
\]

### Threshold-crossing boundary case
The only non-rough way for `M_R(m)` to be nonzero is therefore
\[
\boxed{s_R(m)>R.}
\tag{105.6}
\]
Thus
\[
\boxed{
M_R(m)
=1_{P^-(m)>R}
+1_{s_R(m)>R}\,B_R(s_R(m)).
}
\tag{105.7}
\]
The two supports are disjoint.

This sharpens the informal word “boundary”: the signed part is exactly where the **product of distinct small prime divisors crosses the cutoff**, not merely where `m>R`.

---

## 2. Canonical factorization on the boundary

For every `m`, set `s=s_R(m)`. There is a unique factorization
\[
\boxed{m=s\,h\,u}
\tag{105.8}
\]
with

- `s` squarefree and `P^+(s)<=R`;
- every prime divisor of `h` divides `s` (so `h` contains only repeated powers of the small primes already present in `s`);
- `P^-(u)>R` (`u` is `R`-rough).

Explicitly,
\[
h=\prod_{p\mid s}p^{v_p(m)-1},
\qquad
u=\prod_{p>R}p^{v_p(m)}.
\tag{105.9}
\]
Then
\[
M_R(shu)=B_R(s).
\tag{105.10}
\]
Hence the signed Route102 coefficient is a sum over:

1. an `R`-smooth squarefree threshold-crossing radical `s>R`;
2. harmless repeated powers `h` supported on `s`;
3. a large `R`-rough cofactor `u`.

This is a canonical, non-overlapping parametrization.

---

## 3. Reciprocal mass of the radical boundary

Trivially
\[
|B_R(s)|\le \tau(s)=2^{\omega(s)}
\tag{105.11}
\]
for squarefree `s`. Therefore
\[
\sum_{\substack{s\ {
m squarefree}\\P^+(s)\le R}}
\frac{|B_R(s)|}{s}
\le
\prod_{p\le R}\left(1+\frac2p\right)
\ll (\log R)^C
\tag{105.12}
\]
for an absolute fixed `C`, by Mertens.

More importantly, let `S>1` and choose
\[
\delta=\frac1{2\log(2R)}.
\tag{105.13}
\]
Rankin gives
\[
\begin{aligned}
\sum_{\substack{s>S\\s\ {
m squarefree}\\P^+(s)\le R}}
\frac{|B_R(s)|}{s}
&\le S^{-\delta}
\prod_{p\le R}\left(1+2p^{-1+\delta}\right)\\
&\ll S^{-\delta}(\log R)^C,
\end{aligned}
\tag{105.14}
\]
because `delta log p<=1/2` for `p<=R`.

Put
\[
S=R^K.
\]
Then
\[
S^{-\delta}=\exp\!\left(-\frac{K\log R}{2\log(2R)}\right)
\le e^{-cK}.
\tag{105.15}
\]
Taking
\[
K=C_A\ell,
\qquad \ell=\log\log(3N),
\tag{105.16}
\]
with a sufficiently large constant `C_A`, gives
\[
\boxed{
\sum_{\substack{s>R^{C_A\ell}\\P^+(s)\le R}}
\frac{|B_R(s)|}{s}
\ll_A L^{-A}.
}
\tag{105.17}
\]
Thus in any argument that genuinely supplies a reciprocal `1/s` weight, the radical can be truncated at
\[
\boxed{s\le R^{C_A\ell}=\exp(O_A(\ell^4))=N^{o(1)}}
\tag{105.18}
\]
with arbitrary-log loss.

---

## 4. Repeated-small-prime factor h remains reciprocal-polylogarithmic

For fixed squarefree `s`,
\[
\sum_{\substack{h\ge1\\p\mid h\Rightarrow p\mid s}}\frac1h
=\prod_{p\mid s}(1-p^{-1})^{-1}.
\tag{105.19}
\]
Combining this with (105.11) gives the global majorant
\[
\sum_{\substack{s\ {
m sf}\\P^+(s)\le R}}
\frac{|B_R(s)|}{s}
\prod_{p\mid s}(1-p^{-1})^{-1}
\le
\prod_{p\le R}\left(1+\frac{2}{p-1}\right)
\ll (\log R)^{C'},
\tag{105.20}
\]
and the same Rankin insertion gives an arbitrary-log reciprocal tail beyond `s>R^{C_A ell}` after increasing `C_A`.

Therefore repeated powers of already-selected small primes do not by themselves destroy the reciprocal smooth-radical tail.

---

## 5. Consequence for Q_R

Route102 gives
\[
Q_R(n)=-\sum_{\substack{m\mid n\\m>1}}M_R(m)\Lambda(n/m).
\tag{105.21}
\]
Insert (105.7):
\[
\boxed{
Q_R(n)=Q_R^{\rm rough}(n)+Q_R^{\rm bdry}(n),
}
\tag{105.22}
\]
where
\[
Q_R^{\rm rough}(n)
:=-\sum_{\substack{m\mid n\\m>1\\P^-(m)>R}}\Lambda(n/m)
\le0
\tag{105.23}
\]
pointwise, and
\[
Q_R^{\rm bdry}(n)
:=-\sum_{\substack{m\mid n\\s_R(m)>R}}
B_R(s_R(m))\Lambda(n/m)
\tag{105.24}
\]
is the only source of sign changes.

For an `R`-rough integer `n`, (105.22) reduces to the particularly simple exact identity
\[
\boxed{Q_R(n)=\Lambda(n)-\log n\le0.}
\tag{105.25}
\]
Indeed `mu_{<=R}` then contains only the divisor 1.

Route104's positive family `n=4pq` lies exactly in the threshold-crossing component: for `p in (R/2,R]`, its small radical includes `2p>R`.

---

## 6. What the reciprocal truncation does NOT yet prove

The Route102 fixed-N prime kernels do not automatically carry a clean `1/s` factor. A reciprocal factor often appears after averaging lattice points or prime progression main terms, but it must be derived in the actual order of summation. Therefore (105.17) cannot be inserted into the high-high kernel by fiat.

Likewise, although `Q_R^rough<=0`, the full `Q_R=Q_R^rough+Q_R^bdry` has both signs by Route104. The rough-rough part of
\[
\sum_{x+y=N}Q_R(x)Q_R(y)
\]
is nonnegative, but mixed rough-boundary and boundary-boundary terms remain signed and may be critical.

So the next theorem-facing target is now more precise:

> control the fixed-N prime correlations after the canonical decomposition `m=s h u`, with `s` a threshold-crossing `R`-smooth radical of reciprocal-polylogarithmic mass and `u` an `R`-rough cofactor, while preserving the sign of `B_R(s)` before Cauchy.

This is exactly the target assigned to the constructive G228 child.

---

## 7. Classification

- `M_R(m)=B_R(s_R(m))`: **EXACT**;
- support trichotomy rough / zero / threshold-crossing: **EXACT**;
- canonical `m=s h u` factorization: **EXACT**;
- absolute reciprocal radical mass polylogarithmic: **PROVED elementary/Mertens**;
- radical reciprocal tail beyond `R^{C_A ell}` arbitrary-log: **PROVED by Rankin**;
- rough component `Q_R^rough<=0`: **EXACT**;
- full `Q_R` fixed sign: **FALSE by Route104**;
- reciprocal tail alone controls arbitrary fixed-N prime kernels: **FALSE as a method / a reciprocal weight must first be derived from the actual summation**;
- centered Route102 large-radical tail admits a genuine arbitrary-log truncation at `s_R(m)\le \exp(O_A((\log\log N)^4))`: **PROVED by G231**;
- ordinary Route102 admits the same truncation on long-quotient blocks `N/m_1\ge R`: **PROVED by G231**;
- ordinary short-quotient endpoint from this reciprocal lemma alone: **OPEN**;
- Goldbach conjecture: **OPEN**.

