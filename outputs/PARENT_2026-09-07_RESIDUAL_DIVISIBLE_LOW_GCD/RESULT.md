# U70 — residual-divisible frequency layer and low effective residual gcd

日期：2026-09-07。数学状态：**PROVED SUBLAYER / HIGH-GCD LAYER OPEN**。

本结果只处理 U62 之后的 distinct-giant active sector。记

\[
 r_i\asymp R=H^2,\qquad \Pi=\pi_1\pi_2,\qquad
 C=C_r\Pi,
\]

其中 \(\pi_1\ne\pi_2\)、\((C_r,\Pi)=1\)，而 \(C_r\) 是有效 residual conductor。U62 给出 \((A_*,C)=1\)。目标是进一步切出完成频率中

\[
 C_r\mid t,\qquad (t,\Pi)=1
\tag{70.1}
\]

的部分。

## 1. 巨素频率的精确还原

令

\[
 \widehat\Lambda_C(t)=
 \sum_{\substack{P<n\le 2P\\(n,C)=1}}
 \Lambda(n)e_C(tn).
\]

在 (70.1) 中写 \(t=C_ru\)。CRT 分解和 \(K_{C_r}(A_r,0)=\mu(C_r)\) 给出

\[
 \frac1C K_C(A_*,C_ru)
 =\frac{\mu(C_r)}{C_r\Pi}K_\Pi(A_\Pi,u).
\tag{70.2}
\]

先把 \(u\) 放宽到全部模 \(\Pi\) 的剩余类。有限 Fourier 正交性（而不是估计）给出

\[
\begin{aligned}
 &\frac{\mu(C_r)}{C_r\Pi}
 \sum_{u\bmod\Pi}K_\Pi(A_\Pi,u)\widehat\Lambda_C(C_ru)\\
 &=\frac{\mu(C_r)}{C_r}
 \sum_{\substack{P<n\le2P\\(n,C)=1}}
 \Lambda(n)e_\Pi(A_\Pi\bar n).
\end{aligned}
\tag{70.3}
\]

原来的条件 \((u,\Pi)=1\) 只删去 \(\pi_1\mid u\) 或 \(\pi_2\mid u\) 的频率。这些正是 U4 已处理的 giant-divisible 频率；在 (70.2) 中再加上 \(C_r\mid t\) 只会缩小 U4 的子集。因此，对整个物理二次型，(70.1) 等于 (70.3) 加上一个已经有固定幂节省的 U4 误差。

这一步的作用是精确地说明：该层没有可继续利用的 giant-prime Kloosterman 振荡；主项只剩 \(C_r^{-1}\) 与模 \(\Pi\) 的 reciprocal-prime sum。

## 2. 有效 residual gcd

令

\[
 L_0=[r_1,r_2],\qquad d_N=(N,L_0),\qquad L_1=L_0/d_N,
\]

并写 U1 的 numerator 为 \(A=N E\)。因为 \(L_0\) squarefree，

\[
 C_r=\frac{L_0}{(NE,L_0)}
      =\frac{L_1}{(E,L_1)}.
\tag{70.4}
\]

定义有效 residual gcd

\[
 D=(E,L_1).
\tag{70.5}
\]

取固定 \(0\le \alpha<2\)，考虑 \(D\le H^\alpha\) 的子层。由 (70.4)，

\[
 \frac1{C_r}=\frac D{L_1}
 \le H^\alpha\frac{d_N}{L_0}.
\tag{70.6}
\]

## 3. residual lcm 倒数和

需要的算术事实是

\[
 \sum_{\substack{r_1,r_2\asymp R\\r_1,r_2\ {\rm squarefree}}}
 \frac{(N,[r_1,r_2])}{[r_1,r_2]}
 \ll N^{o(1)}.
\tag{70.7}
\]

证明如下。写 \(g=(r_1,r_2)\)、\(r_1=ga\)、\(r_2=gb\)，则 \([r_1,r_2]=gab\)。用

\[
 (N,x)=\sum_{d\mid N,\ d\mid x}\varphi(d)
\]

展开。由于实际 residuals squarefree，\(g,a,b\) 两两互素；把每个 \(d\mid gab\) 的素因子分配到 \(d_g,d_a,d_b\) 至多有 \(3^{\omega(d)}\) 种。写
\(g=d_gg'\)、\(a=d_aa'\)、\(b=d_bb'\)。固定一次分配后，dyadic 条件给

\[
 \sum_{a'\asymp R/(d_gd_ag') }\frac1{a'}\ll1,
 \qquad
 \sum_{b'\asymp R/(d_gd_bg') }\frac1{b'}\ll1,
\]

而 \(\sum_{g'}1/g'\ll\log R\)。再用 \(\varphi(d)/d\le1\) 和
\(\sum_{d\mid N}3^{\omega(d)}=N^{o(1)}\)，即得 (70.7)。去掉 squarefree、\(\Omega=7\) 和 coprimality 条件只会扩大上界。

## 4. 低有效 gcd 的二次型账本

由 (70.3)、\(|\sum_n\Lambda(n)e_\Pi(A_\Pi\bar n)|\ll P N^{o(1)}\)、(70.6)、(70.7)，以及
\(\sum_{h\ne0}w(|h|/H)\ll H\)，低层的二次型满足

\[
 \begin{aligned}
 |\mathcal C_{D\le H^\alpha}^{(C_r\mid t)}|
 &\ll P\,G^2 H^2 H^\alpha N^{o(1)}. 
 \end{aligned}
\tag{70.8}
\]

这里 \(G^2\) 是有序 distinct giant pair 的粗计数；没有对 giant primes 作平均，也没有平均目标 \(N\)。U4 的删去项另有固定幂节省，可直接加入 (70.8)。

代回 A016/U1 恢复关系
\[
 |T|\ll (P|\mathcal C|/H^2)^{1/2}N^{o(1)}
\]
并使用 \(PG=N/H\)，得到

\[
 \boxed{
 |T_{D\le H^\alpha,\ C_r\mid t}|
 \ll N H^{-1+\alpha/2+o(1)}.
 }
\tag{70.9}
\]

所以任意固定 \(\alpha<2\) 都给出固定幂节省。例如 \(\alpha=1\) 时为 \(NH^{-1/2+o(1)}\)。这是一条新的、完全固定目标的正向子层结果。

## 5. 剩余精确接口

本结果没有处理

\[
 D=(E,L_1)>H^\alpha,
\qquad C_r\mid t,
\qquad (t,\Pi)=1.
\tag{70.10}
\]

在该层，简单的同余计数会出现 \(H\) 级边界项：模 \(d\) 的线性条件 \(d\mid E\) 在 \(d>H\) 时可能沿短斜率产生 \(O(H)\) 个 material 点。因此不能把 (70.7) 直接延伸成全 \(D\) 结论；(70.10) 是一个新的 residual congruence covariance 接口。它与 U69 的物理 gcd 计数障碍不同：这里的阈值是有效 numerator gcd，而不是 \((r_1,r_2)\) 本身。

结论：U4 之后的 residual-divisible frequency layer 已有一条固定幂可处理的低有效-gcd部分；尚未解决的剩余仍属于 nonresonant signed covariance，二元哥德巴赫猜想保持开放。
