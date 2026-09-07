# U27 — Baker \(K^4\) 分支的四线展开审计

日期：2026-09-07。状态：**proved algebraic obstruction; a new signed four-linear estimate is still required**。

## 1. Baker \(K^4\) 分支的位置

令 \(K=N_0\) 表示 Baker Lemma 10 中较长的 Type-II 变量长度。其 reciprocal collision 数可写成
\[
 J_K(q)=\#\{\bar n_1+\bar n_2-\bar n_3-\bar n_4\equiv0\pmod q\}.
\]
Fourier 恒等式
\[
 J_K(q)=\frac1q\sum_{u\bmod q}
 \left|\sum_{n\le K}^{*}e_q(u\bar n)\right|^4
\]
显示，\(u=0\) 的项本身贡献 \(K^4/q\)。对 \(q\asymp Q\) 求和正是 Baker Lemma 10 中的 \(K^4\) 分支，并在 Lemma 11 中产生
\[
 QP^{3/4}K^{1/4},
\]
即 \(QP^{11/12}\) 的超临界项。

## 2. 中心化核的四线展开

对固定 \(m\) 和四个 \(n_i\)，写
\[
 c=(\pi-1)^{-1},\qquad
 F_q(m,n)=e_q(A\bar m\bar n),\qquad
 F_r(m,n)=e_r(A\bar\pi\bar m\bar n).
\]
中心化核为 \(K(mn)=F_q(m,n)+cF_r(m,n)\)。Baker 的 Cauchy 展开中出现的四线因子为
\[
 \mathcal P_m=
 K(mn_1)\overline{K(mn_2)}
 K(mn_3)\overline{K(mn_4)}.
\]
展开 \(\mathcal P_m\) 时，取四个 \(F_q\) 的纯 \(q\)-相位项，其系数**恰好为 \(1\)**：
\[
 F_q(m,n_1)\overline{F_q(m,n_2)}
 F_q(m,n_3)\overline{F_q(m,n_4)}
 =
 e_q\!\left(A\bar m\,U(\mathbf n)\right),
\]
其中
\[
 U(\mathbf n)=\bar n_1-\bar n_2+\bar n_3-\bar n_4.
\]
因此在 Baker 的零组合层 \(U(\mathbf n)\equiv0\pmod q\) 上，这一项对每个 \(m\) 都等于 \(1\)。它不会因为
\[
 \sum_{x\bmod q}^{*}K(x)=0
\]
而消失；后者是一阶完整周期恒等式，而这里是四线乘积。

## 3. 为什么不能直接删掉 \(K^4\)

中心化展开剩下的 15 项至少含一个系数 \(c\)，并带有 \(q\)-相位、\(r\)-相位或二者的混合相位。它们需要与上面的纯 \(q\) 项发生精确的 signed cancellation 才能降低 \(K^4\) 分支。现有 U23/U24 只证明了一阶均值与 Fourier 零频率删除，没有给出这种四线 cancellation。

特别地，成对对角的选择 \(n_1=n_2\)、\(n_3=n_4\) 给出
\[
 \mathcal P_m=|K(mn_1)|^2|K(mn_3)|^2
 \ge (1-c)^4
\]
在所有单位 \(m\) 上成立；所以四线能量本身并非由零均值强制为零。

## 4. 正确的后继定理接口

要削减 \(QP^{11/12}\)，需要一个保留 \(q/r\) 两相位和 atom signs 的四线估计，例如对 \(\mathcal U_K(q)\) 为 \(U(\mathbf n)\equiv0\) 的碰撞层证明
\[
 \sum_{q=r\pi\asymp Q}\sum_{\mathbf n\in\mathcal U_K(q)}
 \omega(\mathbf n)\,
 \Re\!\left[
 \frac1{\varphi(q)}\sum_{m\bmod q}^{*}\mathcal P_m
 \right]
 \ll K^2Q\,N^{-\delta}
\]
或等价的带系数 Type-II signed-energy 估计。普通 \(J_K(q)\) 的绝对计数和一次零均值都不足以提供该结论。

## 5. 结论

U27 精确定位了当前瓶颈：Baker 的 \(K^4\) 项对应 reciprocal 四线零组合，中心化核的纯 \(q\)-项以系数 \(1\) 保留。因而不能宣称 U23/U24 已删除 \(QP^{11/12}\)；必须证明新的四线 signed cancellation。二元哥德巴赫猜想仍为 **OPEN**。

