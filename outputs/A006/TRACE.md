# A006 TRACE

- 已读任务包 `A006.md`，只使用指定材料 `TAPER.md` §7 与 `BUFFER.md` §10；未读 A003–A005。
- 最低 cell 固定为 `U=Z0`, `U<u<=2U`。依据 TAPER §7，`c(u)=mu(u) log(u/U)/D` 且 `|c(u)|<<1/log N`。
- 设条件性物理接口 `W(B)`：沿 `h=ag,u=bg` 的每个 dyadic `g` 块，连续权重 `sup<<1`, `BV<<log^B N`，唯一离散 `g` 因子为 `(g,bq)=1`；明确标为未证假设。
- 取 `G0=exp((log N)^(3/4))`。短块只用碰撞计数：每块全部 `(a,b,g1,g2)` 给 `HU/log^2 N`，块数 `O((log N)^(3/4))`，故 `E_short<<HU log^{-5/4} N`。
- 长块：平方自由 `b` 上 `mu(bg)=mu(b)mu(g)1_(g,b)=1`。用 BUFFER §10 projector 思路并把 Davenport 推到 `X>=G0`；projector harmonic factor损失一对数，`BV` 再损失 `log^B`, `D` 给回 `1/log N`。若 projected 指数为 `A_p`，得 `E_long<<HU log^{2B-2A_p-1} N`。
- 因而 `delta_E=min(5/4,2A_p+1-2B)`。长素数 Fourier norm 平方代价 `qV log N`，完整 Kloosterman norm 与 `1/(Hq)` 留下精确 `1/H`；最终 `sigma=min(1/8,A_p-B)`。
- 取 `A_p>=B+1/8` 得条件性组件 `sum_{q~Q}|T_q|<<N log^{-1/8}N`。ordinary Davenport 源指数取 `A0>4B/3+3/2` 足够。
- 审计时修正一处表述：prefix 相减只需并只声称任意 `I subset (G,2G]` 的 `O(G log^{-A_p}N)`，不声称很短区间按 `|I|` 成比例。
- 唯一卡点：真实 pre-Cauchy/分离权重是否满足上述 raywise bounded/BV 接口且没有额外离散 `g` selector 或未预算的 log restoration。RESULT 已置 FINAL。
