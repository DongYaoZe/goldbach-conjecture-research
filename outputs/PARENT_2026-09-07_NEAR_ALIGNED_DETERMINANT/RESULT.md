# PARENT_2026-09-07 — residual slope determinant 的 polylog 厚管

数学状态：**PROVED（near-aligned tube 固定幂删除）；OPEN（一般 determinant）**

## 1. 定义

写
\[
r_1=ga,\qquad r_2=gb,\qquad (a,b)=1,
\]
并定义
\[
D:=b h_1-a h_2.
\]
固定一个 polylog 厚度
\[
L=(\log N)^B.
\]
本结果处理
\[
\mathcal C_{\rm near}:={|D|\le L,\ \pi_1\ne\pi_2\},
\]
包括 (D=0) 的 residual-aligned slope 层和其两侧厚度 (L) 的整数带。

## 2. 固定 residual slope 的点计数

令 (m=\max(a,b))。固定 primitive ((a,b)) 和一个整数 (D)。由
\[
 a h_2=b h_1-D
\]
以及 ((a,b)=1)，可按 (h_1\pmod a) 计数。若 \(|h_i|\) 落在实际 material 支撑，则在每个 dyadic (h)-块中，满足该方程的点数至多
\[
 O\!\left(\frac Hm\right)N^{o(1)}.
\]
同一结论对 taper 权成立：单调包络给
\[
\sum_{\substack{h_1,h_2\ne0\\b h_1-a h_2=D}}
 w(|h_1|/H)w(|h_2|/H)
\ll \frac Hm N^{o(1)}.
\tag{1}
\]
这里常数可统一于 (|D|le L)，因为改变 (D) 只平移同一条有理斜线；边界块至多增加固定的 (N^{o(1)}) 因子。

## 3. 聚合 residual pair

满足 (ga,gb\asymp R) 的 (g) 数量至多 (O(R/m))，而 primitive ordered pair ((a,b)) 在高度 (m) 的数量是 (O(m))。对 (|D|le L) 求和，(1) 给出
\[
\begin{aligned}
\sum_{\substack{g,a,b,h_1,h_2\\(a,b)=1\\ga,gb\asymp R\\|b h_1-a h_2|\le L}}
 w(|h_1|/H)w(|h_2|/H)
&\ll \sum_{m\ll R} O(m)O(R/m)O(LH/m)\\
&\ll RHL\log(2R).
\end{aligned}
\tag{2}
\]
物理 one-count 只减少该数量。

## 4. 二次型与外层恢复

再选择两个 distinct giant primes，至多付 (G^2)；对 (n)-sum 使用平凡界 (PN^{o(1)})。于是
\[
|\mathcal C_{\rm near}|
\ll P G^2 R H L\log N\,N^{o(1)}
=\frac{PN}{H}L\log N\,N^{o(1)}.
\tag{3}
\]
代入 U1 恢复公式：
\[
|T_{\rm near}|
\ll
\left(\frac P{H^2}|\mathcal C_{\rm near}|\right)^{1/2}
\ll NH^{-1/2}L^{1/2}N^{o(1)}
=NH^{-1/2+o(1)}.
\tag{4}
\]
因此整个 polylog 厚度的 near-aligned determinant tube 已获得固定幂删除。

## 5. 相位与剩余范围

对 (q_i=r_i\pi_i)，二次核 numerator 是
\[
 A=N(h_1b\pi_2-h_2a\pi_1).
\]
即使 (D=b h_1-a h_2) 很小，(A) 仍一般含有 giant-prime 差分；当 (\pi_1\ne\pi_2) 且 (h_i\ne0) 时，只有已处理的 exact zero-phase 特殊方程才可能使 (A=0)。本删除结果不依赖相位抵消，只使用 near-aligned 点的低维几何。

剩余真正的 cross-residual 区域可限制为
\[
|b h_1-a h_2|>(\log N)^B,
\]
以及可能的 exceptional exact phase relations；后者在当前 physical (h)-范围和 distinct giant primes 下已由 U1 conductor 条件排除。二元哥德巴赫猜想仍为 OPEN。
