# U56 — Wright 2608.27732 subdyadic 定理的稀疏同余类审计

日期：2026-09-07。状态：**literature interface audited; best residue-class partition remains slightly supercritical**。

## 1. 新文献定理与物理分组

审计源文件 `literature/2608_27732v1/b-c_subdyadic_6_8-19.tex` 中的 `BCsubdy` 定理（源文件第 74--88 行）。它要求 
\(\mathcal M\subset[M,2M]\)、
\(\mathcal N\subset[N_1,2N_1]\) 各自是区间或同余类中的连续元素，并且对某个 \(\eta>0\)
\[
|\mathcal M|\ll M X^{-\eta},\qquad
|\mathcal N|\ll N_1 X^{-\eta}.
\]
其三线型上界的 bracket 为
\[
\begin{aligned}
F={}&A^{1/2}\bigl(M^{1/2}N_1^{3/8}+M^{3/8}N_1^{1/2}\bigr)\\
&+A^{7/20}X^{-2\eta/5}
 \bigl(M^{3/5}N_1^{7/20}+M^{7/20}N_1^{3/5}\bigr).
\end{aligned}
\tag{U56.1}
\]

固定 (r\asymp R=H^2=N^{2\beta-1})。把 physical 模数写成
\[
q=rm,qquad m\asymp G,
\]
并令 \(\mathcal M_r\u005c) 为区间 \([Q,2Q]\) 中所有 (r) 的倍数；巨素数条件放入系数 \(\alpha_{rm}=1_{m\ {\mathrm{prime}}}\)。再将硬素数变量分成
\[
\mathcal N_c=\{n\in[P,2P]:n\equiv c\pmod r\},
\qquad (c,r)=1.
\]
这样 \(\mathcal M_r\) 和 \(\mathcal N_c\) 都是合法的连续同余类，且两者密度均约为 (1/r)。若用同一 \(\eta\) 记录这两个稀疏度，则
\[
X^{-\eta}=r^{-1},qquad X^{-2\eta/5}=r^{-2/5}.
\tag{U56.2}
\]
这里不依赖把文献中的全局 (X) 误认成固定目标 (N)，因为只使用组合量 (X^\eta=r)。

## 2. 最有利的 rank-one 幂次账本

先给 Wright 定理最有利的可分离系数输入，暂不计 joint \((q,h)\) 矩阵损失。取
\[
M=Q=N^{1/2},\qquad N_1=P=N^\beta,qquad A=H=N^{\beta-1/2}.
\]
无论把 reciprocal 相位取作 U54 的方向，还是把原相位取作 U55 的方向，\(\sqrt M,\sqrt {N_1}\) 交换只会交换两组同型项。代入 (U56.1) 并使用 (U56.2)，四项的 (N)-指数可化为
\[
\frac{7\beta}{8},qquad
\beta-\frac1{16},qquad
\frac\beta2+\frac9{40},qquad
\frac\beta4+\frac7{20}.
\tag{U56.3}
\]
前两项来自 (A^{1/2}) 行，后两项来自 subdyadic 行。逐项比较得
\[
 f(\beta)=\max F=\begin{cases}
 \dfrac\beta2+\dfrac9{40},&9/16<\beta\le23/40,\\[4pt]
 \beta-\dfrac1{16},&23/40\le\beta<7/12.
 \end{cases}
\tag{U56.4}
\]

每个 residue class (c) 的系数范数满足
\[
\|\alpha\|_2\|\beta\|_2\|\nu\|_2
 \ll \frac{(QPH)^{1/2}}r N^{o(1)}
 =\frac P r N^{o(1)}.
\]
把约 (r) 个 (c)-类恢复，即使使用 Cauchy–Schwarz 组织各类，当前定理仍只能回到 (r) 倍的总范数尺度；没有一个跨 (c) 的正交结论可额外删除该因子。因此
\[
|\mathcal B_{\rm all}|
 \ll P,N^{f(\beta)+o(1)},
\qquad
|T|=H^{-1}|\mathcal B_{\rm all}|
 \ll N^{1/2+f(\beta)+o(1)}.
\tag{U56.5}
\]
于是最终指数为
\[
E(\beta)=
\begin{cases}
 \dfrac\beta2+\dfrac{29}{40},&\beta\le23/40,\\[4pt]
 \beta+\dfrac7{16},&\beta\ge23/40,
\end{cases}
\]
其下端为
\[
E(9/16)=\frac{161}{160}>1,
\]
上端趋近 (49/48>1)。故即使允许把 (q) 和 (n) 同时按 (r) 分成最有利的同余类，subdyadic 改进仍留下固定正幂超额。

## 3. 接口边界

若不把 (n) 分成同余类，则 \(\mathcal N=[P,2P]\) 的密度为 1，不能取 \(\eta>0\)，所以文献定理的 subdyadic 假设根本不成立；只利用 (q=rm) 的稀疏性不足以触发该定理。若按上面的 \( r\) 个 residue classes 分割，(U56.5) 已给出最有利 rank-one 账本，实际 joint atom 还会增加系数矩阵损失。

因此 2608.27732 提供了一个有用的局部稀疏模型，却没有给出 U1 所需的跨 residue-class、跨 (r) 的 signed covariance。剩余目标仍是直接控制 \((r,\pi,h,n)\) 联合和，而不是逐 residue class 套用 subdyadic 定理。

二元哥德巴赫猜想仍为 **OPEN**。


## 4. 账本更正（U58）

上面的 (U56.5) 漏掉了对全部 residual \(r\asymp R=H^2\) 的外层求和，因此不能作为 physical packet 的总界。对每个固定 \(r\)，(U56.5) 的类恢复给出
\[
|T_r|\ll N^{1/2+f(\beta)+o(1)}
\]
中的 \(N^{1/2+f(\beta)}\) 实际应理解为在该固定 \(r\) 上、尚未恢复 residual family 的尺度；恢复约 \(R=H^2=N^{2\beta-1}\) 个 \(r\) 后，三角账本变成
\[
|T_{\rm all}|
 \ll R\,P H^{-1}N^{f(\beta)+o(1)}
 =N^{2\beta-1/2+f(\beta)+o(1)}.
\tag{U56.6}
\]
所以修正后的指数为
\[
E_{\rm corr}(\beta)=
\begin{cases}
\dfrac{5\beta}{2}-\dfrac{11}{40},&\beta\le23/40,\\[4pt]
3\beta-\dfrac9{16},&\beta\ge23/40.
\end{cases}
\]
在条带两端分别趋近 \(181/160\) 与 \(19/16\)，远大于 1。故 U56 的原“\(161/160\) 到 \(49/48\)”结论只适用于误省 residual 求和的局部账本，已撤回；本节 (U56.6) 是 physical packet 的正确结论。
