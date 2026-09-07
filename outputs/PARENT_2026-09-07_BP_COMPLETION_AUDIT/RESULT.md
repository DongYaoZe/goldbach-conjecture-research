# U19 — Blomer–Pascadi 不等长 Kloosterman 完成对 U1 的精确账本

日期：2026-09-07。状态：**proved fixed-modulus partial bound; varying-q restoration is neutral; closure open**。

## 1. 完成恒等式

固定物理模数 (q\asymp Q=N^{1/2})，固定 (h\asymp H=N^{\beta-1/2})，定义
\[
F_q(t):=\sum_{n\in I_P}\Lambda(n)1_{(n,q)=1}e_q(-tn),
\qquad P=N^\beta.
\]
有限 Fourier 反演给出精确恒等式（符号约定只改变 (t) 的正负）
\[
\sum_{n\in I_P}\Lambda(n)1_{(n,q)=1}e_q(Nh\bar n)
=\frac1q\sum_{t\pmod q}F_q(t)S(Nh,-t;q),
\tag{U19.1}
\]
其中
\[
S(a,b;q)=\sum_{x\pmod q}^{*}e_q(ax+b\bar x)
\]
是完整 Kloosterman 和。对材料系数 (c_h)，U1 的固定-q 局部项成为
\[
U_q=\frac1{Hq}\sum_{h\asymp H}\sum_{t\pmod q}c_hF_q(t)S(Nh,-t;q).
\tag{U19.2}
\]
这一步保留了真实的 (h) 平均，但把 prime support 全部转移到了依赖 (q) 的 Fourier 数组 (F_q(t))。

## 2. Theorem 5.7 的合法代入

Blomer–Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, Theorem 5.7 对固定 (q)、长度 (M,N_1\le q) 给出
\[
\sum_{m\in I}\sum_{t\in J}\alpha_m\beta_tS(am,t;q)
\ll \|\alpha\|_2\|\beta\|_2q^{1+o(1)}
\left(
\frac{(MN_1)^{1/2}}{q^{3/4}}+
\frac{N_1^{1/2}}{q^{1/2}}+
\frac{M^{1/2}}{q^{1/4}}
\right).
\tag{U19.3}
\]
在 (U19.2) 中取
\[
M=H,qquad N_1=q,qquad \alpha_h=c_h,qquad \beta_t=F_q(t)/q.
\]
因为 (H<Q\asymp q) 整个条带成立，定理的长度条件合法。括号内为
\[
\frac{H^{1/2}q^{1/2}}{q^{3/4}}+
1+
\frac{H^{1/2}}{q^{1/4}}
=1+O(H^{1/2}q^{-1/4})\asymp1.
\tag{U19.4}
\]
因此该定理在此不等长端点只给固定模数的主尺度 (q^{1+o(1)})，没有 (q) 的固定幂节省。

## 3. Fourier 系数的可验证范数

按模 (q) 的有限 Parseval，结合 Cauchy 分配到 residue classes，
\[
\begin{aligned}
\sum_{t\pmod q}|F_q(t)|^2
&=q\sum_{a\pmod q}
\left|\sum_{\substack{n\in I_P\\n\equiv a(q)}}\Lambda(n)\right|^2\\
&\le q\left(\frac Pq+1\right)
\sum_{n\in I_P}\Lambda(n)^2
\ll P^2N^{o(1)},
\end{aligned}
\tag{U19.5}
\]
因为 (P>q) 且 (sum\Lambda(n)^2\ll P\log P)。所以
\[
\|\beta\|_2=q^{-1}\|F_q\|_2\ll Pq^{-1}N^{o(1)},
\qquad
\|\alpha\|_2\ll H^{1/2}N^{o(1)}.
\tag{U19.6}
\]
代回 (U19.2)--(U19.4)，得到固定 (q) 的合法上界
\[
\boxed{|U_q|\ll P H^{-1/2}N^{o(1)}.}
\tag{U19.7}
\]
这是一个真实的固定模数局部结果；它没有把 (F_q) 当成与 (q) 无关的序列。

## 4. 恢复物理 one-count 后的精确尺度

物理 packet 允许 (q\asymp Q) 的 (Q=N^{1/2}) 个 one-count 状态，且当前输入没有给出 (b_q) 与 (F_q(t)) 之间的相消关系。三角恢复，或对 (b_q) 作一次 Cauchy 后再用 (U19.7)，都给
\[
\sum_{q\asymp Q}|b_qU_q|
\ll QPH^{-1/2}N^{o(1)}.
\tag{U19.8}
\]
其 (N)-指数为
\[
\frac12+\beta-\frac12\left(\beta-\frac12\right)
=\boxed{\frac34+\frac\beta2}.
\tag{U19.9}
\]
而 U8 的全局 hybrid bound 正是
\[
NH^{1/2}=N^{3/4+\beta/2}.
\]
故完成恒等式加上 Blomer–Pascadi Theorem 5.7 没有改善现有全局幂次。

若试图把 (F_q(t)) 当作一个跨 (q) 的共同系数数组再应用 Theorem 5.7，则违反定理接口：(F_q) 明确依赖 (q)，并包含固定目标下的 prime-in-progressions 数据。若先取绝对值或先对 (q) 做 Cauchy，又正好得到 (U19.8)。

## 5. 结论与下一接口

U19 证明了一个局部正面事实：完整 Kloosterman 完成在固定 (q) 上可支付一个 (H^{-1/2}) 局部因子。但该收益完全被物理 (q)-family 的 one-count 恢复抵消。要得到 U1 所需的固定幂节省，必须有一个真正 varying-(q) 定理，能够同时处理
\[
q\mapsto F_q(t),\qquad b_q,\qquad c_h
\]
的联合结构；现有 Blomer–Pascadi 定理没有这个接口。二元哥德巴赫猜想仍为 OPEN。

## 6. 非单位目标层的降模核对

Theorem 5.7 的第一参数要求与模数互素，所以前述直接代入先在 ((N,q)=1) 层进行。对一般物理模数令
\[
g=(N,q),\qquad q=gq',\qquad N=gN'.
\]
在原有单位条件 ((n,q)=1) 下有精确恒等式
\[
e_q(Nh\bar n)=e_{q'}(N'h\bar n),
\qquad (N',q')=1.
\tag{U19.10}
\]
因此可在降模 (q') 上重复 (U19.1)--(U19.7)。本 U1 packet 中 (pi\mid N) 的中心化部分本来就由 (k_pi=0) 消失；剩余的 (g) 只来自 residual (r)，且 (g\mid r\ll H^2)。由于 (R<G) 且 (H<G) 在严格条带成立，降模后仍有 (H<q'\asymp Q/g)，而 (g) 的 divisor strata 只有 (N^{o(1)}) 个。

降模只减少模数长度和物理状态数，不增加 Fourier 范数；对每个 stratum 得到的上界不优于 (U19.7)，将所有 (g) 恢复后仍至多为 (U19.8)。所以 U19 的 neutral-scale 结论覆盖所有 gcd 层，但固定-q 正面估计本身必须按 (U19.10) 理解。



