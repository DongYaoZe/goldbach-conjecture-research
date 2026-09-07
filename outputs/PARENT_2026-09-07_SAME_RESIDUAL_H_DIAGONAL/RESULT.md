# PARENT_2026-09-07 — same-residual/same-h 子族的直接删除

数学状态：**PROVED（该子族固定幂删除）；OPEN（不同 residual 或不同 h 的主 covariance）**

## 1. 子族定义

从 U1 中心化后的 distinct-giant 二次型
\[
\mathcal C_{\ne}=
\sum_{\substack{r_i\asymp R,\ \pi_i\asymp G,\pi_1\ne\pi_2\\h_i\ne0}}
 a_{r_1\pi_1,h_1}\overline{a_{r_2\pi_2,h_2}}
 \sum_{n\asymp P}\Lambda(n)e_{[q_1,q_2]}(A\bar n)
\]
中抽出
\[
\mathcal D_{\pm}:=\{r_1=r_2=r,\ h_2=\sigma h_1,\ \sigma\in\{+1,-1\},\ \pi_1\ne\pi_2\}.
\]
这里 \(q_i=r\pi_i\)，但 giant primes 仍不同，所以该项属于 distinct-giant covariance，而不是已经支付的 shared-giant 项。

## 2. 绝对质量

沿用 U1 的真实 atom 包络
\[
|a_{q,h}|\le M_N w(|h|/H),
\qquad w(t)=(1+t)^{-s},\ s>2,
\qquad M_N=N^{o(1)}.
\]
对每个固定 \(r,\pi_1,\pi_2\) 及每个 \(\sigma\in\{+1,-1\}\)，有
\[
\sum_{h\ne0}|a_{r\pi_1,h}a_{r\pi_2,\sigma h}|
\ll M_N^2\sum_{h\ne0}w(|h|/H)^2
\ll HN^{o(1)}.
\tag{1}
\]
而一次 von Mangoldt 质量给
\[
\left|\sum_{n\asymp P}\Lambda(n)e_{[q_1,q_2]}(A\bar n)\right|
\le \sum_{n\asymp P}\Lambda(n)\ll PN^{o(1)}.
\tag{2}
\]
物理 residual 数量为 \(O(R)\)，每个 residual 的 giant-prime 数量为 \(O(G)\)，故 ordered distinct prime pairs 数量为 \(O(G^2)\)。由 (1)-(2)
\[
\boxed{
|\mathcal D_{\pm}|
\ll PRG^2H\,N^{o(1)}.
}
\tag{3}
\]
使用 \(RG=Q\)、\(R=H^2\)、\(Q^2=N\)，化简为
\[
\boxed{
|\mathcal D_{\pm}|
\ll \frac{PN}{H}N^{o(1)}.
}
\tag{4}
\]
没有使用任何对 \(N\) 的平均，也没有把物理系数替换成可分离模型。

## 3. 代回 U1 外层 Cauchy

U1 的精确中心化恢复式为
\[
|T|\ll N^{o(1)}\left[\text{已支付项}
+\left(\frac P{H^2}|\mathcal C_{\ne}|\right)^{1/2}\right].
\tag{5}
\]
将 (4) 代入该式的 \(\mathcal D_{\pm}\) 分量：
\[
\left(\frac P{H^2}|\mathcal D_{\pm}|\right)^{1/2}
\ll
\left(\frac P{H^2}\frac{PN}{H}\right)^{1/2}
=\frac{P\sqrt N}{H^{3/2}}.
\]
因为 \(P=QH=\sqrt N\,H\)，故
\[
\boxed{
T_{\rm same}\ll NH^{-1/2}N^{o(1)}.
}
\tag{6}
\]
这在整个严格条带中都是固定幂小于 \(N\)，并且比任意要求的 \(NH^{-\theta}\)（取 \(0<\theta<1/2\)）更强。

## 4. 有效 conductor 与不重复计数

该子族的相位参数为
\[
\Delta=h(\pi_2-\sigma\pi_1),
\qquad
A=N h(\pi_2-\sigma\pi_1),
\]
且
\[
C_{\rm eff}=\pi_1\pi_2\frac r{(A,r)}
\ge \pi_1\pi_2.
\]
因此它确实位于 U1 的 distinct-giant、非零相位主 packet。不能把它误称为 shared-giant diagonal；本结果是额外利用 \(r_1=r_2,h_2=\pm h_1\) 后得到的独立删除。

它也不依赖 \(A\ne0\)：因为 \(\pi_1\ne\pi_2\)，且 \(\sigma=\pm1\)、\(h\ne0\)，有 \(A\ne0\)。

## 5. 剩余范围

本结果只删除精确的 \(r_1=r_2,h_2=\pm h_1\) 两条子族。若 \(r_1=r_2\) 但 \(h_2\ne\pm h_1\)，或 \(r_1\ne r_2\)，则仍有两个独立 material (h) 变量，绝对质量回到中性尺度；这些 cross-residual/cross-h covariance 仍未解决。二元哥德巴赫猜想仍为 OPEN。
