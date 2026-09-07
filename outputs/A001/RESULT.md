# A001 — 物理 h 选择器清单

交付状态：FINAL

数学状态：**接口未闭合，但已定位两类确定的沿射线算术限制与第一处缺失公式。** 现有祖先摘录不足以证明“所有 h 离散选择器均已列尽”；特别是 G857 的 `D_h(r,s,m)` 与 G981 的 `b_{q,h}` 都没有实际展开。

## 0. 记号消歧

任务要考察射线
\[
h=a g,\qquad u=b g.
\]
为避免与祖先中多个同名 `a,u,g,p` 冲突，下面暂写成
\[
h=a_0G,\qquad u_{\rm cell}=b_0G,
\]
其中 `G` 就是任务中的射线变量 `g`。

还必须区分：

- `p_phys`：G981 §2 中物理分解 `q=r p_phys` 的唯一 giant prime；
- `lambda_V`：G583 §4 中 hard-variable Vaughan 卷积 `B(n)=sum_{d lambda_V k=n} mu(d)Lambda(lambda_V)` 的 `Lambda` 变量；它不是 `p_phys`；
- `u_cell`：任务包给出的真实 sieve/cell 变量，最低 cell 上 `c(u_cell)=mu(u_cell) log(u_cell/Z0)/D`；
- `u_I,v_I`：Irving numerator-gcd descent 的两个 gcd 状态，和 `u_cell` 完全不是同一变量。

## 1. 可供后续证明直接使用的选择器表

| # | 原始因子/条件 | 所属变量与符号 | h 依赖 | 代入 `h=a0 G, u_cell=b0 G` 后 | 分类 | 依据/状态 |
|---|---|---|---|---|---|---|
| 1 | 物理 one-count：`r=t1...t7` 落在七个规定 prime windows，且 `q=r p_phys` 取唯一 giant prime | `r,p_phys,q`；物理符号含 `mu(q)`，one-count 为确定性 | **无** | 对 `G` 固定，不产生射线选择器 | 固定于 `G` | PHYSICAL G858 §2.1；GEOMETRY G981 §2；G583 §4/§9 说明 `mu(q)` 符号保留且 one-count deterministic |
| 2 | 最低 cell 真实系数 `c(u_cell)=mu(u_cell) log(u_cell/Z0)/D`, `Z0<u_cell<=2Z0` | `u_cell`；符号 `mu(u_cell)` | 原来不依赖 h，但射线化后与 h 共用 `G` | `c(b0G)=mu(b0G) log(b0G/Z0)/D`，且 `Z0<b0G<=2Z0`。非零要求 `b0G` squarefree；若 `b0` 已 squarefree，则还要求 `(G,b0)=1` 且 `G` squarefree | **算术 + 区间** | A001 任务包定义。此项虽不是原始 h-selector，却是射线化后必带的 `G` 算术权，后续不能丢 |
| 3 | Poisson material core `|h|<=H L^4`，权 `c_h` 且 `|c_h| <= C(1+|h|/H)^(-12)` | `h` | 是，但为平滑/截断 | `|G|<=HL^4/|a0|`（`a0!=0`）；`c_{a0G}` 为衰减权 | 区间/BV，不是算术 selector | G583 §3, (G583.19)–(G583.24) |
| 4 | `h=0` principal packet 单独删除/处理 | `h` | 是，离散二分 | 若 `a0!=0` 且取非零射线 `G`，整条射线都不进入；若 `a0=0`，整条都在 principal packet | 固定于射线方向，不是移动同余类 | G583 §9 |
| 5 | hard prime target exception `n | N h` | hard modulus `n~P`，固定 target `N` | 表面依赖 h | material 范围中 `|h|<n`（固定幂裕量），故非零 h 时 `n|Nh => n|N`。于是与 `G` 无关；且 `P>N^(1/2)` 时 hard box 至多一个这样的 prime | 固定 target 例外 | PHYSICAL G857 §4.3；G858 §2.3 |
| 6 | giant physical prime dividing material numerator：`p_phys | N h` | `p_phys` 属于物理 `q=r p_phys` | 表面依赖 h | 祖先已把它归为 fixed-target exceptional family；不作为正密度 `G` selector 使用 | 固定 target 例外 | G583 §5.2、§9。这里不能把 `p_phys` 与 hard Vaughan 的 `lambda_V` 混同 |
| 7 | Irving 第一层 numerator gcd `u_I=(ell,Nh)` | reciprocal/pair 变量 `ell` 与 numerator `Nh` | **是，真正离散** | `u_I(G)=(ell,N a0 G)`。对任意 prime `rho|ell` 且 `rho∤Na0`，`rho|u_I(G)` 当且仅当 `rho|G`。固定 gcd stratum 等价于一组对 `G` 的整除/不整除条件 | **沿 G 的算术 gcd/互素选择器** | PHYSICAL G858 §2.4；G857 §4.4。祖先“与 running modulus n 无关”只表示可放入 pair coefficient，不能推出与 h/G 无关 |
| 8 | Irving 第二层 numerator gcd `v_I=(m,Nh/u_I)` | pair 变量 `m`、第一层 `u_I`、numerator `Nh` | **是，真正离散且嵌套** | 固定第一层后，`v_I(G)=(m,Na0G/u_I(G))`；再次给出对 `G` 的 prime-by-prime 整除/避免条件 | **沿 G 的算术 gcd/互素选择器** | PHYSICAL G858 §2.4；G583 §5.2 给出相应 reciprocal weights `u_I^(-5/4)v_I^(-3/2)`。绝对可和不等于 selector 不存在 |
| 9 | 原 Route125 gcd 层，G583 记作 `g0=(a,m)` 并按 `g0|N` 聚合 | 祖先 `g0`（不是射线 `G`） | 按已读摘录作为 target-only 层处理 | 不产生移动的 `G` 选择器 | 固定 target gcd | G583 §5.1。该节没有重新定义其 `a`，所以这里只采用其明确写出的 `g0|N` 聚合事实，不把它和射线 `a0` 或 Irving 的 `a=Nh` 混同 |
|10| coprimality with hard modulus `(n,rsm)=1` | hard prime `n` 与 reciprocal product | 无 h | 物理 support 上因 `rsm~Q0<P~n` 自动；扩大到 Irving integer-modulus family 后由 theorem-facing coprimality处理 | 固定/互素，但非 G-selector | PHYSICAL G857 §4.2；G858 §2.2 |
|11| reciprocal oscillation `e_n(-Nh overline{ell m})`，等价 orientation `e_q(Nh overline n)`；Archimedean correction `e(Nh/(rsmn))` | `h,n,q,ell,m` | 是 | 相位变成对 `G` 的线性振荡 `e_n(-Na0G overline{ell m})` / `e_q(Na0G overline n)`；Archimedean因子同样随 `G` 平滑振荡 | **核/振荡，不是离散 selector** | G857 §4.5、§5；G981 (2.3)–(2.4)；G583 §3 |
|12| remaining support/localizer `F_h(n/P,r/R,s/S,m/M)` | smooth/share/localizer + h | 是，但祖先声称 arithmetic data 已移出 | `h=a0G` 后只允许当区间/BV 权处理；硬边界是 Stieltjes jump | 区间/BV | PHYSICAL G857 §5–6；G858 §2.7。这里只接受“F_h 内部是 BV/smooth”这一父级输入，不把它扩大成对 `D_h` 的结论 |
|13| hard-variable Vaughan family `B(n)=sum_{d lambda_V k=n, d<=U,lambda_V<=V} mu(d)Lambda(lambda_V)` | hard `n`；`d,lambda_V,k` | 基础卷积本身无 h | 对 `G` 固定；任何 h 算术耦合若出现，只能来自随后 numerator-gcd/local coefficient，而不是把 `lambda_V` 当成 `p_phys` | 固定于 G | G583 §4 (G583.27)；PHYSICAL G857 §4.6 / G858 §2.6 关于 hard `Lambda(n)` reassembly |
|14| `D_h(r,s,m)` / `b_{q,h}` 中“全部离散物理算术/local data” | joint coefficient | **未知；可能含 h 离散条件** | **无法判定是否还有新的 `G` 同余/gcd/局部条件** | **OPEN 接口缺口** | G857 §5 只定义抽象 `D_h`；G981 (2.3) 明说 `b_{q,h}` schematic 且 physical one-count/gcd/local data 可 joint depend on `(q,h)` |

## 2. 最重要的核查结论

### 2.1 “与旧 hard n 无关”不能推出“与 h 无关”

G857 §4.4 / G858 §2.4 的论证只足够说明 Irving numerator gcd 状态
\[
u_I=(\ell,Nh),\qquad v_I=(m,Nh/u_I)
\]
不依赖 **running theorem modulus `n`**，因此可以塞入 theorem-facing pair coefficient。它们显然仍随 `h` 变化。

沿射线 `h=a0G`，第一层已经变成
\[
u_I(G)=(\ell,Na_0G).
\]
逐 prime 看最清楚：若 `rho|ell` 且 `rho∤Na0`，则
\[
rho|u_I(G) \iff rho|G.
\]
所以这是真正的沿 `G` 算术限制，而不是 BV/interval 权。第二层 `v_I` 在固定 `u_I` stratum 后同理，并且是嵌套的。

G583 给出的 `u_I^{-5/4}v_I^{-3/2}` 绝对可和权说明这些 gcd strata 可能容易聚合；**它不允许在射线证明里把 strata 当作不存在。**

### 2.2 最低 cell 的 `mu(u_cell)` 也是射线算术权

任务包给出的真实最低 cell 不是一个纯 smooth 权：
\[
c(u_{\rm cell})=\mu(u_{\rm cell})\frac{\log(u_{\rm cell}/Z_0)}D,
\qquad Z_0<u_{\rm cell}\le2Z_0.
\]
代入 `u_cell=b0G` 后，`mu(b0G)` 的平方自由性与符号直接落在 `G` 上；同时 `Z0<b0G<=2Z0` 是普通区间限制。

因此后续若做 `G` 上的抵消，至少要同时容纳：

1. `mu(b0G)` / squarefree-local 条件；
2. `u_I(G),v_I(G)` 的 gcd strata；
3. reciprocal phase 对 `G` 的振荡；
4. material/localizer 的区间/BV 权。

不能只留下第 3 项。

## 3. 第一处缺失公式

第一处足以阻止“穷尽清单”成立的缺口就在 **PHYSICAL / G857 §5**：

\[
D_h(r,s,m)
\]
被定义为“all discrete physical arithmetic”，但没有给出乘积/卷积展开。随后 **GEOMETRY / G981 (2.3)** 的
\[
b_{q,h}
\]
又明确标成 schematic，并明确允许 physical one-count/gcd/local data 对 `(q,h)` 联合依赖。

因此目前不能排除 `D_h` / `b_{q,h}` 里还藏有例如

- `(h,\cdot)=1` 或固定 gcd stratum；
- 某个 divisor `d|Nh`；
- `h` 模某个物理因子的 residue/local condition；
- 与 `u_cell` 同时出现的 local selector；
- 其他只对 hard `n` 独立、但仍对 `h` 离散变化的条件。

这些只是“可能类型”，不是声称它们实际存在。

### 最短所需补充

只需补 **一条实际 U1 coefficient 的精确公式**，无需再展开整个祖先链：把 `D_h(r,s,m)` 或等价的物理 `b_{q,h}` 在取得绝对值/正范数之前展开成所有 indicator、gcd strata、Möbius/root-number sign 与 localizer 的乘积/有限和，并明确

1. 每个含 `h` 或 `Nh` 的因子；
2. `u_cell` 在 `q,r,s,m` 中究竟是哪一坐标/因子或如何嵌入；
3. 哪些 factor 是 smooth/BV，哪些是 arithmetic indicator/sign；
4. `p_phys` 与 hard-Vaughan `lambda_V` 的变量对应。

有这一个展开式，就可以机械地把每个 h-discrete factor 代入 `h=a0G,u_cell=b0G`，把表 #14 拆成闭合的有限清单。

## 4. 本次实际作用

A001 已否定一种会导致后续证明失真的接口简化：

\[
\boxed{\text{hard-}n\text{ independence }\not\Rightarrow\text{ h-independence}.}
\]

已确认至少两层 Irving numerator-gcd 状态在射线化后是 `G` 的真实算术选择器；最低 cell 的 `mu(b0G)` 也是沿射线算术权。另一方面，material cutoff、smooth localizer 与 Archimedean factor 只产生区间/BV/振荡依赖；`n|Nh` 与 giant-prime target exception 在已给 size/fixed-target 输入下压成固定 target 例外，不产生正密度 `G` selector。

但由于实际 `D_h/b_{q,h}` 未展开，**物理 W 尚未定义到足以证明“以上就是全部选择器”的程度。**

## 5. 未重证的父级输入

- compact `beta` strip 上 `H<P` 的固定幂裕量；
- G673 的 exact nonprincipal kernel / target-exception处理；
- G583 的 concrete Poisson decay、material core 与 gcd reciprocal weights；
- G923/G981 的物理 `q=r p_phys` one-count 与 reciprocity orientation；
- G857/G858 对 `F_h` 的 fixed-dimensional BV/Stieltjes 可分离性。

## 6. 最小后继任务

只做一个接口补全：**找到并抄出实际 U1 pre-norm coefficient（`D_h` 或 `b_{q,h}`）的精确展开式，标注所有出现 `h,Nh,u_cell` 的离散因子；不要证明抵消。** 然后把本表 #14 拆完即可。
