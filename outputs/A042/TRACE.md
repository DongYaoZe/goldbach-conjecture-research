# A042 TRACE

- 开始时间：2026-09-06 10:07 +08:00。
- 已读 A042、A_CHAT_RULES、Route442 POSTPEAK、Route443 SOURCE_TRANSFER、rising_repair.py、A024。
- 初步几何：rising 与 postpeak 的 s 投影重叠，但在共同的低-s 分支中 rising 上界 v=25/128-s-delta，postpeak 下界 v=25/128-s+delta，故相距 2delta；二维区域严格不交。
- 精确 branch/capacity 检查：rising 的 t=s+v <=25/128-delta，postpeak 的 t>=25/128+delta；旧 side-slot 最小余量 74999999/10^9；improved Q3 最小余量 rising=1035163729/15000000000，postpeak=162479/15000000000。
- 会计：两区 gain 可相加；固定 lambda 的 first-layer shrink/outer-slice 只在 s 投影并集 [1/9+delta,7/50] 上付一次。union loss 上界 587581999919/9800176400793800000。
- 系数：从 Route442/A023 的 a1=1.750984 严格余量出发，加入 rising gain 并只付新增左段 shrink，合并余量 >1.59509e-5。转移到 a2=1.7509824 的保守 K0 代价 <1.492218e-5，剩余 >1.028768e-6；combine_check.py 精确分数断言通过。
- 适用域审计：A019 只在 repaired medium nu 域使用；A021/A022/A023/A024 各按局部 PASS 使用。A020 仍为 PARTIAL_PASS，exposed-prime 与 N 的互素 support 未闭合，因此新点仅是系数候选，不能升级完整受限定理。
- 尝试在当前 workbuddy Python 复跑 rising interval engine，因缺少 mpmath 立即失败；未安装环境，数值下界继续按 Route443 finite certificate 导入，并静态检查其矩形/端点方向。
- 结束时间：2026-09-06 10:14:21 +08:00。RESULT.md 已写 FINAL。
