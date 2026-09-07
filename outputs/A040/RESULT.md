# A040 — 受限强点 a=1.750984 的独立敌对端到端审计

交付状态：FINAL

数学状态：**PROVED（严格限于声明的 literature-dependent 受限定理；二元哥德巴赫仍 OPEN）**。

## 0. 结论

在本任务允许的父级材料、A019–A024 以及必要祖先 G851–G854/G895 的明确条件下，候选强点

\[
a_1=\frac{218873}{125000}=1.750984
\]

的完整接入可以闭合。没有发现会吃掉最终固定正余量的未支付主项、重复计数、符号反转或 source-domain 漏区间。

更精确地，当前链条给出

\[
\boxed{
B_{a_1}(N)
\le
\left(1.9728-\delta_*+o(1)\right)
C(N)\frac{N}{(\log N)^2}
}
\]

其中

\[
\delta_*
=\frac{126034890773}{31291000000000000}
\approx4.027831989166214\times10^{-6}
>4.0278\times10^{-6}.
\tag{A040.1}
\]

导入 Runbo Li 的已发表固定目标下界

\[
D_{1,2}(N)\ge1.9728\,C(N)\frac{N}{(\log N)^2},
\]

以及 G854/G895 的 `N-p=1`、terminal survivor 与一次计数清理后，对充分大的固定偶数 `N` 有严格

\[
B_{a_1}(N)<D^*_{1,2}(N).
\]

因此存在素数 `P,q` 及 `r=1` 或素数，使

\[
\boxed{N=P+rq,\qquad r\le q^{0.750984}.}
\tag{A040.2}
\]

这是 restricted almost-prime Goldbach 结论，**仍允许 `r` 为素数，不能推出 `r=1`，所以不是 binary Goldbach。**

本审计不读取 A039。

---

## 1. 物理 bad-count 与严格扣除

沿 G895 的 once-counted 定义

\[
B_a(N)=\#\{(P,r,q):N=P+rq,\ r\le q,\ r>q^{a-1}\}.
\]

`r<q` 时只有一个 canonical ordering；`r=q` 的平方也只算一次。故后续 local residue pair 虽是 ordered variables，不能再额外乘 orientation factor 2。

G895/A022 已核：局部 sieve density 是

\[
g(d)=1/\varphi(d),
\]

且

\[
V_N(y)\sim 2e^{-\gamma}C(N)/\log y.
\]

与标准线性筛 `F=2e^\gamma\Phi`、`f=2e^\gamma\phi` 相乘后局部公共系数正好是 `4C(N)`。这与 `K(a)` 中的 4 使用同一 normalization；没有隐藏的 `×2` 或 `÷2`。

G895 的物理 bridge 为

\[
B_a(N)<D^*_{1,2}(N)\Longrightarrow (1+a)\text{ restricted representation}.
\]

其中 `D^*_{1,2}` 只比 Li 的 count 少至多一个 `N-P=1` endpoint。因为 `C(N)` 有固定正下界，(A040.1) 的固定系数差乘 `N/log^2N` 最终远大于 1，所以这个 endpoint 不会破坏严格扣除。

---

## 2. 两层 Buchstab：全旧层覆盖 + 局部改进，既不漏也不重复

这是端到端最容易被误写的一步。

### 2.1 旧层必须覆盖完整第二素数 strip

A019 对 repaired medium branch

\[
4\varepsilon\le\nu\le1/3-4\varepsilon,
\qquad \varepsilon=10^{-10}
\]

独立验证：对每个

\[
1/20\le v<s,
\]

把第二 exposed prime 放入两个 side slots 中容量较大的一个后，剩余 exponent 至少

\[
\max(A,C)-v
\ge\frac{1-5s-2\lambda}{4}
\ge0.074999999.
\tag{A040.3}
\]

所以 old `t=s` upper estimate 是整个 second-prime strip 的兜底，不依赖 favorable gain region。

small-`nu` 不属于这个 fixed split：G851/G853 的 priority partition 把 `nu<4eps` 的 factor 当 small；若没有 medium factor，则每个 Heath–Brown expansion 恰有一个 large factor，剩余至多十个 small factors，乘积 `M<=x^(40eps)`，交给 Lichtman Proposition 3.2。SOURCE_TRANSFER/G851 给出的 modulus reserve 为

\[
\frac{53}{768}-\frac{29}{3}\varepsilon+120\varepsilon^2>0.
\tag{A040.4}
\]

本任务用 `Fraction` 独立复算为约 `0.0690104157`。因此不存在 `nu in [eps,2eps)` 的旧缺口，也没有把 A019 的 medium-domain PASS 偷换成全 `nu` PASS。

### 2.2 改进层只在合法区域替换旧层

improved branch 令 slot-2 prime product exponent

\[
t=s+v.
\]

它不需把第二 prime 塞进 side slot，但必须有

\[
A=\nu-2\varepsilon\ge0,
\qquad
C=\vartheta(t)-t-\nu-18\varepsilon\ge0.
\]

A019 已指出 improved branch 不能覆盖 full strip 的全部 medium `nu`；这一限制必须保留。

实际 postpeak gain certificate 正是只在满足该 guard 的区域调用 improved branch。父级 `certificate.json` 给出

\[
Q_1\text{ positive}=1/(5\cdot10^9),
\]

\[
Q_3\text{ positive}
=\frac{162479}{15000000000}
\approx1.08319\times10^{-5}>0.
\tag{A040.5}
\]

因此 packet/polylog endpoint 扰动最终可以被固定 exponent reserve 吸收。

正确的全局组织是：

1. 对完整 `v` strip 用 old upper bound 重构旧 first-layer lower term；
2. 只在 certified region `R` 把 old upper bound 替换为更小的 improved upper bound；
3. 因而全局改变恰是减去
   \[
   E_R=4\iint_R \frac{W_\lambda(s)}{sv^2}
   \{\Phi(u_0)-\Phi(u_1)\}\,ds\,dv.
   \]

所以没有遗漏 `R^c`，也没有“old + improved”双算同一第二 prime。

---

## 3. 实际 modified sieve weight 与固定 source arrays

A020 已严格闭合主要系数构造：冻结 packet

\[
L_0\le\ell<L_1,
\qquad
Y_0\le p<Y_1\le L_0
\]

后取共同 residual level

\[
D=T/(L_1Y_1),
\]

只做一次 well-factorable split。old assignment 将一个 exposed prime 与 residual factor fuse；improved assignment 将 `ell p` fuse 到 slot 2。由于 residual prime factors严格小于 `Y0`，而

\[
p<Y_1\le L_0\le\ell,
\]

exposed prefix 可由整数的最大 prime factors 唯一恢复，所以 fused arrays 保持 1-bounded。重要的是：先聚合所有 running `ell,p`，再一次性调用 Proposition 5.2；不能逐 prime 调 theorem 后用 triangle inequality。

### 3.1 A020 唯一留下的 coprimality 缺口可以修复

A020 的保留点是：Lichtman Proposition 5.2 要求三个 modulus arrays 都支持在 `(q_i,N)=1`，而该任务指定摘录没有显式写 `ell,p` 均不整除 `N`。

端到端追源后，这个缺口闭合：

- G851 repaired Proposition 4.5^R 的实际物理 support 明写
  \[
  (d,N)=1,\qquad(\ell,N)=1,
  \]
  其中 residual `d|P_N(Y)`；
- A021 的真实 Buchstab 展开中第二 exposed prime 的和明确是
  \[
  \sum_{p\nmid N};
  \]
- G854 的 actual exposed-prime modulus family 同样明写 `ell\nmid N`。

因此 old fusion 中 `p*alpha(d_1)`、improved fusion 中 `ell p` 以及另外的 residual factor 都与固定 residue `N` 互素。A020 的 source-hypothesis 缺口不需要额外异常主项，现可升级为当前 caller 下的 PASS。

---

## 4. Source inequalities 与最小正余量

对 Proposition 5.2，统一设

\[
\Theta=\vartheta(t)-20\varepsilon,
\quad
A=\nu-2\varepsilon,
\quad
C=\vartheta(t)-t-\nu-18\varepsilon.
\]

A019/G851 的代数给四条 strict source inequalities 相对原文右端的 exponent reserves

\[
\boxed{
\varepsilon,\quad28\varepsilon,\quad22\varepsilon,\quad\frac{247}{8}\varepsilon.
}
\tag{A040.6}
\]

本任务独立按 `eps=10^-10` 复算为

\[
10^{-10},\ 2.8\times10^{-9},\ 2.2\times10^{-9},\ 3.0875\times10^{-9}.
\]

最小 source reserve 确实是第一条件的 `eps=10^-10`。它极小但固定。任何固定 dyadic/polylog factor 都是 `x^{o(1)}`，所以在“充分大 `N`”的定理语境下最终小于例如 `x^{eps/2}`；不能用于有效数值阈值，但足以维持 asymptotic strictness。

postpeak certificate 另给 improved side-cap (A040.5)，比 `eps` 大很多。no-medium reserve (A040.4) 更是固定约 `0.069`。所以 source 接口中最紧的量就是 Prop.5.2 condition 1 的 `eps`，但它仍为严格正数。

G852 的双 Heath–Brown logarithm没有改变这些 exponent：利用两变量 layer-cake/Abel，只付固定 `(log x)^2`，而 source theorem 给任意 `log^{-A}` saving；把请求的 `A` 增大 2 加外围 fixed polylog 次数即可。

---

## 5. 后峰 gain、固定 shrink 与强点转移

### 5.1 后峰 gain 的方向

A024 独立重建 `128×128` 内接矩形与 256 段导数下包络，得到精确 finite lower sum

\[
E_{\rm post}\ge L_{A024}
=0.000660795521136638440885754802\ldots
>0.000660795521136.
\tag{A040.7}
\]

关键方向均正确：

- 矩形是 gain region 的内接矩形；
- `u_0,u_1` 单调方向给出的 common interval 是每一点真实 interval 的子区间；
- `-Phi'` 的右端点值是下包络；
- 空 common interval 的 994 个格被丢弃只会降低 finite sum；
- 因而这不是把一个 lower sum 误写成整个积分的双向 enclosure。

### 5.2 fixed lambda shrink 已支付且只支付一次

\[
\lambda=20\varepsilon=2\times10^{-9}
\]

不是 `o(1)`，不能藏进渐近误差。A023/SOURCE_TRANSFER 的 positive-part lemma 给

\[
0\le c_0-c_\lambda\le 2\lambda/s^3,
\]

并一次性同时覆盖：

1. first-layer level shrink；
2. 新增 outer slice `L in (theta(s)-lambda,theta(s))`。

因此不能再加第二份 slice loss。Route442 postpeak 条带的总 shrink 上界是

\[
\mathcal L_{\lambda,post}
\le
\frac{69414999}{1240533009800000}
<5.596\times10^{-8}.
\tag{A040.8}
\]

它已经包含在父级 repaired margin 中。

### 5.3 从 a0=1.75099 到 a1=1.750984

父级/A023 已有

\[
E_{post}-(K(a_0)-1.9728)-\mathcal L_{\lambda,post}
>\frac{59985903}{10^{12}}.
\]

由于 `a1<a0` 且 `Delta(L)>=0`，

\[
K(a_1)-K(a_0)
\le K_0(a_1)-K_0(a_0)
\le\frac{218873}{3911375000}.
\]

本任务用标准库 `Fraction` 独立相减，得到

\[
\frac{59985903}{10^{12}}
-
\frac{218873}{3911375000}
=
\boxed{
\frac{126034890773}{31291000000000000}
}
\]

即 (A040.1)，并且比 `4.0278e-6` 还多

\[
3.1989166\ldots\times10^{-11}>0.
\]

gain 的 outer support 也不因 `a` 下降而失效，因为 `1/a1>1/a0`。G895 的 repaired support 要求 `1/a<29/50`；对 `a1` 此条件仍严格成立。

---

## 6. 上升区 shrink：通过，但不是 a=1.750984 的 load-bearing gain

SOURCE_TRANSFER 的 rising certificate 使用另一条带

\[
s_0=1/9+10^{-6},
\qquad
s_1=147/1280-3\cdot10^{-6}.
\]

A023 独立核出该条带的 shrink loss

\[
\lambda(s_0^{-2}-s_1^{-2})
=
\frac{2183751251986000}{211018164044676005627289}
\approx1.0348641\times10^{-8}.
\tag{A040.9}
\]

SOURCE_TRANSFER 的 `rising_repair.json` 给独立 coefficient repair

\[
\text{margin}>1.638481\times10^{-6}
\]

于旧点 `a=1.75105467531`。

敌对审计结论是：**这个 rising result 与 postpeak shrink 会计相容，但它不是强点 a1 的必要输入。** 当前 a1 证明只用 Route442 postpeak gain 与其 own shrink。不能把 rising 的 gain/margin 再加到 (A040.1) 上，除非另做 union/support/基线重组证明。本文没有这样做，因此不存在跨区域 double counting。

---

## 7. 全部会吃固定余量的误差逐项比较

最终固定 gap 只有约 `4.03e-6`，所以必须逐项确认“趋零”而不是泛称 harmless。

### 7.1 moving-cutoff freezing

A021 对一个 dyadic first-prime scale `L` 与 second scale `Y` 得

\[
\sum E_1\ll \eta x+\eta L^2,
\qquad
\sum E_2\ll \eta x+\eta LY^2,
\qquad
\eta=(\log x)^{-B}.
\]

在 `s<=7/50,v<s` 上

\[
L^2\le x^{7/25+o(1)},
\qquad
LY^2\le x^{21/50+o(1)}.
\]

所以 `+1` 计数部分至少有 `29/50` 的固定 power reserve；主导 `eta x` 可通过先确定外围 fixed polylog 次数，再取固定 `B` 任意大，成为所需 `log^{-A}`。符号方面 `+E1` 被保留，`-E2` 只作为有利项删除；没有把 `E2` 再加一次。

### 7.2 common-level/packet rounding

`D=T/(L1Y1)` 比逐 pair `T/(ell p)` 只 shrink `1+O(eta)`；SOURCE_TRANSFER 给 normalized sieve change `O(eta/log x)`。所有 cutoff exponents 至少 `1/20`，筛函数处于 bounded Lipschitz range，因此这是真正 `o(1)` coefficient error，不会消费固定 `delta_*`。

### 7.3 source discrepancy、boxes、two logs

G851/G852 的 source estimates可请求任意 `log^{-A}`。Heath–Brown labels、dyadic/material boxes、Stieltjes/interval separation及双 log 只增加固定 polylog powers。先选最终所需 `A` 再调用 source saving，故总误差是 `o(N/log^2N)`。

### 7.4 proper analytic prime powers

G854 对 actual AP discrepancy而非任意 bounded kernel证明：proper prime-power support有固定 power saving；`uv=N` 的特殊 equality 用 subcritical modulus level单独处理。总误差对任意固定 `A` 为

\[
o(N(\log N)^{-A}).
\]

物理 semiprime square `r=q` 是两个真实 prime variables，保留且只计一次，不能与这里的 analytic prime powers 混淆。

### 7.5 terminal false survivors

因 sieve product排除 `p|N`，复合 survivor 只能落在 `r|N` 或 `q|N`。G854 得

\[
O((\log N)N^{29/50+o(1)}+(\log N)N^{1/2})
=o(N/\log^A N)
\]

对每个固定 `A`。`N-rq=1` 与 Li count中的 `N-P=1` 各为 `O(1)`。

### 7.6 fixed source shrink

唯一不能放进 `o(1)` 的是 fixed `lambda`。它已经以 (A040.8) 明确从 coefficient margin 中扣除。这里没有第二个未支付的 fixed shrink。

因此对任意例如 `delta_*/4`，可以按顺序：先固定 `eps,lambda` 与 compact geometry，再选 packet `B` 和 source logarithmic saving，最后令 `N` 足够大，使所有真正渐近误差总和小于 `delta_*/4` 的主尺度。固定 gap 保持严格正。

---

## 8. 严格最终扣除

由上面各环节，存在 `N_0`，使所有偶数 `N>=N_0` 满足

\[
B_{a_1}(N)
\le
\left(1.9728-\frac{\delta_*}{2}\right)
C(N)\frac{N}{\log^2N}.
\]

同时 Li 的已发表 theorem 给

\[
D_{1,2}(N)
\ge1.9728C(N)\frac{N}{\log^2N}.
\]

又

\[
D^*_{1,2}(N)\ge D_{1,2}(N)-1.
\]

由于 `C(N)>=c_*>0`，最终

\[
\frac{\delta_*}{2}C(N)N/\log^2N>1,
\]

从而

\[
B_{a_1}(N)<D^*_{1,2}(N).
\]

once-count bridge 即推出 (A040.2)。

---

## 9. 依赖边界与最终判定

### 本任务实际闭合/复核

- old second-prime full strip coverage 与 improved-region domain discipline；
- medium/no-medium 完整分区；
- Proposition 5.2 的四个严格 source reserves；
- actual modified weight 的固定数组与 unique fusion；
- A020 exposed-prime coprimality 缺口，沿 G851/A021/G854 修复；
- moving cutoff 的两次符号及全包误差；
- main-term `4C(N)`、orientation、old recurrence；
- postpeak finite gain 下界方向；
- fixed lambda shrink 与 stronger-point rational transfer；
- rising shrink 与 postpeak 强点的非叠加关系；
- prime powers、terminal survivors、`1` endpoints 与严格扣除。

### 导入而不重证

- Runbo Li 的 published fixed-target `1.9728` lower theorem；
- Lichtman Propositions 5.2/3.2 与 modified well-factorable sieve weights的 primary-source theorem内容；
- standard PNT/Mertens 与 dimension-one linear sieve differential system。

因此正确标签是：

\[
\boxed{
\text{a=1.750984 restricted theorem: PROVED within the declared literature-dependent project boundary.}
}
\]

这不等于对外部论文从公理重新证明，也不等于 binary Goldbach。

## 10. 独立附加检查

`outputs/A040/audit_calc.txt` 用 Python 标准库 `fractions.Fraction` 独立复核：

- stronger margin exact rational；
- `>4.0278e-6` 的严格余量；
- Prop.5.2 四个 source reserves；
- no-medium complement reserve。

没有读取 A039，没有使用同批 A025–A048 的其他结果，没有做哈希、注册、Goal、自动续跑或子代理。
