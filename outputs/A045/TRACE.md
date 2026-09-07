# A045 TRACE

开始时间：2026-09-06 10:08 +08:00  
结束时间：2026-09-06 10:16:05 +08:00

- 已读 A_CHAT_RULES、Route437 Wave38 父摘要、G1049、G1051；随后按必要依赖追 G995、G989、G867、G868、G825/G794 的实际向量与恢复条件。未读同批 A025–A048 其他输出。
- 初始尝试按 conductor/shift 分层。G1051 已知 fixed nonprincipal shift 在 prime hard level 上可由 FSX Theorem 2.7 得到 `H^{-3/4}` 相对节省，但全 shift 恢复固定幂超临界。
- 关键修正：不能假设 `a_h` 平坦。G867/G868 明确允许真实 h-mask；只知 `||a||_2<<H^{1/2}`。于是保留一般实际向量，使用 FSX 的原始范数形式得到 `|T(rho)| << ||a||_infty^2 B H^(5/4) P p^o(1)`，再仅用 `||a||_infty^2<=||a||_2^2`。
- 选择完整类 `R_low={rho !=1: ord(rho)<=p^(1/32)}`。因模素数角色群循环，阶恰为 m 的角色数为 `phi(m)`，故 `|R_low| << sum_{m<=p^(1/32)} m << p^(1/16)`。
- 保留真实 `P2(rho)`，只用 `|P2(rho)|<=n2<<P/log P`。将全部 shifts 绝对恢复，相对于 Route429-R 的 `pE/(log P)^2` target，幂指数为 `1/16+(9/2)beta-11/4`；端点分别为 `-13/112` 与 `-1/16`。因此整个类有统一固定幂余量，可支付固定 polylog 恢复。
- 更一般的当前逐-shift方法阈值：若 shift 子集基数 `<=p^(mu+o(1))`，只需 `mu<11/4-(9/2)beta`；全 strip 统一可到任意 `mu<1/8`。
- 首个碰撞检查：hard injectivity 下 determinant `hp1'-h'p1=0 mod p` 只可能是同一物理 pair；非主乘法字符延拓在 0 处为 0，所以 zero-determinant 对角对每个 `T(rho)` 精确无贡献，无额外恢复项。
- 作用域：只证明 prime hard-level 的这一低阶 shift 类；不重做 high-omega 尾，不推广到 rough squarefree composite level，不处理大阶 shifts。M2 与 Goldbach 仍 OPEN。
