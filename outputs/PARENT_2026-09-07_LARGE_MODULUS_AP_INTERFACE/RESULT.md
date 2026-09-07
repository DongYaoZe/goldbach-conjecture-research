# PARENT_2026-09-07 — 新近 large-modulus AP 结果的接口审计

数学状态：**PROVED（参数不匹配）；OPEN（当前 fixed-target signed covariance）**

## 1. 检查的公开结果

检索到并核对了以下 arXiv 条目摘要：

- *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250；
- *Primes in arithmetic progressions to large moduli II: Well-factorable estimates*, arXiv:2006.07088；
- *Primes in arithmetic progressions to large moduli and shifted primes without large prime factors*, arXiv:2211.09641；
- *Primes in arithmetic progressions to large moduli and refinements of Harman's sieve*, arXiv:2602.20917。

这些结果的相关三线性/四线性模数范围最高到 (x^{17/32+o(1)})，另一些 well-factorable 版本到 (x^{3/5-o(1)})，且都不是当前 physical ((q,h)) signed reciprocal covariance 的直接定理。

## 2. 当前模数与文献范围的指数比较

令 (x=P=N^\beta)。物理 one-count 模数满足
\[
q\asymp Q=N^{1/2}=P^{1/(2\beta)}.
\]
在 (9/16<\beta<7/12) 内，
\[
\frac1{2\beta}\in\left(\frac67,\frac89\right),
\]
即物理模数相对于 (x=P) 的指数约为 (0.857\) 到 (0.889)，远大于 (17/32\approx0.531) 及 (3/5=0.6)。

因此这些 large-modulus AP 结果不能直接覆盖 (q\asymp Q) 的 fixed-target packet；即使有 well-factorable 权，也没有给出保留 (A_{q,h}) 与 reciprocal phase 的联合估计。

## 3. 有效 conductor 更超出范围

U1 exact reduction 给
\[
C_{\rm eff}\ge G^2=N^{3-4\beta}.
\]
相对于 (P)，其指数为
\[
\log_P C_{\rm eff}\ge \frac{3-4\beta}{\beta}
\in\left(\frac87,\frac43\right),
\]
仍远大于现有 large-modulus AP 结果的适用区间。这个比较不依赖把 (C_{\rm eff}) 当作平均模数；它逐 packet 成立。

## 4. 结论

这些新结果不能提供当前所需的
\[
|\mathcal C_{\rm crit}|\ll PN H^{-2\theta}
\]
型 fixed-target signed covariance。不能把它们的平均 AP 结论替换成物理 (q= r\pi) family 的联合符号消去。二元哥德巴赫猜想仍为 OPEN。
