# A047 TRACE

开始：2026-09-06 10:08 +08:00（约）

- 读取 A047、A_CHAT_RULES、Route439、G1074/G1076/G1077；随后按必要引用回溯 G649、G684、G792、G838、G886、G1009、G1070、G1072、G1075。
- 首要 guardrail：G649 的物理 split 判别式 `(a-b)^2` 不能冒充 G886 theorem-facing orbital discriminant `4AB mod C`。G886/G1075 仍明确缺少普适源级 `(d,u)->(A,B,C)` 公式，因此没有制造假的 `Delta(d)`。
- 选取真实子族：实际 repaired clean classical O x O states，固定顶层 odd squarefree `C~P^2`，`(2AB,C)=1` 且 `A != B (mod C)`；保留真实 defect `F`、physical `d`、完整 cusp packet、实际 scalar weights 和低秩 h-profile。再取其一个联合图子族，使 `(F mod q, Delta)` 不重复；这是从真实 states 中抽取，不引入模型权重。
- 推导 fixed-C joint graph lemma：full-r Parseval 后按 `F mod q` 分组；对每个 residue class 用 complete-discriminant Bessel + `R`-dimensional h-space，得到 squared energy `<= (R C/q) P^{o(1)} B^2 sum|a_z|^2`。顶层 `C=P^2,H=P,q=Q=P^{1/2}` 时相对 pointwise `H` 是 `P^{1/2+o(1)}`，比中性界还差；与 q-only occupancy bound 取最小仍只有中性，不产生 `Q^{-1}`。
- 这证明一种具体方法类失败：即便 joint graph 完全无碰撞，固定 C 的 q-defect Parseval + complete-Delta Bessel 仍不能完成 `P^6 -> P^6/Q`。缺口必须来自 moving C / 更强 pre-positive covariance，而非 q 标签数或无 frame 的 `Q^{-1}`。
- 直接接续检查 adjacent proper-conductor constituents。G838 对 `C=p1 p2~P^2, K~P` 的 `s=1,p1,p2` 项给出相对 direct full orbital trace 至少 `P^{-1}` 振幅（`s=1` 更小），且对 `A!=B` 同样成立。平方后是 `P^{-2}` energy gain。
- 将该 `P^{-2}` 插回最坏 ambient-defect ledger：G1070 coefficient-blind `D_def<=P^7`；故 proper part `<=P^5`。甚至按 G1070 single-q diagonal `P^5/Q` 后再付最坏 q-Cauchy `Q`，仍为 `P^5`。这严格小于 calibration target `P^6/Q=P^{11/2}`，所以 clean non-equal-slope proper-conductor 子族完成全 q 恢复且无需声称任何独立 q saving。
- full-conductor non-equal-slope 子族仍 OPEN：现有 source map 不够证明 actual weighted moving-Delta covariance，固定-C fused frame 又被上述尺度阻塞。

结束：RESULT.md 落盘时收尾；未读取同批 A025-A048 的其他输出，未启动子代理/Goal/自动续跑。
