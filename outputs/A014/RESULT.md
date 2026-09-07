交付状态：FINAL

数学状态：NEGATIVE / SOURCE-MISMATCH CERTIFICATE。所选 prime-short 子区间上，Blomer–Pascadi 的 unbalanced interval 定理逐块确有诱人的幂节省，但真实 ratio support 不是连续加法区间，且 G981 一因子完成后的第二变量是全 Fourier residue `k mod q`。任何普通区间切块 + Parseval/Cauchy 恢复都会把关键增益恰好恢复到 1，因此本路线不能比 complete operator norm 给出固定幂改进。

# A014 — prime-short 一个不平衡区间的源估计

## 1. 选定的唯一 dyadic cell

取允许端点中的具体
\[
\eta=\frac1{60},\qquad R=N^{1/6-3\eta}=N^{7/60}.
\]
只看 prime-short 的一个 dyadic cell
\[
2R<u\le 4R,
\]
故指数记账上
\[
U=N^{7/60+o(1)},\qquad V=P/U=N^{\beta-7/60+o(1)},\qquad q=N^{1/2+o(1)},
\]
其中
\[
\frac{107}{240}<\log_N V<\frac7{15},
\qquad H=N^{\beta-1/2},
\qquad \frac1{16}<\log_N H<\frac1{12}.
\]
因此此 cell 确实满足 prime-short 几何：`H<U<V<q`，且 `UV\asymp P`。

为不给源定理额外制造 gcd 障碍，下面先只审计 ratio residue 为 q-unit 的有利子包，即 `(Nh\bar u,q)=1`。负结论已经在这个源条件最友好的子包上出现；非 unit 层并不会被本次源定理自动处理。

## 2. 唯一采用的源定理

只采用本地原文

`literature/blomer_pascadi_2607.24311/main.tex`

中的 `Theorem \ref{polyaV}`。原文在引入处明确称其“useful for unbalanced intervals”。把原文第二个长度字母改记为 `L` 以免与 Goldbach 的大参数 `N` 混淆：若 `I,J` 是连续整数区间，`|I|=M, |J|=L`，且第一 Kloosterman 变量满足 `(m,q)=1`，则
\[
\sum_{m\in I}\sum_{k\in J}\alpha_m\beta_k S(am,k;q)
\ll \|\alpha\|_2\|\beta\|_2 q^{1+o(1)}F(M,L;q),
\]
其中
\[
F(M,L;q)=
\frac{(ML)^{1/2}}{q^{3/4}}
+\frac{L^{1/2}}{q^{1/2}}
+\frac{M^{1/2}}{q^{1/4}}.
\tag{2.1}
\]
本次不组合其他 Blomer–Pascadi 定理。

关键源条件是：`M,L` 是 **containing additive interval lengths**，不是任意支撑集合的 cardinality。

## 3. 真实 ratio 支撑有多稀疏

G981 的完成式是
\[
T_q(U,V)=\frac1{Hq}\sum_{z,k\bmod q}
\Gamma_q(z)\widehat B_q(k)S(z,k;q),
\qquad z\equiv Nh\bar u\pmod q.
\tag{3.1}
\]
在父级 good-modulus equality-lift 条件下，prime-short 且 `|h|<u` 时，ratio 相等
\[
\frac{h_1}{u_1}=\frac{h_2}{u_2}
\]
对不同 prime denominators 是 injective 的。于是此 cell 的 ratio-residue 支撑基数至多
\[
S:=\#\operatorname{supp}\Gamma_q
\ll H\frac{U}{\log U}
=N^{\beta-23/60+o(1)}.
\tag{3.2}
\]
换成 q 指数，
\[
S=q^{a+o(1)},\qquad a=2\beta-\frac{23}{30},
\qquad \frac{43}{120}<a<\frac25.
\tag{3.3}
\]
所以 cardinality 的确远小于 `q^{1/2}`。

但是 (3.2) 只说明有多少个 residue 被占用，并没有说明这些 residue 落在某个长度 `S` 的连续加法区间中。映射 `h/u -> Nh\bar u (mod q)` 是 reciprocal residue geometry；当前输入没有给出短 additive containing interval。一个有 S 个点的 residue 集完全可能散布在整个模 q 圆上。因此把源定理中的 `M` 直接写成 `S` 是非法的。

## 4. 为什么这个非法代入看起来非常诱人

这一步只作为“陷阱证书”，不是合法证明。

如果错误地把 ratio cardinality 当成一个连续区间长度 `M=S`，并进一步错误地把物理长变量长度 `V` 当成源定理第二个 Kloosterman 区间长度，则
\[
V=q^{b+o(1)},\qquad b=2\beta-\frac7{30}.
\]
代入 (2.1)，三项分别是
\[
q^{2\beta-5/4},\qquad
q^{\beta-37/60},\qquad
q^{\beta-19/30}.
\tag{4.1}
\]
在 `9/16<beta<7/12` 上三者全为负幂；最差的是第二项，在上端趋于
\[
q^{-1/30}=N^{-1/60}.
\tag{4.2}
\]
所以如果能合法地让源定理同时“看见” ratio 的真实稀疏尺度和物理 `V`，这个 cell 本来足以给出固定幂 margin。

问题恰恰是 G981 的实际 Kloosterman 变量并不是 `v`。完成以后第二变量是 Fourier residue `k`，而 `\widehat B_q(k)` 一般潜在支撑在全部 `q` 个 residue 上。物理 `V` 只进入 Parseval 范数，不能冒充 `k` 的 additive interval length。

## 5. 直接使用完整 Fourier 区间：立刻回到 complete norm

即使暂时继续给 ratio 侧最有利的幻想 `M=S<q^{1/2}`，真实第二边必须先取
\[
L=q.
\]
于是 (2.1) 变成
\[
F(M,q;q)
=2\frac{M^{1/2}}{q^{1/4}}+1.
\tag{5.1}
\]
中间项严格等于 1。因此源定理对这个真实 Fourier 完成式没有任何 `q^{-\delta}` 的 incremental saving。

如果 ratio 侧也诚实地只用一个 containing interval，由于当前没有短 additive localization，只能安全取 `M=q`；这只会使第一、三项更差，并不改变中间项已经为 1 的事实。

## 6. 切 Fourier 块也不能救：块数、投影、Cauchy 全账目

设把 `k mod q` 的完整 residue 区间切成长度 `L<=q` 的连续块 `J_j`。块数
\[
J_k\asymp \frac qL.
\tag{6.1}
\]
定义 Fourier 投影
\[
\widehat B_{q,j}(k)=1_{J_j}(k)\widehat B_q(k).
\]
这些投影正交，所以
\[
\sum_j\|\widehat B_{q,j}\|_2^2
=\|\widehat B_q\|_2^2.
\tag{6.2}
\]
逐块套用 `polyaV` 后再恢复所有块，普通 Cauchy 给
\[
\sum_j\|\widehat B_{q,j}\|_2
\le J_k^{1/2}\|\widehat B_q\|_2
\asymp \Big(\frac qL\Big)^{1/2}\|\widehat B_q\|_2.
\tag{6.3}
\]
而源定理 (2.1) 的第二项在单块上正是
\[
\Big(\frac Lq\Big)^{1/2}.
\]
两者相乘得到精确恢复
\[
\boxed{
\Big(\frac qL\Big)^{1/2}
\Big(\frac Lq\Big)^{1/2}=1.}
\tag{6.4}
\]
所以无论选择多短的 Fourier block，普通 Parseval + Cauchy 恢复都把这项的全部不平衡增益吃光。

ratio 侧若也切成长度 `M` 的连续 additive blocks，设非空块数为 `J_z`。由于只有 cardinality 信息，最多只能说
\[
J_z\le \min\!\left(S,\left\lceil\frac qM\right\rceil\right),
\]
而恢复时同样有
\[
\sum_i\|\Gamma_i\|_2\le J_z^{1/2}\|\Gamma\|_2.
\tag{6.5}
\]
于是 (6.4) 的中性因子还要再乘 `J_z^{1/2}>=1`。ratio 稀疏 cardinality 本身不能把它变成负幂。

这给出本次最清楚的不匹配式：
\[
\boxed{
F_{\rm BP}(M,L;q)\times
\sqrt{J_k}\times\sqrt{J_z}
\ \text{含有至少}\ 
1\times\sqrt{J_z},
}
\tag{6.6}
\]
其中这个 `1` 就来自 `L^{1/2}q^{-1/2}` 与 Fourier-block Cauchy 恢复的精确抵消。

## 7. 回到物理 T_q 的最终指数

父级 TAPER §6 已给 prime-short 本 cell 的范数账：
\[
\|\Gamma_q\|_2^2\ll HU\log U,
\qquad
\|\widehat B_q\|_2^2\ll qV/\log N,
\]
并由 `UV\asymp Hq` 得
\[
\|\Gamma_q\|_2\|\widehat B_q\|_2\ll Hq
\tag{7.1}
\]
（常数依赖固定 `eta,K`）。

本次源定理在恢复后至多仍给 complete-operator 级
\[
\sum_{z,k}\Gamma_q(z)\widehat B_q(k)S(z,k;q)
\ll q^{1+o(1)}\|\Gamma_q\|_2\|\widehat B_q\|_2,
\tag{7.2}
\]
没有可认证的 `q^{-\delta}` 因子。代入 (3.1)、(7.1)，得到的仍只是
\[
\boxed{|T_q(U,V)|\ll q^{1+o(1)}=N^{1/2+o(1)}.}
\tag{7.3}
\]
对 `q\asymp Q=N^{1/2}` 正值求和仍为
\[
\boxed{N^{1+o(1)}.}
\tag{7.4}
\]
因此没有得到 G1043 所需的任何 `H^{-theta}`、`theta>0` 增量。

这里的结论只说明 **这个源定理 + 这种恢复方式** 不能认证节省，不是否定真实 signed packet 可能存在更深 cancellation。

## 8. 所用而未重证的输入

1. G981 §4 的一因子 Fourier/Kloosterman 完成式与 ratio residue 定义。
2. TAPER §2、§6 的参数、prime-short injectivity 所在的父级几何、以及 prime/taper 两个二范数账目。
3. good-modulus equality-lift 作为父级待审输入；本次没有重证全 reciprocal covariance。
4. Blomer–Pascadi 本地原文 `thm:polyaV` 的连续区间定理，只按其原文条件使用。

没有使用本批其他 A 任务结果。

## 9. 对原问题的实际作用与最小后继

A014 排除了一个很具体的“看似可得 `q^{-1/30}`”的 shortcut：不能把 sparse ratio cardinality 当成 additive interval length，也不能把物理 `V` 当成 Fourier `k` 的 interval length。真正的损失发生在完成后的 Fourier block 恢复，式 (6.4) 精确把源定理的关键不平衡项恢复成 1。

最小后继不是再扫描一个普通 interval theorem，而是寻找/证明一种 **vector-valued 或 square-function 型 unbalanced Kloosterman estimate**：它必须同时利用

- `Gamma` 来自稀疏 ratio set `Nh\bar u`，以及
- `Bhat` 是一个长度 `V` 的物理序列的 Fourier transform，

并在汇总 `q/L` 个 Fourier blocks 时避免普通 Cauchy 的 `sqrt(q/L)` 损失。等价地，需要直接对实际 signed packet 给出比 complete operator norm 小一个固定幂的 aggregate estimate。
