# A020 — 实际筛权的固定数组与唯一前缀融合

交付状态：FINAL

数学状态：**PARTIAL_PASS**。Route443 所需的“共同 residual modified sieve weight → 固定 1-bounded arrays → unique exposed-prime fusion → 先聚合 exposed primes 后一次性套 Lichtman Proposition 5.2”这一系数构造本身可以严格闭合；但现有指定材料没有显式证明 exposed-prime coefficients 也支持在 `p∤N, ell∤N`。Lichtman Proposition 5.2 明确要求三个 modulus arrays 各自支持在 `(q_i,N)=1`。因此完整 Proposition 5.2 接口还差这一项很小但真实的 coprimality 证书，不能给无条件 PASS。

## 1. 源定义给出的恰是这里需要的固定数组

直接核对 Lichtman 本地 TeX：

- `primesAPGold2.tex` 210–215：well-factorable level `Q` 的定义是，对**任意预先固定**的分解 `Q=Q1 Q2`，存在 1-bounded arrays `gamma^(1),gamma^(2)`，分别支持在 `q_i<=Q_i`，且原权重等于它们的卷积。
- 229–234：triply well-factorable 的三因子版本同理。
- 1608–1630（§6.1）：Lichtman 明说实际使用 Iwaniec modified upper/lower linear-sieve weights `\widetilde\lambda^\pm`；它们保持普通 upper/lower weights 的 sieve bounds，同时是 well-factorable。精确构造引用 Opera de Cribro §12.4，但在 Lichtman 这里“same sieve bounds + well-factorable”是明确的源输入。

这里其实**不需要** residual weight 本身 triply well-factorable。两个 exposed-prime slots 已经提供 Proposition 5.2 的第三个 modulus slot；residual modified sieve weight 只需作一个两因子 well-factorable split 即可。

冻结一个 packet

`L0 <= ell < L1`, `Y0 <= p < Y1 <= L0`

以及 upper/lower sign 后，取共同 residual level

`D = T/(L1 Y1)`。

因为每个运行中的 pair 都满足 `ell p < L1 Y1`，所以该 level 不超过逐 pair 可用的 `T/(ell p)`；这是一次固定的 worst-endpoint shrink，而不是随 `ell,p` 改变的 level。

### 旧 slot 分配

设 source caps `Q2=L1`, `Q1 Q3=T/L1`。若把 exposed prime `p` 融进 slot 1，则 residual split 取

`D1 = Q1/Y1`, `D3 = Q3`，

于是

`D1 D3 = (Q1/Y1) Q3 = T/(L1 Y1) = D`。

因此 well-factorability 精确给出一次可固定选择的

`\widetilde\lambda_D^\pm = alpha * beta`,

其中 `|alpha|,|beta|<=1`，support 分别在 `d1<=D1`, `d3<=D3`。这个选择依赖 packet endpoints、sign 和 slot assignment，但**不依赖 running p 或 ell**。若把 `p` 放 slot 3 完全对称。

SOURCE_TRANSFER §5 给出的 positive unused capacity 正是保证被 `p` 占用的那个 slot 仍有 `Q_i/Y1 >= 1` 的空间；本题不重审其 numerical margin。若出现 neutral factor `1`，LICHTMAN_PROJECT G851 §6 已给出正确处理：先单独拆 unit atom，再对非 unit 部分 dyadicize；无需伪造一个包含整数 1 的 `q~1` block。

### 改进 slot 分配

取 `Q2=L1Y1`, `Q1Q3=D`。直接把 residual weight 以固定 split `Q1*Q3=D` 分成 `alpha*beta`，把 `ell,p` 一起放入 slot 2。这里也没有任何 running-prime-dependent factorization。

所以，“实际 modified sieve weight 只能逐 `ell,p` 分解，无法产生统一 gamma arrays”的担忧在这个 frozen-level 构造下不成立。

## 2. 固定 cutoff restriction 是精确卷积，不需要 residual factors squarefree

令

`S = { r prime : r<Y0 and r∤N }`。

若 `\widetilde\lambda_D^\pm = alpha*beta`，把两个 factors 都限制到所有素因子属于 `S` 的整数，则对每个 `d`

`alpha_S * beta_S = \widetilde\lambda_D^\pm(d) 1_{d is S-smooth}`。

理由很简单但这里确实需要它：若 `d` 是 `S`-smooth，则其每个 divisor 都是 `S`-smooth，卷积项一个不丢；若 `d` 含有 `S` 外素因子，则任何 factor pair 至少一边含该素因子，所有项都被删掉。限制也不会增大系数绝对值。

这一步说明 fixed cutoff `Y0` 下的 actual modified sieve coefficient 可以沿 source well-factorability split 成固定 residual arrays；不是只对某个抽象 surrogate weight 成立。

注意：从 source definition 并不能推出 `alpha,beta` 自身 squarefree-supported，事实上也不需要。Lichtman Proposition 5.2 的 statement（1176–1194）只要求三个 modulus arrays 1-bounded 并各自与 residue 互素，**没有 squarefree 或 pairwise-coprime 假设**。即使 `alpha,beta` 在 nonsquarefree moduli 上有项，卷积在原 modified weight 为零处会按定义精确 cancellation；source theorem 是对展开后的三重加权和直接估计，所以这不构成接口问题。

## 3. unique exposed-prime fusion 的 1-boundedness 在当前 packet geometry 下成立

### 旧分配：一个 exposed prime 融入 residual factor

定义

`gamma1(n) = sum_{p d1=n} b(p) alpha_S(d1)`

其中 `p` 在固定 packet `[Y0,Y1)`，而 `d1` 的所有素因子严格 `<Y0`。

若某项非零，则 `p` 是 `n` 唯一的最大素因子；所以对给定 `n` 至多一个 `p` 能出现。于是

`|gamma1(n)| <= 1`。

这里 residual `d1` 可以有平方因子，完全不影响唯一恢复；关键仅是 strict prime-size separation。

`gamma2` 是固定 ell-packet 上的 prime coefficient，`gamma3=beta_S`，同样 1-bounded。

### 改进分配：两个 exposed primes 同入 slot 2

定义

`gamma2(n)=sum_{ell p=n} a(ell)b(p)`。

当前 packet 采用半开端点

`p<Y1 <= L0 <= ell`，

因此始终严格 `p<ell`。即使 `Y1=L0`，也不会发生 equality，因为 p 的上端点是开的而 ell 的下端点是闭的。两个 prime packets 也不重叠。

所以给定 `n` 后，较小 prime 必须是 `p`，较大 prime 必须是 `ell`，至多一个有序表示，故 `|gamma2(n)|<=1`。

这也说明 packet 条件不是装饰性的。如果两个 exposed-prime packets 重叠且没有额外严格 order，取 overlap 中不同 primes `r,s`，则 `n=rs` 同时有 `(ell,p)=(r,s)` 和 `(s,r)` 两项，系数可达到 2，1-boundedness 立即失败。当前 `p<Y1<=L0<=ell` 正好排除了这个反例。

因此 SOURCE_TRANSFER §3 中较宽泛的“fixed-length ordered list”表述应理解为：必须有可由整数本身恢复的严格 magnitude order / disjoint packet labels；仅仅给 tuple 一个名称顺序不够。对 Route443 此处实际使用的两种 fusion，条件满足。

## 4. 为什么必须先聚合 exposed primes，再套一次 Proposition 5.2

冻结 packet/sign/split 后，`alpha,beta` 已是固定 arrays。旧分配例如有

`gamma1 = (b on p-packet) * alpha_S`,
`gamma2 = a on ell-packet`,
`gamma3 = beta_S`。

展开

`sum_{q1,q2,q3} gamma1(q1) gamma2(q2) gamma3(q3) Delta(q1q2q3)`

得到

`sum_{ell,p,d1,d3} a(ell)b(p)alpha_S(d1)beta_S(d3) Delta(ell p d1 d3)`，

再按 `d=d1d3` 收集，正是 common residual modified sieve weight 的 aggregate remainder。改进分配同理，只是 `ell p` 被先融合为一个固定 `gamma2`。

因此 source theorem 看到的是**一组三个固定 modulus arrays**，而不是“对每个 running `ell,p` 临时选一组 arrays”。

这一区分是必要的。若按 `T/(ell p)` 或 `Q1/p` 对每个 prime pair 单独选择 factorization，只能得到逐 `ell,p` 的 Proposition 5.2 estimate。随后对所有 primes 用 triangle inequality 会付出约一个正幂级别的 prime 数量，任意 `log^{-A}` saving 不能吸收；这不是可接受的证明。最小修法正是父级现在采用的方案：先按 packet worst endpoint 冻结 level/capacities，再把 exposed primes 融进 fixed gamma arrays。

普通 dyadic subdivision 只产生 polylogarithmically many fixed material labels；限制一个 array 到 dyadic block 仍保持 1-bounded。G851 §6 的 unit-atom convention 处理 `1`。这些固定 labels 可以最后 triangle，和逐 prime triangle 是完全不同的成本。

## 5. 唯一未闭合的 source hypothesis：exposed primes 与 N 的互素性

直接核对 Lichtman Proposition 5.2 statement（TeX 1176–1194）：三个 modulus coefficients `gamma_{q1},lambda_{q2},nu_{q3}` 必须分别支持在

`(q_i,a)=1`。

Route443 中 residue 是 `a=N`。

SOURCE_TRANSFER §3 已把 residual small-prime factors 限制到 `r∤N`，因此 `alpha_S,beta_S` 这一部分合格。但是 §4 显示的 exposed-prime arrays

`a(ell)`, `b(p)`

没有在本题指定材料中显式写出 `ell∤N`、`p∤N`，也没有给出“exposed prime | N 的项已先删除/单独处理”的引用。于是：

- 固定 factorization：PASS；
- support restriction：PASS；
- 1-bounded unique fusion：PASS；
- exposed-prime aggregation independence：PASS；
- **完整 Proposition 5.2 coefficient support：尚缺一条 coprimality 证书。**

如果上游实际定义本来就是

`a(ell) 1_{ell∤N}`, `b(p) 1_{p∤N}`

（或等价地相关 Buchstab/sieve sums 已只在与 N 互素的 exposed primes 上运行），那么 A020 立即升级为 PASS，不需要任何新解析估计。反之必须把 exposed prime dividing N 的异常项先剥离并另行控制，不能直接把它们送进 Proposition 5.2。

## 6. 所用但未重证的输入

1. Lichtman §6.1 对 Iwaniec modified upper/lower weights“same sieve bounds + well-factorable”的源断言；未继续重建 Opera de Cribro §12.4 的完整权重构造。
2. SOURCE_TRANSFER §5 给出的 factor-capacity positivity / reserve；按任务要求不审 numerical margin。
3. Route443 的代数 sieve inequality 已合法选择共同 fixed cutoff `Y0`；本题只审该选择后的 coefficient/source interface，不重做 physical sign/Buchstab identity。
4. Packet prime coefficients `a,b` 本身 1-bounded，这是 SOURCE_TRANSFER §3–4 的接口假设。

## 7. 对原问题的实际作用与最小后继任务

本审计排除了一个较大的潜在障碍：**不需要**为每个 exposed prime 重新 factor modified sieve weight，也不需要 residual weight triply well-factorable；冻结 `D=T/(L1Y1)` 后，两因子 well-factorability 加 unique fusion 已足以产生 Proposition 5.2 需要的固定三数组，并且可以在 prime summation 之前完成聚合。

剩余卡点很局部，不是新的 distribution theorem：

> **最小后继任务：只追 Route443 中 `a(ell),b(p)` 的原始定义，确认 exposed primes 是否已限制为不整除 N；若没有，精确列出 `ell|N` 或 `p|N` 的异常项并给出其删除/单独估计。**

在这条证书补上之前，不应把 A020 标成无条件 PASS。
