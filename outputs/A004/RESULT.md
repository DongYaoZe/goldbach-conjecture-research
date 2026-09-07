交付状态：FINAL

数学状态：局部结论 CLOSED；A004 要求的最低 c-short cell 中 `g<=G0` 正平方和与完整单 atom 范数账已闭合。全 `g`、物理恢复及 reciprocal covariance 仍 OPEN。

# A004 — 短射线截断的质量及全部范数代价

## 1. 结论

在最低边界 cell
\[
Z_0<u\le 2Z_0,
\qquad
c(u)=\mu(u)\frac{\log(u/Z_0)}D,
\qquad
|c(u)|\le \frac{\log 2}{D},
\]
固定一个归一化 atom，设其额外权重 `W(h,u)` 满足统一 `|W|<=C_W=O(1)`。对
\[
0<|h|\le H,\qquad U<u\le2U,\qquad U>H,
\]
写
\[
g=(|h|,u),\qquad h=sag,\quad u=bg,
\quad s\in\{\pm1\},\quad (a,b)=1.
\]
定义逐点截断
\[
A_{\le G_0}(h,u)=A(h,u)\,1_{g\le G_0},
\qquad
\Gamma_{\le G_0}(z)
=\sum_{Nh\bar u\equiv z\ (q)} A_{\le G_0}(h,u).
\]
这里 `g<=G0` 是**在每一条 primitive ray `(s,a,b)` 上截断其允许的 g 项**，不是选择或删除整条 ray。一个 ray 的物理窗口本来是
\[
U/b<g\le 2U/b,
\]
截断后变成它与 `g<=G0` 的交；因此同一 ray 完全可以同时有保留项和尾项。

在 TAPER §7 所使用的 good-modulus、严格 cell 前提下，同 residue 的两点可按父级输入提升为真实比率相等 `h_1u_2=h_2u_1`。于是正能量满足
\[
\boxed{
E_{\le G_0}:=\|\Gamma_{\le G_0}\|_2^2
\ll_{C_W}
\frac{HU\bigl(1+\log G_*\bigr)}{D^2},
\qquad
G_*:=\min(G_0,H).
}
\tag{1}
\]
特别地，当 `G0<=H` 时即为任务包候选式
\[
\boxed{E_{\le G_0}\ll HU(1+\log G_0)/D^2.}
\tag{2}
\]
这是真正重新按短 `g` 块得到的 `log G0`，不是把旧的 `log H` 改名。

把它代入 G981 §4 的完成式，并支付全部可见范数代价：
\[
\frac1{Hq}
\times
\underbrace{q}_{\text{Kloosterman operator norm}}
\times
\underbrace{E_{\le G_0}^{1/2}}_{\text{short c-ray vector}}
\times
\underbrace{(qV\log V)^{1/2}}_{\text{long-prime Fourier vector}},
\]
得到
\[
\boxed{
|T_{q,\le G_0}|
\ll
q\,\frac{\sqrt{(1+\log G_*)\log V}}{D}.
}
\tag{3}
\]
这里用了 `UV\asymp P=HQ` 与 `q\asymp Q`。正和 `O(Q)` 个物理模数时，相应单 atom 上界为
\[
\boxed{
\sum_q |T_{q,\le G_0}|
\ll
N\,\frac{\sqrt{(1+\log G_*)\log V}}{D}.
}
\tag{4}
\]
在本固定幂 cell 中 `D=eta log N`、`log V\asymp log N`，故可见的归一化损失/收益因子是
\[
\boxed{
F(G_0)
\asymp
\frac{\sqrt{1+\log G_*}}{\sqrt{\log N}}.
}
\tag{5}
\]
常数依赖固定 `eta,K,C_W` 及有限 atom 家族，但这里没有把任何 `N^{o(1)}` 恢复费用偷偷当成常数。

## 2. dyadic g 证明

若两点满足
\[
h_1u_2=h_2u_1,
\]
则它们符号相同，且约分后的 primitive pair 相同：
\[
s_1=s_2=s,\qquad (a_1,b_1)=(a_2,b_2)=(a,b).
\]
于是它们只是在同一 ray 上取两个尺度 `g_1,g_2`。

现在只数 `g_i<=G0`。因为同一 ray 上
\[
u_i=bg_i\in(U,2U],
\]
所以
\[
\frac12<\frac{g_1}{g_2}<2.
\]
因此把 `g` 分成标准 dyadic 块后，发生配对的两个块只可能相同或相邻；每个主尺度 `G` 只需支付 `O(1)` 个跨块组合。

固定 `g_i\asymp G`。粗略但足够的计数为：

- `(g_1,g_2)` 有 `O(G^2)` 种；
- 由 `|h_i|=ag_i<=H`，公共 primitive numerator `a` 有 `O(H/G)` 种；
- 由 `u_i=bg_i\asymp U`，公共 primitive denominator `b` 有 `O(U/G)` 种；
- `gcd(a,b)=1` 只会减少数量；负 `h` 只乘固定常数 2。

故每个 dyadic 主尺度贡献
\[
O(G^2)\,O(H/G)\,O(U/G)=O(HU).
\]
而 `g<=G_*` 只有 `O(1+log G_*)` 个 dyadic 尺度，所以
\[
\#\{(h_1,u_1),(h_2,u_2):
 h_1u_2=h_2u_1,\ g_i\le G_0\}
\ll HU(1+\log G_*).
\tag{6}
\]
最低 cell 上每个系数绝对值至多 `C_W log2/D`，故把 (6) 乘以 `O(D^{-2})` 即得 (1)。这里没有使用 Möbius 符号抵消，因此是纯正平方和上界。

## 3. 截断不是正交分拆；全向量常数必须支付

点集确实精确分成
\[
A=A_{\le G_0}+A_{>G_0},
\qquad
\Gamma=\Gamma_{\le G_0}+\Gamma_{>G_0}.
\]
但两部分映到 residue `z` 后一般不正交，同一个 `z` 可以同时收到短 `g` 与长 `g` 的贡献。因此不能写
\[
\|\Gamma\|_2^2
=\|\Gamma_{\le G_0}\|_2^2+\|\Gamma_{>G_0}\|_2^2.
\]
恢复全向量时至少用
\[
\boxed{
\|\Gamma\|_2^2
\le 2\|\Gamma_{\le G_0}\|_2^2
   +2\|\Gamma_{>G_0}\|_2^2.
}
\tag{7}
\]
若在线性完成式层面先拆，则 `T=T_{<=}+T_>`，再用 `|T|<=|T_{<=}|+|T_>|`。有限个正负号、边界切片或 bounded normalized atoms 的重新合并也只可支付相应固定 Cauchy/三角常数，不能宣称免费正交。

## 4. 两个 G0 的准确净对数账

### 4.1 `G0=(log N)^B`

固定 `B>0`。因 `H=N^{beta-1/2}` 是固定正幂，最终 `G0<H`，所以 `G_*=G0`，且
\[
1+\log G_0=1+B\log\log N\asymp_B \log\log N.
\]
由 (3)–(5)，
\[
\boxed{
|T_{q,\le G_0}|
\ll q\,
\frac{(\log\log N)^{1/2}}{(\log N)^{1/2}},
}
\tag{8}
\]
以及正和模数后
\[
\boxed{
\sum_q|T_{q,\le G_0}|
\ll N\,
(\log N)^{-1/2}(\log\log N)^{1/2}.
}
\tag{9}
\]
所以准确可见账是：`log N` 的净指数 `-1/2`，外带 `(log log N)^{1/2}` 损失。不能把它写成纯 `(log N)^(-1/2)`。

### 4.2 `G0=exp((log N)^rho)`

对固定
\[
0<\rho<1,
\]
仍有 `G0=N^{o(1)}<H`，于是
\[
1+\log G_0\asymp (\log N)^\rho.
\]
故
\[
\boxed{
|T_{q,\le G_0}|
\ll q\,(\log N)^{-(1-\rho)/2},
}
\tag{10}
\]
以及
\[
\boxed{
\sum_q|T_{q,\le G_0}|
\ll N\,(\log N)^{-(1-\rho)/2}.
}
\tag{11}
\]
净 `log N` 收益指数准确为
\[
\boxed{(1-\rho)/2.}
\]
若 `rho>=1`，必须用 `G_*=min(G0,H)`；此时截断最终饱和到 `g<=H`，`1+log G_*\asymp log N`，本正能量方法回到常数阶，不再有负对数。

值得注意的是，在这条纯正平方和路线中，即使 `G0=O(1)`，由于长素数的 `Lambda^2` 范数本身带 `sqrt(log V)`，可见的最佳局部收益也只有约 `(log N)^(-1/2)`。因此任何额外物理恢复若有未支付的正对数幂，都必须另行核账；本题没有吸收它。

## 5. 使用但未重证的输入

仅使用任务包指定的父级条件：

1. TAPER §7：最低 cell 的精确系数式与 `|c(u)|<=log2/D`，以及 good-modulus/严格 cell 下可将 residue coincidence 按真实比率 coincidence 处理的既有前提。
2. GEOMETRY 中 G981 §4：精确 `1/(Hq)` 单因子 Fourier 完成式与 `Gamma_q` 定义。
3. TAPER §6：Kloosterman 矩阵 `l2->l2` 范数 `q`；长素数 Fourier 范数平方 `<<qV log V`（等价于 prime `Lambda^2` 代价）；`UV\asymp HQ`、`q\asymp Q` 的标准 ledger。

没有使用短 ray 上的 Möbius 符号抵消，也没有引入新的外部文献。

## 6. 对原问题的实际作用与剩余卡点

A004 给出的是真正有 `G0` 依赖的局部正能量结果：最低 c-short cell 的 `g<=G0` 部分，在所有单 atom 可见范数都支付后，确实出现一个趋零的对数因子。polylog 截断给
\[
(\log N)^{-1/2}(\log\log N)^{1/2},
\]
subexponential 截断 `exp((log N)^rho)` 给
\[
(\log N)^{-(1-\rho)/2}.
\]

但这**只覆盖每条 ray 上的短 g 项**。`g>G0` 尾部未估计；把短支局部负对数写成整个 U1 已闭合是不合法的。物理恢复若带任何增长因子，也还必须单独支付。全 reciprocal covariance 继续 OPEN。

最小后继任务：只研究同一最低 c-cell 的 `g>G0` 尾，寻找能与上述截断账拼接的 signed-ray 或其他上界，并明确其对 `G0` 的衰减；在尾部闭合以前不扩展到其他 c-range。
