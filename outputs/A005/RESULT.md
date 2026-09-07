# A005 RESULT — 真实权重沿射线的变化量

交付状态：FINAL

数学状态：**PARTIAL PASS / literal full-weight factorization still OPEN at formula level.** 现有材料足以证明真实权重中所有已展开的 Poisson / smooth / Archimedean / Stieltjes 部分沿射线有可用于部分求和的有限 BV；互素条件可以精确保留为 `(g,bq)=1`，不应吸收入“光滑权重”。但 G981 (2.3) 仍把实际物理系数写成 schematic `b_{q,h}`，G857 (857.12) 仍把离散物理数据写成抽象 `D_h(r,s,m)`。因此，不能仅凭当前所列原文把**完整 literal** `W_q(ag,bg)` 宣称为“除了 `(g,bq)=1` 外没有任何 g-dependent 离散 selector”的已展开恒等式。需要一个很小的公式级 ray-factorization lemma 才能闭合这一接口。

## 1. 已核材料及其准确含义

只使用任务指定材料及它们明确引用的一层来源 G583：

- G857 §4–7：非 kernel 的 hard-variable 离散条件被分类；剩余 smooth/share/Archimedean 因子写成 `F_h`，并给出
  \[
  V_{HK}(F_h)\ll L^{C_*}(1+|h|/H)^4.
  \]
  其中 Poisson 频率满足
  \[
  |c_h|\ll (1+|h|/H)^{-12}.
  \]
- G858 §2、§6：强调“不是每个 cutoff 都常数”，正确说法是剩余 hard-variable 依赖属于 interval/BV smooth class；四维 Stieltjes 账本的保守 material 代价为 `(1+|h|/H)^4`。
- G981 §2：物理 packet 写为
  \[
  \frac1H\sum_h c_h\sum_{q\in\mathcal Q_{\rm phys}}b_{q,h}
  \sum_{n\asymp P}\Lambda(n)e_q(Nh\bar n),
  \tag{A005.1}
  \]
  但原文明确说 `(A005.1)` 中 `b_{q,h}` 是 schematic；只保证 actual Poisson coefficient 保留、physical one-count/gcd/local data 可 joint 依赖 `(q,h)`，且没有任意离散 hard-`n` dependence 留在 reciprocal kernel 外。
- G583 给出具体 `C^{12}` 实现：Poisson scalar `c_h` 沿任何 hard-variable ray 不变；直接 Abel 后 normalized smooth factors 的 variation mass 为 `O(1)`，Archimedean phase的固定阶导数只付 `(1+|h|/H)^j`。

因此：**现有材料证明的是“已分离 smooth 部分的 BV”，以及“physical nonsmooth data 对 hard product 不应有任意依赖”；它们没有给出一条逐项展开的 literal `W_q(u,v)` 公式。**

## 2. 射线上的显式 BV 账本

固定一个 factor-two hard cell、固定 `q\asymp Q`、`h`，并沿
\[
 u=ag,\qquad v=bg,\qquad G<g\le 2G,
\]
且在该 cell 上 `uv=abg^2\asymp P`。

把 reciprocal kernel `e_q(Nh\overline{uv})` 留在振荡核中，不把它误称为 BV 权。需要审查的非-kernel weight 分成以下几块。

### 2.1 Poisson scalar

G583/G857 的 Poisson 系数满足
\[
|c_h|\le C_w(1+|h|/H)^{-12}.
\tag{A005.2}
\]
对固定 `h`，它与 `g` 无关，所以
\[
\operatorname{TV}_g(c_h)=0.
\tag{A005.3}
\]
若把它计入射线权重，只是把整个 BV 范数乘上 `(1+|h|/H)^{-12}`。

### 2.2 smooth localizers / Route125 lift

对一个 normalized factor-two cell，典型 smooth 因子是
\[
\psi_1(ag/U)\psi_2(bg/V)\times(\text{normalized lift/share factors}).
\]
固定 cutoff 导数范数后，链式法则给
\[
\operatorname{TV}_{G<g\le2G}
\ll
1+\frac{aG}{U}+\frac{bG}{V}.
\tag{A005.4}
\]
在实际支撑 `ag\asymp U, bg\asymp V` 上，右边为 `O(1)`。G583 的 `1/\log(mf)` 等 lift 因子在 logarithmic coordinates 下同样具有 `O(1)` 的 Abel variation mass。

### 2.3 Archimedean reciprocity correction

在 G857 orientation 中，对 hard product `uv` 出现的 smooth reciprocity correction 可按
\[
E(g)=e\!\left(\frac{Nh}{q\,abg^2}\right)
\tag{A005.5}
\]
估计。于是
\[
|E'(g)|
\le 4\pi\frac{N|h|}{q\,ab\,g^3},
\]
故
\[
\operatorname{TV}_{G<g\le2G}E
\le
\frac{3\pi}{2}\frac{N|h|}{q\,abG^2}.
\tag{A005.6}
\]
在 `abG^2\asymp P, q\asymp Q` 上，利用
\[
\frac{NH}{QP}=1,
\]
得到
\[
\operatorname{TV}E\ll \frac{|h|}{H}.
\tag{A005.7}
\]
所以**直接一维 ray BV** 的 material 代价至多线性 `1+|h|/H`。若不重新做一维限制，而是直接继承 G857 已完成的四维 Stieltjes 分解，则可安全使用较粗的
\[
\|W^{\rm smooth}_{q,h}(ag,bg)\|_{BV_g}
\ll L^{C_*}(1+|h|/H)^4.
\tag{A005.8}
\]
两者不矛盾；`(A005.8)` 是已有四维账本，`(A005.7)` 是单条射线上的更锋利导数估计。

注意 G981 的 exact reciprocity (2.4) 把 `(A005.5)` 与原 reciprocal orientation 合并成 `e_q(Nh\bar n)`。在 **G981 reoriented form** 中，`e_q(Nh\overline{uv})` 必须留作振荡 kernel，不再计入 smooth `W_q` 的 variation。此时 `(A005.6)` 只是旧 orientation 的安全账本，不可重复收费。

### 2.4 Abel/Stieltjes 原子

G857 (857.20) 的一个 rectangle-prefix atom 只产生诸如
\[
1_{u\le u_0}1_{v\le v_0}
\]
之类的区间限制。沿 `u=ag,v=bg`，它变成
\[
1_{g\le \min(u_0/a,v_0/b)},
\]
故单 prefix 至多一个 jump；一个普通 interval 至多两个 jump。因此每个固定 Stieltjes atom 沿 ray 的离散 total variation 为 `O(1)`。若把全部 Stieltjes superposition 重新合并，其总绝对质量由 G857 的 `V_{HK}(F_h)` 控制，即仍可用 `(A005.8)`。

### 2.5 physical residual one-count

G857 §4.1 / G858 §2.1 只证明并使用一个关键事实：prescribed residual one-count 是 physical factor condition，不是 running hard `n` 的 selector。G981 §2 进一步把 reoriented packet 中的 physical one-count 放入 joint `(q,h)` data。

因此对固定 physical `q,h`，该 one-count **沿 hard ray g 是 scalar**，其 ray variation 为 0。它不需要也不应被“平滑化”。

### 2.6 h-dependent gcd/local data

G981 §2 明确允许 gcd/local data joint 依赖 `(q,h)`。只要使用该已声明的 reoriented discipline，并固定 `q,h`，这部分同样是 ray-scalar，variation 为 0。

但是：原文没有把 `b_{q,h}` 逐项展开，所以当前只能得到“按 G981 的 theorem-facing discipline 它不应依赖 hard ray”的结构结论；不能从 `(A005.1)` 本身逐项验出每个 local selector。

## 3. 互素部分必须精确保留

若 hard factorization 要求 `(uv,q)=1`，在 `u=ag,v=bg` 上，固定 base state 后其 g-dependent 部分至少是 `(g,q)=1`。在最低 short-`c` 原子中若 `c(bg)` 非零，还必须有 `b` squarefree 且 `(g,b)=1`，所以可以、也应该把两者精确合并为
\[
\boxed{(g,bq)=1.}
\tag{A005.9}
\]

这不是 BV smooth factor。精确有限算术分解是
\[
1_{(g,bq)=1}
=
\sum_{d\mid bq}\mu(d)1_{d\mid g}.
\tag{A005.10}
\]
若后继估计只能逐项三角化，成本至多 `\tau(bq)=N^{o(1)}`（当 `bq\le N^C`）；更好的投影 Möbius 引理可直接保留 `(A005.9)`，无需展开。

结论：**可以精确保留为 `(g,bq)=1`；绝不能把它吸进一个声称 smooth/BV 的 `W_q`。**

## 4. 最低 short-c 原子的实际接法

取任务给定最低 cell
\[
Z_0<u\le 2Z_0,
\qquad
c(u)=\mu(u)\frac{\log(u/Z_0)}{D},
\qquad
D=\log(Z_1/Z_0)=\eta\log N.
\tag{A005.11}
\]
只测试一个原子，把 short-c 放在 `u=bg`。若 `b` squarefree 且 `(g,b)=1`，则
\[
c(bg)
=
\mu(b)\mu(g)\,\lambda_b(g),
\qquad
\lambda_b(g):=\frac{\log(bg/Z_0)}{D}.
\tag{A005.12}
\]
在
\[
I_b=(Z_0/b,2Z_0/b]
\]
上，
\[
0\le \lambda_b(g)\le \frac{\log2}{D},
\qquad
\lambda_b'(g)=\frac1{Dg},
\]
所以
\[
\|\lambda_b\|_\infty\le\frac{\log2}{D},
\qquad
\operatorname{TV}_{I_b}(\lambda_b)\le\frac{\log2}{D}.
\tag{A005.13}
\]

若一个固定 `(q,h)`、固定 Stieltjes atom 已具有无额外离散 g-selector 的 smooth ray weight `W^{\rm sm}_{q,h}(ag,bg)`，则
\[
\|\lambda_b(g)W^{\rm sm}_{q,h}(ag,bg)\|_{BV_g}
\ll
\frac{L^{C_*}}{D}(1+|h|/H)^4
\tag{A005.14}
\]
由现有四维账本直接推出；若沿 ray 重新使用 `(A005.4)`–`(A005.7)`，可 sharpen 为
\[
\ll
\frac{L^{C}}{D}
\left(
1+\frac{aG}{U}+\frac{bG}{V}
+\frac{N|h|}{q\,abG^2}
\right),
\tag{A005.15}
\]
在实际 cell 上即
\[
\ll \frac{L^C}{D}(1+|h|/H).
\tag{A005.16}
\]
由于 `D=\eta L`，最低 cell 自带一个 `1/(\eta L)` 的 taper 尺度。

于是该单原子在**所需 ray-factorization 成立时**可写成
\[
\mu(b)
\sum_{g\in I_b\atop(g,bq)=1}
\mu(g)\,\lambda_b(g)\,
W^{\rm sm}_{q,h}(ag,bg)
\times(\text{保留的振荡 kernel}),
\tag{A005.17}
\]
而 `(A005.14)` 或 `(A005.15)` 正是普通部分求和需要的 BV 输入。

## 5. 当前不能宣称“full W_q 已闭合”的原因

第一处具体缺口有两种等价记法：

1. **G981 RESULT (2.3)**：`b_{q,h}` 明确标为 schematic。原文只规定它承载 actual physical `(q,h)` data，但没有逐项公式。
2. **G857 RESULT (857.12)**：离散 arithmetic data 写成抽象
   \[
   D_h(r,s,m),
   \]
   并在 (857.21) 中进入 joint pair coefficient；同样没有在本任务所列材料里逐项展开成 lowest-short-c ray 的 `(a,b,g)` 变量。

因此我们已经证明：

- Poisson scalar：ray TV = 0；
- smooth/localizer：ray TV = `O(1)` on support；
- Archimedean correction：显式 `O(N|h|/(qabG^2))=O(|h|/H)`；
- Stieltjes atom：每 atom `O(1)` jumps；
- physical one-count 和按 G981 discipline 的 `(q,h)` local data：固定 `q,h` 时 ray scalar；
- coprimality：精确保留 `(g,bq)=1`；
- lowest taper：BV 大小 `\asymp D^{-1}`。

但没有一个 literal formula 允许我独立核对“`b_{q,h}` / `D_h` 中绝无另一个依赖 g 的离散 selector”。G981 的 prose 结构声明强烈支持这一点，但本题要求的是**真实权重直接审查**，故不把 schematic discipline 升格为逐项恒等式。

## 6. 最小后继引理

只需要补下面这一条，不必重做整条 U1：

> **Ray-factorization lemma（最小缺口）**。对一个固定 physical `q\asymp Q`、material `h`、固定 equality/Vaughan/Stieltjes atom 和最低 short-c placement `u=bg`，把实际 coefficient 从原始 one-count/Poisson/gcd/local 定义逐项展开，证明在 `u=ag,v=bg` 或对应的两 hard factors 上可精确写成
> \[
> B_{q,h,a,b}^{\rm phys}
> \;1_{(g,bq)=1}\;\Psi_{q,h,a,b}(g),
> \]
> 其中 `B_{q,h,a,b}^{phys}` 与 g 无关，`\Psi` 没有额外 arithmetic selector，并满足
> \[
> \|\Psi\|_{BV(G,2G]}
> \ll L^C\left(1+\frac{aG}{U}+\frac{bG}{V}+\frac{N|h|}{qabG^2}\right)
> \]
> （或直接给保守 `L^{C_*}(1+|h|/H)^4`）。

一旦这条公式级 lemma 补出，最低 short-c 原子 `(A005.17)` 就获得完整的 BV/有限算术分解接口；本 A005 不再需要别的物理展开。

## 7. 对原问题的实际作用

A005 的正面信息很明确：**BV 本身不是当前主要障碍。** 已展开 smooth 部分甚至在单条 ray 上只付 `O(1+|h|/H)`，最低 taper 再给 `D^{-1}`；Stieltjes jumps 也是有限的。真正要禁止的是两个偷换：

1. 把 `(g,bq)=1` 或别的离散 selector 伪装成 smooth weight；
2. 因为 G857/G981 的 prose 说“no arbitrary hard-n selector”就跳过 literal `b_{q,h}` / `D_h` 展开。

所以本次最准确结论是：
\[
\boxed{\text{smooth-ray BV = PROVED; coprimality = exact finite arithmetic; literal full }W_q\text{ ray factorization = one lemma OPEN.}}
\]
