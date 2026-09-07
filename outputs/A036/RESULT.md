交付状态：FINAL

数学状态：PROVED（一个实质大公因子区域完整删除） / OPEN（小公因子下的短/长有效 conductor 核及 resonance 仍待估计）

# A036 — 跨模数非共振核的有效 conductor 分区

## 1. 结论

从 A016 的跨模数核
\[
K_N(q_1,h_1;q_2,h_2)
=\sum_{\substack{n\in I_P\\(n,[q_1,q_2])=1}}
\Lambda(n)e_{[q_1,q_2]}\!\left(A_N\bar n\right)
\]
出发，令
\[
g=(q_1,q_2),\qquad q_1=ga,\quad q_2=gb,\quad (a,b)=1,
\]
则
\[
\ell=[q_1,q_2]=gab\asymp Q^2/g=N/g,
\]
且
\[
A_N=N\Delta,\qquad \Delta:=bh_1-ah_2.
\]

设
\[
t:=(N,\ell),\qquad c_0:=\ell/t.
\]
写 \(N=tN_1,\ell=tc_0\)，则 \((N_1,c_0)=1\)，故
\[
(N\Delta,\ell)=t(\Delta,c_0).
\]
于是非共振相位的**精确有效 conductor**为
\[
\boxed{
 c_{\rm eff}
 =\frac{\ell}{(N\Delta,\ell)}
 =\frac{c_0}{(\Delta,c_0)}.
}
\tag{1}
\]
若 \(d=(N\Delta,\ell)\)，则
\[
K_N
=\sum_{n\in I_P}\Lambda(n)
 e_{c_{\rm eff}}\!\left(\frac{N\Delta}{d}\,\bar n\right)
\tag{2}
\]
（genuine hard-prime 主族上 \(n>P/Q\cdot Q=P>2Q\)，故 \(n\) 不可能整除任何 \(q_i\) 的素因子，原单位条件自动；proper powers 已由 A010 另行删除）。按定义
\[
\left(\frac{N\Delta}{d},c_{\rm eff}\right)=1.
\]

因此：

- \(c_{\rm eff}=1\) 正是 A016 的 resonance；
- \(1<c_{\rm eff}\le P\) 是 short-conductor nonresonant 区；
- \(c_{\rm eff}>P\) 是 long-conductor nonresonant 区。

本题完成的正结果是：**所有具有足够大公共因子 \(g=(q_1,q_2)\) 的 pair，不论 resonant 或 nonresonant，均可仅靠 pair counting + kernel 平凡界从 A016 的 quadratic interface 中完整删除。** 因而特别删除了一个有实质权重的 nonresonant conductor 类，而不是只重命名原 OPEN 核。

## 2. 先继承 A010 的 target-gcd 清理

A010 已证明
\[
\#\{q\asymp Q:(N,q)>N^{1/8}\}
\ll QN^{-1/8+o(1)}
\]
且这些模数在线性物理 packet 中可整体以 \(N^{23/24+o(1)}\) 删除。故本题剩余 cross-modulus 分析可先限制到
\[
(N,q_i)\le N^{1/8}\qquad(i=1,2).
\tag{3}
\]
特别地
\[
t=(N,[q_1,q_2])\le (N,q_1)(N,q_2)\le N^{1/4}.
\tag{4}
\]
(4) 只用于描述 conductor 尺度；本题的大 \(g\) 删除甚至不需要它。

## 3. 按公共因子 g 与长度 P 的精确分区

因 \(q_i\asymp Q\)，
\[
\ell=[q_1,q_2]\asymp \frac{Q^2}{g}=\frac Ng.
\tag{5}
\]
所以至少有以下天然分区。

### 3.1 lcm 本身短于 P

若
\[
g\gg \frac NP=\frac QH,
\tag{6}
\]
则 \(\ell\ll P\)，从而自动
\[
c_{\rm eff}\le\ell\ll P.
\]
这是 short-conductor 的一个纯几何子区。

### 3.2 lcm 长于 P，但 gcd collapse 把 conductor 压短

当 \(g\ll N/P\) 时，\(\ell\gg P\)。此时
\[
c_{\rm eff}\le P
\iff
(N\Delta,\ell)\ge \ell/P.
\tag{7}
\]
等价地用 (1)，
\[
(\Delta,c_0)\ge c_0/P.
\tag{8}
\]
因此 short-conductor 的真正算术核心不是“\(\ell\) 小”，而是 \(\Delta=bh_1-ah_2\) 与 reduced modulus \(c_0\) 有大 gcd。

### 3.3 long conductor

剩余
\[
1<c_{\rm eff}>P
\tag{9}
\]
即
\[
(\Delta,c_0)<c_0/P.
\]
这一核的相位 numerator 已 primitive，但仍是 prime-weighted 一维 reciprocal sum。

## 4. 已删除区域：g 大时完整恢复系数总和

沿用 A016 fixed normalized atom：

- \(\#\{q\}\ll QN^{o(1)}\)；
- \(\#\{h\}\ll HN^{o(1)}\)；
- \(|a_{q,h}|=|c_hb_{q,h}|\ll N^{o(1)}\)；
- \(L_P=\sum_{n\in I_P}\Lambda(n)\ll PN^{o(1)}\)。

对任意 \(G\ge1\)，考虑 quadratic form 中
\[
\mathcal C_{\ge G}
:=\sum_{(q_1,q_2)\,:\,(q_1,q_2)\ge G}
\sum_{h_1,h_2}
 a_{q_1,h_1}\overline{a_{q_2,h_2}}K_N(q_1,h_1;q_2,h_2).
\]

先数有序模数 pair。固定 exact gcd \(g\) 时，写 \(q_i=ga_i\)，粗略放大到全部整数模数有
\[
\#\{(q_1,q_2):q_i\asymp Q,(q_1,q_2)=g\}
\ll (Q/g)^2.
\]
故
\[
\#\{(q_1,q_2):(q_1,q_2)\ge G\}
\ll \sum_{g\ge G}(Q/g)^2
\ll \frac{Q^2}{G}.
\tag{10}
\]

对每个 kernel 只用
\[
|K_N|\le L_P\ll PN^{o(1)}.
\]
再恢复两个 h-sums 和真实 bounded atom coefficients，得到
\[
\boxed{
|\mathcal C_{\ge G}|
\ll
P\,H^2\,\frac{Q^2}{G}\,N^{o(1)}
=\frac{P^3}{G}N^{o(1)},
}
\tag{11}
\]
因为 \(HQ=P\)。

A016 的一次 weighted Cauchy 是
\[
|T|^2\le \frac{L_P}{H^2}\mathcal C_N.
\]
所以 (11) 在最终线性尺度上消耗至多
\[
\boxed{
\left(\frac{P}{H^2}\frac{P^3}{G}\right)^{1/2}N^{o(1)}
=\frac{P^2}{H\sqrt G}N^{o(1)}
=\frac{NH}{\sqrt G}N^{o(1)}.
}
\tag{12}
\]
这一步已经完整恢复了 Cauchy、\(1/H\)、两个 h-sums、q-pair 数量及 physical bounded coefficients。

### 4.1 若只需 o(N/log N) 删除

取
\[
G=H^2(\log N)^C
\]
且 \(C\) 足够大，则 (12) 给
\[
\frac{NH}{H(\log N)^{C/2}}N^{o(1)}
=\frac{N}{(\log N)^{C/2}}N^{o(1)},
\]
在固定 atom 的 polylog / subpower bookkeeping 下可取足够大的固定 \(C\) 使其进入所需 logarithmic deletion 预算。

### 4.2 若坚持 A016 的固定 H^{-theta} 增益接口

给定任意所需的小固定 \(\theta>0\)，再取任意固定 \(\delta>0\)，令
\[
\boxed{G=H^{2+2\theta+\delta}.}
\tag{13}
\]
则 (12) 为
\[
\frac{NH}{H^{1+\theta+\delta/2}}N^{o(1)}
=NH^{-\theta-\delta/2}N^{o(1)}
\ll NH^{-\theta}.
\tag{14}
\]
因此
\[
\boxed{(q_1,q_2)\ge H^{2+2\theta+\delta}}
\]
这一整块 cross-modulus pairs 已从 A016 successor interface 删除。它包含一个宽的 nonresonant 类，同时连 resonance 一并删除，所以不需要在大-g区再做 conductor cancellation。

在 \(\beta\in K\Subset(9/16,7/12)\) 时 \(H=N^{\beta-1/2}\) 只是 \(N^{1/16+O(1)}\) 到 \(N^{1/12-O(1)}\) 的小正幂；对任意小固定 \(\theta,\delta\)，(13) 远小于 \(Q=N^{1/2}\)，故该被删区并非空壳。

## 5. Blomer–Pascadi 原论文为何不能直接吃掉剩余核

本题直接核对了本地原论文 `literature/blomer_pascadi_2607.24311/main.tex`。

其平衡主定理处理的是
\[
\sum_{m\in I}\sum_{n\in J}\alpha_m\beta_n S(am,n;c),
\qquad a\in(\mathbb Z/c\mathbb Z)^\times,
\]
其中两个 coefficient vectors 均支撑在 additive intervals，长度至多参数 \(X\le c\)；其非平凡区间在平衡情形为
\[
c^{13/28+\varepsilon}<X<c^{7/12-\varepsilon},
\]
临界 \(X\asymp c^{1/2}\) 时有 \(c^{-1/32}\) saving。

有效 conductor reduction (1) 有一个正面作用：约化 numerator 与 \(c_{\rm eff}\) 确实互素，因此 theorem 的 unit-numerator 条件不再是障碍。

但 A036 剩余对象 (2) 仍是**一个 prime-weighted reciprocal sum**。若对 reciprocal phase 作完整 additive Fourier inversion，会出现模 \(c_{\rm eff}\) 的完整 Fourier vector；第二向量长度是整个 residue system，而不是 theorem 要求的两个短 additive intervals。G981 对相同 completion obstruction 已审计到 neutral full-vector operator。故不能因为 \(c_{\rm eff}\) 已 primitive 就把 Blomer–Pascadi 的 \(c^{-1/32}\) 套上去。

本题因此没有伪用该源定理；已删除的大-g类使用的是参数完全匹配的直接计数 (10)–(14)。

## 6. 现在真正剩余的核

在先删 A010 bad-target 模数、再删本题大-g区后，只需研究
\[
(q_1,q_2)<G
\tag{15}
\]
的 pairs，其中 \(G\) 可按目标取 \(H^2(\log N)^C\) 或 \(H^{2+2\theta+\delta}\)。

对每个剩余 pair，定义
\[
\Delta=bh_1-ah_2,\quad
c_0=\frac{[q_1,q_2]}{(N,[q_1,q_2])},\quad
c_{\rm eff}=\frac{c_0}{(\Delta,c_0)}.
\]
待处理部分精确分成：

1. **resonance**：\(c_{\rm eff}=1\)，即 \(c_0\mid\Delta\)；
2. **short conductor**：\(1<c_{\rm eff}\le P\)，等价于大 gcd 条件 (8)；
3. **long conductor**：\(c_{\rm eff}>P\)，primitive numerator 的一维 prime reciprocal kernel。

这三个区不能再由 Blomer–Pascadi headline bilinear theorem自动控制。

## 7. 实际作用与最小后继命题

A036 的新进展有两点。

第一，A016 的“\(A/\ell\)”现在被精确化成 primitive phase (1)–(2)，并且 conductor collapse 的唯一算术来源显式化为
\[
(\Delta,c_0),\qquad \Delta=bh_1-ah_2.
\]
这不是换记号：它把 resonance、short conductor、long conductor 精确分开。

第二，大公共因子区已完成全系数恢复并删除：
\[
(q_1,q_2)\ge H^{2+2\theta+\delta}
\]
足以满足 A016 的 \(NH^{-\theta}\) quadratic successor budget；若只需 logarithmic deletion，则阈值可降到 \(H^2(\log N)^C\)。

**最小后继任务：**只在 \(g<G\) 下计数
\[
(\Delta,c_0)\ge c_0/P
\]
的 weighted pair 总量，先把 short-conductor 区与 resonance 一起做 divisor/congruence incidence；不要再重做大-g区，也不要直接套 Blomer–Pascadi。若该 incidence 可压下，剩余将是真正的 \(c_{\rm eff}>P\) primitive prime-reciprocal 核。

## 8. 依赖与边界

正面使用：A016 的 exact quadratic interface、bounded fixed-atom ledger 与目标阈值；A010 的 bad target-gcd / proper-power 删除；G981 的 physical one-count 与 completion obstruction；Blomer–Pascadi 原论文只用于核验 theorem 形状与适用长度，未把不匹配 theorem 当作证明。

未使用同批 A025–A048 的任何输出；未平均 fixed target N；未假设 \(b_{q,h}=b_qc_h\)；未改变 physical one-count。
