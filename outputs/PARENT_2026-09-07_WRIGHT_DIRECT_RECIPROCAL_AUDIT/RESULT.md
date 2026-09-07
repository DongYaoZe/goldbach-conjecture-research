# U54 — Wright 2026 直接 reciprocal 三线代入审计

日期：2026-09-07。状态：**literature interface audited; conditional rank-one estimate only; U1 remains open**。

## 1. 审计对象与固定-\( N \)代入

审计源文件 `literature/2604_25177v2/b-c_with_fixed_R_4.tex` 中标签 `BCimprovement` 的定理（该文件第 119--124 行）。其形式为
\[
\mathcal B(M,N_1,A;R)
 \ll M^{\varepsilon}\|\alpha\|_2\|\beta\|_2\|\nu\|_2
 (AMN_1)^{1/2}R^{1/4}
 \left(1+\frac{|\vartheta|A}{MN_1}\right)^{1/4}
 \mathfrak S,
\]
其中
\[
\mathfrak S= N_1^{-1/8}
 +\frac{R^{1/8}N_1^{1/8}}{M^{1/4}}
 +\frac{M^{1/10}}{R^{3/20}A^{1/20}N_1^{3/20}}
 +\frac{N_1^{3/20}}{A^{3/20}M^{1/5}}
 +\frac{N_1^{3/8}}{M^{1/2}}.
\]
这里的 (N_1) 是 Wright 定理的长度变量，为避免与固定目标混淆，以下固定目标仍记作 (N)。

对 U1 互反后的理想三线型，形式代入为
\[
 M=Q=N^{1/2},\qquad N_1=P=N^\beta,
 \qquad A=H=P/Q=N^{\beta-1/2},
 \qquad R=1,
 \qquad \vartheta=-N.
\]
适用性中 (M\ll N_1^2) 显然成立，且 (R=1)。此外
\[
 \frac{|\vartheta|A}{MN_1}
 =\frac{NH}{QP}=1,
 \qquad AMN_1=HQP=P^2,
\]
所以外部尺度（不计系数的 \(\ell^2\) 范数）为 (P)，而五个 bracket 指数分别是
\[
 -\frac\beta8,\qquad
 \frac{\beta-1}{8},\qquad
 \frac3{40}-\frac\beta5,\qquad
 -\frac1{40},\qquad
 \frac{3\beta}{8}-\frac14.
\tag{U54.1}
\]
在 (9/16<\beta<7/12) 上，最大者恒为 (-1/40)。检查器 `check_ledger.py` 对端点和交叉点作了精确有理数核验。

若暂时假设物理系数可分离为 (a_{q,h}=u_qv_h)，并把 \(\Lambda(n)\) 作为长度 (P) 的第二序列，则
\[
 \|u\|_2\asymp Q^{1/2},\quad
 \|v\|_2\asymp H^{1/2},\quad
 \|\Lambda\|_2\ll P^{1/2}N^{o(1)},
\]
而 (QHP=P^2)。因而 Wright 定理至多给出
\[
 |\mathcal B|\ll P^2N^{-1/40+o(1)}.
\]
原 U1 量含有外层 (H^{-1})，故对应
\[
 |T|\ll \frac{P^2}{H}N^{-1/40+o(1)}
 =QP,N^{-1/40+o(1)}
 =N^{\beta+1/2-1/40+o(1)}.
\tag{U54.2}
\]
这在整个目标带仍大于 (N)：最小端点指数为
\(\(9/16+1/2-1/40=83/80>1\)。因此即使理想的 rank-one 接口完全合法，也没有闭合 U1。

## 2. 实际 joint atom 不能直接套用三条单变量系数

U1 的声明输入只有
\[
 |a_{q,h}|\le A_Nw(|h|/H),\qquad A_N=N^{o(1)},
\]
没有 (a_{q,h}=u_qv_h) 或有限个可控 rank-one 分解。Wright 定理的三个范数分别属于独立的 \( m,n,a\) 序列，因此不能把 joint matrix (a_{q,h}) 隐藏进一个单变量序列而不付代价。

把 active \((q,h)\) 矩阵作奇异值分解
\[
 a_{q,h}=\sum_j\sigma_j u_j(q)v_j(h),
\]
其秩至多为 (H)（本 strip 中 (H<Q)），且包络只给出
\[
 \|a\|_{\mathrm F}\ll A_N(QH)^{1/2}=A_NP^{1/2},
 \qquad
 \sum_j|\sigma_j|
 \le \sqrt H\,\|a\|_{\mathrm F}
 \ll A_NH\,Q^{1/2}.
\]
逐个使用 Wright 三线型后，最坏情形相对 rank-one 账本必付 (H^{1/2}) 的 nuclear-norm 损失。于是仅凭当前 atom 包络得到的上界至少退化为
\[
 |T|\ll A_N,QP,H^{1/2}N^{-1/40+o(1)},
\]
其 (N)-指数为
\[
 \frac32\beta+\frac14-\frac1{40}>1
 \qquad(\beta>9/16).
\tag{U54.3}
\]
这不是说所有真实 atom 都达到该最坏秩，而是说明 `BCimprovement` 本身没有提供所需的 joint-coefficient operator-norm 控制。

互反恒等式还带有光滑因子
\[
 e_q(Nh\bar n)=e_n(-Nh\bar q)e\!\left(\frac{Nh}{nq}\right).
\]
在 (h\asymp H,n\asymp P,q\asymp Q) 时最后一项的相位大小为 (O(1))。对 rank-one 试算，可用有界阶 Taylor/Fourier 展开把它拆成 (N^{o(1)}) 个可分离项；这至多改变对数因子，不能修复 (U54.2)。对 joint matrix 则还需要同时证明该拆分与 singular decomposition 的核范数相容，现有定理没有这项结论。

## 3. 结论与可用接口

这篇 Wright 结果确实给出了一个明确的直接 reciprocal 三线型基准：理想可分离情形有固定 (1/40) 的幂次节省，但外层恢复后仍是 (N^{83/80+o(1)}) 的超临界量；实际 joint atom 还会产生至少 (H^{1/2}) 的最坏核范数损失。故它不能证明 U1 所需的
\[
 |\mathcal C_{\rm crit}|\ll PN H^{-2\theta+o(1)}
\]
也不能替代 varying-conductor、fixed-target、带 physical signs 的 cross-modulus covariance theorem。

最小的后续目标已被压缩为一种新型接口：对矩阵系数 (a_{q,h}) 直接控制 Wright 型 reciprocal kernel 的 operator norm，或保留 hard-prime (n)-方向共同相干性并同时利用 (q=r\pi) 的 arithmetic signs。逐 rank-one 三角求和和逐个冻结 (n) 都已由 (U54.2)--(U54.3) 排除。

二元哥德巴赫猜想仍为 **OPEN**。
