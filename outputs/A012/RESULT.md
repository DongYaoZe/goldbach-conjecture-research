# A012 — 单位投影 Davenport 与 taper 平均审计

交付状态：FINAL

数学状态：PASS WITH QUALIFICATION。

Route444 §10 的 q-uniform additive estimate 在任务包规定的固定正幂长度范围内成立；Route445 §8 的 logarithmic taper averaging 也成立。对任意非平方自由 q、甚至 q 含任意高素数幂都没有额外障碍。唯一需要收紧的地方是“interval/BV version”的表述：由前缀界直接得到的是按右端点/环境尺度计的区间界，以及固定 polylog 总变差的 Abel-summation 版本；不能仅靠端点相减宣称任意极短区间都以其自身长度作为主尺度。

本结果仍然只控制 additive Fourier tests，不把它转换为 reciprocal covariance；这与任务包的停损边界一致。

## 1. 外部输入：Davenport 的普通 Möbius additive estimate

本题不重证 Davenport。使用的外部输入是：对每个固定 B>0，

\[
\sup_{\theta\in\mathbb R}
\left|\sum_{n\le Y}\mu(n)e(\theta n)\right|
\ll_B Y(\log Y)^{-B},
\]

对 Y 足够大成立，且对实数 \(\theta\) 一致；允许隐常数对 B 无效。

PRIMARY_SOURCE_MAP 指向的 Tao 2021 研究说明明确回顾 Davenport 1937 的这一形式：对任意 A>0 有均匀于 \(\alpha\in\mathbb R\) 的 \(\mathbb E_{n\in[N]}\mu(n)e(-\alpha n)\ll_A(\log N)^{-A}\)。本审计只把这一经典结果作为外部输入。

当 \(N^\delta\le Y\le N^C\) 且 \(\delta>0\) 固定时，\(\log Y\asymp_{\delta,C}\log N\)，故可统一改写成

\[
\sup_\theta\left|\sum_{n\le Y}\mu(n)e(\theta n)\right|
\ll_{B,\delta,C}Y(\log N)^{-B}.
\tag{D}
\]

这正是下面需要的 ambient-N 版本。

## 2. 单位投影 semigroup 恒等式：完全正确，q 不必平方自由

令

\[
\mathcal S(q)=\{d\ge1: p\mid d\Rightarrow p\mid q\},
\]

即由 q 的不同素因子生成的乘法 semigroup，允许任意非负素数幂。则精确有

\[
\boxed{
\mu(n)1_{(n,q)=1}
=
\sum_{\substack{d\mid n\\ d\in\mathcal S(q)}}\mu(n/d).
}
\tag{1}
\]

最短证明是逐素数看 Dirichlet 卷积 \(\mu*1_{\mathcal S(q)}\) 的局部因子。

- 若 \(p\nmid q\)，\(1_{\mathcal S(q)}\) 在 p-adic 指数上只有 0 次项，局部因子仍是 \(1-p^{-s}\)，即 Möbius 局部因子。
- 若 \(p\mid q\)，\(1_{\mathcal S(q)}\) 的局部级数为 \((1-p^{-s})^{-1}\)，与 \(\mu\) 的 \(1-p^{-s}\) 相消，局部因子变成 1。

所以右边在含任意 q-素因子的 n 上为 0，在 \((n,q)=1\) 时等于 \(\mu(n)\)。q 中每个素数出现一次还是高次幂完全无关，因此 (1) 对非平方自由 q 同样成立。

把 (1) 代入 additive sum 并换序，得到

\[
\sum_{\substack{n\le X\\(n,q)=1}}\mu(n)e(\alpha n)
=
\sum_{\substack{d\in\mathcal S(q)\\d\le X}}
\sum_{m\le X/d}\mu(m)e(\alpha dm).
\tag{2}
\]

这里相位变成 \(\alpha d\)，而 Davenport 对频率完全一致，所以没有频率损失。

## 3. harmonic Euler product：Route444 的界成立

有

\[
\sum_{d\in\mathcal S(q)}\frac1d
=
\prod_{p\mid q}(1-p^{-1})^{-1}.
\tag{3}
\]

若 \(q\le N^C\)，把 q 的素因子按 \(p\le L:=\log N\) 与 \(p>L\) 分开。

对小素数，粗略但足够的望远镜上界为

\[
\prod_{\substack{p\mid q\\p\le L}}(1-p^{-1})^{-1}
\le
\prod_{2\le j\le\lfloor L\rfloor}(1-j^{-1})^{-1}
\asymp L.
\]

对大素数，个数至多

\[
\omega_{>L}(q)\le \frac{\log q}{\log L}
\ll_C\frac{\log N}{\log\log N}.
\]

且 \(\log(1-p^{-1})^{-1}\ll1/p\le1/L\)，故大素数部分为 \(\exp(O_C(1/\log\log N))=O_C(1)\)。因此

\[
\boxed{
\prod_{p\mid q}(1-p^{-1})^{-1}\ll_C\log N.
}
\tag{4}
\]

这比真正的最优量级要粗，但对当前 logarithmic bookkeeping 足够。

## 4. square-root Euler-product 尾：Route444 的处理也成立

对 \(d>X^{1/2}\)，

\[
\frac1d\le X^{-1/4}d^{-1/2},
\]

所以

\[
\sum_{\substack{d\in\mathcal S(q)\\d>X^{1/2}}}\frac1d
\le
X^{-1/4}
\prod_{p\mid q}(1-p^{-1/2})^{-1}.
\tag{5}
\]

仍取 \(L=\log N\)。对 \(p\le L\)，用

\[
\log(1-p^{-1/2})^{-1}\ll p^{-1/2}+p^{-1}
\]

并粗略求和到所有整数，可得总对数 \(O(\sqrt L)\)。对 \(p>L\)，素因子个数至多 \(O_C(\log N/\log\log N)\)，每个对数因子 \(O(L^{-1/2})\)，总计仍为 \(O_C(\sqrt{\log N})\)。故

\[
\boxed{
\prod_{p\mid q}(1-p^{-1/2})^{-1}
\le \exp(O_C(\sqrt{\log N}))=N^{o(1)}.
}
\tag{6}
\]

在 (2) 的大 d 部分对内和取平凡界 \(X/d\)，得到

\[
\ll X^{3/4}N^{o(1)}.
\tag{7}
\]

若 \(X\ge N^\delta\)，则

\[
X^{3/4}N^{o(1)}
= X\,N^{-\delta/4+o(1)}
\ll_{B,\delta}X(\log N)^{-B}
\]

对任意固定 B 成立。

而 \(d\le X^{1/2}\) 时 \(Y=X/d\ge X^{1/2}\ge N^{\delta/2}\)，可用 (D)，并由 (4) 求和。于是对每个固定 A,C,\delta>0，

\[
\boxed{
\sup_{\alpha\in\mathbb R}
\left|
\sum_{\substack{n\le X\\(n,q)=1}}
\mu(n)e(\alpha n)
\right|
\ll_{A,C,\delta}X(\log N)^{-A}
}
\tag{8}
\]

统一于 \(N^\delta\le X\le N^C\) 与 \(q\le N^C\)。这一步完全闭合。

## 5. b_Z 的 truncated convolution：展开、端点与 k 求和均正确

按 Route444 的定义

\[
b_Z(m)=((\mu 1_{>Z})*\mathbf1)(m)
=
\sum_{\substack{d\mid m\\d>Z}}\mu(d).
\]

于是

\[
\sum_{\substack{m\le M\\(m,q)=1}}b_Z(m)e(\alpha m)
=
\sum_{\substack{k\le M/Z\\(k,q)=1}}
\sum_{\substack{Z<d\le M/k\\(d,q)=1}}
\mu(d)e(\alpha kd).
\tag{9}
\]

这里没有遗漏单位条件，因为

\[
(kd,q)=1\iff(k,q)=1\text{ 且 }(d,q)=1
\]

对任意整数 q 都成立。

现在固定 \(Z=N^\zeta\)，其中 \(\zeta>0\) 固定，且 \(Z<M\le N^C\)。对每个 \(k\le M/Z\)，两个 prefix 端点

\[
X_1=M/k,\qquad X_0=Z
\]

都满足

\[
N^\zeta\le X_i\le N^C.
\]

因此在 (8) 中统一取 \(\delta=\zeta\)，相位频率取 \(k\alpha\)，可得内区间

\[
\sum_{\substack{Z<d\le M/k\\(d,q)=1}}\mu(d)e(\alpha kd)
\ll_{B,\zeta,C}
\left(\frac Mk+Z\right)(\log N)^{-B}.
\tag{10}
\]

再求 k：

\[
\sum_{k\le M/Z}\left(\frac Mk+Z\right)
\ll_C M\log N+M
\ll_C M\log N.
\tag{11}
\]

所以只要在 Davenport/投影估计中请求 \(B=A+2\)（实际上 A+1 加一点余量就够），就得到

\[
\boxed{
\sup_{\alpha\in\mathbb R}
\left|
\sum_{\substack{m\le M\\(m,q)=1}}b_Z(m)e(\alpha m)
\right|
\ll_{A,\zeta,C}M(\log N)^{-A}.
}
\tag{12}
\]

因此 Route444 的 (17) 正确。

量词上应写得最干净一些：给定固定 \(A>0\)、\(\zeta>0\)、\(C>0\)，对充分大的 N，(12) 统一于

\[
Z=N^\zeta<M\le N^C,\qquad q\le N^C,\qquad \alpha\in\mathbb R.
\]

原文在开头另列一个自由 \(\delta\) 没有必要；证明里实际直接取 \(\delta=\zeta\)。这只是量词整理，不是漏洞。

## 6. taper 恒等式：包括 n=1 与端点都精确成立

任务包给定

\[
D=\log(Z_1/Z_0),
\]

\[
\alpha(d)=\mu(d)
\frac{\log(Z_1/d)_+-\log(Z_0/d)_+}{D},
\qquad
c=(\mu-\alpha)*\mathbf1.
\]

定义

\[
b_t=(\mu 1_{>t})*\mathbf1.
\]

首先

\[
\frac{\alpha(d)}{\mu(d)}
=
\frac1D\int_{Z_0}^{Z_1}1_{d\le t}\frac{dt}{t}
\]

（若 \(\mu(d)=0\)，两边乘回 \(\mu(d)\) 理解即可）。分三种情形 \(d\le Z_0\)、\(Z_0<d\le Z_1\)、\(d>Z_1\) 即与给定的正部对数公式逐项一致。

故

\[
\mu(d)-\alpha(d)
=
\frac1D\int_{Z_0}^{Z_1}\mu(d)1_{d>t}\frac{dt}{t}.
\tag{13}
\]

对固定 n，约数个数有限，可以无条件换序：

\[
\begin{aligned}
c(n)
&=\sum_{d\mid n}(\mu(d)-\alpha(d))\\
&=\frac1D\int_{Z_0}^{Z_1}
\sum_{\substack{d\mid n\\d>t}}\mu(d)\frac{dt}{t}\\
&=\boxed{\frac1D\int_{Z_0}^{Z_1}b_t(n)\frac{dt}{t}}.
\end{aligned}
\tag{14}
\]

两个边界检查都通过：

1. \(n=1\)。因为 \(Z_0>1\)（渐近区间 N>1），有 \(\alpha(1)=\mu(1)=1\)，故 \(c(1)=0\)；同时对所有 \(t\ge Z_0>1\)，\(b_t(1)=0\)。所以 (14) 在 n=1 也成立，不需要例外项。
2. 若 \(t\ge M\)，则对每个 \(m\le M\) 的任意约数都有 \(d\le m\le M\le t\)，因此 \(b_t(m)=0\)。故 prefix additive sum 的 integrand 在 \(t\ge M\) 部分确实恒为零。

## 7. taper 平均的 t-uniform Davenport：可以直接统一闭合

Route445 不能仅靠一句“Route444 的隐常数在 fixed power window 内统一”而不解释，因为 Route444 的陈述把 \(Z=N^\zeta\) 看成固定指数。

不过这里无需任何“隐常数随 \(\zeta\) 连续”的额外假设；直接把 Route444 的证明统一重跑即可。

本题

\[
Z_0=N^{1/12+\eta},\qquad
Z_1=N^{1/12+2\eta},
\qquad 0<\eta\le1/60.
\]

对任意

\[
t\in[Z_0,Z_1],\qquad t<M,
\]

在 b_t 的 truncated convolution 中所有 Davenport prefix 端点均至少为

\[
t\ge Z_0=N^{1/12+\eta}.
\]

所以统一在 (8) 中取

\[
\delta_0=1/12+\eta>0.
\]

同一个证明给出，对每个固定 A,C>0，

\[
\sup_{\xi\in\mathbb R}
\left|
\sum_{\substack{m\le M\\(m,q)=1}}b_t(m)e(\xi m)
\right|
\ll_{A,\eta,C}M(\log N)^{-A}
\tag{15}
\]

统一于

\[
Z_0\le t<M\le N^C,\qquad q\le N^C.
\]

当 \(t\ge M\) 时左边为 0，因此 (15) 实际统一于整个 \([Z_0,Z_1]\)。

单位投影与 taper 积分的交换也是精确的，因为 \(1_{(m,q)=1}\) 与 t 无关，且 m-sum 有限：

\[
\sum_{\substack{m\le M\\(m,q)=1}}c(m)e(\xi m)
=
\frac1D\int_{Z_0}^{Z_1}
\sum_{\substack{m\le M\\(m,q)=1}}b_t(m)e(\xi m)
\frac{dt}{t}.
\tag{16}
\]

由于

\[
\frac1D\int_{Z_0}^{Z_1}\frac{dt}{t}=1,
\]

(15) 平均后没有任何额外 logarithmic loss：

\[
\boxed{
\sup_{\xi\in\mathbb R}
\left|
\sum_{\substack{m\le M\\(m,q)=1}}c(m)e(\xi m)
\right|
\ll_{A,\eta,C}M(\log N)^{-A}
}
\tag{17}
\]

统一于

\[
M\ge Z_0,\qquad M,q\le N^C.
\]

当 \(M=Z_0\) 时也没有边界问题：事实上 \(c(m)=0\) 对 \(m\le Z_0\)，所以左边直接为 0。

因此 Route445 的 (23) 成立。

## 8. interval 与 bounded-variation 版本：成立，但必须明确尺度

由 (12) 或 (17) 的 prefix estimate，端点相减立即给出例如

\[
\sum_{L<m\le U} a(m)e(\xi m)
\ll_{A,*} U(\log N)^{-A},
\tag{18}
\]

其中 \(a=b_Z\) 或 c，且若 \(L<Z\)（对 c 则 \(L<Z_0\)），低端 prefix 本身为 0 或可按同一 ambient 尺度处理。

若一个额外权函数 g 在相关区间满足

\[
\|g\|_\infty+\operatorname{Var}(g)\ll(\log N)^J
\]

其中 J 固定，则 Abel/partial summation 把 (18) 乘上至多 \((\log N)^J\)；在原 Davenport 输入多请求 J+O(1) 个 logarithmic powers 即仍可得到任意预定的最终 \((\log N)^{-A}\)。所以 fixed-polylog BV 版本没有问题。

但应避免把这句话理解成更强的短区间定理。仅由 prefix subtraction 不能推出对任意很短的 \((L,L+Y]\) 都有

\[
\ll Y(\log N)^{-A}
\]

这样的“以区间长度 Y 为尺度”的估计。当 Y\ll L 时，(18) 只给 ambient/right-endpoint scale。若 Route444/445 后续只用 dyadic、comparable-length 或固定 ambient-scale interval/BV cutoffs，则现有论证完全足够；若将来需要真正短区间长度尺度，则须另加输入。

## 9. 最终判定与对原问题的实际作用

### 已闭合

- semigroup 单位投影恒等式正确，q 不要求平方自由；q 的素数幂指数不产生新项。
- harmonic Euler product 与 square-root Euler-product tail 均足以在 \(q\le N^C\) 下保持任意固定 logarithmic saving。
- b_Z 的 truncated convolution 是精确的；内端点 \(Z\) 与 \(M/k\) 均处于 Davenport 可用的固定正幂长度；k 求和只耗一个 \(\log N\)，可由源估计任意加大 B 吸收。
- taper 公式 \(c=D^{-1}\int b_t\,dt/t\) 精确，包括 n=1；t>=M 的 integrand 确为 0。
- unit projector 可与 taper 积分交换。
- 不依赖隐常数连续性即可获得 t-uniform estimate；只需统一取最小指数 \(1/12+\eta\)。
- 因归一化 \(D^{-1}dt/t\) 总质量为 1，taper 平均不损失 logarithmic power。

### 限定

“interval/BV follows”应理解为 ambient/right-endpoint scale 的区间界与 fixed-polylog total variation 版本。它不是任意极短区间的 interval-length estimate。

### 未得到、也未声称得到

以上均只是 additive cancellation：

\[
\sum a(m)e(\xi m).
\]

它不控制任务包明确保留为 OPEN 的 reciprocal covariance，例如

\[
e_q(Nh\overline{pm}).
\]

因此 A012 对主问题的作用是：可以把 Route444 的 q-uniform additive estimate 与 Route445 的 logarithmic averaging 作为固定正幂范围内已审过的可靠子引理继续使用；它没有越过当前真正的 reciprocal-covariance 障碍。

## 10. 最小后继任务

若后续文稿确实需要“interval/BV”措辞，最小后继仅是把相关 lemma 的 statement 明确成 ambient-scale 版本（或明确 cutoffs 的 support 长度与所在 dyadic scale 可比）。除非主证明实际需要 \(Y\ll L\) 的短区间长度尺度，否则不需要另开新的解析问题。
