# PARENT_2026-09-07 — top-conductor primitive packet 的局部等距性

数学状态：**PROVED（精确局部算子谱）；OPEN（真实跨模数系数相关）**

## 1. 目标 packet

继 U33，令
\[
q=rp,
\qquad r_{\rm odd}=r/(r,2),
\qquad m=p r_{\rm odd}.
\]
取最大合法 conductor \(f=m\)。若 \(r\) 奇则 \(m=q\)；若 \(2\mid r\)，则 \(q=2m\)。两种情形都有
\[
\phi(q)=\phi(m).
\]
令
\[
\mathcal X^*(m)=\{\chi\pmod m:\chi\text{ primitive}\}.
\]
由于 \(m\) 是奇平方自由数，\(\mathcal X^*(m)\) 恰好是每个素因子局部非主字符的乘积。这正是 U33 top-conductor 层的 \((\chi_p,\chi_{r_{\rm odd}}^*)\) 参数化。

当 \(r\) 偶时，\(t=q/m=2\)；当 \(r\) 奇时，\(t=1\)。由于目标 \(N\) 偶，U33 已证明
\[
C_t(Nh)=1.
\]
所以该层没有 residual Ramanujan 因子。

## 2. 精确有限群算子

在单位群 \(U_m=(\mathbb Z/m\mathbb Z)^*\) 上定义矩阵
\[
\mathcal K_m(x,y)
 :=\frac1{\phi(m)}
 \sum_{\chi\in\mathcal X^*(m)}
 \tau_m(\chi)\,\chi(x)\,\overline{\chi(y)},
 \qquad x,y\in U_m.
\tag{1}
\]
这里 \(\tau_m(\chi)=\sum_{u\in U_m}\chi(u)e_m(u)\)。CRT 给出
\[
\tau_m(\chi_p\chi_s^*)
=\chi_p(s)\chi_s^*(p)\tau_p(\chi_p)\tau_s(\chi_s^*),
\]
故 U33 式 (3) 中的因子
\[
\tau_p(\chi_p)\tau_{r_{\rm odd}}(\chi_{r_{\rm odd}}^*)
\chi_p(r_{\rm odd}t)\chi_{r_{\rm odd}}^*(pt)
\]
正是 \(\tau_m(\chi)\chi(t)\)，只差 CRT 记号重排。乘上 \(\overline\chi(Nh)\) 只是输入系数；当 \((Nh,m)>1\) 时对应 Dirichlet 字符的零延拓投影。

令
\[
 e_\psi(x)=\phi(m)^{-1/2}\psi(x),
 \qquad \psi\pmod m,
\]
为 \(\ell^2(U_m)\) 的正交字符基。由字符正交性，(1) 在此基下完全对角化：
\[
\mathcal K_m e_\psi
=\begin{cases}
\tau_m(\psi)e_\psi,&\psi\in\mathcal X^*(m),\\[2mm]
0,&\psi\notin\mathcal X^*(m).
\end{cases}
\tag{2}
\]
奇平方自由模数上的 primitive Gauss 恒等式给
\[
|\tau_m(\psi)|=\sqrt m.
\]
因此所有非零奇异值都完全相同：
\[
\boxed{
\sigma(\mathcal K_m)\setminus\{0\}
=\left\{\sqrt m\right\},
}
\tag{3}
\]
重数为 \(|\mathcal X^*(m)|\)，而其余奇异值为 0。等价地，若
\[
\widetilde{\mathcal K}_m:=\frac1{\sqrt m}\mathcal K_m,
\]
则
\[
\boxed{
\widetilde{\mathcal K}_m^*\widetilde{\mathcal K}_m
=\Pi_{\rm prim},
}
\tag{4}
\]
其中 \(\Pi_{\rm prim}\) 是 primitive-character 子空间投影。

## 3. 对 top-conductor 层的直接含义

U33 top layer 的 character sum正是 \(\mathcal K_m\) 作用在真实 \((q,h)\)-系数向量上的 primitive 子空间分量；\(t=1\) 或 2 只给单位相位 \(\chi(t)\)，不改变 (3)。因此：

1. **固定 (m) 内没有额外的谱幂次。** 在 primitive 子空间上，除以 (\sqrt m) 后的算子在 primitive 子空间上是等距的；普通字符正交、Parseval、Cauchy 或正定 \(\ell^2\) 估计至多恢复 (3) 的既有归一化。
2. **不能把 primitive 字符数量误当成节省。** 对每个奇素因子 \(\ell\mid m\)，局部非主字符有 \(\ell-2\) 个；故
   \[
   |\mathcal X^*(m)|=(p-2)\prod_{\ell\mid r_{\rm odd}}(\ell-2),
   \]
   仍是 \(\phi(m)\) 的固定比例（至多损失 \(2^{-7}\)）。
3. **真实缺口转为跨模数/物理系数相关。** 要从该层得到固定幂节省，必须利用 \(m=p r_{\rm odd}\) 随物理 \(q=rp\) 移动，以及 \(P_q(\chi)\)、\(D_q(\chi)\)、\(A_{q,h}\) 的联合依赖；单个 fixed-(m\) 的字符谱结构不能提供它。

特别地，若把 (1) 的 primitive-character sum 替换成任意系数向量的 generic operator-norm 估计，得到的只是精确谱半径 \(\sqrt m/\phi(m)\)，不会制造所需的 physical \(q^{-1}\) 额外因子。这是 U33 top packet 的局部 no-free-lunch 结论。

## 4. 范围

本结果只处理 U33 的最大合法 conductor 层。它没有估计不同物理 \(q\) 之间的 signed covariance，也没有声称大 conductor packet 已小。二元哥德巴赫猜想仍为 OPEN。

