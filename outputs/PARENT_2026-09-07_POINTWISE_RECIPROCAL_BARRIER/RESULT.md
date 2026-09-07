# U52 — 互反变换后固定 prime 的 \(H^{-1/2}\) 屏障

日期：2026-09-07。状态：**proved obstruction for arbitrary separable coefficients**；不否定实际 atom signs 的跨 \(n\) 相干性。

## 1. 互反后的局部形式

取一个 hard prime \(n\asymp P\)，物理 residual/giant 模数 \(q\asymp Q\)，并假设 \((n,q)=1\)。有限 reciprocity 给
\[
 e_q(Nh\bar n)
 =e_n(-Nh\bar q)\,e\!\left(\frac{Nh}{nq}\right).
\]
在 \(h\asymp H=P/Q\) 上，Archimedean 因子是一个固定阶有界光滑权。若暂时把 physical coefficient 写成可分离形式
\[
 a_{q,h}=u_qv_h,
\]
则局部和的自然规模是
\[
 B_n=\frac1H\sum_{q\asymp Q}\sum_{h\asymp H}
 u_qv_h\,e_n(-Nh\bar q)e\!\left(\frac{Nh}{nq}\right).
\tag{1}
\]

Kerr–Shparlinski–Wu–Xi 的 incomplete Kloosterman theorem（源文件标签 thm:TypeII-incomplete-q，实际编号为 Theorem 2.4）取模数 \(n\)、第一长度 \(M=H\)、第二窗口 \(K\asymp Q\)、\(r=n\)。其第三个 \(\Delta_2\) 选择满足
\[
\Delta_2\ll H^{-1/2}
\]
整个目标带内成立：\(Q^{-1}n^{3/4}<1\)、\(Q^{-1/2}<H^{-1/2}\)，且其余项更小。于是
\[
 |B_n|\ll QH^{-1/2}N^{o(1)}.
\tag{2}
\]
对 \(n\) 再作长度 \(P\) 的平凡求和，只得到
\[
 \sum_{n\sim P}\Lambda(n)|B_n|
 \ll QP H^{-1/2}N^{o(1)}
 =N H^{1/2+o(1)},
\]
即 U19/U8 的 neutral scale，而非 \(NH^{-\theta}\)。

光滑 reciprocity 因子不会改变这个幂次：展开
\[
 e\!\left(\frac{Nh}{nq}\right)
\]
为固定阶的 \(h/H\) 与 \(Q/q\) 乘积级数，各项的绝对系数和为 \(N^{o(1)}\)。

## 2. 这是任意系数定理的真实下界

固定一个 \(n\) 和一个允许的 physical \(q\)-集合 \(\mathcal Q\)。对每个 \(h\in\mathcal H\) 取独立 Rademacher 符号 \(\varepsilon_h\)，令
\[
 z_{q,h}=e_n(-Nh\bar q)e\!\left(\frac{Nh}{nq}\right),
 \qquad
 S_q=\sum_{h\in\mathcal H}\varepsilon_hz_{q,h}.
\]
有
\[
 \mathbb E|S_q|^2=H,
 \qquad
 \mathbb E|S_q|^4\le 3H^2.
\]
由 Hölder 或 Paley–Zygmund，
\[
 \mathbb E|S_q|\ge \frac{\sqrt H}{\sqrt3}.
\]
因此存在一个确定的符号选择 \(\varepsilon_h\)，使
\[
 \sum_{q\in\mathcal Q}|S_q|
 \ge \frac{|\mathcal Q|\sqrt H}{\sqrt3}.
\]
取
\[
 u_q=
 \begin{cases}
 \overline{S_q}/|S_q|,&S_q\ne0,\\
 0,&S_q=0,
 \end{cases}
 \qquad v_h=\varepsilon_h,
\]
则
\[
 \left|\frac1H\sum_{q,h}u_qv_hz_{q,h}\right|
 =\frac1H\sum_q|S_q|
 \ge \frac{|\mathcal Q|}{\sqrt{3H}}.
\tag{3}
\]
在 \(h\in[H,2H]\) 上把所有系数乘一个固定常数即可满足任意固定 taper envelope \(A_Nw(|h|/H)\)。所以 \(QH^{-1/2}\) 不是单纯证明技术造成的损失，而是对“对所有 joint/separable coefficients 都成立”的 pointwise-in-\(n\) 定理的下界。

## 3. 对 U1 的确切含义

(3) 只构造了针对一个固定 \(n\) 的系数，不能反驳真实 atom 在所有 \(n\) 上的共同系数可能产生 cancellation；它也没有使用 \(q=r\pi\) 的完整 arithmetic signs。它证明的是：

1. 先冻结 \(n\)，再对 \((q,h)\) 应用任何 uniform bilinear theorem，最多只能达到 \(QH^{-1/2}\)；
2. 要得到 \(NH^{-\theta}\)，必须保留至少一个 \(n\)-方向的 coherent average，或使用 \(q\)-dependent Fourier data 与 physical signs 的联合 theorem；
3. 因此 U52 与 U51 的 full-mass 结论相容：几何删除已经不能替代 \(n\)-相干 signed covariance。

二元哥德巴赫猜想仍为 OPEN。
