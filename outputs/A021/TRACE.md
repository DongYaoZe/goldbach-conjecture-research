# A021 TRACE

- 已读取任务包 `tasks/A021.md`；父级材料只使用 `tasks/A_WAVE01_INPUTS/SOURCE_TRANSFER.md` 的 §2 与 §6 所述内容，未读取本批其他 A 结果。
- 确定性计数：box 有 `x<=rq<2x` 且 `rq<N`，故 `N-rq>0`，零与负数均不存在；`r<=q` 固定半素数分解方向，平方只一次。于是 `(r,q)->rq->N-rq` 注入，`A_d` 注入到长度至多 `x` 的单个模 `d` 同余类，得到 `|A_d|<=x/d+1`。
- 第一次冻结：`-S(A_l,l)=-S(A_l,L0)+E1`，其中 `E1>=0`，故全局上界必须保留 `+E1`。
- 第二次冻结：`S(A_lp,p)=S(A_lp,Y0)-E2`，`E2>=0`。代入后 `E2` 在 `S(A_l,L0)` 中为正项，在全局负号下为 `-E2`；做上界可删除这个有利负项，但损失至多 `sum E2`。未发现漏号。
- 取 `kappa=(log x)^(-B)`。第一近对角每 packet 有 `O((kappa L)^2)` 对，乘 `x/L^2+1` 并对 `O(kappa^-1)` packets 求和，得 `sum E1 << kappa x+kappa L^2`。
- 第二近对角每第二-prime packet 有 `O((kappa Y)^2)` 个 `(p,t)`，对 `O(L)` 个 `l` 候选乘 `x/(LY^2)+1`，再对 `O(kappa^-1)` packets 求和，得 `sum E2 << kappa x+kappa L Y^2`。
- 在 `s<=7/50, v<s` 上，`L^2<=x^(7/25+o(1))`，`LY^2<=x^(21/50+o(1))`；相对 `x` 的固定幂次余量分别为 `18/25`、`29/50`。`kappa x` 只有对数节省，需通过选大固定 `B` 支付外围 polylog 因子。
- 收尾：A021 局部状态 PASS；RESULT.md 已改为 `交付状态：FINAL`。未重建分布定理、主项、lambda 损失或最终系数证书。
