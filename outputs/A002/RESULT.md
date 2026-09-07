# A002 — 最低短系数的精确射线恒等式

交付状态：FINAL

数学状态：**本任务限定的代数恒等式已闭合（PROVED in declared domain）**。这只闭合最低短 `c` cell 的有符号射线分解与精确 `L^2` 恒等式；**不**估计射线内 Möbius 和，不推出 reciprocal covariance 节省，Goldbach 全局问题仍 OPEN。

## 1. 结论

固定本任务的一只实际 atom 与物理模数 `q`。令 `S_q` 表示该 atom 中所有实际允许的 `(h,u)` 对：它包含原来的正/负 `h` 范围、dyadic/smooth 选择器以及任何保留下来的 `(q,h)` 物理选择器。以下绝不把这些选择器从 `g` 上抹掉。

在最低 cell

\[
Z_0<u\le 2Z_0,
\]

并在继承的“大 `N`”范围使 `2Z_0<Z_1`（更一般地可把上端写成 `min(2Z0,Z1)`）时，父级输入给出

\[
c(u)=\mu(u)\frac{\log(u/Z_0)}D,
\qquad D=\log(Z_1/Z_0).
\tag{1}
\]

从

\[
\Gamma_q(z)
=\sum_{\substack{(h,u)\in S_q\\(u,q)=1\\Nh\bar u\equiv z\pmod q}}
 c(u)W_q(h,u)
\tag{2}
\]

出发，每个 `h\ne0,u>0` 唯一写成

\[
h=\sigma ag,\qquad u=bg,\qquad
\sigma\in\{+1,-1\},\quad a,b,g\ge1,\quad (a,b)=1,
\tag{3}
\]

其中 `g=(|h|,u)`。当 `(bg,q)=1` 时，`b,g` 都是模 `q` 单位，且

\[
h\overline u
=\sigma ag\,\overline{bg}
\equiv \sigma a\bar b\pmod q.
\tag{4}
\]

因此同一条**有符号约分射线** `(sigma;a,b)` 上，ratio residue 与尺度 `g` 完全无关。

定义该射线的实际系数

\[
\boxed{
C_q(\sigma;a,b)
:=\sum_{\substack{g\ge1\\Z_0<bg\le2Z_0\\
(\sigma ag,bg)\in S_q\\(bg,q)=1}}
 c(bg)W_q(\sigma ag,bg).
}
\tag{5}
\]

这里原始 `W_q(\sigma ag,bg)`、所有 `h` 选择器和它们对 `g` 的依赖全部保留。

由 (1)，`mu(bg)` 的平方自由结构可以精确拆开：

- 若 `b` 非平方自由，即 `mu(b)=0`，则对所有 `g` 都有 `mu(bg)=0`，故
  \[
  \boxed{C_q(\sigma;a,b)=0.}
  \tag{6}
  \]
- 若 `b` 平方自由但 `(b,q)>1`，则 `(bg,q)=1` 无解，仍有 `C_q=0`。
- 若 `b` 平方自由且 `(b,q)=1`，使用恒等式
  \[
  \mu(bg)=\mu(b)\mu(g)\,1_{(g,b)=1}
  \tag{7}
  \]
  （非平方自由 `g` 已由 `mu(g)=0` 自动杀掉），得到完整公式
  \[
  \boxed{
  C_q(\sigma;a,b)
  =\frac{\mu(b)}D
  \sum_{\substack{Z_0/b<g\le2Z_0/b\\(g,bq)=1\\
  (\sigma ag,bg)\in S_q}}
  \mu(g)\log\frac{bg}{Z_0}\,
  W_q(\sigma ag,bg).
  }
  \tag{8}
  \]

注意没有任何理由加入 `(a,g)=1` 或 `(a,q)=1`；这些不是约分 `(a,b)=1` 或 `(u,q)=1` 的后果。

令

\[
z_q(\sigma;a,b):=\sigma Na\bar b\pmod q.
\tag{9}
\]

则 (2) 精确重写为

\[
\boxed{
\Gamma_q(z)
=\sum_{\substack{\sigma=\pm1,(a,b)=1\\(b,q)=1}}
 1_{z_q(\sigma;a,b)=z}\,C_q(\sigma;a,b),
}
\tag{10}
\]

求和只需遍历实际 support 中出现过的有限条射线。

## 2. good target-gcd 如何把模碰撞提升为真实射线相等

设

\[
d=(N,q),\qquad q'=q/d.
\]

若两个实际对 `(h_i,u_i)` 给出同一 residue，则因 `(u_1u_2,q)=1`，

\[
Nh_1\bar u_1\equiv Nh_2\bar u_2\pmod q
\]

等价推出

\[
q\mid N(h_1u_2-h_2u_1),
\]

而消去 `d` 后精确等价于

\[
\boxed{q'\mid h_1u_2-h_2u_1.}
\tag{11}
\]

继承的 good target-gcd 条件是 `d\le N^{1/8}`，而 `q\asymp Q=N^{1/2}`，故

\[
q'\gg N^{3/8}.
\tag{12}
\]

在固定紧集 `K\Subset(9/16,7/12)` 的严格指数 cell 上，继承的几何界为

\[
|h_1u_2-h_2u_1|
\ll N^{3\beta/2-1/2}(\log N)^B
=o(N^{3/8}).
\tag{13}
\]

因此对充分大 `N`，右端绝对值严格小于 `q'`。由 (11) 只能有

\[
\boxed{h_1u_2=h_2u_1.}
\tag{14}
\]

把两边写成 (3)：

\[
\sigma_1a_1b_2=\sigma_2a_2b_1.
\tag{15}
\]

因为 `a_i,b_i>0` 且各自约分，(15) 强迫

\[
\sigma_1=\sigma_2,\qquad a_1=a_2,\qquad b_1=b_2.
\tag{16}
\]

所以在本任务的 good gcd + strict cell 上，映射

\[
(\sigma;a,b)\longmapsto z_q(\sigma;a,b)
\]

在实际出现的有符号约分射线上是**注入的**。不同 `g` 可以而且会落在同一射线上；这正是 (8) 中必须先做的射线内带符号求和。

## 3. 精确平方和恒等式

取未归一化范数

\[
\|\Gamma_q\|_2^2:=\sum_{z\bmod q}|\Gamma_q(z)|^2.
\tag{17}
\]

由 (10) 和上一节的射线注入性，每个 residue 至多承载一条实际有符号约分射线，于是得到本任务所需的严格恒等式

\[
\boxed{
\|\Gamma_q\|_2^2
=\sum_{\text{actual signed reduced rays }(\sigma;a,b)}
 |C_q(\sigma;a,b)|^2.
}
\tag{18}
\]

将 (8) 代入，等价地，对于平方自由且 `(b,q)=1` 的射线，贡献为

\[
\boxed{
\frac1{D^2}
\left|
\sum_{\substack{Z_0/b<g\le2Z_0/b\\(g,bq)=1\\
(\sigma ag,bg)\in S_q}}
\mu(b)\mu(g)\log\frac{bg}{Z_0}
W_q(\sigma ag,bg)
\right|^2,
}
\tag{19}
\]

其余射线贡献为零。

这与“先对每个 `(h,u)` 取绝对值平方”不同：同一射线的多个 `g` 必须在绝对值平方**之前**相加，因此 (18) 完整保留了最低 cell 中真正尚未估计的 Möbius 射线内抵消。

## 4. 若脱离 strict-lift 域，正负射线何时会模 `q` 合并

对两条有符号约分射线 `r_i=(sigma_i;a_i,b_i)`，由 (9) 可直接得到精确碰撞条件

\[
z_q(r_1)=z_q(r_2)
\iff
\boxed{q'\mid \sigma_1a_1b_2-\sigma_2a_2b_1.}
\tag{20}
\]

特别地，一条正射线 `(+,a_+,b_+)` 与一条负射线 `(-,a_-,b_-)` 合并当且仅当

\[
\boxed{q'\mid a_+b_-+a_-b_+.}
\tag{21}
\]

在本任务 good + strict 域中，该正整数严格小于 `q'`，所以 (21) 不可能发生。若没有尺寸提升，则确实可能发生；例如 `q'=5` 时，`(+;1,1)` 与 `(-;4,1)` 的 residue 相同。

此时不能再写 (18)。正确的无条件修复是按 residue 等价类先合并：令 `R_q(z)` 为所有满足 `z_q(r)=z` 的实际射线，则始终有

\[
\boxed{
\|\Gamma_q\|_2^2
=\sum_{z\bmod q}
\left|\sum_{r\in R_q(z)}C_q(r)\right|^2.
}
\tag{22}
\]

只有在证明这些等价类都是单点后，(22) 才能化为裸射线平方和 (18)。单纯把正、负 `h` 分开估计并不能恢复总向量的精确平方和，因为若它们共享 residue，仍存在正负向量之间的交叉项。

## 5. 端点与适用域

1. `u=Z0` 不在 cell；`u=2Z0` 按任务定义包含。若尚未进入 `2Z0<Z1` 的大 `N` 区间，则把所有公式中的上端 `2Z0` 改成 `min(2Z0,Z1)` 即保持精确。
2. `(bg,q)=1` 是定义 `\bar u` 和 completion support 的真实条件，不能在射线化时删除。
3. `b` 非平方自由会杀掉整条射线；`g` 非平方自由由 `mu(g)=0` 自动杀掉；`(g,b)=1` 是 `mu(bg)` 非零的必要条件。
4. 所有实际 `h` 选择器和 `W_q(\sigma ag,bg)` 必须留在 `g`-和内部；把它们替成只依赖 `(a,b)` 的系数不是本恒等式的一部分。

## 6. 所用且未重证的父级输入

仅使用任务包指定材料中的以下父级事实：

- `TAPER.md` §2：`P,Q,H`、`eta,Z0,Z1,D` 与物理 atom 纪律；
- `TAPER.md` §4：good target-gcd 删除后的 `d=(N,q)\le N^{1/8}`，以及 strict `beta<7/12` 下交叉差 `o(N^{3/8})` 的提升条件；
- `TAPER.md` §7：最低边界公式 `c(n)=mu(n)log(n/Z0)/D`；
- `GEOMETRY.md` G981 §2、§4：物理一次计数纪律、保留 `(q,h)` 选择器、`(u,q)=1` 和 `Gamma_q(z)` 的 ratio-residue 定义。

这些输入在 A002 中视为已声明父级输入，未重新证明其解析来源。

## 7. 对原问题的实际作用

A002 把 TAPER §7 的粗 ratio-energy 视角精确化为“**实际有符号约分射线系数的平方和**”。因此最低短 `c` cell 的 `\|Gamma_q\|_2^2` 不需要把同一射线内不同 `g` 先正化；潜在的新资源恰好集中在 (8)/(19) 的带 `mu(g)`、原 `W_q` 和物理 `h` 选择器的射线内和。

但本任务没有估计这些和，所以没有得到新的 `H^{-theta}`、对数节省或全局 Goldbach 推进。

**最小后继任务（若需要）**：在不抹掉 `W_q(\sigma ag,bg)` 与物理 `h` 选择器的前提下，对 (8) 的实际 Möbius 射线和建立可统一求和的非平凡平方平均；在此之前不得把 (18) 宣称为节省本身。
