# A014 TRACE

- 读取任务包 A014.md；遵守一次性边界，不做注册/Goal/哈希/子代理，不读本批其他 A 结果。
- 必读父级摘录：TAPER §2、§6；GEOMETRY 中 G981 §4、G1043 §8；PRIMARY_SOURCE_MAP 的 Blomer–Pascadi 入口。
- 原文核查：`literature/blomer_pascadi_2607.24311/main.tex`，最终只采用一个源定理 `thm:polyaV`（原文在 § Bounds for bilinear forms，称其“useful for unbalanced intervals”）。其输入是两个连续整数区间，估计因子
  `F(M,L;q)=(ML)^{1/2}q^{-3/4}+L^{1/2}q^{-1/2}+M^{1/2}q^{-1/4}`，并要求第一 Kloosterman 变量为 q-unit。
- 选 cell：eta=1/60，prime `u` 取 dyadic `u~2R`，故指数上 `U=N^{7/60+o(1)}`；`V=N^{beta-7/60+o(1)}`，`q=N^{1/2+o(1)}`，`H=N^{beta-1/2}`。为给源定理最大便利，先审计 ratio residue 为 q-unit 的子包。
- equality-lift + prime-short injectivity 给 ratio-residue 支撑基数上界 `S <= HU/log U = N^{beta-23/60+o(1)}`，即 `S=q^{2beta-23/30+o(1)}`，指数落在 `(43/120,2/5)`；但这只是 cardinality，不是连续加法区间长度。
- 诱人但非法的代入：若把 `M=S` 且把物理长长度 `V` 当第二源区间，则 polyaV 三项分别为 `q^{2beta-5/4}`, `q^{beta-37/60}`, `q^{beta-19/30}`，在 strip 内都省幂，最差约 `q^{-1/30}`。实际 G981 一因子完成后第二源变量是 `k mod q`，`Bhat(k)` 没有短连续 Fourier 支撑，不能用 `V` 代替其区间长度。
- 若直接取完整 k 区间 `L=q`，polyaV 的中项 `sqrt(L/q)=1`，立即恢复 complete-norm 级。
- 若切 Fourier 块长度 `L<q`，块数 `J_k~q/L`；令 `Bhat_j=1_{J_j}Bhat`，Parseval 给 `sum_j ||Bhat_j||_2^2=||Bhat||_2^2`，Cauchy 恢复 `sqrt(J_k)`. 中项恰为 `sqrt(q/L)*sqrt(L/q)=1`。若 ratio 侧也切连续块，非空块数 `J_z` 再带来至多/通常需要的 `sqrt(J_z)>=1`，不会产生节省。
- 因而本源定理 + 任意普通区间切块/正值 Cauchy 恢复不能给 `q^{-delta}`；代回 `||Gamma||_2||Bhat||_2 << Hq` 后仍只有 `T_q<<q^{1+o(1)}`，正和 q~Q 的模数为 `N^{1+o(1)}`。
- 最小后继结构：需要能同时看见 sparse ratio set 与 `Bhat` 的 Fourier 来源、并避免 `sqrt(q/L)` 块恢复的 vector-valued/square-function 型不平衡 Kloosterman 估计（或等价的实际 signed aggregate）；仅有 ratio cardinality 不够。
