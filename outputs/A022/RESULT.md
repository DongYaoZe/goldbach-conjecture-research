# A022 — 主项常数与两层递推的一致性

交付状态：FINAL

数学状态：PASS（仅针对本题的主项常数、orientation、旧层微分递推与 outer-support 归一化；带下述显式适用域。不认证 primary distribution theorem，不审数值/区间程序。）

## 1. 结论

独立重算后，SOURCE_TRANSFER §7 的局部密度 `g(d)=1/φ(d)`、奇素数筛积常数、`4C(N)` 主项系数、G895 的 once-counted `r≤q` 方向约定，以及两层 Buchstab 插入中旧 upper-integrand 的 differential recurrence 彼此一致。

没有额外的 orientation factor 2。`4C(N)` 中的 4 来自

\[
2e^{-\gamma}\times 2e^\gamma=4,
\]

即“去掉 `p=2` 后的 Mertens 因子”乘“线性筛函数归一化”，不是把 `(r,q)` 与 `(q,r)` 同时计算。

两点必须写成范围条件，而不能当成全局恒等式：

1. 反导公式
   \[
   \frac d{dv}\frac{\phi(d_s/v)}v
   =-\frac{\Phi((d_s-v)/v)}{v^2}
   \]
   只对固定 `s`、固定 `d_s=θ(s)-λ-s` 的旧 level 使用，并处在线性筛 lower differential equation 的有效区间（通常写作 `d_s/v>2`，端点可由连续性处理）。不能把含 `θ(s+v)` 的新 level 直接代入同一反导。
2. `W_λ(s)` 只在实际 outer upper endpoint 是 `θ(s)-λ` 且 `θ(s)=(1+s)/2` 时成立。对给定
   \[
   \theta(s)=\min\{(1+s)/2,(32-34s)/39,57/64-3s/2\},
   \]
   第一分支的精确范围是 `s≤25/128`。再加父级 retained-strip 条件 `1/a>θ(s)-λ` 后，才得到题中写出的 `W_λ(s)`。

在这些声明范围内，本题未发现常数、符号或方向计数的不一致。

## 2. 单位 residue pairs 与 `g(d)`

固定 squarefree `d` 且 `(d,N)=1`。在单位 residue pairs

\[
(r,q)\in(\mathbb Z/d\mathbb Z)^\times\times(\mathbb Z/d\mathbb Z)^\times
\]

中考察

\[
rq\equiv N\pmod d.
\]

每取一个单位 `r`，有且只有一个单位

\[
q\equiv Nr^{-1}\pmod d.
\]

故满足同余的有序单位对恰有 `φ(d)` 个，而总有序单位对有 `φ(d)^2` 个，因此

\[
\boxed{g(d)=\frac1{\varphi(d)}}.
\]

这里“有序”只是局部 residue 变量有不同角色，不意味着物理 semiprime 要再乘 2。G895 的物理对象已经固定 `r≤q`；不同素因子只有一个排序，平方 `r=q` 也只出现一次。

### `p=2`

`N` 为偶数，所以 `2|N`。主区间中的物理素数 `r,q` 为奇数；模 2 的唯一单位对满足 `rq≡1 (mod 2)`，而 `N≡0 (mod 2)`，故

\[
g(2)=0.
\]

因此 `2` 不进入 `P_N(y)` 的筛积。若误把公式 `g(p)=1/(p-1)` 延伸到 `p=2`，会得到错误的零筛积；正确陈述始终是对 `p∤N` 的筛素数。

## 3. Euler product 与 `4C(N)`

对奇素数 `p∤N`，

\[
1-g(p)=1-\frac1{p-1}=\frac{p-2}{p-1}.
\]

分解为

\[
\frac{p-2}{p-1}
=\left(1-\frac1p\right)
\left(1-\frac1{(p-1)^2}\right).
\]

于是

\[
V_N(y)=\prod_{3\le p<y,\ p\nmid N}
\left(1-\frac1{p-1}\right).
\]

把所有奇素数的第二因子收成

\[
\prod_{p>2}\left(1-\frac1{(p-1)^2}\right),
\]

而对 `p|N` 补回被筛积省略的局部因子

\[
\left(1-\frac1{p-1}\right)^{-1}=\frac{p-1}{p-2},
\]

正好得到题中

\[
C(N)=\prod_{p>2}\left(1-(p-1)^{-2}\right)
\prod_{p>2,\ p\mid N}\frac{p-1}{p-2}.
\]

另一方面，Mertens 给

\[
\prod_{3\le p<y}\left(1-\frac1p\right)
\sim\frac{2e^{-\gamma}}{\log y},
\]

这里的 `2` 正是因为没有乘 `p=2` 的因子 `1/2`。故在 SOURCE_TRANSFER 所声明的大素因子 `p|N` 尾部为 `1+o(1)` 的条件下，

\[
\boxed{V_N(y)\sim\frac{2e^{-\gamma}C(N)}{\log y}}.
\]

若写

\[
\Phi=\frac{F}{2e^\gamma},\qquad
\phi=\frac{f}{2e^\gamma},
\]

则

\[
V_N(y)F(u)\sim
\frac{4C(N)}{\log y}\Phi(u),
\]

lower sieve 同理给 `4C(N)φ(u)/log y`。因此局部 main-term 的公共 singular coefficient 确实是 `4C(N)`。

## 4. 为什么没有 orientation 2

G895 的 bad population 定义已经是

\[
B_a(N)=\#\{(p,r,q):N=p+rq,\ r\le q,\ r>q^{a-1}\}.
\]

若 `r<q`，唯一使用较小者作 `r`；若 `r=q`，平方只出现一次。因此没有 ordered/unordered conversion。

局部同余计数中的 `(r mod d,q mod d)` 虽然是有序 pair，但这是因为两个坐标对应固定的物理角色；它没有把同一个物理整数 `rq` 复制成两项。故若在 `4C(N)` 之外再补一个 2，会与 G895 §3 的 once-counted normalization 冲突。

结论：

\[
\boxed{\text{orientation factor}=1.}
\]

## 5. 线性筛 differential recurrence：shift 与符号

令

\[
d_s=\vartheta(s)-\lambda-s
\]

并在对 `v` 微分时固定 `s`，所以 `d_s` 是常数。设

\[
u=\frac{d_s}{v}.
\]

归一化后的线性筛 differential system 在 lower equation 的有效区间给

\[
(u\phi(u))'=\Phi(u-1).
\]

于是

\[
\begin{aligned}
\frac d{dv}\left(\frac{\phi(d_s/v)}v\right)
&=-\frac{u\phi'(u)+\phi(u)}{v^2}\\
&=-\frac{(u\phi(u))'}{v^2}\\
&=-\frac{\Phi(u-1)}{v^2}\\
&=-\frac{\Phi((d_s-v)/v)}{v^2}.
\end{aligned}
\]

所以：

- shifted argument 必须是 `(d_s-v)/v=u-1`；
- 符号必须是负号；
- 对任一完整区间 `[v_0,v_1]`，
  \[
  \int_{v_0}^{v_1}\frac{\Phi((d_s-v)/v)}{v^2}\,dv
  =\frac{\phi(d_s/v_0)}{v_0}
  -\frac{\phi(d_s/v_1)}{v_1}.
  \]

因此把全部旧 second-prime 区间按共同端点拼起来，内部边界逐项望远镜消掉，只留下旧 first-layer lower-sieve 主项的端点。这就是“完整第二素数积分重构一层 lower term”的精确含义；没有额外符号，也没有第二个 orientation 常数。

### 关键审计点：不能对新 level 偷用同一反导

父级的新 upper argument 是

\[
u_1(s,v)=\frac{\vartheta(s+v)-\lambda-s-v}{v},
\]

而旧 argument 是

\[
u_0(s,v)=\frac{\vartheta(s)-\lambda-s-v}{v}.
\]

旧 recurrence 的 `d_s` 不依赖 `v`；但新 numerator 含 `θ(s+v)`。若把

\[
\frac{\phi((\vartheta(s+v)-\lambda-s)/v)}v
\]

直接微分，会出现 `θ'(s+v)` 的链式法则项，故不等于单纯的 `-Φ(u_1)/v^2`。

SOURCE_TRANSFER 的实际逻辑并未犯此错误：它只用旧 integrand 的完整积分做 telescoping，然后在允许区域 `\mathcal R` 上把旧 upper bound 点态替换为新 upper bound，并把差

\[
\Phi(u_0)-\Phi(u_1)
\]

保留为二维 gain integral。这个组织方式是正确的。

要把 gain 称为正增益，还需在 `\mathcal R` 上有相应的点态单调性，例如 `θ(s+v)≥θ(s)` 使 `u_1≥u_0`，再用 upper sieve 函数的单调性。该点属于所选 `\mathcal R` 的支持条件，不是 differential identity 自己提供的。

## 6. `t=rq, ρ` 的物理 density

从 prime-pair 连续主项

\[
\frac{dr}{\log r}\frac{dq}{\log q}
\]

作变量代换

\[
t=rq,\qquad
\rho=\frac{\log r}{\log t},
\]

则

\[
r=t^\rho,\qquad q=t^{1-\rho}.
\]

令 `x=log t`，则

\[
\log r=\rho x,\qquad
\log q=(1-\rho)x,
\]

且

\[
\left|\frac{\partial(\log r,\log q)}
{\partial(x,\rho)}\right|=x.
\]

由 `dt=t dx` 得

\[
\boxed{
\frac{dr}{\log r}\frac{dq}{\log q}
=\frac{dt}{\log t}\,
\frac{d\rho}{\rho(1-\rho)}.
}
\]

这与 SOURCE_TRANSFER §7 完全一致。

## 7. bad support 与 `W_λ(s)` 的精确适用域

因为 `r≤q`，有

\[
\rho\le\frac12.
\]

而 bad 条件

\[
r>q^{a-1}
\]

等价于

\[
\rho>(a-1)(1-\rho)
\iff
\rho>\frac{a-1}{a}=\tau(a).
\]

令

\[
L=1-\rho,
\]

则完整 bad outer support 是

\[
\boxed{\frac12\le L<\frac1a.}
\]

固定第一层参数 `s` 后，新 source-transfer 只在 `L≤θ(s)-λ` 的 retained strip 上生效，因此实际 outer upper endpoint 是

\[
U(s)=\min\left\{\frac1a,\vartheta(s)-\lambda\right\}.
\]

所以一般 outer weight 应写成

\[
\int_{1/2}^{U(s)}\frac{dL}{L(1-L)}
=\log\frac{U(s)}{1-U(s)}.
\]

题中

\[
W_\lambda(s)=
\log\frac{1+s-2\lambda}{1-s+2\lambda}
\]

并不是全局公式。先求 `θ` 的第一分支范围：

\[
\frac{1+s}{2}\le\frac{32-34s}{39}
\iff s\le\frac{25}{107},
\]

\[
\frac{1+s}{2}\le\frac{57}{64}-\frac{3s}{2}
\iff s\le\frac{25}{128}.
\]

故

\[
\boxed{\vartheta(s)=\frac{1+s}{2}\quad(0\le s\le25/128).}
\]

在此分支且父级声明的 retained-strip 条件

\[
\frac1a>\vartheta(s)-\lambda
\]

成立时，`U=θ(s)-λ`，于是

\[
\begin{aligned}
\int_{1/2}^{\vartheta(s)-\lambda}
\frac{dL}{L(1-L)}
&=\log\frac{\vartheta(s)-\lambda}
{1-\vartheta(s)+\lambda}\\
&=\log\frac{1+s-2\lambda}{1-s+2\lambda}\\
&=W_\lambda(s).
\end{aligned}
\]

若 `1/a≤θ(s)-λ`，上端应改为 `1/a`；若 `s>25/128` 进入其他 `θ` 分支，也必须用一般的 `log(U/(1-U))`，不能继续写上述 `W_λ(s)`。

## 8. 与 G895 `K(a)` 的常数一致性

G895 §5 给出的未修正物理块为

\[
\int_{\tau(a)}^{1/2}
\frac{4/(1-\rho)}{\rho(1-\rho)}\,d\rho.
\]

作 `L=1-ρ`，即

\[
4\int_{1/2}^{1/a}
\frac{dL}{L^2(1-L)}.
\]

利用

\[
\frac1{L^2(1-L)}
=\frac1L+\frac1{L^2}+\frac1{1-L},
\]

得到

\[
\begin{aligned}
4\int_{1/2}^{1/a}\frac{dL}{L^2(1-L)}
&=4\left[
\log\frac{L}{1-L}-\frac1L
\right]_{1/2}^{1/a}\\
&=4\bigl(2-a-\log(a-1)\bigr).
\end{aligned}
\]

这正是 G895 的

\[
\boxed{K_0(a)=4(2-a-\log(a-1)).}
\]

因此 baseline `K(a)` 的物理系数与 SOURCE_TRANSFER 的 local sieve `4C(N)` 归一化在同一尺度上。两层替代给出的

\[
E_{\mathcal R,\lambda}
=4\iint_{\mathcal R}
\frac{W_\lambda(s)}{s v^2}
\{\Phi(u_0)-\Phi(u_1)\}\,ds\,dv
\]

前面的 4 正好与 `K_0` 的 4 匹配，不应再乘或除 orientation 2。

符号也一致：G895 §5 的 correction 是对一个“已经在全局 bad count 中被减掉”的 Buchstab 层取得正 lower bound，因此正 gain `E` 改善 bad upper coefficient 时应出现为

\[
K(a)-E_{\mathcal R,\lambda},
\]

而不是 `K(a)+E`。

## 9. 本题未重证的输入

本审计使用但不重新证明：

- PNT/Mertens；
- 标准 dimension-one linear sieve differential system 及 `f,F` 的常规连续性/单调性性质；
- SOURCE_TRANSFER 声明的 source theorem、packet factorization、冻结误差与大素因子 `p|N` 尾部 `1+o(1)`；
- G895 §3 的 once-counted 物理分解与平方只算一次；
- G895 §5 已定义的 baseline `K(a)` 框架与 globally-subtracted Buchstab correction 的物理符号。

这些均属于本任务明确不认证的父级输入。

## 10. 对原问题的实际作用

A022 排除了一个会直接摧毁 Route443 数值余量的归一化风险：新两层插入没有隐藏的 `×2`/`÷2` orientation 错误，`4C(N)` 与 G895 的 `K(a)` 使用同一 singular-constant convention；旧第二素数层的 telescoping shift 与负号也正确。

同时，本审计把两个容易被误写成“全局恒等式”的公式限定到了实际支持：

- recurrence：固定旧 `d_s` 且处在 lower differential regime；
- `W_λ(s)`：`U=θ(s)-λ` 且 `θ(s)=(1+s)/2`，特别是 `s≤25/128`，并满足 retained-strip `1/a>θ(s)-λ`。

因此，在父级所声明的 retained region 上，主项常数与两层递推可以与既有 bad-count `K(a)` 无缝拼接。A022 本身不把 source/distribution theorem 或最终 Goldbach/Chen 结论提升为已证明。
