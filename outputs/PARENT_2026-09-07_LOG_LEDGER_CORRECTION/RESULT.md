# U20 — U16/U17 的显式对数账本纠正

日期：2026-09-07。状态：**proved bookkeeping correction; U17 retains one log gain, U16 alone does not**。

## 1. 原 U16 的隐含问题

U16 对固定 ((r,s)) 使用普通乘法大筛，并写成
\[
\sum_{\pi\equiv s(r)}\sum_\chi
|A_{\pi,h,s}(\chi)|^2
\ll (P+G^2)P N^{o(1)}.
\]
若只把所有对数吸收到 (N^{o(1)})，这作为幂次估计是合法的；但 U16 同时从 Brun–Titchmarsh 的素数数目
\[
M_{r,s}\ll G/(\varphi(r)\log N)
\]
提取了显式 ((\log N)^{-1/2})。要保留这个显式因子，就必须精确计算字符二次范数中的 (Lambda)-权重。

## 2. 普通大筛下对数恰好抵消

对
\[
c_{r,s,h}(n)=\Lambda(n)1_{(n,r)=1}e_r(Nh\bar s\bar n)
\]
有
\[
\sum_{n\asymp P}|c_{r,s,h}(n)|^2
\ll P\log P.
\tag{U20.1}
\]
因此普通大筛给出
\[
\sum_{\pi\asymp G}\sum_{\chi\ne\chi_0}|A_{\pi,h,s}(\chi)|^2
\ll G^2P\log P.
\tag{U20.2}
\]
在 U8/U16 的 Cauchy 账本中，第一因子含
\[
M_{r,s}\ll G/(\varphi(r)\log N),
\]
第二因子含 (U20.2)。因为 (log P\asymp\log N)，两者的对数完全抵消：
\[
\frac{G}{\varphi(r)\log N}\cdot G^2P\log P
\asymp \frac{G^3P}{\varphi(r)}.
\]
所以普通大筛严格追踪显式对数后只能给
\[
|T_{r,s}|\ll
\frac{G^{3/2}P^{1/2}}{\sqrt{\varphi(r)}}N^{o(1)},
\]
而不是带 ((\log N)^{-1/2}) 的 U16.6。

## 3. Iwaniec 定理恢复一份真实对数收益

U17 的 Iwaniec 素模大筛给出
\[
\sum_{\pi\asymp G}\sum_{\chi\ne\chi_0}|A_{\pi,h,s}(\chi)|^2
\ll \frac{G^2}{\log D}P\log P
\ll G^2P,
\qquad \log D\asymp\log P.
\tag{U20.3}
\]
故与 Brun–Titchmarsh 的 (M_{r,s}\) 相乘后确实剩下一份 ((\log N)^{-1})，Cauchy 给
\[
|T_{r,s}|\ll
\frac{G^{3/2}P^{1/2}}{\sqrt{\varphi(r)\log N}}N^{o(1)}.
\tag{U20.4}
\]
因此全局可保留的显式界是 U17 的
\[
|T_{\rm cent}|\ll NH^{1/2}(\log N)^{-1/2}N^{o(1)},
\tag{U20.5}
\]
而不是把它归功于 U16 的普通大筛。U17 的“没有第二份独立对数”结论保持正确。

## 4. 影响

这只是显式对数归因的纠正，不改变固定幂缺口：
\[
NH^{1/2}(\log N)^{-1/2}\gg NH^{-\theta}
\]
对任何固定 (\theta>0) 和固定严格条带中的 (\beta>1/2) 都成立。Iwaniec 的改进仍不足以完成 U1。

U16 的结果应被重新标记为“幂次级 (NH^{1/2+o(1)}) 的普通大筛界”；U17 才是“带一份真实显式 ((\log N)^{-1/2}) 的素模大筛界”。


