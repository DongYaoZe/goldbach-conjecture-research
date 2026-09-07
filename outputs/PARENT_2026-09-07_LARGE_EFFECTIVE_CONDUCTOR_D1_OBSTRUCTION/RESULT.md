# U77 — large effective conductor: the (d=1) envelope obstruction

日期：2026-09-07。数学状态：**PROVED METHOD OBSTRUCTION / SIGNED COVARIANCE STILL OPEN**。

本结果审计 U76 能否把小 conductor 求和直接延伸到
(C_r>H^{2-delta})。结论是不能。大层中已经存在

\[
 d:=L_1/C_r=1,
 \qquad C_r=L_1,
\tag{77.1}
\]

这一 generic 子层；此时 (d\mid E) 不再给 giant-prime 同余约束，
所以 U72/U76 的绝对值账本恢复出 full residual-pair mass。

## 1. U76 计数式的精确分解

U76 对固定 residual pair、固定 (c=C_r) 给出的必要条件上界为

\[
 \mathfrak M(c;r_1,r_2)
 \ll G^2H^2\frac{c}{L_1}\tau(L_1/c).
\tag{77.2}
\]

置 (d=L_1/c)。对所有 (c\mid L_1) 求和时，因而得到

\[
 \sum_{c\mid L_1}\mathfrak M(c;r_1,r_2)
 \ll G^2H^2
 \sum_{d\mid L_1}\frac{\tau(d)}d
 \ll G^2H^2N^{o(1)}.
\tag{77.3}
\]

这里没有 (1/L_1) 留下。只有在 (c\le X) 时才能写

\[
 \frac c{L_1}\tau(L_1/c)\le X\frac{\tau(L_1/c)}{L_1}
\tag{77.4}
\]

并调用 residual lcm harmonic bound

\[
 \sum_{r_1,r_2}\frac1{L_1}\ll N^{o(1)}.
\tag{77.5}
\]

这正是 U76 的小 conductor deletion；(77.5) 不能用于 (77.3)。

## 2. (d=1) 使损失达到全 residual-pair 规模

当 (d=1) 时，(77.2) 变成

\[
 \mathfrak M(L_1;r_1,r_2)\ll G^2H^2.
\tag{77.6}
\]

这不是计数式的偶然松弛。取 (g=(r_1,r_2)=1)，并让每个 (r_i)
由七个互不相同、大小约为 (R^{1/7}) 的素数组成；再取

\[
 |h_i|\asymp H,\qquad \pi_i\asymp G,\qquad \pi_1\ne\pi_2.
\]

在这族中 (L_1=r_1r_2\asymp R^2)。对固定 (r_1,r_2,h_1,h_2,pi_1)，
每个 (p\mid r_1r_2) 至多排除一个 (pi_2\pmod p) 的类（退化的
系数零情形只增加一个 (O(1/p)) 的 (h_i)-类）。由于

\[
 \sum_{p\mid r_1r_2}\frac1p\ll R^{-1/7}N^{o(1)},
\tag{77.7}
\]

联合删去这些类后，仍有一个 (1-o(1)) 比例满足

\[
 (E,L_1)=1,
 \qquad E=b\pi_2h_1-a\pi_1h_2.
\tag{77.8}
\]

因此 (C_r=L_1\asymp R^2=H^4) 的 (d=1) 状态在一个
polylogarithmic 因子内拥有

\[
 \#\{(r_1,r_2,\pi_1,\pi_2,h_1,h_2)\}_{d=1}
 \gg R^2G^2H^2N^{-o(1)}
 =NH^2N^{-o(1)}.
\tag{77.9}
\]

这里仅用了允许的 residual 支撑、giant-prime 区间和 material taper 的
一个固定比例子区间；没有对目标 (N) 平均。

## 3. 对 A016 恢复账本的含义

若对这一 generic 层只使用 U76 的固定 packet 长度界 (P N^{o(1)})，
则其二次型绝对包络为

\[
 |\mathcal C_{d=1}|_{\rm abs}
 \ll P R^2G^2H^2N^{o(1)}
 =PNH^2N^{o(1)}.
\tag{77.10}
\]

这比 A016 所需的

\[
 PN H^{-2\theta}
\tag{77.11}
\]

多出 (H^{2+2\theta})。故单纯改进除数函数、扩大 U76 的
(c)-求和范围，或对每个 packet 使用长度 (P) 的三角不等式，都不可能
关闭大 (C_r) 层。

式 (77.10) 是**方法包络**，不是说真实 signed quadratic form 必然达到该
大小；真实 physical signs、Kloosterman 相位和 varying conductor 的联合
抵消仍可能降低它。它精确说明必须在 (d=1)（以及 (d) 很小）层证明
新的 coefficient-specific signed covariance。

## 4. 收缩后的下一命题

在已经删除的层之外，最小未闭合接口可进一步写成

\[
 C_r=L_1/d>H^{2-\delta},
 \qquad d\le L_1/H^{2-\delta},
 \qquad C_r\nmid t,
 \qquad (t,\pi_1\pi_2)=1,
\tag{77.12}
\]

其中 (d=1) 是 full-mass 起点。所需估计仍是保留
one-count、Möbius、Poisson、(h)-taper 和固定目标 (N) 的
aggregate signed covariance；任何 coefficient-uniform 的 Kloosterman
算子界都被 U73 的行范数下界排除。

二元哥德巴赫猜想仍未证明。

