# U50 — KMS 与 Fouvry–Radziwill 接口审计

日期：2026-09-07。状态：**文献接口不闭合**。

## 1. Kowalski–Michel–Sawin, arXiv:1802.09849v5

Theorem 1.17 对素数模 \(q\) 的广义 Kloosterman 双线性和要求
\[
 M,N\ge q^\delta,\qquad MN\ge q^{3/4+\delta},
\]
并给出 \(\ell_2\)-双线性幂次节省。其相位是
\[
\mathrm{Kl}_k(a mn;q),
\]
模数必须是单一素数。

U1 完成 reciprocal 相位后得到的是
\[
 \frac1C\sum_t \widehat{\Lambda}(t)\,
 K_C(A,t),
 \qquad C=C_{\rm eff}>P,
\]
其中 \(C\) 是 varying composite conductor，且 \(\widehat{\Lambda}(t)\) 不是区间指标权重。将 \(K_C(A,t)\) 识别为 \(\mathrm{Kl}_2(At;C)\) 需要先解决 composite CRT 因子和 varying \(C\)；论文定理没有这一版本。若只取某个 giant prime 局部因子，则 Fourier \(t\)-长度约为 \(p/P<1\)，达不到 \(N\ge p^\delta\)；若保留完整 \(C\)，又失去素模假设。故不能合法接入 U1。

## 2. Fouvry–Radziwill, arXiv:1811.08672v1

Theorem Generalresult 对乘法同余 discrepancy
\[
\sum_{q\sim Q}\left|
\sum_{mn\equiv a\pmod q}\alpha_m\beta_n
-\frac1{\varphi(q)}
\sum_{(mn,q)=1}\alpha_m\beta_n
\right|
\]
给出大模数分布，但要求 \(M>Q(MN)^\varepsilon\)、\(M>N>D^{10}\)，并且是对完整 dyadic 模数族 \(q\sim Q\) 的绝对值平均。

当前 U1 的 packet 是 additive reciprocal phase \(e_C(A\bar n)\)，模数为稀疏的 \(C_{\rm eff}\)，而不是乘法同余 discrepancy。把 reciprocal phase 改写成乘法同余需要对 additive frequency 再作 Fourier 展开；这重新引入 \(C\)-dependent 权重与 packet signs，定理没有联合控制。其 theorem 也不能把 \(C_{\rm eff}>P\) 的 sparse physical family 直接替换成完整 \(q\sim Q\) 平均。

## 3. 结论

这两篇论文分别受制于：

- 1802.09849：素模及 unweighted generalized-Kloosterman product，相对 U1 缺少 composite/varying-conductor 与 \(\widehat{\Lambda}\) 权重接口；
- 1811.08672：乘法同余的完整模数平均，相对 U1 缺少 additive reciprocal packet 与 sparse physical signs。

它们没有削弱 U1 所需的 fixed-target signed covariance 命题。二元哥德巴赫仍为 OPEN。
