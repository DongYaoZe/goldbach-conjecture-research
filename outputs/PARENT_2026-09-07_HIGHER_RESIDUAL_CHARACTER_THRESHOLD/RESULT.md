# U82 — 提高 residual character conductor 阈值

日期：2026-09-07。数学状态：**PROVED PARAMETER OPTIMIZATION / HIGH-CONDUCTOR CORE OPEN**。

U81 给出一般估计

\[
 |T_{\operatorname{cond}(\chi)\le H^\eta}|
 \ll NH^{-1+3\eta/4+o(1)}
 \qquad (0<\eta<4/3).
\tag{82.1}
\]

本结果选择一个与大 conductor 剩余范围兼容的更高阈值。

## 1. 参数选择

取 U76 的小-conductor cutoff 为

\[
 X=H^{3/2},
\tag{82.2}
\]

即在剩余层中

\[
 C_r>H^{3/2}.
\tag{82.3}
\]

取低 residual-character conductor 阈值

\[
 Y=H^{6/5}.
\tag{82.4}
\]

因为 (Y<X)，低 character conductor 分层完全落在上述剩余 conductor 的单位群上；U81 的 Gauss 系数估计不需要任何额外边界项。

## 2. 恢复指数

由 U81，

\[
 |T_{\operatorname{cond}(\chi)\le H^{6/5}}|
 \ll
 \frac NH H^{(6/5)(3/4)+o(1)}
 =NH^{-1/10+o(1)}.
\tag{82.5}
\]

另一方面，U76 对 (C_r\le H^{3/2}) 给出

\[
 |T_{C_r\le H^{3/2}}|
 \ll NH^{-1/4+o(1)}.
\tag{82.6}
\]

故在固定幂预算内，可以同时要求

\[
 \boxed{
 C_r>H^{3/2},
 \qquad
 \operatorname{cond}(\chi)>H^{6/5},
 \qquad
 (t,\pi_1\pi_2)=1,
 \qquad C_r\nmid t.
 }
\tag{82.7}
\]

低 conductor 删除的总误差为 (NH^{-1/10+o(1)})，仍是固定幂小量。

## 3. 不能继续把阈值推到 (H^{4/3})

U81 的恢复界为 (NH^{-1+3\eta/4})。当 (eta=4/3) 时它只回到 (N^{1+o(1)})，因此单靠低-conductor Gauss 系数的 (L^1) 包络不能把阈值继续推过 (H^{4/3})。

这不是高 conductor 协方差的估计；剩余 character family 的 Parseval 能量仍可为满阶。它只是把未闭合接口收缩到 (82.7)。

二元哥德巴赫猜想仍未证明。

