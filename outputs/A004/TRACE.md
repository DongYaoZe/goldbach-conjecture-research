# A004 TRACE

- 2026-09-05：已读取 A004 任务包；严格限定只读指定父级材料、只写 outputs/A004。
- 父级核对：TAPER §6 给出长素数完成的全范数账；§7 给出最低 c-cell 精确式与旧的全 g 比率能量。GEOMETRY G981 §4 给出 1/(Hq) 的 Fourier/Kloosterman 完成式。good-q 上“同 residue ⇒ h1u2=h2u1”按父级边界-cell 前提使用，不重证。
- 关键修正：`g<=G0` 是每条 primitive ray 上逐点截断（g=gcd(|h|,u)），不是筛选整条 ray。若把 Γ=Γ_{<=}+Γ_{>} 恢复成全向量，平方范数须支付 `|x+y|^2<=2|x|^2+2|y|^2` 的常数；对 T 本身分支则用三角不等式。
- dyadic 计数：等比率要求同一 sign 与同一 primitive (a,b)。因 u_i=b g_i 都在 (U,2U]，g1/g2∈(1/2,2)，故 dyadic g 指数只相差 O(1)。每个 G 块：O(G^2) 个 (g1,g2)，O(H/G) 个 a，O(U/G) 个 b，合计 O(HU)。截至 G0 仅 O(1+log G0) 个块，因此边界 c 权重给 `E_{<=G0} << HU(1+log G0)/D^2`（bounded W 只进常数）。
- 范数乘积：`(Hq)^{-1} * q * sqrt(E_{<=G0}) * sqrt(q V log V)`，用 UV~HQ、q~Q 化为 `q * sqrt((1+log G0) log V)/D`。
- 代入：`G0=(log N)^B` 得 atom-level `N (log N)^(-1/2)(log log N)^(1/2)`（正和 q 后）；`G0=exp((log N)^rho)`, 0<rho<1，得 `N (log N)^(-(1-rho)/2)`。rho>=1 时有效截断饱和于 g<=H，本正能量账无负对数。
- FINAL：RESULT.md 已写为交付状态 FINAL。结论仅覆盖最低 c-cell 的短 g 分支；g>G0 尾、物理恢复和全 reciprocal covariance 均明确保留 OPEN。
