交付状态：FINAL
数学状态：PARTIAL — clean-unit 扇区的真实三重字符恒等式已精确闭合；主字符项已恢复全部归一化并降到一个明确的物理 h-系数 L1 预算。允许读取的父级摘录未给出该 L1 预算，因此不把主字符数值界冒充为无条件闭合；非主字符按任务要求只保留精确待估计相关式。

# A015 — clean-unit 扇区的真实三重字符公式

## 1. 结论

在一个已经做过 BUFFER 所述有限一变量分离的 dyadic atom 上，把 Vaughan/modified-Vaughan 中的 prime 变量记为 ell（即任务文字中的 p，以免和物理 q=rp 的记号冲突）。令

- A_{q,h}:=c_h b_{q,h} 连同该 atom 继承的全部物理 h/q 权重；特别地，绝不假设 b_{q,h}=b_q c_h；
- lambda_ell=(log ell) W_1(ell) 为真实 prime 权重；
- d_m=c(m)W_2(m)，或 d_m=b_Z(m)W_2(m)，按该 atom 的实际来源选择；
- ell~V, m~U, UV~P，且 reciprocal kernel 已要求 (ell m,q)=1。

则 clean-unit 部分

T_cu = (1/H) sum_{q in Q_phys} sum_{h != 0, (Nh,q)=1} A_{q,h}
       sum_{ell~V,(ell,q)=1} lambda_ell
       sum_{m~U,(m,q)=1} d_m e_q(Nh overline{ell m})

具有精确展开

T_cu
= (1/H) sum_q 1/phi(q) sum_{chi mod q}
    tau_q(chi) overline{chi}(N)
    H_q(overline{chi}) P_q(chi) D_q(chi),                    (1)

其中

H_q(overline{chi})
 := sum_{h != 0,(Nh,q)=1} A_{q,h} overline{chi}(h),

P_q(chi)
 := sum_{ell~V,(ell,q)=1} lambda_ell chi(ell),

D_q^(c)(chi)
 := sum_{m~U,(m,q)=1} c(m)W_2(m) chi(m),

D_q^(bZ)(chi)
 := sum_{m~U,(m,q)=1} b_Z(m)W_2(m) chi(m).

这就是所需的“真实三重字符公式”：h 块保留联合依赖的 A_{q,h}=c_h b_{q,h}，prime 块保留 log ell 与实际一变量权重，第三块保留真实 c 或 b_Z；没有把物理系数伪分解。

## 2. Gauss-sum 展开的共轭、1/phi(q) 与单位条件

定义模 q 的（不要求本原）Dirichlet 字符的模 q Gauss 和

tau_q(chi):=sum_{y mod q} chi(y)e_q(y)
           =sum_{y in (Z/qZ)^*} chi(y)e_q(y).

若 a,x 都是模 q 单位，则

e_q(a overline{x})
= 1/phi(q) sum_{chi mod q} tau_q(chi) overline{chi}(a) chi(x).    (2)

直接核对：右边等于

1/phi(q) sum_{y in units} e_q(y)
            sum_{chi mod q} chi(yx) overline{chi}(a).

字符正交性只留下 yx == a (mod q)，即 y==a overline{x}，故恰为 e_q(a overline{x})。因此：

- 归一化确为 1/phi(q)，不是 1/q；
- 采用 tau_q(chi)=sum chi(y)e_q(y) 这一约定时，共轭在 a=Nh 上，而 chi 在 x=ell m 上；
- 因 (Nh,q)=1，可再写 overline{chi}(Nh)=overline{chi}(N)overline{chi}(h)，从而得到 (1)；
- (ell m,q)=1 是 reciprocal inverse 本身的单位条件，并分离成 (ell,q)=(m,q)=1。

等价地也可把 chi 全部换成 overline{chi}，得到 tau_q(overline{chi}) chi(Nh) overline{chi}(ell m)；两种写法不能混用。

## 3. 非本原字符的处理

(1) 中的 sum_{chi mod q} 是模 q 的全部 Dirichlet 字符。无需也不应先限制为 primitive characters。对非本原 chi，tau_q(chi) 就按上述模 q 定义保留；字符正交性仍完全精确。

若另行把 chi 降到 conductor，tau_q(chi) 会出现 conductor-dependent 的消失条件和局部因子；本任务没有理由做这一步。尤其 principal character chi_0 也是最清楚的警告：

tau_q(chi_0)=sum_{(y,q)=1} e_q(y)=c_q(1)=mu(q),                 (3)

故 q 非平方自由时主字符 Gauss 因子甚至精确为 0。把所有 tau_q(chi) 粗暴替成“primitive sqrt(q)”会破坏真实公式。

## 4. 主字符项：精确式与恢复归一化后的有源预算

由 (3)，principal character contribution 是

T_0
= (1/H) sum_q mu(q)/phi(q)
   [sum_{h !=0,(Nh,q)=1} A_{q,h}]
   [sum_{ell~V,(ell,q)=1} lambda_ell]
   [sum_{m~U,(m,q)=1} d_m].                                  (4)

这一步没有任何 h-系数分解。

定义真实 L1 质量

B_q := sum_{h !=0,(Nh,q)=1} |A_{q,h}|,
P_q^1 := sum_{ell~V,(ell,q)=1}|lambda_ell|,
D_q^1 := sum_{m~U,(m,q)=1}|d_m|.

则无条件有

|T_0| <= (1/H) sum_q |mu(q)|/phi(q) B_q P_q^1 D_q^1.          (5)

对第三块可直接由本任务允许的父级定义得到普通 divisor-type L1 界：

- b_Z(m)=-sum_{d|m,d<=Z}mu(d)，故 |b_Z(m)|<=tau(m)；
- c=(mu-alpha)*1 且 alpha(d)=mu(d)w(d), 0<=w(d)<=1，故
  c(m)=sum_{d|m}mu(d)(1-w(d))，从而 |c(m)|<=tau(m)。

因此在 bounded dyadic weights 下 D_q^1 << U N^{o(1)}。prime 块用最粗的整数计数也有 P_q^1 << V N^{o(1)}。因 UV~P，且 q~Q=N^{1/2}、1/phi(q)<<N^{o(1)}/Q，(5) 恢复成

|T_0| << [P N^{o(1)}/(H Q)] sum_{q in Q_phys} B_q.            (6)

这就是本题能够从允许材料中真正“有源”恢复的 principal 归一化：1/H 与 1/phi(q) 都保留，没有丢失 H 或 Q。

若父级另有（但本题允许读取的三个摘录中未写出）物理系数预算

sum_{q in Q_phys} B_q << Q H N^{o(1)},                        (7)

则立刻推出

T_0 << P N^{o(1)}.                                             (8)

若最低 taper cell 恰为 Z0<m<=2Z0，则任务包还给出
c(m)=mu(m) log(m/Z0)/D，D=log(Z1/Z0)，
于是该 cell 的绝对质量可再得 D_q^1 << U/D，给 (6) 额外一个 1/D；但这只属于该最低 cell，不能外推到全部 c-support。

重要审计结论：允许读取的 GEOMETRY §2 只说明“actual Poisson coefficient is retained”以及 b_{q,h} 可联合依赖 (q,h)，BUFFER §1 也只把 coefficient-separation/restoration 当作输入；二者都没有在本题允许摘录内给出 (7) 或等价的 B_q 范数。因此本次不能诚实地把 (8) 标成无条件已证明。真正已经证明的是精确式 (4)-(6) 以及“(7) => (8)”的单步恢复。

## 5. 非主字符：精确待估计相关式

按任务要求不尝试控制全部 characters。非主部分恰为

T_nonpr
= (1/H) sum_q 1/phi(q) sum_{chi mod q, chi != chi_0}
    tau_q(chi) overline{chi}(N)
    H_q(overline{chi}) P_q(chi) D_q(chi).                      (9)

这里任何 exceptional character、imprimitive character、prime character sum 与 c/b_Z character sum 的相关性都还在 (9) 中；本结果不声称它们小。

## 6. clean-unit 外还剩什么

本结果只处理 (Nh,q)=1 的 face。原物理 packet 中 (Nh,q)>1 的扇区仍未消失。对该扇区，x=ell m 仍是单位时当然还能在单位群上作 Fourier 展开，但 Fourier coefficient 是广义 Gauss 和

G_q(a,chi):=sum_{y in (Z/qZ)^*} chi(y)e_q(a y), a=Nh,

而不能写成 overline{chi}(Nh)tau_q(chi)，因为 Nh 不是单位；因此 h 与 Gauss 因子不再按 (1) 的方式分离。这正是 clean-unit 限制的真实位置。

另：kernel 已经要求 (ell m,q)=1；这一条件与 (Nh,q)=1 是两件不同的事。更不能把本 clean face 等同于整个物理 q=rp 家族；例如 (N,q)>1 时该 q 的所有 h 都在 clean-unit 外。

## 7. 所用且未重证的输入

只用了任务包指定材料：

1. GEOMETRY §2：物理一次计数后的 reciprocal packet、1/H 归一化，以及 b_{q,h} 允许联合依赖 (q,h)；GEOMETRY §4 仅用于核对既有 exact finite Fourier discipline。
2. BUFFER §1：prime/divisor-coefficient packet 与有限一变量分离；BUFFER §9：b_Z 的精确 divisor 公式和 support anatomy。
3. TAPER §3：c=(mu-alpha)*1 的精确定义及 taper 参数结构。

其余只用了有限阿贝尔群字符正交性、Ramanujan sum c_q(1)=mu(q) 与 divisor-function 的标准初等上界；未读取本批其他 A 结果。

## 8. 对原问题的实际作用与最小后继任务

作用：clean-unit sector 已被精确转成三个真实 multiplicative character blocks 的乘积，且 principal character 的异常简单因子 mu(q)/phi(q) 被完整识别；这排除了此前可能的共轭、1/q vs 1/phi(q)、primitive-only、以及 b_{q,h} 伪分离错误。

卡点：从本题允许父级材料无法核实物理 h-系数的 aggregate L1 预算 (7)，故 principal numerical bound 尚差这一条；非主相关式 (9) 与 non-unit sector 也按任务边界保持 OPEN。

最小后继任务：只从产生 A_{q,h}=c_h b_{q,h} 的原始 Poisson/物理一次计数来源中，提取并证明（或反驳）
sum_{q~Q} sum_{h,(Nh,q)=1}|A_{q,h}| << QH N^{o(1)}
或给出正确的替代范数；不要同时碰非主字符。得到该范数后，(6) 可立即闭合 principal sector。
