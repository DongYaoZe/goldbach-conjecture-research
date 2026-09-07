# U84 — 高 conductor residual character 与 giant reciprocal phase 的 hybrid isometry

日期：2026-09-07。数学状态：**PROVED PERIODIC ISOMETRY / SHORT-INTERVAL COVARIANCE STILL OPEN**。

## 1. 作用域

取 U78 的 primitive (d=1) 子族，假设

\[
(r_1,r_2)=1,\qquad (N,r_1r_2)=1,
\qquad \pi_1\ne\pi_2,
\]

并且 giant primes 不整除 $N r_1r_2$。令 $c=C_r$ 为 residual effective conductor，令

\[
\mathcal X_{>Y}(c)=
\{\chi\pmod c:\operatorname{cond}(\chi)>Y\}
\]

其中包含 U82 surviving 的非主字符；把其 residual 因子写成

\[
F^{>Y}_{c,A}(x)=
\sum_{\chi\in\mathcal X_{>Y}(c)}\alpha_{c,A}(\chi)\chi(x),
\qquad (x,c)=1.
\]

由 U78 的 exact CRT，固定 physical labels 后的 (n)-方向 giant 因子为

\[
V_{\lambda}(x)=
e_{r_1\pi_1}(Nh_1\bar x)\,
\overline{e_{r_2\pi_2}(Nh_2\bar x)}.
\tag{84.1}
\]

在本作用域中
\[
M=c\,r_1r_2\pi_1\pi_2
\]
可取为各局部模数的乘积；若有额外已固定的互素因子，只需把它们并入 (M)，论证不变。

## 2. 精确 hybrid-isometry

定义单位群上的函数

\[
W_{\lambda}(x)=V_{\lambda}(x)F^{>Y}_{c,A}(x),
\qquad (x,M)=1.
\]

由于 (V_{\lambda}) 是单位模数，且 CRT 投影
\((\mathbb Z/M\mathbb Z)^*\to(\mathbb Z/c\mathbb Z)^*\) 的每个纤维大小为
\(\varphi(M)/\varphi(c)\)，有精确恒等式

\[
\begin{aligned}
\frac1{\varphi(M)}
\sum_{(x,M)=1}|W_{\lambda}(x)|^2
&=\frac1{\varphi(M)}
\sum_{(x,M)=1}|F^{>Y}_{c,A}(x)|^2\\
&=\frac1{\varphi(c)}
\sum_{(x,c)=1}|F^{>Y}_{c,A}(x)|^2.
\end{aligned}
\tag{84.2}
\]

这一步不使用 Weil、素数分布或任何平均 (N) 的假设；它只是 CRT 纤维计数和
\(|e_q(\cdot)|=1)。因此，加入两枚 giant reciprocal phase（也包括固定 (h_1,h_2)）
在完整周期上是一个对角酉变换，不能改变 residual character 的 Parseval 能量。

## 3. 代入 U83 的高 conductor 账本

U83 给出

\[
\frac1{\varphi(c)}
\sum_{(x,c)=1}|F^{>Y}_{c,A}(x)|^2
=1+\frac1{c^2}-\frac2{c\varphi(c)}
 -O\!\left(\frac{Y^2N^{o(1)}}{c^2}\right).
\tag{84.3}
\]

在 U82 的范围
\[
c>H^{3/2},\qquad Y=H^{6/5},
\]
有 (Y^2/c^2\le H^{-3/5})，从而

\[
\boxed{
\frac1{\varphi(M)}\sum_{(x,M)=1}|W_{\lambda}(x)|^2
=1+O(H^{-3/5+o(1)}).
}
\tag{84.4}
\]

这个结论对每一个固定 primitive physical column
\(\lambda=(r_1,r_2,\pi_1,\pi_2,h_1,h_2)\) 和每一个允许的 (A) 都成立。

## 4. 对可行估计的严格约束

若某个 proposed theorem 只对单个 physical column 使用 residual character 的 (L^2) 范数、
Parseval，或先把 giant phases 取绝对值再套 coefficient-uniform large sieve，
则在完整周期上最多看到 (84.4) 的单位量，不能得到 (H^{-\theta})（任意固定
\(\theta>0\)）的 operator-norm saving。这个结论比 U83 更强之处在于它已经把两枚
giant phase 和 exact CRT 同时放入同一个对象，而不是只审计 residual 坐标。

它**不**给出短区间
\(\sum_{n\asymp P}\Lambda(n)W_\lambda(n)\) 的下界或上界：这里
\(M\asymp cQ^2\) 通常远大于 (P)，完整周期恒等式不能冒充短区间素数估计。
因此真正剩余的 theorem-facing 接口仍是

\[
\sum_{n\asymp P}\Lambda(n)
\sum_{\lambda_1,\lambda_2}
\omega(\lambda_1,\lambda_2)
V_{\lambda_1}(n)\overline{V_{\lambda_2}(n)}
F^{>Y}_{c,A}(n)
\ll NH^{-\theta},
\tag{84.5}
\]

其中必须保留 one-count、Möbius、Poisson、(h)-taper 以及固定目标 (N) 的 signed
cross-column covariance。U84 只排除了把 (84.5) 简化为单列局部范数估计的路线；二元哥德巴赫猜想仍未证明。

