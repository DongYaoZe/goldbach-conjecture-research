# U31 — Wright 2026 固定 residual 因子定理的物理接口审计

日期：2026-09-07。状态：**proved theorem substitution; no closure**。

Wright 的定理处理
\[
\mathcal B(M,N,A;R)=
\sum_{a\sim A,m\sim M,n\sim N}
\alpha_m\beta_n\nu_a
e\!\left(\vartheta {a\bar m\over nR}\right),
\]
并假设 \(M\ll N^2\)。其主因子为
\[
\|\alpha\|_2\|\beta\|_2\|\nu\|_2(AMN)^{1/2}R^{1/4}
\left(1+{|\vartheta|A\over MN}\right)^{1/4}
\]
乘以
\[
N^{-1/8}+{R^{1/8}N^{1/8}\over M^{1/4}}
+{M^{1/10}\over R^{3/20}A^{1/20}N^{3/20}}
+{N^{3/20}\over A^{3/20}M^{1/5}}
+{N^{3/8}\over M^{1/2}}.
\]

当前物理相位
\[
e_q(Nh\bar m)=e\!\left({Nh\bar m\over r\pi}\right)
\]
在固定 residual \(r\) 上有合法代入
\[
M=P=N^\beta,\quad N_{\rm W}=G=N^{3/2-2\beta},
\quad A=H=N^{\beta-1/2},\quad R_{\rm W}=r=H^2.
\]
支持条件 \(M\le N_{\rm W}^2\) 等价于 \(\beta\le3/5\)，覆盖当前条带。

取 \(\ell^2\) 系数范数
\[
\|\alpha\|_2\asymp P^{1/2},\quad
\|\beta\|_2\asymp G^{1/2},\quad
\|\nu\|_2\asymp H^{1/2}.
\]
由于 \(PGH=N\)、\(|\vartheta|A/(PG)=H^2=R\)，外层 \(H^{-1}\) 归一化后，固定 \(r\) 的主尺度是 \(N\) 乘括号。五个括号幂次分别为
\[
{\beta\over4}-{3\over16},\quad
{1\over16}-{\beta\over4},\quad
{\beta-1\over20},\quad
{6-13\beta\over20},\quad
{9\over16}-{5\beta\over4}.
\]
第三项主导，故固定 \(r\) 给出
\[
N^{1+(\beta-1)/20+o(1)}
=N^{1-(1-\beta)/20+o(1)}.
\]
这是真实的局部幂节省。

但物理包包含 \(r\asymp R=N^{2\beta-1}\) 个 residual primes，当前定理没有对 \(r\) 的平均。物理系数在该 prime-residual 层的绝对值为 1，且 \(\mu(r)=-1\) 恒定，不能从 residual sign 得到抵消。合法恢复只能取三角，从而得到
\[
N^{\,1+(2\beta-1)+(\beta-1)/20+o(1)}
=N^{\,2\beta+(\beta-1)/20+o(1)}>N.
\]
端点指数为 \(353/320\) 与 \(55/48\)，均超临界。

若将 \(r\pi\) 合并为单一变量并取 \(R_{\rm W}=1\)，则回到普通 Bettin–Chandee 接口，已审计的最优超额为
\[
N^{4\beta/5-17/40},
\]
即条带内 \(N^{1/40}\) 到 \(N^{1/24}\) 的超额，仍不能闭合。

因此 Wright 2026 提供的是一个合法的**固定 residual 局部估计**，但不是当前 fixed-target 物理包所需的 moving-\(r\) signed covariance。可用的后继必须同时平均 \(r\)、巨素数 \(\pi\)、材料 \(h\) 和固定目标系数，并保留 \(\mu(r)\) 与 one-count 结构。二元哥德巴赫猜想仍为 **OPEN**。


