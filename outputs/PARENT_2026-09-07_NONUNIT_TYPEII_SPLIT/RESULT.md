# U26 — 非单位 Type-II 的 residual-gcd 分层

日期：2026-09-07。状态：**proved split and reduction; the common \(QP^{11/12}\) term remains open**。

## 1. 分层

在 centered packet 的 active 条件 \(\pi\nmid Nh\) 下，令
\[
 g=(Nh,r),\qquad q=r\pi,\qquad q'=q/g=(r/g)\pi,\qquad A'=Nh/g.
\]
则 \((A',q')=1\)，并且
\[
 e_q(Nh\,\overline{mn})=e_{q'}(A'\,\overline{mn})
\]
对 \((mn,q)=1\) 成立。取
\[
 D=H^{5/4}=N^{\frac54(\beta-1/2)}.
\]
把 \(g\le D\) 称为小 residual-gcd 层，把 \(g>D\) 称为大 residual-gcd 尾部。

## 2. 大 residual-gcd 尾部的直接界

对固定 \(h\ne0\)，除数计数给出
\[
 \#\{r\asymp R:(Nh,r)\ge D\}
 \ll \sum_{\substack{d\mid Nh\\d\ge D}}(R/d+1)
 \ll (R/D)N^{o(1)}.
\]
再乘 giant-prime 数 \(G\)、Type-II 块的绝对质量 \(P\)，并使用
\(H^{-1}\sum_h w(|h|/H)\ll1\)，得到 q-相位尾部
\[
 T_{II,\,g>D}^{(q)}
 \ll \frac{QP}{D}N^{o(1)}
 =N^{\frac98-\frac\beta4+o(1)}. \tag{U26.1}
\]
在 \(9/16<\beta<7/12\) 上，指数至多 \(63/64\)，所以该尾部有固定幂余量。补偿相位含因子 \((\pi-1)^{-1}\)，其全体绝对值仍为
\[
 T_{II}^{(r\text{-comp})}\ll RP=N^{3\beta-1+o(1)}. \tag{U26.2}
\]

## 3. 小 residual-gcd 层的约化模数

若 \(g\le D\)，则
\[
 q'=q/g\asymp Q/g\ge Q/D.
\]
在整个条带中
\[
 \frac QD=N^{9/8-5\beta/4}
 \ge N^{2\beta/3}=P^{2/3}, \tag{U26.3}
\]
其中端点 \(\beta=7/12\) 仍有正的指数余量。因而 Heath–Brown Type-II 长度 \(M_0,N_0\le P^{2/3}\) 满足 \(M_0,N_0\le q'\)。

在 U23 已声明的 Heath–Brown 系数界与单位筛选处理下，对固定 \(g\)，把原系数乘上 \(\mathbf 1_{(mn,q)=1}\)，并将 \(h\)-权重作三角求和；Baker Lemma 11 可直接应用于模数 \(q'\asymp Q/g\)，因为它允许一般复合模数并取 \(\max_{(a,q')=1}\)。因此
\[
 T_{II,g}^{(q)}
 \ll (Q/g)^{9/8}P^{3/4}+(Q/g)P^{11/12}
 \quad(N^{o(1)}). \tag{U26.4}
\]
对 \(1\le g\le D\) 求和时，第一项的 \(g^{-9/8}\) 可求和，第二项只损失 \(\sum_{g\le D}g^{-1}\ll\log N\)。故
\[
 T_{II,\,g\le D}^{(q)}
 \ll Q^{9/8}P^{3/4}+QP^{11/12}\,N^{o(1)}. \tag{U26.5}
\]
这里没有把不同 \(g\) 的 signs 当作相消使用；(U26.5) 是保守的三角聚合，所以不会制造虚假的 fixed-target cancellation。

## 4. 新的非单位 Type-II 账本

结合 (U26.1)、(U26.2)、(U26.5)，centered packet 的所有非单位 residual-gcd Type-II 层均被压缩到
\[
 Q^{9/8}P^{3/4}+QP^{11/12}+RP,
\]
其中第一项与 \(RP\) 次临界，唯一仍超临界的项是
\[
 \boxed{QP^{11/12}=N^{1/2+11\beta/12+o(1)}}.
\]
这与 U23 的单位层瓶颈完全一致；非单位 \(h\) 并未引入新的更坏指数。

## 5. 结论

U26 严格关闭了大 residual-gcd 尾部，并把小 residual-gcd 非单位 Type-II 约化到同一个 Baker 项。要继续推进，仍需保留 \(q=r\pi\)、\(h\)、补偿 signs 的 signed-energy 估计，将 \(QP^{11/12}\) 再削减固定幂。二元哥德巴赫猜想仍为 **OPEN**。


