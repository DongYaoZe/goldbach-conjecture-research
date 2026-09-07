# U79 — 全 conductor 的 residual compensator 删除

日期：2026-09-07。数学状态：**PROVED FIXED-POWER SUBLAYER / PURE RECIPROCAL PHASE OPEN**。

U78 的 exact residual Fourier 合并在固定 (C_r=cge2) 层给出

\[
 \mathscr S_c(\lambda)
 =\sum_{\substack{P<n\le2P\\(n,c\Pi)=1}}
 \Lambda(n)e_\Pi(A_\Pi\bar n)
 \left(e_c(A_c\bar n)-\frac{\mu(c)}c\right),
 \qquad \Pi=\pi_1\pi_2.
\tag{79.1}
\]

U76 为括号整体使用 (|\cdot|\le2)，所以只处理了小 (c)。本结果把

\[
 -\frac{\mu(c)}c
\tag{79.2}
\]

这一 compensator 单独取出，并证明它对所有 (c) 都是可删除的。

## 1. Exact layer 的系数质量

固定 residual pair，令

\[
 L_1=\frac{[r_1,r_2]}{(N,[r_1,r_2])},
 \qquad d=\frac{L_1}{c}.
\]

沿用 U76 的必要条件 (d\mid E)、(E=b\pi_2h_1-a\pi_1h_2)。其 giant/material 质量满足

\[
 M_c(r_1,r_2)
 \ll G^2H^2\frac{c}{L_1}\tau(d).
\tag{79.3}
\]

补偿项中的 (1/c) 与 (79.3) 相乘后得到

\[
 \frac1cM_c(r_1,r_2)
 \ll \frac{G^2H^2}{L_1}\tau(L_1/c).
\tag{79.4}
\]

这一步不要求 (c\le X)，也不要求 (d) 大；正是补偿因子恢复了
(L_1^{-1})。

## 2. 对所有 effective conductor 求和

对 (c\mid L_1)、(c\ge2) 求和，因 (L_1) squarefree 且
(omega(L_1)\le14)，有

\[
 \sum_{c\mid L_1}\tau(L_1/c)
 \ll N^{o(1)}.
\tag{79.5}
\]

故固定 residual pair 的 compensator coefficient mass 为

\[
 \ll \frac{G^2H^2}{L_1}N^{o(1)}.
\tag{79.6}
\]

再用已证明的 harmonic lcm bound

\[
 \sum_{r_1,r_2\asymp R}\frac1{L_1}\ll N^{o(1)},
\tag{79.7}
\]

并以 (|\sum_n\Lambda(n)e_\Pi(A_\Pi\bar n)|\le PN^{o(1)}) 作长度界，得到完成二次型

\[
 \boxed{
 |\mathcal C_{\rm comp,\ all\ c}|
 \ll P G^2H^2N^{o(1)}.
 }
\tag{79.8}
\]

放宽 giant Fourier coordinate (u\) 到全部 (Pi) 所产生的 giant-divisible correction 归入 U4，已有固定幂预算；因此 (79.8) 对原 surviving unit-giant layer 合法。

## 3. A016 恢复

代入一次 weighted Cauchy 的恢复关系

\[
 |T|\ll\left(\frac P{H^2}|\mathcal C|\right)^{1/2}N^{o(1)},
\]

以及 (PG=N/H)，得到

\[
 \boxed{
 |T_{\rm comp,\ all\ c}|
 \ll PG\,N^{o(1)}
 =\frac NH N^{o(1)}.
 }
\tag{79.9}
\]

所以 residual compensator 不仅在小 (c) 层可删，在整个
(2\le C_r\le H^4N^{o(1)}) 范围也可删。

## 4. 剩余核心的进一步收缩

结合 U72 的 (C_r\mid t) 层、U4 的 giant-divisible 层和 U79，
剩余大 conductor 可以在 exact layer 上替换为纯 reciprocal 相位

\[
 \sum_n\Lambda(n)e_\Pi(A_\Pi\bar n)e_c(A_c\bar n),
\tag{79.10}
\]

并满足

\[
 C_r>H^{2-\delta},
 \qquad C_r\nmid t,
 \qquad (t,\pi_1\pi_2)=1.
\tag{79.11}
\]

U79 没有估计 (79.10) 的 signed covariance。特别是 U77 的 (d=1)、
(C_r\asymp H^4) full-mass 层仍然存在；它不含 (1/c) 补偿因子，
所以不能从 U79 的证明中删除。

二元哥德巴赫猜想仍未证明。

