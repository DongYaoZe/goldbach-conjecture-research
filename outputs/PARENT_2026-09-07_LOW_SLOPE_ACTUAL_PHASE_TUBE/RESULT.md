# PARENT_2026-09-07 — low residual slope 下的 actual-phase tube

数学状态：**PROVED（低 residual slope 的宽 actual-numerator 管删除）；OPEN（一般 residual slope）**

## 1. 状态与 actual numerator

写
\[
r_1=ga,\qquad r_2=gb,\qquad (a,b)=1,
\qquad m=\max(a,b).
\]
限制到低 residual slope
\[
m\le K,qquad K=(\log N)^B.
\]
对 distinct giant primes \(pi_1\ne\pi_2)，二次核的真实 numerator（去掉固定 (N)）为
\[
E:=b\pi_2h_1-a\pi_1h_2.
\]
固定 (C>0)，置
\[
X=\frac{H^2}{K(\log N)^C}.
\]
考虑 (|E|le X) 的 actual-phase tube。

## 2. 固定 (E) 的点数

因为 (pi_i>Rge a,b) 且 (pi_1\nepi_2)，有
\[
\gcd(b\pi_2,a\pi_1)=1.
\]
又 (G/H=N^{3/2-3\beta+o(1)}) 是固定正幂，所以
\[
a\pi_1>H(\log N)^{B_0}
\]
对任意固定 material 尾指数 (B_0) 成立。固定一个整数 (E) 后，
\[
b\pi_2h_1\equiv E\pmod {a\pi_1}
\]
在 material (h_1) 区间内至多有一个解；随后 (h_2) 由线性方程唯一确定。因此
\[
\#\{(h_1,h_2): |h_i|\le H(\log N)^{B_0},\ E=b\pi_2h_1-a\pi_1h_2\}
\le1.
\tag{1}
\]
带上 taper 权只会减小该上界，所以 (|E|le X) 的 (h)-pair 质量为 (O(X))。注意 (E=0) 也没有非零 material 解：它会要求 (h_1) 为 (pi_1) 的倍数、(h_2) 为 (pi_2) 的倍数，而 (|h_i|<pi_i) 在 material 范围内成立。

## 3. residual slope 聚合

高度 (m) 的 primitive ordered pairs ((a,b)) 数量为 (O(m))，满足 (ga,gb\asymp R) 的 (g) 数量为 (O(R/m))。因此 (m\le K) 的 residual pair 数量为
\[
\sum_{m\le K}O(m)O(R/m)\ll RK.
\tag{2}
\]
每个 residual pair 伴随至多 (G^2) 个 ordered giant-prime pairs。对 (n)-sum 使用平凡界 (PN^{o(1)})，由 (1)-(2)
\[
\boxed{
|\mathcal C_{\rm actual\ tube}|
\ll P\,R K G^2 X\,N^{o(1)}
=\frac{PN}{H^2}KX\,N^{o(1)}.
}
\tag{3}
\]

## 4. 外层恢复

U1 exact recovery gives
\[
\begin{aligned}
|T_{\rm actual\ tube}|
&\ll\left(\frac P{H^2}|\mathcal C_{\rm actual\ tube}|\right)^{1/2}N^{o(1)}\\
&\ll \frac N H\sqrt{KX}\,N^{o(1)}\\
&=N(\log N)^{-C/2+o(1)}.
\end{aligned}
\tag{4}
\]
最后一步使用 (X=H^2/[K(\log N)^C])。所以在低 residual slope 层，即使 actual numerator 的允许宽度接近 (H^2/K)，仍可得到任意预定的固定对数删除。

## 5. 与 previous tubes 的关系

该管按 actual numerator (E) 定义，不等同于 residual determinant (D=b h_1-a h_2) 的 near-aligned tube。它覆盖的是低 residual slope 下的另一类近相位状态；两者可取并集并不需要相减。(E=0) 已由 giant-prime 大于 material (h) 排除，因此没有重复引入 zero-phase 项。

剩余未解范围包括 residual slope (m>K) 的 actual-phase tube、一般 (|E|>X) 区域，以及完整 cross-residual signed covariance。二元哥德巴赫猜想仍为 OPEN。
