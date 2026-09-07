# A027 — 带 gcd 选择器的 Möbius 射线定理

交付状态：FINAL

数学状态：**PROVED（确认的 Irving 两层 numerator-gcd 选择器的射线定理）；真实 Route445 整体应用仍继承 A006 的 raywise-BV/物理系数接口条件。**

## 1. 实际需要处理的 gcd 选择器

A001 已确认，在一-copy Irving 入口中真正随 `h` 离散变化的两层 numerator gcd 是
\[
d=(\ell,Nh),\qquad e=(m,Nh/d),
\]
而 G857/G858 回到 Irving 原证明核对了这正是 source-internal gcd descent：先取 `(ell,a)=u`，再取 `(m,a/u)=v`，其中 source numerator `a=Nh`。沿目标射线
\[
h=a_0g,\qquad u_{\rm cell}=b g,\qquad (a_0,b)=1,
\]
写
\[
M:=Na_0.
\]
于是实际选择器变为
\[
d=(\ell,Mg),\qquad e=(m,Mg/d).
\tag{1}
\]
G527/G583 对 Irving **critical second branch** 的 transformed lengths 直接给出真实 source 权重
\[
\boxed{d^{-5/4}e^{-3/2}}.
\tag{2}
\]
这不是声称原始 physical coefficient 本身含有该幂；它是 gcd descent 后绑定 source term 的真实缩放因子。以下在需要聚合 critical-branch gcd strata 时保留它，而不是粗换成 divisor-count。正因为如此，该绑定分支的大 gcd 尾部可无额外 `N^{o(1)}` 关闭。对 Irving 第一 source branch，单层 prime-sensitive 情形的真实缩放是 `d^{-1}`，其 divisor sum 只需 `O(log log N)`；一般两层第一分支不在本题宣称零额外 log。

此外允许同时保留 A006 的一个固定 coprimality selector `(g,R_0)=1`（例如最低 cell 中来自单位条件的固定模数部分）。本文不使用 A005 的错误射线 BV 推论。

## 2. 单层 exact gcd 分解

先处理一般固定整数 `M,q` 与 `d|q`。置
\[
c=(d,M),\qquad t=\frac d c,\qquad M_1=\frac M c.
\tag{3}
\]
则有精确等价
\[
\boxed{
(Mg,q)=d
\iff
\begin{cases}
(M_1,q/d)=1,\\
g=tk,\\
(k,q/d)=1
\end{cases}}
\tag{4}
\]
（当然还需 `d|q`；若兼容条件失败则该 stratum 为空）。

证明只需逐素数估值，或直接用
\[
d\mid Mg,\qquad (Mg/d,q/d)=1.
\]
因为 `c=(d,M)`，条件 `d|Mg` 等价于 `t|g`；写 `g=tk` 后
\[
\frac{Mg}{d}=\frac{M}{c}k=M_1k,
\]
所以精确 gcd 条件就是 `(M_1,q/d)=1` 与 `(k,q/d)=1`。

对应的固定除数 / Möbius projector 形式为
\[
1_{(Mg,q)=d}
=1_{d|q}
1_{(M_1,q/d)=1}
1_{t|g}
\sum_{\substack{r\mid q/d\\r\mid g/t}}\mu(r).
\tag{5}
\]
注意真正压缩射线长度的是
\[
\boxed{t=d/(d,M),}
\]
不是原始 `d`。若 `d` 的大部分已经包含在固定 `M=Na_0` 中，它不会缩短 `g`-长度；这点必须保留，不能粗写成 `g=d k`。

## 3. 两层 Irving gcd 的精确迭代

固定第一层 `d|ell`，定义
\[
c_1=(d,M),\quad t_1=d/c_1,\quad M_1=M/c_1.
\tag{6}
\]
第一层非空当且仅当
\[
(M_1,\ell/d)=1,
\tag{7}
\]
且此时 `g=t_1k`, `(k,ell/d)=1`。

第二层要求
\[
e=(m,Mg/d)=(m,M_1k).
\]
这与 Irving 原 TeX 266–282 行完全对应：第一层写 `(ell,a)=u`, `ell=uk`, `a=ub` 并留下 `(k,b)=1`；第二层写 `(m,b)=v`, `m=vj`, `b=cv` 并留下 `(k,vc)=1,(j,c)=1`。下面的兼容条件正是这些 source coprimality 条件沿 `a=Mg` 的展开，并非新增假设。
定义
\[
c_2=(e,M_1),\quad t_2=e/c_2,\quad M_2=M_1/c_2.
\tag{8}
\]
第二层非空当且仅当
\[
(M_2,m/e)=1,
\tag{9}
\]
且 `k=t_2n`, `(n,m/e)=1`。同时第一层遗留的 `(k,ell/d)=1` 强制
\[
(t_2,\ell/d)=1,\qquad (n,\ell/d)=1.
\tag{10}
\]
因此设
\[
T:=t_1t_2,
\tag{11}
\]
在兼容条件 (7),(9),(10) 下，(1) 精确等价于
\[
\boxed{
g=Tn,\qquad
(n,(\ell/d)(m/e))=1.}
\tag{12}
\]
若还带固定 `(g,R_0)=1`，则额外要求 `(T,R_0)=1`，并给 `(n,R_0)=1`。

## 4. 与最低 cell 的真实 Möbius 权融合

最低 cell 有
\[
c(bg)=\mu(bg)\frac{\log(bg/Z_0)}D,
\qquad D=\log(Z_1/Z_0)=\eta\log N.
\tag{13}
\]
在 `g=Tn` 后，若 `\mu(bT)=0`，整个 stratum 自动为零；否则
\[
\mu(bTn)=\mu(bT)\mu(n)1_{(n,bT)=1}.
\tag{14}
\]
故两层 gcd stratum 上的真实 signed ray sum 精确化为
\[
\frac{\mu(bT)}D
\sum_{n\in I/T}
\mu(n)
1_{(n,R_{d,e})=1}
\log\frac{bTn}{Z_0}
W_{d,e}(Tn)e(\xi Tn),
\tag{15}
\]
其中
\[
R_{d,e}:=bT R_0\frac\ell d\frac m e
\tag{16}
\]
可换成其 radical，而 `I` 是原 `g`-block 与 `Z_0<bg<=2Z_0`, `0<|a_0g|<=H` 等区间条件的交。

最重要的模数预算是
\[
T\frac\ell d\frac m e
=t_1t_2\frac\ell d\frac m e
\le \ell m,
\tag{17}
\]
因为 `t_1<=d,t_2<=e`。故
\[
\boxed{R_{d,e}\le bR_0\ell m.}
\tag{18}
\]
所以 gcd 分层不会把 projected Davenport 的 modulus 放大成 `de` 倍。只要原物理尺度给 `bR_0\ell m<=N^C`（任意固定 `C` 即可），A003 对所有 strata 统一适用。Route445/Irving 尺度中 `b<=2Z_0<=N^{1/10+o(1)}` 且 `\ell m\asymp N^{1/2}`；即使再带一个 `R_0<=N^{O(1)}`，仍只是固定幂模数。

## 5. 带真实 gcd 权的长射线定理

固定 `1/2<rho<1`，令
\[
G_0=\exp((\log N)^\rho).
\tag{19}
\]
考虑 `G<g<=2G`。假设对所有合法 `(d,e)`，剥离显式 gcd 权后与 A006 同样一致有
\[
\|W_{d,e}\|_\infty\ll1,
\qquad
\operatorname{Var}_G(W_{d,e})\ll (\log N)^B.
\tag{20}
\]
这是 A006 已明确要求的 raywise-BV 接口，只是现在允许 `W` 依赖 gcd stratum。短区间计数只使用第一条，长区间 Abel 才付第二条的 `L^B`。

若
\[
X_{d,e}:=G/T\ge G_0,
\tag{21}
\]
则 A003 的 projected Davenport（模数由 (18) 控制）和 Abel summation给出，对任意固定 `A_p`，
\[
|S_{d,e}(G)|
\ll
\frac GT(\log N)^{B-A_p-1}.
\tag{22}
\]
这里 `D^{-1}=(\eta\log N)^{-1}` 是真实 taper 因子；若 `eta` 视为固定参数即给 `-1` 个 `log N` 次幂，常数保留 `eta^{-1}`。`log(bTn/Z_0)` 在最低 cell 上有 `O(1)` 大小与变差。

现在保留 G583 的真实权重并对 strata 求和：
\[
\sum_{d,e\ge1}d^{-5/4}e^{-3/2}<\zeta(5/4)\zeta(3/2)<\infty.
\tag{23}
\]
因此所有满足 (21) 的 gcd strata 合计仍只有
\[
\boxed{
S_{\rm gcd,long}(G)
\ll G(\log N)^{B-A_p-1}.
}
\tag{24}
\]
没有 `tau(ell)`, `tau(m)`, `N^{o(1)}` 或额外 `log N` 损失；事实上 (22) 中还有 `1/T`，这里只为简洁丢掉了它。

作为对非绑定 source branch 的账目补充：若只有一层 gcd 且真实缩放是 `d^{-1}`，则同一证明把 (23) 换成
\[
\sum_{d\mid q}d^{-1}=\sigma_{-1}(q)\ll \log\log(3q),
\tag{24a}
\]
所以长和只多一个明确的 `log log N`，短化尾部也只多同一因子。普通 Davenport 可通过请求稍强的任意固定对数指数吸收它，但它不是“零成本”。一般两层第一 source branch 的权形不是 (2)，本题不把它冒充为常数可和。

## 6. 大 gcd / 短化尾部

A003 不能用于 `G/T<G_0` 的 strata。这里不假装 Davenport 控制短和，而直接计数。

对任一 stratum，(15) 的平凡界只用 `\|W\|_\infty\ll1`，故
\[
|S_{d,e}(G)|\ll \frac G{TD}.
\tag{25}
\]
若 `G/T<G_0`，即
\[
T>G/G_0,
\]
则利用真实权总和 (23)，
\[
\sum_{G/T<G_0}d^{-5/4}e^{-3/2}|S_{d,e}(G)|
\ll
\frac{G}{D}
\frac{G_0}{G}
\sum_{d,e}d^{-5/4}e^{-3/2}.
\]
故
\[
\boxed{
S_{\rm gcd,shortened}(G)
\ll \frac{G_0}{D}
\ll_\eta G_0(\log N)^{-1}.
}
\tag{26}
\]
相对于同一平凡尺度 `G/D`，损失比仅为 `G_0/G`。

为了与 A006 拼接，取新的长块起点
\[
G\ge G_0^2=\exp(2(\log N)^\rho).
\tag{27}
\]
则 (26) 相对主尺度有
\[
G_0/G\le G_0^{-1}=\exp(- (\log N)^\rho),
\tag{28}
\]
比任意固定负对数次幂都小。

而把 `G<=G_0^2` 全部归入 A006 的纯计数短区，dyadic block 数仍是
\[
O(\log G_0^2)=O((\log N)^\rho),
\tag{29}
\]
所以 A006 的短端能量指数完全不变。这个处理比逐个“大 d”硬套 Davenport 更稳健；严格说造成短长度的是 `T=t_1t_2`，而不是 `d,e` 本身。

## 7. A006 能量拼接在 gcd selectors 下保持原指数

在 A006 的其余规范化假设不变、并把 (20) 作为每个 gcd stratum 的统一 BV 条件时：

- 短块 `G<=G_0^2` 仍纯计数，贡献
  \[
  E_{\rm short}\ll HU(\log N)^{\rho-2};
  \tag{30}
  \]
- 长块 `G>G_0^2` 中，(24) 给与 A006 相同的 projected-Davenport 项，(26) 是 super-log 小尾部，所以
  \[
  E_{\rm long}\ll HU(\log N)^{2B-2A_p-1}+
  HU\exp(-c(\log N)^\rho).
  \tag{31}
  \]

因此
\[
\boxed{
\|\Gamma_{c,\rm gcd}\|_2^2
\ll HU\Big((\log N)^{\rho-2}
+(\log N)^{2B-2A_p-1}
+e^{-c(\log N)^\rho}\Big).
}
\tag{32}
\]
取 `rho=3/4` 且 `A_p>=B+1/8`，仍得到
\[
\boxed{
\|\Gamma_{c,\rm gcd}\|_2^2\ll HU(\log N)^{-5/4}.
}
\tag{33}
\]
所以在**父估计可在这一阶段携带 critical-branch 权 `d^{-5/4}e^{-3/2}`**、并且 (20) 成立时，gcd selector 不降低 A006 的 `-5/4` signed-ray energy，也不降低其在恢复长素数 Fourier norm 与精确 `1/H` 后的条件性
\[
N(\log N)^{-1/8}
\tag{34}
\]
组件界。所需 ordinary Davenport 指数仍可按 A006 取任意足够大固定值；critical second branch 的两层 gcd 分解没有新增 logarithmic restoration cost。这里没有把 source 后产生的 `d^{-5/4}e^{-3/2}` 偷渡成 pre-Cauchy physical coefficient；若父路线要求在这些 source 权出现之前就对所有 gcd strata 聚合，则应使用本题的 fixed-`d,e` 定理，但不能引用 (23) 宣称零成本总和。

## 8. 结论边界

本题已经无条件证明了 fixed-`d,e` 层面足以覆盖**已确认 Irving 两层 gcd selectors**的 Möbius 射线定理；并在 Irving critical second branch 的真实 transformed-length 权可用时证明了零额外-log 的全 strata 聚合。包括：

1. exact fixed-divisor decomposition；
2. 正确的长度压缩因子 `d/(d,M)` 及两层乘积 `T`；
3. 与最低 cell `mu(bg)` 的精确融合；
4. projected modulus 不增大的 (18)；
5. critical second branch 的真实 transformed-length 权 `d^{-5/4}e^{-3/2}` 下的全 strata 求和；
6. gcd 导致的 subpower 短长度尾部；
7. 与 A006 长短能量拼接后零新增对数损失。

但这**不把 A006 自动提升为无条件物理 Route445 定理**。仍继承两项既有边界：

- A006 的真实分离后 `W_{d,e}` 是否对所有 physical cells 统一满足 (20)，尚需物理系数接口证明；
- A001 指出的抽象 `D_h/b_{q,h}` 未完全展开意味着不能仅凭现有材料断言“除了这两层 Irving gcd 外绝无其他 `g`-离散 selector”。G857/G858 对 one-copy Irving 入口给了强支持，但本题不把更晚/不同 packet 的 schematic coefficient 自动具体化。

因此本 A027 的新增结论是：**每个 numerator-gcd stratum 都可精确降成 fixed-modulus projected Möbius 和；在 Irving critical second branch 的真实 reciprocal source 权已经出现、且剩余权统一 BV 时，全 gcd 聚合以零额外 log 成本并入 Möbius 拼接。** 这排除了“gcd selector 本身必然毁掉 Davenport”这一障碍，但没有把 source 权提前到其尚未出现的物理层。

## 9. 使用且未重证的输入

- A003：对 `X>=exp((log N)^rho)`, `rho>1/2`，固定幂 modulus 下的 projected Davenport 与 BV 加权版本；
- A006：最低 cell taper、ray-count、能量到完整规范化组件的 `1/H`/Fourier 账本；
- G857/G858 与 Irving 原 TeX：真实 numerator-gcd descent 的两层结构；
- G527/G583：critical second branch 的 transformed-length reciprocal gcd 权 `d^{-5/4}e^{-3/2}` 及其绝对可和性；G528 还给出单层第一 branch 的 `d^{-1}` / `O(log log N)` 账目。

未使用 A005 的错误射线 BV 结论，也未读取同批 A025–A048 的其他输出。
