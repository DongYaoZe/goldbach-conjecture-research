# A027 TRACE

- 开始时间：2026-09-06 10:06:43 +08:00。
- 已读任务包、A_CHAT_RULES、A001/A003/A006、G583，并追到 G857/G858 与 Irving 原 TeX 的 numerator-gcd descent。
- 当前目标：把射线 `h=ag,u=bg` 上的 `gcd(Nag,q)=d` 等真实 gcd strata 改写成固定除数条件，再接 A003 的 projected Davenport；随后对 d 加权求和并处理大 d 造成的短长度尾部。
- 单层公式闭合：若 `c=(d,M), t=d/c, M1=M/c`，则 `(Mg,q)=d` 等价于 `g=tk`, `(M1,q/d)=1`, `(k,q/d)=1`。真正缩短长度的是 `t=d/(d,M)`。
- 两层 Irving 迭代闭合：`d=(ell,Mg)`, `e=(m,Mg/d)` 可化为 `g=t1*t2*n` 加固定 coprimality 条件；直接核对 Irving 原 TeX 266–282 行的 `(k,b)=1,(k,vc)=1,(j,c)=1`，与所得兼容条件一致。
- Möbius 融合：`mu(bg)` 在 `g=Tn` 后若 `mu(bT)!=0` 精确化为 `mu(bT)mu(n)1_(n,bT)=1`；projected modulus 满足 `R_de <= b R0 ell m`，不会被 gcd strata 放大。
- source 权核对：G527/G583 的 `d^-5/4 e^-3/2` 是 critical second branch 的 transformed-length 权，不是原始 physical coefficient；该分支全 strata 权总和为绝对常数。G528 的单层第一 branch `d^-1` 只付 `O(log log N)`。
- 大 gcd 短尾：若 `T>G/G0`，平凡长度 `G/T` 与绝对可和 source 权给总尾 `O(G0/D)`；把长块起点改为 `G0^2` 后该尾 super-log 小，而短块数仍 `O((log N)^rho)`，A006 短端指数不变。
- 有限核验：对 `M,q1,q2<25`、`g<50` 穷举检查两层 exact decomposition 的正反方向，全部通过。
- 结束时间：2026-09-06 10:13:52 +08:00。
