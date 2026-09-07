# U60 — 固定残差同余类的 Farey 近碰撞障碍

日期：2026-09-07。状态：**proved obstruction to a generic sparse-large-sieve shortcut**。

U8.6 所需的局部目标是把固定 (r,s) 的素模字符二次矩中的 (G^2) 项降到 (G^2/r)。不能仅凭 (piequiv spmod r) 的模数稀疏性做到这一点。

取同一残差类中的两个不同素数 (p_1,p_2equiv spmod r)。由 ((p_1,p_2)=1)，取
\[
1le a<p_1,qquad a p_2equiv1pmod {p_1},qquad b=(a p_2-1)/p_1.
\]
则 (1le b<p_2)，并且
\[
\left|\frac a{p_1}-\frac b{p_2}\right|=\frac1{p_1p_2}\asymp G^{-2}.
\tag{U60.1}
\]
这个间距与 (r) 无关。故把所有 (a/p) 视作频率集合时，固定同余类仍存在 (G^{-2}) 级的最坏近碰撞；标准 large-sieve 的 spacing 参数至多给出 (G^2)，而不是 (G^2/r)。

这解释了为什么把“模数个数约为 (G/r)”直接代入一般稀疏大筛是不合法的。要达到 U8.6，必须利用 (Lambda(n))、非主字符、physical (s)-dependent phase 与 atom signs 的联合结构；单纯的 fraction spacing 或模数计数没有所需的 (r)-增益。

有限检查 check_collision.py 用 (r=5)、(p_1=11)、(p_2=31)、(s=1) 得到 (a=5,b=14)，并精确验证
\[
5/11-14/31=1/(11\cdot31).
\]
这只是公式的可复核样例；(U60.1) 的一般结论来自 Bézout 参数化。二元哥德巴赫猜想仍为 **OPEN**。
