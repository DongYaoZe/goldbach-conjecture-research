# A011 — Murty 混合矩及长侧误差审计

交付状态：FINAL

数学状态：PASS（仅就本任务限定的混合矩公式与 long complementary side 使用而言闭合）。

## 1. 结论

令
\[
A_Y(n):=\sum_{d\mid n}\mu(d)\log(Y/d)_+,
\qquad D=\log(Z_1/Z_0).
\]
任务包中的真实系数满足
\[
c(1)=0,
\qquad
c(n)=-\frac{A_{Z_1}(n)-A_{Z_0}(n)}D\quad(n>1).
\]
对本题的长 dyadic 区间 \(M<n\le 2M\)（其中 \(M\gg1\)），独立重算得到
\[
\boxed{
\sum_{M<n\le2M}c(n)^2
=\frac{M}{D}
+O\!\left(\frac{M+Z_1^2}{D^2}\right).}
\]
因此当长 complementary variable \(M=V\ge \sqrt P\) 时，因 \(D=\eta\log N\)，
\[
\sum_{V<n\le2V}c(n)^2\ll_\eta \frac{V}{\log N}.
\]
进一步仅由非负性，任意物理模数 \(q\) 都有
\[
\sum_{\substack{V<n\le2V\\(n,q)=1}}|c(n)|^2
\le
\sum_{V<n\le2V}|c(n)|^2
\ll_\eta \frac{V}{\log N}.
\]
这里**不**声称 unit projection 后仍保留同一个渐近主项。

## 2. Murty Proposition 2.4 源核验

已直接取得并读取 V. Kumar Murty, *The Barban–Vehov Theorem in Arithmetic Progressions*, Hardy–Ramanujan Journal 41 (2018), Proposition 2.4。

原文先固定 \(1\le z_1\le z_2\)，定义
\[
\Lambda_i(d)=
\begin{cases}
\mu(d)\log(z_i/d),& d\le z_i,\\
0,&d>z_i,
\end{cases}
\]
并令
\[
S_{i,j}=\sum_{\substack{n\le X\\ n\equiv b\pmod r}}
\left(\sum_{d\mid n}\Lambda_i(d)\right)
\left(\sum_{e\mid n}\Lambda_j(e)\right).
\]
Proposition 2.4 给出
\[
S_{i,j}
=\frac{X}{\phi(r)}\log\min(z_i,z_j)
+O(z_i z_j)
+O\!\left(\frac{X\sigma(r)}{\phi(r)^2}\right).
\]
取 Murty 的进展模数 \(r=1\)（这不是本项目的物理 \(q\sim Q\)），便得到
\[
\boxed{
F_{Y,Z}(X):=\sum_{n\le X}A_Y(n)A_Z(n)
=X\log\min(Y,Z)+O(X+YZ).}
\]

关于范围：Proposition 2.4 的印刷陈述本身没有另写 \(Y\le X\) 或 \(Z\le X\) 条件；它位于证明 Theorem 2.1 的 §2，而 Theorem 2.1 的外层假设是 \(r z_2^2\le X\)。Prop. 2.4 随后的直接证明由同余计数、lcm 展开和 Graham 的 Lemma 2.5 完成，所展示的推导没有再使用 \(r z_2^2\le X\)。因此最保守的引用读法也可把 §2 的外层条件一并保留。对本任务没有歧义，因为 long side 实际满足更强的 \(Z_1^2\ll V\)。

Murty 的 \(a(n)\) 正是
\[
a(n)=\frac{A_{Z_1}(n)-A_{Z_0}(n)}D,
\]
故对 \(n>1\)，\(c(n)=-a(n)\)。但 Murty 明确有 \(a(1)=1\)，而本项目 \(c(1)=0\)；这是下面前缀账目必须单独记住的唯一单点差异。

## 3. 两平方项与两个混合项的独立展开

设 \(I=(M,2M]\)，且 \(M\ge1\)，于是 \(1\notin I\)。则
\[
D^2\sum_{n\in I}c(n)^2
=
\sum_{n\in I}A_{Z_1}(n)^2
+
\sum_{n\in I}A_{Z_0}(n)^2
-
2\sum_{n\in I}A_{Z_1}(n)A_{Z_0}(n).
\]
这就是两个平方项加两个有符号混合项（交叉项出现两次）。

由 Murty 的前缀式相减，任意 \(Y,Z\) 有
\[
F_{Y,Z}(2M)-F_{Y,Z}(M)
=M\log\min(Y,Z)+O(M+YZ).
\]
因此三类实际贡献为
\[
\begin{aligned}
Z_1,Z_1:&\quad M\log Z_1+O(M+Z_1^2),\\
Z_0,Z_0:&\quad M\log Z_0+O(M+Z_0^2),\\
Z_1,Z_0:&\quad M\log Z_0+O(M+Z_0Z_1).
\end{aligned}
\]
主项系数严格等于
\[
\log Z_1+\log Z_0-2\log Z_0
=\log(Z_1/Z_0)=D.
\]
全部误差合并为
\[
O(M+Z_1^2+Z_0^2+Z_0Z_1)=O(M+Z_1^2),
\]
再除以 \(D^2\)，即得目标公式。这里不存在漏掉一个 \(D\) 的问题：主项先是 \(MD\)，除 \(D^2\) 后为 \(M/D\)；所有 Murty 误差均直接除 \(D^2\)。

### n=1 的精确账

因为
\[
A_{Z_1}(1)-A_{Z_0}(1)=D,
\]
所以若直接在一个包含 1 的前缀上用平方差表示 \(c^2\)，右侧会比真实 \(c^2\) 多 1。准确地，对 \(X\ge1\)，
\[
\sum_{n\le X}c(n)^2
=
\frac{F_{Z_1,Z_1}(X)+F_{Z_0,Z_0}(X)-2F_{Z_1,Z_0}(X)}{D^2}-1.
\]
但从 \(M\) 前缀减到 \(2M\) 前缀时这两个 \(-1\) 完全相消；而 long dyadic 区间本来就不含 1。因此目标式没有常数修正。

## 4. 与直接 lcm 计数的粗界比较

直接展开任意混合区间和：
\[
\sum_{n\in I}A_Y(n)A_Z(n)
=
\sum_{d\le Y,e\le Z}
\mu(d)\mu(e)L_Y(d)L_Z(e)
\left(\frac{M}{[d,e]}+O(1)\right),
\]
其中 \(L_Y(d)=\log(Y/d)_+\)。计数误差绝对值至多
\[
\left(\sum_{d\le Y}L_Y(d)\right)
\left(\sum_{e\le Z}L_Z(e)\right)
=O(YZ),
\]
因为 \(\sum_{d\le Y}\log(Y/d)=O(Y)\)。所以：

- 平方项的直接计数误差是 \(O(Y^2)\)；
- 混合项的直接计数误差是 \(O(YZ)\)；
- 这与 Murty Proposition 2.4 中的 \(O(z_i z_j)\) 完全一致。

直接 lcm 计数本身只把问题化为一个带符号 lcm 二次型；识别混合主项为 \(\log\min(Y,Z)\) 需要 Murty 这类 Barban–Vehov 输入。作为平方项的独立交叉核验，Zuniga Alterman Theorem 1 在 \(q=1\) 给出
\[
\sum_{d,e}\frac{\mu(d)\mu(e)}{[d,e]}
\log(U/d)_+\log(U/e)_+
=\log U+O(1),
\]
与平方项所需主系数一致；它不代替本题的 mixed \(Y\ne Z\) 输入。

若只求上界而不使用 mixed cancellation，也可由
\((A_{Z_1}-A_{Z_0})^2\le2A_{Z_1}^2+2A_{Z_0}^2\)
配合平方 lcm 估计得到
\[
\sum_I c(n)^2
\ll_\eta \frac{M}{\log N}+rac{Z_1^2}{(\log N)^2},
\]
但它不提供上面的精确 \(M/D\) 主项。

## 5. long complementary side 的正幂储备

本任务参数为
\[
Z_1=N^{1/12+2\eta},\qquad 0<\eta\le1/60,
\]
故
\[
Z_1^2=N^{1/6+4\eta}\le N^{7/30}.
\]
而 \(M=V\ge\sqrt P=N^{\beta/2}\)，且 \(\beta>9/16\)，所以
\[
\frac\beta2-\left(\frac16+4\eta\right)
>
\frac9{32}-\frac7{30}
=\frac{23}{480}>0.
\]
因此
\[
Z_1^2\ll V N^{-23/480}
\]
（若利用 \(K\Subset(9/16,7/12)\) 的紧性还能得到稍强的固定余量）。于是
\[
\frac{Z_1^2}{D^2}
=o\!\left(\frac{V}{D}\right),
\qquad
\frac{V}{D^2}=O_\eta\!\left(\frac{V}{(\log N)^2}\right),
\]
从而 long-side 二次矩确为 \(O_\eta(V/\log N)\)，且目标渐近式本身也有充分误差余量。

## 6. 实际作用与边界

本审计确认 Route445 在“短边是 prime、长 complementary side 是真实 tapered \(c\)”时所用的 coefficient-norm 输入是正确的，包括 mixed term、前缀相减、\(n=1\)、\(D\) 的幂和 \(Z_1^2\) counting error。

它只在未投影的长系数上使用 Murty 的固定模数 \(r=1\) 结果；对 \((n,q)=1\) 的物理 unit projection，仅用正性继承上界。因此没有导入任何随物理 \(q\) 增长的 Murty 常数，也没有声称投影后主项仍为 \(V/D\)。

本结果不产生新的 reciprocal covariance saving，也不触及短 complementary side 的全前缀问题。

最小后继任务：无。本题限定目标已闭合；全局后继仍应放在实际 signed reciprocal packet，而不是继续加强本二次矩。
