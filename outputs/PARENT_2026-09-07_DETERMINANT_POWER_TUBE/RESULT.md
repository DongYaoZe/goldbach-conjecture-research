# PARENT_2026-09-07 — determinant 的幂次厚管

数学状态：**PROVED（任意固定亚线性厚度的几何删除）；OPEN（determinant \(\asymp H\) 及更大区域）**

## 1. 分层

写
\[
r_1=ga,\qquad r_2=gb,\qquad (a,b)=1,
\]
并令
\[
D=b h_1-a h_2.
\]
固定 (0\le\alpha<1)，置
\[
X=H^\alpha.
\]
本结果处理
\[
|D|\le X,
\]
对任意 (sigma) 的 (h) 符号都保留。

## 2. 单条 determinant 的 taper 计数

令 (m=\max(a,b))。对固定 primitive ((a,b)) 和固定 (D)，方程
\[
 a h_2=b h_1-D
\]
要求 (h_1) 落在一个模 (a) 的剩余类。结合 (h_1,h_2) 的 dyadic 支撑和
\[
w(u)=(1+u)^{-s},\qquad s>2,
\]
可得统一界
\[
\sum_{\substack{h_1,h_2\ne0\\b h_1-a h_2=D}}
 w(|h_1|/H)w(|h_2|/H)
\ll \frac{H}{m}N^{o(1)}.
\tag{1}
\]
当 (m\le H) 时，这是模 (a) 余数类的直接计数；当 (m>H) 时，所有可能点至少有一个坐标超出 (H)，taper 的 (s>2) 尾部给出同一个上界。该界对 (|D|\le X) 一致。

## 3. 聚合 residual slopes

满足 (ga,gb\asymp R) 的 (g) 数量至多 (O(R/m))，而 primitive ordered pairs ((a,b)) 在高度 (m) 的数量为 (O(m))。对 (O(X)) 个 determinant 值求和，得到
\[
\begin{aligned}
\sum_{\substack{g,a,b,h_1,h_2\\(a,b)=1\\ga,gb\asymp R\\|b h_1-a h_2|\le X}}
 w(|h_1|/H)w(|h_2|/H)
&\ll \sum_{m\ll R}O(m)O(R/m)O(XH/m)\\
&\ll R H X\log(2R).
\end{aligned}
\tag{2}
\]
物理 one-count 和所有 gcd/unit 条件只会减少左侧。

## 4. 二次型恢复

再选择 (pi_1,pi_2\asymp G)、(pi_1\ne\pi_2)，并对 (n)-sum 使用平凡界 (PN^{o(1)})。由 (2)
\[
|\mathcal C_{|D|\le X}|
\ll P G^2 R H X(\log N)^{O(1)}
=\frac{PN}{H}X(\log N)^{O(1)}.
\tag{3}
\]
U1 外层因子于是给
\[
\begin{aligned}
|T_{|D|\le X}|
&\ll \left(\frac P{H^2}|\mathcal C_{|D|\le X}|\right)^{1/2}N^{o(1)}\\
&\ll NH^{-1/2}X^{1/2}N^{o(1)}\\
&=\boxed{NH^{-(1-\alpha)/2+o(1)}}.
\end{aligned}
\tag{4}
\]
因此每个固定 (alpha<1) 都给出严格固定幂节省。

## 5. 与 conductor 及剩余区的关系

本层的相位仍为
\[
A=N(h_1b\pi_2-h_2a\pi_1).
\]
在 distinct giant、material (h) 范围内，U1 的 exact conductor reduction 保证两 giant primes 留在 (C_{\rm eff})，且 (C_{\rm eff}\ge G^2>P)。本结果不把 large conductor 当成 cancellation；节省完全来自小 determinant 的低维点集。

当 (|D|>H^\alpha) 对所有固定 (alpha<1) 后，剩余临界区域可压缩到 determinant 的线性尺度
\[
|D|\asymp H
\]
及其附近。这个区域的 (h)-点质量恢复到二维 (H^2) 量级，正是尚未解决的主 signed covariance。

二元哥德巴赫猜想仍为 OPEN。
