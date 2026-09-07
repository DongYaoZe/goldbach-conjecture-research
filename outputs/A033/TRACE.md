# A033 TRACE

- 开始时间：2026-09-06 10:06 (+08:00)。
- 已读任务包、A_CHAT_RULES，以及 A013/A006/G1043/G583/U1BUFFER；随后按必要引用追到 G857/G858、G923/G980/G981、G912、G817、G301、G635。
- 先纠正架构混淆：G583 的 `L^8` 是旧 giant-variable Vaughan / Route216 transition 的整套源端账本，包含四重 `a,b,m,f` dyad、Fouvry–Shparlinski 源损失及 grouped coefficient 二次矩，不能整体移植到 G981/G1043 的 hard-variable Vaughan packet。
- 当前 hard-variable packet 的外部恢复中，G635 的 concrete equality normalization 仍给两个全局 Route125 arithmetic dyad families `a,m`，线性正求和成本 `L^2`；`b,f` 用 direct Abel/Stieltjes，不再另付 dyad。
- 当前 hard-Vaughan Type-II 只需再恢复一个 `U`（等价 `V=P/U`）dyadic family，成本至多 `L`。Type-I、proper powers、bad target-gcd 均有固定 power margin，不进入 fixed-log critical ledger。
- Route125 scalar `log b log f/log(mf)` 保守仍记 `+1`；这是 G635 明确的 safe upper charge，不是不可避免下界。若逐-q局部界已对真实 hard-`Lambda` / short-prime coefficient成立，不再另付 prime log。
- `h` 使用实际 Poisson weighted moment，`H^{-1} sum_h |c_h|(1+|h|/H)^{9/2}=O(1)`；smooth/Stieltjes 在 concrete normalization 中 `L^0`；outer/numerator gcd 绝对可和，good-target gcd 只是局部条件，bad family固定幂小。因此这些均为 `+0`。
- 物理 q 密度可直接在未拆 internal residual scales 的 terminal packet 上计：unrestricted squarefree `Omega(r)=7` shell 有 `O(R (loglog R)^6/log R)` 个 `r`，giant-prime shell有 `O(G/log G)` 个 `p`；全 strip 有 `p>r` 且 `(r,p)->q` one-count，所以 `#Q_phys << Q L^{-2}(log L)^6`，从而 `sum_{q in Qphys} q << N L^{-2}(log L)^6`。不需要 G912 的 `L^6` canonical-cell entropy。
- 因此若每个 current hard-Vaughan dyadic atom、每个 good physical q 的**真实系数**满足 `|T_q| << q L^{-sigma}`，完整 terminal U1 恢复为 `N L^{(+2+1+1)-2-sigma}(log L)^6 = N L^{2-sigma}(log L)^6`，另加固定幂小误差。严格 `o(N/L)` 的充分条件是 `sigma>3`；`sigma=3` 仍只到 `N/L` 乘 iterated-log 因子，不能宣称小 o。
- A006 的条件性最低-cell `sigma=1/8` 在当前保守三层 dyadic + Route125 scalar 恢复下远远不足；但它不是因为旧 `L^8` 而失败。
- 最大可回收项是三个正三角 dyad powers：Route125 外层两个 `+2` 加 hard-Vaughan 一个 `+1`。若只把 `L^2` outer-cell triangle 改为 square-function，可回收约一个 log，阈值变 `sigma>2`；若完全 coherent 地吸收两 outer dyads，阈值变 `sigma>1`；若连 hard-Vaughan dyad也整体吸收，则只剩 Route125 scalar 与 `q` 的 `L^{-2}` density，任何固定 `sigma>0` 已足够。上述是后继接口量化，不是当前已证的跨-cell cancellation。
- 数学结论：恢复预算本身可明确到上述数值阈值；实际 coefficient-specific reciprocal covariance 仍 OPEN，且 A006 的真实物理 ray-weight接口仍未接通。
- 结束时间：2026-09-06 10:14 (+08:00)。
