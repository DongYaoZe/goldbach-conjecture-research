# G683 PROVISIONAL — strict-blind excess determinant-valuation deletion

Date: 2026-08-31
Status before comparison: **PROVED COMPONENT DELETION / WHOLE M1 OPEN / GOLDBACH OPEN**

On the hostile-certified Routes289/304/333 final M1 fibre,

\[
D=N_0\Delta,\qquad \Delta=j_2-j_1,\qquad g=(q_1,q_2),
\]

with squarefree `q_1,q_2`, `(N_0,q_1q_2)=1`, own/cross units and no shared physical semiprime prime. The maintained structural input gives

\[
(D,b_1b_2)=1,
\qquad
(D,\operatorname{rad}(q_1q_2))=g,
\qquad
g=(q_1,\Delta)=(q_2,\Delta),
\]

and `g=K^{o(1)}` on the live low-shared-gcd core.

## 1. Exact excess valuation and strict cofactor

For `p|g`, `(N_0,q_1q_2)=1` implies

\[
v_p(D)=v_p(\Delta)\ge1.
\]

Define

\[
\boxed{
E_g(\Delta)=\prod_{p\mid g}p^{v_p(\Delta)-1}.
}
\tag{P1}
\]

If `Delta=g m`, then

\[
E_g(\Delta)=\prod_{p\mid g}p^{v_p(m)}.
\tag{P2}
\]

The full common-prime primary part of the determinant is

\[
G_g(D):=gE_g(\Delta)=\prod_{p\mid g}p^{v_p(D)}.
\]

Define

\[
\boxed{D^\sharp=D/G_g(D).}
\tag{P3}
\]

Then all copies of every common modulus prime have been removed, and the maintained determinant/semiprime separation gives

\[
\boxed{(D^\sharp,q_1q_2b_1b_2)=1.}
\tag{P4}
\]

This is the correct strictly prime-separated determinant cofactor. Dividing only by the squarefree `g` is insufficient when `v_p(D)>=2`.

## 2. Uniform excess-tail lemma

For squarefree `g`, set

\[
h_g(m)=\prod_{p\mid g}p^{v_p(m)}.
\]

Fix `0<s<1`. The identity

\[
h_g(m)^s=\sum_{d\mid m}a_s(d)
\]

holds with multiplicative nonnegative `a_s`, supported on primes dividing `g`, and

\[
a_s(p^r)=p^{sr}-p^{s(r-1)}.
\]

Therefore

\[
\sum_{m\le M}h_g(m)^s
\le
M\prod_{p\mid g}\frac{1-p^{-1}}{1-p^{s-1}}.
\tag{P5}
\]

For fixed `s`, splitting prime divisors of `g` at `Z=log(2g)` gives

\[
\log\prod_{p\mid g}\frac{1-p^{-1}}{1-p^{s-1}}
=O_s((\log 2g)^s)=o(\log g).
\tag{P6}
\]

Hence uniformly in squarefree `g`,

\[
\boxed{
\#\{1\le |m|\le M:h_g(m)\ge Y\}
\ll_s M Y^{-s}\exp(O_s((\log 2g)^s)).
}
\tag{P7}
\]

On the live `g=K^{o(1)}` core, the exponential factor is `N^{o(1)}`. Thus for every fixed `eta>0`,

\[
E_g(\Delta)\ge K^\eta
\]

has density

\[
\boxed{\ll K^{-\eta s+o(1)}}
\tag{P8}
\]

uniformly over squarefree live `g`.

## 3. Exact `ARK^2` ledger

The maintained high-R affine mean square has trivial scale

\[
\mathcal M_R\ll ARK^2N^{o(1)}.
\]

For each fixed difference `Delta`, at most `K` ordered row pairs realize it. Applying (P7) on each squarefree-g partition and summing the `g=K^{o(1)}` positive partitions gives

\[
\boxed{
\mathcal M_{E\ge Y}
\ll ARK^2Y^{-s}N^{o(1)}.
}
\tag{P9}
\]

This uses only support counting after the positive square has been opened. It does **not** use exterior `mu(q_1)mu(q_2)`, centered-semiprime signs, root numbers or any sign already erased by a norm.

Taking `Y=K^eta`,

\[
\boxed{
\mathcal M_{E\ge K^\eta}
\ll ARK^{2-\eta s}N^{o(1)}.
}
\tag{P10}
\]

In particular `s=1/2` gives a fixed-power `K^{-eta/2}` deletion; for every fixed `epsilon>0`, taking `s=1-epsilon` gives

\[
\boxed{
\mathcal M_{E\ge K^\eta}
\ll ARK^{2-\eta(1-\epsilon)}N^{o(1)}.
}
\tag{P11}
\]

The physical post-Cauchy component gains `K^{-eta(1-epsilon)/2}`.

## 4. Scope

This deletes only the **large excess determinant-valuation layers**. The complementary shallow layer

\[
E_g(\Delta)<K^\eta
\]

still carries the signed determinant-relative centered semiprime covariance and is not solved here.

Claim classification:

- exact factorization (P1)--(P4): **proved_lemma**;
- uniform moment/tail (P5)--(P8): **proved_lemma**;
- `ARK^2` large-excess component deletion (P9)--(P11): **proved component deletion from maintained ledger**;
- whole M1: **OPEN**;
- binary Goldbach: **OPEN**.

No external analytic theorem is used positively. Finite diagnostics are not part of the proof.
