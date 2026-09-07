# A039 — 受限强点的构造式完整接入

交付状态：FINAL

数学状态：**ASSEMBLY_PROVED_UNDER_DECLARED_INPUTS / RESTRICTED_THEOREM_CONDITIONAL**。

- 本题要求的端到端**接口拼接本身闭合**：从 once-counted 坏表示 `B_a(N)`，经两层 Buchstab、实际 modified sieve weight 的固定三数组、medium/no-medium 分流、冻结误差、主项归一化，到后峰增益与 `a=1.750984` 的固定正余量，未发现新的符号、范围或系数接口缺口。
- A020 唯一留下的 exposed-prime coprimality 缺口可以补上：`ell,p∤N` 不是事后删除，而是物理 Goldbach 筛从一开始使用
  \[
  P_N(y)=\prod_{r<y,\ r\nmid N}r
  \]
  的直接后果；两次 Buchstab 只暴露 `P_N` 中的素数。因此把 exposed primes 融入 Lichtman Proposition 5.2 的 modulus arrays 后，三个 modulus factors 都支持在与 residue `N` 互素的整数上。
- 但本 A039 **没有重新证明** Lichtman Proposition 5.2/3.2、G851--G854 的 repaired distribution theorem/cleanup、G895 的 baseline bad-count theorem、Li 的 `1.9728` 固定目标下界，也没有重做 A024 的有限增益证书。因此不把“多份局部 PASS”升级成一个无条件新定理。正确结论是：**在下列明确输入下，受限表示点 `a=1.750984` 的完整构造式接入成立；二元哥德巴赫仍 OPEN。**

---

## 1. 要接入的物理结论

令
\[
a_1=\frac{218873}{125000}=1.750984,
\qquad a_1-1=\frac{93873}{125000}=0.750984.
\]

G895 的一次计数坏表示为
\[
B_a(N)=\#\{(P,r,q):N=P+rq,\ P,r,q\in\mathbb P,\ r\le q,\ r>q^{a-1}\}.
\]
平方 `r=q` 只算一次，没有 ordered/unordered 的额外因子 2。

由于
\[
a_1>50/29,
\]
故
\[
\tau(a_1)=\frac{a_1-1}{a_1}>21/50,
\]
完整 bad-factor 区间落在 G851/G895 repaired transfer range 内。

若最终得到
\[
B_{a_1}(N)
\le (1.9728-\delta_*+o(1))
C(N)\frac{N}{(\log N)^2}
\tag{1}
\]
且 `δ_*>0` 固定，那么与 Li 的固定目标 Chen-count 下界及 `D^*_{1,2}(N)\ge D_{1,2}(N)-1` 相减，对充分大偶数 `N` 即有至少一个不坏的表示。于是存在
\[
N=P+rq,
\]
其中 `P,q` 为素数，`r=1` 或素数，并满足
\[
r\le q^{0.750984}.
\tag{2}
\]
这仍允许 semiprime complement；它不是二元哥德巴赫。

---

## 2. exposed primes `ell,p∤N` 的原始守卫：A020 缺口闭合

A020 已经证明：冻结 packet 后，actual modified sieve weight 可以固定 factorization；ordered disjoint exposed-prime packets 使 fusion 后的 arrays 保持 1-bounded；唯一剩余问题是 Lichtman Proposition 5.2 要求各 modulus array 支持在 `(q_i,N)=1`，而 A020 指定材料中没有显式追到 `ell,p∤N`。

这个 guard 实际来自物理筛本身，而不是 source theorem 前临时删项。

G851/G854 对 Bado 物理筛的源核验记录了
\[
P_N(y)=\prod_{r<y,\ r\nmid N}r.
\tag{3}
\]
筛计数 `S(B,y)` 正是避开 `P_N(y)` 中的素因子。故 Buchstab 对 cutoff 的差分只枚举 `r∤N` 的素数。

具体到 SOURCE_TRANSFER §2：

第一层已写成
\[
S(\mathcal A_\ell,L_0)
=
S(\mathcal A_\ell,z)
-
\sum_{z\le p<L_0,\ p\nmid N}S(\mathcal A_{\ell p},p),
\tag{4}
\]
而第一 exposed prime `ell` 同样来自对同一 `P_N` 的 Buchstab 展开，所以
\[
\ell\nmid N,
\qquad p\nmid N.
\tag{5}
\]

residual factors 又被 A020/SOURCE_TRANSFER 的 support restriction 限制到
\[
\mathcal S=\{r<Y_0:r\nmid N\}.
\]
因此：

- old assignment 中 `gamma_1=(p\text{-packet})*alpha_S`、`gamma_2=(ell\text{-packet})`、`gamma_3=beta_S` 全部与 `N` 互素；
- improved assignment 中 `gamma_2` 支持在 `ell p`，由 (5) 亦有 `(ell p,N)=1`；
- no-medium branch 中 exposed prefix 与 residual small factors 同样只含 `N` 的非因子。

所以 A020 的最后一个 source-hypothesis 缺口在实际 caller 中关闭。

重要区别：这不是“非互素 discrepancy 没有解”。后者对 expected term 是错误论证；正确理由是非互素素数从物理筛 prime set 起就没有进入这些 Buchstab exposed slots。

---

## 3. 两层 Buchstab 的真实符号与完整第二素数层

对正 box `A={N-rq}`，A021 给出确定性
\[
|\mathcal A_d|\le x/d+1.
\tag{6}
\]

第一次冻结：
\[
-S(\mathcal A_\ell,\ell)
=-S(\mathcal A_\ell,L_0)+E_1,
\qquad E_1\ge0.
\tag{7}
\]

第二次在第二素数 packet `Y_0\le p<Y_1` 冻结：
\[
S(\mathcal A_{\ell p},p)
=S(\mathcal A_{\ell p},Y_0)-E_2,
\qquad E_2\ge0.
\tag{8}
\]

合并 (4)、(7)、(8)，全局负号下的精确骨架是
\[
-S(\mathcal A_\ell,\ell)
=
-S(\mathcal A_\ell,z)
+
\sum_p S(\mathcal A_{\ell p},Y_0)
+E_1-\sum_pE_2.
\tag{9}
\]

因此做坏表示上界时：

- `+E1` 必须保留；
- `-E2` 是有利负项，可丢弃但会把上界放宽至多 `sum E2`；
- 不能把 `E2` 再错记成一个必须额外加上的正主项。

旧 second-prime 层必须覆盖整个
\[
1/20\le v<s,
\tag{10}
\]
否则 A022 的 telescoping 不能重构原第一层 lower main term。

A019 已证明在 repaired medium 域中，把第二 exposed prime 放入两个 side slots 中容量较大的一边，承载后最小余量为
\[
\frac{\vartheta(s)-\lambda-3s}{2}
\ge0.074999999.
\tag{11}
\]
因此**完整旧层** (10) 都有 source assignment；后峰 improved 区域只是其中被替换得更强的一小块，不会因为只计算 gain region 而漏掉其余第二素数项。

---

## 4. Heath--Brown factor cells：真实 medium 范围与 no-medium 补集

SOURCE_TRANSFER 实际采用
\[
\varepsilon=10^{-10},\qquad \lambda=20\varepsilon,
\]
并继承 G853 的 repaired medium classification：
\[
\boxed{4\varepsilon\le\nu\le1/3-4\varepsilon.}
\tag{12}
\]

这不是 Lichtman literal upper-layer 范围的逐字重述，而是项目为了获得固定正 factor-cap reserve 后采用的 caller 分类。尤其不再把 `\nu\in[\varepsilon,2\varepsilon)` 强塞进
\[
A=\nu-2\varepsilon
\]
的 split；这些极小 factors 被分类为 small。

### medium branch

有至少一个 medium factor 时优先选择一个作为 `U=x^nu`，并调用 Proposition 5.2。旧层或 improved 层统一有四个 source-inequality 正余量
\[
\varepsilon,
\quad28\varepsilon,
\quad22\varepsilon,
\quad247\varepsilon/8.
\tag{13}
\]

old second-prime strip 用 (11) 的 larger-side assignment 全覆盖。

### no-medium branch

若没有任何 factor 落在 (12)，G853 的几何给出：每个 prime expansion 恰有一个 large factor，剩余至多十个 small factors，所以
\[
M\le x^{40\varepsilon}.
\tag{14}
\]
总 source modulus 在当前 transfer 中至多
\[
Q\le x^{153/256-20\varepsilon}.
\tag{15}
\]
Lichtman Proposition 3.2 允许
\[
Q\le (x/M)^{2/3-3\varepsilon}.
\]
两边的 exponent gap 为
\[
(1-40\varepsilon)(2/3-3\varepsilon)
-(153/256-20\varepsilon)
=
\frac{53}{768}-\frac{29}{3}\varepsilon+120\varepsilon^2.
\tag{16}
\]
A039 用精确分数重算得到
\[
(16)=0.06901041570000001\ldots>0.
\]
这是固定大余量，不靠日志因素救端点。

medium 有则先走 Proposition 5.2；否则走 Proposition 3.2。这是对 Heath--Brown factor cell 的 priority partition，不会把同一物理表示算两次，也没有 uncovered cell。

---

## 5. 后峰 improved region 的 `C>0`：最薄端点敌对检查

后峰证书使用
\[
s_0=0.11251,
\qquad s_1=7/50,
\]
以及两段下边界和共同上边界；在整个区域中
\[
\vartheta(s)=\frac{1+s}{2},
\qquad
\vartheta(s+v)=\frac{57}{64}-\frac32(s+v).
\]

improved assignment 取
\[
t=s+v,
\quad
A=\nu-2\varepsilon,
\quad
C=\vartheta(t)-t-\nu-18\varepsilon.
\tag{17}
\]
这里 `C>=0` 是 A019 指出的真实 applicability guard，不能省略。

因为每个后峰分片的相关表达式都是仿射的，检查 `(s,v)` 顶点及 `nu` 两端即可覆盖整片。A039 重新用 exact `Fraction` 检查得到：

\[
\boxed{\min A=2\varepsilon=2\times10^{-10}>0,}
\tag{18}
\]
\[
\boxed{\min C=
\frac{162479}{15000000000}
=1.0831933\ldots\times10^{-5}>0.}
\tag{19}
\]

同时有
\[
107/480-(s+v)\ge13/3000000>0,
\tag{20}
\]
\[
\vartheta(s+v)-\vartheta(s)\ge3/2000000>0.
\tag{21}
\]
所以这里不是 `C=0` 的 unit endpoint，而是真正 interior fixed-margin cell；packet endpoint 的 `o(1)` 扰动可由 (19) 吸收。

A019 对 improved branch 的“不能覆盖 full strip 所有 medium `nu`”警告仍然有效；本题没有越界。我们只在后峰 region 使用 improved assignment，其余 second-prime strip 退回 old larger-side assignment。

---

## 6. 冻结误差与 fixed-level factorization

packet relative width取
\[
\kappa=(\log x)^{-B}.
\]
A021 的全包计数给
\[
\sum E_1\ll \kappa x+\kappa L^2,
\tag{22}
\]
\[
\sum E_2\ll \kappa x+\kappa LY^2.
\tag{23}
\]
在 `s<=7/50, v<s` 上，
\[
L^2\le x^{7/25+o(1)},
\qquad
LY^2\le x^{21/50+o(1)}.
\tag{24}
\]
故 `+1` 计数部分有至少 `29/50` 的固定幂次余量；主导 `kappa x` 则可通过先选固定大 `B` 获得任意所需的 fixed log saving。

另一方面，A020 的 fixed common residual level
\[
D=T/(L_1Y_1)
\tag{25}
\]
使 modified sieve weight 的 well-factorable split 与 running `ell,p` 无关；SOURCE_TRANSFER §6 还给出 `T/(ell p)` 与 (25) 的相对差只有 `(1+\kappa)^2`，归一化 sieve argument 的变化为
\[
O(\kappa/\log x)=o(1).
\tag{26}
\]

因此冻结与 fixed-level 操作只产生可统一压进最终 `o(1)` 的误差；它们**不**支付固定 `lambda` shrink。后者必须单独计数，见 §8。

---

## 7. 主项常数、recurrence 与一次计数完全一致

A022 重算了 local density。对 squarefree `(d,N)=1`，单位 residue pairs 中
\[
rq\equiv N\pmod d
\]
的密度为
\[
g(d)=1/\varphi(d).
\tag{27}
\]

由 Euler product 与 Mertens，
\[
V_N(y)\sim\frac{2e^{-\gamma}C(N)}{\log y}.
\]
与线性筛 `F=2e^\gamma\Phi` 或 `f=2e^\gamma\phi` 相乘后，公共 local coefficient 正是
\[
\boxed{4C(N)}.
\tag{28}
\]
没有额外 orientation factor 2；`r<=q` 已在物理 `B_a` 定义中 once-counted。

固定旧层
\[
d_s=\vartheta(s)-\lambda-s
\]
时，
\[
\frac d{dv}\frac{\phi(d_s/v)}v
=-\frac{\Phi((d_s-v)/v)}{v^2}.
\tag{29}
\]
因此完整 old second-prime layer 在共同端点 telescopes 回原 first-layer lower term。

不能把含 `theta(s+v)` 的 new level 直接代入 (29)；正确组织是：

1. 先用完整 old layer telescoping；
2. 只在 improved region `R` 把 old upper estimate 点态换成 new upper estimate；
3. 将差保留成正二维 gain
\[
E_{\mathcal R,\lambda}
=4\iint_{\mathcal R}
\frac{W_\lambda(s)}{s v^2}
\{\Phi(u_0)-\Phi(u_1)\}\,ds\,dv.
\tag{30}
\]

后峰 `s<7/50<25/128`，所以 `theta(s)=(1+s)/2`。而证书在较难的 `a_0=1.75099` 已有
\[
1/a_0-(\vartheta(s)-\lambda)
\ge0.0011054908\ldots>0.
\]
A039 对更强点 `a_1<a_0` 重算得到更大的
\[
1/a_1-(\vartheta(s)-\lambda)
\ge0.0011074478\ldots>0.
\tag{31}
\]
故 retained outer endpoint 确实是 `theta(s)-lambda`，于是
\[
W_\lambda(s)=
\log\frac{1+s-2\lambda}{1-s+2\lambda}
\]
在整个后峰区域合法。

---

## 8. 数值 gain、固定 shrink 与 `a=1.750984` 正余量

A024 独立核验了 postpeak finite lower sum 的方向，给出
\[
E_{\rm post}>0.000660795521136.
\tag{32}
\]
该证书只给**下界**，没有把 full integral 错当成双向窄区间。

固定 source shrink `lambda=20epsilon` 的 first-layer 损失不是 `o(1)`，父级已经显式支付：
\[
\mathcal L_\lambda
\le
\lambda(s_0^{-2}-s_1^{-2})
=
\frac{69414999}{1240533009800000}.
\tag{33}
\]

在 `a_0=1.75099`，支付 (33) 后仍有
\[
E_{\rm post}-(K(a_0)-1.9728)-\mathcal L_\lambda
>\frac{59985903}{10^{12}}.
\tag{34}
\]

对
\[
a_1=1.750984<a_0
\]
用 `Delta>=0` 与 `log(1+t)<=t` 的纯有理转移，baseline 增量至多
\[
K(a_1)-K(a_0)
\le
\frac{218873}{3911375000}.
\tag{35}
\]
而 gain region 的 outer support 由 (31) 仍完整保留。因此
\[
\begin{aligned}
&E_{\rm post}-(K(a_1)-1.9728)-\mathcal L_\lambda\\
&>
\frac{59985903}{10^{12}}
-
\frac{218873}{3911375000}\\
&=
\boxed{\frac{126034890773}{31291000000000000}}
>4.0278\times10^{-6}.
\end{aligned}
\tag{36}
\]

记
\[
\delta_*:=
\frac{126034890773}{31291000000000000}.
\]
于是主系数满足严格的
\[
K(a_1)+\mathcal L_\lambda-E_{\rm post}
<1.9728-\delta_*.
\tag{37}
\]

这是固定正余量，不是网格精度或一个趋零 margin。

---

## 9. 误差如何由固定正余量吸收

(37) 已经支付唯一固定不消失的 source shrink `mathcal L_lambda`。其余当前接入中的恢复项均是 `o(1)` 或任意 fixed logarithmic saving：

- Proposition 5.2/3.2 aggregate discrepancy：可预先要求足够大的 fixed log saving；
- packet/material labels：只有 polylogarithmic 数量，由上述 saving 支付；
- `E1,E2` freezing：由 (22)--(24)；
- common-level/cutoff rounding：由 (26)；
- local Mertens/PNT、遗漏大素因子 `p|N` 的 Euler-product tail、固定端点 cleanup：按 SOURCE_TRANSFER/G854 为 `o(1)`；
- no-medium `+1` 或 source range 端点：有 (16) 的固定幂次 reserve。

所以可以先固定所有 source/log 参数，再取 `N` 足够大，使这些 normalized errors 的绝对总和小于例如
\[
\delta_*/2
=2.0139159\ldots\times10^{-6}.
\tag{38}
\]
这留下仍固定正的最终余量。A039 的 exact endpoint script 也核得 (38) 为正。

因此，在下述 imported inputs 全部有效的前提下，确有
\[
B_{a_1}(N)
\le
(1.9728-\delta_*/2)
C(N)\frac{N}{(\log N)^2}
\]
对充分大固定偶数 `N` 成立，从而完成 §1 的严格 subtraction。

---

## 10. 依赖清单与尚未在 A039 重证的事项

### 本题直接闭合/核验

1. A020 exposed-prime coprimality 缺口：由物理 `P_N` guard 闭合。
2. actual medium caller range 是 (12)，不是 literal source 最低端；small/medium 分流无负 cap。
3. 后峰 improved region 对**全部** medium `nu` 有 strict `C>0`，最小值为 (19)。
4. full second-prime strip 由 old assignment 覆盖；gain 只在合法后峰子区替换。
5. no-medium complement 的 source exponent gap (16) 为固定正数。
6. freezing signs、全包误差、fixed level 与实际 weight 的固定三数组接口相容。
7. `4C(N)`、orientation=1、old recurrence 与 `W_lambda` 的适用域在后峰区域相容。
8. `a_0 -> a_1` 的固定正余量 (36) 与所有上述 source guards 同时成立。

### 作为明确输入引用，A039 未重新证明

1. **Lichtman primary theorems**：Proposition 5.2、Proposition 3.2、Definition 1.3 与 §6.1 modified sieve weights。A039 使用 G851/A019/A020 已核过的 source interfaces，不重证论文。
2. **G851--G854 repaired analytic module**：rough Siegel--Walfisz、two-log removal、divisor-tail normalization、separation、prime-power/terminal cleanup。特别是使用的是项目 repaired theorem，不声称 Bado preprint Proposition 4.5 原文可直接无修补套用。
3. **G895 baseline physical bad-count theorem**：once-counted `B_a`、baseline `K(a)` 与全局 box/main-term assembly。
4. **A024 numerical certificate**：只引用其 postpeak gain finite lower bound方向与数值。
5. **Li fixed-target Chen-count lower theorem**：最终 `1.9728` 下界作为外部 published input；A039 未重新核验其全文证明。

因此最准确的状态是：

> **A039 的“构造式完整接入”在列明输入下 PASS；未发现 A019--A024 拼接后的新接口障碍。受限表示 (2) 可作为这些输入的严格推论，但本 Chat 不把未重证的上游模块重新认证为独立定理。二元哥德巴赫仍 OPEN。**

---

## 11. 可复核的小检查

`outputs/A039/endpoint_check.py` 只用 Python 标准库 `fractions.Fraction`，检查后峰分片顶点、medium `nu` 两端及更强点 outer support。输出包括：

- `q3_min = 162479/15000000000`；
- `q1_min = 1/5000000000`；
- `old_cover_min = 74999999/500000000`，对应 larger-side reserve 的一半 `0.074999999`；
- `t_cap_min = 13/3000000`；
- `outer_a1_min = 121195218873/109436500000000`；
- `level_gain_min = 3/2000000`；
- `no_medium_gap = 172526039250000003/2500000000000000000`；
- `stronger_margin = 126034890773/31291000000000000`。

脚本结果：`PASS`。
