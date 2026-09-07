# A029 TRACE

- 开始时间：2026-09-06 10:06 +08:00。已读 A029.md、A_CHAT_RULES.md、A008/RESULT.md、A002/RESULT.md、A006/RESULT.md；不读本批 A025–A048 其他输出。
- 固定 J：由 k=n/d 得到一般有限展开，边界为整数 k<J、k|n、n>kZ0；平方后保留全部 (k,l) 交叉项。
- 交叉 Möbius 结构：若 d=(k,l), k=da, l=db, n=dabm，则 mu(n/k)mu(n/l)=mu(a)mu(b)mu(m)^2 1_(m,ab)=1；这允许 n 本身非平方自由，不能偷换成 mu(n)^2。
- 增长 J：沿射线 u=bg，对每个 k 令 delta=(k,b), e=k/delta，则 k|bg iff e|g；写 g=em 后恢复 projected Möbius 和，真实互素条件为 (m,(b/delta)q)=1，且不引入 (a,m)=1。
- 已证明交叉项平均引理：S_K(b)=sum_{k<K} log(K/k)(k,b)/k 满足 sum_{b<=B} S_K(b)^2 << B(1+log K)^7。证明直接展开 gcd 并按 lcm 计数，没有 tau(n) 或 N^{o(1)} 代价。
- 在 A006 的条件权重接口 W(B) 下，单个 u-dyadic cell 的 ray energy 为 HX(1+log K)^7[(log K+L^rho)/L^2 + L^{2B0-2Ap-1}]；长素数 norm、唯一 1/H、q~Q 求和和 cell 的 l1 恢复均已计入。
- 完整窗口 bound：N(1+log J)^(9/2)[(log J+L^rho)^(1/2)L^(-1/2)+L^(B0-Ap)]。任意固定 polylog J 通过；若 J=exp(L^kappa)，取 0<rho<kappa 后短端为 N L^(5kappa-1/2)，故当前方法的严格阈值为 kappa<1/10，端点 1/10 不给固定 saving。
- 两次有限 sanity check：n<300 的全部 divisor pair 验证交叉 Möbius 恒等式失配 0；toy taper U=100,Z1=2000,J=10 在 101<=n<=1000 验证一般 k<J 展开失配 0，并确认右端 n=JU 时 k=J 因 d=U 严格不贡献。
- 父验收修正已遵守：未使用 A005 §2 针对另一条固定-h 射线的 BV 结论；真实物理 W(B) 仍是 OPEN 接口，故增长窗口能量结论标为 CONDITIONAL。
- 结束时间：2026-09-06 10:13:15 +08:00。RESULT.md 已改为 FINAL。
