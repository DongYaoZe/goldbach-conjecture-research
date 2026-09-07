# PARENT_2026-09-07 — determinant 临界尺度的近线性对数厚管

数学状态：**PROVED（\(H/\log^C N\) 厚管的对数删除）；OPEN（剩余 determinant 主带）**

## 1. 参数

沿用 residual decomposition
\[
r_1=ga,\qquad r_2=gb,\qquad (a,b)=1,
\qquad D=b h_1-a h_2.
\]
固定任意 (C>0)，置
\[
X=H(\log N)^{-C}.
\]
考虑 (|D|le X) 的 near-linear tube。

## 2. 继承单 determinant 计数

对固定 primitive ((a,b)) 和固定 (D)，taper 加权点数仍满足
\[
\sum_{b h_1-a h_2=D}
 w(|h_1|/H)w(|h_2|/H)
\ll H/\max(a,b)\,N^{o(1)}.
\]
高度 (m=\max(a,b)) 的 primitive slope 数量为 (O(m))，满足 (ga,gb\asymp R) 的 (g) 数量为 (O(R/m))。对 (O(X)) 个 (D) 求和，得到
\[
\boxed{
\mathfrak M_{\rm log\ tube}
\ll RHX(\log R)N^{o(1)}
=RH^2(\log N)^{-C}(\log R)N^{o(1)}.
}
\tag{1}
\]

## 3. 二次型与恢复

两个 giant primes 至多给 (G^2) 对，(n)-sum 至多给 (PN^{o(1)})。所以
\[
|\mathcal C_{\rm log\ tube}|
\ll PG^2RH^2(\log N)^{-C+O(1)}N^{o(1)}.
\]
因 (RG=Q)、(R=H^2)、(Q^2=N)，这等于
\[
|\mathcal C_{\rm log\ tube}|
\ll PN(\log N)^{-C+O(1)}N^{o(1)}.
\tag{2}
\]
代入 U1 外层因子：
\[
\begin{aligned}
|T_{\rm log\ tube}|
&\ll \left(\frac P{H^2}|\mathcal C_{\rm log\ tube}|\right)^{1/2}N^{o(1)}\\
&\ll N(\log N)^{-C/2+O(1)}N^{o(1)}.
\end{aligned}
\tag{3}
\]
取 (C) 大于所需固定对数预算后，这一 near-linear determinant tube 是 (o(N/\log N))，甚至可达到任意预定固定对数幂。

## 4. 剩余主带

删除 (3) 后，只需研究
\[
|b h_1-a h_2|>H(\log N)^{-C}.
\]
这一步没有产生固定幂的 reciprocal cancellation；它只是把二维 (h)-packet 的最接近 residual-aligned 部分压缩掉。剩余 determinant 仍可为 (\asymp H)，其 signed covariance 仍是 U1 的主要开放接口。

二元哥德巴赫猜想仍为 OPEN。
