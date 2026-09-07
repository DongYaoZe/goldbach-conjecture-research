# A034 — 真实物理 q 家族的加权密度收益

交付状态：FINAL  
数学状态：**PROVED（q-family 加权质量与阈值转移） / CONDITIONAL（接到 A006 的全物理删除）**

令
\[
L=\log N,
\qquad Q=N^{1/2},
\qquad P=N^\beta,
\qquad H=P/Q,
\]
其中 \(\beta\) 位于 \((9/16,7/12)\) 的固定紧子区间。本结果只审计 G923/G981 当前 one-count terminal physical modulus family 及其正恢复质量，不把局部 saving 升格成全局 Goldbach 结论。

## 1. 结论先行

当前 G923/G981 terminal family 的物理模数不是任意 \(q\asymp Q\)，而是
\[
\boxed{q=rp},
\]
其中
\[
R=N^{2\beta-1},
\qquad
G=N^{3/2-2\beta},
\qquad
RG=Q,
\]
\(r\asymp R\) 属于 unrestricted squarefree \(\Omega(r)=7\) residual shell，\(p\asymp G\) 为唯一 giant prime。

因为
\[
\log_N(G/R)=\frac52-4\beta>0
\]
在整个任务 strip 上有固定正幂余量，所以 \(p>r\)；于是 \(p\) 是 \(q\) 的唯一最大素因子，映射
\[
(r,p)\mapsto q=rp
\]
是物理 one-count 单射，没有额外 divisor-selector multiplicity。

对这个真实 family，有
\[
\#\{r\asymp R:\mu^2(r)=1,\Omega(r)=7\}
\ll R\frac{(\log\log R)^6}{\log R}
=R L^{-1+o(1)},
\tag{A034.1}
\]
以及
\[
\#\{p\asymp G:p\text{ prime}\}\ll \frac G{\log G}\ll G L^{-1}.
\tag{A034.2}
\]
因此
\[
\boxed{
\#\mathcal Q_{\rm phys}
\ll Q L^{-2+o(1)}
}
\tag{A034.3}
\]
并且因 \(q\asymp Q\)，
\[
\boxed{
\sum_{q\in\mathcal Q_{\rm phys}}q
\ll N L^{-2+o(1)}.
}
\tag{A034.4}
\]

这两份 inverse-log 的来源不同：一份来自 giant prime \(p\)，另一份来自 unrestricted fixed-\(\Omega=7\) residual shell 本身。

但完整物理恢复里还有 G550/G583/G817 已明确识别的 **single Route125 scalar logarithm**。在 concrete direct-Abel normalization 下，其余 smooth/projective/h/gcd 恢复在当前 q-density 层可取绝对质量 \(O(1)\)，所以这一标量把 (A034.4) 的一份 \(L^{-1}\) 吃掉。最终真实 q-family 的加权总质量为
\[
\boxed{
\mathfrak M_{q,h}^{\rm phys}
\ll N L^{-1+o(1)}.
}
\tag{A034.5}
\]

因此：

- **giant-prime 稀疏性单独并不会留下净对数收益**；它正好被 Route125 的 \(+1\) scalar log 消耗；
- **真正仍留下的一份 inverse log 来自 unrestricted \(\Omega(r)=7\) residual density**；
- 无权计数只看到 “q 稀疏”，若不把 Route125 scalar、h 权重和 gcd/divisor states 放回去，会高估 giant-prime 的实际收益。

## 2. 真实 q-family 与 residual window

G923 的原始 terminal atom 是
\[
\frac1H\sum_h c_h
\sum_{n\asymp P}\Lambda(n)
\sum_{r\asymp R}\mu(r)
\sum_{p\asymp G\atop p\ \mathrm{prime}}
\Gamma_{n,h}(r,p)
 e_n(-Nh\overline{rp})
 e\!\left(\frac{Nh}{rpn}\right).
\tag{A034.6}
\]

G923 的 exact reciprocity 把两相位合成
\[
e_q(Nh\bar n),\qquad q=rp,
\]
而 G981 保留 actual Poisson coefficient、one-count 和 joint \((q,h)\) dependence；不能把真实系数擅自写成 \(b_qc_h\)。

G981 又明确把 G912 的 unrestricted squarefree \(\Omega(r)=7\) partition 作为当前 terminal ancestry 的物理 residual 结构。因此本题的 residual window 是
\[
\boxed{
\mathcal R_7(R)
=
\{r\asymp R:\mu^2(r)=1,\Omega(r)=7\},
}
\tag{A034.7}
\]
而不是 prescribed-seven-positive-power windows，也不是 arbitrary squarefree \(r\)。

G912 的 canonical partition 允许七个内部素因子高度不平衡、甚至若干为 \(N^{o(1)}\)，但这不会改变 aggregate scale \(r\asymp R\)。对 q-family 的**直接总质量**无需再乘 G912 的 \(O(L^6)\) cell entropy：canonical cells 是 disjoint partition，直接对完整 shell 求正质量就是 (A034.1)。只有当某个解析定理必须先对每 cell 给一个与 cell mass 无关的统一界，再正恢复各 cell 时，才会出现额外 entropy 账。

## 3. 联合 \((q,h)\) 权重：不做伪分离

定义 q-density 层的真实正质量
\[
\mathfrak M_0
:=
\frac1H
\sum_h |c_h|\,W_h
\sum_{q\in\mathcal Q_{\rm phys}}
q\,|\widetilde b_{q,h}|,
\tag{A034.8}
\]
其中：

- \(\widetilde b_{q,h}\) 是抽出 single Route125 scalar 后的 physical one-count / localizer / gcd coefficient；允许真实 joint \((q,h)\) dependence；
- \(W_h\) 代表有限阶 Abel/Stieltjes 或 conductor derivative 所需的 \((1+|h|/H)^j\) 权；
- 不假设 \(\widetilde b_{q,h}=\widetilde b_q d_h\)。

G583/G857 的 concrete \(C^{12}\) Poisson normalization 给
\[
\frac1H\sum_h|c_h|(1+|h|/H)^3\ll1,
\]
而 G857 的保守版本甚至允许更高固定阶后仍绝对可和。G857/G858 同时说明：

1. physical one-count selector 是 bounded indicator；
2. target/gcd support restrictions 删除项，只会降低正质量；
3. numerator-gcd descent 的关键 reciprocal weights 如 \(u^{-5/4}v^{-3/2}\) 绝对可和；
4. direct Abel normalization 在抽出 Route125 scalar 后有 \(O(1)\) projective/Stieltjes mass；
5. 当前 pretrace q-family 本身没有 synthetic \((r,s)\to\ell\) representation multiplicity；那是后续 Vaughan grouping 的 coefficient 问题，不能重复算进物理 q one-count。

因此在每个 concrete normalized atom 上可直接放大到裸 physical family：
\[
\mathfrak M_0
\ll
\sum_{q\in\mathcal Q_{\rm phys}}q
\ll N L^{-2+o(1)}.
\tag{A034.9}
\]

恢复 single Route125 scalar \(\ll L\) 后得到 (A034.5)：
\[
\boxed{
\mathfrak M_{q,h}^{\rm phys}
\ll N L^{-1+o(1)}.
}
\tag{A034.10}
\]

这一步已经包含 h 的 \(1/H\) Poisson normalization；不能再把 \(H\) cardinality 当额外 gain 或 loss。

## 4. giant-prime 的 \(1/L\) 为什么会被吃掉

物理 giant-prime coordinate 原来就是 unit-weight prime indicator。G817 在端点审计中合法地写成
\[
1_{p\ \mathrm{prime}}
=\frac{\Lambda(p)}{\log p}
\]
在 prime support 上，并保留 global \(1/\log G\)。这说明 prime density 的 \(L^{-1}\) 是真实的，而不是虚构的。

但 G550/G583 同时明确：恢复 Route125 central lift 有一个 single macroscopic scalar \(L^{+1}\)。所以若 residual \(r\) 是 arbitrary squarefree、不给任何额外 density，则
\[
\underbrace{L^{-1}}_{p\text{ prime}}
\times
\underbrace{L^{+1}}_{\text{Route125 scalar}}
=L^0.
\tag{A034.11}
\]

这正是“无权 giant-prime count 有对数节省，但加权物理总量未必有”的具体实例。

当前 G923/G981 family 恰好还有 unrestricted fixed-\(\Omega=7\) residual density
\[
L^{-1+o(1)},
\]
所以 (A034.11) 后仍保留
\[
\boxed{L^{-1+o(1)}}.
\tag{A034.12}
\]

比较三种 family：

1. arbitrary squarefree residual：raw q-density \(L^{-1}\)，恢复 scalar 后净 \(L^0\)；
2. unrestricted fixed \(\Omega(r)=7\)：raw q-density \(L^{-2+o(1)}\)，恢复 scalar 后净 \(L^{-1+o(1)}\)；
3. residual 为 exactly \(J\) 个 prescribed positive-power prime windows：raw q-density \(L^{-(J+1)}\)，恢复 scalar 后净 \(L^{-J}\)。

第三项与 G550/G583 早期 prescribed-\(J\) ledgers 一致；本题当前 physical family 对应第二项。

## 5. 接到局部 \(qL^{-\sigma}\) 的恢复阈值

设一个 q-local theorem 对当前 normalized physical atom 给出
\[
|T_q^{\rm norm}|
\ll qL^{-\sigma}
\tag{A034.13}
\]
并且该 bound 对 actual joint \((q,h)\) atom 在 (A034.8) 的绝对 h-budget 下统一成立。

把 Route125 scalar 已计入 q-family mass，并把**除此之外**的其余恢复记成 \(L^{B_{\rm out}}\)。那么 (A034.10) 直接给
\[
\boxed{
|\mathcal U_{\Omega7}^{\rm phys}|
\ll
N L^{B_{\rm out}-1-\sigma+o(1)}.
}
\tag{A034.14}
\]

因此要得到
\[
o(N/L),
\]
充分且 sharp-at-ledger-level 的条件变成
\[
\boxed{
\sigma>B_{\rm out}.
}
\tag{A034.15}
\]

这比 A013 对 dense q-family 的条件
\[
\sigma>B+1
\]
少整整一份必须由局部 theorem 自己提供的 inverse log。原因不是 giant prime 单独帮了一份，而是：

- giant prime density \(-1\) 先抵消 Route125 scalar \(+1\)；
- residual fixed-\(\Omega7\) density再留下 \(-1+o(1)\)。

若用 A013 的总恢复指数 \(B=1+B_{\rm out}\)（其中 \(+1\) 是 Route125 scalar），则 (A034.15) 等价于
\[
\boxed{
\sigma>B-1.
}
\tag{A034.16}
\]
而不是 dense-family 的 \(\sigma>B+1\)。

这个“两单位阈值平移”来自 raw q-family 的两份 density logs；其中一份随后被 scalar 消耗。

## 6. 对 A006 的具体 \(\sigma=1/8\)

A006 在其 raywise regularity 假设 \(W(B)\) 下，对 good q 得到
\[
|T_q|\ll qL^{-1/8}
\]
并随后用粗计数 “\(O(Q)\) 个 q” 得到
\[
\sum_{q\asymp Q}|T_q|
\ll N L^{-1/8}.
\tag{A034.17}
\]

如果这一 same local estimate 确实可用于本 A034 的真实 G923/G981 \(\Omega(r)=7\) physical q-family，且 actual joint ray weights满足 A006 的物理接口，则把 A006 的粗 q-count 换成 (A034.3)，再恢复 Route125 scalar，得到
\[
\boxed{
\mathcal U_{A006,\Omega7}
\ll
N L^{-9/8+o(1)}
}
\tag{A034.18}
\]
在**没有其它正固定对数损失**时已经是 \(o(N/L)\)。

更一般地，若其余恢复为 \(L^{B_{\rm out}}\)，则
\[
\mathcal U_{A006,\Omega7}
\ll
N L^{-9/8+B_{\rm out}+o(1)},
\tag{A034.19}
\]
所以需要
\[
\boxed{B_{\rm out}<1/8.}
\tag{A034.20}
\]

因此 A034 对 A006 的判断是：

- **q-family 密度层本身足以把 A006 的 \(1/8\) saving 推过 \(N/L\) 门槛，并留下正好 \(1/8\) 的固定-log restoration 余量；**
- **但当前不能宣布 A006 全组件无条件闭合。** A006 自己仍未证明真实 raywise \(W(B)\) 接口；A013 还指出 grouped convolution / 某些恢复只记为未量化 \(N^{o(1)}\) 或未冻结的 fixed-log budget。任意未量化 \(N^{o(1)}\) 不能被 \(L^{-1/8}\) 自动吸收。

故 (A034.18) 是一个精确的 conditional promotion，不是全局 theorem。

## 7. gcd、divisor 与异常 q 层

本 q-density 结论没有遗漏以下层：

### 7.1 target gcd

G981 把 \((N,q)>N^{1/8}\) 的 q-family单独删除，并得到固定-power上界 \(N^{\beta+3/8+o(1)}\le N^{23/24+o(1)}\)。这部分比任何 \(N/L^A\) 都小，不参与 logarithmic binding ledger。

对 good target-gcd q，额外 coprimality restriction 只删 q，不会增加 (A034.10) 的正质量。

### 7.2 numerator gcd

G857/G858/G583 的 critical numerator-gcd states 带 \(u^{-5/4}v^{-3/2}\) 等绝对可和权；相应外和为 \(O(1)\)。因此它们不会消耗 (A034.12) 的 surviving residual log。

### 7.3 divisor / representation factors

physical map \((r,p)\to q\) 因 giant prime唯一而是 one-count，不出现 \(\tau(q)\) multiplicity。

后续 hard-Vaughan 中的 \((r,s)\to\ell\) grouped representation 是另一个 theorem-facing coefficient问题。G858 的 hostile-safe bound允许其为 \(N^{o(1)}\)；本题**没有**把它伪装成 fixed \(L^C\)，也没有把它误算到 raw q-density 里。它正是为什么 (A034.18) 仍只能 conditional promotion 的原因之一。

## 8. 实际作用

A034 把“物理 q-family 比所有 q 稀疏”这句话升级成可用于恢复账的精确式：
\[
\boxed{
\frac1H\sum_h|c_h|W_h
\sum_{q\in\mathcal Q_{\rm phys}}q|b_{q,h}|
\ll N L^{-1+o(1)}
}
\]
在此式中 single Route125 scalar 已恢复，而 h-family、one-count 与绝对可和 gcd states 已计入；没有假设 \(b_{q,h}\) 可分离。

这说明当前 q-local successor theorem 不必像 dense-q A013 模板那样独自再制造完整的 “比 \(1/L\) 多一份” saving。对 G923/G981 的 unrestricted \(\Omega7\) physical family，family density 本身已经支付了最终 \(N/L\) 门槛中的一份 inverse log；局部 theorem 只需严格战胜其余外部恢复。

但这并不解决 G981 的 neutral complete-Kloosterman operator：现有输入仍没有证明任何实际 \(\sigma>0\) 的 coefficient-specific q-local saving。A034 只精确降低了**一旦有 \(qL^{-\sigma}\) 后**的恢复门槛。

## 9. 最小剩余命题

只剩一个与 A034 直接相邻、最小的接口命题：

> 对 G981 当前 pretrace atom，证明所有不属于 Route125 scalar、Poisson h-budget、target/numerator gcd 的剩余 restoration 均为 \(L^{B_{\rm out}}\) 且 \(B_{\rm out}<1/8\)，并同时验证 A006 的最低 short-c raywise \(W(B)\) 表示对 actual joint \(b_{q,h}\) 成立；或者明确找出第一个超过 \(L^{1/8}\) / 未量化 \(N^{o(1)}\) 的真实损失。

若这一接口通过，则 A006 的 \(\sigma=1/8\) 与 A034 的 physical q-density 可直接合成 (A034.18)，删除该最低-cell \(\Omega7\) component。

## 使用且未重证的输入

- G923：exact terminal atom、\(q=rp\)、giant prime 唯一性及 reciprocity；
- G981：actual Poisson coefficient / joint \((q,h)\) discipline、current pretrace q-family；
- G912：unrestricted squarefree \(\Omega(r)=7\) residual shell 与 fixed-\(k\) almost-prime density量级；
- G583、G857、G858、G817、G550：single Route125 scalar、direct-Abel/h material budget、one-count/gcd normalization 与 giant-prime projector账；
- A013：dense-q local-saving 恢复模板；
- A006：条件性的 \(\sigma=1/8\) lowest short-c ray estimate。

没有读取同批 A025–A048 的其他输出，没有把未量化 \(N^{o(1)}\) 改写成固定对数幂，没有利用任何 target averaging。
