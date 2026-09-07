# U32 — 最低短变量边界的 Möbius 纤维节省

日期：2026-09-07。状态：**proved local boundary saving; full Type-II closure remains open**。

## 1. 边界系数的精确形式

采用 Route445 的参数
\[
Z_0=N^{1/12+\eta},\quad Z_1=N^{1/12+2\eta},\quad
D=\log(Z_1/Z_0)\asymp\log N.
\]
在第一短变量 dyadic cell
\[
Z_0<u\le 2Z_0<Z_1
\]
上，修改后的 Vaughan 系数是精确的
\[
c(u)=\mu(u)\frac{\log(u/Z_0)}D.
\]
于是只有平方自由 \(u\) 有贡献。

设短变量是 \(u\)，长变量是 \(v\), \(uv\asymp P\), 并按
\[
\frac hu=\frac ab,\qquad (a,b)=1,\quad h=ag,\quad u=bg
\]
分组。由于 \(u\) 平方自由，只有平方自由 \(b\) 贡献，并且
\[
\mu(bg)=\mu(b)\mu(g)\mathbf 1_{(g,b)=1}.
\]
物理单位条件还要求 \(u,q\)=1，因此实际投影是 \(g,bq\)=1；后续 Davenport 估计以 \(bq\) 为模数。
固定 \((a,b)\) 后，边界纤维是带平滑权的
\[
\sum_g \mu(g)\mathbf1_{(g,bq)=1}
\,c_{ag}\,\frac{\log(bg/Z_0)}D.
\]

## 2. 长纤维的 Möbius 估计

已有 Route444 使用的 Davenport 单位投影估计可按同一证明用于此处。若
\[
G\ge Y:=\exp((\log N)^c),\qquad \frac12<c<1,
\]
则对 \(b\le N^C\) 和固定深度 smooth 权 \(w(g)\)，任意 \(A>0\) 给出
\[
\sum_{G<g\le2G}\mu(g)\mathbf1_{(g,bq)=1}w(g)
\ll_{A,c,C} G(\log N)^{-A}.
\]
理由是单位投影的 Euler 展开只产生
\(\sum_{d\in\mathcal S(b)}d^{-1}\ll\log\log N\)，而对
\(G/d\) 使用 Davenport 的
\[
M(X)\ll X\exp\!\big[-c_0(\log X)^{3/5}
(\log\log X)^{-1/5}\big].
\]
当 \(G\ge \exp((\log N)^c)\) 且 \(c>1/2\) 时，大除数尾部
\(G^{3/4}N^{o(1)}\) 被 \(G(\log N)^{-A}\) 吸收。有限阶 Abel 部分和保留同一估计。边界 taper 的额外 \(D^{-1}\) 乘在外面。

## 3. 比值纤维能量

在 \(g\asymp G\) 的块中，合法 primitive 比值的数量至多
\[
\ll \left(\frac HG+1\right)\left(\frac {Z_0}G+1\right)
\ll \frac{HZ_0}{G^2}
\]
（端点常数和固定 dyadic 因子吸收进 \(N^{o(1)}\)）。对短块 \(G<Y\)，单纤维绝对值至多 \(G/D\)，所以总平方能量为
\[
E_{\rm short}
\ll \frac{HZ_0}{D^2}\log Y
\ll HZ_0(\log N)^{c-2}.
\]
对长块，取上节的任意 \(A>2\)，每个块的平方能量为
\[
\ll HZ_0 D^{-2}(\log N)^{-2A};
\]
所有长 dyadic 块求和仍低于短块。因此
\[
\boxed{
\|\Gamma_{\rm boundary}\|_2^2
\ll HZ_0(\log N)^{c-2+o(1)}.
}
\]

这里没有把不同比值纤维的符号再次正化；这是对每条纤维先完成的真实 signed Möbius 估计。

## 4. 完成后的对数节省

长变量是剩余 prime \(\Lambda(v)\)，故
\[
\|\widehat B\|_2^2\ll qV\log N.
\]
使用完整 Kloosterman 算子 \(\|K_q\|=q\)、外层 \(1/(Hq)\) 以及 \(UZ_0\) 替代 \(U\) 的边界尺度 \(U=Z_0\)，有
\[
|T_q|
\ll
\frac{q}{Hq}
\sqrt{HZ_0(\log N)^{c-2}}
\sqrt{qV\log N}.
\]
由于 \(Z_0V\asymp P=Hq\)，化简为
\[
\boxed{
|T_q|\ll q(\log N)^{(c-1)/2+o(1)}
=
\frac{q}{(\log N)^{(1-c)/2-o(1)}}.
}
\]
正恢复 \(q\asymp Q\) 的物理模数后，最低边界原子贡献
\[
\ll \frac{N}{(\log N)^{(1-c)/2-o(1)}}.
\]

例如 \(c=3/4\) 给出 \(L^{-1/8+o(1)}\)；取 \(c\downarrow1/2\) 可逼近 \(L^{-1/4+o(1)}\)。

## 5. 作用与限制

这是一个真实的固定对数节省，但只作用于最低短变量边界原子。它不能自动转移到其余 \(c(u)\) 单元，因为在那里系数是
\[
b_Z(u)= -\sum_{\substack{d\mid u\\d\le Z}}\mu(d),
\]
不再等于单个 \(\mu(u)\)；沿比值纤维的 Möbius cancellation 需要新的 divisor-fiber theorem。把 U32 的边界节省乘到整个 Type-II 包会错误地重复使用它。

因此 U32 完成了一个可独立验证的局部组件：
\[
\boxed{\text{lowest short-variable boundary: fixed-log saving proved; remaining cells and U1 remain OPEN}.}
\]
二元哥德巴赫猜想仍为 **OPEN**。




