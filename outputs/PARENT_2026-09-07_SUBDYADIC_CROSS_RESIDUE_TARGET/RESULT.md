# U57 — subdyadic 路线所需的跨 residue-class 增益阈值

日期：2026-09-07。状态：**conditional sufficient interface; the cancellation theorem is open**。

U56 给出了 Wright 2608.27732 `BCsubdy` 在最有利同余类分组下的 rank-one 上界
\[
|T|\ll N^{E(\beta)+o(1)},
\qquad
E(\beta)=
\begin{cases}
\beta/2+29/40,&9/16<\beta\le23/40,\\
\beta+7/16,&23/40\le\beta<7/12.
\end{cases}
\tag{U57.1}
\]
这里的 (r)-class 恢复损失来自对约 (r=H^2=N^{2\beta-1}) 个硬素数 residue classes 的绝对值求和。

## 1. 精确阈值

假设存在一个新的跨-class signed theorem，在同样的三线型输入下额外给出
\[
r^{-\sigma}=N^{-\sigma(2\beta-1)}
\]
的统一因子。则充分条件是
\[
E(\beta)-\sigma(2\beta-1)<1.
\tag{U57.2}
\]
对应的临界比值为
\[
\rho(\beta)=\frac{E(\beta)-1}{2\beta-1}
=\begin{cases}
\dfrac{20\beta-11}{40(2\beta-1)},&\beta\le23/40,\\[6pt]
\dfrac{\beta-9/16}{2\beta-1},&\beta\ge23/40.
\end{cases}
\]
两段均在目标区间单调增加，并且
\[
\sup_{9/16<\beta<7/12}\rho(\beta)=\frac18.
\tag{U57.3}
\]
因此任何固定 \(\sigma>1/8\) 的跨-residue-class 增益，若能与 U56 的其他假设同时成立，就足以把 rank-one 分支推进到 (N^{1-\delta})（某个固定 \(\delta>0\)）。标准的平方根类增益 \(\sigma=1/2\) 远超这个阈值。

## 2. 这还不是 U1 的证明

(U57.2) 是一个**条件性充分接口**，不是现有定理。Wright 的 `BCsubdy` 只对每个固定 residue class 给出三线型上界，没有控制不同 \( c\bmod r\) 之间的共同 physical signs，因此不能自动产生 (r^{-\sigma})。

此外，真实系数是 (a_{q,h}) 的 joint matrix。即使得到 (U57.3) 的跨-class因子，仍须同时避免 U54 所记录的 (H^{1/2}) nuclear-norm 损失；一个足够强的后继定理应直接以 \((q,h)\) operator norm 或 Hilbert-space valued coefficients 表述，并保留 \( r,\pi\) 的 arithmetic signs。

所以 U57 把剩余目标压缩为一个可检验的联合命题：在 (r\asymp H^2) 的物理 residue family 上，证明至少 (r^{-1/8-\varepsilon}) 的 cross-class signed covariance，同时给出 joint-coefficient operator-norm 版本。该命题当前仍 **OPEN**，二元哥德巴赫猜想也仍 **OPEN**。


## 3. 账本更正（U58）

U57 继承了 U56 中漏掉 residual \(r\) 外层求和的错误，因此其 \(\sigma>1/8\) 阈值不适用于 physical packet。正确地，在假设跨所有 residual 与 residue classes 总共给出 \(R^{-\sigma}\) 的统一增益时，需满足
\[
E_{\rm corr}(\beta)-\sigma(2\beta-1)<1,
\]
其中 \(E_{\rm corr}\) 由 (U56.6) 给出。于是必要的临界比值为
\[
\rho_{\rm corr}(\beta)=
\begin{cases}
\dfrac{5\beta/2-51/40}{2\beta-1},&\beta\le23/40,\\[6pt]
\dfrac{3\beta-25/16}{2\beta-1},&\beta\ge23/40.
\end{cases}
\]
其在目标条带的最大值趋近 \(21/20\)（下端）和 \(9/8\)（上端），远超过任何单次平方根型 \(R^{-1/2}\) 增益。故 U57 原阈值结论撤回；subdyadic 固定-residual 分组不是当前 physical U1 的可行闭合路线。
