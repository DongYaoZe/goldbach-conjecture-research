# U80 — 删除 residual principal-character 投影

日期：2026-09-07。数学状态：**PROVED FIXED-POWER SUBLAYER / ZERO-MEAN RESIDUAL CORE OPEN**。

U79 已删除 additive compensator 的全部 conductor 层。这里进一步把同一 exact
(c=C_r\) packet 在 residual 单位群上的 principal multiplicative-character
投影单独取出。

## 1. Exact residual character expansion

固定 (c\ge2)、((A,c)=1)，在 ((\mathbb Z/c\mathbb Z)^*) 上定义

\[
 F_{c,A}(n):=e_c(A\bar n)-\frac{\mu(c)}c.
\tag{80.1}
\]

有限 character Fourier 展开为

\[
 F_{c,A}(n)=\sum_{\chi\pmod c}\alpha_{c,A}(\chi)\chi(n),
\qquad (n,c)=1,
\tag{80.2}
\]

其中

\[
 \alpha_{c,A}(\chi)=\frac1{\varphi(c)}
 \sum_{x\in(\mathbb Z/c\mathbb Z)^*}
 F_{c,A}(x)\overline{\chi(x)}.
\tag{80.3}
\]

对 principal character (chi_0)，Ramanujan 恒等式

\[
 \sum_{x\in(\mathbb Z/c\mathbb Z)^*}e_c(A\bar x)=\mu(c)
\tag{80.4}
\]

给出精确系数

\[
\boxed{
 \alpha_{c,A}(\chi_0)
 =\mu(c)\left(\frac1{\varphi(c)}-\frac1c\right).
}
\tag{80.5}
\]

由于 (c) 是至多 14 个素因子的 squarefree residual conductor，

\[
 |\alpha_{c,A}(\chi_0)|
 \le \frac{N^{o(1)}}c.
\tag{80.6}
\]

注意 (80.5)：U79 的 additive compensator 已被扣除，但 residual principal
character 并未自动精确消失；它只剩下 (80.5) 的 (1/c)-级系数。

## 2. Principal projection 的全 conductor 计数

U76 的 exact-layer giant/material 质量为

\[
 M_c(r_1,r_2)
 \ll G^2H^2\frac{c}{L_1}\tau(L_1/c),
\tag{80.7}
\]

其中 (L_1=L_0/(N,L_0))。将 (80.7) 乘以 (80.6)，得到

\[
 |\alpha_{c,A}(\chi_0)|M_c(r_1,r_2)
 \ll \frac{G^2H^2}{L_1}\tau(L_1/c)N^{o(1)}.
\tag{80.8}
\]

对所有 (c\mid L_1)、(c\ge2) 求和，再使用

\[
 \sum_{r_1,r_2\asymp R}\frac1{L_1}\ll N^{o(1)},
\tag{80.9}
\]

并以 hard-prime 长度界 (P N^{o(1)}) 控制 remaining (Pi)-phase，得到

\[
 \boxed{
 |\mathcal C_{\rm res\ principal}|
 \ll PG^2H^2N^{o(1)}.
 }
\tag{80.10}
\]

A016 恢复为

\[
 \boxed{
 |T_{\rm res\ principal}|
 \ll PGN^{o(1)}=\frac NHN^{o(1)}.
 }
\tag{80.11}
\]

giant-divisible relaxation 仍由 U4 支付；该估计对原 unit-giant surviving layer 合法。

## 3. 规范化后的剩余核

定义

\[
 F_{c,A}^{\circ}(n):=
 F_{c,A}(n)-\alpha_{c,A}(\chi_0),
\tag{80.12}
\]

其中右端的常数理解为 (chi_0(n)=1) 的 principal component。则严格有

\[
 \sum_{n\in(\mathbb Z/c\mathbb Z)^*}F_{c,A}^{\circ}(n)=0.
\tag{80.13}
\]

因此在 U72、U79、U80 之后，剩余 exact packet 可要求其 residual local
factor 满足 residual principal-character coefficient 为零，同时保留

\[
 C_r>H^{2-\delta},
 \qquad C_r\nmid t,
 \qquad (t,\pi_1\pi_2)=1.
\tag{80.14}
\]

这一步没有声称 residual character 的非 principal Fourier 系数有额外范数损失；U73 的 Parseval 下界仍适用。它只删除了一个已证明为 (1/c)-级的 principal projection。

## 4. 未闭合接口

剩余最小命题是对 (80.12) 的 zero-mean residual kernel、真实 physical
coefficients 和两枚 nonprincipal giant factors，证明固定 (\theta>0) 的
aggregate signed covariance。不能用 coefficient-uniform character large sieve
替代，因为 U73 已证明 surviving columns 保留满阶能量。

二元哥德巴赫猜想仍未证明。

