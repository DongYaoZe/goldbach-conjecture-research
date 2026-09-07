# U72 — full closure of the residual-divisible frequency layer

日期：2026-09-07。数学状态：**PROVED SUBLAYER / NONZERO-RESIDUAL-FREQUENCY CORE OPEN**。

本结果处理 U70 的整个频率层

\[
 C_r\mid t,
 \qquad (t,\Pi)=1,
 \qquad \Pi=\pi_1\pi_2,
\tag{72.1}
\]

不再按有效 residual gcd \(D\) 截断。仍在 U62 的 distinct-giant active sector 中，写

\[
 r_1=ga,\qquad r_2=gb,\qquad (a,b)=1,
\qquad L_0=[r_1,r_2]=gab.
\]

令 \(d_N=(N,L_0)\)、\(L_1=L_0/d_N\)，并令

\[
 E=b\pi_2h_1-a\pi_1h_2,
 \qquad C_r=\frac{L_1}{(E,L_1)}.
\tag{72.2}
\]

## 1. 先放宽 giant 频率，再精确还原

U70 的有限 Fourier 恒等式给出，若先把 \(u=t/C_r\) 放宽到全部模 \(\Pi\)，则

\[
 \frac1C\sum_{u\bmod\Pi}K_C(A_*,C_ru)\widehat\Lambda_C(C_ru)
 =\frac{\mu(C_r)}{C_r}
 \sum_{\substack{P<n\le2P\\(n,C)=1}}
 \Lambda(n)e_\Pi(A_\Pi\bar n).
\tag{72.3}
\]

原条件 \((u,\Pi)=1\) 删除的频率满足 \(\pi_1\mid t\) 或 \(\pi_2\mid t\)，完全属于 U4，已有固定幂节省。因此只需估计 (72.3) 的 aggregate absolute mass。

## 2. gcd 展开与 giant-prime 同余计数

由

\[
 \frac1{C_r}=\frac{(E,L_1)}{L_1}
 =\frac1{L_1}\sum_{d\mid L_1,\ d\mid E}\varphi(d)
\tag{72.4}
\]

固定 residual pair 和一个 squarefree \(d\mid L_1\)。置

\[
 u=bh_1,\qquad v=ah_2,qquad d_0=(d,u,v),qquad d_1=d/d_0.
\]

因为 \(d\le L_1\le [r_1,r_2]\ll H^4\)，而在整个固定 compact strip 上

\[
 \frac G{H^4}=N^{7/2-6\beta+o(1)}\to\infty,
\tag{72.5}
\]

充分大时每个 residual prime divisor of \(d\) 都小于两枚 giant prime。对 \(d\mid E\) 而言：

- 若某素数 \(p\mid d\) 整除恰一个 \(u,v\)，同余无解；
- 若 \(p\mid u,v\)，该素数条件自动；
- 其余素数给出
  \[
   \pi_2\equiv v\,u^{-1}\pi_1\pmod {d_1}.
  \]

故把素数限制放宽为区间内所有整数后，giant pair 数量满足

\[
 \#\{(\pi_1,\pi_2):d\mid E\}
 \ll \frac{G^2}{d_1}
 =\frac{G^2d_0}{d}.
\tag{72.6}
\]

这里使用 \(G/d_1\gg1\)，所以逐同余类的 \(+1\) 边界项被 \(G^2/d_1\) 吸收。

## 3. 共同因子由 material h 质量支付

对 taper \(w(t)=(1+t)^{-s}\)、\(s>2\)，有

\[
 \sum_{h\ne0,\,m\mid h}w(|h|/H)\ll H/m.
\tag{72.7}
\]

展开

\[
 d_0=\sum_{e\mid d_0}\varphi(e).
\]

若 \(e\mid d_0\)，则 \(e\mid bh_1\) 且 \(e\mid ah_2\)。由于 \((a,b)=1\)，逐素数检查表明，这两个条件至少支付一个 \(p\)-因子到 \(h_1,h_2\) 的可除性；因此由 (72.7)

\[
 \sum_{h_1,h_2}w(|h_1|/H)w(|h_2|/H)
 1_{e\mid bh_1,\ e\mid ah_2}
 \ll \frac{H^2}{e}.
\tag{72.8}
\]

于是

\[
 \sum_{h_1,h_2}w_1w_2\,d_0
 \ll H^2\sum_{e\mid d}\frac{\varphi(e)}e
 \ll H^2\tau(d).
\tag{72.9}
\]

结合 (72.6)，对固定 residual pair 和 \(d\) 得

\[
 \sum_{h_1,h_2}\sum_{\pi_1,\pi_2}
 w_1w_2\,1_{d\mid E}
 \ll \frac{G^2H^2\tau(d)}d.
\tag{72.10}
\]

## 4. residual lcm 倒数重新收束

将 (72.10) 乘上 (72.4) 的 \(\varphi(d)/L_1\)，再对 \(d\mid L_1\) 求和。因为 \(L_1\) squarefree 且至多有 14 个素因子，

\[
 \sum_{d\mid L_1}\frac{\varphi(d)\tau(d)}d
 \ll 3^{\omega(L_1)}=N^{o(1)}.
\tag{72.11}
\]

所以 residual pair 的总系数质量至多

\[
 \ll \frac{G^2H^2}{L_1}N^{o(1)}.
\]

最后使用 U70 已证明的 harmonic lcm 估计

\[
 \sum_{r_1,r_2\asymp R}\frac1{L_1}
 =\sum_{r_1,r_2\asymp R}\frac{(N,L_0)}{L_0}
 \ll N^{o(1)},
\tag{72.12}
\]

得到 (72.3) 的 aggregate 二次型界

\[
 |\mathcal C_{C_r\mid t}^{\rm all}|
 \ll P\,G^2H^2N^{o(1)}.
\tag{72.13}
\]

这里 reciprocal-prime sum 只用了长度界 \(P N^{o(1)}\)；所有 giant-prime 的额外节省来自 (72.6)，没有平均目标 \(N\)。

## 5. A016 恢复

代入

\[
 |T|\ll\left(\frac P{H^2}|\mathcal C|\right)^{1/2}N^{o(1)}
\]

和 \(PG=N/H\)，得

\[
 \boxed{
 |T_{C_r\mid t,\ (t,\Pi)=1}|
 \ll PG\,N^{o(1)}
 =\frac NH N^{o(1)}.
 }
\tag{72.14}
\]

U4 的 giant-divisible correction 满足旧界
\(\mathcal C\ll PH^6G N^{o(1)}\)。与 (72.13) 的比值为
\(H^4/G=N^{-(7/2-6\beta)+o(1)}\)，在固定 compact strip 上是固定幂小量，故整个层闭合。

## 6. 对剩余问题的收缩

U71 的大 residual frequency-gcd 删除现在被 U72 的全层估计覆盖。distinct-giant sector 中需要继续研究的完成频率可严格限制为

\[
 (t,C_r)<H^{2+\delta},
 \qquad C_r\nmid t,
 \qquad (t,\pi_1\pi_2)=1,
\]

但必须满足 \(C_r\nmid t\)。换言之，所有 residual-zero local Kloosterman factors 已被删除；剩余频率在 residual conductor 上至少有一个真正非主局部因子。该核心仍需 signed covariance，不能由本结果声称完成 Goldbach 证明。
