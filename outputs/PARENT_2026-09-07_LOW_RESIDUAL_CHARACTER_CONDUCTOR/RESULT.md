# U81 — 删除低 residual-character conductor

日期：2026-09-07。数学状态：**PROVED FIXED-POWER SUBLAYER / HIGH-CHARACTER-CONDUCTOR CORE OPEN**。

U80 删除了 residual principal character。这里继续按 primitive conductor
分层，删除所有 residual characters whose conductor is at most
(Y=H^\eta)，其中固定 (0<\eta<1)。

## 1. Gauss 系数按 primitive conductor 的精确大小

令 (c) squarefree、((A,c)=1)，并沿用 U80 的系数

\[
 \alpha_{c,A}(\chi)=\frac1{\varphi(c)}
 \sum_{x\in(\mathbb Z/c\mathbb Z)^*}
 \left(e_c(A\bar x)-\frac{\mu(c)}c\right)\overline{\chi(x)}.
\tag{81.1}
\]

若 (chi\ne\chi_0) 的 primitive conductor 为 (fmid c)，写
(c=fk)。由于 (c) squarefree，((f,k)=1)，CRT 将 Gauss 和分解为

\[
 \sum_{x\in(\mathbb Z/c\mathbb Z)^*}e_c(Ax)\chi(x)
 =\mu(k)\,\chi^*(A\bar k)\,\tau_f(\chi^*),
\tag{81.2}
\]

其中 (chi^*) 是 primitive character modulo (f)。故

\[
 |\alpha_{c,A}(\chi)|
 \le \frac{|\tau_f(\chi^*)|}{\varphi(c)}
 =\frac{\sqrt f}{\varphi(c)}.
\tag{81.3}
\]

每个 (fmid c) 至多有 (arphi(f)) 个 primitive characters。由于 residual
(c) 至多含 14 个素因子，(arphi(c)^{-1}\ll N^{o(1)}/c)。于是对任意
(Y\ge2)，

\[
\boxed{
 \sum_{\substack{\chi\pmod c\\ \operatorname{cond}(\chi)\le Y}}
 |\alpha_{c,A}(\chi)|
 \ll \frac{Y^{3/2}N^{o(1)}}c.
}
\tag{81.4}
\]

principal character 已包含在 U80；其系数 (O(N^{o(1)}/c)) 也满足 (81.4)。

## 2. 全 conductor 的质量计数

U76 的 exact-layer mass 仍为

\[
 M_c(r_1,r_2)
 \ll G^2H^2\frac{c}{L_1}\tau(L_1/c),
\tag{81.5}
\]

其中 (L_1=L_0/(N,L_0))。将 (81.5) 与 (81.4) 相乘，固定 residual pair
的低-conductor character mass 为

\[
 \ll G^2H^2\frac{Y^{3/2}}{L_1}
 \tau(L_1/c)N^{o(1)}.
\tag{81.6}
\]

对 (c\mid L_1) 及 residual pairs 求和，使用

\[
 \sum_{r_1,r_2\asymp R}\frac1{L_1}\ll N^{o(1)},
\tag{81.7}
\]

再以 hard-prime 长度 (P N^{o(1)}) 估计，得到

\[
 \boxed{
 |\mathcal C_{\operatorname{cond}(\chi)\le Y}|
 \ll P G^2H^2Y^{3/2}N^{o(1)}.
 }
\tag{81.8}
\]

A016 恢复为

\[
 |T_{\operatorname{cond}(\chi)\le Y}|
 \ll PGY^{3/4}N^{o(1)}
 =\frac NHY^{3/4}N^{o(1)}.
\tag{81.9}
\]

## 3. 选择 polynomial threshold

取 (Y=H^\eta)、固定 (0<\eta<1)，则

\[
 \boxed{
 |T_{\operatorname{cond}(\chi)\le H^\eta}|
 \ll NH^{-1+3\eta/4+o(1)}.
 }
\tag{81.10}
\]

例如取 (eta=1/2)，得到 (NH^{-5/8+o(1)}) 的固定幂删除。

因此在 U72、U79、U80、U81 之后，剩余 residual character 支持可严格限制为

\[
 \operatorname{cond}(\chi)>H^\eta,
 \qquad
 C_r>H^{2-\delta},
 \qquad
 (t,\pi_1\pi_2)=1.
\tag{81.11}
\]

## 4. 边界与未闭合处

估计 (81.8) 只利用低-conductor Gauss 系数的 (L^1) 包络；它没有声称
高 conductor characters 的总范数下降。U73 的 Parseval 下界仍表明剩余
nonprincipal columns 保留满阶能量。因此下一步必须利用真实 physical
coefficients 与高-conductor character 的跨 (c,pi_1,pi_2) signed covariance。

二元哥德巴赫猜想仍未证明。

