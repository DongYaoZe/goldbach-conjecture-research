# A028 — 优化次幂阈值并重算完整射线收益

交付状态：FINAL

数学状态：
- **PROVED**：A003 的 unit-projected Möbius additive estimate 可从固定 `rho>1/2` 推广到任意固定 `rho>0`；`q<=N^C`（以及 `bq<=N^C`）一致，polylog-BV 权可吸收。
- **CONDITIONAL**：在 A006 的显式 raywise `W(B)` 假设下，取 `G0=exp((log N)^rho)` 可把规范化射线组件的净 saving 改进为 `sigma=(1-rho)/2`；故对任意固定 `epsilon>0` 可得 `sigma=1/2-epsilon`。
- **OPEN / NOT CLOSED physically**：父验收已经指出 A005 的 BV 计算不是目标 `h=ag,u=bg` 那条射线，A006 也未证明真实物理权重接口；并且 A013 的外层恢复要求即便零额外损失也需 `sigma>1` 才到 `o(N/log N)`，而本方法的 norm ledger 最多逼近 `sigma=1/2`。因此本题阈值改进不能升级为完整物理 U1 结论。

## 1. 结论摘要

令

\[
L=\log N,
\]

固定 `A,C>0` 和任意

\[
0<\rho<1.
\]

则对充分大的 `N`、所有 `q<=N^C`、所有

\[
X\ge \exp(L^\rho),
\]

有

\[
\boxed{
\sup_{\xi\in\mathbb R}
\left|\sum_{\substack{n\le X\\(n,q)=1}}
\mu(n)e(\xi n)\right|
\ll_{A,C,\rho} X L^{-A}.
}
\tag{A028.1}
\]

同样若 `bq<=N^C`，则 dyadic/comparable interval 版本与固定 polylog-BV 权版本成立。因而 A003 中 `rho>1/2` 不是真实阈值，只是把 Rankin 参数固定在 `1/2` 后留下的人工门槛。

最直接的选择是：给定目标 `rho>0`，在大 `d` 尾部不用 `d^{-1/2}`，而取

\[
\sigma=1-\tau,
\qquad 0<\tau<\rho.
\]

例如取

\[
\tau=\rho/2.
\]

这样极端 `q` 的全部素因子损失只有

\[
\exp(O_{C,\rho}(L^{\rho/2})),
\]

而临界长度 `X=exp(L^rho)` 提供

\[
\exp(-c_\rho L^\rho)
\]

的 Rankin 衰减，严格压过它。

把此阈值代回 A006 的条件性长短射线拼接，在 `W(B)` 成立时可把旧 `rho=3/4` 的 `log^{-1/8}` 改为

\[
\boxed{
\sum_{q\asymp Q}|T_q|
\ll N L^{-(1-\rho)/2}.
}
\tag{A028.2}
\]

因此任意固定 `epsilon>0`，取 `rho=2epsilon`，得到条件性

\[
\boxed{
\sum_{q\asymp Q}|T_q|
\ll_{\epsilon} N L^{-1/2+\epsilon}.
}
\tag{A028.3}
\]

`1/2` 是这套当前 norm ledger 的极限而非已达到端点：`rho=0` 不属于下面的固定参数证明，而且 prime `Lambda^2` 二次矩在 completion 中不可避免地贡献 `L^{1/2}`。

## 2. 可调 Rankin 分割：任意固定 `rho>0`

沿用 A003 的精确 semigroup 恒等式

\[
\mu(n)1_{(n,q)=1}
=
\sum_{\substack{d\mid n\\d\in S(q)}}\mu(n/d),
\]

所以

\[
S_q(X,\xi)
=
\sum_{\substack{d\in S(q)\\d\le X}}
\sum_{m\le X/d}\mu(m)e(\xi dm).
\tag{A028.4}
\]

把 `d` 仍在 `sqrt X` 分开。

### 2.1 `d<=sqrt X`

内和长度

\[
Y=X/d\ge X^{1/2}
\]

且在 `X>=exp(L^rho)` 时

\[
\log Y\ge \frac12L^\rho.
\]

ordinary Davenport 对任意固定 `B>0` 给

\[
\sum_{m\le Y}\mu(m)e(\theta m)
\ll_B Y(\log Y)^{-B}
\ll_{B,\rho}Y L^{-\rho B}.
\]

A003 已证明

\[
\sum_{d\in S(q)}\frac1d
=
\prod_{p\mid q}(1-p^{-1})^{-1}
\ll_C L.
\]

故小 `d` 总和

\[
\ll X L^{1-\rho B}.
\tag{A028.5}
\]

给定最终 `A`，只需固定取

\[
\rho B>A+1.
\]

若还要乘一个 BV norm `<=L^J`，则改成

\[
\rho B>A+J+1.
\]

因为 Davenport 可请求任意固定 `B`，任意固定 `rho>0` 都没有问题。

### 2.2 `d>sqrt X`：可调 Euler product

固定

\[
0<\tau<\rho,
\qquad \sigma=1-\tau\in(0,1).
\]

对 `d>sqrt X`，

\[
\frac1d
=d^{-\sigma}d^{-(1-\sigma)}
\le
X^{-\tau/2}d^{-\sigma}.
\]

于是

\[
\sum_{\substack{d\in S(q)\\d>\sqrt X}}\frac1d
\le
X^{-\tau/2}
\prod_{p\mid q}(1-p^{-\sigma})^{-1}.
\tag{A028.6}
\]

现在重新估计全部 `q` 素因子的最坏乘积。

对固定 `sigma>0`，有

\[
-\log(1-p^{-\sigma})\ll_\sigma p^{-\sigma}.
\]

把素因子按 `p<=L` 与 `p>L` 分开。

对小素因子，即使粗暴地把所有整数都纳入，仍有

\[
\sum_{\substack{p\mid q\\p\le L}}p^{-\sigma}
\le
\sum_{2\le n\le L}n^{-\sigma}
\ll_\tau L^{1-\sigma}
=
O_\tau(L^\tau).
\tag{A028.7}
\]

对大素因子，由 `q<=N^C`，不同的 `p>L` 至多

\[
\frac{CL}{\log L}
\]

个，而每个

\[
p^{-\sigma}\le L^{-\sigma}=L^{-1+\tau}.
\]

故

\[
\sum_{\substack{p\mid q\\p>L}}p^{-\sigma}
\ll_C \frac{L^\tau}{\log L}.
\tag{A028.8}
\]

综合得

\[
\boxed{
\prod_{p\mid q}(1-p^{-(1-\tau)})^{-1}
\le
\exp(O_{C,\tau}(L^\tau)).
}
\tag{A028.9}
\]

注意这里只依赖 `q` 的不同素因子，`q` 中的高素数幂完全不增加 Euler product；所以 prime-power-heavy 的极端 `q` 反而不是坏情形。

将 (A028.9) 代入 (A028.6)，大 `d` 部分在 (A028.4) 中用内和长度的平凡界后，相对于 `X` 的比例至多

\[
\exp\left(
-\frac{\tau}{2}\log X
+O_{C,\tau}(L^\tau)
\right).
\]

在最临界

\[
X=\exp(L^\rho)
\]

上即为

\[
\boxed{
\exp\left(
-\frac{\tau}{2}L^\rho
+O_{C,\tau}(L^\tau)
\right)
=o(L^{-A})
}
\tag{A028.10}
\]

对每个固定 `A` 成立，因为 `tau<rho`。

最干净地取 `tau=rho/2`：

\[
-\frac{\rho}{4}L^\rho
+O_{C,\rho}(L^{\rho/2})\to-\infty.
\]

这证明 (A028.1)。

## 3. 极端 q 分布的针对性核查

本证明没有把某种“平均 q”当成最坏情况，而是覆盖全部 `q<=N^C`。

### 3.1 `q` 集中在少数很小素数的高次幂

例如

\[
q=2^k3^\ell.
\]

semigroup Euler product只含素数 2、3 各一次，

\[
\prod_{p\mid q}(1-p^{-\sigma})^{-1}
\]

是只依赖 `sigma` 的常数。素数幂指数完全无害。

### 3.2 `q` 尽量包含大量小素数

这是 Euler product 真正偏大的方向。即便不利用 PNT/素数稀疏性，(A028.7) 直接用所有整数 `n<=L` 支配，仍只有

\[
\exp(O_\rho(L^\tau)).
\]

所以不需要更精细的 primorial 渐近才能闭合。

若使用素数分布还能多省约一个 `log L`，但本题没有必要依赖它。

### 3.3 `q` 含很多大于 L 的素因子

乘积约束

\[
q\le e^{CL}
\]

迫使这样的不同素因子只有 `O(CL/log L)` 个；每个局部损失又是 `O(L^{-\sigma})`，故总和只有 (A028.8)，比小素因子部分更小。

因此 A003 原来的 `exp(O_C(sqrt L))` 并非 q 的真实不可避免最坏量级，而是固定 `sigma=1/2` 再按整数粗求和造成的特定参数账。

## 4. interval 与 BV 权：阈值改进后仍成立

对

\[
G\ge G_0:=\exp(L^\rho),
\]

用两个 prefix 相减可得 comparable dyadic interval

\[
G<g\le t\le2G
\]

上的 ambient-scale bound

\[
\sum_{\substack{G<g\le t\\(g,bq)=1}}
\mu(g)e(\xi g)
\ll G L^{-A},
\tag{A028.11}
\]

只要 `bq<=N^C`。

若额外权重 `W` 满足

\[
\|W\|_\infty+\operatorname{Var}(W)\le L^B,
\]

Abel summation只损失 `L^B`，在源 Davenport 中多请求相应固定幂即可。

与 A012 一样，这里只声称 ambient/right-endpoint 尺度，不声称任意很短 interval 都以自身长度为尺度。

## 5. 重新代入长短射线：条件性最优有效范围

现在只在 A006 的条件 `W(B)` 下重算；不把它升级为真实物理事实。

取

\[
G_0=\exp(L^\rho),
\qquad 0<\rho<1.
\]

最低 short-c cell 的 taper 大小仍为

\[
D^{-1}\asymp L^{-1}.
\]

### 5.1 短 g

A004/A006 的逐 dyadic ray counting 每个尺度贡献

\[
\ll HU L^{-2}.
\]

而

\[
\#\{\text{dyadic }G\le G_0\}
=O(\log G_0)
=O(L^\rho).
\]

所以

\[
\boxed{
E_{\rm short}
\ll HU L^{\rho-2}.
}
\tag{A028.12}
\]

### 5.2 长 g 与 BV 权

由 (A028.11)，对任意预定的 fixed `A_p` 都可得到 projected Möbius cancellation。A006 的部分求和账保持为

\[
E_{\rm long}
\ll HU L^{2B-2A_p-1}.
\tag{A028.13}
\]

为了让长端不超过短端，只需

\[
2B-2A_p-1\le\rho-2,
\]

即

\[
\boxed{
A_p-B\ge\frac{1-\rho}{2}.
}
\tag{A028.14}
\]

对任意固定 `rho>0,B`，ordinary Davenport 可以把源指数取得足够大，所以 projected long-g 尾不再决定最优 `rho`。

于是条件性总 ray energy 为

\[
\boxed{
\|\Gamma_c\|_2^2
\ll HU L^{\rho-2}.
}
\tag{A028.15}
\]

## 6. prime 二次矩、completion 与净 saving

当前 completion 的长素数 Fourier norm 是

\[
\|\widehat B_q\|_2^2\ll qVL,
\]

故平方根产生不可忽略的

\[
L^{1/2}
\]

成本。

另一方面

\[
\|\Gamma_c\|_2
\ll (HU)^{1/2}L^{(\rho-2)/2}.
\]

完整 Kloosterman norm 与 `1/(Hq)` 前因子仍如 A006 相消到

\[
|T_q|
\ll \frac1H
(HU)^{1/2}L^{(\rho-2)/2}
(qVL)^{1/2}.
\]

用

\[
UV\asymp HQ,
\qquad q\asymp Q,
\]

得到

\[
\boxed{
|T_q|
\ll q L^{-(1-\rho)/2}.
}
\tag{A028.16}
\]

对 `O(Q)` 个物理模数正求和，`Q^2=N`：

\[
\boxed{
\sum_{q\asymp Q}|T_q|
\ll N L^{-(1-\rho)/2}.
}
\tag{A028.17}
\]

因此当前条件性 norm-ledger 的最优可选范围是：

> 对任意固定 `epsilon>0`，取 `rho=2epsilon`，得到 `N L^{-1/2+epsilon}`。

不存在一个“最佳正 rho”；可以把 `rho` 固定得任意小，saving 指数逼近 `1/2`。

但不能在本证明中取 `rho=0` 或让 `rho=rho(N)->0`：小 `d` 部分需要 ordinary Davenport 的固定指数满足 `rho B>A+1`，若 `rho` 随 N 下降，则所需 Davenport 指数也随 N 发散，而经典“对每个固定 B”形式并不提供这种量词。

所以当前严格结论是

\[
\boxed{
\text{任意固定 }\sigma<1/2\text{ 可条件性达到；}\sigma=1/2\text{ 端点未证。}
}
\tag{A028.18}
\]

## 7. 为什么 `1/2` 还是当前方法壁垒

短 ray counting 若形式上让 `rho\downarrow0`，给 energy 接近

\[
HU L^{-2}.
\]

开平方得到 `L^{-1}`，但 prime `Lambda^2` norm 再乘回 `L^{1/2}`，所以 completion 最多剩

\[
L^{-1/2}.
\]

A018 进一步说明：在保持同一个 exact modified Vaughan identity、support 与 normalization 的 taper 家族中，不能仅靠重新设计 taper 把 complementary `c` 的裸二次矩再省一个完整 logarithm；素数点 `c(p)=-1` 已给出 `V/log N` 的地板。

因此想越过本处 `1/2`，不能只是继续调 `G0` 或 taper 形状，而需要当前 norm-only 路线之外的真实 signed covariance / reciprocal cancellation 或新的物理结构。

## 8. 外层恢复：改进仍不足以闭合物理总量

这里必须采用 A013 的已审恢复接口，而不能只看 (A028.17)。

若逐物理模数规范化原子满足

\[
|T_q^{\rm norm}|\ll qL^{-\sigma}
\]

且所有额外恢复损失是 `L^R`，A013 给

\[
|\mathcal U_{\rm phys}|
\ll N L^{R-\sigma}.
\tag{A028.19}
\]

为了达到当前祖先链目标

\[
o(N/L),
\]

必须

\[
\boxed{
\sigma>R+1.
}
\tag{A028.20}
\]

本题即使在最乐观的 `R=0` 情况下，条件性方法也只能做到任意

\[
\sigma<1/2,
\]

远低于所需 `sigma>1`。

而真实恢复事实上还更差：A013 当前至少有 grouped convolution multiplicity 只记为 `N^{o(1)}`，并有未统一成纯 `log^R` 的 source-epsilon/gcd ledger；所以甚至 `R` 的固定数值都尚未建立。

因此得到一个明确的负面预算结论：

\[
\boxed{
\text{把 A003 阈值推到任意固定 }\rho>0\text{，仍不足以靠现有射线 norm 方法闭合物理 U1。}
}
\tag{A028.21}
\]

这不是因为长 `g` cancellation 不够，而是因为：

1. prime second moment 把局部 norm saving 封顶在约 `1/2`；
2. 物理恢复目标本身需要超过一个完整 logarithm；
3. 真实 `W(B)` 接口仍未证明。

## 9. 父验收修正与本题没有偷用的输入

本题没有把 A005 当成目标 ray 的证明。

父验收明确要求注意：A005 §2 固定 `h` 后取另一组变量沿 ray 变化，不能据此推出当前目标 `h=ag,u=bg` 的完整真实权重 BV 公式。并且 A005 自身也只给 schematic physical coefficient 下的部分 BV 审计，literal full selector 仍 OPEN。

所以本题中 (A028.12)–(A028.18) 全部明确标为 **A006 `W(B)` 假设下的条件账**。

同理，A007 source verification 不完整、A012 interval estimate 是 ambient-scale，不把它们扩张成更强输入。

## 10. 对原问题的实际作用与最小后继

本题取得两个可直接沉淀的结论。

第一，projected Möbius lemma 的 subpower 长度阈值已经显著改善：

\[
\boxed{
X\ge\exp((\log N)^\rho)\quad\text{对任意固定 }\rho>0
}
\]

都足以得到对 `q<=N^C` 一致的任意 logarithmic saving。这部分是无条件于 A006 物理接口的独立解析子引理。

第二，重新做完整 norm ledger 后，继续压小 `rho` 的边际作用已经清楚：它只能把条件性 normalized ray saving 从 `1/8` 提升到任意 `<1/2`，却无法达到 A013 物理恢复所需的 `>1`。所以后续不应继续在“把 rho 从 0.01 再压到 0.001”上耗费任务；这不会改变主瓶颈。

**最小后继命题**应转向以下二者之一：

1. 证明目标 orientation `h=ag,u=bg` 的 literal physical ray-factorization，并寻找超越正 `L2`/Cauchy ledger 的 signed reciprocal covariance；或
2. 重构物理恢复，使目标不再要求一个逐 q normalized atom 提供 `>1` 个 logarithm，并同时消除 A013 中未量化的 `N^{o(1)}` / source-epsilon 恢复项。

在这两项之一发生前，继续单独优化 subpower 截断阈值不会闭合主路线。

## 使用但未重证的输入

- ordinary Davenport uniform additive Möbius estimate，对任意固定 logarithmic exponent；
- A003 的 exact semigroup projector 与 harmonic Euler product；
- A004 的 short-ray positive counting；
- A006 的 completion ledger，但仅作为 `W(B)` 下的条件命题；
- A013 的外层恢复公式与当前恢复缺口；
- A018 的 taper-only prime-point `L2` 地板；
- 标准 prime/von-Mangoldt 二次矩上界。

没有读取同批 A025–A048 的任何输出，没有认证真实 full physical weight，也没有把未量化 `N^{o(1)}` 改写成固定对数幂。
