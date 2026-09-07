# A045 RESULT — prime hard level 的完整低阶 shift 类可删除

交付状态：FINAL  
数学状态：PROVED（所选 prime-level / low-order-shift 类）；M2 全局仍 OPEN

## 结论

在 Route429-R 的真实中心化素数采样协方差中，固定一个满足 G1051 假设的 **prime hard level**

\[
d=p,\qquad P=p^{\beta+o(1)},\qquad H=p^{2\beta-1+o(1)},
\qquad \frac47<\beta<\frac7{12},
\]

并保留真实物理向量

\[
c_{h,p_1}=a_hb(p_1),\qquad
E=\|a\|_2^2 B,\qquad B=\sum_{p_1}|b(p_1)|^2,
\]

以及真实第二素数采样多项式

\[
P_2(\rho)=\sum_{p_2\in\mathcal P_2}\rho(p_2),
\qquad n_2=|\mathcal P_2|\ll P/\log P.
\]

定义完整低阶 shift 类

\[
\boxed{
\mathfrak R_{\rm low}(p)
=\{\rho\bmod p:\rho\ne1,\ \operatorname{ord}(\rho)\le p^{1/32}\}.
}
\tag{A045.1}
\]

则该类对 G1051/G995 centered sampling covariance 的全部贡献满足

\[
\boxed{
|\mathcal K_p(\mathfrak R_{\rm low})|
\ll
\frac{pE}{(\log P)^2}\,
 p^{-1/16+o(1)}(\log P)^{O(1)}.
}
\tag{A045.2}
\]

因此在每个 compact strict M2 cell 上，该完整 shift 类具有固定幂余量；它吸收任何已经声明的固定 polylogarithmic cell/lift/restoration budget。故 **prime hard level 上所有非主、乘法阶至多 \(p^{1/32}\) 的 shifts 可以整体删除**。

这个结论不假设 `a_h` 在整个 h 区间平坦，也不要求 h-mask 占正比例。只使用最弱的

\[
\|a\|_\infty^2\le \|a\|_2^2.
\tag{A045.3}
\]

所以 G867/G868 允许的真实稀疏 `(h,s)=1` / endpoint mask 不破坏本类别删除。

更一般地，若某个非主 shift 子集 `R(p)` 的基数满足

\[
|R(p)|\le p^{\mu+o(1)},
\]

同一论证给出相对于 full-second-log target 的幂指数

\[
\boxed{
\mu+\frac92\beta-\frac{11}{4}.
}
\tag{A045.4}
\]

因此 cellwise 只需

\[
\mu<\frac{11}{4}-\frac92\beta;
\tag{A045.5}
\]

在整个 M2 strip 上统一而言，任意基数 `p^{1/8-epsilon}` 的 shift 类都可由同一 fixed-shift FSX 输入整体恢复。A045 选择 `ord(rho)<=p^{1/32}` 是一个无需 epsilon 记号、留有清晰余量的自然完整类。

## 1. 真正使用的 centered covariance 公式

G1051 在 prime hard level 上证明

\[
\mathcal K_p
=\frac{\sqrt p}{p-1}
\sum_{\rho\ne1}Q(\rho)T(\rho),
\tag{A045.6}
\]

其中

\[
Q(\rho)=\frac{\tau(\rho)}{\sqrt p}P_2(\rho),
\qquad |Q(\rho)|=|P_2(\rho)|
\quad(\rho\ne1),
\tag{A045.7}
\]

而 `T(rho)` 是 G989 的 balanced additive difference spectrum 的乘法 Fourier coefficient。于是对任意 shift 子集 `R`

\[
|\mathcal K_p(R)|
\le p^{-1/2+o(1)}
\sum_{\rho\in R}|P_2(\rho)|\,|T(\rho)|.
\tag{A045.8}
\]

这里第二素数从未被替换成完整剩余类。A045 只用真实采样的最坏界

\[
|P_2(\rho)|\le n_2\ll P/L,
\qquad L=\log P.
\tag{A045.9}
\]

因此没有把一个 fixed-shift saving 直接冒充为全 shift saving；shift 家族的完整基数将在下面明确支付。

## 2. fixed-shift FSX 对实际向量的范数形式

G1051 已核验 Fouvry--Shparlinski--Xi, Rev. Mat. Iberoam. 41 (2025), Theorem 2.7。其 prime-modulus quadrilinear theorem 对任意 pair weights 给出

\[
|Q(\alpha,\beta)|
\le
\|\alpha\|_\infty\|\beta\|_2
LM(KN)^{1/2}p^{o(1)}\Delta_3.
\]

采用 G1051 的合法赋值

\[
K=N=P,\qquad L=M=H,\qquad r=2,
\]

有

\[
\Delta_3\ll H^{-3/4}p^{o(1)}.
\]

真实 determinant 展开中

\[
\alpha_{h,h'}=a_h\overline{a_{h'}},
\]

故

\[
\|\alpha\|_\infty=\|a\|_\infty^2.
\]

prime-pair 权重含 `b(p_1)overline{b(p_1')}` 及单位字符相位，所以其二范数正好按

\[
\|\beta\|_2=B
\]

控制。由此，对每个固定非主 shift，保留实际向量得到

\[
\boxed{
|T(\rho)|
\ll
\|a\|_\infty^2\,B\,H^{5/4}P\,p^{o(1)}.
}
\tag{A045.10}
\]

G1051 打印的 `H^{5/4}P^2/L` 是 `||a||_infty<=1`, `B~P/L` 的特例；A045 不需要把真实向量替换成该特例。

## 3. 完整低阶 shift 计数

模素数 `p` 的乘法字符群是阶 `p-1` 的循环群。对每个 `m|p-1`，恰有 `phi(m)` 个阶恰为 `m` 的字符。因此若 `Y>=1`，

\[
\#\{\rho:\operatorname{ord}(\rho)\le Y\}
\le \sum_{m\le Y}\phi(m)
\le \sum_{m\le Y}m
\ll Y^2.
\tag{A045.11}
\]

取

\[
Y=p^{1/32}
\]

得到

\[
\boxed{
M:=|\mathfrak R_{\rm low}(p)|\ll p^{1/16}.
}
\tag{A045.12}
\]

这是整个类别的真实恢复代价，不隐藏为 `p^{o(1)}`。

## 4. 全部 shifts 求和后的指数账本

将 (A045.9)、(A045.10)、(A045.12) 代入 (A045.8)：

\[
|\mathcal K_p(\mathfrak R_{\rm low})|
\ll
p^{-1/2+o(1)}
M\frac PL
\|a\|_\infty^2 B H^{5/4}P.
\tag{A045.13}
\]

Route429-R 在该 level 的 full-second-log target 是

\[
\frac{pE}{L^2}
=rac{p\|a\|_2^2B}{L^2}.
\tag{A045.14}
\]

故两者之比至多

\[
M
\frac{\|a\|_\infty^2}{\|a\|_2^2}
\frac{H^{5/4}P^2L}{p^{3/2-o(1)}}.
\tag{A045.15}
\]

无需任何 delocalization；由 (A045.3)

\[
\frac{\|a\|_\infty^2}{\|a\|_2^2}\le1.
\]

又

\[
H=p^{2\beta-1+o(1)},\qquad P=p^{\beta+o(1)},
\]

所以不计固定对数时，(A045.15) 的指数为

\[
\frac1{16}
+\frac54(2\beta-1)
+2\beta-rac32
=
\boxed{
\frac1{16}+\frac92\beta-\frac{11}{4}.
}
\tag{A045.16}
\]

形式端点检查：

\[
\beta=\frac47:
\quad
\frac1{16}+\frac92\frac47-\frac{11}{4}
=-\frac{13}{112},
\]

\[
\beta=\frac7{12}:
\quad
\frac1{16}+\frac92\frac7{12}-\frac{11}{4}
=-\frac1{16}.
\tag{A045.17}
\]

故整个 strict strip 上至少留下 `p^{-1/16+o(1)}` 的统一形式端点余量；compact interior 只更好。任意固定 `L^C` 恢复都被该固定幂吞掉。

这与 G1051 的“全 shift 黑箱恢复失败”不矛盾。全 shift 有约 `p` 个字符，而本类只有 `p^{1/16}`；G1051 的 supercritical `p^{2beta-3/4}` 正是把几乎完整 shift family 支付之后产生的代价。

## 5. 首个碰撞类：zero determinant 精确无贡献

G1051 的 fixed-shift determinant 为

\[
hp_1'-h'p_1.
\tag{A045.18}
\]

在继承的 hard geometry `p>C_*HP` 且 `P>>H` 下，G867/G1051 的 injectivity 已证明

\[
h\overline{p_1}\equiv h'\overline{p_1'}\pmod p
\]

对物理支持只能来自

\[
(h,p_1)=(h',p_1').
\tag{A045.19}
\]

因此首个 zero-determinant collision class 就是物理对角。非主乘法字符按标准延拓满足

\[
\rho(0)=0.
\]

所以该对角在每个 `T(rho)` 中 **精确为零**，并不产生一个需要另行恢复的 `E`、`H` 或 shift-cardinality 项。

这一步尤其重要：A045 的 fixed-shift FSX 求和没有偷偷把 determinant=0 的对角塞进一个正上界后再重复支付。

## 6. 外层恢复与适用范围

本结论只声明 G1051 已合法化的 **prime hard-level slice**。在该 slice 上，A045 的每个固定 separated physical cell 都相对于 Route429-R level target 多出固定幂 `p^{-1/16+o(1)}`。G868 已证该固定 packet 的 pre-Poisson tensor/lift/restoration 只需固定 polylogarithmic budget，并要求 descendant family 只恢复一次。因此该固定幂足以支付所继承的合法恢复。

A045 没有：

1. 重新处理 G1045/G1046 已完成的 high-omega 尾；
2. 把 prime-modulus FSX theorem 宣称为一般 rough squarefree `d` theorem；
3. 处理乘法阶大于 `p^{1/32}` 的剩余 shifts；
4. 利用已经在正范数前消耗掉的 Möbius/root-number/Buchstab 符号；
5. 宣称 Route429-R 或 M2 已整体关闭。

特别地，对 general rough squarefree hard level，G1051 指出的 CRT determinant coupling 仍在：若 shift 在多个 prime factors 上非主，剩余局部字符仍共同依赖 `hp'-h'p`，不能自动吸收到两个 pair weights 中。A045 的 prime-level 删除不解决该障碍。

## 7. 对原问题的实际推进

A045 给出了一个此前 G1051 “fixed shift 有节省、all shifts 恢复失败”之间的真实中间定理：

\[
\boxed{
\text{fixed shift FSX saving actually survives一个增长的完整 shift family，}
\operatorname{ord}(\rho)\le p^{1/32}.
}
\]

它甚至对任意真实 `h` mask 成立，不需正密度或 flatness。

定量上，真正的边界不是“只能固定有限个 shift”，而是：对任意 shift 类 `R(p)`，当前逐-shift FSX + 绝对恢复方法在

\[
|R(p)|\le p^{\mu+o(1)},
\qquad
\mu<\frac{11}{4}-\frac92\beta
\tag{A045.20}
\]

时已经足够。最坏 M2 端点允许任意 `mu<1/8`。因此剩余困难可以严格缩小为：理解比 `p^{1/8}` 更大的 shift mass（尤其多数高阶 shifts），或在这些 shifts 上取得 mean-shift / angular cancellation；不必再为低阶小族寻找新的协方差定理。

## 依赖

正向继承且本题未重证：

- G995：真实 shifted-character sampling identity 与 principal shift 的中心化删除；
- G1051：prime-level Gauss-twist determinant factorization、FSX Theorem 2.7 的来源核验与合法 `(P,H,H,P)` 赋值；
- G867/G868：hard-level injectivity、真实 `a_h` mask 可保留、固定 packet 的恢复规则；
- Route437 Wave38 父摘要：high-omega 尾已另行处理，本题不重复。

新证明部分是：(i) 低阶字符完整计数；(ii) 保留 `||a||_infty^2/||a||_2^2` 后的实际向量恢复；(iii) 全类指数阈值 (A045.4)--(A045.5)；(iv) `ord(rho)<=p^{1/32}` 类的统一固定幂删除；(v) zero-determinant collision 在该求和中的精确核对。

## 最终状态

\[
\boxed{
\textbf{PROVED: prime hard level 上 }\operatorname{ord}(\rho)\le p^{1/32}
\textbf{ 的全部非主 shifts 可整体删除。}
}
\]

\[
\boxed{
\textbf{OPEN: larger/high-order shift mass, composite rough levels, Route429-R, M2, binary Goldbach.}
}
\]
