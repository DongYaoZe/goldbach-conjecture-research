# U46 — determinant 厚管计数的范围修正

日期：2026-09-07。状态：**已反例修正；U39/U40/U41 的全高度删除不能维持原结论**。

## 1. 发现的错误

U39、U40、U41 使用了对每个 primitive slope
\[
 r_1=ga,quad r_2=gb,quad m=\max(a,b)>H
\]
及每个固定 (D=b h_1-a h_2) 的估计
\[
 \sum_{b h_1-a h_2=D}w(|h_1|/H)w(|h_2|/H)\ll H/m.
\tag{1}
\]
这个估计在 (m>H) 时错误。系数步长大于 (H) 只说明短区间内至多一个点；它不说明这个点不存在或权重为 (O(H/m))。

取任意相邻 primitive 正整数 (a=m, b=m-1)，令 (h_1=h_2=1)，则
\[
 D=b-a=-1,qquad
 w(1/H)^2\asymp1,
\]
而 (H/m<1) 可任意小。这个现象也出现在项目的 residual Omega=7 约束中：(a=29889=3^6\cdot41)、(b=29888=2^6\cdot467) 都满足 \(Omega=7\)，且仍有 (D=-1)。因此 (1) 不成立。这个反例只针对几何计数；若进一步要求 (a,b) 属于特定 Omega 层，仍需额外证明该层排除了所有此类近邻，不能把排除当作已知。

正确的统一点数上界只能先写成
\[
 \sum_{b h_1-a h_2=D}w_1w_2
 \ll 1+H/m
\tag{2}
\]
（固定 (D) 时解的步长至少为 (m)，原点附近可留下一个点）。所以把 (2) 代入 U39/U40 的逐 (D) 聚合，不再得到 (R H X)；原来的 (N H^{-(1-\alpha)/2}) 删除结论不能沿用。

## 2. 影响范围

- U38 的 exact aligned slopes (h_1=a t,h_2=\pm b t) 没有这个错误：当 (m>H) 时 (t\ne0) 直接为空。
- U39 的 polylog 厚 determinant tube、U40 的 (H^\alpha) determinant tube 以及 U41 的 (H/(\log N)^C) determinant tube 都使用了错误的 (H/m) 统一界，必须降级为待修复。
- U43 actual-phase 自适应管使用的是 (gcd(b\pi_2,a\pi_1)=1) 与固定 (E) 的唯一性；它不调用 (1)，因此本修正不影响 U43。

## 3. 可保留的低高度版本

若另外限制 (m\le H/(log N)^B)，则固定 (D) 的短区间计数确实为 (O(H/m))，因此原来的聚合方法在该低高度子区间仍可给出相应的 tube 删除。对 (m>H/(log N)^B) 必须重新处理小 (h) 的孤立点；不能用 taper 的尾部一语带过。

本修正不产生 Goldbach 证明。U1 的主 signed covariance 仍 OPEN；当前可靠的几何删除包括 U38 exact aligned family 与 U43 actual-phase adaptive tube，U39/U40/U41 的全高度 determinant 删除撤回。
