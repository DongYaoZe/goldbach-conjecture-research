# A013 — U1 局部负对数到物理总量的恢复预算

交付状态：FINAL  
数学状态：OPEN / 条件恢复公式已闭合，现有来源不足以给出数值 `sigma` 阈值

令 `L=log N`，`Q=N^{1/2}`。本审计只处理任务包指定的当前 buffered/tapered U1 单个归一化原子；不把任何局部 logarithmic saving 解释成全局 Goldbach 证明。

## 1. 结论先行

若一个**逐物理模数**的归一化原子满足

\[
|T_q^{\rm norm}|\ll qL^{-\sigma},\qquad q\asymp Q,
\]

且恢复到原物理量时除 `q` 的物理求和外，所有额外损失确实已定量为 `L^B`，则由物理一次计数

\[
\sum_{q\in\mathcal Q_{\rm phys}} q\ll Q^2\asymp N
\]

得到

\[
|\mathcal U_{\rm phys}|\ll N L^{B-\sigma}.
\tag{A013.1}
\]

因此要达到当前祖先链反复使用的目标 `o(N/L)`，充分条件是

\[
\boxed{\sigma>B+1.}
\tag{A013.2}
\]

等号 `sigma=B+1` 只给 `O(N/L)`，不足以推出小 `o`。

但是，按现有指定来源，**不能合法给出一个数值固定的 `B`**：G858 §7 明示 grouped `(r,s)->ell` convolution multiplicity 目前只记为 `N^{o(1)}`；同一节的 gcd/source-`epsilon` 记账也未统一纯对数量化。任务包明确禁止把这类 `N^{o(1)}` 擅自改写为 `L^B`。所以现有材料下不存在已验证的有限数值 `sigma_0`，使“`sigma>sigma_0`”单独足以推出 `o(N/L)`。

## 2. 恢复损失逐项分类

| 恢复输入 | 当前可核验级别 | 依据与说明 |
|---|---|---|
| `h` 尾 / material restoration | **O(1)** | G857 (857.24) 与 G858 §6 给 `H^{-1} sum_h |c_h|(1+|h|/H)^{9/2} << 1`（保守四次 Abel + conductor `1/2` 后仍绝对可和）。没有额外 `H` cardinality 恢复。 |
| Stieltjes / BV 总质量 | **固定 `L^{O(1)}`，但数值指数未给；具体规范化可达部分 `L^0`** | G857 (857.17) 只给 `V_HK(F_h) << L^{C_*}(1+|h|/H)^4`，`C_*` 固定但未数值化；同节又说明 concrete normalized implementation 中 smooth separation 本身在 fixed-log ledger 可为 `L^0`。因此不能从指定摘录宣布一个统一数值 `B_St`. |
| Vaughan 盒 / global arithmetic dyads | **固定 `L^{O(1)}`，指数未给** | G858 §7 仅写 “Route125 lift and global arithmetic dyads: fixed `L^{O(1)}`”；G1043 §8 说 finite atom decomposition，但没有给随 `N` 的精确盒数。可知是固定对数幂类，不能在本审计中编造具体幂次。 |
| 物理 `q` 一次计数 | **O(1) multiplicity；物理尺度为 `Q` 个模数** | 一次计数不会把同一物理表示复制多次。逐 `q` 界 `qL^{-sigma}` 正求和只产生 `sum q << Q^2=N`，这是主物理尺度，不是额外 logarithmic loss。 |
| gcd 状态 | **混合：绝对可和部分为 O(1)，但另有 fixed source-`epsilon` 记账；整体尚不能宣布为 `L^B`** | 本任务允许的 G858 §7 只给 outer/numerator gcd states 为 “absolutely summable or fixed source-epsilon”，并另列 Irving/Fouvry–Shparlinski divisor/source epsilon。前一种恢复不花 log，后一种在 fixed power-margin 证明中可吸收，但纯 log saving 不能。指定摘录没有把所有 gcd 分支统一定量成固定 `log^B`。 |
| grouped `(r,s)->ell` convolution multiplicity | **仅 `N^{o(1)}`；本审计第一个明确的未量化瓶颈** | G858 §7 原文即 “safely `N^{o(1)}`”。这足以阻止把整个恢复预算压成一个已知 `L^B`。 |
| Route125 scalar | **明确 `L^1`** | G857 §5 说明 direct Abel normalization 在抽出 **single Route125 scalar logarithm** 后，其余 coupled share/smooth factors 才进入 bounded-variation 账本。故若局部 normalized bound 已把该标量剥离，恢复至少乘一个 `L`。 |
| prime `log` | **若被剥离则明确至多 `L^1`；若局部界已含真实 `Lambda/log p` 则额外为 `L^0`** | G857/G858 明说 hard-prime `log n` 可用一维 partial summation 或一个 harmless fixed logarithm；TAPER §6 强调把 prime log 移到系数外并不会消除总成本。当前 TAPER completion 的 `Gamma_q` 已把 actual short-prime coefficient 放进去，此规范化下不应再重复乘第二次 prime log。 |

因此，在**最乐观且合法**的“所有 `N^{o(1)}` 已另行消除，并采用 concrete `L^0` Stieltjes normalization、Vaughan 盒数也已明确为 `L^{B_V}`”情形，外部可见固定成本至少是

\[
L^{1+B_V}\quad\text{(Route125 scalar；prime log 已含在局部 }T_q),
\]

或

\[
L^{2+B_V}\quad\text{(若局部估计还把 prime log 也剥离)}.
\]

于是相应充分阈值分别为 `sigma>2+B_V` 或 `sigma>3+B_V`。这只是条件公式，不是当前已验证数值阈值，因为 `B_V` 尚未由指定来源数值化，且更早已有 `N^{o(1)}` 瓶颈。

## 3. Prime-log 归一化必须避免双计数

TAPER §6 的完成式

\[
T_q=\frac1{Hq}\sum_{z,k}\Gamma_q(z)\widehat B_q(k)S(z,k;q)
\]

明确说 `Gamma_q` pushes the **actual short-prime coefficient**。因此若假设

\[
|T_q|\ll qL^{-\sigma}
\]

就是对这个 `T_q` 本身成立，则 prime logarithm 已在局部 estimate 中，恢复阶段额外 prime-log 指数应记 `0`。

反之，若所谓“normalized estimate”先把 `log p` 从短 prime coefficient 中除掉，再对单位幅度 prime 向量证明 `qL^{-sigma}`，则恢复必须再付至多一个 `L`。TAPER §6 的文字明确警告，改变 normalization 不能把这一个 log 成本凭空消掉。

## 4. 可检查的条件命题

**命题 A013.C（纯对数恢复接口）**。固定 compact `K subset (9/16,7/12)`。设一个当前 U1 buffered/tapered normalized atom 对每个物理 `q~Q` 满足

\[
|T_q^{\rm norm}|\le C_K qL^{-\sigma}.
\]

假设：

1. `h`-material 恢复使用 G857 (857.24)/G858 §6，故总质量 `O_K(1)`；
2. 物理 `(r,p)->q` 一次计数无复制，且 q-family 只按实际物理模数求和；
3. 全部 Stieltjes、Vaughan/dyadic、gcd、Route125、prime-log 恢复在该 normalization 下合计有已证明上界 `O_K(L^B)`；特别地，不含任何未量化 `N^{o(1)}` 或 fixed source-`epsilon` 因子。

则

\[
|\mathcal U_{\rm atom}^{\rm phys}(N)|
\ll_K N L^{B-\sigma}.
\]

若 `sigma>B+1`，则该 atom 为 `o_K(N/L)`。

**按当前指定来源的实际判定：命题的第 3 条尚未满足。** 至少 `(r,s)->ell` multiplicity 只有 `N^{o(1)}` 账本，且 gcd/source-`epsilon` 分支尚未统一为纯对数损失；因此不能从任意固定 `sigma` 推出上述 `o(N/L)` 结论。

## 5. 对原问题的实际作用

本审计排除了两个容易误判的“大恢复损失”：`h` 尾不是 `H`，而是归一化后 O(1)；物理 q one-count 也不产生额外 polylog multiplicity，逐 q 的 `q` 尺度正好汇成 `N`。真正阻止把局部 `log^{-sigma}` 立即升级为全局有效 saving 的，是恢复链里尚未量化成固定对数幂的 subpower 账本。

因此当前不能声称“只要 sigma 足够大”就已解决 U1；必须先把至少第一个 `N^{o(1)}` 恢复项定量化。

## 6. 最小后继任务

只做一件事：对当前 buffered/tapered U1 的 grouped `(r,s)->ell` multiplicity（以及与之同一恢复层的 Vaughan dyadic boxes）给出**明确的 `L^{B_V}` 上界和数值 `B_V`**，并确认不调用 fixed source-`epsilon`。一旦得到该数值，再把 Stieltjes exponent 与 normalization 中是否已含 prime log 固定下来，即可由 (A013.2) 直接读出最小可用 `sigma`。

## 使用但未重证的输入

- TAPER.md §2、§6–9；
- PHYSICAL.md：G857 §5–7，G858 §6–7；
- GEOMETRY.md：G1043 §8；
- 任务包声明的 fixed-target、物理一次计数及当前 buffered/tapered 坐标。

没有使用本批其他 A 结果，没有把 `N^{o(1)}` 改写为固定 `log^B`。
