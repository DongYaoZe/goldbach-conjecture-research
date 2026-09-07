# U17 — Iwaniec 素模大筛对 U8 的严格审计

日期：2026-09-07。状态：**proved applicability audit; no net gain; fixed-power closure open**。

## 1. 参数与定理接口

U8 使用
\[
P=N^\beta,quad Q=N^{1/2},quad H=P/Q,quad R=H^2,quad G=Q/R,
\qquad 9/16<\beta<7/12.
\]
固定 \(r\asymp R\)、\(s\pmod r\)，记
\[
c_{r,s,h}(n)=\Lambda(n)1_{(n,r)=1}e_r(Nh\bar s\bar n),
\quad A_{\pi,h,s}(\chi)=\sum_{n\asymp P}c_{r,s,h}(n)\chi(n).
\]

Iwaniec, *The large sieve with prime moduli*, Rev. Mat. Iberoam. 38 (2022), Theorem 2 给出 additive prime-modulus large sieve；通过 Gauss 反演和素模字符正交得到所需的 primitive-character corollary（Theorem 4 也直接给出带 crop 的字符版本）：
\[
\sum_{G<\pi\le2G}\sum_{\chi\ (\mathrm{mod}\ \pi)}^*
\left|\sum_{n\le X}a_n\chi(n)\right|^2
\ll \frac{G^2}{\log D}
\sum_{\substack{n\le X\\(n,\mathcal P)=1}}|a_n|^2,
\quad D=G/\sqrt X,
\]
在 \(X\le G^2(\log G)^{-8}\) 及小素因子支持条件下成立。

这里 \(X\asymp P\)，且
\[
P/G^2=N^{5\beta-3+o(1)}\le N^{-1/12+o(1)},
\qquad D=N^{(3-5\beta)/2+o(1)},
\]
所以长度条件和 \(\log D\asymp\log N\) 在整个开条带成立。丢掉 \(\pi\equiv s\pmod r\) 的限制只会放大上界；素模的非主字符全是 primitive，正好覆盖 U8 centered expansion。

## 2. \(\Lambda\) 的支持条件

取 \(\mathcal P=\prod_{p<z}p\)，其中 \(z\) 为 Iwaniec 定理允许的次对数尺度。区间 \(n\asymp P\) 中，\(\Lambda\) 的非 rough 部分只能来自小素数幂；其总数和总权重为 \(N^{o(1)}\log P\)，在原始 packet 中可用三角不等式支付。rough 素数主项满足 \((n,\mathcal P)=1\)，相位和 \(1_{(n,r)=1}\) 是有界系数。故定理的支持条件可以合法接通，但不会制造抵消。

## 3. 对数账本

rough 素数主项仍有
\[
\sum_{n\asymp P}|c_{r,s,h}(n)|^2
\ll\sum_{n\asymp P}\Lambda(n)^2\ll P\log P.
\]
因此 Iwaniec 的名义改进只给
\[
\sum_{\pi\asymp G}\sum_{\chi\ne\chi_0}|A_{\pi,h,s}(\chi)|^2
\ll \frac{G^2}{\log D}P\log P
\ll G^2P,
\tag{U17.1}
\]
因为 \(\log P\asymp\log D\)。若写成 \(\Lambda=(\log P)1_{\text{prime}}\)，则素数指示函数的二次范数为 \(P/\log P\)，乘回后仍为 \(P\log P\)。所以 \(1/\log D\) 被 \(\Lambda\) 的二次范数抵消。

Theorem 4 的 crop 在 \(n\asymp P\)、\(X=G^2\) 时只给一个固定比例权重；去掉 crop 不改变上述对数账本，反演 crop 甚至可能付出对数损失。

## 4. 回到 U8/U16

对固定 \((r,s)\)，令 \(M_{r,s}=\#\{\pi\asymp G:\pi\equiv s\pmod r\}\)。U8 的 \(h\)-范数与外层 \(H^{-1}\) 正好抵消，(U17.1) 给
\[
|T_{r,s}|\ll (M_{r,s}G^2P)^{1/2}N^{o(1)}.
\]
再用 U16 的 Brun–Titchmarsh
\[
M_{r,s}\ll G/(\varphi(r)\log N)
\]
只得到
\[
|T_{r,s}|\ll
\frac{G^{3/2}P^{1/2}}{\sqrt{\varphi(r)\log N}}N^{o(1)},
\]
即全局
\[
|T_{\rm cent}|\ll NH^{1/2}(\log N)^{-1/2}N^{o(1)}.
\]
这和 U16 同阶；Iwaniec 定理没有提供第二个独立对数因子，更没有 \(H^{1/2+\delta}\) 的固定幂节省。

## 5. 结论

U17 是已证明的适用性和范数审计：Iwaniec Theorems 2/4 可以接入 U8 的 prime-character family（在支付小素数幂例外后），但对原始 \(\Lambda\)-加权 fixed-target packet 没有净幂次收益。剩余仍是保留 Gauss phases、\((q,h)\) 联合系数和 giant-prime signs 的 signed cross-modulus covariance；单纯把 \(G^2\) 换成 \(G^2/\log G\) 不能克服 \(H^{1/2}\) 缺口。二元哥德巴赫猜想仍为 OPEN。
