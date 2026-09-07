# U24 — 中心化 Type-II 的 Fourier/碰撞审计

日期：2026-09-07。状态：**proved obstruction audit; no new Goldbach closure**。

## 1. 目标

在 U23 中，单位层的 giant-prime-centered kernel 为
\[
 K_{q,h}(x)=e_q(A\bar x)+\frac1{\pi-1}e_r(A\bar\pi\bar x),
 \qquad A=Nh,\quad q=r\pi,
\]
且 \(\sum_{x\bmod q}^{*}K_{q,h}(x)=0\)。本审计检查这个零均值能否直接删除 Baker Lemma 9--11 中的 \(K^4\) 碰撞项。

## 2. Baker 的 Cauchy 步骤没有使用零频率

Baker 的 Type-II 和写成
\[
 S_f(q,a)=\sum_{m\sim M}\sum_{n\sim N}\alpha_m\beta_n f(mn),
 \qquad |\alpha_m|,|\beta_n|\le P^{o(1)}.
\]
在其 Lemma 9 的证明中，第一次 Cauchy 展开产生
\[
 \sum_{n_1,n_2}\beta_{n_1}\bar\beta_{n_2}
 \sum_m e_q\!\bigl(a\bar m(\bar n_1-\bar n_2)\bigr),
\]
第二次 Cauchy 后出现 reciprocal differences 的高阶组合。随后对相位作 Hölder，所得计数是
\[
 J_K(q)=\#\{\bar n_1+\bar n_2\equiv\bar n_3+\bar n_4\pmod q\}.
\]
这里的变量区间长度满足 \(M,N<q\)，并没有一个独立变量遍历完整的 \(q\)-周期。因此 \(\sum_x K_{q,h}(x)=0\) 不能在这些 Cauchy 展开中逐项使用；它只对应于单变量完整周期的 Fourier 零频率。

## 3. Parseval 证明非零频率仍有完整质量

把 \(K(x)\) 在 \(\mathbb Z/q\mathbb Z\) 上按非单位处取零，并定义
\[
 \widehat K(t)=\sum_{x\bmod q}K(x)e_q(-tx).
\]
U23 的零周期恒等式给出 \(\widehat K(0)=0\)。但是在 \(\pi\ge5\) 时，对每个单位元
\[
 |K(x)|\ge 1-\frac1{\pi-1},
\]
因为第一项模长为 1，补偿项模长为 \((\pi-1)^{-1}\)。于是 Parseval 给出
\[
 \sum_{t\ne0}|\widehat K(t)|^2
 =q\sum_{x\bmod q}|K(x)|^2
 \ge q\,\varphi(q)\Bigl(1-\frac1{\pi-1}\Bigr)^2
 \asymp q^2.
 \tag{U24.1}
\]
因此中心化只删除一个 Fourier 坐标；非零频率的总能量仍为 \(q^{2-o(1)}\)。任何 Type-II 能量估计若要获得固定幂删除，必须利用 \(\pi\)-结构、系数 signs 或跨模数相关性，而不能仅以 \(\widehat K(0)=0\) 为理由删掉全部主项。

更精确地，CRT 给出一个有用但有限的频率删除。令
\[
 S_s(u,v)=\sum_{x\bmod s}^{*}e_s(ux^{-1}+vx).
\]
则
\[
 \widehat K(t)=S_r(A\bar\pi,-t\bar\pi)
 \left[S_\pi(A\bar r,-t\bar r)+\frac{c_\pi(-t\bar r)}{\pi-1}\right].
 \tag{U24.2}
\]
当 \(\pi\mid t\) 时，\(c_\pi(-t\bar r)=\pi-1\) 且
\(S_\pi(A\bar r,0)=c_\pi(A\bar r)=-1\)，所以整个频率恰好为零。这说明补偿项删除了全部 \(\pi\mid t\) 的频率层，而不只是 \(t=0\)。但其余 \(\pi\nmid t\) 仍有
\[
 \widehat K(t)=S_r(A\bar\pi,-t\bar\pi)
 \left[S_\pi(A\bar r,-t\bar r)-\frac1{\pi-1}\right],
 \]
并由 (U24.1) 保持总能量 \(q^{2-o(1)}\)。因此这一次精确的频率删除仍不足以改进 Baker 的碰撞账本。

## 4. 与 \(K^4\) 项的关系

Lemma 10 使用
\[
 \sum_{q\sim Q}J_K(q)\ll (K^2Q+K^4)K^{\varepsilon}.
\]
在 Baker 的 Lemma 9--11 链中，\(J_K\) 是对 reciprocal collision 的绝对计数；证明没有插入 \(\widehat K(0)\) 的投影。式 (U24.1) 表明，替换 \(e_q(A\bar x)\) 为 \(K_{q,h}(x)\) 后，非零频率仍能支撑同阶的 Cauchy/Hölder 能量。因此当前资料不足以推出
\[
 \sum_{q\sim Q}J_K(q)\ll K^2Q\,Q^{-\delta}
 \quad\text{或}\quad
 QP^{11/12}\mapsto QP^{11/12-\delta}.
\]
这种替换若无额外 signed-energy 定理是不合法的。

## 5. 可保留的后继目标

需要证明的是带物理补偿的四线性估计，而非普通 \(J_K\) 上界。例如对单位层要求某个 \(\delta>0\)
\[
 \sum_{q=r\pi\sim Q}\sup_{|\alpha|,|\beta|\le1}
 \left|\sum_{m,n}\alpha_m\beta_n K_{q,h}(mn)\right|^2
 \ll (MN)^2 Q^{-\delta}N^{o(1)},
\]
或等价地在 reciprocal-collision 展开中保留 q/r 两相位的交叉 signs。U24 没有证明这个估计，只证明了零均值本身不能提供它。

## 6. 结论

U23 的单位层 Type-I 删除保持有效；Type-II 的超临界项
\[
 QP^{11/12}=N^{1/2+11\beta/12+o(1)}
\]
仍未关闭，非单位 \(h\) 层也未关闭。二元哥德巴赫猜想仍为 **OPEN**。
