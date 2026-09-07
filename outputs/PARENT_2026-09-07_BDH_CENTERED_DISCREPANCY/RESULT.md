# U21 — 中心化后的 BDH residue-discrepancy 账本

日期：2026-09-07。状态：**proved exact decomposition; standard BDH is neutral; sharper physical variance remains open**。

## 1. 中心化核的零均值

固定 active 物理模数 (q=r\pi)、材料频率 (h)，定义单位元上的 centered kernel
\[
k_{q,h}(a):=e_r(Nh\bar\pi\bar a)
\left(e_\pi(Nh\bar r\bar a)+\frac1{\pi-1}\right),
\qquad (a,q)=1.
\]
CRT 和有限群正交给出精确恒等式
\[
\sum_{a\pmod q}^{*}k_{q,h}(a)=0.
\tag{U21.1}
\]
这不是估计：对 (pi)-坐标，第一项的平均为 (-1)，补偿项的平均为 (+1)。

令
\[
\Psi_q(a):=\sum_{\substack{n\in I_P\\n\equiv a(q)}}\Lambda(n),
\qquad
L_I:=\sum_{n\in I_P}\Lambda(n),
\]
并定义单位 residue discrepancy
\[
E_q(a):=\Psi_q(a)-\frac{L_I}{\varphi(q)}
\quad ((a,q)=1).
\]
于是 (U21.1) 给出精确分解
\[
\sum_{n\in I_P}\Lambda(n)k_{q,h}(n)
=\sum_{a\pmod q}^{*}E_q(a)k_{q,h}(a)
+\mathcal E_{q,h}^{\rm nonunit},
\tag{U21.2}
\]
其中非单位项只来自 (n) 与 (q) 不互素的 prime powers；其总质量为 (N^{o(1)}P^{1/2})，可按 U2 的方式支付。均匀主项 (L_I/\varphi(q)) 被完全删除。

## 2. 标准 BDH 的直接账本

对每个单位元 (a)，
\[
|k_{q,h}(a)|\le2,
\qquad
\sum_{a\pmod q}^{*}|k_{q,h}(a)|^2\ll\varphi(q).
\tag{U21.3}
\]
物理 packet 中的模数个数至多 (Q N^{o(1)})，而 (h)-质量为 (H)。对 (U21.2) 的主项作一次全体 ((q,h,a)) Cauchy，第一范数满足
\[
\sum_{q\in\mathcal Q}\sum_h\sum_{a\pmod q}^{*}|a_{q,h}|^2
\ll H Q^2N^{o(1)}.
\tag{U21.4}
\]
令
\[
V(\mathcal Q):=\sum_{q\in\mathcal Q}
\sum_{a\pmod q}^{*}|E_q(a)|^2.
\]
第二范数由 (U21.3) 至多为 (H V(\mathcal Q)N^{o(1)})，故
\[
|T_{\rm cent}|
\ll Q\,V(\mathcal Q)^{1/2}N^{o(1)}.
\tag{U21.5}
\]

标准 Barban–Davenport–Halberstam 方差（把 (mathcal Q) 扩大到所有 (q\asymp Q) 只会放大右端）给出
\[
V(\mathcal Q)\ll P Q(\log P)^{O(1)}.
\tag{U21.6}
\]
将 (U21.6) 代入 (U21.5)，得到
\[
|T_{\rm cent}|
\ll Q^{3/2}P^{1/2}N^{o(1)}
=N^{3/4+\beta/2+o(1)}
=NH^{1/2+o(1)}.
\tag{U21.7}
\]
所以中心化确实删去了均匀主项，但标准 BDH 的误差方差仍只返回 U8 的 neutral (H^{1/2}) 损失。

## 3. 精确的下一定理目标

由 (U21.5)，若存在某个固定 (delta>0) 使物理 one-count 族满足
\[
V(\mathcal Q)\ll P Q H^{-1-\delta}N^{o(1)},
\tag{U21.8}
\]
则
\[
|T_{\rm cent}|
\ll Q^{3/2}P^{1/2}H^{-(1+\delta)/2}N^{o(1)}
=NH^{-\delta/2+o(1)}.
\tag{U21.9}
\]
这会直接关闭 U1 的固定目标要求。与标准 BDH 相比，(U21.8) 需要至少一个 (H^{-1}) 的额外固定幂，并且必须保留
\[
q=r\pi,quad \pi\text{ 的 giant-prime signs},quad r\text{ 的 reciprocal phase},
\]
不能把 (mathcal Q) 换成普通的任意模数平均后假装获得该节省。

## 4. 为什么普通 BDH 不能自动给 (U21.8)

标准方差的主对角来自同一 residue (a) 的 (Lambda)-质量平方；其规模就是 (P Q)。物理 centered kernel 的零均值只删除了均匀 residue 主项，未删除 discrepancy 的正对角。对 ((q,h)) 作 Cauchy 会把 (q)-依赖的 Gauss phases 和 atom signs 丢掉，因此不能从 (U21.6) 推出任何 (H^{-1}) 因子。

把 (Psi_q(a)) 改写成 primitive characters 也不会改变这一点：(\varphi(q)^{-1}) 的 BDH 归一化会被 centered Gauss 系数的 character (L^2) 质量抵消，正如 U12 所审计。

## 5. 状态

(U21.1)--(U21.5) 是 CRT、有限群正交和一次 Cauchy 的已证分解；(U21.6) 是标准 BDH 文献输入，使用时只给出幂次级上界。真正尚缺的是带 physical (q=r\pi) 结构和 signed coefficients 的改进方差 (U21.8)。二元哥德巴赫猜想仍为 OPEN。

