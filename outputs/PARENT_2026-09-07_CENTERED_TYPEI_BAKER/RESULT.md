# U23 — 中心化核的零周期与 Baker Type-I 删除

日期：2026-09-07。状态：**proved unit-numerator Type-I component; Type-II obstruction remains open; Goldbach remains open**。

## 1. 设置

沿用 U1 的物理尺度
\[
P=N^\beta,\quad Q=N^{1/2},\quad H=P/Q,
\quad R=H^2,quad G=Q/R,
\quad \frac9{16}<\beta<\frac7{12}.
\]
物理模数为 (q=r\pi\asymp Q)，其中 (r\asymp R) 为 residual，
(pi\asymp G) 为 giant prime。只处理单位分支
\[
(Nh,q)=1.
\tag{U23.1}
\]
非单位 (h) 的精确降模仍按 U19 的 divisor-stratum 账本处理，本文件不把该层误标为已关闭。

定义 giant-prime-centered 单位核
\[
K_{q,h}(x):=e_q(Nh\bar x)
 +\frac1{\pi-1}e_r(Nh\bar\pi\bar x),
\qquad (x,q)=1.
\tag{U23.2}
\]
这正是 U1 中删除 giant-prime principal sector 后的局部核。

## 2. 完整单位周期严格为零

令 (A=Nh)。由 CRT 与 Ramanujan 和（这里不要求 (r) 平方自由）
\[
\sum_{x\bmod q}^{*}e_q(A\bar x)=c_r(A)c_\pi(A),
\]
以及单位条件 ((A,q)=1)，有
\[
c_r(A)=\mu(r),\qquad c_\pi(A)=-1,
\qquad
\sum_{x\bmod q}^{*}e_q(A\bar x)=-\mu(r).
\]
第二项满足
\[
\frac1{\pi-1}\sum_{x\bmod q}^{*}e_r(A\bar\pi\bar x)
=c_r(A)=\mu(r).
\]
因此即使 \(\mu(r)=0\)，两项也分别为零；一般情形下它们相消，故精确地
\[
\boxed{\sum_{x\bmod q}^{*}K_{q,h}(x)=0.}
\tag{U23.3}
\]
对任何 ((m,q)=1)，置 (x=mn) 仍有
\[
\sum_{n\bmod q}^{*}K_{q,h}(mn)=0.
\tag{U23.4}
\]
这一步使用了中心化的符号；对未中心化的 (e_q(A\bar x)) 单独求和，主项为 (1)，不能得到 (U23.3)。

## 3. 不完整周期的平方根界

对任意整数区间 (J)，在 (U23.1) 下有
\[
\boxed{
\sup_J\left|\sum_{x\in J\atop (x,q)=1}K_{q,h}(x)\right|
\ll q^{1/2}N^{o(1)}.
}
\tag{U23.5}
\]

证明如下。由 (U23.3)，任意完整 (q)-周期可删除，只需估计长度小于 (q) 的尾段。第一项用有限 Fourier 完成
\[
\sum_{x\in J}^{*}e_q(A\bar x)
=\frac1q\sum_{t\bmod q}\widehat{1_J}(t)S(A,t;q).
\]
因为 ((A,q)=1)，Weil 界给
\[
|S(A,t;q)|\ll \tau(q)\sqrt q,
\]
而
\[
q^{-1}\sum_{t\bmod q}|\widehat{1_J}(t)|\ll\log(2q).
\]
因此第一项为 (O(q^{1/2}\log q))。第二项的模数是 (r)，同样完成后再乘 ((\pi-1)^{-1})；若尾段跨越若干完整 (r)-周期，其完整周期质量为 (c_r(A)=\mu(r))，总贡献至多 (O(1))，不完整尾段至多 (O(r^{1/2}\log r/\pi))。由于 (\pi>r) 且 (q=r\pi)，它被 (O(q^{1/2}\log q)) 吸收。于是得 (U23.5)。

若只知道 ((A,r)=g>1) 而 (\pi\nmid A)，则需先把 r-相位精确降到 r/g；得到的界依赖于降模层的 gcd 因子。这解释了为什么本文件先固定单位层。

## 4. Type-I 组件的固定幂删除

对 (Lambda) 使用 Heath–Brown 分解。每个 Type-I 块可写成
\[
\sum_{m\le M}\alpha_m
\sum_{n\in I_m}K_{q,h}(mn)W(m,n),
\qquad M\le P^{1/3},
\tag{U23.6}
\]
其中 (|\alpha_m|\le P^{o(1)})，(W) 是固定阶有界变差的对数/平滑权；((m,q)>1) 的项因单位筛选直接为零。由 (U23.5) 与 Abel 分部，内层满足
\[
\left|\sum_{n\in I_m}K_{q,h}(mn)W(m,n)\right|
\ll q^{1/2}N^{o(1)}.
\tag{U23.7}
\]

物理 atom 满足 (|a_{q,h}|ll w(|h|/H)N^{o(1)})，故
\[
\begin{aligned}
|T_I^{(1)}|
&\ll \frac1H\sum_{q\in\mathcal Q}\sum_h |a_{q,h}|
\sum_{m\le M}P^{o(1)}q^{1/2}N^{o(1)}\\
&\ll M Q^{3/2}N^{o(1)}.
\end{aligned}
\tag{U23.8}
\]
这里 (#\mathcal Q\ll RG=Q\,N^{o(1)})，而 (H^{-1}\sum_h w(|h|/H)\ll1)。
将 (M\le P^{1/3}) 代入，得到
\[
\boxed{
|T_I^{(1)}|\ll N^{3/4+\beta/3+o(1)}
\le N^{17/18+o(1)}.
}
\tag{U23.9}
\]
因此在整个严格条带内，中心化后的单位层 Type-I 组件有至少 (N^{1/18-o(1)}) 的固定幂余量。这一结论保留了 fixed target、physical (q=r\pi) 和 atom signs；没有平均 (N)。

## 5. Type-II 的合法 Baker 账本

对单位层的第一项 (e_q(Nh\bar n))，Heath–Brown Type-II 块有
\[
m\sim M_0,quad n\sim N_0,quad M_0N_0\asymp P,quad
P^{1/2}\ll N_0\ll P^{2/3}.
\]
因为 (eta<7/12<3/4)，
\[
M_0,N_0\le P^{2/3}<Q.
\tag{U23.10}
\]
所以 Baker 2012 的 Lemmas 9--11（来源：`outputs/G206/sources/baker_2012.txt`）的长度条件对物理模数 (q\asymp Q) 合法；Lemma 9 的证明不要求 (q) 为素数。

对每个 (h)，物理系数只需由 Baker 定理的 (max_{(a,q)=1}) 吸收，再用 (H^{-1}\sum_h w\ll1)。因此
\[
\boxed{
T_{II,q\text{-phase}}^{(1)}
\ll
Q^{9/8}P^{3/4}+QP^{11/12}\quad (N^{o(1)}).
}
\tag{U23.11}
\]
第一项的 (N)-指数为
\[
\frac9{16}+\frac{3\beta}{4}<1,
\]
但第二项指数为
\[
\frac12+\frac{11\beta}{12}>1
\quad\text{throughout }\beta>\frac9{16}.
\tag{U23.12}
\]

中心化补偿项（模 (r) 的第二项）带有 ((\pi-1)^{-1})。直接取绝对值，其物理恢复规模至多
\[
\frac QG\,P=RP=N^{3\beta-1+o(1)}<N^{3/4+o(1)},
\tag{U23.13}
\]
所以它不会重新打开 Type-I/II 的主要缺口。

## 6. 新的精确剩余缺口

U23 已证明：

1. 中心化单位核的完整 (q)-周期严格为零；
2. 单位层所有 Type-I 块均为 (N^{17/18+o(1)})；
3. 单位层 Type-II 的第一 Baker 项也有固定幂余量；
4. giant-prime 补偿项本身为 (N^{3\beta-1+o(1)})。

唯一仍可能超临界的是
\[
\boxed{QP^{11/12}=N^{1/2+11\beta/12+o(1)}.}
\tag{U23.14}
\]
要把它压到 (N H^{-\theta})，至少需要一个保留 (pi)-中心化与 (q=r\pi) 结构的 Type-II signed-energy saving。仅把 Baker 的 (QP^{11/12}) 代入 U1，不能宣称证明；非单位 (h) 层也尚未在本文件中关闭。

相对于 (U23.14)，在当前 (eta) 条带中需要的额外相对幂至少是
\[
P^{-\delta_\beta},qquad
\delta_\beta=\frac{11}{12}-\frac1{2\beta}
\in\left(\frac1{36},\frac5{84}\right).
\tag{U23.15}
\]
这给出了比 U21 的一般 (H^{-1-\eta}) 方差更具体的 Type-II 后继目标。

## 7. 结论

U23 是一个新的已证组件，而非哥德巴赫证明：中心化删除了 Type-I 的完整周期主项，使该部分获得固定幂删除；Baker Type-II 把剩余单位层压缩到单一 (QP^{11/12}) 超临界项。真正的开放问题现在是对该项建立带 giant-prime-centered signed energy 的固定幂估计，并同时处理非单位 (h) 层。二元哥德巴赫猜想仍为 OPEN。



