# U47 — 低 residual-slope 高度的 determinant 管

日期：2026-09-07。状态：**proved_scope**（仅限 (m=max(a,b)le H)）；(m>H) 仍开放。

## 1. 设置

写
\[
 r_1=ga,qquad r_2=gb,qquad (a,b)=1,qquad m=\max(a,b),
\]
并令
\[
 D=b h_1-a h_2.
\]
固定 (0\le\alpha<1)，置 (X=H^\alpha)，只处理
\[
 m\le H,qquad |D|\le X.
\]
物理 h 权由 (w(|h|/H)=(1+|h|/H)^{-s})、(s>2) 控制。

## 2. 固定 slope 与 determinant 的点计数

固定 primitive ((a,b))、固定 (D)。方程
\[
 a h_2=b h_1-D
\]
把 (h_1) 限制在一个模 (a) 的剩余类。由于 (a\le m\le H)，在 material 区间内的解数为 (O(H/a+1)=O(H/a))。结合 (h_2) 的同一支撑与单调 taper，得到
\[
 \sum_{b h_1-a h_2=D}w(|h_1|/H)w(|h_2|/H)
 \ll \frac Hm N^{o(1)}.
\tag{1}
\]
这里用 (m\asymp a) 或交换 (a,b)；两者只差一个绝对常数。这个步骤不再覆盖 (m>H)，从而避开此前的孤立点反例。

## 3. 聚合 residual slopes

高度 (m) 的 primitive ordered pairs 数为 (O(m))。满足 (ga,gb\asymp R) 的 (g) 数为 (O(R/m))。对 (O(X)) 个 (D) 值求和，(1) 给出
\[
\begin{aligned}
\sum_{\substack{m\le H, (a,b)=1\\ga,gb\asymp R\\|bh_1-ah_2|\le X}}
 w(|h_1|/H)w(|h_2|/H)
&\ll \sum_{m\le H}O(m)O(R/m)O(HX/m)\\
&\ll R H X\log(2H).
\end{aligned}
\tag{2}
\]

## 4. 二次型恢复

两个 distinct giant primes 至多给 (G^2) 对，(n)-sum 用平凡界 (P N^{o(1)})。因此
\[
 |\mathcal C_{m\le H,|D|\le X}|
 \ll P R G^2 H X(\log N)^{O(1)}
 =\frac{PN}{H}X(\log N)^{O(1)}.
\tag{3}
\]
代入 U1 的外层因子，得到
\[
 |T_{m\le H,|D|\le X}|
 \ll \left(\frac P{H^2}|\mathcal C|\right)^{1/2}
 \ll N H^{-1/2}X^{1/2}N^{o(1)}
 =N H^{-(1-\alpha)/2+o(1)}.
\tag{4}
\]
所以每个固定 (alpha<1) 都给出固定幂删除，但只对低高度 (m\le H)。

## 5. 剩余范围

本结果不能把 (1) 延伸到 (m>H)。在那里固定 (D) 可能有一个 (h)-点且权重为常数级；例如 (a=29889,b=29888,h_1=h_2=1)。因此 U39/U40/U41 的全高度结论仍撤回。当前可靠的几何删除是：exact aligned family、低高度 determinant 管、以及 U43 的 adaptive actual-phase 管。

二元哥德巴赫猜想仍为 OPEN。
