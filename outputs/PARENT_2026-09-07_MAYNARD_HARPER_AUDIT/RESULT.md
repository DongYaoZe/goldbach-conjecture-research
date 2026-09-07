# U22 — Maynard 大模数等分布与 Harper-BDH 审计

日期：2026-09-07。状态：**proved parameter obstruction; literature inputs do not close U21; Goldbach remains open**。

## 1. 当前目标与固定参数

U21 需要处理固定充分大的偶数 (N)，其中
\[
 P=N^\beta,\qquad \frac{9}{16}<\beta<\frac{7}{12},
\]
以及物理模数
\[
 q=r\pi\asymp Q=N^{1/2}.
\]
残差项来自长度约 (P) 的 \(\Lambda\)-序列。U21 的一次 Cauchy 账本表明，若要关闭中心化项，所需的是保留 physical (q=r\pi)、giant-prime sign 和 reciprocal phase 的改进方差
\[
 V_{\rm phys}\ll P Q H^{-1-\eta}N^{o(1)}
 \quad(\eta>0),\qquad H=P/Q=N^{\beta-1/2}.
\tag{U22.1}
\]

## 2. Maynard III 的总模数范围

来源：James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, Theorems 1.1--1.3，本文本保存在
`outputs/G347/sources/maynard_2006.08250.txt`。

该文所有相关定理以 (x) 为素数变量上界：

* Theorem 1.1 的两个因子满足
  \[
  Q_1\le x^{1/10-3\delta}(\log x)^{-C},\qquad
  Q_2\le x^{4/10+4\delta}(\log x)^C,
  \]
  所以总模数至多 (x^{1/2+\delta})，且只得到弱误差。
* Theorem 1.2 明确要求
  \[
  Q_1Q_2Q_3=x^{1/2+\delta},\qquad 0<\delta<1/1000,
  \]
  并对 residue class 施加 (q_3)-独立的前两因子条件。
* Theorem 1.3 的 minorant 也只处理
  \[
  q_1q_2=x^{1/2+\delta}.
  \]

在本路线中必须取 (x=P=N^\beta)，因为被估计的序列是 (n\in I_P) 上的 \(\Lambda(n)\)。于是
\[
 q\asymp N^{1/2}=P^\alpha,\qquad
 \alpha=\frac1{2\beta}.
\]
由 (9/16<\beta<7/12)，得到严格区间
\[
 \frac67<\alpha<\frac89.
\tag{U22.2}
\]
因此物理模数落在
\[
 P^{6/7+o(1)}\le q\le P^{8/9+o(1)},
\]
远超 Maynard III 的 (P^{1/2+\delta})（\(\delta<1/1000\)）范围。这个幂次差距不是对数损失，不能由分解 (q=r\pi) 或删去少量坏模数修复。

## 3. 不能把 Maynard 的 (x) 偷换成 (N)

若把 Maynard 定理中的 (x) 设为 (N)，则形式上 (q\asymp x^{1/2})；但定理控制的是
\[
 \pi(N;q,a)
\]
或 (n\le N) 的 minorant，而 U21 需要的是短区间 (I_P)（长度 (P=N^\beta)）上的
\[
 \Psi_q(a)=\sum_{\substack{n\in I_P\\n\equiv a(q)}}\Lambda(n).
\]
Maynard III 的陈述没有给出这种短区间加权替换。即使额外假设一个同形短区间版本，其误差尺度也是 (N(\log N)^{-A})，而 U21 所需的幂次目标 (U22.1) 为
\[
 P Q H^{-1-\eta}
 =N^{1-\eta(\beta-1/2)},
\]
两者相差固定幂 (N^{\eta(\beta-1/2)})，不能由任意固定的对数 (A) 补偿。因此 (x=N) 不是合法的参数代入，也不能产生 U21 所需的 signed (L^2) saving。

## 4. Maynard 的 residue-class 均匀性与 U21 接口不匹配

即使忽略上述总模数障碍，Maynard III 的结论是对 residue class discrepancy 的 (L^1) 型总和（Theorem 1.1--1.2），或对一个特殊 prime minorant 的均匀性（Theorem 1.3）。U21 要求的是带系数
\[
 k_{q,h}(a)
=e_r(Nh\bar\pi\bar a)
\left(e_\pi(Nh\bar r\bar a)+\frac1{\pi-1}\right)
\]
的 signed (L^2) 方差，并且必须同时保留 (q=r\pi)、(h)、Gauss signs 与 giant-prime signs。Maynard 的 supremum/L1 估计没有提供这个带振荡权的二次型，也没有给出 (U22.1) 中的 (H^{-1-\eta}) 因子。把它们先取绝对值或先对 residue classes 合并，都会回到 U21 的标准 BDH 尺度。

## 5. Harper 2025 BDH asymptotics 的可用范围与限制

来源：Harper, *Barban--Davenport--Halberstam asymptotics for general sequences*，相关摘录保存在
`outputs/G514/sources/harper_bdh_2025_relevant.txt`，Theorem 1。

该定理的 (x,Q) 条件是 \(\sqrt{2x}<Q\le x\)。若形式上取 (x=P\)、(Q=N^{1/2})，则范围条件确实成立，因为
\[
 Q/\sqrt P=N^{(1-\beta)/2}\to\infty.
\]
然而其方差主项是一般序列的正对角：
\[
 V(\mathcal A,x,Q)
 =\frac Q2\sum_{n\le x}|a_n|^2+\text{error}.
\]
对 (a_n=\Lambda(n)) 的示例，文中明确得到
\[
 V(\Lambda,x,Q)
 =\frac{Qx\log x}{2}
 +O_A\!\left(\frac{x^2}{(\log x)^A}+Qx\log^2(2x/Q)\right).
\]
对长度 (P) 的区间截断，主项相应仍为 \(\asymp P Q\log P\)，即标准 BDH 的正对角规模，而非 (U22.1) 要求的 (P Q H^{-1-\eta})。Harper 定理还需要 Progressions、Non-concentration on Multiples 与 Hereditarily Sparse 等条件；即使这些条件都能验证，它也没有 physical factorization (q=r\pi) 和 (k_{q,h}) 的 signed covariance，因此不能把正对角消掉。

## 6. 结论与下一缺口

已证的内容：

1. 以 (x=P) 代入 Maynard III 时，物理模数指数为 (6/7<\log q/\log P<8/9)，超出其 (1/2+\delta) 范围；
2. 以 (x=N) 偷换变量不能处理 (I_P) 短区间，且误差即使假设可迁移也缺少固定幂；
3. Maynard 的 (L^1)/minorant 结论不含 U21 所需 signed (L^2) 与 (H^{-1-\eta})；
4. Harper 的 BDH 渐近保留 (PQ) 正对角，至多重述标准中性方差，不能提供 U21.8。

因此 U22 的状态是 `proved_parameter_obstruction_open_successor`：Maynard/Harper 文献路线在当前接口下未关闭 U21。真正的下一目标仍是构造保留
\[
(q=r\pi,\ h,\ \text{Gauss signs},\ \text{atom signs})
\]
的物理 signed variance，并证明固定幂 (H^{-1-\eta})。二元哥德巴赫猜想仍为 OPEN。
