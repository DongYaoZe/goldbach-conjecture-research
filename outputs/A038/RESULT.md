交付状态：FINAL
数学状态：PROVED（本任务所要求的 principal / nonunit / small-conductor 扇区）；OPEN（剩余 conductor > N^{1/6} 的真实三重相关）

# A038 — 合并主字符、非单位与小 conductor 扇区

## 1. 结论

在 G981 的真实 physical one-count 终端族上，`q=rp~Q=N^{1/2}`，其中 `r` 为 squarefree `Omega(r)=7` residual，`p>r` 为唯一 giant prime；故 `q` 本身 squarefree 且 `omega(q)=8`。保留 A015 的真实系数

\[
A_{q,h}=c_h b_{q,h},\qquad
\lambda_\ell=(\log\ell)W_1(\ell),\qquad
d_m=c(m)W_2(m)\ \text{或}\ b_Z(m)W_2(m),
\]
以及 reciprocal side 的 `(ell m,q)=1`。

本题得到三项闭合结果。

1. **A015 的 clean-unit principal 缺口闭合。** G583 的真实 Poisson 预算
   \[
   H^{-1}\sum_h |c_h|(1+|h|/H)^3\ll1
   \]
   与 G981 固定 atom 上其余 physical coefficient 的 `N^{o(1)}` 大小给出
   \[
   B_q:=\sum_{h\ne0,(Nh,q)=1}|A_{q,h}|\ll HN^{o(1)},
   \]
   从而
   \[
   \sum_{q\in\mathcal Q_{\rm phys}}B_q\ll QH N^{o(1)}.
   \]
   因此 A015 (6) 无条件闭合为
   \[
   \boxed{T_{0,\rm clean}\ll P N^{o(1)}=N^{\beta+o(1)},}
   \]
   是强固定幂可删项。

2. **不能把 clean-unit 恒等式硬扩到 `(Nh,q)>1`；但存在统一的广义 Gauss 展开。** 对任意 `a=Nh`，令
   \[
   G_q(a,\chi):=\sum_{y\in(\mathbb Z/q\mathbb Z)^*}\chi(y)e_q(ay).
   \]
   则对 unit `x` 精确有
   \[
   e_q(a\bar x)=\frac1{\phi(q)}\sum_{\chi\bmod q}G_q(a,\chi)\chi(x).
   \]
   所以 clean 与 nonunit numerator 可统一写成
   \[
   \boxed{
   T=\frac1H\sum_q\frac1{\phi(q)}\sum_{\chi\bmod q}
   P_q(\chi)D_q(\chi)
   \sum_{h\ne0}A_{q,h}G_q(Nh,\chi),
   }
   \tag{1}
   \]
   其中 `P_q,D_q` 正是 A015 的真实 prime / `c` 或 `b_Z` character blocks。

3. **在该 squarefree physical q 族上，所有 conductor `f<=N^{1/6}` 的字符，包括 principal、imprimitive、clean 与 nonunit h，整体固定幂可删。** 连同 G981 已删的 `(N,q)>N^{1/8}` 模数，整个被删部分满足
   \[
   \boxed{
   T_{(N,q)>N^{1/8}}+T_{(N,q)\le N^{1/8},\,\mathrm{cond}(\chi)\le N^{1/6}}
   \ll N^{\beta+3/8+o(1)}
   \le N^{23/24+o(1)}.
   }
   \tag{2}
   \]
   因而是 `o(N/log N)`。

最终真正剩余的 character packet 可以精确限制到

\[
(N,q)\le N^{1/8},\qquad \mathrm{cond}(\chi)>N^{1/6},
\]
并保留如下 induced-character 公式；这比 A015 只留下 clean nonprincipal 式更完整。

---

## 2. 主字符的真实 h 总预算

A015 已证明 clean principal contribution

\[
T_{0,\rm clean}
=\frac1H\sum_q\frac{\mu(q)}{\phi(q)}
\Big(\sum_{h\ne0,(Nh,q)=1}A_{q,h}\Big)
P_q(\chi_0)D_q(\chi_0),
\]
并降到

\[
|T_{0,\rm clean}|\ll
\frac{P N^{o(1)}}{HQ}\sum_q B_q.
\tag{3}
\]

缺的是 `sum_q B_q`。

G583 对实际 `C^{12}` Poisson cutoff 给出

\[
|c_h|\le C_w(1+|h|/H)^{-12},
\qquad
H^{-1}\sum_h|c_h|(1+|h|/H)^3\ll1.
\tag{4}
\]

G981 在同一固定 atom 纪律下明确使用：其余 physical coefficient（one-count / gcd / local / bounded smooth factors）在 fixed atom 上至多 `N^{o(1)}`，并且 normalized h restoration 由 actual Poisson decay 绝对可和。因此

\[
B_q\le N^{o(1)}\sum_h|c_h|\ll HN^{o(1)}.
\tag{5}
\]

物理 `q` 的个数至多 `O(Q)`，故

\[
\sum_qB_q\ll QH N^{o(1)}.
\tag{6}
\]

代回 (3) 即得

\[
\boxed{T_{0,\rm clean}\ll PN^{o(1)}.}
\tag{7}
\]

这正是 A015 缺少的实际 h 总预算。这里没有按 `|h|<=HL^4` 的 cardinality 粗计；使用的是 G583 已审过的 weighted Poisson moment。

---

## 3. 非单位 numerator 的正确广义 Gauss 展开

只要求 reciprocal variable `x=ell m` 是模 q 单位；numerator `a=Nh` 不要求是单位。定义

\[
G_q(a,\chi)=\sum_{y\in U_q}\chi(y)e_q(ay).
\]

字符正交性给

\[
\frac1{\phi(q)}\sum_{\chi\bmod q}G_q(a,\chi)\chi(x)
=\frac1{\phi(q)}\sum_{y\in U_q}e_q(ay)
\sum_\chi\chi(yx)
=e_q(a\bar x).
\tag{8}
\]

这对任意整数 a 精确成立。若 `(a,q)=1`，变量替换恢复 A015 的

\[
G_q(a,\chi)=\overline\chi(a)\tau_q(\chi),
\]
但当 `(a,q)>1` 时不能作这一步。这是 nonunit face 应使用的公式，而不是把 clean-unit (A015.1) 直接外推。

把 `x=ell m` 分离便得到 (1)。

---

## 4. squarefree q 上 induced character 的精确因子

现在使用 G981 物理族的额外结构：`q` squarefree，`omega(q)=8`。

每个 `chi mod q` 唯一由某个 primitive `chi* mod f` 诱导，其中 `f|q`。写

\[
q=fs,\qquad (f,s)=1.
\]

由 CRT 将 unit variable 分为模 f 与模 s 两部分，可直接得到

\[
\boxed{
G_q(a,\chi)
=\tau_f(\chi^*)\,\chi^*(s)\,\overline{\chi^*}(a)\,C_s(a),
}
\tag{9}
\]

其中

\[
C_s(a):=\sum_{y\in U_s}e_s(ay)
\]
是 Ramanujan sum；约定 conductor `f=1` 时 `tau_1=1`、`chi*=1`。

对 squarefree s，若 `d=(a,s)`，则

\[
C_s(a)=\mu(s/d)\phi(d),
\qquad |C_s(a)|=\phi((a,s)).
\tag{10}
\]

因此局部情况完全透明：

- 若 `p|f`，primitive local Gauss 因子要求 `p\nmid a`；若 `p|a`，则 `G_q(a,chi)=0` **精确为零**。
- 若 `p|s=q/f`，该 prime 上是 principal local factor：`p\nmid a` 时贡献 `-1`，`p|a` 时贡献 `p-1`。
- clean-unit `(a,q)=1` 时，`C_s(a)=mu(s)`，故
  \[
  G_q(a,\chi)=\mu(s)\chi^*(s)\overline{\chi^*}(a)\tau_f(\chi^*),
  \]
  即标准 imprimitive Gauss 因子；principal `f=1` 恢复 `mu(q)`。
- principal character 在任意 nonunit a 上则精确为
  \[
  G_q(a,\chi_0)=C_q(a)=\mu(q/(q,a))\phi((q,a)).
  \tag{11}
  \]

有限诊断 `q=15,f=3` 对 `a=1,...,15` 逐项核对了 (9)，误差仅为浮点舍入；证明本身是上面的 CRT 恒等式，不依赖计算。

---

## 5. good-target-gcd 上的 nonunit h 平均

先采用 G981 已证明的 split：

\[
(N,q)>N^{1/8}
\]
的物理 moduli 整个 packet 已由 divisor counting + per-q trivial bound 删除，贡献

\[
\ll N^{\beta+3/8+o(1)}.
\tag{12}
\]

所以只需考虑

\[
(N,q)\le D_0:=N^{1/8}.
\tag{13}
\]

固定 `f|q`、`s=q/f`。由 (9)-(10)，除了 `sqrt f` primitive Gauss 大小外，nonunit 增强只在

\[
\phi((Nh,s))
\]
里。

对任意 squarefree `d|s`，设

\[
d_0=d/(d,N).
\]

则

\[
d|Nh\iff d_0|h.
\]

由 (4) 的 Poisson 衰减，对所有 `d_0>=1` 都有

\[
\sum_{h\ne0,\ d_0|h}|c_h|
\ll \frac{H}{d_0}.
\tag{14}
\]

又用 `phi(g)<=g=sum_{d|g}phi(d)`，得到

\[
\begin{aligned}
\sum_{h\ne0}|c_h|\phi((Nh,s))
&\le \sum_{d|s}\phi(d)
   \sum_{d|Nh}|c_h|\\
&\ll H\sum_{d|s}\phi(d)\frac{(d,N)}d.
\end{aligned}
\tag{15}
\]

因为 s squarefree，右边 Euler 因子为

\[
\prod_{p|s}\left(1+\frac{(p-1)(p,N)}p\right).
\]

若 `p\nmid N`，该因子 `<2`；若 `p|N`，该因子恰为 `p`。故因 `omega(s)<=8`，

\[
\sum_{d|s}\phi(d)\frac{(d,N)}d
\le 2^8(N,s)
\le 2^8(N,q)
\ll N^{1/8}.
\tag{16}
\]

乘回 fixed-atom 的其余 `N^{o(1)}` physical coefficient，便有

\[
\boxed{
\sum_{h\ne0}|A_{q,h}|\,|C_s(Nh)|
\ll H N^{1/8+o(1)}.
}
\tag{17}
\]

这一步同时处理 clean 与 nonunit h，并没有把 nonunit 当异常点逐个粗算。

---

## 6. conductor <= N^{1/6} 的整体删除

对 primitive `chi* mod f`，标准 primitive Gauss 大小为

\[
|\tau_f(\chi^*)|=f^{1/2}
\]
（`f=1` 按 1 计）。A015 的真实两条算术块用最粗但足够的 L1 界有

\[
|P_q(\chi)|\ll V N^{o(1)},
\qquad
|D_q(\chi)|\ll U N^{o(1)},
\qquad UV\asymp P,
\tag{18}
\]
其中 prime 块可用 Chebyshev 的 `sum_{p~V}log p << V`，而 `c,b_Z` 均有 divisor-type pointwise bound。

固定 conductor f，由 (9)、(17)、(18)，单个 primitive `chi*` 的绝对贡献（固定 q）至多

\[
\ll \frac{P}{H\phi(q)}\sqrt f\cdot HN^{1/8+o(1)}
=\frac{P\sqrt f}{\phi(q)}N^{1/8+o(1)}.
\tag{19}
\]

primitive characters 数量至多 `phi(f)<=f`，所以 conductor f 的总量至多

\[
\frac{P f^{3/2}}{\phi(q)}N^{1/8+o(1)}.
\tag{20}
\]

每个 q 只有 `2^8` 个 divisors f，并且 `omega(q)=8` 给 `phi(q)\asymp q`（这里甚至无需一般的 `log log q` 损失）。若

\[
F=N^{1/6},
\]
则对 good q 的全部 `f<=F`，再对 `q~Q` 求和，使用 `#Q_phys<=O(Q)`，得到

\[
\boxed{
T_{\rm good,\ cond\le F}
\ll P N^{1/8}F^{3/2}N^{o(1)}
=P N^{3/8+o(1)}.
}
\tag{21}
\]

即

\[
T_{\rm good,\ cond\le N^{1/6}}
\ll N^{\beta+3/8+o(1)}.
\]

在 `beta<7/12` 上， hostile top exponent 为

\[
\frac7{12}+\frac38=\frac{23}{24}<1.
\tag{22}
\]

与 bad-target-gcd (12) 合并即得主结论 (2)。特别地：

- **full principal character (`f=1`) 已整体删除，包括 nonunit h；**
- **所有 imprimitive small-conductor characters `1<f<=N^{1/6}` 也整体删除；**
- 这不依赖 character cancellation，完全由 generalized Gauss 的真实局部因子、Poisson h 平均和 fixed-target gcd split 得到。

更一般地，同一证明对 `F=N^kappa` 给

\[
T_{\rm good,\ cond\le F}
\ll N^{\beta+1/8+3\kappa/2+o(1)}.
\]
因此任何固定 `kappa<7/36` 都在整个 strict U1 strip 有固定幂余量；本题取 `kappa=1/6` 是一个干净且与 (12) 同阶的安全阈值。

---

## 7. 完整剩余公式

删去 (12) 与 conductor `<=N^{1/6}` 后，剩余仅为 good q 且 conductor 大于阈值。把每个 `chi mod q` 按唯一 primitive ancestor `chi* mod f` 参数化，`s=q/f`，则剩余项精确为

\[
\boxed{
\begin{aligned}
T_{\rm rem}
=\frac1H
\sum_{\substack{q\in\mathcal Q_{\rm phys}\\(N,q)\le N^{1/8}}}
\frac1{\phi(q)}
\sum_{\substack{f|q\\ f>N^{1/6}}}
\sum_{\chi^*\ ({\rm mod}\ f)}^{*}
&\tau_f(\chi^*)\chi^*(q/f)\\
\times &P_q(\chi)D_q(\chi)\\
\times &\sum_{h\ne0}A_{q,h}
\overline{\chi^*}(Nh)
C_{q/f}(Nh),
\end{aligned}
}
\tag{23}
\]

其中 `chi` 是 `chi*` 到模 q 的诱导字符，星号表示 primitive characters，`P_q,D_q` 保留 A015 的真实 prime、taper/`b_Z` 系数与 unit restrictions。

公式 (23) 自动包含：

- `(Nh,f)>1` 时的 primitive local zero；
- `(Nh,q/f)>1` 时的真实 Ramanujan 增强；
- clean-unit 情形作为 `C_{q/f}(Nh)=mu(q/f)` 的特例；
- 所有 nonprincipal 大-conductor characters 的真实 signed correlation。

本题不声称 (23) 小。它是剩下必须真正利用三重 character correlation / coefficient-specific pretrace 结构的部分。

---

## 8. 依赖、范围与没有声称的内容

使用且未重证的项目输入：

1. **A015**：clean-unit 三重字符展开、真实 `A_{q,h},P_q,D_q` 定义及主字符归一化 (A015.4)-(A015.6)。
2. **G583**：真实 `C^{12}` Poisson coefficient 的 (G583.19)、加权 h 矩 (G583.23) 与 tail；这是闭合 A015 h-L1 缺口的关键。
3. **G981**：physical `q=rp~N^{1/2}` one-count、squarefree `Omega(r)=7` residual + unique giant prime；fixed atom physical coefficient 至多 `N^{o(1)}`；以及 `(N,q)>N^{1/8}` 整族 `N^{\beta+3/8+o(1)}` 删除。
4. **G923/G857/G858**：只用于核对 one-count、Poisson/Abel coefficient discipline 与实际线性 packet；没有调用其失败的后 `4/7` theorem attachments。
5. **A012**：仅作为背景确认 unit projection/additive taper 结果；本证明没有把 additive Davenport 误当成 reciprocal covariance。

新用的数学仅是有限群字符正交性、CRT、primitive Gauss sum 大小、squarefree Ramanujan sum 公式与 elementary divisor algebra；无外部未核验定理。

范围警告：

- (9)-(23) 利用了 **G981 当前 physical q 是 squarefree 且 `omega(q)=8`**。若未来物理 q 家族允许 prime powers，必须改用 prime-power induced Gauss 局部公式，不能直接套 (9)-(10)。
- h=0 属于父级已分离的 principal/zero-frequency packet，本题始终处理 A015/G981 的 `h!=0` material packet。
- 本题只删除 principal / nonunit-small-conductor sectors；**conductor > N^{1/6} 的 signed triple correlation 仍 OPEN**。
- 没有使用 A005 的错误射线 BV 推广，也没有使用 A006 的条件长短拼接；与任务包父验收修正一致。

## 9. 对主问题的实际作用

A015 留下的“principal 还差实际 h 总预算”现在已闭合，而且 nonunit numerator 不再是一个未组织的例外集合。更强的是：在当前 physical squarefree q 族中，主字符连同所有 conductor `<=N^{1/6}` 的诱导字符都可以在进入真正的三重相关难题前整体删除，代价只有

\[
N^{23/24+o(1)}=o(N/\log N).
\]

因此后续 character/pretrace 攻击可合法聚焦于 (23) 的 **good-target-gcd + genuinely large conductor** sector；不再需要为 principal、nonunit 或小 conductor 另留质量。

最小后继命题：只研究 (23) 中 `f>N^{1/6}` 的 primitive-ancestor 相关，优先利用 `tau_f(chi*)`、prime character sum、真实 `c/b_Z` character sum 与 Poisson-h/Ramanujan 因子的联合结构；不要再重做 principal/nonunit bookkeeping。
