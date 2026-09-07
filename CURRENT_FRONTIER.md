# 最新前线：Route448 / U85（2026-09-07）

本轮从电脑最新 U84 接续，由父会话直接推进，未创建新分发。
完整证明：outputs/PARENT_2026-09-07_EXACT_CONDUCTOR_BLOCK_PROGRESS/RESULT.md
父级检查点：synthesis/PARENT_ROUTE_448_exact_conductor_blocks_and_corrected_covariance.md

U85（PROVED_FROM_STATED_FIXED_ATOM_INPUTS）：平方自由残余模 c 上，将 primitive conductor 恰为 f 的全部字符先精确合并，得到
B_{c,f}=mu(c/f)/phi(c/f) prod_{p|f}(e_p(a_p nbar)+1/(p-1))，
以及逐点 |B_{c,f}|<=f/phi(c)。低导子总包络由 U81 的 Y^(3/2)/c 改为 Y/c。
完整 exact-c 同余计数与 residual harmonic lcm 外层恢复给
C_low << P G^2 H^2 Y N^o(1)，对原 T 的平方根预算为 (N/H)sqrt(Y) N^o(1)。
因此同样支付 NH^(-1/10)，阈值从 U82 的 H^(6/5) 扩大到 H^(9/5)；
一般可删除 f<=H^(2-2 theta)，固定 0<theta<1。此处“删除”指二次型误差已支付，不虚构对应的线性子和。

新剩余核是 U85 (85.20) 的 exact-f residual 块乘两枚中心化 giant 因子。
其乘法字符 conductor 恰为 f*pi1*pi2；additive Fourier 支持满足
(t,f*pi1*pi2)=1 及 gcd(t,c)|c/f。全部 giant 补偿项恢复为 P^(3/2)H^(1/2)；
真素数幂先付 Q sqrt(P)，故原始单位条件没有在降模时丢失。

修正 U84：其 (84.1) 的 V 已含 residual 相位，再乘 residual 投影不能作为原核接口；
抽象周期等距恒等式保留。正确物理核、CRT 周期和二次型归一化改引 U85 (85.20)–(85.25)。
U78 的 P<N^(1/2) 是方向笔误，实际 P>Q=N^(1/2)。

仍 OPEN：对真实物理系数证明 C_high^circ << P N H^(-2 theta) N^o(1)。
本轮未证明该估计，二元哥德巴赫仍未证明。固定 atom/Poisson 包络的上游输入明确保留。
21 条细步 TRACE 及有限字符 Fourier、精确 CRT/同余/指数检查均已保存。

<!-- ROUTE448_U85_CURRENT_FRONTIER_2026_09_07 -->
以下为历史前线；涉及残余低字符导子范围或 U84 物理接口时，以以上 U85 为准。

2026-09-07 U76: 固定 exact effective residual conductor C_r=c>=2 后，对 residual nonzero t_c!=0 与全部 giant u 作 Fourier 正交，得到长度-P reciprocal sum乘 [e_c(A_c nbar)-mu(c)/c]，无额外 local loss。C_r=c 强制 L1/c|E；U72 giant congruence count 给 mass <=G^2 H^2 c tau(L1/c)/L1。对 c<=H^(2-delta) 求和并用 residual lcm harmonic bound，恢复 T<=N H^(-delta/2+o(1))。故剩余大核满足 C_r>H^(2-delta)、C_r 不整除 t、(t,pi1 pi2)=1。详见 outputs/PARENT_2026-09-07_SMALL_EFFECTIVE_CONDUCTOR/RESULT.md。

2026-09-07 U75: 将 G981 hard-Lambda Vaughan cutoff U0~H 接入当前框架，完成全部 Type-I cells 的删除：Irving 账本危险项 Q^(3/2)H=N^(beta+1/4)<N^(5/6)，另项 P=N^beta；h taper 的 H^{-1} 归一化由绝对 h 质量 H 抵消。U72 后 residual-divisible、giant-divisible corrections 也包含在该固定幂预算内。剩余唯一接口是 C_r 不整除 t、(t,pi1 pi2)=1 的 Type-II signed covariance。详见 outputs/PARENT_2026-09-07_POST_U72_TYPEI_CLOSURE/RESULT.md。

2026-09-07 U74: 将 U72/U73 接入 G981 hard-Vaughan ratio-pretrace。对 surviving columns，G981/BP 合法通用估计仍给每个 Type-II q packet T_q<=q N^{o(1)}，恢复 Q 个 physical q 为 N^{1+o(1)}；U73 行范数下界排除 coefficient-uniform q^(1-delta) 黑箱。当前最小闭合接口是保留 one-count、Möbius、Poisson signs 的 physical aggregate covariance (74.7)，而非逐 q 正估计。详见 outputs/PARENT_2026-09-07_POST_U72_PRETRACE_INTERFACE/RESULT.md。

2026-09-07 U73: 计算 U72 后 surviving columns T={t mod C: C_r 不整除 t, (t,pi1 pi2)=1} 的精确 Kloosterman 行范数。CRT/Parseval 给 sum_T |K_C(A,t)|^2=(C_r phi(C_r)-1) prod_i(pi_i(pi_i-1)-1)。因剩余 packet C_r>=2，保留至少 1/2+o(1) 的完整能量；删 residual-zero 与 giant-divisible 频率本身不能产生幂次 saving，剩余核心必须使用 physical coefficients、Lambda transform 与 varying-conductor signed covariance。详见 outputs/PARENT_2026-09-07_SURVIVING_COLUMN_NORM/RESULT.md。

2026-09-07 U72: 完全闭合 U70 的 residual-divisible 频率层 C_r|t,(t,pi1 pi2)=1。展开 1/C_r=(E,L1)/L1；固定 d|L1 后置 d0=(d,bh1,ah2)、d1=d/d0。若同余有解，giant primes 满足 pi2 == (ah2)(bh1)^(-1) pi1 mod d1，且 d<=H^4<<G，故 pair count <=G^2 d0/d。对 h 求和时 d0 的共同素因子由 divisibility mass 支付，得到 sum_h w1w2 d0 <=H^2 tau(d)。结合 sum_{r1,r2}1/L1<=N^{o(1)}，有 C<=P G^2 H^2 N^{o(1)}，恢复 T<=PG=N/H。故所有 C_r|t 层均有固定幂节省；剩余核心必须满足 C_r 不整除 t 且 (t,pi1 pi2)=1。详见 outputs/PARENT_2026-09-07_RESIDUAL_DIVISIBLE_FULL_CLOSURE/RESULT.md。

2026-09-07 U71: 对完成频率按 residual gcd (t,C_r) 分层。固定 squarefree d|C_r 时，d|t 的频率和由 CRT/Fourier 正交精确给出 mu(d)/d 乘长度-P reciprocal sum，因此并集 (t,C_r)>=Y 的二次型 <=PNH^2/Y，恢复后 T<=NH/sqrt(Y)。取 Y=H^(2+delta), 0<delta<2，得到 T<=N H^(-delta/2+o(1))。剩余频率满足 (t,C_r)<H^(2+delta)，并保留 (t,pi1 pi2)=1；该小 residual-frequency-gcd 协方差仍开放。详见 outputs/PARENT_2026-09-07_LARGE_RESIDUAL_FREQUENCY_GCD/RESULT.md。

2026-09-07 U70: 在 U4 后的 distinct-giant 完成频率层中，精确切出 C_r|t 且 (t,pi1 pi2)=1。放宽 u=t/C_r 到全模后，有限 Fourier 正交将该层还原为 mu(C_r)/C_r 乘模 pi1 pi2 的 reciprocal-prime kernel；删去的 giant-divisible u 归入 U4。令 L0=[r1,r2]、L1=L0/(N,L0)、D=(E,L1)。证明 residual Omega=7 族的加权 lcm 倒数和 sum (N,L0)/L0 <= N^{o(1)}。故 D<=H^alpha (固定 alpha<2) 的子层满足 T <= N H^(-1+alpha/2+o(1))，例如 alpha=1 给 N H^(-1/2)。D>H^alpha 是新的 residual congruence covariance 接口，尚未闭合。详见 outputs/PARENT_2026-09-07_RESIDUAL_DIVISIBLE_LOW_GCD/RESULT.md。

# CURRENT FRONTIER

2026-09-07 U69: 将 U68 范围校正细化到 Omega(r)=7。对 residual pair，g=(r1,r2)>=Y 的计数仍 <=R^2/Y（平方自由和七素因子只会减少计数）。乘 G^2 giant pairs、H^2 h质量和 P hard-prime 平凡界，经 A016 恢复得到 T_{g>=Y}<=NH/sqrt(Y)。物理 Y<=2R~H^2，因此 count-only 路线无法产生固定 H^{-theta}；必须在 nonresonant kernel 上保留 signed cancellation。详见 outputs/PARENT_2026-09-07_OMEGA7_GCD_COUNT_BARRIER/RESULT.md。


2026-09-07 U68: 修正旧 large-gcd deletion 的范围。distinct-giant physical q_i=r_i pi_i 满足 (q1,q2)=(r1,r2)=g<=2R=2H^2，因为 pi1,pi2 distinct 且各自大于 residual。故阈值 G=H^(2+2theta+delta) 或 H^2(log N)^C 最终都没有 physical pairs；形式上的 pair-count 上界不能计为真实 saving。非空 gcd split 必须 G<=2R，而 NH/sqrt(G) 在此范围不能产生固定 H^{-theta} 节省。U62 的 C_eff/P>G^2/P 结构不受影响，真正缺口仍是 signed covariance。详见 outputs/PARENT_2026-09-07_GCD_THRESHOLD_SCOPE_CORRECTION/RESULT.md。


2026-09-07 U67: 审计 U64 的 h-numerator 稀疏性在完成后是否降低 Kloosterman 范数。对任意 row 集 S 和完整核 K_C(z,t)，逐 row 有 sum_t |K_C(z,t)|^2=C phi(C)，故 row-restricted 矩阵 Frobenius^2=|S| C phi(C)、rank<=|S|，从而算子范数 >=sqrt(C phi(C))=C N^{o(1)}。所以 sparse/distinct/nonresonant row numerators 本身不能给 saving；必须同时利用 dual completion weights、physical coefficients 或 varying-conductor signed correlation。详见 outputs/PARENT_2026-09-07_SPARSE_ROW_KLOOSTERMAN_NOGO/RESULT.md。


2026-09-07 U66: 对 U65 的 shared-giant proportional resonance 做精确质量计数。若 m=max(a,b)，则 sum_{k!=0} w(|ak|/H)w(|bk|/H) << H/m；固定 a,b 的 s 数 <=R/m+1，汇总所有 a,b 得 residual fiber mass <<RH log N。再乘 giant prime 数 G，因 RG=Q、QH=P，resonance coefficient mass <<P N^{o(1)}。其 A_N=0 kernel 至多 P，故 A016 二次型 C_res<<P^2 N^{o(1)}，最终 T_res<<P^{3/2}/H=Q P^{1/2}=N^{1/2+beta/2+o(1)}，全带指数 (25/32,19/24)<1。故 resonance block 已无害，剩余只需 nonresonant signed covariance。详见 outputs/PARENT_2026-09-07_SHARED_RESONANCE_MASS/RESULT.md。


2026-09-07 U65: 完成 shared-giant resonance 分类。若 pi1=pi2=pi、r1=ga、r2=gb，则 A_N=N(b h1-a h2)。因为 pi 不整除 N 且 |b h1-a h2|<<R H/g<G~pi（G/(RH)=N^(3-5 beta)），resonance 当且仅当 b h1=a h2。故全部 shared-giant resonance 恰为 r1=a s,r2=b s 与 h1=a k,h2=b k 的 proportional fibers；Omega(r_i)=7 时 mu(r1)mu(r2)=+1。distinct-giant resonance 已由 U62 全部删除。详见 outputs/PARENT_2026-09-07_SHARED_GIANT_RESONANCE_CLASSIFICATION/RESULT.md。


2026-09-07 U64: 进一步证明 fixed residual/giant pair 上 active h-numerator 映射 (h1,h2) -> E=b pi2 h1-a pi1 h2 注入。由于 physical pi_i>r_i~H^2，若两 E 相等则 a pi1|Delta h1、b pi2|Delta h2，而 |Delta h_i|<2H<pi_i，故完全相同。去掉 target gcd 后有效模数 C*=C/(N,C) 仍含 pi1 pi2，且 C*>=G^2>P，因为 G^2/P=N^(3-5 beta)。所以 h 频率无碰撞但天然间距仅 1/C*，h-only large sieve 的常数是 P+C*~C*，不能产生 P/C* 型幂次增益。详见 outputs/PARENT_2026-09-07_H_NUMERATOR_INJECTIVITY/RESULT.md。


2026-09-07 U63: 将 U62 与 CRT/Kloosterman 局部结构接上。对 distinct-giant active pairs，A_N 对两个 giant primes 都互素；在 U4 保留的 (t,pi1 pi2)=1 频率层，两个 giant-prime 局部因子均为真正非主因子，故 |K_C(A,t)| <= 4 tau(C_r) sqrt((A,C_r) C)。但即使赊给实际 Lambda incomplete kernel 的理想完整化 |K_N| <= C^{1/2}N^{o(1)}，逐 pair 绝对值仍给 C_N <= Q^3 H^2、T <= P^{1/2}Q^{3/2}=N^{3/4+beta/2+o(1)}，其指数在全带为 (33/32,25/24)，仍超临界。因此必须在局部 Weil 取绝对值之前保留 q,h coefficients、Mobius signs、CRT phases 与 fixed-target N 的 signed cross-modulus covariance。详见 outputs/PARENT_2026-09-07_NONRESONANT_WEIL_BENCHMARK/RESULT.md。


<!-- A02_ACCEPTED_PARENT_DIRECT_2026_09_06 -->

2026-09-07 U62: 在 distinct-giant active sector 证明 A016 resonance layer 为空：若 [q1,q2]|A_N，则 pi1 pi2|E=b pi2 h1-a pi1 h2；但 |E|<pi1 pi2 因 G^2/P=N^(3-5 beta)>1，故 E=0，进而 pi_i|h_i 与 pi_i>H、h_i≠0 矛盾。剩余 critical kernel 全部 nonresonant；aggregate covariance 仍开放。详见 outputs/PARENT_2026-09-07_DISTINCT_GIANT_RESONANCE_DELETION/RESULT.md。

2026-09-07 U61: 审计 Nguyen thm:pairOfTau_k 双曲线方差。U1 的 hard 区间强制共同长度 Y≥P，且 Poisson 反演是 product congruence 而源定理是 ratio congruence；即使赊给精确转移，Y=P、k=4 的有利 Cauchy 账本端点仍为 N^(341/256)、N^(785/576)，超临界。详见 outputs/PARENT_2026-09-07_NGUYEN_HYPERBOLA_INTERFACE_AUDIT/RESULT.md。

2026-09-07 U60: 证明固定 (r,s) 素模类的 Farey 近碰撞障碍：若 p1,p2 congruent to s mod r，Bezout 给出 |a/p1-b/p2|=1/(p1 p2) asymp G^(-2)，与 r 无关。因此一般稀疏大筛不能仅凭模数密度把 U8.6 的 G^2 项降为 G^2/r；必须使用 Lambda、非主字符、residual phase 和 atom signs 的联合结构。详见 outputs/PARENT_2026-09-07_SPARSE_AP_FAREY_COLLISION/RESULT.md。

2026-09-07 U59: 复核并修正 U58 常数项：遗漏 residual 外层求和后的正确指数为 E_corr=5 beta/2-11/40（低段）或 3 beta-9/16（高段），端点 181/160 与 19/16；所需总 residual gain 临界值为 21/20 与 9/8。U56/U57 更正段及 checker 已同步。

2026-09-07 U58: 更正 U56/U57 账本：此前漏掉 residual r~R=H^2 的最外层求和。恢复全部 residual 后，Wright subdyadic 固定-r 分组的正确指数为 E_corr=5 beta/2-11/40（低段）或 3 beta-9/16（高段），端点为 181/160 与 19/16；此前 161/160、49/48 及 sigma>1/8 阈值撤回。详见 U56/U57 末尾更正及 outputs/PARENT_2026-09-07_SUBDYADIC_LEDGER_CORRECTION/check_ledger.py。

2026-09-07 U57: 从 U56 的 subdyadic 账本反推精确后继目标：该阈值已因 residual 外层求和更正而撤回；正确账本需跨 residual 与 residue classes 共同给出超过 R^{-9/8} 量级的总增益。现有 `BCsubdy` 没有跨类协方差，真实 joint atom 还需 operator-norm 控制。详见 outputs/PARENT_2026-09-07_SUBDYADIC_CROSS_RESIDUE_TARGET/RESULT.md。

2026-09-07 U56: 审计 Wright 2608.27732 `BCsubdy` subdyadic 定理。将 q=rm 的模 r 倍数类和 n mod r 类同时稀疏化，取 X^(-eta)=r^(-1)、X^(-2eta/5)=r^(-2/5)，四项 bracket 指数为 7 beta/8、beta-1/16、beta/2+9/40、beta/4+7/20。恢复约 r 个 n 类后，固定 residual 的局部账本虽给出 beta/2+29/40 或 beta+7/16，但恢复全部 residual 后按 U58/U59 变为 E_corr=5 beta/2-11/40 或 3 beta-9/16，端点 181/160、19/16，仍超临界；不分 n 类则文献双重稀疏假设不成立。详见 outputs/PARENT_2026-09-07_WRIGHT_SUBDYADIC_AUDIT/RESULT.md。

2026-09-07 U55: 进一步审计 Wright `BCimprovement` 的原相位方向：直接取 M=P、N_1=Q、A=H、R=1、vartheta=N，五个 bracket 指数为 -1/16、1/16-beta/4、beta/20、3/20-7 beta/20、3/16-beta/2，最大恒为 beta/20>0。即使 rank-one，外层 H^(-1) 后为 N^(1/2+21 beta/20)，下端已是 N^(349/320)，故变量重命名不能改善 U1。详见 outputs/PARENT_2026-09-07_WRIGHT_DIRECT_ORIENTATION_AUDIT/RESULT.md。

2026-09-07 U54: 审计 Wright 2026 `BCimprovement` 直接 reciprocal 三线定理。代入 M=Q、N_1=P、A=H、R=1、vartheta=-N 后五项指数为 -beta/8、(beta-1)/8、3/40-beta/5、-1/40、3 beta/8-1/4，整个 strip 最大恒为 -1/40。即使 joint atom 假设为 rank-one，外层 H^{-1} 后仍得 N^(beta+1/2-1/40)，在下端为 N^(83/80)，超临界；真实 joint coefficients 仅有包络时，奇异值核范数最坏再付 H^(1/2)。因此 Wright 结果不能闭合 U1，仍需 varying-conductor fixed-target signed covariance 或 joint operator-norm theorem。详见 outputs/PARENT_2026-09-07_WRIGHT_DIRECT_RECIPROCAL_AUDIT/RESULT.md。

2026-09-07 U45: 审计 Kerr–Shparlinski–Wu–Xi arXiv:2204.05038。修正后的结论是，Theorem 2.4 的合数模数 short-window 版本可在固定 \(q_1,q_2,d\) packet 中合法作用：按 \(d=(N\Delta,C_0)\) 分层并写 \(\Delta=s m\)，\(m\) 可 zero-padding 到 interval，且 \(\|\alpha\|_2\ll HN^{o(1)}\)。但逐 packet 使用第二个 \(\Delta_2\) 选择并恢复 \(Q^2\) 个 physical packets，最坏 \(C\asymp N\) 给 \(T\ll QPH^{-1/2}(N/P)^{1/8}=N^{7/8+3\beta/8+o(1)}\)，整个 strip 仍超临界。因而 KSWX 提供了局部基准，没有提供所需 varying-conductor signed aggregation。详见 outputs/PARENT_2026-09-07_KSWX_TYPEII_AUDIT/RESULT.md。

2026-09-07 U52: 互反变换后固定 hard prime 的 pointwise barrier。KSWX Type-II incomplete theorem（实际 Theorem 2.4）在模数 (n)、长度 (M=H,K=Q) 上给 (|B_n|\ll QH^{-1/2})。Rademacher 四阶矩进一步证明，对任意可分离/joint 系数的 uniform pointwise theorem 存在 (|B_n|\ge |mathcal Q|/sqrt{3H}) 的系数选择。因此闭合必须保留 (n)-方向共同相干性；逐个冻结 hard prime 不可能完成 U1。详见 outputs/PARENT_2026-09-07_POINTWISE_RECIPROCAL_BARRIER/RESULT.md。

2026-09-07 U51: 构造高 residual slope 的 full-mass 子族。用两个不交素数池构造 (Omega(r_i)=7)、((r_1,r_2)=1)、(r_iasymp R=H^2) 的 (gg R^2/(log R)^{14}) 对；对 (h_iasymp H)，determinant 管只删去可忽略比例，actual-phase 管宽小于 1 且 (E=0) 不可能。加入 giant 素数后，补集仍有 (NH^2/(log N)^{O(1)}) 的几何质量，说明剩余必须靠 signed covariance。详见 outputs/PARENT_2026-09-07_HIGH_SLOPE_FULL_MASS/RESULT.md。

2026-09-07 U50: 审计 arXiv:1802.09849 与 1811.08672。前者只处理单一素模 generalized-Kloosterman product，后者处理完整 dyadic 模数的乘法同余 discrepancy；U1 需要的是 varying composite (C_{
m eff}) 上带 (widehatLambda) 权重和 physical signs 的 sparse additive reciprocal covariance，两者均不能接入。详见 outputs/PARENT_2026-09-07_KMS_FR_LARGE_MODULUS_AUDIT/RESULT.md。

2026-09-07 U49: 显式修复系数包络。若 atom 包络为 (A_N=N^{o(1)})，determinant 管的宽度必须取 (H/[A_N^2(log N)^{C}]) 才能声称固定对数节省；actual-phase 管则可利用固定 (E) 的无限 taper 线质量 (O(1))，取 (L_N=A_N^2(log N)^C) 后仍可实现任意固定对数删除。详见 outputs/PARENT_2026-09-07_ENVELOPE_AWARE_TUBES/RESULT.md。

2026-09-07 U48: 修复 U46 的范围误判。U46 的反例确实否定逐 slope 的 \(O(H/m)\) 点态界，但交换求和并写 \(h=c(u_1,u_2)\) 后，固定 h-slope 的 residual 解数 \(O(M/k+1)\) 与 \(g\)-数量抵消；\(k>H\) 由 taper 尾部求和。得到全高度聚合质量 \(\ll RH(X+\log N)\)，从而 determinant 管 \(|D|\le H^\alpha\) 和 \(|D|\le H(\log N)^{-C}\) 的删除结论恢复。旧 U39/U40/U41 的证明作废，结论改引 U48。详见 outputs/PARENT_2026-09-07_AGGREGATE_DETERMINANT_TUBE/RESULT.md。

2026-09-07 U47: 修复 determinant 管到可证明范围。若 residual slope 高度 \(m=\max(a,b)\le H\)，则固定 \(D=bh_1-ah_2\) 的 taper 点质量确为 \(O(H/m)\)。因此 \(|D|\le H^\alpha\) 的低高度子管给出 \(T\ll N H^{-(1-\alpha)/2+o(1)}\)。\(m>H\) 的孤立点区仍开放。详见 outputs/PARENT_2026-09-07_LOW_HEIGHT_DETERMINANT_TUBE/RESULT.md。

2026-09-07 U46: 反例审计修正几何删除。U39/U40/U41 对 \(m=\max(a,b)>H\) 使用的固定 determinant 点质量 \(O(H/m)\) 错误；\(a,b)=(m,m-1),\(h_1,h_2)=(1,1) 给 \(D=-1\) 且 taper 权重为常数级。统一上界只能是 \(O(1+H/m)\)。因此 U39/U40/U41 的全高度 determinant tube 删除撤回，U38 exact aligned 与 U43 actual-phase adaptive tube 不受影响。详见 outputs/PARENT_2026-09-07_GEOMETRY_TUBE_CORRECTION/RESULT.md。

Current user instruction: review A025–A048 and continue proof work directly in the parent; do not dispatch another batch. Subsequent "continue" means direct parent research until the user changes this instruction.

Execution state, 2026-09-06: 24/24 Wave02 results returned and received scoped parent acceptance. Parent direct progress completed at Route447. No A049 or new dispatch batch has been created.
Canonical checkpoint: synthesis/PARENT_ROUTE_447_A02_acceptance_and_direct_progress.md.
Parent proof files: outputs/PARENT_2026-09-06_A02PROGRESS/GIANT_CENTERING.md and RESTRICTED_COMBINATION.md.
Parent trace and exact checks: outputs/PARENT_2026-09-06_A02PROGRESS/TRACE.md, algebra_check.json, rising_exact.json, baseline_17509823_10000000.json.

New U1 result, from the declared A016/G923 fixed-atom and Poisson envelope inputs: exact centering on each unique giant prime removes its full principal sector at N^(3 beta-1+o(1)). Centering counterterms and shared-giant quadratic blocks restore at N^(2 beta-1/4+o(1)). The remaining signed quadratic kernel has distinct giant primes, pi_i not dividing N*h_i, and exact effective conductor
C_eff = pi1*pi2*[r1,r2]/gcd([r1,r2],N*Delta).
Thus C_eff/P >> N^(3-5 beta), and no resonant or C_eff<=P class remains in this specific successor. No small-target-gcd deletion or ray-BV hypothesis is needed for this elementary reduction.
Still OPEN: the weighted fixed-target C_distinct << P*N*H^(-2 theta)*N^{o(1)} estimate for some theta>0. Large conductor by itself gives no such saving.

Restricted result: a=1.7509823 has exact certified union margin >=1.566396678513606195e-6 after shrink. Given the explicitly listed literature and repaired project transfer inputs, this yields N=P+r*q with prime P,q and r=1 or prime, r<=q^0.7509823. This is not binary Goldbach; the input boundary is stated in RESTRICTED_COMBINATION.md.
Numerics: independently recomputed rising lower sum 0.000011927107291278446086784102; A041 rational interval engine recomputed the new baseline. A024 postpeak lower certificate retained.

Acceptance cautions: A025/A026 do not constitute unconditional double certification of the full ray interface. A028 arbitrary fixed rho>0 lemma is accepted; its physical application remains conditional. A033/A034 restoration statements are architecture-dependent sufficient budgets, not universal lower bounds. All 24 scoped decisions are in Route447.

The remaining text is historical Route443–445 context, superseded by Route447 wherever statements differ.

Previous mathematical checkpoint: synthesis/PARENT_ROUTE_445_tapered_moment_and_full_prime_weight_ledger.md.
Earlier inherited Wave38 frontier: synthesis/PARENT_ROUTE_441_wave38_maintained_frontier_and_manuscript_checkpoint.md.
The following Route443–445 statements are historical inputs subject to the current scoped acceptance and corrections above; old Goal/next-proof pointers do not authorize work during the manual waiting stage.

2026-09-05 Route443: the complete two-Buchstab insertion is assembled from explicit source and G851--G854/G895 inputs. The unchanged old a=1.75105467531 point has a new explicit-shrink-paid scalar margin >1.638481e-6. Route442's stronger a=1.750984 point retains margin >4.0278e-6 and now has a declared-input insertion proof. This new parent assembly awaits independent adversarial review; it is not a blind duplicate.

2026-09-05 Route444: an exact asymmetric Vaughan cutoff family deletes all Type I and proper-prime-power descendants of the physical U1 packet at N^(1-eta+o(1)), 0<eta<=1/36. Remaining ratio denominators are >=N^(eta-o(1)); short-prime ratios are injective after the existing gcd deletion. The actual complementary coefficient b_Z has an explicit rough/radical support split and arbitrary-log additive uniformity even with polynomial-size unit projectors.

2026-09-05 Route445 completes that tapered-cutoff investigation. The exact buffered identity retains the Type-I/proper-power margin. The long complementary coefficient has second moment M/D+O((M+Z1^2)/D^2), with D=eta log N; its 1/log saving is consumed by the prime logarithmic square in the complete norm bound. The first short-c boundary has an exact Mobius formula, but its positive ratio restoration is also neutral. Projected additive uniformity passes to the taper. The remaining short-range signed ratio energy and full reciprocal covariance are OPEN. Historical successor: the actual h-selector/ray inventory in NEXT.md; TRACE includes S001--S019 and U001--U026. Execution is now governed by the manual A-series batch above.

U1, M2, H4, I30 and M1 retain their unclosed core covariance interfaces. The three TeX drafts and theorem catalog remain available as the prior writing checkpoint.

Binary Goldbach remains OPEN.

2026-09-06 U2: The distinct-giant covariance was rewritten by exact finite Fourier/Kloosterman completion after the U1 effective-conductor reduction. On the prime part of Lambda, the zero additive frequency has K_C(A_*,0)=mu(C), |.|<=1, and the dyadic atom bounds give |C_ne^(0)| << P H^6 N^{o(1)}. Since H^6/N=N^{6 beta-4} is a fixed power saving for beta<7/12, this sector is harmless. The nonzero-frequency aggregate Kloosterman/spectral estimate is still OPEN; binary Goldbach remains OPEN. Details: outputs/PARENT_2026-09-06_KLOOSTERMAN/RESULT.md.

2026-09-06 U3: Exact CRT factorization of the completed kernel gives C=C_r*pi_1*pi_2. On the frequency stratum pi_1*pi_2|t, both prime local Kloosterman factors equal -1, so the whole layer reduces exactly to a residual-conductor packet with factor 1/(pi_1 pi_2). This isolates a residual fixed-target AP problem; near beta=7/12 its conductor can be as large as R^2=N^(4 beta-2), beyond the straightforward P^(1/2) range. Other frequency strata retain genuine giant-prime oscillation. Details: outputs/PARENT_2026-09-06_KLOOSTERMAN_SPLIT/RESULT.md.

2026-09-06 U4: Strengthening U3, the entire completed-frequency union pi_1|t or pi_2|t is harmless. CRT gives K_pi(A,0)=-1, and finite Fourier orthogonality over the remaining coordinates reduces each restricted packet to one incomplete von Mangoldt sum with factor 1/pi. Summed over atoms this is << P H^6 G N^{o(1)}, with ratio to PN equal N^{4 beta-5/2}, a fixed saving below beta=7/12. The only remaining U1 covariance frequencies satisfy (t,pi_1 pi_2)=1, so both giant local Kloosterman factors are genuinely nonprincipal. Details: outputs/PARENT_2026-09-06_GIANT_DIVISIBLE/RESULT.md.

2026-09-06 U5: On the surviving frequencies T={(t,C): (t,pi_1 pi_2)=1}, an explicit normalized additive-character vector gives restricted Kloosterman norm >= C*sqrt((1-1/pi_1)(1-1/pi_2)) = C(1-o(1)). Thus frequency deletion alone cannot produce a power saving; the remaining UPC theorem must exploit physical coefficient geometry and cross-modulus signed aggregation. Details: outputs/PARENT_2026-09-06_RESTRICTED_NORM/RESULT.md.

2026-09-06 U6: Primary Irving Theorem 1 can be applied to the raw bounded-atom packet, giving Q^(5/4)P^(5/8)+QP^(9/10)+Q^(7/6)P^(13/18). After Q=N^(1/2), P=N^beta the exponents are 5/8+5beta/8, 1/2+9beta/10, 7/12+13beta/18; the latter two exceed 1 across the strip (endpoint 41/40 and 217/216). Thus the generic average Kloosterman theorem is insufficient; a centered physical refinement is still necessary. Details: outputs/PARENT_2026-09-06_IRVING_AUDIT/RESULT.md.

2026-09-06 U7: The centered local factor has the exact expansion k_pi(a;n)=(pi-1)^(-1) sum_{chi mod pi, chi!=1} overline{chi}(a) tau(chi) chi(n). The surviving physical covariance is therefore a signed nonprincipal hybrid character/reciprocal-prime sum. Ordinary multiplicative large sieve returns only the neutral N^(1+o(1)) line because deleting the principal pi sector removes only O(1/G) of the family. Details: outputs/PARENT_2026-09-06_CHARACTER_EXPANSION/RESULT.md.

2026-09-06 U8: A direct hybrid large-sieve argument groups giant primes pi by pi mod r, inserts the exact nonprincipal character expansion, and applies the multiplicative large sieve over pi. It proves the centered physical packet T_cent << R^(3/2)(G(P+G^2)P)^(1/2) = N H^(1/2+o(1)) throughout the strip. The remaining half-material gap is exactly the dual G^2 term; closing it requires a conductor-sensitive or signed cross-class refinement. Details: outputs/PARENT_2026-09-06_HYBRID_LS/RESULT.md.

2026-09-06 U9: The U8 sparse-modulus target was expanded by exact character orthogonality. Its off-diagonal is a family of fixed-target two-prime correlations Lambda(m+k pi)Lambda(m) with pi~G, pi mod r fixed, |k|<G, and residual phase -k s overline(m(m+k pi)) mod r. The diagonal is harmless; the required G^2/r improvement is exactly a new shifted-prime covariance theorem. Details: outputs/PARENT_2026-09-06_SHIFTED_CORRELATION/RESULT.md.

2026-09-06 U10: In the U9 second moment, the exact resonant subfamily k=rj makes the residual reciprocal phase identically one, leaving untwisted two-prime correlations at shifts rj*pi. Any sparse-modulus improvement must retain principal subtraction and control this parity-type layer; local Weil cancellation cannot remove it. Details: outputs/PARENT_2026-09-06_RESONANT_SHIFTS/RESULT.md.
2026-09-06 U8 correction: If sparse-modulus second moment (U8.6) held, resulting bound is R^(3/2)(G P (P+G^2/R))^(1/2). Dominant term switches at beta=4/7, giving E=5/4-beta/2 below 4/7 and E=3 beta-3/4 above 4/7. Both are <1 for beta<7/12; earlier single-branch simplification was corrected.
2026-09-06 U10 correction: The exact phase-degenerate k=rj subfamily is harmless by crude counting, mass <<P^2/r^2 N^{o(1)} versus target P(P+G^2/r). The true sparse second-moment obstruction is the nonresonant k not divisible by r shifted-prime covariance.
2026-09-06 U11: After harmless r|k removal, a square-root shifted-prime covariance estimate with reciprocal phase for r not dividing k would imply the sparse U8.6 target. Counting pi and k gives P^(3/2)R^(-1/2), below P(P+G^2/R) throughout the strip. This is a precise sufficient theorem, currently open.
2026-09-06 correction: U9-U10 character orthogonality carries a G weight per congruent pair. The k=rj resonant layer has weighted mass G P^2/r^2, exceeding the sparse target by H below beta=4/7 and by G/r above it. It remains a genuine parity-type obstruction; earlier harmless-count claim was withdrawn.
2026-09-06 U11 correction: The shifted-prime sufficient theorem must be multiplied by G from character orthogonality. The resulting weighted exponent is 2−3 beta/2, still below the sparse target on each side of beta=4/7 and equal only at the transition.
2026-09-06 final ledger audit: Character second moments carry G per congruent pair. Resonant k=rj mass is G P^2/r^2 and is a genuine parity-type bottleneck; U11 sufficient shifted-prime criterion is weighted by G and has exponent 2−3 beta/2, sufficient only if the required covariance is proved. No resonance harmlessness claim remains.
2026-09-06 U12: Lifting residual phases to characters modulo r*pi and applying BDH is neutral. Gauss coefficients have l2 mass 1 per pi, so the unweighted character second moment over G/r lifted moduli is PG^2, exactly the U8 G^2 term. Any closure must preserve Gauss phases or signed cross-pi aggregation before Cauchy.
2026-09-06 U13: Increasing Irving Type-II moment order cannot close the strip. The unavoidable low endpoint L=P^(2/5) yields Q P^(1−1/(5k)); k=2 is optimal, giving exponent 1/2+9 beta/10 and endpoint 41/40. A factorization-sensitive pre-Cauchy theorem is still required.

2026-09-06 U14: The resonant k=rj layer was reparameterized as same-a fibres n=a+ru with u1≡u2 (mod pi). Its exact off-diagonal covariance carries the global rank-one principal subtraction only after combining fibres; no fibrewise cancellation is automatic. Absolute-value scale audit gives B_res << P^2 G/r^2 per (r,s,h), and the full physical Cauchy ledger sums to PG sqrt(R)=PGH=N^{1+o(1)}. Thus resonance is exactly neutral at the N-line; a fixed-target principal-subtracted fibre covariance with NH^{-delta} saving remains open. Details: outputs/PARENT_2026-09-06_RESONANT_VARIANCE/RESULT.md.


2026-09-07 U15: Full CRT character expansion of the centered packet, including the material h variable, was audited exactly. On the unit-h stratum, character orthogonality gives coefficient norm HQ=P despite H<Q; the prime-character large sieve contributes (P+Q^2)P, and the normalized Cauchy bound is PQ/H=Q^2=N. Nonunit h divisor strata do not improve this scale. A signed Gauss-phase correlation retaining joint (q,h) coefficients is still required. Details: outputs/PARENT_2026-09-06_FULL_CRT_H_CHARACTER/RESULT.md.


2026-09-07 U16: Brun–Titchmarsh gives #\{pi~G: pi=s mod r\} << G/(phi(r) log N) because G/r=N^(5/2-4 beta+o(1)) is a fixed positive power. Replacing the U8 atom envelope yields the fixed-target centered bound T_cent << N H^(1/2)(log N)^(-1/2). This is a real logarithmic improvement, but cannot overcome the fixed H^(1/2) loss; the signed G^2 dual term remains open. Details: outputs/PARENT_2026-09-07_PRIME_DENSITY_REFINEMENT/RESULT.md.


2026-09-07 U17: 严格审计 Iwaniec 2022 素模大筛对 U8 的适用性。取 character corollary（由 Theorem 2 的 additive 形式经 Gauss 反演，或直接用 Theorem 4 的 crop 形式），长度条件 P<G^2(log G)^(-8) 在整个 strip 成立，prime-power 例外可用三角不等式支付。可是 Iwaniec 的 1/log D 与 Lambda 二次范数 sum Lambda(n)^2 ~ P log P 抵消；结合 U16 的 Brun–Titchmarsh 后仍只有 NH^(1/2)(log N)^(-1/2)。因此该文献定理没有提供额外固定幂或独立对数收益，signed G^2 dual covariance 仍 OPEN。详情：outputs/PARENT_2026-09-07_IWANIEC_U8_AUDIT/RESULT.md。

2026-09-07 U18: 审计 Baier 稀疏模数大筛在固定残差类 \(\pi\equiv s\pmod r\) 上的直接应用。取 Baier 条件中的 \(t=1,k=r,l=s,u\asymp G\)，整个集合集中到单一类，强制 \(\delta_1(r,s)\gg \min(r,S_{r,s})\)，即固定正幂大小；不能取次幂 (X)，因此不能得到 U8 所需的 (G^2/r)。先合并所有 (s) 会抹掉物理 residual phase 与联合系数，等价于回到尚未解决的 signed cross-class covariance。详情：outputs/PARENT_2026-09-07_BAIER_AP_RESTRICTION_AUDIT/RESULT.md。

2026-09-07 U19: 对 U1 reciprocal phase 做精确有限 Fourier 完成，并代入 Blomer–Pascadi Theorem 5.7。固定 (q) 得到 (U_q\ll P H^{-1/2+o(1)})，但恢复 (Q\asymp N^{1/2}) 个物理 one-count 模数后为 (QPH^{-1/2}=N^{3/4+\beta/2}=NH^{1/2})，与 U8 完全同阶。完成产生的 Fourier 数组 (F_q(t)) 依赖 (q)，不能假装成跨模数公共系数；真正缺口仍是 varying-(q) 联合定理。详情：outputs/PARENT_2026-09-07_BP_COMPLETION_AUDIT/RESULT.md。
U19 gcd 补充：Blomer–Pascadi 的互素假设按 (g=(N,q)) 精确降模，(e_q(Nh\bar n)=e_{q/g}((N/g)h\bar n))；(pi\mid N) 层已由中心化归零，其余 residual divisor strata 只有 (N^{o(1)}) 个且不改善恢复尺度。U19 的 (QPH^{-1/2}) neutral 结论覆盖非单位层。

2026-09-07 U20: 纠正 U16/U17 的显式对数账本。普通大筛的 (Lambda) 二次范数为 (Plog P)，会抵消 Brun–Titchmarsh 的 (1/log N) 密度收益；因此 U16 单独只能写作 (NH^{1/2+o(1)})。Iwaniec 素模大筛额外提供 (1/log D)，与 (Plog P) 相消后才保留一份真实全局 ((log N)^{-1/2})，即 U17 的 (NH^{1/2}(log N)^{-1/2})。固定 (H^{1/2}) 缺口仍 OPEN。详情：outputs/PARENT_2026-09-07_LOG_LEDGER_CORRECTION/RESULT.md。

2026-09-07 U21: 将 centered packet 精确改写为 residue discrepancy。giant-prime centered kernel 在每个 (q) 上单位群均值严格为零，均匀主项完全消失；但标准 BDH 方差 (V(\mathcal Q)\ll P Q(\log P)^{O(1)}) 经完整 ((q,h,a)) Cauchy 后返回 (Q^{3/2}P^{1/2}=NH^{1/2+o(1)})。若能证明保留 physical (q=r\pi) 与 signs 的 (V\ll P Q H^{-1-\delta})，则得到 (NH^{-\delta/2}) 并关闭 U1；该改进方差仍 OPEN。详情：outputs/PARENT_2026-09-07_BDH_CENTERED_DISCREPANCY/RESULT.md。

2026-09-07 U23: For the unit numerator layer (Nh,q)=1, the giant-prime-centered kernel has an exact zero mean over every complete q-period even when residual r is not squarefree: c_r(Nh)=mu(r), c_pi(Nh)=-1, so q-period=-mu(r) and the compensator contributes +mu(r). Finite checks passed for squarefree and nonsquarefree r. Heath-Brown Type-I blocks with M<=P^(1/3) therefore reduce to incomplete periods and give M Q^(3/2)=N^(3/4+beta/3+o(1))<=N^(17/18+o(1)). Baker's Type-II audit leaves Q P^(11/12)=N^(1/2+11 beta/12+o(1)) as the only supercritical unit-layer term; a physical centered signed-energy saving and nonunit h treatment remain open. Details: outputs/PARENT_2026-09-07_CENTERED_TYPEI_BAKER/RESULT.md.

2026-09-07 U24: 审计中心化是否能直接删除 Baker Type-II 的 K^4 碰撞项。Baker Lemma 9 的 Cauchy/Hölder 展开只产生 reciprocal-collision 计数 J_K(q)，变量长度 M,N<q，没有可独立删除的完整 q 周期。中心化确实给 Khat(0)=0，但 Parseval 严格给出 sum_{t ne 0}|Khat(t)|^2 >= q phi(q)(1-1/(pi-1))^2 asymp q^2，非零 Fourier 能量保持完整。因此不能仅凭零均值删去 K^4 或把 QP^(11/12) 降幂；需要保留 q/r signs 的新 signed-energy theorem。U23 Type-I 单位层结论不变，Type-II 与非单位 h 仍 OPEN。详情：outputs/PARENT_2026-09-07_CENTERED_TYPEII_PARSEVAL/RESULT.md。
U24 补充：CRT Fourier 公式显示中心化核的 \hat K(t) 在整个 \pi|t 频率层精确为零，因为局部括号 S_\pi(A\bar r,0)+1=-1+1=0；但 \pi\nmid t 层仍保有 Parseval 总能量 q^{2-o(1)}。因此删除的是一整层频率而非全部非零能量，Baker K^4 项仍不能直接删去。

2026-09-07 U25: 将 U23 零周期扩展到全部非零 h 的 residual-gcd strata。对 A=Nh、pi 不整除 A，仍有 c_r(A)c_pi(A)+c_r(A)=0；一般 Kloosterman 界只引入 g=(A,r)^(1/2)。除数平均 sum_{r~R} gcd(A,r)^(1/2)<<R N^{o(1)}，故所有非零 h 且 pi 不整除 Nh 的 Type-I 仍为 M Q^{3/2}=N^{3/4+beta/3+o(1)}。因 H<G，pi|Nh 的非零异常只来自 pi|N，数量 N^{o(1)}，粗界 RP=N^{3beta-1+o(1)}。h=0 仍留在主扇区账本。检查器 audit/check_nonunit_zero_cycle.py 通过 5 个非单位案例。详情：outputs/PARENT_2026-09-07_NONUNIT_TYPEI_ZERO/RESULT.md。


U25 correction: The nonunit Type-I extension is valid for every active nonzero \(h\) with \(\pi\nmid Nh\), allowing arbitrary \(g=(Nh,r)\). The exact zero-cycle identity survives; incomplete sums cost \(g^{1/2}\), and divisor averaging over \(r\asymp R\) gives \(R N^{o(1)}\). Thus the centered packet's full nonzero-\(h\) Type-I layer is \(M Q^{3/2}=N^{3/4+\beta/3+o(1)}\). Giant primes \(\pi\mid N\) are already excluded from the centered packet and paid in the principal ledger. Details: outputs/PARENT_2026-09-07_NONUNIT_TYPEI_ZERO/RESULT.md; checker audit/check_nonunit_zero_cycle.py.



U26: Nonunit Type-II is now stratified by \(g=(Nh,r)\), with \(D=H^{5/4}\). The \(g>D\) tail is crudely \(QP/D=N^{9/8-\beta/4+o(1)}\le N^{63/64+o(1)}\); for \(g\le D\), exact reduction to \(q'=q/g\) keeps \(q'\ge P^{2/3}\), so Baker Lemma 11 applies and summation over \(g\) costs only \(N^{o(1)}\). The whole nonunit layer therefore has the same sole supercritical term \(QP^{11/12}\). Details: outputs/PARENT_2026-09-07_NONUNIT_TYPEII_SPLIT/RESULT.md.



U27: 精确追踪 Baker \(K^4\) 项。\(J_K(q)\) 的 \(u=0\) Fourier 分量贡献 \(K^4/q\)，求和后就是 Lemma 10 的 \(K^4\) 分支。中心化四线展开中纯 \(q\)-相位项系数为 1，并在 reciprocal 零组合上恒等于 1；一次零均值不能删除它。当前真正后继目标是带 \(q/r\) 两相位和 atom signs 的四线 signed cancellation。详情：outputs/PARENT_2026-09-07_CENTERED_COLLISION_ZERO/RESULT.md。



U28: 审计 2026 版 Blomer–Pascadi 一般不等长定理。当前 reciprocal 相位只能经 U19 完成进入其接口，取 \(M=H,N_1=q\asymp Q\)。代入论文的 \(\mathcal H(M,N,c)\) 后出现 \(Q^{2/15}=N^{1/15}\) 正幂项，固定 \(q\) 反而得到 \(PH^{-1/2}N^{1/15+o(1)}\)，恢复物理模数后劣于 U19。该定理不触及 U27 的 \(K^4\) 四线项。详情：outputs/PARENT_2026-09-07_BP2026_INTERFACE_AUDIT/RESULT.md。









2026-09-07 U77: 审计 U76 向大 conductor 外推的失败点。令 d=L1/Cr；d=1 时 Cr=L1，giant 同余条件为空。取互素 Omega=7 residual 对与固定比例 h、giant 子区间，可证明 (E,L1)=1 的 d=1 状态有 R^2G^2H^2=N H^2（至多对数因子）几何质量。故 U76 的绝对包络为 C<=PNH^2，不能达到 PNH^{-2theta}；小 c 的 harmonic-lcm 求和不能用于大 c。剩余必须是 d=1 及小 d 层的 coefficient-specific signed covariance。详见 outputs/PARENT_2026-09-07_LARGE_EFFECTIVE_CONDUCTOR_D1_OBSTRUCTION/RESULT.md。

2026-09-07 U78: 对 U77 的 d=1 primitive 子族做 exact CRT 分解。若 (r1,r2)=(N,r1r2)=1，则 e_L(NE nbar) 精确等于 Phi_{r1,pi1,h1}(n) conjugate(Phi_{r2,pi2,h2}(n))，四个局部因子分别为 r1,r2,pi1,pi2 reciprocal phases。d=1 的唯一耦合是 1_(E,L1)=sum_{s|L1,s|E} mu(s)；s=1 是 full physical Gram kernel，不能靠 conductor 或局部非主性自动节省。checker 已通过。详见 outputs/PARENT_2026-09-07_D1_CRT_SIDE_FACTORIZATION/RESULT.md。

2026-09-07 U79: 将 U76 括号中的 residual compensator -mu(c)/c 单独取出。其 1/c 恰好抵消 exact layer giant/material 质量 G^2H^2 c tau(L1/c)/L1，故对所有 c 求和后重新保留 1/L1；harmonic lcm bound 给 C_comp<=P G^2 H^2，恢复 T_comp<=PG=N/H。剩余大 conductor 可精确替换为纯 reciprocal phase，U77 的 d=1 full-mass 层仍开放。详见 outputs/PARENT_2026-09-07_RESIDUAL_COMPENSATOR_GLOBAL/RESULT.md。

2026-09-07 U80: 对 U79 的 residual factor 做有限 multiplicative-character 展开。principal coefficient 精确为 mu(c)(1/phi(c)-1/c)，大小 O(N^{o(1)}/c)。乘 U76 exact-layer mass 后重新得到 1/L1，故全 conductor principal projection 也满足 C<=P G^2 H^2、T<=N/H。剩余核可规范化为 residual principal-character 均为零，但非主字符 signed covariance 仍开放。详见 outputs/PARENT_2026-09-07_RESIDUAL_PRINCIPAL_CHARACTER_REMOVAL/RESULT.md。

2026-09-07 U81: 按 residual character 的 primitive conductor 分层。对 squarefree c、cond(chi)=f，Gauss 系数 <=sqrt(f)/phi(c)；因 f 是 L1 的 divisor 且残余至多 14 个素因子，cond(chi)<=Y 的系数总质量 <=Y^(3/2)N^{o(1)}/c。结合 exact-layer mass 与 harmonic lcm bound，得到 T_lowchar<= (N/H)Y^(3/4)。取 Y=H^(1/2)，删除 T<=N H^(-5/8+o(1))，剩余 cond(chi)>H^(1/2)。高 conductor signed covariance 仍开放。详见 outputs/PARENT_2026-09-07_LOW_RESIDUAL_CHARACTER_CONDUCTOR/RESULT.md。

2026-09-07 U82: 优化 U81 参数。取 U76 cutoff C_r>H^(3/2)，取低 residual character threshold Y=H^(6/5)。由 U81 得低-character 层 T<=N H^(-1/10+o(1))，小 C_r 层 T<=N H^(-1/4)，故剩余可限制为 cond(chi)>H^(6/5)、C_r>H^(3/2)、非 giant-divisible/non-residual-divisible。详见 outputs/PARENT_2026-09-07_HIGHER_RESIDUAL_CHARACTER_THRESHOLD/RESULT.md。

2026-09-07 U83: 计算 U82 截断后的 residual character Parseval 能量。对 c>H^(3/2)、Y=H^(6/5)，低 conductor character 的 L2 质量 <=H^(-3/5+o(1))，而 cond(chi)>H^(6/5) 部分保留 1+O(H^(-3/5)) 的全局能量。故 U82 是 L1 删除而非范数下降；继续闭合必须使用真实 physical signed covariance。详见 outputs/PARENT_2026-09-07_HIGH_CONDUCTOR_PARSEVAL_SATURATION/RESULT.md。
