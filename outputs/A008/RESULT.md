# A008 — 下一固定短区间的 taper 精确公式

交付状态：FINAL

数学状态：CLOSED（仅对任务指定的固定区间 `2Z0<n<=4Z0`，并假设 `Z1>4Z0`）。没有把结论扩展到 `n<=Z1` 或一般短 `c` 区间。

## 1. 精确有限项公式

沿用任务包定义
\[
D=\log(Z_1/Z_0),\qquad
w(d)=\frac{\log(Z_1/d)_+-\log(Z_0/d)_+}{D},
\]
以及
\[
c(n)=\sum_{d\mid n}\mu(d)(1-w(d)).
\]

在本题范围 `2Z0<n<=4Z0` 且 `Z1>4Z0` 内，每个除数 `d|n` 都满足 `d<Z1`。并且

- `d<=Z0` 时 `w(d)=1`，故该除数贡献为 0；这包括严格边界 `d=Z0`；
- `Z0<d<Z1` 时
  \[
  1-w(d)=\frac{\log(d/Z_0)}D.
  \]

所以
\[
c(n)=\frac1D\sum_{\substack{d\mid n\\ d>Z_0}}\mu(d)\log(d/Z_0).
\tag{1}
\]

令 `k=n/d`。条件 `d>Z0` 等价于
\[
k<n/Z_0\le4.
\]
因此只有 `k=1,2,3` 可能出现，而且必须有 `k|n`。严格端点给出：

- `k=1`：在整个 `2Z0<n<=4Z0` 上出现；
- `k=2`：因本区间严格有 `n>2Z0`，故只要 `2|n` 就有 `n/2>Z0`；
- `k=3`：必须同时 `n>3Z0` 与 `3|n`；在 `n=3Z0` 时给的是 `d=Z0`，严格不贡献；
- `k=4`：不可能，因为需要 `4<n/Z0`。即使右端点 `n=4Z0` 恰可取整，也只有 `d=Z0`，仍严格不贡献。

故统一公式为
\[
\boxed{
 c(n)=\frac1D\left[
 \mu(n)L_1(n)
 +\mathbf1_{2\mid n}\mu(n/2)L_2(n)
 +\mathbf1_{n>3Z_0}\mathbf1_{3\mid n}\mu(n/3)L_3(n)
 \right],
}
\tag{2}
\]
其中
\[
L_k(n):=\log\frac{n}{kZ_0}.
\]

等价地，严格分段写成
\[
2Z_0<n\le3Z_0:
\quad
c(n)=\frac{\mu(n)L_1+\mathbf1_{2\mid n}\mu(n/2)L_2}{D},
\tag{3}
\]
以及
\[
3Z_0<n\le4Z_0:
\quad
c(n)=\frac{\mu(n)L_1+\mathbf1_{2\mid n}\mu(n/2)L_2+\mathbf1_{3\mid n}\mu(n/3)L_3}{D}.
\tag{4}
\]

这就是最低 cell 之后下一固定短区间的完整有限项表达式。

## 2. 平方自由失效与交叉项符号

记
\[
A=\mu(n)L_1,
\quad
B=\mathbf1_{2\mid n}\mu(n/2)L_2,
\quad
C=\mathbf1_{n>3Z_0}\mathbf1_{3\mid n}\mu(n/3)L_3.
\]
则 `Dc=A+B+C`。

三个平方项必须保留各自真正的 Möbius 支持：

- `A` 非零要求 `n` 平方自由；
- `B` 非零只要求 `n/2` 平方自由。因此当 `v_2(n)=2` 且其余部分平方自由时，`A=0` 但 `B` 可以非零；不能把 `B^2` 错换成 `mu(n)^2`；
- `C` 同理：当 `v_3(n)=2` 且其余部分平方自由时，`A=0` 但 `C` 可以非零。

交叉项有精确恒等式（`p||n` 表示 `v_p(n)=1`）：
\[
\mu(n)\,\mathbf1_{2\mid n}\mu(n/2)
=-\mathbf1_{2\parallel n}\mu(n/2)^2,
\tag{5}
\]
\[
\mu(n)\,\mathbf1_{3\mid n}\mu(n/3)
=-\mathbf1_{3\parallel n}\mu(n/3)^2,
\tag{6}
\]
而
\[
\mathbf1_{6\mid n}\mu(n/2)\mu(n/3)
=\mathbf1_{6\mid n}\mu(n)^2.
\tag{7}
\]
最后一式的原因是：`mu(n/2)` 与 `mu(n/3)` 若同时非零，则 `v_2(n)=v_3(n)=1` 且其他素数指数也至多 1，所以 `n` 本身平方自由；此时二者同号，乘积为 `+1`。

于是完整平方展开为
\[
\boxed{
\begin{aligned}
D^2c(n)^2={}&\mu(n)^2L_1^2
+\mathbf1_{2\mid n}\mu(n/2)^2L_2^2
+\mathbf1_{n>3Z_0}\mathbf1_{3\mid n}\mu(n/3)^2L_3^2\\
&-2\mathbf1_{2\parallel n}\mu(n/2)^2L_1L_2\\
&-2\mathbf1_{n>3Z_0}\mathbf1_{3\parallel n}\mu(n/3)^2L_1L_3\\
&+2\mathbf1_{n>3Z_0}\mathbf1_{6\mid n}\mu(n)^2L_2L_3.
\end{aligned}}
\tag{8}
\]

在所有实际出现的项上 `L_1,L_2,L_3>0`。因此前两个交叉项严格是非正贡献；`BC` 交叉项是非负贡献。符号没有遗漏。

## 3. 只用有限项得到的简单二次矩界

从 (8) 丢掉两个非正交叉项，并对唯一正交叉项用
\[
2L_2L_3\le L_2^2+L_3^2.
\]
在其支持 `6|n` 且 `mu(n)^2=1` 上，又有 `mu(n/2)^2=mu(n/3)^2=1`，故逐点得到
\[
D^2c(n)^2
\le
\mu(n)^2L_1^2
+2\mathbf1_{2\mid n}\mu(n/2)^2L_2^2
+2\mathbf1_{n>3Z_0}\mathbf1_{3\mid n}\mu(n/3)^2L_3^2.
\tag{9}
\]

在 `2Z0<n<=4Z0` 上
\[
0<L_1\le\log4,
\qquad
0<L_2\le\log2,
\qquad
0<L_3\le\log(4/3)
\]
（第三个只在 `n>3Z0` 时存在）。因此对整个指定区间
\[
\boxed{
\sum_{2Z_0<n\le4Z_0}c(n)^2
\le\frac1{D^2}
\left[
(2Z_0+1)(\log4)^2
+2(Z_0+1)(\log2)^2
+2\left(\frac{Z_0}{3}+1\right)(\log(4/3))^2
\right].
}
\tag{10}
\]
特别地，因 `D=eta log N`，
\[
\sum_{2Z_0<n\le4Z_0}c(n)^2
\ll_\eta \frac{Z_0}{(\log N)^2}.
\tag{11}
\]

还有一个更粗但对任意子集都立即可用的点态版本：由 (2)
\[
|c(n)|\le\frac{\log4+\log2+\log(4/3)}D
=\frac{\log(32/3)}D,
\tag{12}
\]
故任意整数集合 `S subset (2Z0,4Z0]` 满足
\[
\sum_{n\in S}c(n)^2
\le \#S\,\frac{\log(32/3)^2}{D^2}.
\tag{13}
\]

(10)–(13) 都只使用本题三项有限公式，不调用 Barban–Vehov 或更深筛法输入。

## 4. 有限核对

用 Python 标准库取 `Z0=100, Z1=500`（故 `Z1>4Z0`），逐个整数检查 `201<=n<=400`：

- 直接从 `sum_{d|n} mu(d)(1-w(d))` 计算；
- 与 (2) 的三项公式比较；
- 与 (8) 的平方展开比较。

共 200 个整数，公式失配 0，平方展开失配 0；浮点最大误差分别约 `1.33e-15` 与 `1.78e-15`。端点抽查也确认 `n=300` 不出现 `k=3`，`n=400` 不出现 `k=4`。

该计算只作代数/边界 sanity check，不代替上述证明。

## 5. 所用而未重证的输入与实际作用

仅使用任务包给定的 taper 定义和 `TAPER.md` §3、§7 中的父级定义：

- `c=(mu-alpha)*1` 与给定 `w(d)`；
- `D=log(Z1/Z0)`；
- 本题额外假设 `Z1>4Z0`。

没有使用本批其他 A 结果，也没有调用全 reciprocal covariance 结论。

实际作用：最低 cell `Z0<n<=2Z0` 的单项精确式可以无损延伸到下一固定倍数窗口 `2Z0<n<=4Z0`，此时仍只有至多三项，而且平方矩为 `O_eta(Z0/log^2 N)`。但从 `4Z0` 往上会出现新的 `k` 类；本结论不能据此偷扩成整个 `n<=Z1` 的统一短区间估计，也没有解决 signed ratio energy / reciprocal covariance。

本任务无后继卡点；若需要继续同一路线，最小自然后继是单独处理 `4Z0<n<=8Z0` 的 `k=1,...,7` 有限项递增，而不要直接跳到一般 Buchstab 深度。
