# A026 TRACE

开始时间：2026-09-06 10:05 +08:00
结束时间：2026-09-06 10:10:29 +08:00

- 已读 A_CHAT_RULES 与 A026 任务包；按要求不读同批 A025。
- 已读 A002/A005/A006、G857/G981，并沿必要来源读 G583/G858/G923、Route444/445 与 G1043。
- 首个敌对观察：A005 的 BV 固定 h，而目标射线 h=ag,u=bg 让 Poisson/Stieltjes/physical `(q,h)` data 随 g 移动；因此 A005 不能直接移植。
- 逻辑反例：逐 h 的 Stieltjes variation 一致有界并不能推出跨 h=ag 的射线 variation；可取固定 atom、系数 (-1)^h，每只测度 TV=1 而射线 TV~G。
- literal arithmetic 反例：最低 short-c 射线必须保留 `(g,bq)=1`；若允许射线有 2|b、2∤q，则该 projector 逐奇偶跳变，full physical weight 的离散 TV~G。因此“完整真实权重属于 polylog-BV”被否证，必须 smooth/arithmetic 分离。
- 修复：对 G583 concrete smooth/Poisson formula，先代入 h=ag,u=bg，再做联合一维 Abel。链式法则在 factor-two support 给 ray BV L^C；最低 taper 再给 D^{-1}。不能先逐 h Stieltjes atomize 后比较不同测度。
- moving product cutoff：固定 complementary variable 后仅给 g 的 interval，至多两个 jumps；必须作为 theorem atom 保留，不能先把所有 complementary variables 正求和进单一 ray weight。
- coprimality 精确拆为 `(g,bq)=1` arithmetic projector；standard target-gcd d=(N,q) 对固定 q 与 g 无关，ratio residue Na/b 也与 g 无关。
- 剩余卡点：G981/Route445 仍只 schematic 保留 actual discrete `(q,h)` one-count/gcd/local data。现有材料证明它们不制造 arbitrary hard-n selector，但未逐项证明沿 h=ag 只产生有限 gcd/progression states及其恢复预算。
- 已写 FINAL RESULT.md：A006 的 log^{-1/8} 仍为 CONDITIONAL；最小后继是 literal `(q,h)` coefficient ray decomposition。
