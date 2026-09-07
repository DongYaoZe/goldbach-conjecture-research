# Route448 / U85 — 按精确导子合并字符，扩大可删除范围

日期：2026-09-07。接续电脑实际最新记录 U84。
状态：**PROVED_FROM_STATED_FIXED_ATOM_INPUTS**。本轮给出完整有限群分解及固定目标恢复证明；不是二元哥德巴赫证明。数值诊断只核对有限实例。

本轮主结果：U81 逐字符取绝对值产生的 \(Y^{3/2}/c\)，可以在保留同一精确导子的全部字符后改为 \(Y/c\)。因此低残余字符导子的二次型满足
\[
 |\mathcal C_{\le Y}|
 \ll P G^2H^2Y\,N^{o(1)},\qquad
 \left({P\over H^2}|\mathcal C_{\le Y}|\right)^{1/2}
 \ll {N\over H}\sqrt Y\,N^{o(1)}.                 \tag{85.1}
\]
取 \(Y=H^{9/5}\)，对原 \(T\) 的误差预算为 \(NH^{-1/10+o(1)}\)。
U82 在相同预算下只能取 \(Y=H^{6/5}\)。更一般地，任意固定 \(0<\theta<1\) 都可取
\[
 Y=H^{2-2\theta}.                                 \tag{85.2}
\]
这不是单个字符的 Gauss 界变强，而是避免破坏精确投影内部的相消。

## 1. 原始物理输入和适用边界

固定偶数 \(N\)，\(\beta\) 属于 \((9/16,7/12)\) 的一个固定紧子区间。令
\[
 P=N^\beta,\quad Q=N^{1/2},\quad H=P/Q,\quad
 R=H^2,\quad G=Q/R.
\]
于是 \(RG=Q,\; PG=N/H,\; G/H^4=N^{7/2-6\beta}\) 在这个紧子区间上一致趋于无穷。
\(R\) 指物理 residual 长度，不是 Vaughan 截止。

采用 Route447 的 A016/G923 固定 atom：
\[
 T={1\over H}\sum_{n\in I_P}\Lambda(n)
 \sum_{\substack{q=r\pi\in\mathcal Q_{\rm phys}\\h\ne0}}
 a_{q,h}1_{(n,q)=1}e_q(Nh\bar n),                 \tag{85.3}
\]
其中 \(I_P\subset(P,2P]\)，每个 \(q\asymp Q\) 只计一次；
\(r\asymp R\) 平方自由且 \(\Omega(r)=7\)，\(\pi\asymp G\) 是唯一大素因子，且大于全部 residual。
保留实际的 one-count、截断条件和符号，不要求 \(a_{q,h}\) 可分离。所需包络为
\[
 |a_{q,h}|\le M_N w(|h|/H),\quad M_N=N^{o(1)},\quad
 w(t)=(1+t)^{-s},\quad s>2.                       \tag{85.4}
\]
这里 \(a_{q,h}\) 不依赖 hard 变量 \(n\)；这是已声明的固定 atom 输入。
应用到未分离的原始表达式时，必须另行满足相同的分离与恢复条件。本文没有重新证明所有上游 atom 化步骤。

我们从 (85.3) 直接出发，不需要把一个模 \(q\) 的 Vaughan 预迹对象识别为模
\([q_1,q_2]\) 的完成对象，也不需要先后施加未说明可交换的两种频率截断。

## 2. 先支付真素数幂，保留正确单位条件

\((P,2P]\) 中指数至少 2 的素数幂至多 \(P^{1/2}N^{o(1)}\) 个。
(85.4) 及 \(\sum_{h\ne0}w(|h|/H)\ll H\) 给出
\[
 |T_{\rm pp}|\ll QP^{1/2}N^{o(1)}
 =N^{1/2+\beta/2+o(1)}.                          \tag{85.5}
\]
因此以下用
\[
 \vartheta_P(n)=(\log n)1_{\{n\in I_P,\;n\ {\rm prime}\}}
\]
代替 \(\Lambda(n)\)。因为 \(P/Q=H\to\infty\)，充分大时这些素数 \(n\) 大于全部 \(q\)。
于是 \((n,[q_1,q_2])=1\) 自动成立，包括后来约掉的 residual 素因子。
本文没有把原单位条件无说明地换为较弱的 \((n,C)=1\)。

Route447 的大素因子中心化及共享大素因子账本仍适用：
\[
 |T|\ll N^{o(1)}
 \left[
 QP^{1/2}+PR+P^{3/2}H^{1/2}
 +\left({P\over H^2}|\mathcal C_{\ne}|\right)^{1/2}
 \right],                                       \tag{85.6}
\]
其中 \(\mathcal C_{\ne}\) 是 ordered distinct-giant 二次型，两侧都满足
\(\pi_i\nmid Nh_i\)，hard 权重现为 \(\vartheta_P\)。
这里引用 Route447 §§2–5 的完整交叉项证明，而不是只引用其结论名称。
将 hard 权重限制到素数不会破坏这些绝对包络证明。

## 3. 每个 pair 的精确有效导子和 CRT 相位

对一个 active pair 记
\[
 r_1=ga,\quad r_2=gb,\quad (a,b)=1,\quad
 L_0=[r_1,r_2]=gab,\quad \Pi=\pi_1\pi_2,
\]
\[
 E=b\pi_2h_1-a\pi_1h_2,\quad A=NE,\quad
 z=(A,L_0),\quad c=L_0/z,\quad C=c\Pi,\quad A_*=A/z.
\]
两枚不同大素因子都不整除 \(A\)，故 \((A_*,C)=1\)。
令
\[
 L_1={L_0\over(N,L_0)},\qquad c={L_1\over(E,L_1)}. \tag{85.7}
\]
平方自由性保证第二个等式精确成立。

取 CRT 局部参数
\[
 A_c=A_*\bar\Pi\pmod c,\qquad
 A_{\pi_i}=A_*\,\overline{C/\pi_i}\pmod{\pi_i}.
\]
约定 \(c=1\) 时 residual 因子为 1。原相位精确为
\[
 e_{[q_1,q_2]}(A\bar n)
 =
 e_c(A_c\bar n)
 \prod_{i=1}^2 e_{\pi_i}(A_{\pi_i}\bar n).         \tag{85.8}
\]
这里第二侧的负号已经包含在 \(E\) 和各 \(A_{\pi_i}\) 中，不能再额外共轭一次。

## 4. 核心新引理：精确导子块的逐点公式

令 \(c\) 为任意平方自由整数，\((A_c,c)=1\)。对 \(p\mid c\)，写
\[
 a_p=A_c\,\overline{c/p}\pmod p,\quad
 z_p(n)=e_p(a_p\bar n),\quad
 m_p=-{1\over p-1},\quad k_p(n)=z_p(n)-m_p.
\]
由于逆元置换单位群，\(z_p\) 在单位群上的平均恰为 \(m_p\)；
\(k_p\) 的主字符系数为零。

对每个 \(f\mid c\)，定义
\[
 B_{c,f,A_c}(n)
 =\prod_{p\mid c/f}m_p\prod_{p\mid f}k_p(n)
 ={\mu(c/f)\over\varphi(c/f)}
  \prod_{p\mid f}\left(e_p(a_p\bar n)+{1\over p-1}\right). \tag{85.9}
\]
于是
\[
 e_c(A_c\bar n)=\sum_{f\mid c}B_{c,f,A_c}(n).      \tag{85.10}
\]

**(85.9) 恰好是 primitive conductor 等于 \(f\) 的全部字符的联合投影。**
证明：CRT 把单位群及其字符分成各素数坐标。\(m_p\) 只含主字符，
\(k_p\) 只含非主字符；素模上的每个非主字符都是 primitive。
所以恰在 \(p\mid f\) 的坐标选择非主字符，就是精确 conductor \(f\)。
这也处理 \(p=2\)：该坐标没有非主字符，\(k_2=0\)，含 2 的块自动为零。
\(c=f=1\) 时空乘积为 1。

逐点三角不等式只在已经合并好的素数局部因子上使用：
\[
 |k_p(n)|\le 1+{1\over p-1}={p\over p-1}.
\]
因此
\[
 \boxed{|B_{c,f,A_c}(n)|\le {f\over\varphi(c)}.}   \tag{85.11}
\]
这省去了 U81 在同一 \(f\) 上对约 \(f\) 个 Gauss 系数分别求绝对值时多付的
\(f^{1/2}\)。

若
\[
 B_{\le Y}(n)=\sum_{\substack{f\mid c\\f\le Y}}B_{c,f,A_c}(n),
\]
则
\[
 |B_{\le Y}(n)|
 \le {1\over\varphi(c)}\sum_{\substack{f\mid c\\f\le Y}}f
 \ll {Y\over c}N^{o(1)}.                         \tag{85.12}
\]
这里 \(\omega(c)\le14\)。对任何 \(Y\)，所有块绝对值之和还有统一界
\[
 \sum_{f\mid c}|B_{c,f,A_c}(n)|
 \le {\sigma(c)\over\varphi(c)}
 =\prod_{p\mid c}{p+1\over p-1}\le3^{14}.         \tag{85.13}
\]

注意：(85.12) 保留每个精确导子块内的全部字符。它不是对任意删选或重新加权的
单个字符子集的同样上界。原物理系数在整个块外，所以这里可以合法使用。

## 5. 重新证明所用的 exact-\(c\) 质量，不借完成频率

固定 residual pair。若其有效 residual conductor 为 \(c\mid L_1\)，必要条件是
\(d=L_1/c\mid E\)。设
\[
 u=bh_1,\quad v=ah_2,\quad d_0=(d,u,v),\quad d_1=d/d_0.
\]
逐素数考虑 \(d\mid u\pi_2-v\pi_1\)：
一个素数若只整除 \(u,v\) 中的一个则无解；同时整除两者则该条件自动；
其余素数给出
\[
 \pi_2\equiv vu^{-1}\pi_1\pmod {d_1}.
\]
因为 \(d\ll H^4\ll G\)，放宽为区间内整数后每个 \(\pi_1\) 对应
\(O(G/d_1)\) 个 \(\pi_2\)，包括同余类端点项。因此
\[
 \#\{(\pi_1,\pi_2):d\mid E\}\ll G^2d_0/d.        \tag{85.14}
\]

对任意 \(m\ge1\)，非零 \(h\) 的可除性质量满足
\[
 \sum_{\substack{h\ne0\\m\mid h}}w(|h|/H)\ll H/m. \tag{85.15}
\]
证明由单调函数的积分上界直接得到，对 \(m>H\) 也成立，没有额外的 \(+1\)。

展开 \(d_0=\sum_{e\mid d_0}\varphi(e)\)。由于 \((a,b)=1\)，
\(e\mid bh_1,\ e\mid ah_2\) 对每个 \(p\mid e\) 至少强制一个 \(h_i\) 被 \(p\) 整除。
(85.15) 给
\[
 \sum_{h_1,h_2}w_1w_2\,d_0\ll H^2\tau(d).
\]
从而 exact-\(c\) pair 的总包络质量至多
\[
 M_c(r_1,r_2)\ll {G^2H^2c\over L_1}\tau(L_1/c).  \tag{85.16}
\]
实际的 target masks、distinctness 与 one-count 限制只减少此上界。
以上包括全部非零 \(h\) 的无限 taper，无需把 \(h\asymp H\) 当成精确支撑。

## 6. residual lcm 的 harmonic 和及完整外层恢复

所需的另一个算术界是
\[
 \sum_{\substack{r_1,r_2\asymp R\\{\rm squarefree}}}
 {1\over L_1}
 =
 \sum_{r_1,r_2}{(N,[r_1,r_2])\over[r_1,r_2]}
 \ll N^{o(1)}.                                  \tag{85.17}
\]
给出证明以明确没有漏掉 residual 外层：
写 \(r_1=ga,\ r_2=gb\)，平方自由性使 \(g,a,b\) 两两互素。
展开 \((N,gab)=\sum_{d\mid N,\ d\mid gab}\varphi(d)\)，
把 \(d\) 的素因子分配到 \(d_g,d_a,d_b\)，再写
\(g=d_gg',a=d_aa',b=d_bb'\)。
固定分配和 \(g'\) 后，两个 dyadic harmonic 和
\(\sum1/a'\)、\(\sum1/b'\) 各为 \(O(1)\)，而 \(\sum1/g'\ll\log R\)。
系数 \(\varphi(d)/d\le1\)，分配和至多
\(\sum_{d\mid N}3^{\omega(d)}=N^{o(1)}\)。得 (85.17)。

在 \(\mathcal C_{\ne}\) 的 (85.8) 中用 \(B_{\le Y}\) 替换 residual 因子，
定义其精确低导子部分为 \(\mathcal C_{\le Y}\)。
先用 \(\sum_n\vartheta_P(n)\ll PN^{o(1)}\)，再用 (85.12)、(85.16)，得到
\[
 \begin{aligned}
 |\mathcal C_{\le Y}|
 &\ll PN^{o(1)}
 \sum_{r_1,r_2}\sum_{c\mid L_1}
 {Y\over c}{G^2H^2c\over L_1}\tau(L_1/c)\\
 &\ll PG^2H^2Y\,N^{o(1)}.                        \tag{85.18}
 \end{aligned}
\]
(85.17) 已支付**全部** residual pairs；所有 \(c\mid L_1\) 也已求和。
\(c=1\) 包含在证明中。

代入 (85.6) 的平方根，得 (85.1)。
由于 \(G^2H^4=N\)，还可写为
\[
 |\mathcal C_{\le Y}|\ll PN\,{Y\over H^2}N^{o(1)}.
\]
取 \(Y=H^{2-2\theta}\) 正好给 \(PNH^{-2\theta+o(1)}\) 的协方差预算。

这里的 \(\mathcal C_{\le Y}\) 是二次型的精确部分；
导子依赖一对 labels，本文没有虚构一个相应的线性子和 \(T_{\le Y}\)。
平方根表示它在 (85.6) 中的已支付误差。

## 7. 把剩余核写成真正对应原问题的有限群张量

令 \(B_{>Y}=\sum_{f\mid c,\ f>Y}B_{c,f,A_c}\)，并定义
\[
 k_{\pi_i}(n)=e_{\pi_i}(A_{\pi_i}\bar n)+{1\over\pi_i-1}.
\]
在高导子部分中，把两枚 giant 因子由 \(e_{\pi_i}\) 换成 \(k_{\pi_i}\)。
由 (85.13)，这一步每个 pair 的差为 \(O(1/G)\)，其二次型总误差为
\[
 \ll P\,(QH)^2/G\,N^{o(1)}
 =P^2H^3N^{o(1)}.                               \tag{85.19}
\]
其平方根恢复仍为已支付的 \(P^{3/2}H^{1/2}\)。两个交叉补偿项及补偿平方项
都包含在展开 \((e_{\pi_1}+m_1')(e_{\pi_2}+m_2')\) 的 \(O(1/G)\) 界内。

所以可用以下核定义最终高导子二次型 \(\mathcal C_{>Y}^{\circ}\)：
\[
 W_{\lambda,f}(n)=
 {\mu(c/f)\over\varphi(c/f)}
 \prod_{p\mid f}
 \left(e_p\!\left(A_*\,\overline{C/p}\,\bar n\right)+{1\over p-1}\right)
 \prod_{i=1}^{2}
 \left(e_{\pi_i}(A_{\pi_i}\bar n)+{1\over\pi_i-1}\right),              \tag{85.20}
\]
\[
 \mathcal C_{>Y}^{\circ}
 =\sum_{\substack{\lambda=(q_1,h_1,q_2,h_2)\\
                  \pi_1\ne\pi_2,\;\pi_i\nmid Nh_i}}
 a_{q_1,h_1}\overline{a_{q_2,h_2}}
 \sum_{n}\vartheta_P(n)
 \sum_{\substack{f\mid c(\lambda)\\f>Y}} W_{\lambda,f}(n).            \tag{85.21}
\]
其中 \(A_*\,\overline{C/p}\pmod p\) 正好等于 §4 的
\(A_c\overline{c/p}\pmod p\)，所以没有更改 residual 相位。

(85.20) 在模 \(C=c\Pi\) 单位群上只含 primitive conductor **恰为 \(f\Pi\)**
的乘法字符。将它在非单位上延拓为零，其 additive Fourier 系数还满足
\[
 \widehat W_{\lambda,f}(t)=0
 \quad\hbox{若}\quad (t,f\Pi)>1.                  \tag{85.22}
\]
证明：若 \(p\mid f\Pi\) 且 \(p\mid t\)，CRT 分解中的该坐标为 \(k_p\)
的单位群完整和，恰为零。这个论证保留全部 CRT 逆元。

因此新的支持同时满足
\[
 f>H^{2-2\theta},\qquad c\ge f,\qquad
 (t,f\Pi)=1,\qquad (t,c)\mid c/f.                 \tag{85.23}
\]
因 \(c\ll H^4\)，最后一式进一步给
\((t,c)\ll H^{2+2\theta}\)。
这直接推出 residual-zero 和 giant-divisible additive columns 不存在；
无需先在不同坐标系中截断后再假设它们可交换。

## 8. U84 接口的必要修正

U84 的完整周期等距恒等式本身正确：任何单位模数函数乘子都保持 \(L^2\) 范数。
但其 (84.1)
\[
 V(n)=e_{r_1\pi_1}(Nh_1\bar n)
      \overline{e_{r_2\pi_2}(Nh_2\bar n)}
\]
已经包含 residual 相位；再乘 residual 投影 \(F^{>Y}\)，并不是原核在该投影下的表达式。
原核应为**纯 giant 因子**乘 residual 投影，或者使用 (85.20)，不能重复 residual 部分。

一个精确诊断：
\(N=2,r_1=3,r_2=5,\pi_1=17,\pi_2=19,h_1=h_2=1,n=23\)，
此时 \(c=15\)，额外的 residual 相位为 \(e(7/15)\ne1\)。
这只是否定物理接口识别，不否定其抽象范数等式。

在 U84 的 \(d=1\)、互素 residual 子族中，正确 CRT 周期可取
\(C=r_1r_2\Pi\)，不必用额外重复一次 residual 的 \(c\,r_1r_2\Pi\)。
较大数仍是一个合法周期，但不能拿它当作精确有效导子。
另：U78 §3 的 \(P=N^\beta<N^{1/2}\) 为方向笔误；
本 strip 实际是 \(P>N^{1/2}\)，同时 \(P<N\)。

U84 (84.5) 未给归一化的 \(NH^{-\theta}\) 目标，不能直接替代二次型目标
\(PNH^{-2\theta}\)。本文用 (85.21)、(85.24) 明确修复归一化。
以上均记入新报告；旧文件保持原样，避免静默更改历史。

## 9. 完整新恢复不等式与仍需证明的唯一输入

汇总 (85.5)、(85.6)、(85.18)、(85.19)，得到
\[
 \boxed{
 |T|\ll N^{o(1)}
 \left[
 QP^{1/2}+PR+P^{3/2}H^{1/2}
 +{N\over H}\sqrt Y
 +\sqrt{{P\over H^2}|\mathcal C_{>Y}^{\circ}|}
 \right].
 }                                                            \tag{85.24}
\]
前三项的 \(N\) 指数分别为
\(1/2+\beta/2,\;3\beta-1,\;2\beta-1/4\)，在闭端点分别至多
\(19/24,\;3/4,\;11/12\)。
对固定 \(0<\theta<1\) 及 \(Y=H^{2-2\theta}\)，它们均小于
\(NH^{-\theta}\) 的尺度，固定次数的对数恢复也可被幂次余量吸收。

剩余需要的是实际系数的估计
\[
 \boxed{|\mathcal C_{>H^{2-2\theta}}^{\circ}|
        \ll PNH^{-2\theta}N^{o(1)}.}             \tag{85.25}
\]
目前**没有证明 (85.25)**。这里 \(N\) 始终固定；hard 素数权重、
one-count、实际 \(a_{q,h}\) 及其相位都保留。

不能从投影内部的新合并界推断高导子部分也有同样小的总质量。
例如精确块的局部平均能量为
\[
 {1\over\varphi(c)}
 \sum_{(n,c)=1}|B_{c,f,A_c}(n)|^2
 ={f\prod_{p\mid f}(p-2)\over\varphi(c)^2}.        \tag{85.26}
\]
各块正交、全部能量和为 1。大 \(c\) 时高导子部分仍可保留主要能量。
这说明新的删层范围扩大了，但并未给出跨 physical pairs 的额外相消。
完整周期能量恒等式本身也不能排除所有有额外结构的短区间估计。

## 10. 依赖、诊断与接续

数学依赖：
- A016/G923 和 Route447 GIANT_CENTERING.md：固定物理 atom、包络、一次计数和中心化二次型恢复。
- U72/U76 的同余质量思路及 U70 的 harmonic lcm 思路，均在 §§5–6 重写为直接证明。
- U81/U82：比较基准，不作为新的 \(Y/c\) 引理的前提。
- 有限群字符的标准定义、正交及素模非主字符的 primitive 性：
  [NIST DLMF §27.8](https://dlmf.nist.gov/27.8)。
  本轮新的导子合并界、质量恢复和支持结论由本文推导，未作为文献结果引入。

check.py / check.json 的有限诊断：
- 用直接枚举字符的 Fourier 变换独立核对 (85.9)：14,682 个块值；
- 424 个块能量、1,872 个完整重构；
- 5,000 个含 residual/target gcd 的有理数 CRT 与有效导子实例；
- 139,356 个 giant 同余真假实例；
- 57 个应消失的 additive 频率；
- 有理数精确核对新旧阈值的恢复指数。
字符数值部分使用普通复数，最大误差约 \(5.12\times10^{-15}\)，不是区间证书。
CRT、有理数指数和同余判断使用精确整数/分数运算。
这些诊断没有替代 §§1–9 的无限参数证明。

接续：应从 (85.20)–(85.25) 的实际高导子协方差研究新的相消，
保持每个 \(f\) 的完整投影；不应退回逐字符的 \(Y^{3/2}\) 账本，也不应沿用
U84 中重复 residual 相位的对象。尚未闭合 U1，更未闭合二元哥德巴赫。
