# A032 TRACE

- 开始时间：2026-09-06 10:06 (+08:00)。已读 A032、A_CHAT_RULES、A009/A010/A018 与 Route445 parent；未读同批 A025–A048 其他输出。
- 候选调整最终取 `z0'=1/8-eta`, `z1'=r'=1/8-3eta/4`, `D'=(eta/4)log N`，仍使用同一 exact modified Vaughan identity。这样 `c'(n)=0` 延伸到 `N^(1/8-eta)`，相对旧 plateau 抬高 `1/24-2eta >= 1/120` 个指数。
- Type I：第一短长度 `Z1'`；第二短长度 `Z1'R'=N^(1/4-3eta/2)`，故 `Q^(3/2)Z1'R'=N^(1-3eta/2)`，比目标 `N^(1-eta)` 多 `eta/2` 的幂余量。eta=1/60 时额外余量 `1/120`。
- ratio geometry：`U/H >= N^(1/24-eta-o(1))`，在 eta<=1/60 下比所需 `N^eta` 还多至少 `N^(1/120-o(1))`；对应 `V/Q` 同样更小。
- short proper-prime-power：A010 误差 `NR'^(-1/4)`，余量 `r'/4-eta=1/32-19eta/16 >= 11/960`。long proper powers、bad target-gcd 账本不变。
- residual mass：新 `D'` 使 Barban–Vehov 主项常数由 `M/(eta log N)` 变为 `4M/(eta log N)`，但阶仍为 `M/log N`；`c'(p)=-1` 的 A018 prime floor 保留，所以没有虚报 log saving。prime-short/long-c 方向还有 `beta/2-2z1' >= 1/32+3eta/2`，counting error 继续以固定幂吸收。
- 一般可行域：若 `z1=r=(1/4-eta-sigma)/2`, `z0=z1-delta`，则保持 `U/H >= N^eta` 的充分条件是 `delta+sigma/2 <= 1/24-3eta/2`；proper-power 要 `sigma<1/4-9eta`。同时 `R>=Z1` 与 Type-I 目标强制 `z0<z1<=1/8-eta/2`，给出本 architecture 的局部 plateau 上限。
- 结束时间：2026-09-06 10:11:10 +08:00。A032 已落盘 FINAL；数学状态 CONDITIONAL，剩余 short-c signed reciprocal covariance 仍 OPEN。
