# U83 — high residual-character conductor 保留满阶 Parseval 能量

日期：2026-09-07。数学状态：**PROVED ENERGY OBSTRUCTION / SIGNED COVARIANCE STILL OPEN**。

U82 用 (L^1) Gauss 系数质量删除了
(\operatorname{cond}(\chi)\le Y=H^{6/5}) 的层。本结果计算其 (L^2) 质量，确认该删除并没有使剩余 character operator 降秩。

## 1. Exact total Parseval energy

令 (c) 为 squarefree residual conductor，((A,c)=1)，并令

\[
 F_{c,A}(n)=e_c(A\bar n)-\frac{\mu(c)}c,
 \qquad (n,c)=1.
\tag{83.1}
\]

由 (sum_{n\in(\mathbb Z/c\mathbb Z)^*}e_c(A\bar n)=\mu(c))，有

\[
\begin{aligned}
 \frac1{\varphi(c)}\sum_{(n,c)=1}|F_{c,A}(n)|^2
 &=1+\frac1{c^2}-\frac2{c\varphi(c)}.
\end{aligned}
\tag{83.2}
\]

这等于全部 multiplicative-character Fourier coefficients 的平方和。

## 2. Low-conductor (L^2) mass

若非主 character 的 primitive conductor 为 (f\mid c)，U81 的 CRT Gauss 公式给

\[
 |\alpha_{c,A}(\chi)|^2=\frac f{\varphi(c)^2}.
\tag{83.3}
\]

每个 (f) 至多有 (arphi(f)\le f) 个 primitive characters。故对
(f\le Y)，并利用 (c) 至多含 14 个素因子，

\[
 \sum_{\substack{\chi\pmod c\\\operatorname{cond}(\chi)\le Y}}
 |\alpha_{c,A}(\chi)|^2
 \ll \frac{Y^2N^{o(1)}}{c^2}.
\tag{83.4}
\]

主 character 的平方系数 (O(N^{o(1)}/c^2)) 也包含在该界内。

## 3. U82 参数下的能量结论

在 U82 的 surviving range

\[
 c=C_r>H^{3/2},
 \qquad Y=H^{6/5},
\tag{83.5}
\]

有

\[
 \frac{Y^2}{c^2}
 \le H^{12/5-3}=H^{-3/5}.
\tag{83.6}
\]

结合 (83.2)–(83.4)，得到

\[
\boxed{
 \sum_{\operatorname{cond}(\chi)>H^{6/5}}
 |\alpha_{c,A}(\chi)|^2
 =1+O(H^{-3/5+o(1)}).
 }
\tag{83.7}
\]

因此 U82 删除的低 conductor 层虽然在 (L^1) 恢复账本中只有
(NH^{-1/10+o(1)}) 的贡献，但剩余高 conductor character family 仍保留
几乎全部 local Parseval 能量。

## 4. 对下一步的约束

任何只依赖 residual character (L^2) 范数、Parseval 或 coefficient-uniform
large sieve 的估计，都不能从 U82 的 conductor 阈值再获得固定幂节省。剩余的

\[
 C_r>H^{3/2},
 \qquad \operatorname{cond}(\chi)>H^{6/5},
 \qquad (t,\pi_1\pi_2)=1
\tag{83.8}
\]

必须利用真实 physical coefficients、两枚 giant phase 以及 varying-conductor
之间的 signed covariance。

这与 U73 的 Kloosterman 行范数障碍一致，但 (83.7) 给出了 residual
character 坐标下的精确能量版本。

二元哥德巴赫猜想仍未证明。

