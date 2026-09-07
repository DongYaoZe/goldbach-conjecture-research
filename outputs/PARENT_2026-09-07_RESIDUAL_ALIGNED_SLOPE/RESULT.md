# PARENT_2026-09-07 — residual-aligned slope 子族

数学状态：**PROVED（跨 residual 的一维斜率子族固定幂删除）；OPEN（一般 slope covariance）**

## 1. 精确子族

写两个 physical residual 为
\[
r_1=ga,qquad r_2=gb,qquad (a,b)=1,
\]
其中 \(r_i\asymp R\)。在 distinct-giant packet 中取
\[
 h_1=at,\qquad h_2=\sigma bt,\qquad \sigma\in\{+1,-1\},\quad t\ne0,
\]
并保留 \(\pi_1\ne\pi_2\)。记该子族为 \(\mathcal C_{\rm align}^{\pm}\)。它包含上一结果的 same-residual low-slope 层（\(a=b=1\)），也包括反号斜率，并包括跨 residual 的所有 primitive residual slopes。

## 2. 相位不是 zero-phase

因为
\[
[q_1,q_2]=gab\pi_1\pi_2,
\qquad
\frac{[q_1,q_2]}{q_1}=b\pi_2,
\qquad
\frac{[q_1,q_2]}{q_2}=a\pi_1,
\]
代入二次核的 numerator 得
\[
 A=Nab\,t(\pi_2-\sigma\pi_1).
\tag{1}
\]
由于 \(t\ne0\)、\(a,b\ge1\)、\(\pi_1\ne\pi_2\)、\(\sigma=\pm1\)，故 \(A\ne0\)。所以该子族不是 A035 zero-phase，也不是 shared-giant 项。

## 3. 真实 h 配对质量

沿用 U1 的 atom 包络
\[
|a_{q,h}|\le M_N w(|h|/H),qquad w(u)=(1+u)^{-s}, s>2.
\]
固定 primitive \((a,b)\)，令 \(m=\max(a,b)\)。则
\[
\sum_{t\ne0}w(a|t|/H)w(b|t|/H)
\ll H/m.
\tag{2}
\]
另一方面，满足 (ga,gb\asymp R) 的 (g) 数量至多 (O(R/m))。按 (m) 分层，primitive ordered pairs ((a,b)) 满足 (max(a,b)=m) 的数量为 (O(m))。因此
\[
\begin{aligned}
\sum_{\substack{g,a,b,t\\(a,b)=1\\ga,gb\asymp R}}
 w(a|t|/H)w(b|t|/H)
&\ll \sum_{m\ll R}
   O(m)\,O(R/m)\,O(H/m)\\
&\ll RH\log(2R).
\end{aligned}
\tag{3}
\]
这是固定 N 的实际 pair count 上界；physical one-count 只会减少它。

## 4. 二次型绝对估计与恢复

对每个 residual-aligned state 还要选择 (pi_1,pi_2asymp G)，所以 giant-prime pairs 至多 (O(G^2))。对 (n)-sum 只用
\[
\left|\sum_{n\asymp P}\Lambda(n)e_{[q_1,q_2]}(A\bar n)\right|
\ll PN^{o(1)}.
\tag{4}
\]
由 (3)-(4)
\[
\boxed{
|\mathcal C_{\rm align}^{\pm}|
\ll P,G^2,R H\log N\,N^{o(1)}
=\frac{PN}{H}\log N\,N^{o(1)}.
}
\tag{5}
\]
这里 (R=H^2)、(G=Q/R)、(Q^2=N) 已代入最后一步。

U1 的 exact outer recovery then gives
\[
\begin{aligned}
|T_{\rm align}^{\pm}|
&\ll \left(\frac P{H^2}|\mathcal C_{\rm align}^{\pm}|\right)^{1/2}N^{o(1)}\\
&\ll N H^{-1/2}(\log N)^{1/2}N^{o(1)}
=NH^{-1/2+o(1)}.
\end{aligned}
\tag{6}
\]
因此该跨-residual 一维斜率子族已经获得固定幂删除。

## 5. 与 effective conductor 的关系

U1 的 exact conductor reduction 仍适用；此处 (A\ne0)，且两 giant primes 都保留在 conductor 中：
\[
 C_{\rm eff}=\pi_1\pi_2\frac{[r_1,r_2]}{(A,[r_1,r_2])}
\ge \pi_1\pi_2>P
\]
在整个严格条带内（因为 (G^2/P=N^{3-5\beta+o(1)})）。所以该层是 long-conductor nonzero phase；本结果的节省完全来自 (h)-pair geometry，而非把 conductor 大小误当成 cancellation。

## 6. 剩余范围

本结果删除的是所有满足 \(h_1/r_1=\pm h_2/r_2\) 的 primitive residual-aligned slopes。仍未控制：

- \(h_1/r_1\ne\pm h_2/r_2\) 的一般 cross-residual pairs；
- same residual 的高斜率非对角部分；
- 需要保留 reciprocal phase 与 physical coefficient signs 的主 covariance。

二元哥德巴赫猜想仍为 OPEN。
