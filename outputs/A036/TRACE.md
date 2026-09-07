# A036 TRACE

- 开始时间：2026-09-06 10:06 +08:00。
- 已读 A_CHAT_RULES、A036、A016、A009。主接口：A016 的跨模数核 K_N 在 l=[q1,q2] 上相位为 A/l；目标是先按 gcd(A,l) 降到有效 conductor，再做 q1,q2 公因子与 P 长度分区。
- 进一步读取 G981、A010 与 Blomer–Pascadi 原论文。A010 允许先删除 (N,q)>N^(1/8) 的 bad-target 模数及 hard proper powers；Blomer–Pascadi 主定理是双短区间的 bilinear Kloosterman 形式，不能直接作用于约化后的一维 prime-reciprocal 核。
- 精确约化：写 g=(q1,q2), q1=ga,q2=gb, (a,b)=1，l=gab，Delta=bh1-ah2，t=(N,l), c0=l/t，则 c_eff=c0/(Delta,c0)，约化 numerator 与 c_eff 互素。由此分出 resonance、1<c_eff<=P、c_eff>P。
- 正结果：对 g>=G 的所有 pair，#q-pairs << Q^2/G；结合 #h^2、bounded atom coefficients 与 |K|<<P，得 quadratic block << P^3/G。恢复 A016 的 weighted Cauchy 与 1/H 后只消耗 NH/sqrt(G)。故 G=H^(2+2theta+delta) 可满足 NH^(-theta) 接口；仅需 logarithmic deletion 时可取 G=H^2(log N)^C。
- 剩余最小核：g<G 下，计数 (Delta,c0)>=c0/P 的 short-conductor/resonant incidence；其余是真正 c_eff>P 的 primitive prime-reciprocal 核。
- 结束时间：2026-09-06 10:11:49 +08:00。RESULT.md 已 FINAL；未读取同批 A025–A048 其他输出，未做注册/bind/Goal/子代理/commit/push/自动续跑。
