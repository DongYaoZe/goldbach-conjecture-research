# A018 — 归一化 taper 的素数二次矩下限

交付状态：FINAL

数学状态：PROVED（仅为任务包所述的有界方法障碍引理；不表示 Goldbach 主问题闭合）。

## 1. 结论

在保持同一个 exact modified Vaughan identity、同一 prime coefficient 与总归一化，并只允许

\[
\alpha(d)=\mu(d)w(d),\qquad w(1)=1,\qquad w(d)=0\quad(d\ge Z_1),
\]

以及

\[
c=(\mu-\alpha)*\mathbf 1
\]

的 cutoff 家族内，只改 taper 在 `(1,Z1)` 内的形状，**不可能**把长变量 `c` 的未加权二次矩从 `V/log N` 再省一个 `log N`。

更强地，对任何这样的 `w`，只要 `V\gg Z1`，都有

\[
\sum_{V<n\le 2V}|c(n)|^2\ \ge\ \pi(2V)-\pi(V)
\ \gg\ \frac{V}{\log N},
\]

而对任意 `q\le N^C`，删去 nonunits 后仍有

\[
\boxed{
\sum_{\substack{V<n\le2V\\(n,q)=1}} |c(n)|^2
\gg_{C,\eta,K} \frac{V}{\log N}.
}
\]

因此不可能在这个允许家族中得到统一的

\[
\sum_{V<n\le2V}|c(n)|^2\ll \frac{V}{(\log N)^2}
\]

或更一般的 `o(V/log N)` 型未加权上界。这个障碍已经发生在素数点上，不需要做无限维 taper 变分。

## 2. 素数点上的强制值

对素数 `p>Z1`，其约数只有 `1,p`。由 `w(1)=1`，

\[
(\mu-\alpha)(1)=1-1=0.
\]

又因为 `p\ge Z1` 且 cutoff 的 support 条件是 `w(p)=0`，

\[
\alpha(p)=\mu(p)w(p)=0,
\qquad
(\mu-\alpha)(p)=\mu(p)=-1.
\]

于是

\[
\boxed{c(p)=(\mu-\alpha)(1)+(\mu-\alpha)(p)=-1.}
\]

这一步完全不依赖 `w(d)` 在 `1<d<Z1` 内怎样平滑、分段、振荡或优化。若还保留原来的 plateau `w(d)=1` for `d\le Z0`，结论当然仍成立；事实上本证明只用了更弱的 `w(1)=1` 与 `d\ge Z1` 时 `w(d)=0`。

这也说明为什么不能通过“重新归一化”规避该点：若改变 `w(1)=1`、让 `w(p)` 在 `p>Z1` 非零，或给 `c` 另乘整体因子，就已经改变了任务允许的 cutoff/support、prime coefficient 或 exact identity 的总归一化，而不再是单纯改 taper。

## 3. PNT 下界

任务坐标中 `V` 是 Route445 长互补 dyadic 变量；§6 的关系 `UV\asymp HQ=P=N^\beta` 给出 `V\le N^{O(1)}`，而本题另有 `V\gg Z1=N^{1/12+2\eta}`。因此

\[
\log V\asymp \log N.
\]

PNT 的 dyadic 形式给出

\[
\pi(2V)-\pi(V)
=(1+o(1))\frac{V}{\log V}
\gg \frac{V}{\log N}.
\]

每个这样的素数都满足 `|c(p)|^2=1`，故

\[
\sum_{V<n\le2V}|c(n)|^2
\ge \sum_{V<p\le2V}1
\gg \frac{V}{\log N}.
\]

这里使用的外部算术输入只有普通 PNT；若只想要任务所需的固定常数下界，任何足以推出 dyadic prime count `\pi(2x)-\pi(x)\gg x/\log x` 的标准定量素数分布结论也足够。

## 4. 删除 nonunits 的代价

若素数 `p\in(V,2V]` 被 `(p,q)=1` 条件删去，则必有 `p\mid q`。设这样的不同素数共有 `r` 个，则

\[
V^r<\prod_{\substack{V<p\le2V\\p\mid q}}p\le q\le N^C.
\]

所以

\[
r\le \frac{C\log N}{\log V}
\le \frac{C}{1/12+2\eta}+o(1)
=O_{C,\eta}(1).
\]

因而 unit projection 最多删去常数个该 dyadic 区间中的素数。于是

\[
\sum_{\substack{V<n\le2V\\(n,q)=1}}|c(n)|^2
\ge \pi(2V)-\pi(V)-O_{C,\eta}(1)
\gg \frac{V}{\log N}.
\]

特别地，对实际 `q\asymp Q=N^{1/2}` 当然也成立，而且这个结论不需要任何 growing-modulus PNT。

## 5. 对 §5–6 两个 L2 norm 账本的实际作用

`TAPER.md` §5 对原 logarithmic taper 给出的长系数上界是

\[
\sum_{v\asymp V}|c(v)|^2\ll_\eta \frac{V}{\log N}
\]

（在本长变量区间 counting error 可吸收）。本任务的素数下界说明：在允许 cutoff 家族中，**长 `c` 的未加权 L2-squared 输入本身不可能通过 taper 优化再变成 `V/(log N)^2`**。

§6 的 norm-product 完成同时使用短 prime 一侧的平方范数与长 `c` 一侧的平方范数。短 prime 的实际 von Mangoldt coefficient 没有被 taper 改动，其未加权 prime square 本来就有

\[
\sum_{U<p\le2U}(\log p)^2\asymp U\log U.
\]

因此，任何仍然只是把这两个正的 L2 norm 送入 Cauchy/Parseval/complete-operator norm 的论证，不能指望“只优化 taper”在 long side 再制造一个 logarithm，从而打破 §6 的 log-neutral 账本。这里的 no-go 只针对这种 norm-only 路线。

## 6. 明确没有排除的东西

本下界**不**排除以下两类可能性：

1. **物理权重后的范数更小。** 实际 atom 的 smooth/Stieltjes/Fourier/selector 权重可能在素数点上变小、局部消失，或造成不同的 weighted norm。这里证明的是裸的、未加权 `c` 二次矩（以及只删除 `(v,q)>1` 的 unit-projected 裸范数）。
2. **signed covariance / reciprocal sum 有真实抵消。** 正的 L2 下界不能阻止带符号双线性和、Kloosterman completion 或 full reciprocal covariance 出现相位抵消。任务包已经声明 full reciprocal covariance 仍 OPEN；本结果对此没有给出负结论。

所以正确表述是：**在保持 exact identity 与 support/normalization 的 cutoff 家族内，taper-only 优化无法改善 long `c` 的未加权二次矩到多一个 log；但它不是“所有方法都不能突破”的定理。**

## 7. 所用且未重证的输入

- `TAPER.md` §3：exact modified Vaughan identity 与 `c=(mu-alpha)*1` 的定义。
- `TAPER.md` §5：原 logarithmic taper 的 long-side 二次矩上界背景。
- `TAPER.md` §6：两 L2 norm 的 completion 账本及 `UV\asymp HQ=P` 的尺度关系。
- 普通 PNT 的 dyadic prime-counting 结论。

无需额外 cutoff 正则性假设；无需 growing-`q` 素数定理；无需变分优化。

## 8. 对原问题的实际作用

A018 把“是否可仅靠重新设计归一化 taper 再省一个 log”这一支排除了：素数点固定值 `c(p)=-1` 给出不可绕过的 `V/log N` 裸 L2 地板。后续若要继续争取 logarithmic saving，必须使用任务范围之外的信息，例如真正的物理权重结构、prime/long 两侧相关性或 signed reciprocal covariance，而不是继续优化同一 support/normalization 下的 taper 形状。
