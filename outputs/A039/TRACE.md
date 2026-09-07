# A039 TRACE

- 实际开始：2026-09-06 10:10:29 +08:00（此前已读取任务包与起读材料；本行在首次创建输出目录时补记）。
- 已读 A_CHAT_RULES、A019–A022、SOURCE_TRANSFER；另按任务允许引用 A024，并追到 G851/G853/G854 与 PARENT_2026-09-05_POSTPEAK 的必要原始依赖。
- 初步结论：A020 的 exposed-prime coprimality 缺口可由物理筛原始定义 `P_N(y)=∏_{p<y,p∤N}p` 补上；两次 Buchstab 暴露的 `ell,p` 都天然满足 `∤N`。后峰 improved branch 的证书同时检查 medium `4ε≤ν≤1/3-4ε` 两端，得到 `Q3` 最小正余量 `162479/15000000000`。
- 继续检查 actual caller：medium 有则优先走 Proposition 5.2；无 medium 时每个 prime expansion 恰有一个 large factor，残余 `M≤x^(40ε)`，并有 Proposition 3.2 exponent gap `53/768-(29/3)ε+120ε²>0`，故 factor-cell 分流完整。
- 用 `endpoint_check.py` 精确分数核验后峰所有仿射端点：`Q1_min=2e-10`，`Q3_min=162479/15000000000`，old full-second larger-side reserve 为 `0.074999999`，`t<107/480`、new-level gain、freeze power 与 `a=1.750984` outer support 均严格有正余量；脚本 PASS。
- 拼接 A021/A022：冻结精确符号为 `+E1-E2`；完整旧 second-prime strip 先 telescoping 回 first lower term，再仅在后峰合法区替换成 improved upper level。主项系数是 `4C(N)`，orientation factor 为 1，固定 `lambda` 损失单独支付。
- 引用 A024 的 postpeak gain 下界及父级纯有理 `a0→a1` 转移，最终固定主系数余量为 `126034890773/31291000000000000 > 4.0278e-6`。其余 freezing/source/packet/PNT cleanup 均可先固定参数后压入小于一半余量的 `o(1)`。
- 交付结论：端到端 assembly 在列明输入下闭合；受限表示是这些输入的条件性严格推论，不把未在 A039 重证的 Lichtman、G851–G854、G895、Li 或 A024 自动升级为新独立定理；二元哥德巴赫仍 OPEN。
- 结束：2026-09-06 10:13:06 +08:00。
