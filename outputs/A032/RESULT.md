交付状态：FINAL

数学状态：CONDITIONAL（本题的三尺度重调参数、精确支撑转移、Type I/prime-power 指数账本与局部可行域已证明；所调用的物理一次计数、Irving Type-I 恢复、completion 与 prime-power 删除结论沿用 A009/A010 的明确条件。该调整只减少 short-c 支撑，不闭合剩余 signed reciprocal covariance。）

# A032 — 调整分解以减少未处理的 short-c 主质量

## 1. 结论

Route445 当前参数
\[
z_0=\frac1{12}+\eta,\qquad z_1=\frac1{12}+2\eta,
\qquad r=\frac16-3\eta
\]
（其中 \(Z_i=N^{z_i},R=N^r\)）不是在“保留 \(N^{1-\eta}\) Type-I 删除与 proper-prime-power 删除”的条件下唯一可用的选择。可以把原来花在较大 \(R\) 上的一部分幂次余量转给 plateau，从而把最低 short-\(c\) 支撑整段抬高。

一个具体、保守且可复核的三尺度调整是
\[
\boxed{
 z_0'=\frac18-\eta,
 \qquad
 z_1'=r'=\frac18-\frac34\eta,
 \qquad 0<\eta\le\frac1{60}.}
\tag{A032.1}
\]
令
\[
Z_0'=N^{z_0'},\quad Z_1'=N^{z_1'},\quad R'=N^{r'},
\qquad
D'=\log(Z_1'/Z_0')=\frac\eta4\log N.
\tag{A032.2}
\]
继续使用同一 exact modified Vaughan identity，只把 taper 与 \(R\) 换成上述尺度。则：

1. 新 long coefficient \(c'\) 精确满足
   \[
   c'(n)=0\qquad(n\le Z_0'),
   \]
   因而旧 Route445 中
   \[
   N^{1/12+\eta}<u\le N^{1/8-\eta}
   \]
   这一整段最低 short-\(c\) 支撑被移出 covariance 项，转入可控的 Type-I/低 \(\Lambda\) 部分。
2. 抬高量的指数为
   \[
   \Delta=z_0'-z_0
   =\frac1{24}-2\eta
   \ge\frac1{120}.
   \tag{A032.3}
   \]
   所以这是固定正幂的支撑缩减，不只是重命名参数。
3. 实际最大 Type-I 乘积长度变成
   \[
   Z_1'R'=N^{1/4-3\eta/2},
   \]
   从而 A009 的 \(Q^{3/2}L\) 账本给
   \[
   Q^{3/2}Z_1'R'=N^{1-3\eta/2},
   \]
   比要求的 \(N^{1-\eta}\) 还多 \(N^{-\eta/2}\) 的固定幂余量。
4. A010 的 short \(\Lambda\) proper-power 删除变成
   \[
   NR'^{-1/4}
   =N^{1-r'/4},
   \]
   且
   \[
   \frac{r'}4-\eta
   =\frac1{32}-\frac{19}{16}\eta
   \ge\frac{11}{960}>0.
   \tag{A032.4}
   \]
   因而没有把 short-\(c\) 的改进转移成 proper-power 漏项。
5. 代价是 taper 的 logarithmic width 从 \(\eta\log N\) 缩成 \((\eta/4)\log N\)，所以 Barban–Vehov 二次矩主常数变差固定因子 4；其数量级仍是 \(M/\log N\)。A018 的 prime floor \(c'(p)=-1\) 仍存在，因此本调整**不能**改善 long-\(c\) 的裸二次矩阶，只改善 short-\(c\) 支撑。

因此 A032 给出一个实际可用的替代 family：它把 unresolved short-\(c\) 问题推向更高的短变量尺度，同时把被移出的低区间诚实地放回已核过的 Type-I 账本；没有声称解决剩余 covariance。

## 2. 精确新分解、系数与支撑

定义
\[
w'(d)=
\frac{\log(Z_1'/d)_+-\log(Z_0'/d)_+}{D'},
\qquad
\alpha'(d)=\mu(d)w'(d),
\tag{A032.5}
\]
以及
\[
c'=(\mu-\alpha')*\mathbf1.
\tag{A032.6}
\]
与 Route445 完全同样的卷积恒等式给出
\[
\boxed{
\Lambda
=\alpha'*\log
-\alpha'*\mathbf1*\Lambda_{\le R'}
+\Lambda_{\le R'}
+c'*\Lambda_{>R'}.
}
\tag{A032.7}
\]
这是精确恒等式，不是近似或参数模型。

新 taper 有
\[
w'(d)=1\quad(d\le Z_0'),
\qquad
w'(d)=0\quad(d\ge Z_1'),
\qquad |w'(d)|\le1.
\tag{A032.8}
\]
所以
\[
\operatorname{supp}\alpha'\subseteq[1,Z_1'],
\qquad
c'(n)=0\quad(n\le Z_0').
\tag{A032.9}
\]
对 \(n>1\) 仍有精确公式
\[
\boxed{
 c'(n)=
 -\frac{\Lambda_{Z_1'}(n)-\Lambda_{Z_0'}(n)}{D'}.
}
\tag{A032.10}
\]
特别地，对素数 \(p\ge Z_1'\)，
\[
\boxed{c'(p)=-1.}
\tag{A032.11}
\]

变量方向如下。

- \(\alpha'*\log\)：短变量来自 \(\alpha'\)，长度 \(L\le Z_1'\)，长变量只有 log 权，按 A009 用 Abel/partial summation 化到 Irving Type I。
- \(-\alpha'*\mathbf1*\Lambda_{\le R'}\)：把 \(d\) 与低 \(\Lambda\) 变量合并成短变量，长度 \(L\le Z_1'R'\)，长变量为常数 1；这正是 A009 核过的实际 Type-I 方向。
- \(\Lambda_{\le R'}\)：与父级相比 \(R'\) 并未增大到危险尺度；其低素数/低 prime-power 恢复不比后面的显式账本更难。
- \(c'*\Lambda_{>R'}\)：唯一剩余的 genuine Type-II/covariance 项。其 \(c'\) 因子必大于 \(Z_0'\)，\(\Lambda\) 因子必大于 \(R'\)。

因此旧 short-\(c\) 最低区间不是被丢弃，而是通过 \(\alpha'\) 的改变精确转移到了前两项；下节逐项给出其成本。

## 3. Type I：完整长度与固定幂余量

A009 的 pointwise/全模数恢复后 Type-I 形式是
\[
\sum_{q\asymp Q}|W_{Nh,q}|
\ll \bigl(P+Q^{3/2}L\bigr)N^{o(1)},
\qquad Q=N^{1/2}.
\tag{A032.12}
\]

### 3.1 第一 Type-I 项

\[
L\le Z_1'=N^{1/8-3\eta/4}.
\]
所以
\[
Q^{3/2}L
\le N^{3/4+1/8-3\eta/4}
=N^{7/8-3\eta/4}.
\tag{A032.13}
\]
与目标 \(N^{1-\eta}\) 比较，指数余量为
\[
(1-\eta)-(7/8-3\eta/4)
=\frac18-\frac\eta4>0.
\tag{A032.14}
\]

### 3.2 第二 Type-I 项

由 \(z_1'=r'\)，
\[
L\le Z_1'R'
=N^{1/4-3\eta/2}.
\tag{A032.15}
\]
故
\[
Q^{3/2}L
\le N^{1-3\eta/2}.
\tag{A032.16}
\]
这比 \(N^{1-\eta}\) 额外省
\[
\boxed{N^{-\eta/2}}.
\tag{A032.17}
\]

另外 \(P=N^\beta\), \(\beta<7/12\)，仍远低于 \(N^{1-\eta}\)。因此新 plateau 所吸收的低 short-\(c\) 区间已经被完整计价到一个仍有固定幂 saving 的 Type-I family 中。

在最坏端点 \(\eta=1/60\) 时
\[
z_0'=\frac{13}{120},
\qquad z_1'=r'=\frac9{80},
\qquad z_1'+r'=\frac9{40},
\]
于是最大 Type-I 恢复指数是
\[
\frac34+\frac9{40}=\frac{39}{40},
\]
而目标是 \(59/60\)；额外指数余量正好
\[
\frac{59}{60}-\frac{39}{40}=\frac1{120}.
\tag{A032.18}
\]

## 4. Type-II ratio geometry 没有被破坏，反而更宽

新 covariance 项的 short 因子无论是 \(c'\) 还是 genuine prime，都至少满足
\[
U>Z_0'=N^{1/8-\eta}.
\tag{A032.19}
\]
而
\[
H=N^{\beta-1/2},\qquad \beta<7/12.
\]
所以在固定紧集上
\[
\frac UH
\gg N^{z_0'-1/12-o(1)}
=N^{1/24-\eta-o(1)}.
\tag{A032.20}
\]
因为 \(\eta\le1/60<1/48\)，
\[
1/24-\eta\ge \eta+\left(1/24-2\eta\right)
\ge\eta+1/120.
\tag{A032.21}
\]
故原 Route445 所需的 \(U/H\gg N^\eta\) 不但保留，而且最坏仍多出 \(N^{1/120-o(1)}\) 的幂缓冲。

同理 \(UV\asymp P\) 给
\[
\frac VQ
\ll N^{1/12-z_0'+o(1)}
=N^{-(1/24-\eta)+o(1)},
\tag{A032.22}
\]
也比原先要求的 \(N^{-\eta}\) 更强。

因此 A010 在 good moduli 上把 residue-ratio collision 提升为真实整数等式所需的 \(|h|<u\) 与紧 cell 几何没有恶化。这里没有使用 A005 的错误射线替换，也没有把 A006 的条件性权重结论当成真实物理恢复。

## 5. proper prime powers：short 与 long 两方向

### 5.1 short \(\Lambda\) proper powers

A010 给出的全 \(q/h\) 恢复误差是
\[
E_{\rm short\ pp}
\ll NR^{-1/4}N^{o(1)}.
\tag{A032.23}
\]
换成 \(R'\) 后
\[
E_{\rm short\ pp}
\ll N^{1-r'/4+o(1)}.
\]
要小于 \(N^{1-\eta}\) 只需 \(r'/4\ge\eta\)。实际
\[
\frac{r'}4-\eta
=\frac1{32}-\frac{3}{16}\eta-\eta
=\frac1{32}-\frac{19}{16}\eta.
\tag{A032.24}
\]
在 \(0<\eta\le1/60\) 上最小值出现在端点，等于
\[
\boxed{\frac{11}{960}}.
\tag{A032.25}
\]
所以 short proper-power 删除仍有统一固定正幂余量。

### 5.2 long \(\Lambda\) proper powers

A010 的 long-side 恢复
\[
E_{\rm long\ pp}\ll QP^{3/4}N^{o(1)}
\le N^{15/16+o(1)}
\tag{A032.26}
\]
不依赖这里的 \(R\) 下端点，仍原样成立。即使按最宽目标 \(N^{59/60}\) 比较，也有
\[
\frac{59}{60}-\frac{15}{16}=\frac{11}{240}
\tag{A032.27}
\]
的固定幂余量。

bad target-gcd 删除 \(N^{23/24+o(1)}\) 也保持不变，并比 \(N^{59/60}\) 低 \(1/40\) 个指数。

## 6. 到底减少了多少 short-c 支撑

旧 Route445 只有
\[
c(n)=0\qquad(n\le N^{1/12+\eta}).
\]
新 family 则有
\[
c'(n)=0\qquad(n\le N^{1/8-\eta}).
\]
因此 covariance 项的最低可能 short-\(c\) 指数从
\[
\frac1{12}+\eta
\]
抬到
\[
\frac18-\eta.
\]
两者差
\[
\boxed{
\Delta=\frac1{24}-2\eta\ge\frac1{120}.}
\tag{A032.28}
\]

也就是说，至少整段
\[
N^{1/12+\eta}<u\le N^{1/8-\eta}
\tag{A032.29}
\]
不再出现于 short-\(c\) reciprocal covariance。这个区间在 \(\eta=1/60\) 时就是
\[
N^{1/10}<u\le N^{13/120},
\]
宽度为 \(N^{1/120}\) 的指数区间；对更小 \(\eta\) 抬高更明显。

这正是本调整的实质收益。

## 7. 残余主质量：没有虚报 logarithmic 改善

缩窄 taper 窗口的代价必须显式支付。对新系数，Route445 §5 的同一 Barban–Vehov 展开给
\[
\sum_{M<n\le2M}c'(n)^2
=
\frac{M}{D'}
+O\!\left(\frac{M+Z_1'^2}{D'^2}\right).
\tag{A032.30}
\]
由于
\[
D'=\frac\eta4\log N,
\]
主项成为
\[
\boxed{
\frac{4M}{\eta\log N},
}
\tag{A032.31}
\]
而误差常数相应放大为 \(O((M+Z_1'^2)/(\eta^2\log^2N))\) 的固定倍数。相比原 Route445 的 \(D=\eta\log N\)，这是固定因子 4 的恶化，不是新的幂损失或对数损失。

在 prime-short / long-\(c\) 方向，Route445 §5 用来吸收 counting error 的固定幂条件也仍然成立。因为 \(V\ge P^{1/2}\)、\(\beta>9/16\)，而
\[
2z_1'=\frac14-\frac{3\eta}{2},
\]
所以
\[
\frac\beta2-2z_1'
\ge \frac9{32}-\frac14+\frac{3\eta}{2}
=\frac1{32}+\frac{3\eta}{2}>0.
\tag{A032.32}
\]
因此在这个方向 \(Z_1'^2/D'^2\) 仍被 \(V/D'\) 以固定幂吸收，没有新造出一个 long-side counting-error 障碍。

更重要的是 A018 的素数障碍完全保留：对所有 \(p\ge Z_1'\)，仍有 \(c'(p)=-1\)。所以任意足够长的未加权 dyadic 区间仍有
\[
\sum |c'(n)|^2\gg M/\log N.
\tag{A032.33}
\]
本任务因此**没有**得到 long-\(c\) 二次矩的新 logarithmic saving；它只通过改变 exact identity 中 \(\alpha'\) 与 \(R'\) 的分工，减少 short-\(c\) 的支撑。

最低新 boundary cell 仍有精确式。因为 \(Z_1'/Z_0'=N^{\eta/4}>2\) 对充分大 \(N\)，若
\[
Z_0'<n\le2Z_0',
\]
则
\[
\boxed{
 c'(n)=\mu(n)\frac{\log(n/Z_0')}{D'},
 \qquad
 |c'(n)|\le\frac{4\log2}{\eta\log N}.
}
\tag{A032.34}
\]
所以 boundary raw square mass 仍是 \(O(U/\log^2N)\)（常数依赖 \(\eta\)）。但 Route445 §7 的 ratio-energy + prime-square norm 仍会把这个额外 log 消耗掉；本调整没有把那一项错误标为已闭合。

因此“残余主质量”的准确账本是：

- 支撑下端被固定正幂抬高；
- surviving c 的裸二次矩阶仍为 \(M/\log N\)，主常数固定变大；
- short-c signed ratio/covariance 仍 OPEN，只是它现在从更高的 \(U\) 开始。

## 8. 一般可行域与局部上限

上述具体选择来自一个简单的可行域。令 \(\sigma>0\) 表示希望在第二 Type-I 项中额外保留的指数 slack，令 \(\delta>0\) 为 taper 的指数宽度，取
\[
z_1=r=\frac{1/4-\eta-\sigma}{2},
\qquad
z_0=z_1-\delta.
\tag{A032.34}
\]
则
\[
z_1+r=\frac14-\eta-\sigma,
\]
所以第二 Type-I 恢复是 \(N^{1-\eta-\sigma+o(1)}\)。要至少保留原来的 \(U/H\gg N^\eta\)，充分条件是
\[
z_0\ge\frac1{12}+\eta,
\]
即
\[
\boxed{
\delta+\frac\sigma2
\le
\frac1{24}-\frac{3\eta}{2}.
}
\tag{A032.35}
\]
short proper-power 删除还要求
\[
r>4\eta,
\]
即
\[
\boxed{
\sigma<\frac14-9\eta.
}
\tag{A032.36}
\]
对 \(\eta\le1/60\) 这两个区域有很大交集。

本题的具体选择正是
\[
\sigma=\frac\eta2,
\qquad
\delta=\frac\eta4,
\tag{A032.37}
\]
从而得到 (A032.1)。它不是极限选择，而是故意留出可见的 Type-I 与 proper-power 余量。

还有一个有用的局部不可能性。若继续要求同一 architecture 中

1. \(R\ge Z_1\)；
2. 最大 Type-I product 满足 \(Z_1R\le N^{1/4-\eta}\)；
3. taper 有正宽度 \(Z_0<Z_1\)，

那么
\[
2z_1\le z_1+r\le\frac14-\eta,
\]
故
\[
\boxed{
 z_0<z_1\le\frac18-\frac\eta2.
}
\tag{A032.38}
\]
所以在不改变这三条结构约束的前提下，plateau 不可能被推到 \(N^{1/8-\eta/2}\) 以上。我们的
\[
z_0'=1/8-\eta
\]
距离这个结构上限只有 \(\eta/2\) 个指数，同时保留 \(D'=(\eta/4)\log N\) 与 \(\eta/2\) 的 Type-I slack，是一个比较稳健的折中。

## 9. 与已知修正及未闭合项的关系

本题只使用：

- Route445 §3 的 exact modified Vaughan identity 与 §5/§7 的系数公式、Barban–Vehov 二次矩账本；
- A009 已审过的真实 Irving Type-I 方向：short coefficient bounded，long coefficient =1，log/smooth 长权用 Abel–Stieltjes/partial summation；
- A010 已审过的 bad-gcd、ratio lifting 与 proper-prime-power 删除；
- A018 的 prime floor \(c(p)=-1\) no-go。

没有使用以下目前不可靠或未接物理权重的支线来制造结论：A005 的另一条射线 BV、A006 的条件性最低层、A007 未完整核验的 Graham 原文、A012 被误读为任意短区间自身长度的估计。

因此本结果的实际作用很窄但真实：它给 Route445 一个更靠近结构极限的 asymmetrical three-scale retuning，把至少 \(N^{1/120}\) 指数宽度的最低 short-\(c\) 区间从 covariance 中移走，同时保住所有已审 harmless terms 的固定幂余量。

## 10. 剩余最小命题

新 family 之后仍需处理
\[
U\ge N^{1/8-\eta}
\]
开始的真实 short-\(c\) signed reciprocal covariance，尤其是 Barban–Vehov counting error 不能直接吸收的中间 short range。A032 没有发现 norm-only 方法的新 log saving；A018 也说明只靠继续优化 normalized taper 不能降低高区间的 prime floor。

最小后继命题应针对**新下端 \(U\ge N^{1/8-\eta}\)** 的 signed ratio energy / reciprocal covariance，而不是再做一次同类 taper 形状优化。
