# A026 — 独立敌对检查物理权重到射线的传递

交付状态：FINAL

数学状态：**REFUTED（对“把完整真实物理权重直接视为目标射线上的 polylog-BV 权”）；PARTIAL PROVED（正确的 smooth/arithmetic 分离与目标射线联合 BV 修复）；OPEN（剩余 literal `(q,h)` 离散物理系数的逐项展开）**。

## 1. 结论

A005 的固定-`h` BV 结论**不能**直接用于 A026 的目标射线
\[
 h=\sigma ag,\qquad u=bg,\qquad (a,b)=1,
\]
因为这里 `h` 随 `g` 变化。特别地，G857 的 Stieltjes 表示对每个固定 `h` 给出一只测度族；仅有
\[
 V_{HK}(F_h)\ll L^{C_*}(1+|h|/H)^4
\]
并不能推出这些不同 `h` 的 Stieltjes 测度沿 `h=ag` 共同具有小 variation。

更强地，**完整 literal 物理权本来就不可能全部属于 BV smooth 类**。最低 short-`c` placement `u=bg` 上，非零项必须保留
\[
 (g,bq)=1.
\]
若一条允许射线有 `2|b`、`2∤q`，则
\[
 1_{(g,bq)=1}
\]
至少包含奇偶筛选，因而在长度 `G` 的整数区间上离散 total variation 为 `\asymp G`，绝非 `L^{O(1)}`。这与原始算术支撑完全一致，说明正确接口必须把互素条件从 BV 权中拆出，而不是试图证明 full weight BV。

另一方面，任务要求的第一处可修复障碍可以修掉：对 G583 的具体 Poisson/smooth 实现以及 G857 所列 smooth/share/Archimedean 因子，正确做法是**先限制到目标射线，再做一维联合 Abel/Stieltjes**。这样 `h` 与 `u` 的共同变化只产生链式法则代价；移动乘积 cutoff 作为独立 theorem variable 的 interval atom 保留，每个固定 complementary variable 至多产生两个 `g` 跳点；互素条件精确保留为 projector；good target-gcd `d=(N,q)` 对固定 `q` 与 `g` 无关。

因此 A006 的条件性拼接目前仍不能无条件升级为真实物理结论。剩余最小缺口不是 smooth BV，而是 G981/Route445 仍以 schematic 方式保留的**actual discrete `(q,h)` physical data**：必须从原始 one-count/gcd/local 定义逐项证明其沿 `h=ag` 可分解为有限/可求和的 gcd-progressor 状态，不能仅凭“固定 `h` 时合法”推断。

## 2. 为什么固定-h Stieltjes BV 不推出目标射线 BV

G857 的合法语句是：固定 material `h` 后，
\[
F_h(n/P,r/R,s/S,m/M)
\]
在 theorem-facing variables 中有固定维 Hardy--Krause variation，并可表示为 Stieltjes rectangle-prefix superposition。

但是 A026 需要比较
\[
F_{\sigma ag}(\cdots),\qquad g=G,G+1,\ldots,2G.
\]
这是不同 `h` 的函数族。仅从逐 `h` 的界
\[
V(F_h)\le M(h)
\]
逻辑上不能得到
\[
\operatorname{Var}_g F_{ag}(\cdots)\ll L^C.
\]
抽象反例很简单：取同一固定 rectangle atom `R_0`，令其 Stieltjes 系数为 `(-1)^h`。则每个固定 `h` 的测度总变差都是 1，但沿 `h=ag`（例如 `a` 奇）系数逐点交替，射线 variation 是 `\asymp G`。

这不是说实际 G583 权就是这个反例；它说明 **A005/G857 的固定-h theorem 本身不足以推出 A026 接口**。要利用实际公式，必须回到 Stieltjes 展开前的联合 smooth amplitude。

## 3. 对实际 smooth/Poisson 部分的修复

G583 固定了一个具体 `C^{12}` Poisson cutoff。抽出通常的 `H^{-1}` 后，material coefficient 是固定 compactly-supported smooth cutoff 的 Fourier transform在 `h/H` 上的取值，并满足
\[
 |c_h|\ll (1+|h|/H)^{-12}.
\]
同一具体构造也给其一阶 Fourier derivative绝对可积（少一次分部积分仍有充足衰减）。因此在一条 dyadic 射线块 `G<g\le2G` 上，
\[
 \operatorname{Var}_g c_{\sigma ag}
 \le \int_G^{2G}\frac{|a|}{H}
 \left|\widehat w'\!\left(\frac{ag}{H}\right)\right|dg
 \ll 1,
\]
并且在 material tail 上还保留快速衰减。

对其余 pre-Stieltjes joint smooth amplitude，写成归一化形式
\[
 \Psi_q\!\left(\frac hH,\frac uU,\mathbf x\right),
\]
其中 `x` 是仍未 Abel 的其余 normalized variables。G583/G857 的实际构造由固定 `C^{12}` localizer、Route125 normalized lift 和线性 material 参数组成。先代入
\[
 h=\sigma ag,\qquad u=bg
\]
再对 `g` 求导：
\[
 \frac d{dg}\Psi_q
 =\frac{\sigma a}{H}\partial_1\Psi_q
  +\frac bU\partial_2\Psi_q.
\]
在实际 dyadic support 上
\[
 |a|G/H\ll1,\qquad bG/U\asymp1,
\]
故积分一个 factor-two block 得
\[
 \operatorname{Var}_{G<g\le2G}
 \Psi_q(ag/H,bg/U,\mathbf x)
 \ll L^C
\]
（具体 G583 normalized implementation 对许多因子实际上是 `L^0`）。

最低 taper 再乘
\[
 \lambda_b(g)=\frac{\log(bg/Z_0)}D,
 \qquad D=\eta L,
\]
有
\[
 \|\lambda_b\|_\infty+\operatorname{Var}\lambda_b
 \ll D^{-1}.
\]
因此**剥离离散 arithmetic selectors 后**，一个具体 joint smooth atom 沿目标射线满足
\[
 \boxed{
 \|\lambda_b(g)c_{ag}\Psi_q(ag/H,bg/U,\mathbf x)\|_{BV_g}
 \ll \frac{L^C}{D}.
 }
\]
这正是 A006 长射线部分所需要的 smooth 级输入。

关键次序是：

1. 保持 joint smooth formula；
2. 代入 `h=ag,u=bg`；
3. 在 `g` 上做一维 Abel/Stieltjes；
4. 最后再恢复其他 rectangle/Stieltjes 参数。

不能先对每个 `h` 独立 atomize，再把随 `h` 变化的测度当成一只共同的射线权。

## 4. 移动乘积 cutoff

Type-II 原始条件含 `uv\asymp P`。代入 `u=bg` 后，对固定 complementary variable `v`，它变成
\[
 P_0<bgv\le P_1,
\]
也就是 `g` 的一个 interval；其 indicator 只有两个端点 jump。因此作为**仍保留 `v` 的 theorem atom**，移动乘积 cutoff 对 `g` 的 variation 是 `O(1)`。

危险做法是先把所有 `v` 正求和进一个“射线权”再宣称 BV。若 complementary coefficients 没有额外结构，许多不同 `v` 的移动端点可产生 `O(V)` 个跳点。故 product shell 必须像 G1043/Route445 所要求的那样在 finite Fourier/Stieltjes/interval separation 中保留，不能被隐藏进 A006 的单一 `W(g)`。

这给出 A006 所缺的一个明确修订：其假设 3 应改成“除显式 arithmetic projectors 外，**每个已分离 product/Stieltjes atom** 的 ray weight 为 BV”，而不是“完整物理权整体为 BV”。

## 5. 互素条件的精确离散拆分

最低 short-`c` cell 若 `b` 非平方自由，整条射线为 0。若 `b` 平方自由，
\[
 \mu(bg)=\mu(b)\mu(g)1_{(g,b)=1}.
\]
物理单位条件 `(u,q)=1` 又给 `(b,q)=1` 与 `(g,q)=1`。因此非零射线上精确得到
\[
 \boxed{(g,bq)=1.}
\]

它不是 BV smooth factor。可以保持 projector 原样，并用 A006 已写出的 projected Davenport 机制；或用精确恒等式
\[
 1_{(g,bq)=1}=\sum_{d\mid(g,bq)}\mu(d)
\]
作有限 divisor-state 分解。前者更好，因为不需要把 `\tau(bq)` 误记成固定 logarithm。

这也给出一个 literal 反例，说明 full-weight BV 命题错误：若 `2|b`、`2\nmid q`，则 projector 在连续整数 `g` 上逐奇偶跳变，total variation 与块长同阶。

## 6. target-gcd 不随目标射线移动

good/bad split 使用
\[
 d=(N,q).
\]
固定 `q` 后它与 `h,u,g` 都无关。对 unit `u=bg`，ratio residue
\[
 Nh\bar u=N(ag)\overline{bg}\equiv Na\bar b\pmod q
\]
本身与 `g` 无关。因此 collision 条件仍是
\[
 q/d\mid h_1u_2-h_2u_1,
\]
并在 compact strict cell 由已核尺寸提升为真实比例相等。

所以 **standard target-gcd 不是 A026 的新 moving-selector 障碍**。需要另行审查的是 G981 所保留的其他 joint `(q,h)` gcd/local data；不能把二者混为一谈。

## 7. 真正未闭合的 literal `(q,h)` 物理数据

这里是本次敌对审计的停止点。

G981 §2 明确把 post-reciprocity coefficient 写成 schematic，并声明：actual Poisson coefficient retained，physical one-count/gcd/local data may depend jointly on `(q,h)`。Route445 又明确强调每个 separated atom 必须保留这些 discrete `(q,h)` data。

G857 对旧 hard-modulus `n` 的审计足以证明这些数据不会制造 arbitrary discrete **hard-`n`** selector；它没有证明当 `h` 自身沿 `ag` 变化时，所有 `(q,h)` 数据都只有有限 gcd/progression 结构。A005 也明确把这一点留作 formula-level ray-factorization lemma。

因此目前不能合法断言
\[
 c(q,ag)=B_{q,a,b}\Psi(g)
\]
且 `Psi` 没有额外 arithmetic selector。要闭合真实 A006 接口，最小需要逐项证明如下修复版：

> 对固定 physical `q`、固定 ray base `(sigma,a,b)` 和每个 separated product/Stieltjes atom，actual `(q,h)` discrete coefficient 在 `h=sigma ag` 上可写成有限（或总 `l^1` 代价已量化）的 gcd/congruence states
> \[
> \sum_j B_{q,a,b,j}\,1_{g\in\mathcal A_{q,a,j}}\Psi_{q,a,b,j}(g),
> \]
> 其中 `\mathcal A_{q,a,j}` 是可由 Davenport/projector 或普通 progression prefix 控制的 arithmetic state，`Psi_j` 满足上节 `L^C/D` ray-BV，且全部 `j` 的恢复成本在最终 logarithmic ledger 中明确计入。

只要这条 literal decomposition 证明出来，A006 的长短射线拼接可按 atom 级别接上真实 smooth weight；但当前指定/追到的原文仍未给出这一逐项公式。

## 8. 对 A006 完整区间接续的审查

任务要求主接口若成立则继续审 A006 完整物理区间。此次接口**没有完全成立**，所以按任务规则处理第一个可修复障碍而不假装扩题闭合。

已修复的部分是：

- fixed-h BV -> 改为 target-ray joint BV；
- h-dependent Stieltjes measure -> 在 atomization 前沿 ray 限制；
- moving product cutoff -> 保留 theorem variable，单 atom 只有 `O(1)` jumps；
- coprimality -> 精确 arithmetic projector `(g,bq)=1`；
- standard target-gcd -> ray scalar。

未修复的第一处 literal 障碍只剩 actual discrete `(q,h)` coefficient 的公式级展开及其 restoration 代价。故 A006 的 `log^{-1/8}` 结论仍保持 **CONDITIONAL**，不能由 A005/G857/Route445 自动升级为无条件真实物理结论。

## 9. 实际作用

A026 排除了一个危险但很具体的错误推理：
\[
\boxed{\text{fixed-}h\text{ BV} \not\Rightarrow \text{BV on }h=ag,u=bg.}
\]
同时也说明问题并非所有地方都坏掉：实际 G583 smooth formula 在正确次序下确实给 target-ray BV；product cutoff、coprimality、target-gcd 都有精确修复。真正剩余的是一个窄的、可单独验收的 physical-coefficient decomposition，而不是新的解析 Möbius 定理。

最小后继任务：**从产生 Route445/G1043 `c(q,h)` 的原始 one-count/gcd/local 定义逐项展开目标射线 `h=ag`，列出全部 arithmetic states，证明其总恢复代价，并与上面的 joint-BV atom 接合。**
