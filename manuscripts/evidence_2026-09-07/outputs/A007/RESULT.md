# A007 — Graham 全前缀 Barban–Vehov 定理源核验

交付状态：FINAL

数学状态：PREFIX_MOMENT_CLOSED_AT_q=1；ORIGINAL_GRAHAM_NUMBER_SOURCE_UNVERIFIED

## 结论

本题要找的经典全前缀定理确实存在，而且它正好控制项目的真实 logarithmic taper **组合平方**。根据 V. Kumar Murty 在正式期刊论文 *The Barban–Vehov Theorem in Arithmetic Progressions*, Hardy–Ramanujan Journal 41 (2018), 157–171 的引言对 Graham 1978 主结果的明确重述，令

\[
L_z(d):=\mu(d)\log(z/d)_+,
\qquad
\lambda(d):=\frac{L_{z_2}(d)-L_{z_1}(d)}{\log(z_2/z_1)},
\qquad
a(n):=\sum_{d\mid n}\lambda(d).
\]

当 \(1\le z_1\le z_2\) 时，Graham 的全前缀渐近式为

\[
\sum_{n\le X}|a(n)|^2
=\frac{X}{\log(z_2/z_1)}
 +O\!\left(\frac{X}{\log^2(z_2/z_1)}\right),
\qquad X\ge z_2,
\tag{G-high}
\]

以及

\[
\sum_{n\le X}|a(n)|^2
=\frac{X\log(X/z_1)}{\log^2(z_2/z_1)}
 +O\!\left(\frac{X}{\log^2(z_2/z_1)}\right),
\qquad z_1\le X\le z_2.
\tag{G-transition}
\]

Murty 2018 引言把这两式直接归于 S. Graham [Gr78]。同一结果还被 Balasubramanian–Murty 1992, *Zeros of Dirichlet L-functions*, Proposition (1.1) 按上述两段形式重述。

取项目参数
\[
z_1=Z_0,\qquad z_2=Z_1,\qquad D=\log(Z_1/Z_0)=\eta\log N.
\]
项目的
\[
\alpha(d)=\mu(d)\frac{\log(Z_1/d)_+-\log(Z_0/d)_+}{D}
\]
恰好就是 Graham 的 \(\lambda(d)\)。又因 \(\mu*\mathbf 1=\varepsilon\)，
\[
c=(\mu-\alpha)*\mathbf 1=\varepsilon-a.
\]
故
\[
c(1)=0,\qquad c(n)=-a(n)\quad(n>1),
\]
而对任何 \(X\ge1\)
\[
\sum_{n\le X}c(n)^2=\sum_{n\le X}|a(n)|^2-1.
\tag{map}
\]

因此项目真实 taper 的全前缀二次矩为

\[
\sum_{n\le M}c(n)^2
=\frac{M\log(M/Z_0)}{D^2}+O\!\left(\frac{M}{D^2}+1\right),
\qquad Z_0\le M\le Z_1,
\tag{1}
\]

以及

\[
\sum_{n\le M}c(n)^2
=\frac{M}{D}+O\!\left(\frac{M}{D^2}+1\right),
\qquad M\ge Z_1.
\tag{2}
\]

特别地，在本项目的固定 \(\eta>0\) 情形，整个
\[
Z_0<M\lesssim Z_1^2
\]
范围都统一有
\[
\boxed{\sum_{n\le M}c(n)^2\ll \frac{M}{D}\asymp_\eta \frac{M}{\log N}.}
\tag{3}
\]
这里没有直接展开 lcm 计数所产生的 \(+Z_1^2/D^2\) 误差；这正是 Graham 全前缀结果相对于 TAPER.md §5 的直接计数式的实际增益。

## 区间版本能得到什么

对 dyadic cell，正性已经足够给
\[
\sum_{M<n\le2M}c(n)^2\le \sum_{n\le2M}c(n)^2\ll \frac{M}{D}
\qquad(M\ge Z_0),
\tag{4}
\]
所以本题关心的短变量 dyadic 范数范围被覆盖。

如果 \(M\ge Z_1\)，还可直接相减 (2) 得到
\[
\sum_{M<n\le2M}c(n)^2
=\frac{M}{D}+O\!\left(\frac{M}{D^2}\right).
\tag{5}
\]

但 Graham 是**前缀**定理。对一般短区间 \((x,x+L]\) 直接相减两个前缀渐近式时，两个误差只给到约 \(O(x/D^2)\)，不能无条件声称统一的 \(O(L/D)\) 当 \(L\ll x/D\)。因此本结果足以处理 dyadic/可比较长度区间，不应改写成任意短区间定理。

## 平方单项、混合项与真实 taper 组合必须区分

写
\[
a(n)=\frac{\Lambda_{Z_1}^{\rm whole}(n)-\Lambda_{Z_0}^{\rm whole}(n)}D,
\qquad
\Lambda_Z^{\rm whole}(n)=\sum_{d\mid n}\mu(d)\log(Z/d)_+.
\]
Graham 控制的是
\[
\sum_{n\le X}\left|\Lambda_{Z_1}^{\rm whole}(n)-\Lambda_{Z_0}^{\rm whole}(n)\right|^2/D^2,
\]
即两个平方单项与混合项合在一起后的真实 taper 平方。**本核验没有得到**下列各项分别具有同样的全前缀无 \(Z_1^2\) 误差：
\[
\sum (\Lambda_{Z_1}^{\rm whole})^2,
\quad
\sum (\Lambda_{Z_0}^{\rm whole})^2,
\quad
\sum \Lambda_{Z_1}^{\rm whole}\Lambda_{Z_0}^{\rm whole}.
\]
Murty Proposition 2.4 在 \(r=1\) 对这些展开项给的是 \(X\log\min(z_i,z_j)+O(X+z_i z_j)\) 型式；在 \(X<Z_1^2\) 时单独使用仍保留 counting error。Graham 的优势是**组合后的 cancellation**，不能拆开继承。

## q=1 与物理 growing-q 单位投影

Graham 原结果是 modulus \(1\) 的未投影前缀和；它没有给 growing \(q\) 下的单位投影渐近主项。

但若项目只需要单位删除后的二次矩上界，则由非负性立即有，对任意物理 \(q\)，
\[
\sum_{\substack{n\le M\\(n,q)=1}}|c(n)|^2
\le \sum_{n\le M}|c(n)|^2
\ll \frac{M}{D},
\tag{6}
\]
同理 dyadic 区间也有 \(O(M/D)\)。因此**作为 L2 上界**，无需任何 growing-q 常数；但 (1)、(2)、(5) 的渐近主项不能据此投影到 \((n,q)=1\)。

这也不等于 signed reciprocal covariance 的估计；这里只关闭了真实 taper 系数的二次范数输入。

## 源核验状态与编号

1. Murty 正式期刊 PDF 已直接读取。引言明确写出 Graham 的两段全前缀渐近式，并给参考文献：
   S. Graham, *An asymptotic estimate related to Selberg's sieve*, Journal of Number Theory 10 (1978), 83–94.
   DOI: 10.1016/0022-314X(78)90010-0.

2. Elsevier/ScienceDirect 正式页面确认题名、作者、卷期、页码、DOI；University of Michigan Deep Blue 机构仓库也有该论文记录，handle 为 2027.42/22663，并列出 PDF `0000216.pdf`。

3. 但是本轮对 Graham 原 PDF 的实际正文读取未成功：ScienceDirect 正文入口返回访问限制；Deep Blue 的正文入口被 Cloudflare challenge 阻断。因此**不能诚实声称已直接核到 Graham 原论文中的定理编号或原文对 implied constant 的措辞**。

4. 可复核编号层面：Murty 2018 引言中的 Graham 两段公式是未编号叙述；Balasubramanian–Murty 1992 把 Graham 主结果编号为 Proposition (1.1)。这足以核定数学内容，但不等于 Graham 1978 自身的编号。

常数方面，Murty 的重述使用无参数下标的 \(O\)-记号，公式中没有 \(q,K,\eta\) 等外部参数；用于本项目时可把其视为 q=1 下对 \(z_1,z_2,X\) 一致的经典绝对型误差。由于原 Graham 正文未打开，本报告不冒充核验过其原文对常数的文字声明。

## 对原问题的实际作用

A007 把 TAPER.md §7 所说的“Graham all-prefix 是自然输入”提升为可用的数学结论：

- 对真实 taper \(c\)，从最低边界一直到 \(Z_1\) 用 transition formula；
- 从 \(Z_1\) 到 \(Z_1^2\) 乃至更长用 high formula；
- 整个短变量 dyadic 范围统一获得 \(\|c\|_2^2\ll M/D\)，消除直接 lcm 展开中的 \(Z_1^2\) counting-error 障碍；
- 该闭合仅是系数 L2 范数，不闭合 signed ratio/reciprocal covariance，也不产生 growing-q 投影渐近式。

## 最小后继任务

若以后确实需要“原论文编号级”引用，只需单独取得 Graham 1978 JNT 10, 83–94 的正文并核对首页/主定理编号及其 implied-constant 原句；无需重新做本报告的参数映射或数学推导。
