# A048 — M1 无 circle 核的实际四结构相关

交付状态：FINAL

数学状态：**PROVED（新的 full-centered target-prime insertion 固定幂删除）**；最终 circle-free M1 四结构协方差仍 **OPEN**。

## 1. 起点与本题选择的完整结构类

从 Route440/G1084 已合法物理重组后的 circle-free 核出发：

\[
\mathcal C_{\rm phys}
=
\sum_{\omega\in\mathscr P_{\rm hard}}
\Omega_\omega\,
\mu(q_{1,\omega})\mu(q_{2,\omega})
\gamma_K(b_{1,\omega})
\overline{\gamma_K(b_{2,\omega})},
\qquad
\gamma_K=\beta_K^{\ne}-\lambda_K.
\tag{A048.1}
\]

这里 `Omega_omega` 保留真实一次计数、所有仍在时序上存活的局部器/符号；不再引入 circle 核或独立 unfolded state。继承 G623/G1082 的物理 affine 几何，在 fixed determinant-gcd 层 `e` 上

\[
N=eN_0,\qquad
q_j=q_0+a_0j,\qquad
b_{j,k}=B_j+q_jk,
\tag{A048.2}
\]

\[
J_e\asymp Ke,
\qquad
K_R\asymp RK/Q,
\qquad
\#\{(a_0,c_0)\}_e\ll A^2e^{-2}N^{o(1)},
\tag{A048.3}
\]

且

\[
A^2K_R=AR,
\qquad
\mathcal E_{\rm triv}=ARK^2N^{o(1)}.
\tag{A048.4}
\]

本题选择的完整类是：**任一真实 distinct-semiprime insertion 含有一个物理窗口素数 `ell` 满足 `ell|N_0`。**

这是 shared-`b_1,b_2` physical-prime 类的严格放大：不要求该 target prime 同时出现在两侧；只要它出现在任一侧的真实 insertion，就整体删去该 centered-product descendant。

## 2. 精确中心化恒等式

对 fixed `e,N_0`，定义

\[
\beta^{N}_K(n)
:=
\sum_{\substack{pt=n\\p\ne t}}
\omega_P(p)\omega_T(t)
\mathbf 1_{(pt,N_0)>1},
\tag{A048.5}
\]

以及互补的

\[
\beta^{0}_K(n)
:=
\sum_{\substack{pt=n\\p\ne t}}
\omega_P(p)\omega_T(t)
\mathbf 1_{(pt,N_0)=1}.
\tag{A048.6}
\]

逐个真实 prime-product factorization 有精确分割

\[
\beta_K^{\ne}=\beta_K^0+\beta_K^N.
\tag{A048.7}
\]

关键是**不改 counterterm**，而定义

\[
\gamma_K^0:=\beta_K^0-\lambda_K.
\tag{A048.8}
\]

于是

\[
\boxed{\gamma_K=\gamma_K^0+\beta_K^N.}
\tag{A048.9}
\]

两侧乘积因此精确为

\[
\boxed{
\begin{aligned}
\gamma_1\overline{\gamma_2}
={}&
\gamma_1^0\overline{\gamma_2^0}
+\beta_1^N\overline{\gamma_2^0}
+\gamma_1^0\overline{\beta_2^N}
+\beta_1^N\overline{\beta_2^N}.
\end{aligned}}
\tag{A048.10}
\]

这与 G623 的 cross-incidence centered split 同型，但这里 divisor set 是 fixed target `N_0` 的物理窗口素因子。

式 (A048.10) 的后三项每项都含至少一个**真实** `beta^N` insertion。因此 scalar `lambda_K` 始终留在 `gamma^0` 内；没有先展开出 `lambda_1\bar\lambda_2 mu(q_1)mu(q_2)` 再单独估计，也没有用正性冒充带符号一次计数。

## 3. target-prime insertion 的真实 one-k 支撑

G623 的 hostile factor-size audit 给出，在每个 compact strict-M1 cell 上，任何出现在 `beta_K` 中的物理素数 `ell` 都满足

\[
\ell>K^2N^\eta
\tag{A048.11}
\]

某个固定 `eta>0`，特别是

\[
\ell\gg K_R,\qquad \ell\gg Ke.
\tag{A048.12}
\]

又因为 `N_0\le N`，满足 `ell|N_0` 且落在两个物理正幂窗口中的素数个数为 `O(1)`（更粗地写 `N^{o(1)}` 亦足够）。

现在固定

\[
(a_0,c_0,j_1,j_2,\ell),
\qquad \ell\mid N_0,
\tag{A048.13}
\]

并假设 `beta_1^N(b_{j_1,k})\ne0` 且该 factorization 中 `ell|b_{j_1,k}`。因为这是**真实** semiprime-bearing side，继承 hard packet 的 own-unit 条件

\[
(q_{j_1},b_{j_1,k})=1,
\tag{A048.14}
\]

故 `(q_{j_1},ell)=1`。而

\[
b_{j_1,k}=B_{j_1}+q_{j_1}k,
\tag{A048.15}
\]

所以 `ell|b_{j_1,k}` 选出唯一 `k mod ell`。由 `ell>K_R`，物理 `k` 区间里至多一个代表：

\[
\boxed{
\#\{k:\ \ell\mid b_{j_1,k}\}\le1.
}
\tag{A048.16}
\]

第二侧同理。

这是**已经物理化以后**的 one-k incidence；没有把 independently unfolded 状态重新塞回物理 envelope，因此不触犯 G1016/G1078 的 transfer guardrail。

## 4. 真实 envelope 下的完整有符号相关界

令 `C^0_phys` 表示把 (A048.1) 的两个 `gamma_K` 同时替换成 `gamma_K^0` 后得到的物理 signed covariance。由 (A048.10)，差

\[
\mathcal C_{\rm phys}-\mathcal C^0_{\rm phys}
\tag{A048.17}
\]

是三项之和，每项至少含一个 `beta^N`。

先在代数上选出该 signed component，保留 `mu(q_1)mu(q_2)` 与 `Omega_omega` 到此处；随后仅对这个已经稀疏的 component 取绝对值。继承的真实 semiprime/centered 系数和固定复杂度权重均为 `N^{o(1)}` 点态大小。

固定 `e`：

- `(a_0,c_0)` 状态数 `\ll A^2e^{-2}N^{o(1)}`；
- ordered `(j_1,j_2)` 数 `\asymp(Ke)^2`；
- target physical primes `ell|N_0` 只有 `O(1)`；
- 对每个选中的坏 insertion，(A048.16) 给至多一个物理 `k`；
- factorization/divisor multiplicity 为 `N^{o(1)}`。

故每个 fixed-`e` 坏 centered descendant 总量

\[
\ll
\frac{A^2}{e^2}(Ke)^2N^{o(1)}
=
A^2K^2N^{o(1)}.
\tag{A048.18}
\]

后三项合并仍是同阶。恢复 hard `e=K^{o(1)}` 与 dyadic/smooth partitions 只付 `N^{o(1)}`，于是

\[
\boxed{
|\mathcal C_{\rm phys}-\mathcal C^0_{\rm phys}|
\ll A^2K^2N^{o(1)}
=ARK^2K_R^{-1}N^{o(1)}.
}
\tag{A048.19}
\]

在 fixed-power-critical top collar 上

\[
K_R=K^{1-o(1)},
\tag{A048.20}
\]

所以

\[
\boxed{
|\mathcal C_{\rm phys}-\mathcal C^0_{\rm phys}|
\ll ARK^{1+o(1)}N^{o(1)},
}
\tag{A048.21}
\]

相对真实 trivial envelope `ARK^2N^{o(1)}` 是完整的

\[
\boxed{K^{-1+o(1)}}
\tag{A048.22}
\]

component gain。

此后坏 component 上的 Möbius/其他物理符号被丢弃，不再在后续论证中重复使用。

## 5. 对 shared-prime 类的直接强化

若 actual--actual survivor 中某个物理素数 `ell` 同时整除 `b_1,b_2`，则 inherited determinant identity

\[
q_2b_1-q_1b_2=N_0\Delta
\tag{A048.23}
\]

给

\[
\ell\mid N_0\Delta.
\tag{A048.24}
\]

hard packet 有 `|Delta|\ll Ke`，而 (A048.12) 给 `ell>Ke`，故 `ell\nmid\Delta`，从而

\[
\ell\mid N_0.
\tag{A048.25}
\]

因此任何 shared physical prime 自动属于本题已经删掉的 target-prime insertion 类。

所以在新的 coherent survivor `gamma_K^0` 中，每个真实 insertion 满足

\[
\boxed{(b_i,N_0)=1,}
\tag{A048.26}
\]

并且 actual--actual 层自动没有共享物理 semiprime prime。A048 因而严格包含 G623 只针对 shared-prime actual--actual sector 的删除，同时还删除了“只在一侧出现、但整除 target”的真实 insertion。

## 6. 四结构交叉乘积与 Möbius 奇偶完整保留

A048 没有把 survivor 降成任意 Hilbert coefficient。定义 Liouville 函数 `lambda_L(n)=(-1)^{Omega(n)}`，以及

\[
\widetilde\gamma_K^0:=\lambda_L\gamma_K^0.
\tag{A048.27}
\]

因为 `beta_K^0` 仍只支持两个**不同**物理素数的乘积，故其 Liouville 值为 `+1`，从而精确地

\[
\boxed{
\widetilde\gamma_K^0
=\beta_K^0-\lambda_K\lambda_L.
}
\tag{A048.28}
\]

沿用 G1082 的 generalized crossed products

\[
x_1=q_2b_1,
\qquad
x_2=q_1b_2,
\tag{A048.29}
\]

有固定目标差

\[
\boxed{x_1-x_2=N_0\Delta.}
\tag{A048.30}
\]

在 `mu(q_i)\ne0` 的物理支持上 `mu(q_i)=lambda_L(q_i)`，完全乘法性给出 full-centered 精确恒等式

\[
\boxed{
\mu(q_1)\mu(q_2)
\gamma_K^0(b_1)\overline{\gamma_K^0(b_2)}
=
\lambda_L(x_1)\lambda_L(x_2)
\widetilde\gamma_K^0(b_1)
\overline{\widetilde\gamma_K^0(b_2)}.
}
\tag{A048.31}
\]

没有 gcd 假设被用于 (A048.31)，因此 zero/one/two insertion levels 仍处于同一个精确 centered object 中。

在 actual--actual 层，继承 own/cross-unit 后，再结合 (A048.26) 与“无共享 physical prime”，仍可使用 G1020 的 parity-preserving 结论：插入 distinct semiprime 不产生新的独立 Möbius 奇偶，cross-product fusion 只是重参数化原来的两枚物理 Möbius sign。

## 7. 实际推进与剩余核

A048 得到一个新的、可以直接并入 Route440 circle-free core 的合法削减：

> **在整个 coherent centered covariance 中，可以固定幂代价删除所有含 fixed-target physical prime 的真实 distinct-semiprime insertion，而不拆开 scalar counterterms。**

删完后，最终 theorem-facing coefficient 可替换为

\[
\gamma_{K,N_0}^{0}(n)
=
\sum_{\substack{pt=n,\ p\ne t\\(pt,N_0)=1}}
\omega_P(p)\omega_T(t)
-\lambda_K,
\tag{A048.32}
\]

并付出总误差

\[
\ll ARK^2K_R^{-1}N^{o(1)}.
\tag{A048.33}
\]

这让剩余 actual prime-product anatomy 更干净：每个真实 insertion 与 fixed target `N_0` 互素，共享物理 prime 自动消失，四结构 cross-product/parity 公式仍精确成立。

但这**没有**关闭最终协方差。原因仍与 G1082/G1084 一致：若把

\[
\gamma_K^0=\beta_K^0-\lambda_K
\tag{A048.34}
\]

逐项展开并分别估计，zero-insertion 项仍精确恢复 raw scalar `mu(q_1)mu(q_2)`/Mertens channel。A048 的 gain 完全来自 target-prime support sparsity，不是对余下 target-coprime prime-product covariance 的 signed cancellation。

因此最小剩余命题是：在所有已认证 physical support deletions 以及 (A048.26) 后，对 coherent coefficient `gamma_K^0` 证明某个固定 `delta>0` 的

\[
\boxed{
\left|
\sum_{\omega\in\mathscr P_{\rm hard}^{0}}
\Omega_\omega\mu(q_{1,\omega})\mu(q_{2,\omega})
\gamma_K^0(b_{1,\omega})
\overline{\gamma_K^0(b_{2,\omega})}
\right|
\ll ARK^{2-\delta}N^{o(1)}.
}
\tag{A048.35}
\]

其中 gain 必须在拆开 zero/one/two insertion levels 或对任一 centered factor 做正范数之前取得。

## 8. 依赖与边界

正面依赖仅为本地已给出的：

- Route440/G1084：合法 physical-first circle bypass 与 circle-free core；
- G1020：internal square deletion、actual--actual parity-preserving cross products；
- G1082：full-centered Liouville cross-product identity 与物理 affine/gcd bookkeeping；
- G623：fixed-`e` physical counts、physical-prime size lower bound、own-unit 与 one-k incidence 计数。

A048 新结论本身只用精确 centered 分解、一次同余类计数与真实物理状态恢复；未引入外部文献定理、target averaging、circle transfer 或新正性假设。

**结论：A048 证明了一个新的 full-centered `K_R^{-1}=K^{-1+o(1)}` target-prime insertion 删除，并把 final M1 核合法收缩到 target-coprime distinct-semiprime centered covariance；M1 与 binary Goldbach 仍 OPEN。**
