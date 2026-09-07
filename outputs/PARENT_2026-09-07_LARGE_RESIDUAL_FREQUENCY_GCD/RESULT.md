# U71 — large residual frequency-gcd deletion

日期：2026-09-07。数学状态：**PROVED FIXED-POWER SUBLAYER / SMALL FREQUENCY-GCD LAYER OPEN**。

本结果继续 U62 的 distinct-giant active sector。写有效 conductor 为

\[
 C=C_r\Pi,
 \qquad \Pi=\pi_1\pi_2,
 \qquad (C_r,\Pi)=1,
 \qquad (A_*,C)=1.
\]

由于每个 residual \(r_i\) squarefree 且 \(\Omega(r_i)=7\)，有效 residual conductor \(C_r\mid[r_1,r_2]\) 至多含 14 个素因子。

## 1. 一个 residual divisor 的精确完成恒等式

固定 squarefree \(d\mid C_r\)，写 \(C=dC'\)。考虑完成频率子集 \(d\mid t\)，并令 \(t=du\)。CRT 给出

\[
 K_C(A_*,du)=K_d(A_d,0)K_{C'}(A',u)
 =\mu(d)K_{C'}(A',u),
\tag{71.1}
\]

因为 \((A_*,C)=1\)。同时

\[
 \widehat\Lambda_C(du)
 =\sum_{\substack{P<n\le2P\\(n,C)=1}}
 \Lambda(n)e_{C'}(un).
\]

对全部 \(u\bmod C'\) 作有限 Fourier 正交，得到精确恒等式

\[
 \frac1C\sum_{u\bmod C'}K_C(A_*,du)\widehat\Lambda_C(du)
 =\frac{\mu(d)}d
 \sum_{\substack{P<n\le2P\\(n,C)=1}}
 \Lambda(n)e_{C'}(A'\bar n).
\tag{71.2}
\]

因此该频率子集的每个 packet 绝对值满足

\[
 \left|\frac1C\sum_{\substack{t\bmod C\\d\mid t}}K_C(A_*,t)\widehat\Lambda_C(t)\right|
 \ll \frac{P}{d}N^{o(1)}.
\tag{71.3}
\]

这里保留了原始单位条件 \((n,C)=1\)，没有把它替换为无权整数和；(71.3) 只使用固定目标下的 \(\sum_{n\asymp P}\Lambda(n)\ll PN^{o(1)}\)。

## 2. 大 residual frequency-gcd 的并集

令

\[
 \mathscr F_Y=\{t\bmod C:(t,C_r)\ge Y\}.
\]

若 \(t\in\mathscr F_Y\)，则存在某个 \(d\mid C_r\)、\(d\ge Y\)、\(d\mid t\)。故三角不等式、(71.3) 和

\[
 \sum_{\substack{d\mid C_r\\d\ge Y}}\frac1d
 \le \frac{\tau(C_r)}Y
 \ll \frac{N^{o(1)}}Y
\tag{71.4}
\]

给出 packet 级的并集界。对所有 residual pair、giant pair 和 material \(h\) 质量求和，使用

\[
 \#\{r_i\asymp R\}\ll R N^{o(1)},\qquad
 \#\{(\pi_1,\pi_2)\}\ll G^2,
 \qquad
 \sum_{h\ne0}w(|h|/H)\ll H,
\]

得到

\[
 |\mathcal C_{\mathscr F_Y}|
 \ll P\,R^2G^2H^2Y^{-1}N^{o(1)}
 =PNH^2Y^{-1}N^{o(1)},
\tag{71.5}
\]

因为 \(R^2G^2=Q^2=N\)。这一步不平均 \(N\)，也不需要 residual gcd 的额外计数。

## 3. A016 恢复与固定幂节省

代入

\[
 |T|\ll \left(\frac P{H^2}|\mathcal C|\right)^{1/2}N^{o(1)}
\]

得

\[
 |T_{\mathscr F_Y}|
 \ll P\sqrt{\frac NY}
 =\frac{NH}{\sqrt Y}N^{o(1)}.
\tag{71.6}
\]

取任意固定 \(0<\delta<2\)，令

\[
 Y=H^{2+\delta}.
\]

由于 \(C_r\le[r_1,r_2]\ll R^2\asymp H^4\)，这是一个可能非空且严格位于物理范围内的阈值，并且

\[
 \boxed{
 |T_{(t,C_r)\ge H^{2+\delta}}|
 \ll NH^{-\delta/2+o(1)}.
 }
\tag{71.7}
\]

这处理了所有 residual frequency-gcd 至少为 \(H^{2+\delta}\) 的完成频率，包括 U70 中 \(C_r\mid t\) 且有效 residual gcd 很大的情形。

## 4. 剩余接口

尚未处理的是

\[
 (t,C_r)<H^{2+\delta},
 \qquad (t,\pi_1\pi_2)=1,
\tag{71.8}
\]

其中可能仍有 \(C_r\mid t\) 且 \(D=(E,L_1)>H^\alpha\)，但此时 \(C_r<H^{2+\delta}\)。该小 residual-frequency-gcd 层仍需利用 residual Kloosterman 的 signed covariance；单独使用 Weil 界或逐 packet 绝对值还不够。

结论：大 residual frequency-gcd 层已经从 U63/U70 的开放协方差中删除，剩余接口的 conductor residual gcd 被明确限制到 \(<H^{2+\delta}\)。二元哥德巴赫猜想仍为开放问题。
