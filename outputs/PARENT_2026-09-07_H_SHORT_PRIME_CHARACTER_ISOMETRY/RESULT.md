# PARENT_2026-09-07 — 短 h 包与 giant-prime 字符的精确二阶等距性

数学状态：**PROVED（clean h 层的精确二阶恒等式）；OPEN（跨 q 的 signed covariance）**

## 1. 参数与适用层

沿用 U33/U34：
\[
q=rp,\quad r=H^2,\quad p=Q/r,
\qquad H=N^{\beta-1/2},\quad p=N^{3/2-2\beta}.
\]
在 \(9/16<\beta<7/12\) 内，
\[
\log_N H=\beta-\tfrac12<\tfrac1{12},
\qquad
\log_Np>\tfrac13,
\]
所以 \(H<p/2\) 对充分大的 \(N\) 成立。

取 clean material 包
\[
\mathcal H=\{h\in\mathbb Z:0<|h|\le H L^B\},
\]
其中固定 \(B\) 不改变幂次。若只取严格 core \(|h|\le H\)，则不同 \(h\) 在模 \(p\) 下互异；带 \(L^B\) 的 material 包同样满足这一点，因为 \(p/H=N^{3/2-3\beta}L^{-B}\) 仍是固定正幂。

## 2. 精确 primitive-prime 二阶恒等式

令 \(p\) 为奇素数，\(S\subset\mathbb Z\) 为一组满足
\[
0<|h|<p/2,
\qquad p\nmid h,
\]
的整数，因此其模 \(p\) 剩余互异。对任意系数 \(a_h\)，定义
\[
F(\chi):=\sum_{h\in S}a_h\overline{\chi}\(h\),
\qquad \chi\pmod p.
\]
字符正交性给出
\[
\sum_{\chi\ne\chi_{0,p}}|F(\chi)|^2
=(p-1)\sum_{h\in S}|a_h|^2-
\left|\sum_{h\in S}a_h\right|^2.
\tag{1}
\]
因此
\[
(p-2)\sum_h|a_h|^2
\le
\sum_{\chi\ne\chi_{0,p}}|F(\chi)|^2
\le
(p-1)\sum_h|a_h|^2.
\tag{2}
\]
下界只用 \(|\sum_h a_h|^2\le |S|\sum_h|a_h|^2\) 及 \(|S|<p-1\)。

对 giant-prime Gauss 权重，令
\[
F_G(\chi):=\frac{\tau_p(\chi)}{p-1}F(\chi).
\]
因为 \(|\tau_p(\chi)|^2=p\) 对所有非主 \(\chi\)，故
\[
\sum_{\chi\ne\chi_{0,p}}|F_G(\chi)|^2
=\frac{p}{(p-1)^2}
\left((p-1)\sum_h|a_h|^2-
\left|\sum_h a_h\right|^2\right).
\tag{3}
\]
由 (2)，
\[
\boxed{
\frac{p(p-2)}{(p-1)^2}\sum_h|a_h|^2
\le
\sum_{\chi\ne\chi_{0,p}}|F_G(\chi)|^2
\le
\frac p{p-1}\sum_h|a_h|^2.
}
\tag{4}
\]
所以 giant-prime primitive character transform（含 Gauss normalization）在短 clean \(h\)-包上是 (1+O(p^{-1})) 等距的。

## 3. 从 clean 层扩展到整个 top-conductor packet

在 U33 的 good-target 层，\((N,q)\le N^{1/8}\) 且 \(p>N^{1/3}\)，故 \(p\nmid N\)。又 material \(|h|<p/2\)，所以每个非零 h 都满足 \(p\nmid Nh\)。因此 giant-prime 字符的 \(p\)-局部输入始终是单位。

若某个 residual 素因子整除 \(Nh\)，则对应 primitive residual character 的局部值按 Dirichlet 延拓为零；这只把该 h 项删去，不改变对剩余 h 集合应用 (4) 的结论。因此以下论证适用于整个 U33 top-conductor packet，而不只适用于 \((Nh,q)=1\) 的 clean 子层。

## 4. 与 top conductor 的 residual character 组合


固定一个 primitive residual character \(\psi\pmod {r_{\rm odd}}\)。在 U33 top layer 中，CRT 分解把 \(h\)-块写成
\[
 a_h= A_{rp,h}\,\overline{\psi}(Nh)
\]
乘上单位相位；在非零项上 \(|\overline\psi(Nh)|=1\)，而在非单位项上该因子为零；删去零项后，(4) 直接给出
\[
\sum_{\chi_p\ne\chi_{0,p}}
\left|
\frac{\tau_p(\chi_p)}{p-1}
\sum_{h\in\mathcal H}A_{rp,h}
\overline{\chi_p}(Nh)\overline{\chi_p}\(h\)\right|^2
\asymp
\sum_{h\in\mathcal H}|A_{rp,h}|^2.
\tag{5}
\]
更准确地，\(\overline{\chi_p}(N)\) 是公共单位相位，\(\overline\psi(Nh)\) 被吸收到 \(a_h\)；故上下常数正是 (4) 的常数。

因此，即使 residual primitive character 已固定、Ramanujan 因子在 top layer 恒为 1，giant-prime 角色的正二次求和仍保留完整 \(h\)-能量。任何试图仅靠“\(h\) 很短，所以 p-character 会平均掉”的论证，都不能产生额外幂次。

## 5. 这对 U1 的精确含义

U8/U16 的 Cauchy 大筛把 \(p\)-character packet 当作正二次对象，损失来自 \(G^2\) dual term。式 (4) 说明：即使把短 \(h\)-profile 单独暴露并先对所有 giant-prime characters 做精确平均，得到的仍是中性能量，不会把该 dual term 自动降为 (G^2/H) 或 (G^2/p\)。

所以要闭合 U1，必须在 Cauchy 之前保留至少一项真正的 signed structure，例如：

- 不同物理 (q=rp) 间的 (A_{rp,h}) 相位/符号相关；或
- (P_{rp}(\chi)D_{rp}(\chi)) 与同一 \(\chi_p\) 的联合 cancellation；或
- 一个直接作用于 \((p,h)\) 图的 sparse-modulus bilinear theorem。

当前结果没有估计跨 (p) 的相关，也没有声称 U1 已闭合；二元哥德巴赫猜想仍为 OPEN。

## 6. 有限检查

对 \(p=101\)、随机短 support \(S\subset[-20,20]\setminus\{0\}\)，以及对任意 \(p\)-单位系数，直接计算 (1)–(4)。脚本验证恒等式误差低于浮点阈值。

