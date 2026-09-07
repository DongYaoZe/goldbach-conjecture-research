# U78 — (d=1) 层的 exact CRT side factorization

日期：2026-09-07。数学状态：**PROVED STRUCTURAL REDUCTION / SIGNED COVARIANCE STILL OPEN**。

本结果继续 U77，只处理一个足以承载 full-mass obstruction 的 primitive 子族

\[
 (r_1,r_2)=1,
 \qquad (N,r_1r_2)=1,
 \qquad \pi_1\nepi_2,
 \qquad d=(E,r_1r_2)=1,
\tag{78.1}
\]

其中

\[
 E=r_2\pi_2h_1-r_1\pi_1h_2,
 \qquad L=r_1r_2\pi_1\pi_2.
\tag{78.2}
\]

## 1. 四个 CRT 局部因子

对 ((n,L)=1)，原始 cross-kernel 的相位是

\[
 e_L(N E\bar n).
\tag{78.3}
\]

按 (r_1,r_2,pi_1,pi_2) 做 CRT。因为

\[
\begin{array}{c|c}
\text{模数}& E \pmod{\text{模数}}\\ \hline
r_1&r_2\pi_2h_1\\
r_2&-r_1\pi_1h_2\\
\pi_1&r_2\pi_2h_1\\
\pi_2&-r_1\pi_1h_2,
\end{array}
\]

并且 CRT 权为 ((L/m)^{-1}pmod m)，逐项约去相同因子后得到

\[
\boxed{
\begin{aligned}
e_L(N E\bar n)={}&
 e_{r_1}\!\left(Nh_1\overline{\pi_1n}\right)
 e_{r_2}\!\left(-Nh_2\overline{\pi_2n}\right)\\
&\times e_{\pi_1}\!\left(Nh_1\overline{r_1n}\right)
 e_{\pi_2}\!\left(-Nh_2\overline{r_2n}\right).
\end{aligned}}
\tag{78.4}
\]

这里每个逆元均在对应模数的单位群中取。

定义单边 physical phase

\[
 \Phi_{r,\pi,h}(n):=e_{r\pi}(Nh\bar n).
\tag{78.5}
\]

再次用 CRT，(78.4) 等价于更紧凑的恒等式

\[
\boxed{
 e_L(N E\bar n)=
 \Phi_{r_1,\pi_1,h_1}(n)\,
 \overline{\Phi_{r_2,\pi_2,h_2}(n)}.
}
\tag{78.6}
\]

这不是估计，而是原始 one-count 相位的精确重组。

## 2. (d=1) 指示器的唯一耦合点

在 (78.6) 中，四个局部相位已经按两条 physical side 完全分离。大 conductor
层的 exact (d=1) 条件只剩下

\[
 1_{(E,r_1r_2)=1}
 =
 \sum_{s\mid r_1r_2\atop s\mid E}\mu(s).
\tag{78.7}
\]

因此其二次型可以精确写成

\[
\mathcal C_{d=1}
 =
 \sum_n\Lambda(n)
 \sum_{\lambda_1,\lambda_2}
 \omega(\lambda_1,\lambda_2)
 1_{(E(\lambda_1,\lambda_2),r_1r_2)=1}
 \Phi_{\lambda_1}(n)\overline{\Phi_{\lambda_2}(n)},
\tag{78.8}
\]

其中 (lambda=(r,pi,h))，(omega) 保留真实 one-count、Möbius、Poisson 和 taper 系数。

展开 (78.7) 后，(s=1) 项是未删 physical Gram kernel；(s>1) 项才带来
\(s\mid E\) 的 giant-prime 同余约束。这正好解释 U77 的账本：小 (C_r)
删除控制了部分 (s>1) 修正，却不能给 (s=1) 项提供 residual-lcm 倒数。

若暂时假设 (omega(lambda_1,lambda_2)=a_{lambda_1}\overline{a_{lambda_2}}) 且去掉
(78.7)，则 (78.8) 精确变成

\[
 \sum_n\Lambda(n)\left|\sum_\lambda a_\lambda\Phi_\lambda(n)\right|^2,
\tag{78.9}
\]

是正的 Gram 能量。故仅凭 CRT 局部非主性或 conductor 大小，不能产生所需的符号抵消；必须使用实际 joint coefficient (omega) 与 (78.7) 的跨 side 相关。

## 3. 与 (d=1) full-mass 子族的连接

U77 构造的互素七素因子 residual 子族满足 (L_1=r_1r_2\asymp R^2=H^4)，并且有一个固定比例的

\[
 (E,r_1r_2)=1
\tag{78.10}
\]

状态。因此 (78.8) 的 (s=1) 项不是稀疏尾部，而是大 conductor 层的 generic 起点。
对这一子族，

\[
 L=L_1\pi_1\pi_2\asymp R^2G^2=Q^2=N
\tag{78.11}
\]

在量级上达到 target-sized conductor，而 hard-prime 区间只有 (P=N^\beta<N^{1/2})。所以对单个 side pair，现有长度界仍是

\[
 \left|\sum_{n\asymp P}\Lambda(n)e_L(NE\bar n)\right|\le P N^{o(1)};
\tag{78.12}
\]

需要的 (H^{-2\theta}) 只能来自 (78.8) 的 joint signed covariance，不能来自单个 reciprocal-prime sum 的 conductor estimate。

## 4. 精确的下一定理接口

在已支付 U4、U72、U76 小 conductor 和 U77 方法障碍后，一个足够的最小命题是：对真实系数 (omega)，在 (78.1)–(78.10) 的 (s=1) 主层证明某个固定 (	heta>0)

\[
\boxed{
\left|
 \sum_{n\asymp P}\Lambda(n)
 \sum_{\lambda_1,\lambda_2}^{d=1}
 \omega(\lambda_1,\lambda_2)
 \Phi_{\lambda_1}(n)\overline{\Phi_{\lambda_2}(n)}
\right|
 \ll PNH^{-2\theta}N^{o(1)}.
}
\tag{78.13}
\]

这里不能把 (omega) 替换为任意 bounded matrix，也不能先取其绝对值；U73 的 surviving-column 行范数下界排除了 coefficient-uniform 的 Kloosterman 算子替代品。

U78 没有证明 (78.13)，但把大 (C_r) 核心的 residual/giant 相位压缩为两条明确 physical reciprocal sides，并证明唯一未分离结构是 (s\mid E) 的 arithmetic coupling。

二元哥德巴赫猜想仍未证明。

