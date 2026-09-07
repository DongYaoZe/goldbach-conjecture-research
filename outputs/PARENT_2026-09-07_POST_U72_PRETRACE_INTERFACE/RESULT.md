# U74 — post-U72 pretrace ledger and the exact remaining theorem

日期：2026-09-07。数学状态：**PROVED SCALE INTERFACE / COEFFICIENT-SPECIFIC SAVING OPEN**。

本结果把 U72/U73 与已审计的 G981 hard-Vaughan pretrace 接起来。它不把一个通用 Kloosterman 算子估计误写成闭合定理，而是给出当前最小的 theorem-facing interface。

## 1. Type-II cell 的合法预迹

固定一个 hard-Vaughan Type-II cell

\[
 UV\asymp P,
 \qquad H\lesssim U\le P^{1/2},
 \qquad V\le Q,
 \qquad UV=Hq,
\]

并令 \(\Gamma_q(z)\) 与 \(\widehat B_q(k)\) 为 G981 的 ratio-residue coefficient 和短因子 Fourier vector。对 U72 后保留的列集

\[
 \mathcal T_C=\{t:C_r\nmid t,\ (t,\pi_1\pi_2)=1\},
\]

记相应的完成双线性型为 \(\mathcal K_q^{\mathcal T}\)。删列只会缩小完整向量的 \(\ell^2\) 范数，因此 G981/BP 的 neutral full-vector estimate 给出

\[
 |\mathcal K_q^{\mathcal T}|
 \ll q^{1+o(1)}\|\Gamma_q\|_2\|\widehat B_q\|_2.
\tag{74.1}
\]

G981 的 ratio-energy 与短 Fourier 账本为

\[
 \|\Gamma_q\|_2^2\ll HU,N^{o(1)},
 \qquad
 \|\widehat B_q\|_2^2\ll qV,N^{o(1)}.
\tag{74.2}
\]

预迹归一化是 \((Hq)^{-1}\)。由 \(UV=Hq\)，(74.1)–(74.2) 精确化为

\[
 |T_q^{\mathcal T}|
 \ll \frac{q}{Hq}(HU)^{1/2}(qV)^{1/2}N^{o(1)}
 \ll qN^{o(1)}.
\tag{74.3}
\]

恢复 \(\asymp Q\) 个 physical moduli 后，

\[
 \sum_{q\asymp Q}|T_q^{\mathcal T}|
 \ll Q^2N^{o(1)}=N^{1+o(1)}.
\tag{74.4}
\]

所以 U72 的 residual-divisible 删除不会自动改善 G981 的 neutral outer scale。

## 2. 为什么不能把 (74.1) 改成通用幂次 saving

U73 给出 surviving columns 上的精确行范数。对任意 surviving row，

\[
 \sum_{t\in\mathcal T_C}|K_C(A_*,t)|^2
 \ge \left(\frac12+o(1)\right)C\varphi(C).
\tag{74.5}
\]

因此一个声称对所有完整系数向量成立的

\[
 |\mathcal K_q^{\mathcal T}|
 \ll q^{1-\delta}\|\Gamma\|_2\|\widehat B\|_2
\tag{74.6}
\]

会与 surviving-row 的谱范数下界冲突。删掉 residual-zero columns 后，算子仍是满阶；必须使用真实 \(\Gamma_q\)、\(\widehat B_q\)、Poisson coefficient 和跨 \(q\) 符号，不能使用 coefficient-uniform black box。

## 3. 当前最小的闭合接口

在已支付 U4、U66、U72 及其他 exceptional layers 后，只要能证明某个固定 \(\theta>0\) 的 physical aggregate estimate

\[
 \boxed{
 \left|
 \sum_{q\in\mathcal Q_{\rm phys}}
 \frac{\omega_q}{Hq}
 \mathcal K_q^{\mathcal T}(\Gamma_q,\widehat B_q)
 \right|
 \ll NH^{-\theta}N^{o(1)},
 }
\tag{74.7}
\]

其中 \(\omega_q\) 保留真实 one-count、residual Möbius 与 Poisson signs，便可关闭当前 distinct-giant core。一个更强但非必要的充分条件是仅对这些真实 vectors 成立的 coefficient-specific \(q^{1-\delta}\) 估计；U73 只排除了其 coefficient-uniform 版本。

式 (74.7) 是 fixed-target、varying-conductor、physical signed covariance；普通 BDH、逐 q 大筛、Weil 界和稀疏列范数都不能替代它。二元哥德巴赫猜想仍为开放问题。
