# U45 / KSWX 2204.05038 Type-II 接口审计

日期：2026-09-07。状态：**固定 packet 可合法插入，但恢复全 physical packet 后仍不足；U1 未闭合**。

## 1. 论文定理

Kerr–Shparlinski–Wu–Xi, *Bounds on bilinear forms with Kloosterman sums*, arXiv:2204.05038v5 的 Theorem 2.4（源文件标签 `thm:TypeII-incomplete-q`）处理
\[
 W=\sum_{m\in I}\sum_{\substack{k\in\mathbb Z_q^*\\\langle ck\rangle_s\le K}}
 \alpha_m\gamma_k e_q(am\bar k),
\]
其中 (s\mid q)、(K\le s)，并给出三种 \(\Delta_2(M,K,q,s)\)。取 (s=q) 时，允许完整的一个短 residue window。Theorem 2.2（标签 `thm:TypeII-incomplete-arbitraryset2`）只对素模及任意第一变量集合有效，不适用于当前 varying composite conductor 的全 packet。

## 2. 固定 ((q_1,q_2,d)) 后的合法匹配

令
\[
 L=[r_1,r_2],\quad C_0=L\pi_1\pi_2,\quad
 \Delta=b\pi_2h_1-a\pi_1h_2,
\]
其中 (r_1=ga,r_2=gb,(a,b)=1)。对
\[
 d=(N\Delta,C_0),\qquad C=C_0/d,
\]
分层。置 (t=(d,N))、(s=d/t)，则 (s\mid\Delta)，写 \(\Delta=sm)。于是
\[
 e_{C_0}(N\Delta\bar n)=e_C((N/t)m\bar n),
\qquad (N/t,C)=1.
\]
在一个固定的 ((q_1,q_2,d))-packet 中，(m) 落在长度
\[
 M\ll H\,U/s,qquad U=\max(a\pi_2,b\pi_1),
\]
的整数区间内；把不出现的 (m) 置零即可满足 Theorem 2.4 的 interval 支持。由于 (U\ge G>H) 且 ((a\pi_2,b\pi_1)=1)，同一个 (m) 至多对应一个 material ((h_1,h_2))，故真实 atom 包络给出
\[
 \|\alpha\|_2\ll H N^{o(1)}.
\]
另一方面 (C=C_{\rm eff}>P)，而对固定 \(\beta<7/12\)，(C/P\gg N^{3-5\beta}\to\infty)，所以充分大时 (n\sim[P,2P]) 可放入 (s=q=C) 的窗口，取 (K\asymp P)。这说明 KSWX 不是“变量形状完全不匹配”；固定 packet 的插入是合法的。

## 3. 该插入的实际强度

对 Theorem 2.4 取其第二个选择，记模数为 (C)、短长为 (K\asymp P)。由于 (M\le P)，有
\[
 \Delta_2\ll M^{-1/2}\left(1+(C/P)^{1/4}+C^{1/2}/P\right)+P^{-1/2}.
\]
代回
\[
 W\ll \|\alpha\|_2 P M^{1/2}\Delta_2
\]
得到固定 packet 的保守界
\[
 |W_{q_1,q_2,d}|
 \ll H P\left(1+(C/P)^{1/4}+C^{1/2}/P\right)N^{o(1)}.
\tag{1}
\]
这里保留了 physical (q,h) 的真实 atom 包络，但没有假装不同 packets 的 signs 可以相加抵消。

最坏的合法 conductor 层有 (C\asymp N)，因为 (C_0\le R^2G^2=N)。于是 (1) 至多为
\[
 H P (N/P)^{1/4}N^{o(1)}.
\]
物理 ordered packet 数为 (Q^2=N^{1+o(1)})。逐 packet 求和后再代入 U1 的 exact recovery factor，得到
\[
 |T|\ll
 \left(\frac{P}{H^2}Q^2HP(N/P)^{1/4}\right)^{1/2}N^{o(1)}
 =QP H^{-1/2}(N/P)^{1/8}N^{o(1)}.
\tag{2}
\]
以 (P=N^\beta,H=N^{\beta-1/2},Q=N^{1/2}) 写成指数，(2) 为
\[
 N^{\,7/8+3\beta/8+o(1)},
\]
在整个目标带均大于 (N)（闭端点附近约为 (N^{1.09375+o(1)})）。即使删除 conductor 因子 ((N/P)^{1/8})，剩余 (QP H^{-1/2}=N^{3/4+\beta/2}) 仍在 (\beta>1/2) 时超出 (N)。

这说明 2204.05038 的 Type-II 节省在固定 packet 上没有转化成 U1 所需的 (Q^{-1}) 级 physical cross-modulus 节省。普通逐 packet 三角恢复不够；把 packets 先合并则必须有论文中没有的 varying-(C)、signed covariance 定理。

## 4. 没有被定理覆盖的部分

Theorem 2.6 的素模 arbitrary-set 版本不能替代上述 composite-modulus packet：它要求单一固定素数 (p)，而这里 (C_{\rm eff}) 同时含两个 giant primes 和 residual lcm，并随 packet 变化。把 residual 相位先拆掉再用 Theorem 2.2 会重新引入 (L=[r_1,r_2]) 个 residue classes，且失去 atom signs；这不是已证明的改进。

因此本轮的准确结论是：

- **已证明接口事实**：KSWX Theorem 2.4 可在固定 ((q_1,q_2,d)) 后作用于 U1 的一包，且 (m=\Delta/s) 的 interval zero-padding 与 unit 条件合法；
- **已证明强度障碍**：其逐 packet 上界经 (Q^2) physical 恢复仍为超临界，不能关闭 U1；
- **仍开放**：需要保留不同 packets 的 (q)-dependent signs，直接得到
\[
 |\mathcal C_{\rm crit}|\ll PN H^{-2\theta+o(1)}
\]
的 varying-conductor signed theorem。二元哥德巴赫猜想仍为 OPEN。

## 来源

- [arXiv:2204.05038v5](https://arxiv.org/abs/2204.05038v5)
- 项目保存源：`literature/kerr_shparlinski_wu_xi_2204.05038_src/BilinSumKloost.tex`，Theorem 2.4 约 774–788 行，Theorem 2.2 约 832–840 行。
