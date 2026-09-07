# A044 — 真实除数系数的另一种有符号展开

交付状态：FINAL

数学状态：**PROVED（一个新的 taper transition × bottom-prime Type-I 子区域，含全 q/h 恢复）；OPEN（其余 high-\(\ell\) signed remainder）**。

## 1. 结论

在 fixed even target \(N\)、真实 physical one-count、原 reciprocal phase 与外层 \((q,h)\) 符号尚未正化时，Route445 的真实 taper 系数可以在二次矩之前重新结合成
\[
 c=(\mu-\alpha)*\mathbf 1=\gamma*\mathbf 1,
 \qquad
 \gamma(d):=\mu(d)(1-w(d)),
\]
从而
\[
 c*\Lambda_{>R}
 =\gamma*\mathbf 1*\Lambda_{>R}
 =(\gamma*\Lambda_{>R})*\mathbf 1.
\tag{1}
\]

把
\[
 \ell=dp,\qquad k=m/d,
\]
其中 \(p>R\) 为已经由父级 proper-power 删除后留下的 genuine prime，则 surviving reciprocal packet 的算术核心可精确改写为
\[
 \frac1H\sum_{q\in\mathcal Q_{\rm phys}}\sum_h B_{q,h}
 \sum_{d>Z_0}\mu(d)(1-w(d))
 \sum_{p>R}(\log p)
 \sum_k
 W_{q,h}(p,dk)
 1_{(dpk,q)=1}
 e_q(Nh\overline{dpk}).
\tag{2}
\]
这里没有平均 \(N\)，没有替换真实 Möbius 系数，没有改变 physical \(q\) one-count；外层 \(B_{q,h}\) 的符号在 (2) 中完整保留。

令
\[
 L_0:=Z_1R
 =N^{(1/12+2\eta)+(1/6-3\eta)}
 =N^{1/4-\eta}.
\tag{3}
\]
则 **整个子区域**
\[
 \boxed{\ell=dp\le L_0}
\tag{4}
\]
可以在父级允许的 power error 内直接删除，完整恢复后
\[
 \boxed{\mathcal T_{\ell\le L_0}\ll N^{1-\eta+o(1)}.}
\tag{5}
\]

这不是 Route444 已有 sharp-cutoff Type-I 项的重复。对 sharp family，真实大除数满足 \(d>Z\)，而 \(ZR=N^{1/4-\eta}\)，故 \(dp>ZR\)；对应低-\(\ell\) 窗口为空。**这个新窗口由 taper 的过渡带 \((Z_0,Z_1)\) 专门打开。**

剩余 \(\ell>L_0\) 不能用同一 Weil/Type-I 求和次序继续到目标误差：若 \(L=L_0N^\sigma\)，该方法给出的 q-summed 项是
\[
 Q^{3/2}L=N^{1-\eta+\sigma},
\tag{6}
\]
正好多损失 \(N^\sigma\)。因此本开法的精确停止边界是 \(\ell=Z_1R\)，不是一个模糊的“估计似乎中性”。

## 2. taper 的真实大除数展开

Route445 定义
\[
 w(d)=\frac{\log(Z_1/d)_+-\log(Z_0/d)_+}{D},
 \qquad D=\log(Z_1/Z_0)=\eta\log N.
\]
所以
\[
 1-w(d)=
 \begin{cases}
 0,&d\le Z_0,\\[2mm]
 \dfrac{\log(d/Z_0)}D,&Z_0<d<Z_1,\\[3mm]
 1,&d\ge Z_1.
 \end{cases}
\tag{7}
\]
于是对每个 \(m\),
\[
 \boxed{
 c(m)=\sum_{d\mid m}\mu(d)(1-w(d)).
 }
\tag{8}
\]

这与父级的 integral 表示等价，但 (8) 更适合本题：它把真实 Möbius 符号保留在一个 **大除数 \(d>Z_0\)** 上，而余因子 \(k=m/d\) 的系数正好是 1。

将 (8) 代回 \(c(m)\Lambda(p)\) 后得到 (2)。在任何已经分离好的 fixed physical atom 上，\(q,h\) 数据仍只是父级允许的 joint \((q,h)\) scalar；单位条件精确变为
\[
 (dpk,q)=1.
\]
没有产生新的 physical copy。

## 3. 为什么低-\(\ell\) 窗口恰好只含 transition radical

Route445 参数为
\[
 Z_0=N^{1/12+\eta},\qquad
 Z_1=N^{1/12+2\eta},\qquad
 R=N^{1/6-3\eta},
 \qquad 0<\eta\le1/60.
\]
注意
\[
 R/Z_1=N^{1/12-5\eta}\ge1.
\tag{9}
\]

若 \(p>R\) 且 \(dp\le Z_1R\)，则
\[
 d<Z_1.
\]
而 \(\gamma(d)\ne0\) 又要求 \(d>Z_0\)。所以低窗口中自动有
\[
 \boxed{Z_0<d<Z_1,}
\tag{10}
\]
并且
\[
 \gamma(d)=\mu(d)\frac{\log(d/Z_0)}D.
\tag{11}
\]

进一步，\(\ell\le Z_1R\le R^2\)，而每个 genuine prime \(p>R\)。因此 \(\ell\) 不可能含两个不同的 \(>R\) prime；若 \(p\mid d\)，也会有 \(\ell\ge p^2>R^2\)，矛盾。故在低窗口中：

- \(p\) 是 \(\ell\) 的唯一 \(>R\) prime factor；
- \(p\nmid d\)；
- 给定 \(\ell\)，pair \((d,p)\) 唯一。

因此低窗口的 \(\ell\)-系数没有隐藏的 divisor multiplicity：
\[
 A(\ell)=
 \mu(d)\frac{\log(d/Z_0)}D\log p
\tag{12}
\]
（在 inherited smooth one-variable factors 之外）。

这也说明 rough/radical 支撑在这里怎样实际起作用。若 \(m\) 是 \(Z_1\)-rough 且 \(m>1\)，则只有 \(d=1\) 落在 cutoff plateau 内，故
\[
 c(m)=-1.
\tag{13}
\]
这个 rough 主支的非零大除数展开全部使用 \(d\ge Z_1\)，于是必有
\[
 dp>Z_1R=L_0.
\]
所以 (4) **不会把 rough branch 错当成已控制**；它只删除由 plateau-crossing / transition-radical 产生的一条新 wedge。

## 4. 变量长度与一次计数

由于 \(d>Z_0,p>R\)，所有新低窗口自动满足
\[
 Z_0R<\ell\le Z_1R,
\]
即
\[
 N^{1/4-2\eta}<\ell\le N^{1/4-\eta}.
\tag{14}
\]
若 dyadically \(\ell\asymp L\)，余因子 \(k\asymp K\) 满足
\[
 LK\asymp P,
\qquad
 K\asymp P/L.
\tag{15}
\]
于是新 wedge 的 \(k\)-长度位于
\[
 N^{\beta-1/4+\eta+o(1)}
 \lesssim K\lesssim
 N^{\beta-1/4+2\eta+o(1)}.
\tag{16}
\]
特别地 \(K<Q=N^{1/2}\) 一个固定幂。

physical modulus 仍是父级唯一 one-count 的 \(q=r\pi\asymp Q\)；本题的新 prime \(p\) 是 Vaughan/\(\Lambda\) factor，绝不重新参与 \(q=r\pi\) 的 physical one-count。这个符号纪律与 A016 一致。

## 5. 低窗口的 Type-I/Weil 估计

固定一个 material \(h\)、一个 dyadic \(\ell\asymp L\le L_0\) 和 inherited separated atom。对固定低窗口 pair \((d,p)\)，\(k\) 只经过原来的 one-variable \(m=dk\) cutoff / Stieltjes weight。父级 Route444/445 已把这些恢复为 bounded/BV one-variable atoms，故对 k 可直接部分求和；这不使用 A005 中被父验收指出方向错误的 fixed-h ray。

Irving 原始 TeX 的 Weil lemma 给出，对任意区间长度 \(K\)，
\[
 \sum_{k\asymp K\atop(k,q)=1}
 e_q(a\bar k)
 \ll
 \left((a,q)(K/q+1)+q^{1/2}\right)N^{o(1)}.
\tag{17}
\]
其 Type-I lemma正是把这一式对 short variable 求和；原文明确要求内层 coefficient \(\beta_m=1\)。本重排的关键正是：**\(k\) 的算术 coefficient 确实为 1**。低窗口唯一性允许全部 \(d,p\) arithmetic weight 吸收到外层 \(\ell\)-coefficient；固定 \(\ell\) 的 k-BV 只付 inherited \(N^{o(1)}\)。

取 \(a=Nh\bar\ell\) modulo q（只有 \((\ell,q)=1\) 才有项）。绝对值中 gcd 等价于由 \(Nh\) 控制；直接按父级 §4 的 general-numerator 账本，或逐项使用 (17)，可得固定 h
\[
 \sum_{q\asymp Q}
 |T_{q,h}(L)|
 \ll
 \left(P+Q^{3/2}L\right)N^{o(1)}.
\tag{18}
\]
一个直接推导是：
\[
 \sum_{q\asymp Q}(Nh,q)\ll Q\tau(|Nh|),
\]
所以 \((Nh,q)K/q\) 求和给 \(P N^{o(1)}\)，\((Nh,q)\) 项给 \(QLN^{o(1)}\)，而 Weil square-root 项给主导的 \(Q^{3/2}L\)。负 h 只取共轭，不改变界。

在
\[
 L\le L_0=N^{1/4-\eta}
\]
上，
\[
 Q^{3/2}L
 \le N^{3/4}N^{1/4-\eta}
 =N^{1-\eta}.
\tag{19}
\]
并且 \(P=N^\beta\ll N^{1-\eta}\)。因此所有 \(L\) dyadic blocks 合计仍是
\[
 N^{1-\eta+o(1)}.
\]

最后恢复原 \(H^{-1}\sum_h\) 与 physical atom coefficients。Route444/445 的既有输入正是：rapid h-decay、fixed-depth smooth/Stieltjes/Fourier restoration 与 physical coefficient mass 在 power ledger 中总共只付 \(N^{o(1)}\)。故 (5) 成立。

注意：外层 q 符号在 exact decomposition (2) 中一直保留；只有在把 **已经确定要删除的低窗口** 估成误差时才对 q 用三角不等式。\(\ell>L_0\) 的真正 hard remainder 完整保留 q 符号，未被本步提前正化。

## 6. sharp cutoff 为什么没有同样收益

Route444 sharp family 中
\[
 b_Z=(\mu_{>Z})*\mathbf1,
 \qquad Z=N^{1/12+\eta},
 \qquad R=N^{1/6-2\eta},
\]
且
\[
 ZR=N^{1/4-\eta}.
\]
同样重排会给
\[
 b_Z*\Lambda_{>R}
 =((\mu_{>Z})*\Lambda_{>R})*\mathbf1,
\]
但每一项都有
\[
 d>Z,\quad p>R
 \Longrightarrow dp>ZR=N^{1/4-\eta}.
\]
所以恰好没有任何 \(dp\le N^{1/4-\eta}\) 的 Type-I wedge。

Route445 把 cutoff 从 sharp 点 \(Z\) 展开成 \(Z_0<d<Z_1\) transition，同时把 \(R\) 调成使
\[
 Z_0R=N^{1/4-2\eta},\qquad
 Z_1R=N^{1/4-\eta}.
\]
于是新增的可删窗口正好有 exponent width \(\eta\)。这是本重排相对父级的实际新信息。

## 7. 失败边界：为什么 high-ℓ 不能照搬

将 (2) 按 \(\ell\) 精确分成
\[
 \mathcal T=\mathcal T_{\ell\le L_0}+\mathcal T_{\ell>L_0}.
\]
低项已由 (5) 删除。高项仍是完全有符号的
\[
 \boxed{
 \mathcal T_{>}
 =\frac1H\sum_{q,h}B_{q,h}
 \sum_{\ell>L_0}A(\ell)
 \sum_{k:\ell k\asymp P}
 \mathcal W_{q,h,\ell}(k)
 1_{(\ell k,q)=1}
 e_q(Nh\overline{\ell k}),
 }
\tag{20}
\]
其中
\[
 A(\ell)
 =\sum_{dp=\ell\atop d>Z_0,\,p>R}
 \mu(d)(1-w(d))\log p.
\tag{21}
\]
高项包含两类：

1. \(d\ge Z_1\)，其中包括全部 \(Z_1\)-rough 主支所依赖的大除数；
2. \(Z_0<d<Z_1\)，但 \(p>Z_1R/d\)，即 transition divisor 配上更大的 prime。

若仍然逐 \(\ell\) 对 k 用 Weil、再对 q 正求和，在一块
\[
 L=L_0N^\sigma\qquad(\sigma>0)
\]
上得到
\[
 P+Q^{3/2}L
 \gg N^{1-\eta+\sigma}
\tag{22}
\]
的 ledger。相对目标 \(N^{1-\eta+o(1)}\) 恰好多 \(N^\sigma\)。

所以失败原因非常具体：**Irving/Weil Type-I proof 在此处对 \(\ell\)-coefficient取绝对值，完全没有使用 (21) 中剩余的 Möbius-prime 符号，也没有使用 outer q 符号。** 继续同一求和次序不能越过 \(L_0\)。

A018 的 long-c bare L2 floor 与此不冲突：本题低 wedge 根本没有先取 \(c\) 的 L2；而 rough \(c=-1\) 主支恰好全部留在 (20) 的 high remainder 中。

## 8. 未使用的错误接口

本证明**不使用** A005 §2 那个已被父验收纠正的“固定 h 后取 \(u=ag,v=bg\)”射线结论，也不使用 A006 的条件性真实权重假设。

本题的自由变量是：先固定 \((d,p,q,h)\)，再对真实余因子 \(k=m/d\) 求和。k-weight 只来自父级已经允许的 one-variable m cutoff/BV restoration。不存在把另一条 ray 的 BV 结论偷接到目标 ray 的问题。

## 9. 依赖与实际作用

使用且未重证的父级输入：

- Route445 §3：exact modified Vaughan identity 与真实 taper \(w,c\)；
- Route445/444：proper prime powers 已以固定 power error 删除，因此 \(p\) 可取 genuine prime；
- G981/父级：fixed-target physical one-count，joint \((q,h)\) coefficient 不产生任意 hard-variable selector；
- Route444 §4：growing fixed numerator 的 divisor-sparse gcd 求和与 full h/restoration power ledger；
- Irving, local primary TeX `outputs/G483/sources/irving-src/kloost_paper2.tex`：Weil incomplete reciprocal sum lemma及 `beta_m=1` 的 Type-I proof。

本任务的实际新贡献是：

\[
 \boxed{
 \text{taper surviving Type-II packet}
 \;\Longrightarrow\;
 \text{一个 }Z_0R<dp\le Z_1R\text{ 的 signed Type-I wedge 可再删除。}
 }
\]

它没有证明剩余 genuine-prime covariance，更没有证明 Goldbach；但它把 Route445 原来统一放进 covariance core 的一条固定 power-width 子区域重新移回了已有 Type-I 技术。

## 10. 最小后继命题

只研究 (20)–(21)，不要再对全部 c 做二次矩。最小有用 successor 是：在 \(L>Z_1R\) 的第一个 dyadic high-\(\ell\) block 上，保留 \(A(\ell)\) 的 Möbius-prime符号和 outer physical q 符号，证明相对于逐-\(\ell\) Weil ledger
\[
 Q^{3/2}L
\]
有任意固定增益 \(N^{-\delta}\)（或足以抵消 \(L/(Z_1R)\) 的定量增益）。若不能做到，(22) 就是这条重排的精确障碍式。
