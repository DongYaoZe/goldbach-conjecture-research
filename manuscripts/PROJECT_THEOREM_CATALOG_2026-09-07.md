# 当前成果目录（2026-09-07）

本目录接续 2026-09-03 的完整历史目录，压缩列出本次论文纳入的有效结论。
“从输入推出”不表示上游输入已在本次重新证明。二元哥德巴赫尚未证明。

| 成果 | 当前有效结论 | 输入 / 限制 | 正文与来源 |
|---|---|---|---|
| 受限表示系数 | a=1.7509823，固定缩量后余量 ≥1.566396678513606195×10⁻⁶ | 精确积分系数证书；完整表示另依赖 T1–T4 和外部定理 | restricted main；Route443/447，A024/A041 |
| 两个增益区域 | rising 与 post-peak 平面区域不相交；第一层在 s 投影并集上只恢复一次 | 全部旧第二素数区间覆盖；真实筛权接口明确声明 | restricted main 的 local transfer / shrink |
| 受限表示推论 | N=P+rq，r≤q^0.7509823 | r 可为素数；未得到 r=1 | restricted main 最终推论 |
| U85 精确字符块 | B(c,f)=μ(c/f)/φ(c/f)∏(e_p+1/(p−1))，绝对值≤f/φ(c) | squarefree c；合并 conductor 恰为 f 的全部字符；非任意加权子集 | structural u1_conductor_blocks |
| U85 全部低导子 | C_low≪PG²H²Y·N^o(1)，恢复 (N/H)√Y | 固定 atom；所有 residual 对已求和；是二次型分量 | Route448/U85 |
| U85 阈值 | 以 NH^−1/10 为预算，从 H^6/5 扩大至 H^9/5 | 一般 Y=H^(2−2θ)，0<θ<1；高导子仍开放 | Route448/U85 |
| U85 精确剩余核 | exact-f 块乘两枚中心化 giant 因子；字符导子 fπ₁π₂；(t,fπ₁π₂)=1 | 原始单位条件、joint(q,h) 系数和 prime 权重均保留 | structural U85 恢复式 |
| 缓冲 Vaughan | 非对称截止；η=1/36 时 Type I 与真素数幂预算 N^35/36+o(1) | Route444 的物理分离/频率尾/恢复输入；Irving Type I 长系数需先 Abel 处理 | Route444，A009 |
| Taper 二次矩 | 长侧主项 M/D；全前缀结果给短 dyadic 范围 O(M/D) | Graham 经 Murty 引述；非任意短区间自有长度估计；互素投影只保上界 | Route445，A007/A011 |
| Taper 总预算 | 一个对数节省被素数权重消耗 | 尚无完整倒数相位负对数节省 | structural additional_results |
| Möbius 加性引理 | q≤N^C，X≥exp((logN)^ρ) 时任意固定对数节省 | 从明确 Davenport 输入推出；非倒数相位定理；ρ>0 固定 | A028；正文给 semigroup/Rankin 证明 |
| M2 局部 | prime hard level 的低乘法阶 shift 可整体删除 | 高阶/合数 level 未覆盖 | A045 |
| H4 局部 | q=2,3 转移与 q=6 四角差分精确公式 | 平均项不自动消失；完整系数传输未证 | A046 |
| M1 局部 | target-prime insertion 三个后代可删除 | 保留 counterterm；目标互素核心仍开放 | A048 |
| I30 局部 | balanced semiprime shell 的 proper-conductor 能量 P^5+o(1) | 原 defect/restoration 输入；full conductor 未闭合 | A047 |
| 完整 Kloosterman 范数 | 完整 ℓ²(Z/qZ) 上奇异值 q 重数 φ(q)，其余 0 | 不声称任意受限系数像的精确范数；不是所有方法不可行 | structural main |
| 早期五分支组件 | 既有 U1 Stage B/A1，M2 因子数删除，H4 Burgess/target-gcd，M1 physical-first，I30 no-tax | 保留原始 packet 和源定理范围；不是本次全链复审 | 三篇正文和 2026-09-03 历史目录 |

必须沿用的修正：

- 固定缩量不是 o(1)；下界矩形和不是完整积分的双向窄区间。
- G1026 的独立三素数几何不因新的更强小数点而自动获得验证。
- U46/U48：m>H 时不能逐点使用 O(H/m)；有效版本为交换求和后的 aggregate 计数。
- U58/U59：须支付完整 residual 外层；旧 subdyadic 节省数字不作当前结果。
- U68/U69：超过 H² 的大 gcd 层可能是空层。
- U84/U85：原 V 已含 residual 相位；正确周期为 cπ₁π₂，不能重复计入 c。
- 范数饱和只排除所说明的系数一致估计结构，不排除所有使用算术系数的方法。
