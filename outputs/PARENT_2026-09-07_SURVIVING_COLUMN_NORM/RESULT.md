# U73 — surviving-column Kloosterman norm remains full order

日期：2026-09-07。数学状态：**PROVED STRUCTURAL OBSTRUCTION / SIGNED COVARIANCE STILL OPEN**。

U72 已删除 distinct-giant sector 中的全部 residual-zero frequency
\(C_r\mid t\)，U4 已删除 \(\pi_1\mid t\) 或 \(\pi_2\mid t\)。本结果检查剩余列集上的 Kloosterman 行范数，避免把删频误当作幂次节省。

令

\[
 C=C_r\pi_1\pi_2,
 \qquad \mathcal T_C=
 \{t\bmod C:C_r\nmid t,\ (t,\pi_1\pi_2)=1\},
\]

并定义

\[
 K_m(z,t)=\sum_{x\in(\mathbb Z/m\mathbb Z)^*}
 e_m(z\bar x-tx),
 \qquad (z,m)=1.
\]

## 1. 单模数 Parseval 恒等式

有限 Fourier 正交给出

\[
 \sum_{t\bmod m}|K_m(z,t)|^2=m\varphi(m).
\tag{73.1}
\]

而 \(m\) squarefree 且 \((z,m)=1\) 时

\[
 K_m(z,0)=\mu(m),
 \qquad |K_m(z,0)|^2=1.
\tag{73.2}
\]

因此

\[
 \sum_{t\ne0\bmod m}|K_m(z,t)|^2
 =m\varphi(m)-1.
\tag{73.3}
\]

## 2. Survivng column set 的精确行范数

CRT 将 \(K_C\) 分解为三个局部因子。条件 \(C_r\nmid t\) 恰好是 residual 坐标 \(t_r\ne0\)，而
\((t,\pi_1\pi_2)=1\) 恰好是两个 giant 坐标均非零。故 (73.3) 逐坐标相乘，得到精确恒等式

\[
 \boxed{
 \sum_{t\in\mathcal T_C}|K_C(A_*,t)|^2
 =(C_r\varphi(C_r)-1)
 \prod_{i=1}^2\bigl(\pi_i(\pi_i-1)-1\bigr).
 }
\tag{73.4}
\]

完整行的范数平方为

\[
 C\varphi(C)=C_r\varphi(C_r)
 \prod_{i=1}^2\pi_i(\pi_i-1).
\]

由于 U72 后剩余 packet 必有 \(C_r\ge2\)，由 (73.4)

\[
 \frac{\sum_{t\in\mathcal T_C}|K_C(A_*,t)|^2}{C\varphi(C)}
 =\left(1-\frac1{C_r\varphi(C_r)}\right)
 \prod_{i=1}^2\left(1-\frac1{\pi_i(\pi_i-1)}\right)
 \ge \frac12+o(1).
\tag{73.5}
\]

也就是说，删掉全部 residual-zero 与 giant-divisible columns 后，任意 surviving row 仍保留至少固定比例的完整 Parseval 能量；其 \(L^2\) 行范数仍为 \(\asymp C\)。

## 3. 对证明路线的含义

若把 surviving completed kernel 看成矩阵 \(K_C[A_*,t]\)，则 (73.5) 说明：

1. 仅凭 \(C_r\nmid t\)、\((t,\pi_1\pi_2)=1\) 的删频，不能产生固定幂 saving；
2. residual local factor 非主、giant local factor 非主只是一条结构支撑，不能替代 signed estimate；
3. 剩余目标必须同时使用 \(a_{q,h}\)、\(\widehat\Lambda_C(t)\)、varying \(C\) 和 fixed-target 相位的联合相关。

这与 U67 的 sparse-row obstruction 不同：U67 处理的是任意稀疏 numerator row 集，而 (73.4) 直接针对 U72 后的实际 surviving frequency columns。故剩余核心的困难不是频率删得不够，而是必须证明跨 conductor 的 signed covariance。

二元哥德巴赫猜想仍为开放问题。
