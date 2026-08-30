# Parent Route 110 — earned reciprocal small-radical truncation in the Route102 kernels

Date: 2026-08-30
Status: **proved partial analytic truncation after hostile G231 audit; short-quotient ordinary endpoint remains open.**

Let
\[
R=\exp((\log\log(3N))^3),\qquad
M_R(m)=\sum_{d\mid m,\ d\le R}\mu(d),
\]
and let
\[
s_R(m)=\prod_{p\mid m,\ p\le R}p,
\qquad
B_R(s)=\sum_{d\mid s,\ d\le R}\mu(d).
\]
Route105 gives the exact identity
\[
M_R(m)=B_R(s_R(m)).
\]
For the canonical factorization `m=s h u`, where `s=s_R(m)` is squarefree and `R`-smooth, `h` contains the repeated powers of primes already in `s`, and `u` is `R`-rough, G231 hostilely certifies the reciprocal tail
\[
T_h(S):=
\sum_{\substack{s>S\\s\ {m sf},\ P^+(s)\le R}}
\frac{|B_R(s)|}{s}
\prod_{p\mid s}(1-p^{-1})^{-1}
\ll S^{-\delta}(\log R)^6,
\qquad
\delta=\frac1{2\log(2R)}.
\tag{110.1}
\]
Thus for
\[
S=R^{C_A\ell},\qquad \ell=\log\log(3N),
\tag{110.2}
\]
we have
\[
T_h(S)\ll_A (\log N)^{-A}
\tag{110.3}
\]
after choosing `C_A` sufficiently large. Since `log R=ell^3`, this cutoff is
\[
\boxed{S=\exp(O_A(\ell^4))=N^{o(1)}}.
\tag{110.4}
\]
The point of Route110 is that (110.1) may be used **only after the actual fixed-`N` summation has produced the reciprocal factor**. It is not a free termwise estimate for every Route102/106 kernel.

---

## 1. Centered Route102 kernel: global large-radical tail is negligible

Route102 gives
\[
\mathcal E_R(N)
=-\sum_{m>1}M_R(m)
\sum_{\substack{mr+y=N\\y>R}}\Lambda(r)\mu(y).
\tag{110.5}
\]
For fixed `m`, trivially
\[
\left|\sum_{mr+y=N}\Lambda(r)\mu(y)\right|
\le \sum_{r\le N/m}\Lambda(r)
\ll \frac Nm\log N.
\tag{110.6}
\]
The reciprocal `1/m` is therefore genuine. Using `m=s h u`, the harmonic sum over `h` gives the Euler factor in (110.1), while the harmonic sum over `u` costs at most `1+\log N`. Hence
\[
\sum_{\substack{m\le N\\s_R(m)>S}}
\frac{|M_R(m)|}{m}
\ll (1+\log N)T_h(S),
\tag{110.7}
\]
and therefore
\[
\boxed{
|\mathcal E_R^{s_R>S}(N)|
\ll N(\log N)^2T_h(S)
\ll_A \frac{N}{(\log N)^A}.
}
\tag{110.8}
\]
Thus the centered theorem-facing kernel may be truncated globally to
\[
\boxed{s_R(m)\le \exp(O_A((\log\log N)^4))}
\tag{110.9}
\]
with arbitrary logarithmic loss.

This is a genuine analytic narrowing. It does not estimate the remaining subpower radical range.

---

## 2. Ordinary kernel: same truncation on long-quotient blocks

The ordinary Route102 kernel is
\[
\mathcal H_R^{(0)}(N)
=\sum_{m_1,m_2>1}M_R(m_1)M_R(m_2)
\sum_{m_1r+m_2s=N}\Lambda(r)\Lambda(s).
\tag{110.10}
\]
Fix `m_1` and put
\[
X=\left\lfloor\frac{N-1}{m_1}\right\rfloor.
\]
For the one-sided tail in `m_2`, G231 derives from the actual divisor equation
\[
\sum_{m_2\mid t}|M_R(m_2)|\Lambda(t/m_2)
\le (\log N)D_R(t),
\qquad
D_R(t)=\#\{d\le R:d\mid t\}.
\tag{110.11}
\]
When
\[
\boxed{X\ge R,}
\tag{110.12}
\]
the congruence count for `m_1r\equiv N\pmod d` supplies a real `X(m_1,d)/d` density with no dangerous endpoint term. After the canonical `s h u` decomposition and Rankin insertion, the one-sided radical tail is
\[
\boxed{
\ll N(\log N)^3(\log R)^{13}S^{-\delta}.
}
\tag{110.13}
\]
Thus the same cutoff (110.4), after enlarging `C_A`, gives arbitrary logarithmic decay on every block satisfying (110.12).

Equivalently, the large-small-radical part of the ordinary kernel is harmless whenever the relevant quotient length is at least `R`.

---

## 3. The short-quotient endpoint is a real gap

If `X<R`, the elementary congruence count becomes
\[
\#\{r\le X:m_1r\equiv N\pmod d\}
\ll \frac{X(m_1,d)}d+1.
\]
Summing the `+1` over `d\le R` costs `O(R)`. But
\[
R=\exp(\ell^3)
\]
is far larger than the exponential gain
\[
S^{-\delta}=\exp(-\Theta(C_A\ell))
\]
for a fixed `C_A`. Therefore the advertised `\exp(O_A(\ell^4))` radical truncation does not control the complete ordinary short-quotient endpoint.

This is not a contradiction with Route108's sign localization. Route108 says negative ordinary support requires a threshold-crossing side; Route110 says the **large radical part** of that side can be discarded on long-quotient blocks, but the short-quotient boundary still needs a separate argument.

A much coarser still-subpower cutoff could pay powers of `R`, but it would move the radical scale to roughly `\exp(O(\ell^6))` and does not by itself solve the reflected prime correlation.

---

## 4. Relation to Routes105, 106, 108 and G230

Do not identify the Route105 radical `s_R(m)` with the Route106 crossing divisor. They are variables in different exact representations:

- Route105 analyzes the Route102 convolution coefficient `M_R(m)`;
- Route106 analyzes cutoff-crossing incidences in the direct divisor-cube representation of `Q_R(y)`.

A macroscopic Route106 crossing `c=pm`, `m\le R<pm`, can have `s_R(c)=m\le R` and hence `M_R(c)=0`; this is perfectly consistent because the variables are not termwise the same.

G230 independently shows that exposing the macroscopic Route106 giant crossing prime produces a near-balanced prime×dense convolution against a prime×subpower outer modulus beyond `1/2`, a theorem interface not supplied by the currently cited Maynard/Yang/FR/Wright results. Route110 therefore narrows the Route105 side but does not remove G230's giant-boundary theorem gap.

---

## 5. Classification

- reciprocal small-radical tail (110.1): **PROVED / G231 hostilely audited**;
- global centered truncation (110.8)--(110.9): **PROVED**;
- ordinary long-quotient truncation (110.13): **PROVED**;
- ordinary short-quotient endpoint at the same `exp(O_A(ell^4))` cutoff: **OPEN**;
- reciprocal tail may be inserted into arbitrary fixed-N kernels without deriving a reciprocal factor: **FALSE**;
- Route105 radical and Route106 crossing variable are termwise identical: **FALSE**;
- Goldbach conjecture: **OPEN**.
