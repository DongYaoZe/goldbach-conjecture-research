# U76 — small effective residual conductor deletion

日期：2026-09-07。数学状态：**PROVED FIXED-POWER SUBLAYER / LARGE-CONDUCTOR CORE OPEN**。

本结果处理 U72 后尚存的频率

\[
 C_r\nmid t,
 \qquad (t,\pi_1\pi_2)=1,
\]

并删除有效 residual conductor 较小的部分。

## 1. 固定 (C_r=c) 的精确 residual Fourier 合并

写

\[
 C=C_r\Pi=c\Pi,
 \qquad \Pi=\pi_1\pi_2,
 \qquad L_1=L_0/(N,L_0),
 \qquad C_r=\frac{L_1}{(E,L_1)}.
\]

固定一个 squarefree divisor \(c\mid L_1\)，并只考虑 exact layer \(C_r=c\)。于是

\[
 d:=L_1/c\mid E.
\tag{76.1}
\]

在 surviving residual frequencies 中，写 CRT 坐标 \(t=(t_c,u)\)，其中 \(t_c\not\equiv0\pmod c\)、\(u\bmod\Pi\)。先把 \(u\) 放宽到全部模 \(\Pi\) 的类，放宽误差属于 U4。有限 Fourier 正交先对 \(u\) 求和，再对所有 \(t_c\ne0\) 求和，得到

\[
\begin{aligned}
 &\frac1{c\Pi}
 \sum_{t_c\ne0}\sum_{u\bmod\Pi}
 K_c(A_c,t_c)K_\Pi(A_\Pi,u)\widehat\Lambda_C(t_c,u)\\
 &=\frac1c\sum_{\substack{P<n\le2P\\(n,C)=1}}
 \Lambda(n)e_\Pi(A_\Pi\bar n)
 \sum_{t_c\ne0}K_c(A_c,t_c)e_c(t_cn)\\
 &=\sum_{\substack{P<n\le2P\\(n,C)=1}}
 \Lambda(n)e_\Pi(A_\Pi\bar n)
 \left(e_c(A_c\bar n)-\frac{\mu(c)}c\right).
\end{aligned}
\tag{76.2}
\]

最后一步是完整 Fourier 正交减去 \(t_c=0\) 项。由于 \((A_c,c)=1\)、\((n,c)=1\)，括号绝对值至多 2。因此固定 packet 的 exact-\(c\) residual-nonzero layer 满足

\[
 |\mathcal K_{\lambda,c}^{\rm all}|\ll P N^{o(1)}.
\tag{76.3}
\]

这里没有假设 \(\Lambda\) 有额外符号抵消。

## 2. (d=L_1/cmid E) 的 giant-prime 同余计数

沿用 U72。置

\[
 u=bh_1,\qquad v=ah_2,qquad d_0=(d,u,v),\qquad d_1=d/d_0.
\]

因为 \(d\le L_0\le H^4\ll G\)，对满足 \(d\mid E=u\pi_2-v\pi_1\) 的 giant pair，逐素数分析给出

\[
 \#\{(\pi_1,\pi_2):d\mid E\}
 \ll G^2d_0/d.
\tag{76.4}
\]

而 taper 可除性质量给出

\[
 \sum_{h_1,h_2}w(|h_1|/H)w(|h_2|/H)d_0
 \ll H^2\tau(d).
\tag{76.5}
\]

因此固定 residual pair 和 \(c\) 的 physical coefficient mass 满足

\[
 \sum_{h_1,h_2,\pi_1,\pi_2}w_1w_2,1_{C_r=c}
 \ll \frac{G^2H^2\tau(L_1/c)}{L_1/c}
 =\frac{G^2H^2c\,\tau(L_1/c)}{L_1}.
\tag{76.6}
\]

我们只用了必要条件 \(L_1/c\mid E\)，所以这是 exact layer 的合法上界。

## 3. 汇总 (cle X)

令

\[
 X=H^{2-\delta},
 \qquad 0<\delta<2
\tag{76.7}
\]

为任意固定值。因为 \(L_1\) squarefree 且至多有 14 个素因子，

\[
 \sum_{\substack{c\mid L_1\\2\le c\le X}}
 c\,\tau(L_1/c)
 \ll X N^{o(1)}.
\tag{76.8}
\]

结合 (76.3)、(76.6)、(76.8) 和 U70 的 harmonic lcm bound

\[
 \sum_{r_1,r_2\asymp R}\frac1{L_1}\ll N^{o(1)},
\]

得到

\[
 |\mathcal C_{2\le C_r\le X,\ C_r\nmid t}|
 \ll P G^2H^2X N^{o(1)}.
\tag{76.9}
\]

U4 的 giant-divisible 放宽误差仍由旧界支付。与 (76.9) 的比值至多
\(H^4/(GX)=H^{2+\delta}/G\)。而
\[
 \frac{G}{H^{2+\delta}}
 =N^{5/2+\delta/2-(4+\delta)\beta+o(1)}\to\infty
\]
对固定 \(\delta<2\) 成立（在 \(\beta\uparrow7/12\) 时指数仍为 \(1/6-\delta/12>0\)），所以该误差小于主界一个固定幂。

## 4. 恢复与结果

由 A016 恢复关系

\[
 |T|\ll\left(\frac P{H^2}|\mathcal C|\right)^{1/2}N^{o(1)},
\]

以及 \(PG=N/H\)，有

\[
 |T_{2\le C_r\le H^{2-\delta},\ C_r\nmid t}|
 \ll PG\sqrt X N^{o(1)}
 =N H^{-\delta/2+o(1)}.
\tag{76.10}
\]

因此所有有效 residual conductor 不超过 \(H^{2-\delta}\) 的 residual-nonzero 层均已删除。结合 U72，剩余 distinct-giant Type-II 核心可限制到

\[
 C_r>H^{2-\delta},
 \qquad C_r\nmid t,
 \qquad (t,\pi_1\pi_2)=1.
\tag{76.11}
\]

这仍不是完整证明；大 residual conductor 的 signed covariance 仍然开放。
