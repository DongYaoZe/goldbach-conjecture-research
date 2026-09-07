# A016 — 保留 q 符号的一次相关展开

交付状态：FINAL

数学状态：**EXACT REDUCTION / OFF-DIAGONAL OPEN**。在一个 fixed-target、fixed atom 上，可以只对 hard variable 做一次 weighted Cauchy，完整保留物理 `q` 的符号以及 `q1,q2,h1,h2,N`。字面 diagonal 完整恢复且远低于预算；剩余问题精确化为一个跨模数 reciprocal-prime 相关核的 aggregate saving。没有把该相关估计重新命名成“已证明”。

## 1. 无歧义符号与 exact physical one-count

固定偶数 `N`，

\[
P=N^\beta,\qquad Q=N^{1/2},\qquad H=P/Q,
\qquad \beta\in K\Subset(9/16,7/12).
\]

本题固定如下符号纪律：

- `r`：物理 residual；
- `\pi`：**物理 modulus 中唯一的 giant prime**；
- `q=r\pi\asymp Q`：真实物理模数；
- `n\asymp P`：hard prime / von-Mangoldt running variable；
- `\rho`：若后继任务再对 hard variable `\Lambda(n)` 做 Vaughan 展开，任何新出现的 prime factor 一律记作 `\rho`。**`\rho` 绝不参与 `q=r\pi` 的 physical one-count。** 本题不再实际打开 Vaughan。

令 `\mathscr P_{\rm phys}(N)` 是 fixed atom 中已经执行 deterministic one-count 后允许的物理状态 `(r,\pi)` 集合。G923/G981 的几何给出 `\pi>r` 一个固定幂，因此在该物理状态类中 `(r,\pi)\mapsto q=r\pi` 保持 one-count；不存在把同一个物理 copy 重新按 `q` 多计的问题。

把该 fixed atom 上 one-copy separation 后除 `c_h` 之外的**真实**物理系数记成

\[
\omega_{h,N}(r,\pi),
\]

其中包括 residual Möbius、Poisson/local/gcd/one-count 等本 atom 真实数据。定义其对真实模数的 exact push-forward

\[
\boxed{
\mathcal Q_{\rm phys}(N)
 :=\{r\pi:(r,\pi)\in\mathscr P_{\rm phys}(N)\},
}
\]

\[
\boxed{
b_{q,h}(N)
 :=\sum_{\substack{(r,\pi)\in\mathscr P_{\rm phys}(N)\\r\pi=q}}
 \omega_{h,N}(r,\pi).
}
\tag{1}
\]

由于 one-count 与 giant-prime 唯一性，(1) 对每个物理 `q` 至多有一个物理状态贡献。这里故意写 `b_{q,h}` 而不是 favorable 的 `b_q`：G981 §2 已明确 physical one-count/gcd/local data 可以 joint 依赖 `(q,h)`。

## 2. exact one-count atom

在一个 material `h` block 和一个已经分离好的 fixed atom 上，保留单位条件，写

\[
\boxed{
T
=\frac1H
\sum_{n\in I_P}\Lambda(n)
\sum_{h\in\mathcal H} c_h
\sum_{q\in\mathcal Q_{\rm phys}(N)}
 b_{q,h}(N)
 1_{(n,q)=1}
 e_q(Nh\bar n).
}
\tag{2}
\]

这里 `I_P` 是当前 `n\asymp P` interval/prefix atom，`\mathcal H` 是当前 material `h` block。公式 (2) 是 G923 reciprocity 后的纯 reciprocal phase，同时恢复 G981 要求的真实 joint `(q,h)` 系数。

记

\[
a_{q,h}:=c_h b_{q,h}(N),
\qquad
X_n:=\sum_{h,q}a_{q,h}1_{(n,q)=1}e_q(Nh\bar n).
\]

于是 `T=H^{-1}\sum_n\Lambda(n)X_n`。

## 3. 只做一次 weighted Cauchy；q 符号不先正化

只在 running hard variable `n` 上用

\[
\left|\sum_n\Lambda(n)X_n\right|^2
\le
\left(\sum_n\Lambda(n)\right)
\left(\sum_n\Lambda(n)|X_n|^2\right).
\]

设

\[
L_P:=\sum_{n\in I_P}\Lambda(n)\ll P N^{o(1)}.
\]

则

\[
\boxed{
|T|^2
\le \frac{L_P}{H^2}\,\mathcal C_N,
}
\tag{3}
\]

其中完整相关二次型为

\[
\boxed{
\mathcal C_N
=
\sum_{q_1,q_2\in\mathcal Q_{\rm phys}}
\sum_{h_1,h_2\in\mathcal H}
 a_{q_1,h_1}\overline{a_{q_2,h_2}}
 K_N(q_1,h_1;q_2,h_2).
}
\tag{4}
\]

这里没有对每个 `q` 项取绝对值。物理 `q` 符号和 `h` 符号都保留为
`a_{q_1,h_1}\overline{a_{q_2,h_2}}`。本步真正“消费”的只有 hard-variable `n` 的线性相干性：它被 weighted second moment 取代；`N` 固定不平均。

## 4. off-diagonal 的 exact kernel

逐项展开得到

\[
\boxed{
K_N(q_1,h_1;q_2,h_2)
:=
\sum_{\substack{n\in I_P\\(n,q_1q_2)=1}}
\Lambda(n)
 e_{q_1}(Nh_1\bar n)
 e_{q_2}(-Nh_2\bar n).
}
\tag{5}
\]

这正是本题要保留的跨模数一次相关核。

令

\[
\ell=[q_1,q_2],
\qquad
A_N(q_1,h_1;q_2,h_2)
:=N\left(h_1\frac{\ell}{q_1}-h_2\frac{\ell}{q_2}\right)\in\mathbb Z.
\]

对 `(n,\ell)=1`，以 `\bar n_\ell` 表示 `n^{-1}\pmod\ell`，则 (5) 等价于单一模数形式

\[
\boxed{
K_N(q_1,h_1;q_2,h_2)
=
\sum_{\substack{n\in I_P\\(n,\ell)=1}}
\Lambda(n)
 e_{\ell}\!\left(A_N(q_1,h_1;q_2,h_2)\bar n_\ell\right).
}
\tag{6}
\]

因此 successor theorem 不能只说“跨 `q` 有协方差”；它必须实际控制 (6)，并保留 fixed `N` 与 joint `(q,h)` 权重。

一个必须单独注意的集合是

\[
\ell\mid A_N(q_1,h_1;q_2,h_2).
\tag{7}
\]

若 (7) 成立，则 reciprocal phase 在单位上恒为 1，kernel 退化为长度约 `P` 的 principal kernel。除了字面 `(q_1,h_1)=(q_2,h_2)` 外，也可能存在这种 **off-diagonal resonance**。所以任何只对 `A_N\not\equiv0\pmod\ell` 给 saving 的定理都还不够；(7) 必须被计数/剥离后一起纳入总预算。

## 5. diagonal 的完整恢复：不爆预算

字面 diagonal `q_1=q_2=q, h_1=h_2=h` 给

\[
K_N(q,h;q,h)
=
\sum_{\substack{n\in I_P\\(n,q)=1}}\Lambda(n)
\le L_P.
\tag{8}
\]

在 genuine hard-prime 主族上，由 `P>Q` 一个固定幂，`n>q`，故单位条件实际上自动成立；proper hard prime powers按继承输入另有固定幂小的处理。保留 (8) 已足够做预算。

令

\[
B_2:=\sum_{q,h}|a_{q,h}|^2.
\]

对 fixed normalized atom，仅用 one-count 后 `#q\ll QN^{o(1)}`、`#h\ll HN^{o(1)}` 和已声明的 bounded atom coefficients，

\[
B_2\ll HQ\,N^{o(1)}=P N^{o(1)}.
\tag{9}
\]

故 diagonal 二次型

\[
\mathcal D_N
:=\sum_{q,h}|a_{q,h}|^2K_N(q,h;q,h)
\ll P^2N^{o(1)}.
\tag{10}
\]

把 (10) 放回 (3)，diagonal 对 `T` 的完整贡献至多

\[
\boxed{
|T|_{\rm diag}
\ll
\left(\frac{P}{H^2}P^2\right)^{1/2}N^{o(1)}
=\sqrt{PN}\,N^{o(1)}
=N^{(1+\beta)/2+o(1)}.
}
\tag{11}
\]

由于 `\beta<7/12`，(11) 最多为 `N^{19/24+o(1)}`。所以 diagonal 比物理 `N` 预算低一个固定幂，更不会阻止 G1043 所需的某个小固定 `H^{-\theta}` 增益。精确地，只要

\[
\theta(\beta-1/2)<\frac{1-\beta}{2},
\tag{12}
\]

就有 `\sqrt{PN}\ll NH^{-\theta}`；在 compact `K\Subset(9/16,7/12)` 上可统一取一个正的 `\theta`。

**结论：本次 Cauchy 没有 diagonal catastrophe。**

## 6. off-diagonal 所需的精确 saving 阈值

定义

\[
\mathcal O_N
:=
\sum_{(q_1,h_1)\ne(q_2,h_2)}
 a_{q_1,h_1}\overline{a_{q_2,h_2}}
 K_N(q_1,h_1;q_2,h_2).
\tag{13}
\]

若目标仍是 G1043 型

\[
|T|\ll NH^{-\theta}N^{o(1)}
\qquad(\theta>0),
\tag{14}
\]

则由 (3) 且 `L_P\ll PN^{o(1)}`，在 diagonal 已由 (10) 吸收后，一个直接且可复核的 sufficient threshold 是

\[
\boxed{
|\mathcal O_N|
\ll
PN\,H^{-2\theta}N^{o(1)}.
}
\tag{15}
\]

这就是本次展开后的真正 successor interface；它包括所有 `q_1\ne q_2`、`h_1\ne h_2` 以及 (7) 的 resonant pairs，不能提前删掉物理 `q` 符号。

做尺度检查：`HQ=P`，故 `(q,h)` 状态数约为 `P`。对每个 kernel 只用平凡界 `|K_N|\ll P N^{o(1)}`，得到

\[
|\mathcal O_N|_{\rm triv}\ll P^3N^{o(1)}.
\]

而 (15) 要求相对于这个平凡二次型获得

\[
\frac{P^3}{PNH^{-2\theta}}
=\frac{P^2}{N}H^{2\theta}
=H^{2+2\theta}
\tag{16}
\]

的 aggregate saving。

若粗略把该 saving 平均摊给约 `P^2` 个 ordered off-diagonal pairs，则一个**仅作尺度说明、并非必要的 pointwise theorem**是

\[
|K_N|\lesssim
\frac NP H^{-2\theta}
=QH^{-1-2\theta}.
\tag{17}
\]

相对 kernel 的平凡长度 `P=QH`，(17) 同样是 `H^{2+2\theta}` saving。真正需要的仍是 weighted aggregate (15)，不是 (17)。

最后核对 Cauchy 是否额外损失尺度：原式直接三角界是

\[
|T|_{\rm triv}\ll NH\,N^{o(1)},
\]

到 (14) 原本就需要线性 saving `H^{1+\theta}`；平方后 (16) 恰好是其平方 `H^{2+2\theta}`。所以这次 weighted Cauchy **没有额外制造一个新的 power loss**，只是把原本需要的线性 covariance 精确转成了二次相关形式。

## 7. 已用而未重证的输入

1. G981 §2：`q=r\pi\asymp Q` 的 physical one-count reorientation；真实系数可 joint 依赖 `(q,h)`；reciprocity 后 phase 为 `e_q(Nh\bar n)`。
2. G981 §4：单位条件与 reciprocal completion 的符号纪律；这里只借其 exact algebra discipline，不调用完整 Kloosterman theorem。
3. G1043 §8：最终只需某个固定 `\theta>0` 的 aggregate `H^{-\theta}` 增益。
4. G857 §4–6：hard variable 上不存在额外离散 selector；remaining smooth data 可 Stieltjes 分离；hard prime/von-Mangoldt family 及 proper prime-power 例外的既有处理。
5. TAPER §2：`P,Q,H`、fixed atom boundedness、material `h` block 与真实 joint `(q,h)` 数据必须保留。
6. 为把 `b_{q,h}` 写成真正的 physical push-forward，只向上一层核对了 G923 §2–3 的 terminal atom、`q=r\pi` 唯一 giant-prime one-count 与 exact reciprocity；未读取本批其他 A 结果。

## 8. 对原问题的实际作用与最小后继任务

本题得到的是一个可信、不会丢 `q` 符号的 quadratic interface：

- exact one-count 被压到 (1)，没有把 `q` 当作任意独立模数；
- 一次 Cauchy 后所有 `q_1,q_2,h_1,h_2,N` 都显式保留；
- diagonal 完整恢复并有巨大余量；
- 唯一未闭合核心是 (15) 的 fixed-target cross-modulus reciprocal-prime covariance，特别要包含 (7) 的 resonant off-diagonal pairs。

**最小后继任务：**只研究 (13)–(15)。先对 resonance 条件 `[q_1,q_2]\mid A_N` 给出物理 one-count 下的总权重计数；随后只对剩余 nonresonant kernel (6) 寻找 aggregate saving。不要再改写 `b_{q,h}` 或平均目标 `N`。
