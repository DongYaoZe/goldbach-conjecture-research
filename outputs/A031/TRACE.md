# TRACE — A031

- 开始时间：2026-09-06 10:06 +08 左右（本 Chat 首次 A031 工具调用附近）。收尾时间：2026-09-06 10:16 +08。
- 先读 `tasks/A_CHAT_RULES.md` 与 A031 任务包；按指定材料读取 A018、A014、Route444 BUFFER、Route445 TAPER。未读取同批 A025–A048 的其他结果。
- 选 `eta=1/60`、prime-short `p in (2R,4R]`，所以 `U=N^(7/60)`、`V=N^(beta-7/60)`。从真实定义直接展开 `c(v)=sum_{d|v} mu(d)(1-w(d))`。
- 第一开法：取真实 divisor cell `d~N^(1/6)>Z1`，故 coefficient 精确为 `mu(d)`；令 `v=dm` 并把 `p*m` 合并为第二 bilinear 变量。复用历史 G419 已 primary-source 核验的 Bourgain–Garaev general-modulus Theorem 3 interface，并重新核算本题 exponents。
- 最优 split 恰为 `x=1/6`、moments `(2,1)`，得到 `delta_BG=beta/2-1/6` 的真实 fixed-q power saving。完整恢复后 exponent 为 `7/12+3beta/4 = 1+(9beta-5)/12`；在 beta 两端分别是 `193/192` 与 `49/48`。所缺 q-saving `Delta_q=(9beta-5)/6`，从 `1/96` 增至 `1/24`。方法临界 beta=5/9，恰低于当前 strip 起点 9/16，差 1/144。
- 第二开法：取 small cofactor `m<=log^B N`，在长 `d~V/m` 上保留裸 `mu(d)`；历史 G988 已 primary-source 核验 Korolev 2018 Theorem 1。因 `V/q^(3/4)>=N^(17/240-o(1))`，scalar theorem合法并给每 row `loglog/log` saving；恢复 m 后为 `V(loglog N)^2/log N`。但再 scalar 恢复 p、h、q 得 `N H (loglog N)^2/log N`，固定幂超预算，说明缺的是 vector/square-function norm，而非 scalar sign cancellation。
- 用 exact rational Python 仅检查指数账：lower beta 得 `delta_BG=11/96`, required `1/8`, N-deficit `1/192`; upper beta 得 `delta_BG=1/8`, required `1/6`, N-deficit `1/48`; Korolev length margin为 `17/240`。无环境安装、无后台任务。
- RESULT 最终分类：PARTIAL PROVED / TARGET OPEN。真系数确实提供 source-legal signed power/log cancellation，但现有 theorem aggregation不足；最小后继是 `d~N^(1/6)` 上 Möbius-aware aggregate/vector reciprocal estimate，补 q-exponent `Delta_q`，或 vector-valued Korolev。
