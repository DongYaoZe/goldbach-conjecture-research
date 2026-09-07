# A028 TRACE

开始时间：2026-09-06 10:07:35 +08:00

- 读取 A028、A_CHAT_RULES、A003/A004/A006；后追 A013、A005、A018、A012 以核恢复账、真实权重接口与二次矩障碍。未读取同批 A025–A048 输出。
- A003 的 rho>1/2 门槛来自固定 Rankin 指数 1/2。改用可调 σ=1-τ：对 d>sqrt(X)，sum_{d in S(q)}1/d <= X^{-τ/2} prod_{p|q}(1-p^{-(1-τ)})^{-1}。对 q<=N^C，把 p<=L 与 p>L 分开，Euler 乘积对数为 O_{C,τ}(L^τ)；取任意固定 0<τ<rho，X>=exp(L^rho) 时尾相对量 exp(-τ L^rho/2+O(L^τ))，小于任意 L^{-A}。故 projected Davenport 可推广到任意固定 rho>0。
- 临界检查：q 含大量最小素数时，小素因子部分已由 sum_{n<=L}n^{-(1-τ)}=Oτ(L^τ) 支配；全部素因子>L 时数量 <=CL/log L，总损失更小 O_C(L^τ/log L)；q 的素数幂指数不影响 semigroup Euler product。X=exp(L^rho) 本身已有严格指数余量，只要 τ<rho。
- 长短射线条件账：G0=exp(L^rho) 时短能量 HU L^{rho-2}；长 BV 权若总变差 <=L^B，可把 ordinary Davenport 指数取得足够大，使长能量不超过短能量。completion 后 prime Lambda^2 二次矩贡献 sqrt(L)，所以单 q 为 q L^{-(1-rho)/2}，物理 q 正和为 N L^{-(1-rho)/2}。任意固定 epsilon>0 取 rho=2epsilon 得条件性 N L^{-1/2+epsilon}；rho=0/真正 L^{-1/2} 端点未由 ordinary Davenport 的固定指数版本证明。
- 真实物理闭合仍失败：A005 不能按父验收修正直接给目标 h=ag,u=bg 的完整 W(B)；A006 本来就是条件结论。更强地，A013 的恢复接口即使额外 B=0，也要 sigma>1 才到 o(N/L)，而本射线+Cauchy/prime-second-moment 方法最高仅逼近 sigma=1/2；现有恢复还含未量化 N^{o(1)}/source-epsilon。故阈值改进是真实子引理进展，但不能升级为完整物理 U1 saving。

结束时间：2026-09-06 10:09:18 +08:00
