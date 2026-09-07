# U55 — Wright 三线定理的原相位方向审计

日期：2026-09-07。状态：**literature interface audited; direct orientation is supercritical**。

U54 审计了互反后 (M=Q,N_1=P) 的方向。这里检查不做互反、直接使用原相位
\[
e_q(Nh\bar n)
\]
的可能性。若暂时把 physical coefficient 写成 rank-one (a_{q,h}=u_qv_h)，可将 Wright `BCimprovement` 的变量对应为
\[
M=P=N^\beta\quad(m=n\text{，硬素数}),
\qquad N_1=Q=N^{1/2}\quad(n=q),
\qquad A=H=N^{\beta-1/2},
\qquad R=1,
\qquad \vartheta=N.
\]
这里 (M\ll N_1^2) 成立。仍有
\[
AMN_1=HPQ=P^2,
\qquad \frac{|\vartheta|A}{MN_1}=1.
\]
Wright 五个 bracket 指数变为
\[
-\frac1{16},\qquad
\frac1{16}-\frac\beta4,\qquad
\frac\beta{20},\qquad
\frac3{20}-\frac{7\beta}{20},\qquad
\frac3{16}-\frac\beta2.
\tag{U55.1}
\]
在 (9/16<\beta<7/12) 上最大项恒为 (\beta/20>0)。因而理想 rank-one 代入也只给
\[
|\mathcal B|\ll P^2N^{\beta/20+o(1)},
\qquad
|T|\ll H^{-1}P^2N^{\beta/20+o(1)}
 =N^{1/2+21\beta/20+o(1)}.
\tag{U55.2}
\]
在下端 (eta=9/16) 已是 (N^{349/320+o(1)})，明显超临界。实际 joint atom 还需要处理 q,h 的矩阵系数，不能改善这个 rank-one 账本。

所以 Wright 结果的两个自然方向都已审计：互反方向有固定 (1/40) 的节省但不足以过线（U54）；原相位方向出现正幂 bracket（本 U55）。这排除了只靠变量重命名获得 U1 幂次节省的可能性。二元哥德巴赫猜想仍为 **OPEN**。
