# A031 — prime-short 真系数的非中性相关估计

交付状态：FINAL

数学状态：**PARTIAL PROVED / TARGET OPEN**。本题把 prime-short 长互补系数 `c` 的真实截断 Möbius/除数结构直接留在倒数相位中，得到两个可复核的 signed-correlation 接口。第一个接口给出真正的 fixed-`q` 幂抵消，但在完整 `q,h` 与短素数恢复后仍比 `N` 高一个精确的小固定幂；第二个接口用 Korolev 的任意整数模 Möbius reciprocal 定理得到真正的负对数，但 scalar 化后丢失短素数/物理向量范数，完整恢复仍高出 `N` 一个 `H` 级固定幂。因此本题没有闭合 Route445 的 prime-short covariance，但把“真系数为何仍未突破”压缩成了两个明确失败式，并定位了一个很窄的 quantitative gap。

## 1. 选定的 prime-short cell 与真系数展开

固定

\[
\eta=\frac1{60},\qquad
Z_0=N^{1/10},\qquad Z_1=R=N^{7/60},
\qquad Q=N^{1/2},\qquad P=N^\beta,
\]
其中
\[
\frac9{16}<\beta<\frac7{12},\qquad H=P/Q.
\]

取与 A014 同尺度的第一个完整 prime-short dyadic cell
\[
2R<p\le4R,
\qquad U=N^{7/60+o(1)},
\]
把短变量记作真素数 `p`。长变量 `v` 满足
\[
UV\asymp P,
\qquad
V=N^{\beta-7/60+o(1)},
\]
即
\[
\frac{107}{240}<\log_N V<\frac7{15}.
\tag{1.1}
\]

Route445 的实际 taper 为
\[
w(d)=\frac{\log(Z_1/d)_+-\log(Z_0/d)_+}{\log(Z_1/Z_0)},
\qquad
\alpha(d)=\mu(d)w(d),
\qquad
c=(\mu-\alpha)*\mathbf1.
\]
因此对每个 `v>1` 有精确恒等式
\[
\boxed{
 c(v)=\sum_{d\mid v}\mu(d)(1-w(d)).
}
\tag{1.2}
\]
特别地，若 `d\ge Z_1`，则 `w(d)=0`，这一除数层的真实系数就是裸的
\[
\boxed{\mu(d).}
\tag{1.3}
\]
这一步没有把 `c` 换成模型权，也没有先取绝对值。

在一个 normalized physical atom 上，忽略只付 `N^{o(1)}` 的固定维 smooth/Stieltjes restoration 记号，prime-short 部分可按 (1.2) 写成
\[
\mathcal T
=\frac1H\sum_h\sum_{q\in\mathcal Q_{\rm phys}}b_{q,h}
\sum_{p\asymp U}^{\rm prime}(\log p)
\sum_{dm\asymp V}
\mu(d)(1-w(d))
W_{q,h}(p,dm)
 e_q\!\left(Nh\overline{pdm}\right),
\tag{1.4}
\]
连同原有单位条件。这里 `b_{q,h}` 的真实 joint `(q,h)` 数据保留；下面若对 `q` 正恢复，会明确说明这一步已经不再利用它的符号。

## 2. 第一种开法：在最优 divisor split 上直接使用 general-modulus bilinear reciprocal estimate

### 2.1 取真实 Möbius divisor 层 `d\asymp N^{1/6}`

令
\[
D_*:=N^{1/6}.
\]
因为
\[
\frac16-\frac7{60}=\frac1{20}>0,
\]
所以这一整个 dyadic divisor 层满足 `d>Z1`，由 (1.3) 其系数精确为 `mu(d)`。

写
\[
v=dm,\qquad d\asymp D_*,
\]
则
\[
M:=V/D_*
=N^{\beta-17/60+o(1)},
\]
且端点为
\[
\frac{67}{240}<\log_N M<\frac3{10}.
\tag{2.1}
\]
把短素数与 `m` 合并成
\[
n=pm\asymp W,
\qquad
W=N^{\beta-1/6+o(1)}.
\tag{2.2}
\]
对固定 `q,h`，该层成为真正的双线性倒数积
\[
B_{q,h}
=
\sum_{d\asymp D_*}\mu(d)
\sum_{n\asymp W}\gamma_{q,h}(n)
 e_q\!\left(Nh\bar d\bar n\right),
\tag{2.3}
\]
其中 `gamma` 是 `n=pm` 的真素数/互补卷积系数。其表示数与 `log p` 只造成 divisor/logarithmic `N^{o(1)}`；固定 `q` 时单位投影亦可保留在两个 coefficient arrays 中。

### 2.2 Bourgain–Garaev 的精确 saving

使用历史 G419 已经从原始 Bourgain–Garaev general-modulus Theorem 3 审核出的 arbitrary-bounded-coefficient bilinear公式。若一个 grouped side 的 `N` 指数为 `x`，其 `q`-相对指数是 `lambda=2x`；moment `k` 的 loss 记为
\[
d_k(\lambda)
=\max\left\{(k-1)\lambda-\frac12,
\frac12-k\lambda\right\}.
\]
两边 moment 为 `k1,k2` 时，q-power saving 是
\[
\delta
=-\frac{d_{k_1}(2x)+d_{k_2}(2\beta-2x)}{2k_1k_2}.
\tag{2.4}
\]

本层恰取到连续最优 split
\[
x=\frac16,
\qquad (k_1,k_2)=(2,1).
\]
于是
\[
d_2(1/3)=-\frac16,
\qquad
d_1(2\beta-1/3)=\frac56-2\beta,
\]
从而
\[
\boxed{
\delta_{BG}=\frac\beta2-\frac16.
}
\tag{2.5}
\]
因此 (2.3) 真正得到
\[
|B_{q,h}|
\ll P\,q^{-\delta_{BG}}N^{o(1)}.
\tag{2.6}
\]
这是一个**非平凡 signed correlation bound**：它直接使用真实 `mu(d)` 倒数相位，而不是完整 Kloosterman operator norm。

更重要的是，G419 对所有连续 two-block splits 的优化已经证明 (2.5) 是这一 general-modulus Bourgain–Garaev 架构在总乘积 `P` 上能给出的最佳 q-saving。由于本题真实 divisor range 确实包含 `x=1/6`，这里不是因选错 `d` 尺度而失败；它已经命中了该架构的最优点。

### 2.3 完整恢复后的精确失败式

`H^{-1}` 与 material `h` 数目在 power ledger 上相消；再把 physical `q\asymp Q` 正恢复，短素数已包含在 `gamma` 中。由 `QP=NH`，(2.6) 给
\[
\mathcal T_{D_*}
\ll QP\,Q^{-\delta_{BG}}N^{o(1)}.
\tag{2.7}
\]
注意这里的 `Q^{-delta}` 中 `Q=N^{1/2}`，所以
\[
\log_N \mathcal T_{D_*}
\le
\frac12+\beta-rac12\left(\frac\beta2-\frac16\right)
=
\boxed{\frac7{12}+\frac{3\beta}{4}}.
\tag{2.8}
\]
与目标尺度 `N` 比较，超额恰为
\[
\boxed{
\left(\frac7{12}+\frac{3\beta}{4}\right)-1
=
\frac{9\beta-5}{12}.
}
\tag{2.9}
\]
在本 strip 两端，
\[
\beta=\frac9{16}:\quad
E=\frac{193}{192}=1+\frac1{192},
\]
\[
\beta=\frac7{12}:\quad
E=\frac{49}{48}=1+\frac1{48}.
\tag{2.10}
\]

等价地，从 raw restored mass `QP=NH` 降到 `N`，需要 q-saving
\[
\delta_{\rm req}=\log_QH=2\beta-1.
\]
而 (2.5) 少了
\[
\boxed{
\Delta_q
=(2\beta-1)-\left(\frac\beta2-\frac16\right)
=\frac{9\beta-5}{6}.
}
\tag{2.11}
\]
这在 strip 入口是 `1/96`，顶端是 `1/24`。

该方法的临界线是
\[
\delta_{BG}>\delta_{req}
\iff \beta<\frac59.
\tag{2.12}
\]
而
\[
\frac9{16}-\frac59=\frac1{144}>0.
\]
所以它在当前 strip 开始前刚刚失效。即使 transition divisor 层另带任意固定负对数，也不可能跨过 (2.9) 的固定幂缺口。

**结论 1。** 真 `mu(d)` 确实产生 fixed-q power cancellation，但当前最强已审核 general-modulus two-block theorem在完整恢复后仍比 neutral `N` 高 `N^{1/192}` 到 `N^{1/48}`。与已有 complete-operator `N` 上界取最小后，不能得到任何 `N/log^A` 或 `NH^{-theta}` 改进。

## 3. 第二种不同开法：长 Möbius divisor 上的 Korolev scalar reciprocal cancellation

第一种开法不是“没有 sign cancellation”，而是 power 不够。按任务要求再检查一个结构不同的 opening。

取 (1.2) 中
\[
m\le L^B,\qquad L=\log N,
\]
的 small-cofactor 部分。此时
\[
d\asymp V/m,
\]
并且对充分大 `N` 有 `d>Z1`，故系数仍是精确 `mu(d)`。

固定 `q,h,p,m`，只看 primitive numerator 的有利层；其 d-row 是
\[
S_{q,h,p,m}
=
\sum_{d\asymp V/m}^{'}
\mu(d)\,W(d)
 e_q\!\left(A_{q,h,p,m}\bar d\right),
\tag{3.1}
\]
其中 prime 表示 unit 条件，`A` 与 `q` 互素；normalized smooth weight由 Abel 处理。

历史 G988 已直接核对 Korolev 2018 Theorem 1：对任意充分大整数模 `q`、固定 `epsilon>0`、
\[
q^{1/2+\epsilon}\ll X\le q,
\]
以及乘法系数 `|f|<=1`，有相对
\[
\frac{\log\log q}{\log q}
\]
的 scalar saving。这里取 `epsilon=1/4`。因为
\[
V\ge N^{107/240+o(1)},
\qquad
q^{3/4}=N^{3/8},
\]
两者有固定 margin
\[
\frac{107}{240}-\frac38=\frac{17}{240}>0.
\]
故对所有 `m<=L^B`，(3.1) source-range 合法，并给
\[
|S_{q,h,p,m}|
\ll \frac Vm\frac{\log\log N}{\log N}N^{o(1)}.
\tag{3.2}
\]

绝对恢复 small cofactor `m` 只付
\[
\sum_{m\le L^B}\frac1m\ll\log\log N,
\]
因此固定 `q,h,p` 的该真系数组件满足
\[
\ll
V\frac{(\log\log N)^2}{\log N}N^{o(1)}.
\tag{3.3}
\]
这也是一个真实 signed reciprocal saving，并非 L2 正范数结果。

但 Korolev 是 scalar in `(h,p,m)`。若按其字面接口先固定这些变量，再绝对恢复短素数、material frequency 和 physical q，则
\[
\mathcal T_{m\le L^B}^{\rm scalar}
\ll
Q U V\frac{(\log\log N)^2}{\log N}N^{o(1)}
=
\boxed{
NH\frac{(\log\log N)^2}{\log N}N^{o(1)}.
}
\tag{3.4}
\]
因为 `H=N^{\beta-1/2}` 是固定正幂，(3.4) 仍比 `N` 大固定幂；其负对数不能补回 lost coherent norm。

Korolev 的 prime-modulus fixed-power Möbius theorem也不能直接修复这一点：本题 physical modulus `q` 是复合 one-count modulus；CRT 只处理其 giant-prime factor会留下另一 CRT factor的 reciprocal oscillatory coefficient，超出该 scalar prime-modulus theorem的字面接口。这里不把这种未证明 extension 当正结果。

**结论 2。** scalar Möbius reciprocal theorem确实“看见”了真 `mu(d)` sign，但完整物理恢复的范数错误；需要 vector/square-function 版本，而不是再加强 scalar 的 logarithm。

## 4. 两种失败不是 A014/A018 的重复

- A018 只证明裸 `c` 的正二次矩有 `V/log N` 地板。本题没有试图改善该二次矩；(2.6) 与 (3.2) 都直接使用 signed Möbius reciprocal cancellation。
- A014 研究的是完成后的 `Gamma(z) x Bhat(k)` Kloosterman interval theorem，并证明 Fourier block Cauchy 恰好把增益恢复成 1。本题第一种开法**不做该 completion**，而是先把真实 `c` 打开为 divisor convolution，在原 incomplete reciprocal product上使用 general-modulus bilinear theorem；它得到的失败不是“中性 1”，而是精确 fixed-power deficit (2.11)。
- 第二种开法甚至不使用 bilinear complete norm，而是在长 Möbius divisor上直接获得 scalar reciprocal negative log；失败发生在物理变量恢复的范数，而非 Fourier-block recovery。

因此 A031 新增的是：**真系数确实存在可调用的 signed cancellation，但现有 source interfaces分别卡在一个很小的 power deficit和一个 vector-norm deficit。**

## 5. 当前最小剩余命题

最值得保留的界面是 `d\asymp N^{1/6}`。在该层，真实系数就是 `mu(d)`，另一边是实际 `prime * cofactor` convolution，而且现有一般模数 bilinear theorem只差
\[
q^{-\Delta_q},
\qquad
\Delta_q=\frac{9\beta-5}{6}
\in\left(\frac1{96},\frac1{24}\right)
\]
的额外 q-saving 才第一次降到 `N` 以下。

一个最小后继可以表述为：对实际 fixed-target physical `(q,h)` family 和
\[
D=N^{1/6},\qquad W=P/D,
\]
证明一个 **Möbius-aware aggregate bilinear reciprocal estimate**，在 Bourgain–Garaev (2.6) 之上再恢复至少 `q^{-Delta_q-epsilon}`，同时保持 `(q,h)` one-count 与 `prime * m` coefficient在同一个向量范数中，不先对 `p,h,q` 作 L1 scalar restoration。若目标直接是
\[
N H^{-\theta},
\]
则总 q-saving应超过
\[
(1+\theta)(2\beta-1).
\]

等价的另一方向，是把 Korolev 的 d-row saving升级成对 `(p,m,h,q)` 的 square-function/vector-valued estimate，使 `mu(d)` 的 cancellation与 short-prime ratio/physical q coherence同时发生。

这两种形式都明确利用当前仍活着的真实结构；单纯重做完整 Kloosterman operator norm、单纯优化 taper 的正二次矩、或逐 row scalar Korolev 都不足。

## 6. 使用的输入与限制

使用但未在本题重证：

1. `PARENT_2026-09-05_U1TAPER`：Route445 exact modified Vaughan identity、prime-short 参数、真实 `c` 定义、物理 one-count/恢复账本。
2. `PARENT_2026-09-05_U1BUFFER`：prime-short support buffer、unit/good-target-gcd discipline与真实 physical atom 的 normalization。
3. A018：只作为“正 L2 taper-only 路线已被排除”的边界，不作本题证明输入。
4. A014：只作为 completed Blomer–Pascadi block recovery 的负基线。
5. 历史 G419 对 Bourgain–Garaev general-modulus Theorem 3 的 primary-source theorem interface与连续 split 优化；本题重新代入了自己的真 divisor split并独立核算全部指数。
6. 历史 G988 对 Korolev 2018 Theorem 1 的 primary-source核验；本题只在其字面 arbitrary-integer-modulus scalar range使用。

本题没有读取同批 A025–A048 的其他输出；没有把 A005 的错误 ray BV 当成目标接口，也没有使用 A006 的条件性 physical-weight 假设或 A007/A012 的未闭合 source transfer。

## 7. 对主问题的实际作用

A031 没有证明 prime-short 全组件的非中性上界，但把“真系数是否值得继续追”从模糊状态推进了一步：答案是**值得**。`c` 打开后确实出现一个 source-legal 的裸 Möbius inverse variable，并且已有 theorem能给真正的 power/log cancellation。当前阻碍不是 sign 完全不可见，而是现有 theorem 的 norm/aggregation强度略低：最好的一般模数 two-block power只差 q-exponent `1/96` 到 `1/24`，scalar Möbius theorem则丢失整个 coherent physical norm。

因此数学状态保持 OPEN，但后继目标已经缩成“vector/aggregate Möbius-aware reciprocal theorem”，而不是再次优化正范数或重复 completion。
