# A042 — 合并不相交增益区域并改善受限指数

交付状态：FINAL

数学状态：
- **PROVED（局部合并/系数层）**：rising 与 postpeak 两个增益区域在真实 `(s,v)` 支撑上严格不相交；在 A019 的 medium 源参数域 `4ε <= ν <= 1/3-4ε` 内，两区均满足旧层 side-slot 容量与 improved `Q3` 正容量，并继承 Proposition 5.2 四条指数约束的正余量。
- **PROVED（条件系数候选）**：在 Route443 声明的解析传递输入及 A021–A024 各自适用域下，两区增益可相加，而固定 `λ` 的第一层 shrink/outer-slice 损失在两区 `s`-投影并集上只支付一次。由此得到新候选
  \[
  a_2=1.7509824,
  \]
  其合并系数余量严格大于 `10^-6`。
- **CONDITIONAL（端到端受限表示）**：本结果不把该候选升级成完整受限定理。A020 仍把 Proposition 5.2 的 exposed-prime `(ell,N)=(p,N)=1` support 证书列为未闭合；A019 也明确要求本处只在 repaired medium 域使用。二元哥德巴赫更不由此推出。

## 1. 两个区域的真实支撑严格不交

记
\[
\varepsilon=10^{-10},\qquad \lambda=20\varepsilon=2\cdot10^{-9},\qquad
\delta=10^{-6},\qquad p_*:=\frac{25}{128}.
\]

### rising 区

Route443 的 rising 证书使用
\[
s_r^- = \frac19+\delta,
\qquad
s_r^+ = \frac{147}{1280}-3\delta,
\]
以及
\[
\frac{1-s}{11}+\delta\le v\le p_*-s-\delta.
\tag{1}
\]

### postpeak 区

Route442/A024 的 postpeak 区从
\[
s_p^- =0.11251=\frac{11251}{100000}
\]
开始。直到
\[
s_\times=\frac{147}{1280}+\frac\lambda5
\]
之前，下边界是
\[
v\ge p_*-s+\delta.
\tag{2}
\]
而
\[
s_r^+<s_\times
\]
因为二者相差 `3δ+λ/5>0`。

因此凡是两个 `s`-投影发生重叠的地方，postpeak 仍处于 (2) 这一分支。由 (1)–(2)，
\[
v_{\rm rise}\le p_*-s-\delta
< p_*-s+\delta\le v_{\rm post}.
\]
中间有严格宽度
\[
2\delta=2\cdot10^{-6}.
\]
所以
\[
\boxed{\mathcal R_{\rm rise}\cap\mathcal R_{\rm post}=\varnothing.}
\]
不存在同一个第二素数盒被两次记作增益。

更强地，令 `t=s+v`。精确有理数检查给出
\[
\frac{19000189}{99000000}
\le t_{\rm rise}\le
\frac{390623}{2000000}
=\frac{25}{128}-\delta,
\tag{3}
\]
而 postpeak 满足
\[
\frac{390627}{2000000}
=\frac{25}{128}+\delta
\le t_{\rm post}\le
\frac{668737}{3000000}.
\tag{4}
\]
因此 rising 完全在 anatomy peak 前，postpeak 完全在 peak 后，中间同样留出 `2δ` 的 `t`-间隙。这也保证两区使用的 `theta(t)` 分支不会混淆。

## 2. 两区的 source capacity 条件

这里只在 A019 审计通过的 repaired medium 域
\[
4\varepsilon\le\nu\le\frac13-4\varepsilon
\tag{5}
\]
使用 source assignment；不把结论扩到 literal source 的更低 `ν` 端点。

### 2.1 旧层完整 second-prime strip 的 side-slot 容量

在整个合并 `s`-投影
\[
\frac19+\delta\le s\le\frac7{50}
\]
上均有
\[
\vartheta(s)=\frac{1+s}{2}.
\]
沿 A019/Route443 的记号
\[
d=\vartheta(s)-\lambda-s,
\qquad A=\nu-2\varepsilon,
\qquad C=d-\nu+2\varepsilon,
\]
有 `A+C=d`。把第二素数放入较大的 side slot，则对整个 `v<s` strip
\[
\max(A,C)-v\ge\frac d2-v
\ge\frac{\vartheta(s)-\lambda-3s}{2}.
\]
最差在 `s=7/50`，得到精确下界
\[
\boxed{
\max(A,C)-v\ge
\frac{74999999}{1000000000}>0.}
\tag{6}
\]
因此 rising 与 postpeak 都没有旧层 slot-capacity 冲突。

### 2.2 improved slot-2 的 residual `Q3` 容量

improved assignment 中
\[
C_{\rm imp}=\vartheta(t)-t-\nu-18\varepsilon.
\]
在 (5) 内取最坏 `ν=1/3-4ε`。

对 rising，由 (3) 有 `theta(t)=(1+t)/2`，且最大 `t=p_*-δ`，所以
\[
C_{\rm imp,rise}\ge
\frac{1-3(p_*-\delta)}6-14\varepsilon
=
\boxed{\frac{1035163729}{15000000000}}
>0.069.
\tag{7}
\]

对 postpeak，由 (4) 及该区分支
\[
\vartheta(t)=\frac{57}{64}-\frac32t,
\]
最大
\[
t=\frac{25}{96}-\frac{s_p^-}{3}-\delta
=rac{668737}{3000000}.
\]
故
\[
C_{\rm imp,post}\ge
\frac{57}{64}-\frac52\frac{668737}{3000000}
-\frac13-14\varepsilon
=
\boxed{\frac{162479}{15000000000}}>0.
\tag{8}
\]
这重现了 Route442 的最薄 postpeak residual margin，并给出 rising 的大余量。

A019 已逐项核对 Lichtman Proposition 5.2 的四条指数条件，在 (5) 中相对原文右端的余量分别为
\[
\varepsilon,\quad 28\varepsilon,\quad 22\varepsilon,\quad \frac{247}{8}\varepsilon.
\tag{9}
\]
本题没有改变 `A,C,t,kappa` 的 source algebra；(7)–(8) 只补上两区各自真正需要的 nonnegative side-cap。故在 A019 的声明域内，两区均满足 source-capacity 条件。

## 3. 为什么两份增益可直接相加而第一次扣除不重复

A021 已核对 Buchstab 两次冻结的精确符号：第一层的 `E1` 是正误差，第二层冻结损失 `E2` 也有固定方向；A022 已核对旧 second-prime integral 对第一下筛主项的微分递推，并确认物理 `r<=q` 一次计数没有额外 orientation factor 2。

对固定 `s`，旧 second-prime strip 的积分是对 `v` 的线性积分。只在某个子区域把旧上层 level 替换为 improved level，得到一个非负局部增益 integrand。由于第 1 节已证
\[
\mathcal R_{\rm rise}\cap\mathcal R_{\rm post}=\varnothing,
\]
所以同时替换两区时
\[
E_{\rm union}=E_{\rm rise}+E_{\rm post}.
\tag{10}
\]
没有任何 `(s,v)` packet 被两次改善，也没有第一次 Buchstab subtraction 被重复执行。

这里的关键区别是：**二维增益按不交区域相加；固定 `lambda` 的第一层降级只按 `s` 支付一次。**

## 4. 统一 shrink、outer truncation 与第一次扣除

两区的 `s`-投影重叠并连成一个区间：
\[
[s_r^-,s_r^+]\cup[s_p^-,7/50]
=
\left[\frac19+\delta,\frac7{50}\right].
\tag{11}
\]
因此无需把 rising 和 postpeak 的 shrink loss 各付一次。

SOURCE_TRANSFER §8/A023 使用的逐点比较是
\[
0\le c_0-c_\lambda\le\frac{2\lambda}{s^3},
\]
其中 positive-part 截断同时覆盖 `L in (theta(s)-lambda,theta(s))` 的外层切片。在 (11) 上 `theta(s)=(1+s)/2`；相关线性筛下函数参数落在其标准有界区间，`phi` 单调且 `1/2`-Lipschitz，因此同一证明可直接在整个并集积分。

于是合并后的**唯一**固定 shrink/outer-slice 损失为
\[
\mathcal L_{\rm union}
\le
\lambda\left((s_r^-)^{-2}-(7/50)^{-2}\right)
=
\boxed{
\frac{587581999919}{9800176400793800000}}
<5.996\cdot10^{-8}.
\tag{12}
\]

若从 Route442 已支付的 postpeak 损失出发，只需额外支付左端新增的
\[
\mathcal L_{\rm extra}
=
\lambda\left((s_r^-)^{-2}-(s_p^-)^{-2}\right)
=
\boxed{
\frac{506410160380}{126587279540271385081}}
<4.001\cdot10^{-9}.
\tag{13}
\]

对下面的新候选 `a2`，outer cutoff 也有很大的严格余量。因为 `theta(s)-lambda` 在 (11) 的最大值出现在 `s=7/50`，
\[
\frac1{a_2}-\left(\frac{57}{100}-\lambda\right)
=
\boxed{
\frac{151565273591}{136795500000000}}
>0.0011079.
\tag{14}
\]
因此 `W_lambda(s)` 的 outer endpoint 在整个合并条带上仍合法。

## 5. 合并增益的严格下界

A024 对 postpeak 有独立精确有理数下界
\[
E_{\rm post}\ge
\frac{330397760568319220442877401}
{500000000000000000000000000000}.
\tag{15}
\]

Route443 的 rising rational-rectangle certificate 给出
\[
E_{\rm rise}>rac{11927107}{10^{12}}.
\tag{16}
\]
本题静态重查了 rising 代码的几何方向：`low(s)` 与 `high(s)` 都随 `s` 递减，代码取 `v_l=low(s_l)`、`v_h=high(s_h)`，故每格是内接矩形；`u0,u1` 对 `s,v` 均递减，所取 common interval 是每一点真实 `[u0,u1]` 的公共子区间；`W_lambda` 用左端、`1/(sv^2)` 用右端，均是向下取。其导数下包络正是 A024 已独立审过方向的 parent machinery。

尝试在当前 Local Shell 的 workbuddy Python 中复跑该 interval engine 时缺少 `mpmath`；按任务规则未安装环境。故 (16) 的数值仍按 Route443 finite certificate 导入，而不是声称本题做了第二份独立 interval 重算。

由 (10)、(15)、(16)，
\[
\boxed{
E_{\rm union}>
\frac{336361314068319220442877401}
{500000000000000000000000000000}}
>0.000672722628136638.
\tag{17}
\]

## 6. 新候选 `a=1.7509824`

先取 Route442/A023 已验证的强点
\[
a_1=\frac{218873}{125000}=1.750984.
\]
其 postpeak-only 修正后严格余量已有
\[
M_{\rm post}(a_1)>
\frac{126034890773}{31291000000000000}.
\tag{18}
\]

加入 rising 增益并只支付 (13) 的新增 `s`-区间 shrink，得到
\[
\begin{aligned}
M_{\rm union}(a_1)
&>M_{\rm post}(a_1)
+rac{11927107}{10^{12}}
-\mathcal L_{\rm extra}\\
&=
\boxed{
\frac{6318234636329190401643896101871}
{396104256409463191056957100000000000}}\\
&>1.59509\cdot10^{-5}.
\end{aligned}
\tag{19}
\]

现在选
\[
\boxed{
a_2=\frac{273591}{156250}=1.7509824.}
\tag{20}
\]

沿 A023/Route442 的同一单调转移，因为 `Delta(L)>=0` 于该邻域，且 `a2<a1`，
\[
K(a_2)-K(a_1)\le K_0(a_2)-K_0(a_1).
\]
再由 `log(1+t)<=t`，
\[
K_0(a_2)-K_0(a_1)
\le
\frac{4a_2(a_1-a_2)}{a_2-1}
=
\boxed{\frac{273591}{18334531250}}
<1.492218\cdot10^{-5}.
\tag{21}
\]

故最终合并系数余量满足
\[
\begin{aligned}
M_{\rm union}(a_2)
&>
\frac{47816388923446289930727132834605011}
{46479269551342820301814403071100000000000}\\
&>\boxed{1.028768\cdot10^{-6}}>10^{-6}.
\end{aligned}
\tag{22}
\]

因此 `a=1.7509824` 是一个具有明确固定正余量的新候选。对应受限表示指数若最终解析接口全部闭合，将是
\[
r\le q^{0.7509824}.
\]
本题**不**把这句话提升为已证受限定理。

精确算术与断言保存在 `outputs/A042/combine_check.py`，运行得到 `A042_EXACT_CHECK_PASS`。

## 7. A019–A024 的适用域账目

- **A019：CONDITIONAL_PASS。** 本题只使用其 repaired medium 域 `4ε<=ν<=1/3-4ε`；不扩到 `ν<2ε` 的 literal source 端点。其旧层全 strip slot assignment 与四条 Proposition 5.2 指数余量在该域内可用；improved slot 另需 `C>=0`，已由 (7)–(8) 独立核实。
- **A020：PARTIAL_PASS。** 固定 worst-endpoint factorization、support restriction、unique exposed-prime fusion 与 aggregation independence 均可用；但 exposed-prime arrays 是否显式支持 `(ell,N)=(p,N)=1` 尚缺证书。因此本题不能据系数余量直接宣称完整 Proposition 5.2 接入完成。
- **A021：PASS（局部）**。两层 Buchstab 符号、`|A_d|<=x/d+1` 与冻结误差方向可用于本题的“不重复第一次扣除”会计。
- **A022：PASS（局部）**。`4C(N)`、一次计数、旧层 differential recurrence 与 `W_lambda` outer normalization 在 `theta(s)=(1+s)/2` 且 retained endpoint 合法时成立；(11)、(14) 正好处于其适用域。
- **A023：PASS（条件式）**。positive-part shrink lemma 确实同时支付 level shrink 与 outer slice；有理数 `K` 转移可用。本题把同一逐点证明积分到更大的连续 `s`-并集，不重复付款。
- **A024：PASS（postpeak 数值环）**。只用于 (15) 的有限下界方向和精确有理数值，不把它当作完整 Route442 解析证明。

## 8. 实际作用与剩余缺口

本题完成了任务要求的核心合并：

1. rising/postpeak 的二维支撑严格不交，且 `t=s+v` 分别严格位于 peak 两侧；
2. 两区 source capacity 均有显式正余量；
3. 两份增益可以线性相加；
4. 第一层 shrink、outer truncation 和第一次扣除统一会计后，固定 `lambda` 损失只在 `s`-并集上付一次；
5. 得到具有 `>10^-6` 固定余量的新系数候选 `a=1.7509824`。

但是端到端受限定理仍至少受 A020 的 exposed-prime coprimality support 缺口约束；此外所有 imported source theorem、固定目标恢复与 A019 的 medium-domain 条件仍须保持。最小后继仍应优先追 A020 指出的原始 `a(ell),b(p)` 定义，确认 Buchstab exposed primes 是否已经限制为不整除 `N`；若是，则该 source-interface 缺口可局部关闭而无需新的分布估计。

本结论不涉及消去 semiprime `r` 的最终障碍，因此不构成二元哥德巴赫证明。
