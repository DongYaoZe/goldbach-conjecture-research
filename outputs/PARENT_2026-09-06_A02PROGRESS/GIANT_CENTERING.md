# U1：大素因子上的精确中心化与双大素因子 conductor 约化

日期：2026-09-06。状态：**PROVED_FROM_STATED_ATOM_INPUTS**。这是父会话在 A016/A037/A038 基础上新推导的组件定理；二元哥德巴赫与下文剩余相关估计仍 OPEN。有限检查另存 algebra_check.py/json；证明不依赖数值实验。

## 1. 声明输入，避免把恢复假设藏进结论

固定偶数 N，beta 位于 (9/16,7/12) 的固定紧子区间。采用 A016/G923 的原始 hard-prime packet，尚不作 Vaughan 分解：
\[
P=N^\beta,\quad Q=N^{1/2},\quad H=P/Q,\quad
R_{\rm res}=H^2,\quad G=Q/R_{\rm res}.
\]
这里 R_res 是物理 residual 尺度，**不是** Route445 的 Vaughan 截止 R。

物理 q=r*pi~Q，其中 r~R_res、pi~G 为素数，pi>全部本 cell 的 residual r；(r,pi)->q 单射。所有离散 one-count、target/local 条件和符号保留在 a_{q,h} 中。对固定已分离的 atom，
\[
T={1\over H}\sum_{n\in I_P}\Lambda(n)
 \sum_q\sum_{h\ne0} a_{q,h}1_{(n,q)=1}e_q(Nh\bar n).
\tag{1}
\]
假设已声明的真实 Poisson/bounded-atom 输入写成
\[
|a_{q,h}|\le M_N w(|h|/H),\qquad
w(t)=(1+t)^{-s},\quad s>2,\quad M_N=N^{o(1)}.
\tag{2}
\]
固定 material masks 可任意保留。G583/G857 的 C^12 衰减在支付固定阶 smooth 增长后允许此形式；无需 a_{q,h}=a_qc_h，也无需控制它沿 h 的变化量。A016 的分离与 (2) 是本定理的物理输入，本报告不借 A025 的射线接口代替它们。

所有求和始终固定 N；仅使用 sum_{n in I_P} Lambda(n) << P N^{o(1)}。任意已有固定次对数恢复均可吸收到以下固定幂余量中。若应用中的系数/恢复不满足这些明确输入，不得直接套用定理。

## 2. 一次 CRT 分解，中心化真实大素因子

对 (n,r*pi)=1，
\[
e_{r\pi}(Nh\bar n)
=e_r(Nh\bar\pi\bar n)\,e_\pi(Nh\bar r\bar n).
\tag{3}
\]
定义
\[
m_\pi(a)={c_\pi(a)\over\pi-1}
=\begin{cases}1,&\pi\mid a,\\-1/(\pi-1),&\pi\nmid a,\end{cases}
\]
其中 c_pi 是 Ramanujan 和；令
\[
k_\pi(a;x)=e_\pi(a\bar x)-m_\pi(a).
\tag{4}
\]
该平均确实是对 x mod pi 的单位群取平均，因为 x->bar x 是置换。因此 k_pi 在该群上平均为零。将 (3) 的第二因子分成平均与中心化部分，精确得到
\[
T=T_{\rm prin}+T_{\rm cent}.
\tag{5}
\]
这一次删除整个 giant-prime principal Fourier sector；若 q 平方自由，其内容等价于所有 primitive ancestor conductor 不含 pi 的字符总和。没有把诸多 residual 字符逐个取绝对值后相加。

重要的精确零值：
\[
\pi\mid Nh\quad\Longrightarrow\quad
k_\pi(Nh\bar r;n)=0.
\tag{6}
\]
故 T_cent 只含 pi不整除Nh。特别 pi|N 的整个中心化 packet 恒为零，而 residual 与 N 的 gcd 仍可任意大。

## 3. 主字符总量：比 A038 的逐 conductor 上界更直接

由 w 单调可积及 h!=0，对每个整数 d>=1，
\[
\sum_{h\ne0,\ d\mid h} w(|h|/H)\ll H/d,\qquad
\sum_{h\ne0}w(|h|/H)\ll H.
\tag{7}
\]
第一式可由 sum_{k>=1}w(kd/H) <= (H/d) int_0^\infty w(t)dt 得到；对 d>H 也成立，不能另加一个破坏预算的常数项。

若 pi不整除N，(7) 给
\[
H^{-1}\sum_{h\ne0}|a_{q,h}||m_\pi(Nh)|
\ll M_N/\pi.
\]
若 pi|N，同一量至多 O(M_N)。物理 r 的数量 O(R_res)，而
\[
\sum_{\pi\asymp G,\ \pi\ {\rm prime}}{1\over\pi}=O(1),\qquad
\#\{\pi\asymp G:\pi\mid N\}=O_K(1).
\tag{8}
\]
第一式甚至不需素数定理，扩大为该 dyadic 区间的全整数即可；第二式由固定 N 的乘积限制和 G 为固定正幂得到。于是
\[
\boxed{|T_{\rm prin}|\ll P R_{\rm res}N^{o(1)}
=N^{3\beta-1+o(1)}.}
\tag{9}
\]
整个 strip 的闭端点指数至多 3/4。该结论同时支付 pi|N、pi|h 与 nonunit numerator，不要求事先删去 (N,q)>N^{1/8}，也不要求 Graham 或 Davenport 输入。

## 4. 中心化没有制造无法支付的交叉项

记 active 集为 pi不整除Nh。在此集合上 m_pi=-1/(pi-1)，故
\[
X_{\rm cent}(n)=X(n)+Y(n),
\]
\[
X(n)=\sum_{q,h\ {\rm active}}a_{q,h}1_{(n,q)=1}e_q(Nh\bar n),
\]
\[
Y(n)=\sum_{q=r\pi,h\ {\rm active}}
 {a_{q,h}\over\pi-1}1_{(n,q)=1}e_r(Nh\bar\pi\bar n).
\tag{10}
\]
所有符号仍在 a 中；Y 不是新的无权计数。由 (2)、(7)、一次计数与 R_res G=Q，
\[
|X(n)|\ll HQ N^{o(1)}=PN^{o(1)},\qquad
|Y(n)|\ll HR_{\rm res}N^{o(1)}.
\tag{11}
\]
因此
\[
\left|\sum_n\Lambda(n)(|X+Y|^2-|X|^2)\right|
\ll P\{(HQ)(HR_{\rm res})+(HR_{\rm res})^2\}N^{o(1)}
\ll P^2HR_{\rm res}N^{o(1)}
=P^2H^3N^{o(1)}.
\tag{12}
\]
这里完整计入两个 mixed terms 和 |Y|^2；没有把中心化展开后的三个项漏掉。

## 5. 共享大素因子的整个二次型仍无害

将 X=sum_pi X_pi。每个 pi 的绝对权重质量至多 R_res H N^{o(1)}，共 O(G) 个 pi，故
\[
\sum_n\Lambda(n)\sum_\pi |X_\pi(n)|^2
\ll P G(R_{\rm res}H)^2N^{o(1)}
=P^2H^3N^{o(1)}.
\tag{13}
\]
这是 A037 fiber 论证的直接加权版本；由于实际 Poisson 的绝对 h 总质量 O(H)，不需把无限 h 尾先截断再假装精确。

定义保留真实符号的 ordered distinct-giant 二次型
\[
\mathcal C_{\ne}
=\sum_{\substack{q_i=r_i\pi_i,\ \pi_1\ne\pi_2\\
 h_i\ne0,\ \pi_i\nmid Nh_i}}
a_{q_1,h_1}\overline{a_{q_2,h_2}}
\sum_{\substack{n\in I_P\\(n,[q_1,q_2])=1}}
\Lambda(n)e_{[q_1,q_2]}
 \left(N\left({h_1[q_1,q_2]\over q_1}
              -{h_2[q_1,q_2]\over q_2}\right)\bar n\right).
\tag{14}
\]
由于 ordered 对成共轭，C_ne 为实数，但可以为负；以下保守使用 |C_ne|。

对 T_cent 只在非负 Lambda 上作一次 weighted Cauchy，再用 (12)–(13)：
\[
\boxed{
|T|\ll N^{o(1)}
\left[
P R_{\rm res}+P^{3/2}H^{1/2}
+\left({P\over H^2}|\mathcal C_{\ne}|\right)^{1/2}
\right].}
\tag{15}
\]
前两项为
\[
N^{3\beta-1+o(1)},\qquad N^{2\beta-1/4+o(1)},
\]
闭端点分别至多 N^{3/4+o(1)}、N^{11/12+o(1)}，均为固定幂小量。它们不是新的未预算对数损失。

## 6. 不同大素因子都必须保留在有效 conductor 中

在 (14) 中令
\[
g=(r_1,r_2),\quad L_r=[r_1,r_2],\quad
\ell=[q_1,q_2]=L_r\pi_1\pi_2,
\]
\[
\Delta=h_1(r_2/g)\pi_2-h_2(r_1/g)\pi_1,\qquad A=N\Delta.
\tag{16}
\]
由于 pi_i 大于两侧 residual，pi_1 不整除 (r_2/g)pi_2；active 条件又给 pi_1不整除Nh_1。所以
\[
A\equiv Nh_1(r_2/g)\pi_2\not\equiv0\pmod{\pi_1}.
\]
交换两侧同理 pi_2不整除A。因此 A!=0 且
\[
(A,\ell)=(A,L_r).
\tag{17}
\]
精确约化为
\[
\boxed{
C_{\rm eff}={\ell\over(A,\ell)}
=\pi_1\pi_2\,{L_r\over(A,L_r)},\qquad
\pi_1\pi_2\mid C_{\rm eff}.}
\tag{18}
\]
置 A_eff=A/(A,ell)，则 (A_eff,C_eff)=1；对原单位 n，
e_ell(A bar n)=e_Ceff(A_eff bar n)。
原来的 (n,ell)=1 条件仍保留，不能无说明删除已被约去的 residual 单位条件。

现在
\[
C_{\rm eff}\ge\pi_1\pi_2\asymp G^2=N^{3-4\beta},
\]
故
\[
\boxed{C_{\rm eff}/P\gg N^{3-5\beta}.}
\tag{19}
\]
在闭端点 beta=7/12，3-5beta=1/12；在任何固定紧子区间都有更大的固定余量。

由此，(14) 中不存在零相位，也不存在 C_eff<=P 的“短有效模数”类别。无需再为 A036 所提的剩余小 conductor incidence 单独立题：在这一原始物理终端族完成上述精确中心化后，该类别为空。不能把这个结论推广到其他没有唯一 giant prime 的模数族。

若使用字符坐标，剩余每个模 q 字符必在 pi 上非主，因此其 primitive conductor 含 pi。该线性结论与二次型保留 pi_1*pi_2 是同一个局部结构的两种表现。

## 7. 精确剩余难点，没有把“conductor 大”当成抵消

例如对某个固定 0<theta<=1，若能证明
\[
|\mathcal C_{\ne}|\ll P N H^{-2\theta}N^{o(1)},
\tag{20}
\]
则 (15) 给 T<<NH^{-theta}N^{o(1)}；已支付误差可吸收。尚未证明 (20)。

按所有真实系数的绝对值粗估，C_ne 仍可大至 P^3N^{o(1)}；(20) 需要 H^{2+2theta} 的 aggregate 节省。知道 C_eff>P 本身不提供这份节省。也不能把 fixed-N 的 prime reciprocal kernel 换成对 N 平均、无权整数和或任意向量。

实际新进展是：(i) 在全部 residual characters 聚合前删去整个 giant-principal sector；(ii) 显式支付中心化的三个交叉/平方项；(iii) 让唯一剩余二次型同时具备 distinct giants、两侧非主局部相位、无小 conductor、无零相位的严格支撑。该约化只用 elementary CRT、Poisson 质量与一次计数，不再依赖射线 BV 是否接通。

## 8. 可复核性

algebra_check.py 检查了 7,010 个 CRT 实例、10,821 个 active conductor 实例、1,179 个精确失活实例和 918 个有限群平均实例；并用有理数检查四个端点指数。样本包含负 h、非平凡 residual gcd、N 与 residual 共享因子、以及 pi|Nh。全部通过。这只是有限代数诊断，无限参数的证明是 §§2–6。

正面项目输入：G923 §2–3 的真实尺度与一次计数；A016 (1)–(9) 的固定 atom；G583/G857 的 Poisson/bounded-atom 恢复。A037/A038 为已核对的比较组件。本报告的新主字符界 (9) 与完整约化 (15)–(19) 不以 A025/A026/A033 的未统一假设为前提。
