# U28 — 新版 Blomer–Pascadi 定理的接口审计

日期：2026-09-07。状态：**proved non-applicability at the physical completion interface**。

## 1. 目标相位与论文定理的差别

U1/ U23 的 Type-II 相位是
\[
 e_q(A\overline{mn}),\qquad A=Nh.
\]
Blomer–Pascadi 的一般定理处理的是
\[
 \sum_{m\sim M}\sum_{t\sim N_1}\alpha_m\beta_t S(am,t;q),
\]
其中
\[
 S(am,t;q)=\sum_{x\bmod q}^{*}e_q(amx+t\bar x)
\]
是带有额外完整 \(x\)-求和的 Kloosterman 和。不存在把
\(e_q(A\overline{mn})\) 直接代入 \(S(am,t;q)\) 的恒等式。

唯一合法的连接仍是 U19 的有限 Fourier 完成
\[
 \sum_n\Lambda(n)e_q(A\bar n)
 =q^{-1}\sum_{t\bmod q}F_q(t)S(A,-t;q),
\]
其中 \(F_q(t)\) 依赖于该固定 \(q\)，并包含固定目标的 prime-support 数据。因而不能把 \(F_q\) 当成跨模数的公共序列。

## 2. 一般不等长定理的精确代入

令 \(c=q\asymp Q\)，完成后的两个长度取
\[
 M=H,\qquad N_1=q.
\]
U19 的范数账本给出
\[
 \|\alpha\|_2\ll H^{1/2}N^{o(1)},\qquad
 \|F_q/q\|_2\ll Pq^{-1}N^{o(1)}.
\]
因此新版一般定理只会给固定 \(q\) 的
\[
 |U_q|\ll P H^{-1/2}\,\mathcal H(H,q,q)\,N^{o(1)},
\]
其中论文中的
\[
\begin{aligned}
\mathcal H(M,N,c)
={}&
 \frac{M^{1/8}((c+MN)(c+N^2))^{1/16}}{c^{1/4}}
 \min(c/M,c^{1/2})^{1/16}\\
&+\left(\frac{N^2}{c^2}
 +\frac{N^{1/2}M(c+N^2)}{c^{5/2}}\right)^{1/16}\\
&+\frac{M^{1/3}+N^{1/3}}{c^{1/5}}
 +\frac{M^{1/2}N^{1/6}+M^{1/6}N^{1/2}}{c^{7/18}}
 +\frac{M^{1/15}+N^{1/15}}{c^{1/15}} .
\end{aligned}
\]

代入 \(M=H\)、\(N=c=Q\)，得到各项的主尺度
\[
 H^{3/16}Q^{-1/32},\quad H^{1/16},\quad
 Q^{2/15},\quad H^{1/6}Q^{1/9},\quad 1.
\]
其中
\[
 Q^{2/15}=N^{1/15},\qquad
 H^{1/6}Q^{1/9}=N^{\beta/6-1/36},
\]
在整个 \(9/16<\beta<7/12\) 条带内都是正幂增长。因此新版定理在该不等长端点不但没有固定幂节省，反而给出一个 \(N^{1/15+o(1)}\) 级的放大因子。

## 3. 恢复物理模数后的结论

固定 \(q\) 的合法上界变成
\[
 |U_q|\ll P H^{-1/2}N^{1/15+o(1)}
\]
（取上述 \(\mathcal H\) 的最大项）。恢复 \(Q\asymp N^{1/2}\) 个物理 one-count 模数后至少回到
\[
 QPH^{-1/2}N^{1/15}
 =NH^{1/2}N^{1/15+o(1)},
\]
严格劣于 U19 的中性尺度。对 \(q\)-依赖的 \(F_q(t)\) 先取 Cauchy 或绝对值也不能恢复 fixed-target signed cancellation。

## 4. 结论

新版 Blomer–Pascadi 结果是强的平衡 Kloosterman 双线性定理，但其合法接口与当前 reciprocal Type-II 包不匹配。它不能删除 Baker 的 \(K^4\) 分支，也不能提供 U27 所需的四线 signed cancellation。二元哥德巴赫猜想仍为 **OPEN**。

