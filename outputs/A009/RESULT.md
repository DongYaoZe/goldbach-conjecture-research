# A009 — buffered Vaughan 的 Type I 删除审计

交付状态：FINAL  
数学状态：PASS（在任务包声明的物理 h 截断/系数分离/恢复输入下，Route444 与 Route445 的 Type I 统一删除成立；但 Irving 源条件必须按“长系数为常数 1，log/平滑长权另用 Abel–Stieltjes 移除”表述，不能说成允许任意长系数。）

## 1. 结论

Route444 的 sharp cutoff 与 Route445 的 tapered cutoff 都能把全部 Type I 项正值删除到
\[
N^{1-\eta+o(1)}.
\]
任务包给定范围内没有新的 Type I 障碍：

- Route444：给定 \(0<\eta\le 1/36\) 全部通过；单独就 Type-I 删除而言，参数实际上可到 \(0<\eta\le 1/12\)。
- Route445：给定 \(0<\eta\le 1/60\) 全部通过；单独就 Type-I 删除而言，参数实际上可到 \(0<\eta\le 1/18\)。

后两个更宽范围只说明 Type-I 估计本身；不替代父级对 Type-II support、proper powers、ratio geometry 等施加的更窄范围。

第一处需要修正文案而非数学结论的问题是 Irving 的系数条件：其 Type-I lemma 并不允许任意长变量系数。原文在 bilinear sums 章节先设 \(|\alpha_l|,|\beta_m|\le1\)，随后明确定义 Type I 为 \(\beta_m=1\)。因此实际 Vaughan 项必须逐项化到这个形状；本题中可以做到。

## 2. exact Vaughan identity 给出的两个 Type-I short-factor 上限

### Route444 sharp cutoff

记 \(\alpha=\mu_{\le Z}\)。任务包中的 exact identity 是
\[
\Lambda=\alpha*\log-\alpha*\mathbf1*\Lambda_{\le R}
+\Lambda_{\le R}+((\mu-\alpha)*\mathbf1)*\Lambda_{>R}.
\]

第一 Type-I 项 \(\alpha*\log\) 写成 \(n=dm\)：短因子 \(d\le Z\)，短系数 \(\mu(d)\)，长系数 \(\log m\)。故第一 short-factor 上限是
\[
L\le Z=N^{1/12+\eta}.
\]

第二 Type-I 项 \(-\alpha*\mathbf1*\Lambda_{\le R}\) 写成 \(n=drm\)，合并 \(l=dr\)：
\[
L\le ZR=N^{(1/12+\eta)+(1/6-2\eta)}=N^{1/4-\eta}.
\]
这才是 sharp Route444 的完整 Type-I 最大短长度；与旧的 \(U_0=H\) 无关。

### Route445 tapered cutoff

这里
\[
\alpha(d)=\mu(d)w(d),\qquad |w(d)|\le1,\qquad \operatorname{supp}\alpha\subseteq[1,Z_1].
\]
exact identity 为
\[
\Lambda=\alpha*\log-\alpha*\mathbf1*\Lambda_{\le R}
+\Lambda_{\le R}+c*\Lambda_{>R}.
\]

因此第一 Type-I short factor 满足
\[
L\le Z_1=N^{1/12+2\eta},
\]
第二 Type-I short factor 满足
\[
L\le Z_1R=N^{(1/12+2\eta)+(1/6-3\eta)}=N^{1/4-\eta}.
\]
所以 taper 后第二 Type-I 边界仍精确落在 \(N^{1/4-\eta}\)，并未多付一个 buffer。

## 3. Irving 原文的真实系数条件

本地原文 `outputs/G483/sources/irving-src/kloost_paper2.tex` 的 bilinear sums 章节定义
\[
W_{a,q}=\sum_{l\sim L,m\sim M\atop(lm,q)=1}
\alpha_l\beta_m e_q(a\overline{lm}),
\]
并明确说 throughout the section \(\alpha_l,\beta_m\) 是任意复数但满足 \(|\alpha_l|,|\beta_m|\le1\)；随后：若 \(\beta_m=1\)，称为 Type I。Type-I lemma（原文约 lines 287--305）就是在 \(\beta_m=1\) 下证明的。

所以不能把 lemma 解释为允许任意 bounded/divisor-bounded 的长系数。实际两类 Vaughan 项如下处理：

1. \(\alpha*\log\)：短系数 \(\alpha_l=\mu(l)\) 或 \(\mu(l)w(l)\)，绝对值 \(\le1\)；长端 \(\log m\) 不是 lemma 原样的 \(1\)，但可对长变量做一次 Abel/partial summation。Irving 原文在 Vaughan 讨论中也明确允许用 partial summation 支付 logarithmic weight。代价只有 \(\log N=N^{o(1)}\)。

2. \(-\alpha*\mathbf1*\Lambda_{\le R}\)：合并短变量 \(l=dr\)，其系数
\[
\gamma_l=\sum_{dr=l\atop d\le Z_*\,,\ r\le R}\alpha(d)\Lambda(r),
\qquad Z_*=Z\text{ 或 }Z_1.
\]
因 \(|\alpha(d)|\le1\)，有精确点态界
\[
|\gamma_l|\le\sum_{r\mid l}\Lambda(r)=\log l\ll\log N.
\]
除以 \(O(\log N)\) 后短系数落入 Irving 的 \(|\alpha_l|\le1\) 类，再把该对数乘回；长端正好来自卷积中的 \(\mathbf1\)，即 \(\beta_m=1\)。

任务包声明的固定深度 smooth/Abel–Stieltjes/Fourier 分离若附加一变量平滑权，其总变差/恢复成本按父级输入为 \(N^{o(1)}\)。本审计不支持“任意离散长 selector”；若将来出现这种权，Irving Type I 不能直接使用。

## 4. growing numerator \(a=Nh\)：逐式 gcd 求和

不用 Irving 后面只写给 \(a>0\) 的平均式，直接从其 pointwise Type-I/Weil 估计出发；这样 \(h<0\) 也自动覆盖。对任意非零整数 \(a\)，在 \(q\asymp Q\) 上有（已把上面的 log/短系数归一代价并入 \(N^{o(1)}\)）
\[
|W_{a,q}(L,M)|
\ll \Big((a,q)(LM/q+L)+q^{1/2}L\Big)N^{o(1)}.
\]

对 gcd 项，使用恒等式 \(g=\sum_{d\mid g}\varphi(d)\)：
\[
\begin{aligned}
\sum_{Q\le q<2Q}(a,q)
&=\sum_{d\mid a}\varphi(d)\#\{Q\le q<2Q:d\mid q\}\\
&\le \sum_{d\mid a,\ d\le2Q}\varphi(d)(Q/d+1)\\
&\le Q\tau(|a|)+2Q\tau(|a|)\\
&\ll Q\tau(|a|).
\end{aligned}
\]
这里常数无关紧要。

于是 \(LM\asymp P\) 时
\[
\begin{aligned}
\sum_{q\asymp Q}|W_{a,q}|
&\ll \left[(LM/Q+L)Q\tau(|a|)+Q^{3/2}L\right]N^{o(1)}\\
&\ll \left[P+QL+Q^{3/2}L\right]\tau(|a|)N^{o(1)}\\
&\ll \left[P+Q^{3/2}L\right]N^{o(1)}.
\end{aligned}
\]

物理截断为 \(0<|h|\le H(\log N)^B\)，故
\[
|a|=N|h|\le NH(\log N)^B=N^{\beta+1/2+o(1)},
\]
在固定紧区间 \(\beta\in K\) 上是统一的多项式大小；标准 divisor bound 给出
\[
\tau(|Nh|)=N^{o(1)}
\]
且对全部保留的 \(h\) 一致。因此 growing numerator 不造成固定幂损失，也无需假定 \((Nh,q)=1\)。

## 5. 指数核对与精确 Type-I-only η 范围

因 \(Q=N^{1/2}\)，有 \(Q^{3/2}=N^{3/4}\)。

### sharp

第二 Type-I 最大长度 \(L\le ZR=N^{1/4-\eta}\)，所以
\[
Q^{3/2}L\le N^{1-\eta}.
\]
第一 Type-I 长度 \(L\le Z=N^{1/12+\eta}\)，所以
\[
Q^{3/2}L\le N^{5/6+\eta}.
\]
要它也不超过 \(N^{1-\eta}\)，恰需
\[
5/6+\eta\le1-\eta\iff \eta\le1/12.
\]
故 Type-I 删除本身的 sharp 精确范围为
\[
0<\eta\le1/12.
\]
Route444 实际只用到 \(\eta\le1/36\)，安全通过。

### tapered

第二 Type-I 最大长度 \(L\le Z_1R=N^{1/4-\eta}\)，仍给 \(N^{1-\eta}\)。第一 Type-I 长度 \(L\le Z_1=N^{1/12+2\eta}\)，给
\[
Q^{3/2}L\le N^{5/6+2\eta}.
\]
所需且恰好的条件是
\[
5/6+2\eta\le1-\eta\iff \eta\le1/18.
\]
故 Type-I 删除本身的 tapered 精确范围为
\[
0<\eta\le1/18.
\]
Route445 的 \(0<\eta\le1/60\) 因其他 support/proper-power 条件更窄，Type I 这里有充分余量。

另外 \(P=N^\beta\) 且 \(\beta<7/12\)，在上述两个 Type-I-only 范围内都远小于 \(N^{1-\eta}\)，所以 \(P\) 项不是限制来源。

## 6. h 尾和、单位条件与全模数恢复

- h 主段：父级输入声明归一化 \(H^{-1}\) 后的保留 h 权与物理系数总成本为 \(N^{o(1)}\)。上面的每-h估计对全部 \(|h|\le H(\log N)^B\) 一致，因此求和后仍为 \(N^{1-\eta+o(1)}\)。
- h 尾：父级输入声明 Fourier/h 权快速衰减；选择任务包既定的多对数截断后，尾可压到任意所需负幂，因而不影响本目标。本项作为声明输入使用，未在 A009 重证。
- 单位条件：Irving 的 \(W_{a,q}\) 本来就带 \((lm,q)=1\)。原物理项的条件是分解前 \((n,q)=1\)；写 \(n=lm\)（第二 Type I 中 \(l=dr\)）后它与 \((lm,q)=1\) 完全一致，没有额外 unit-projection 误差。
- 全模数恢复：上述 gcd 估计直接对所有 \(q\asymp Q\) 求正值和，允许 \((Nh,q)>1\)。因此从物理模数子集扩大到全 dyadic 模数只会增大这个上界；不需要在 Type I 阶段先删除 bad target-gcd 模数，也没有隐藏的模数恢复损失。
- hyperbolic 条件：Irving 原文 lines 326--329 明说，使用 Type-I lemma 时可在证明中加入 \(lm\sim x\) 条件；任务包的固定深度平滑/区间切分只付 \(N^{o(1)}\)。

## 7. 对原问题的实际作用

A009 关闭的是一个局部审计点：Route444/445 的 buffered Vaughan Type I 部分确实可以完全从后续 reciprocal covariance 问题中删除，并达到目标 \(N^{1-\eta+o(1)}\)。它不解决也不触碰任务包明确标为 OPEN 的 full reciprocal covariance / Type II 难点。

需要回写父级时只应修正一句源条件：Irving Type I 是“short coefficient 任意 bounded（divisor/log 型可归一吸收），long coefficient =1；长端 log/平滑权通过 Abel–Stieltjes 移除”，而不是“任意两端系数均允许”。

## 未重证的输入

仅使用任务包允许的父级输入：物理一次计数、固定深度一变量分离/恢复、\(H^{-1}\) 归一化后的 h 权总成本 \(N^{o(1)}\)、快速 h 尾衰减，以及 dyadic/hyperbolic 切分的 \(N^{o(1)}\) 成本。Irving 的 Type-I lemma 与 Vaughan-range 说明已从本地原始 TeX 对应段落直接核验。

最小后继任务：无 Type-I 必要后继；若继续主线，应回到 Route445 的 Type-II reciprocal covariance，而不是继续加固 Type I。
