# PARENT_2026-09-07 — same-residual 低高度有理斜率层

数学状态：**PROVED（低斜率层固定幂删除）；OPEN（高斜率与 cross-residual covariance）**

## 1. 子族

在 U1 distinct-giant 二次型中固定同一 residual (r_1=r_2=r)，并抽出所有 primitive low-height slopes
\[
h_1=a t,qquad h_2=b t,qquad (a,b)=1,qquad 0<\max(|a|,|b|)\le K,
\]
其中 (K=(\log N)^B)，并要求 (h_1,h_2) 落在实际 material support。为避免重复，固定 ((a,b)) 的整体符号规范；允许 (tin\mathbb Z\setminus\{0\})。这包含 (h_2=\pm h_1) 两条 signed diagonal。

## 2. (h)-配对总质量

对固定 primitive slope ((a,b))，由 Poisson 包络
\[
|a_{q,h}|\le M_N w(|h|/H),qquad w(u)=(1+u)^{-s}, s>2,
\]
有
\[
\sum_{t\ne0}w(|at|/H)w(|bt|/H)
\ll \frac{H}{\max(|a|,|b|)}.
\tag{1}
\]
按 (m=\max(|a|,|b|)) 计数，primitive signed pairs 数量为 (O(m))。因此
\[
\sum_{\substack{(a,b)=1\\0<\max(|a|,|b|)\le K}}
\sum_{t\ne0}w(|at|/H)w(|bt|/H)
\ll H\sum_{m\le K}1
\ll HK.
\tag{2}
\]
这一步保留了真实 joint coefficient (a_{q,h})，只使用其已声明的 pointwise Poisson envelope。

## 3. 二次型绝对估计

固定 (r,pi_1,pi_2) 后，(2) 给出该 low-slope 层的 coefficient mass
\[
\sum_{(a,b),t}|a_{r\pi_1,at}a_{r\pi_2,bt}|
\ll H K N^{o(1)}.
\tag{3}
\]
对 (n)-和只用
\[
\left|\sum_{n\asymp P}\Lambda(n)e_{[q_1,q_2]}(A\bar n)\right|
\ll P N^{o(1)}.
\tag{4}
\]
残余 (r) 的数量是 (O(R))，每个 residual 的 giant-prime 对数量是 (O(G^2))。故
\[
\boxed{
|\mathcal C_{\rm low\ slope}|
\ll PRG^2HK N^{o(1)}
=\frac{PN}{H}K N^{o(1)}.
}
\tag{5}
\]

## 4. 外层恢复

U1 中心化后的恢复公式给出
\[
|T_{\rm low\ slope}|
\ll
\left(\frac P{H^2}|\mathcal C_{\rm low\ slope}|\right)^{1/2}N^{o(1)}
\ll
NH^{-1/2}K^{1/2}N^{o(1)}.
\tag{6}
\]
因为 (K=(\log N)^B=N^{o(1)})，这仍是
\[
\boxed{T_{\rm low\ slope}\ll NH^{-1/2+o(1)}.}
\]
所以所有 same-residual、低高度有理斜率同时可删除；不需要逐条 slope 使用任何 reciprocal cancellation。

## 5. 为什么该层不重复 zero-phase

对 (q_i=r\pi_i)，同 residual 下
\[
\Delta=h_1\pi_2-h_2\pi_1=t(a\pi_2-b\pi_1).
\]
若 (a\pi_2=b\pi_1)，由于 ((a,b)=1) 且 (pi_1,pi_2) 为不同素数，则 (pi_1\mid a)、(pi_2\mid b)，不可能在 (K=(\log N)^B\) 下发生。因此这些 low slopes 全部位于 nonzero-phase distinct-giant packet；它们不是 A035 的 zero-phase 项，也不是 shared-giant 项。

## 6. 剩余范围

本结果只处理 (r_1=r_2) 且 (|a|,|b|le(\log N)^B) 的有理斜率层。仍未控制：

- same residual 但斜率高度 (>(\log N)^B)；
- (r_1\ne r_2) 的 cross-residual 层；
- 需要利用 (q,r,h) 符号的主 signed covariance。

二元哥德巴赫猜想仍为 OPEN。
