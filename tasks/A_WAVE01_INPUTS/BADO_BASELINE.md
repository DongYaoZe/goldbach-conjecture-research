# 受限表示 bad-count 的原有接口（只读摘录）

# 原件：outputs/G895/RESULT.md

以下是准备任务时的原文摘录，保留原章节编号。原作者的“proved/PASS”是待本批审查的历史状态，不代表本批验收。

## 3. Physical count and one-count normalization

For `1<a<2`, define the once-counted bad semiprime population

\[
B_a(N)=\#\{(p,r,q):N=p+rq,\ p,r,q\in\mathbb P,\ r\le q,\ r>q^{a-1}\}.
\tag{895.7}
\]

Define the endpoint-cleaned Chen count

\[
D^*_{1,2}(N)=
\#\{p<N:p\in\mathbb P,\ 2\le N-p,\ \Omega(N-p)\le2\}.
\tag{895.8}
\]

There is at most one removed value `N-p=1`, so

\[
D^*_{1,2}(N)\ge D_{1,2}(N)-1.
\tag{895.9}
\]

Every element of `D^*_{1,2}` is one of:

1. `N-p=q` prime. Set `r=1`; then it is automatically good for every `a>1`.
2. `N-p=rq` with distinct primes, written uniquely with `r<q`.
3. `N-p=r^2`. The square is represented uniquely by `r=q`; no factor `1/2` or factor `2` appears.

For `1<a<2`, a square satisfies `r=r^1>r^{a-1}` for `r>1`, so it belongs to `B_a` exactly once. This is the correct subtraction behavior.

Hence

\[
\boxed{B_a(N)<D^*_{1,2}(N)\Longrightarrow \text{Proposition }(1+a).}
\tag{895.10}
\]

There is no ordered/unordered conversion and no hidden factor two.

---


## 5. Repaired global bad-count theorem

For fixed `a>50/29`,

\[
\tau(a)=\frac{a-1}{a}>\frac{21}{50},
\]

so the full bad-factor interval lies in the repaired transfer range. Combining Lemma G895.1 with the frozen transfer/cleanup modules gives

\[
\boxed{
B_a(N)\le\bigl(K(a)+o(1)\bigr)
C(N)\frac{N}{(\log N)^2},
}
\tag{895.15}
\]

for every fixed `a` in the root neighborhood, with `K` as in (895.2).

The change of variables `L=1-rho` gives (895.2) from the physical block integral

\[
\int_{\tau(a)}^{1/2}
\frac{4/(1-\rho)-\Delta(1-\rho)}{\rho(1-\rho)}\,d\rho.
\]

The uncorrected part is exactly

\[
K_0(a)=4\bigl(2-a-\log(a-1)\bigr).
\tag{895.16}
\]

No sign from a Heath--Brown/Mobius coefficient is reused here. The negative correction is physical: a positive lower bound for a Buchstab layer that is already globally subtracted improves the upper bound by `-Delta(L)`. All internal algebraic signs have already been erased only inside discrepancy-error norms.

---
