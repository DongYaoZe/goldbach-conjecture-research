# U18 — Baier 稀疏大筛在固定残差类上的失效审计

日期：2026-09-07。状态：**proved obstruction to direct application; cross-class route remains open**。

## 1. 容易产生的候选路线

U8 固定 \(r\asymp R=H^2\) 和 \(s\pmod r\)，只对
\[
\mathcal S_{r,s}:=\{\pi\in(G,2G]:\pi\mathrm{prime},\ \pi\equiv s\pmod r\}
\]
求素模字符二次矩。其基数满足
\[
S_{r,s}:=|\mathcal S_{r,s}|
\ll \frac{G}{\varphi(r)\log(G/r)}N^{o(1)}.
\]
Baier, *The large sieve with sparse sets of moduli*, Theorem 2，看起来可能把一般的 \(G^2\) 项替换为含 \(G S_{r,s}\) 的项。但该定理不是“只要模数少就自动有益”；它要求集合在所有短算术进程中满足条件 (5)--(7)。

## 2. 在关键进程上的精确检验

用 Baier 的符号，取区间宽度 \(Q\asymp G\)、长度参数 \(N_B\asymp P\)，并在条件 (5) 中取
\[
 t=1,\qquad k=r,\qquad l=s.
\]
由于 \(r\ll\sqrt P\) 整个条带成立，Baier Theorem 2 所要求的长度范围
\[
 kQ/\sqrt{N_B}\le u\le Q
\]
允许取 \(u\asymp G\)。此时整个固定残差类都落在一个单一的 \(k=r\) 类中：
\[
 A_1(G,r,s)=S_{r,s}.
\]
而 Baier 条件 (5) 的均匀部分只有
\[
1+\frac{S_{r,s}/r}{G}u
\asymp 1+\frac{S_{r,s}}r.
\]
因此，对该唯一非空残差类，其权重必须满足
\[
\delta_1(r,s)\gg
\frac{S_{r,s}}{1+S_{r,s}/r}.
\tag{U18.1}
\]
条件 (6) 只允许把这份权重集中在一个类上；它不能把 (U18.1) 的大小变成次幂量。

## 3. (U18.1) 的固定幂大小

在本条带
\[
r=N^{2\beta-1+o(1)},qquad
G/r=N^{5/2-4\beta+o(1)},qquad
9/16<\beta<7/12.
\]
因此
\[
S_{r,s}=N^{5/2-4\beta+o(1)},
\]
忽略固定的 \(\varphi(r)/r\) 与对数因子。更精确地，(U18.1) 给出
\[
\delta_1(r,s)\gg
\min\{r,S_{r,s}\},N^{-o(1)}
=N^{\min(2\beta-1,\,5/2-4\beta)-o(1)}.
\tag{U18.2}
\]
两指数在 \(\beta=7/12\) 才相交，故在当前条带内始终是固定正幂；在下端约为 \(N^{1/8-o(1)}\)，在上端约为 \(N^{1/6-o(1)}\)。所以 Baier 条件 (7) 的参数 \(X\) 至少是固定正幂，不能取 \(N^{o(1)}\) 或仅对数大小。

一个更直接的端点检验是：若 \(S_{r,s}/r\gg1\)，则 (U18.1) 要求 \(\delta_1(r,s)\gg r\)；若 \(S_{r,s}/r\ll1\)，则要求 \(\delta_1(r,s)\gg S_{r,s}\)。两种情形都留下固定幂。

## 4. 对 U8 目标的影响

Baier Theorem 2 的形式
\[
\bigl(P+G X(\sqrt P+S_{r,s})\bigr)\sum|c_n|^2
\]
在这里若强行取合法的 \(X\) 为 (U18.2) 的大小，就产生至少一个固定幂的 \(GX\sqrt P\) 项，远大于目标中需要的
\[
P+G^2/r.
\]
因此不能从该定理推出 U8.6 的
\[
\sum_{\pi\equiv s(r)}\sum_{\chi\ne\chi_0}
\left|\sum_{n\asymp P}c_{r,s,h}(n)\chi(n)\right|^2
\ll P(P+G^2/r)N^{o(1)}.
\]
这不是常数或对数优化问题，而是固定残差类在进程模 \(k=r\) 上的真实集中。

## 5. 不能用“先对所有 \(s\) 合并”绕过

若先把所有 \(s\pmod r\) 的模数合并为全部 giant primes，再应用 Baier，则 (U18.1) 的单类集中消失，但 U8 的系数 \(a_{r\pi,h}\) 和 residual phase 依赖 \(s=\pi\pmod r\)。重新按 \(s\) 分解时，必须恢复这些联合系数和 Gauss phases；这正是 U9--U15 的 signed cross-class covariance，而不是 Baier Theorem 2 的正二次矩。故“先合并再丢掉残差依赖”不合法。

## 6. 结论

U18 严格排除了把 Baier 稀疏大筛直接套到每个固定 \(\pi\equiv s\pmod r\) 类、并据此获得 \(G^2/r\) 节省的路线。模数数量的稀疏性本身不够；关键坏进程 \(k=r\) 恰好编码了固定残差类的集中。任何成功的 sparse-modulus theorem 必须同时平均多个 \(s\) 并保留物理联合系数、Gauss phases 与 giant-prime signs。二元哥德巴赫猜想仍为 OPEN。





