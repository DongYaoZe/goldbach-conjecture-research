# U48 — 交换求和后的全高度 determinant 管

日期：2026-09-07。状态：**proved_scope**（修复 U39/U40/U41 的点态错误，保留其聚合结论）。

## 1. 目标与点态错误的修复

写
\[
 r_1=ga\qquad r_2=gb,qquad (a,b)=1,qquad m=\max(a,b),
\]
以及
\[
 D=bh_1-ah_2.
\]
固定 (X\ge1)，处理 (|D|\le X)。当 (m>H) 时，对固定 ((a,b,D)) 的 h 点质量只有 (O(1+H/m))，不能写成 (O(H/m))。本结果不再作这个点态断言，而是交换 h 斜率与 residual slope 的求和。

## 2. h 变量的 primitive 参数化

写
\[
 h_1=c u_1,qquad h_2=c u_2,qquad (|u_1|,|u_2|)=1,
\]
并令 (k=\max(|u_1|,|u_2|))。符号分别保留。材料 taper
\[
 w(t)=(1+t)^{-s},qquad s>2,
\]
满足
\[
 w(|h_1|/H)w(|h_2|/H)\le w(ck/H).
\tag{1}
\]

按 residual height 的 dyadic block (m\asymp M) 分层。该 block 中 primitive ((a,b)) 与 (g) 先不分开计数。

## 3. 固定 h 斜率后的 residual 计数

固定 primitive signed ((u_1,u_2))、固定 (c)，并令 (j=D/c)。若 (c\nmid D)，没有解；否则
\[
 b u_1-a u_2=j.
\]
对固定 (j)，所有整数解形成步长 ((u_1,u_2)) 的一条直线。由于 (k=\max(|u_1|,|u_2|))，在 (a,b\asymp M) 的 block 内解数为
\[
 O(M/k+1).
\tag{2}
\]
每个 ((a,b)) 对应的 (g) 数为 (O(R/M))。高度 (k) 的 primitive signed ((u_1,u_2)) 数为 (O(k))。因此对固定 (c,j)，三者合计为
\[
 O\!left(R+Rk/M\right).
\tag{3}
\]

### 低 primitive h 高度 (k\le M)

由 (3) 取 (O(R))。对所有 (k\le M) 和 (c\ge1)，用 (1) 及 (j) 的个数 (O(X/c+1))，有
\[
\begin{aligned}
S_{M,\,k\le M}
&\ll R\sum_{k\le M}\sum_{c\ge1}(X/c+1)w(ck/H)\\
&\ll R H\,(X+\log(2H)) .
\end{aligned}
\tag{4}
\]
最后一步用 (\sum_{k\ge1}w(ck/H)\ll H/c)，再对 (c) 求和；(s>2) 使所有尾项收敛。

### 高 primitive h 高度 (k>M)

此时 (3) 用第二项。由 (M>H)（若 (M\le H) 则回到 U47 的点态计数）及 (k>M)，有
\[
\sum_{k>M} \frac{Rk}{M}\,w(ck/H)
\ll R H^s M^{1-s}c^{-s}.
\]
再乘 (X/c+1) 并对 (c) 求和，得到
\[
S_{M,\,k>M}\ll R H^s M^{1-s}(X+1)
\ll R H(X+1).
\tag{5}
\]
这里 (s>2) 是关键；这正是此前点态孤立点错误可由 taper 聚合修复的地方。

对 (O(\log R)) 个 residual height blocks 合并 (4)、(5)，得到
\[
\boxed{
\sum_{\substack{g,a,b,h_1,h_2\\ga,gb\asymp R\\|bh_1-ah_2|\le X}}
 w(|h_1|/H)w(|h_2|/H)
\ll R H (X+\log N)(\log N)^{O(1)} .}
\tag{6}
\]
所有 unit、Omega 与 material mask 只会减少左侧。

## 4. 二次型恢复

两个 distinct giant primes至多给 (G^2) 对，(n)-sum 用平凡界 (P N^{o(1)})。由 (6)
\[
 |\mathcal C_{|D|\le X}|
 \ll P R G^2 H(X+\log N)(\log N)^{O(1)}
 =\frac{PN}{H}(X+\log N)N^{o(1)}.
\tag{7}
\]
代入 U1 外层因子，得到
\[
\begin{aligned}
 |T_{|D|\le X}|
 &\ll \left(\frac P{H^2}|\mathcal C_{|D|\le X}|\right)^{1/2}N^{o(1)}\\
 &\ll N H^{-1/2}(X+\log N)^{1/2}N^{o(1)}.
\end{aligned}
\tag{8}
\]
因此对 (X=H^\alpha)、任意固定 (0\le\alpha<1)，有
\[
 \boxed{|T_{|D|\le H^\alpha}|
 \ll N H^{-(1-\alpha)/2+o(1)}}.
\]
对 (X=H(\log N)^{-C})，同样得到任意固定对数删除。(X=1) 时多出的 ((\log N)^{1/2}) 被 (N^{o(1)}) 吸收。

## 5. 精确范围与剩余核

U46 指出的点态命题 (O(H/m)) 对 (m>H) 仍然是错误的；本结果只证明交换求和后的聚合界 (6)。因此 U39/U40/U41 的**结论**可由新证明恢复，但必须引用 U48，而不能引用旧的逐 slope 计数。

该删除仍只处理 residual determinant 管。与 U43 合并后，可靠剩余核满足
\[
 |bh_1-ah_2|>H(\log N)^{-C},
 \qquad
 |b\pi_2h_1-a\pi_1h_2|>\frac{H^2}{m(\log N)^C},
\]
并且 (m)-height 的孤立点已包含在 U48 的聚合计数中。二元哥德巴赫猜想仍为 OPEN。
