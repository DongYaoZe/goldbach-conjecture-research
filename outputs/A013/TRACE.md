# A013 TRACE

- 开始：读取 `tasks/A013.md`，按要求仅检查当前 buffered/tapered U1 的局部 `q log^{-sigma}` 到物理总量恢复预算；不读其他 A 结果。
- 必读摘录：已核对 TAPER §2、§6–9；PHYSICAL 中 G857 §5–7、G858 §6–7；GEOMETRY 中 G1043 §8。
- 初步：`h` 物理恢复在 G857 (857.24)/G858 §6 是归一化后绝对可和，故为 O(1)；物理 q one-count 不产生额外复制损失，但从逐 q 界 `q log^{-sigma}` 正求和约 Q 个 q 给 `Q^2 log^{-sigma} = N log^{-sigma}`。
- 初步：Route125 明示有一个需抽出的标量 logarithm；prime log 若不已含在局部估计中则至多再乘一个 log。Stieltjes/BV 的保守记账只有 `L^{C_*}`/`L^{O(1)}`，未给数值 C_*；更关键的是 G858 §7 明示 grouped `(r,s)->ell` multiplicity 为 `N^{o(1)}`，不能在纯对数审计中擅自改成 `log^B`。
- 收尾：条件恢复公式为 `N L^{B-sigma}`，故纯对数恢复达到 `o(N/L)` 需 `sigma>B+1`。现有指定来源不能给数值 `B`：至少 grouped `(r,s)->ell` multiplicity 仅为 `N^{o(1)}`，且 gcd/source-`epsilon` 分支未统一纯对数量化。已在 FINAL 稿中避免把这些项擅自写成 `log^B`，并区分 prime log 已含/剥离两种 normalization。
