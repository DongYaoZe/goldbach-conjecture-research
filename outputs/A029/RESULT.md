# A029 — 将最低射线法扩到增长的短系数窗口

交付状态：FINAL

数学状态：

- **PROVED**：对任意固定 `J`（更一般地任意满足 `J Z0 <= Z1` 的实数 `J>1`），`Z0<n<=J Z0` 上存在完整的 `k=n/d` 有符号有限展开；平方后全部 `(k,l)` 交叉项有精确 Möbius/gcd 公式，非平方自由项和严格端点都被保留。
- **CONDITIONAL**：若沿用 A006 明写的真实射线权重假设 `W(B)`（统一有界/BV，除 `(g,bq)=1` 外无额外离散 `g` selector），则该射线法可扩到增长的 `J`，且可完整恢复到 `q` 求和。
- 在该条件框架且没有额外未预算 restoration 因子时，对任意固定 `kappa<1/10`，可取
  \[
  J\le \exp((\log N)^\kappa)
  \]
  仍保留固定的对数节省。特别地，任意固定幂 `J=(log N)^A` 都远在可证范围内。
- **OPEN（真实物理接口）**：A006 的 `W(B)` 尚未被证明为实际 pre-Cauchy/分离后的物理权重事实。因此本任务没有把上述条件能量估计提升成无条件物理组件，更没有推出 Goldbach。

下文给出可逐行复核的展开、交叉项计价、射线能量和恢复。

## 1. 一般固定 `J` 的精确有限展开

记
\[
U:=Z_0,\qquad D=\log(Z_1/Z_0),
\]
且使用 A008 的 taper 定义
\[
w(d)=\frac{\log(Z_1/d)_+-\log(Z_0/d)_+}{D},
\qquad
c(n)=\sum_{d\mid n}\mu(d)(1-w(d)).
\]

只要
\[
U<n\le JU\le Z_1,
\tag{1.1}
\]
所有除数 `d|n` 都满足 `d<=Z1`。于是

- `d<=U` 时 `1-w(d)=0`（包括严格边界 `d=U`）；
- `U<d<=Z1` 时
  \[
  1-w(d)=\frac{\log(d/U)}D.
  \]

因此
\[
c(n)=\frac1D\sum_{\substack{d\mid n\\d>U}}\mu(d)\log(d/U).
\tag{1.2}
\]
令
\[
k=n/d.
\]
条件 `d>U` 精确等价于 `n>kU`。又 `n<=JU`，所以必有严格的 `k<J`；若 `J` 是整数且 `n=JU`，`k=J` 对应 `d=U`，仍然不贡献。故
\[
\boxed{
 c(n)=\frac1D
 \sum_{\substack{k\in\mathbb Z_{\ge1},\ k<J\\k\mid n\\n>kU}}
 \mu(n/k)\log\frac{n}{kU}.
}
\tag{1.3}
\]

对固定整数 `J`，这就是 `k=1,...,J-1` 的精确有限式；A008 的 `J=4` 三项式正是它的特例。

该公式说明一个必须保留的事实：第 `k` 项是否存在取决于 `n/k` 是否平方自由，而不是 `n` 本身是否平方自由。即使 `mu(n)=0`，某些 `mu(n/k)` 仍可非零。

## 2. 全部 `(k,l)` 交叉项的精确 Möbius 结构

设
\[
I_k(n):=1_{k\mid n}\,1_{n>kU},
\qquad
L_k(n):=\log\frac{n}{kU}.
\]
由 (1.3)，平方后没有任何理由先正化：
\[
\boxed{
D^2c(n)^2=
\sum_{\substack{k,l<J}}
I_k(n)I_l(n)\,
\mu(n/k)\mu(n/l)L_k(n)L_l(n).
}
\tag{2.1}
\]

现在固定一对实际出现的 `k,l`。令
\[
d=(k,l),\qquad k=da,\qquad l=db,\qquad(a,b)=1.
\]
因为 `k|n,l|n`，可唯一写成
\[
n=dabm.
\]
于是
\[
\frac nk=bm,\qquad \frac nl=am.
\]
有精确恒等式
\[
\boxed{
\mu(n/k)\mu(n/l)
=\mu(a)\mu(b)\mu(m)^2\,1_{(m,ab)=1}.
}
\tag{2.2}
\]
证明只用 `(a,b)=1`：若任一 `a,b,m` 含平方因子或 `m` 与 `ab` 不互素，则两边都为零；否则
\[
\mu(bm)\mu(am)=\mu(b)\mu(m)\mu(a)\mu(m)
=\mu(a)\mu(b)\mu(m)^2.
\]

(2.2) 是 A008 中 `AB,AC,BC` 三种符号的统一一般式。特别地：

- 交叉项的符号由 `mu(a)mu(b)` 决定，并不总为负或总为正；
- 公共因子 `d=(k,l)` 完全从两个 Möbius 商中消失，所以 `n=dabm` 本身可以含平方因子；
- 因此不能把 (2.1) 偷换成只带 `mu(n)^2` 的平方自由模型，也不能丢掉真实交叉项。

本任务的有限 sanity check 对 `n<300` 的全部 divisor pairs `(k,l)` 检查 (2.2)，失配为 0。

## 3. 沿真实约分射线的 `k` 分解和 gcd 条件

沿用 A002 的有符号约分射线
\[
h=\sigma ag,\qquad u=bg,
\qquad \sigma=\pm1,\quad (a,b)=1.
\]
固定 good modulus `q`，真实单位条件仍是
\[
(bg,q)=1.
\tag{3.1}
\]

对 (1.3) 的某个 `k`，令
\[
\delta_k=(k,b),\qquad e_k=\frac{k}{\delta_k},
\qquad b_k=\frac b{\delta_k}.
\]
则
\[
\boxed{k\mid bg\iff e_k\mid g.}
\tag{3.2}
\]
写 `g=e_k m` 后
\[
\frac{bg}{k}=b_km.
\]
所以该 `k` 分量的 Möbius 因子为
\[
\mu(b_km)
=\mu(b_k)\mu(m)1_{(m,b_k)=1},
\tag{3.3}
\]
其中若 `b_k` 非平方自由，整项自动为零。由 (3.1)，非零项还要求
\[
(b,q)=1,\qquad(e_k,q)=1,\qquad(m,q)=1.
\tag{3.4}
\]
因此真正进入 projected Möbius 和的互素条件是
\[
(m,b_kq)=1.
\tag{3.5}
\]

在任一物理 `u` cell 内，第 `k` 个射线分量可精确写成
\[
\boxed{
C_{q,\sigma,a,b;k}
=\frac{\mu(b_k)}D\,1_{(be_k,q)=1}
\sum_m
\mu(m)1_{(m,b_kq)=1}
\log\frac{be_km}{kU}\,
W_q(\sigma ae_km,be_km),
}
\tag{3.6}
\]
并保留原来的所有连续 cutoff、`h` support 和 cell 边界；不存在额外的 `(a,m)=1` 条件。

完整射线系数是
\[
C_{q,\sigma,a,b}=\sum_{k<J}C_{q,\sigma,a,b;k},
\tag{3.7}
\]
故平方能量真正包含
\[
|C_{q,\sigma,a,b}|^2
=\sum_{k,l<J}C_k\overline{C_l}.
\tag{3.8}
\]
后面的上界会显式计价这一双和，而不是用未说明的 `tau(n)` 或 `N^{o(1)}` 将它抹掉。

## 4. 一个显式支付全部交叉项的 gcd 平均引理

为了处理增长窗口，把 `u` 再分成乘法 dyadic cells
\[
X<u\le2X,\qquad X=RU,
\]
并令
\[
K:=2R.
\]
在此 cell 中所有实际 `k` 都满足 `k<K`，且
\[
0<L_k(u)\le \log(K/k).
\]
定义
\[
w_k:=\log(K/k),
\qquad
S_K(b):=\sum_{1\le k<K}w_k\frac{(k,b)}k.
\tag{4.1}
\]

**引理。** 对所有 `B>=1,K>=2`，
\[
\boxed{
\sum_{b\le B}S_K(b)^2
\ll B(1+\log K)^7.
}
\tag{4.2}
\]
绝对常数与 `B,K` 无关。

证明如下。使用精确 gcd 展开
\[
(k,b)=\sum_{d\mid(k,b)}\varphi(d),
\]
得到
\[
\sum_{b\le B}(k,b)(l,b)
=\sum_{d\mid k}\sum_{e\mid l}
\varphi(d)\varphi(e)\left\lfloor\frac{B}{[d,e]}\right\rfloor
\le
B\sum_{d\mid k}\sum_{e\mid l}
\frac{\varphi(d)\varphi(e)}{[d,e]}.
\tag{4.3}
\]
这里没有 `+1` 误差，因为倍数个数就是 `floor(B/[d,e])<=B/[d,e]`。

代回并写 `k=dr,l=es`，用 `varphi(d)<=d`：
\[
\frac1B\sum_{b\le B}S_K(b)^2
\ll
\sum_{d,e<K}\frac1{[d,e]}
\left(\sum_{r<K/d}\frac{\log(K/(dr))}{r}\right)
\left(\sum_{s<K/e}\frac{\log(K/(es))}{s}\right).
\tag{4.4}
\]
而
\[
\sum_{r<Y}\frac{\log(Y/r)}r\ll(1+\log Y)^2.
\tag{4.5}
\]
令 `d=ga,e=gb,(a,b)=1` 并丢掉互素限制，则
\[
\sum_{d,e<K}
\frac{(1+\log(K/d))^2(1+\log(K/e))^2}{[d,e]}
\]
\[
\le
\sum_{g<K}\frac1g
\left[
\sum_{a<K/g}
\frac{(1+\log((K/g)/a))^2}{a}
\right]^2
\ll
\sum_{g<K}\frac{(1+\log(K/g))^6}{g}
\ll(1+\log K)^7.
\tag{4.6}
\]
这证明 (4.2)。

因此所有 `(k,l)` 交叉项已经通过一个明确的 `log^7 K` 代价支付；没有使用任何未量化 divisor bound。

## 5. 短 `g` 块：无 Möbius cancellation 的射线能量

本节只需要 A006 `W(B)` 的 `|W|<<1` 部分；任意离散 selector 若只是删项也不会使此上界变坏。

在 `g~G` 上，(3.2) 给出
\[
\#\{G<g\le2G:e_k\mid g\}\le\frac{2G}{e_k}
=2G\frac{(k,b)}k.
\tag{5.1}
\]
故固定射线 `(sigma,a,b)` 上
\[
\sum_{g\sim G}|c(bg)W|
\ll\frac GD S_K(b).
\tag{5.2}
\]

存在该块时 `|a|<<H/G`，而 `b<<X/G`。所以该 `g` 块的射线平方能量满足
\[
\begin{aligned}
E_G
&\ll\frac HG\sum_{b\ll X/G}
\left(\frac GD S_K(b)\right)^2\\
&\ll \boxed{
HX(1+\log K)^7D^{-2}}.
\end{aligned}
\tag{5.3}
\]

注意 (5.3) 是通过 `S_K(b)^2` 的完整双和得到的，并非先把每个 `c(bg)` 用 `tau(bg)` 正化。

## 6. 长 `g` 块：逐 `k` 变元后的 projected Davenport

现在使用 A006 的完整条件接口 `W(B)`：每个 raywise 权重在 dyadic `g` 块上统一 `||W||_infty<<1`、`Var(W)<<L^B0`（这里记该固定指数为 `B0`，避免与分母变量 `b` 混淆），且除单位投影外没有额外离散 `g` selector。

取一个固定 `rho>0`，并对当前 `K` 设置分界
\[
G_*:=K\exp(L^\rho),
\qquad L=\log N.
\tag{6.1}
\]
若 `G>G_*`，则对每个 `e_k<K`，变元 `g=e_km` 后都有
\[
m\asymp G/e_k\ge \exp(L^\rho).
\tag{6.2}
\]

A006 的 projected Davenport 推导于是可原样用于模数 `b_kq<=N^C`：给任意固定 `A_p`，只需 ordinary Davenport 取足够大的固定指数 `A_0`（具体仍可取 `A_p<rho A_0-1`），便有相应的 projected prefix saving `L^{-A_p}`。

在第 `k` 项中
\[
f_k(m)=\log\frac{be_km}{kU}\,W_q(\sigma ae_km,be_km).
\]
其上确界及总变差满足
\[
\|f_k\|_\infty+\operatorname{Var}(f_k)
\ll L^{B0}w_k;
\tag{6.3}
\]
原因是 `log(be_km/(kU))<=w_k`，而从 `g` 序列抽取 `e_k` 的倍数不会增加总变差。

分部求和并除以 `D~L`，第 `k` 项满足
\[
|C_{k;G}|
\ll \frac{G}{e_k}w_k L^{B0-A_p-1}.
\tag{6.4}
\]
把 `k` 全部相加，得到
\[
|C_G|\ll G S_K(b)L^{B0-A_p-1}.
\tag{6.5}
\]
再用 (4.2)，每个长块
\[
E_G\ll HX(1+\log K)^7L^{2B0-2A_p-2}.
\tag{6.6}
\]
长 `g` 的 dyadic 块总数 `O(L)`，故
\[
\boxed{
E_{\rm long}(X)
\ll HX(1+\log K)^7L^{2B0-2A_p-1}.
}
\tag{6.7}
\]

## 7. 单个 `u` cell 的总能量

短块个数为
\[
O(\log G_*)=O(\log K+L^\rho).
\]
由 (5.3)、(6.7) 与 `D~L`，
\[
\boxed{
E_X:=\|\Gamma_{c,X}\|_2^2
\ll HX(1+\log K)^7
\left[
\frac{\log K+L^\rho}{L^2}
+L^{2B0-2A_p-1}
\right].
}
\tag{7.1}
\]

A002 的 residue-to-ray 注入在这里仍可用。最低 cell 的 determinant bound 在把 `u` 放大至 `JU` 时至多多一个 `J` 因子；对下文所有 `J=N^{o(1)}`，固定紧集 `beta<7/12` 所留下的正幂余量吸收这个因子。因此 good target-gcd + strict-cell lifting 仍把不同实际有符号约分射线分开。

## 8. 乘长素数 Fourier norm 并完整恢复

当前 `u` cell 尺度为 `X`，互补长变量尺度记为 `V_X`。物理乘积关系仍是
\[
XV_X\asymp P=HQ.
\tag{8.1}
\]
A006 的长素数平方范数与 completion 恢复为
\[
\|\widehat B_q\|_2^2\ll qV_XL,
\qquad
|T_{q,X}|\ll\frac1H E_X^{1/2}(qV_XL)^{1/2}.
\tag{8.2}
\]
利用 `q~Q` 与 (8.1)，所有 `H,X,V_X` 恰好消掉，得到
\[
\boxed{
|T_{q,X}|
\ll q(1+\log K)^{7/2}
\left[
\frac{(\log K+L^\rho)^{1/2}}{L^{1/2}}
+L^{B0-A_p}
\right].
}
\tag{8.3}
\]

对 `q~Q` 正求和，`Q^2=N`。再把
\[
U<u\le JU
\]
分成 `O(1+log J)` 个 dyadic `X` cells，并只用三角不等式恢复（不假装不同 cells 正交），可得整个增长窗口
\[
\boxed{
\sum_{q\asymp Q}|T_q(U<u\le JU)|
\ll N(1+\log J)^{9/2}
\left[
\frac{(\log J+L^\rho)^{1/2}}{L^{1/2}}
+L^{B0-A_p}
\right].
}
\tag{8.4}
\]

这就是本任务的显式 `J` 依赖和完整恢复式。`1/H` 已在 (8.2) 只恢复一次；长素数的 `sqrt(L)` 代价也已包含。没有额外 `N^{o(1)}` 被藏起来。

若实际物理 superposition 另有总 `l1` restoration 代价 `L^R0`，则 (8.4) 右侧必须整体再乘 `L^R0`；本任务不把它假定为零，除非明确采用 A006 的“无额外未预算 restoration”条件。

## 9. 最大可证增长窗口

### 9.1 任意固定幂 `J=(log N)^A`

此时
\[
\log J\asymp\log L.
\]
取任意小的固定 `rho>0`，(8.4) 的短端为
\[
N\,L^{-(1-\rho)/2}(\log L)^{9/2},
\]
而长端可通过把 ordinary Davenport 的固定指数取得足够大，使 `A_p-B0` 任意大。因此对每个固定 `A`，都有固定正对数节省；实际上可逼近 `L^{-1/2}`（但不能把 `rho=0` 直接代入 Davenport 拼接）。

所以 **所有固定 polylog 窗口都通过本条件性射线能量账目**。

### 9.2 stretched-log 窗口 `J=exp(L^kappa)`

令
\[
\log J=L^\kappa,
\qquad 0<\kappa<1.
\]
在 (6.1) 中可取任意固定 `0<rho<kappa`。于是
\[
\log J+L^\rho\asymp L^\kappa.
\]
(8.4) 的短端成为
\[
N\,L^{(9/2)\kappa+\kappa/2-1/2}
=oxed{N L^{5\kappa-1/2}}.
\tag{9.1}
\]
长端仍可用足够大的固定 Davenport 指数压到更小，因为 `rho>0` 固定。

因此
\[
\boxed{\kappa<1/10}
\tag{9.2}
\]
时存在固定净对数节省
\[
\sum_{q\asymp Q}|T_q|
\ll N L^{-\sigma},
\qquad
\sigma<\frac12-5\kappa
\]
（取长端更强即可）。在 `kappa=1/10`，本账目的短端恰降到 `N L^0`，不再给固定 log saving；`kappa>1/10` 时该方法的显式上界反而增长。

所以在“不额外使用 cell 间正交、不改进 gcd 平均的 log^7、完整 l1 恢复”的当前证明中，**最大可证 stretched-log 窗口是任意 `kappa<1/10`；端点 `1/10` 本方法不通过。** 这不是反例，只是当前严格账目的边界。

若还有额外 restoration `L^R0`，(9.1) 改成
\[
N L^{5\kappa-1/2+R0},
\]
故需要
\[
\kappa<\frac{1/2-R0}{5}.
\tag{9.3}
\]

## 10. 几何/taper 范围检查

本任务给定
\[
Z_1/U=N^\eta,
\qquad
R/U=N^{1/12-4\eta}.
\]
因 `0<eta<=1/60`，后一个指数至少为 `1/60>0`。所有
\[
J\le\exp(L^\kappa),\qquad\kappa<1
\]
均为 `N^{o(1)}`，所以充分大 `N` 时同时满足
\[
JU<Z_1,\qquad JU<R.
\]
因此 (1.3) 的 taper 公式和本路线的短变量几何上限都不会先于 (9.2) 成为障碍。

## 11. 输入边界、父验收修正和实际作用

本任务使用但未重证：

1. A008 的 taper 定义及 `c=(mu-alpha)*1`；一般固定 `J` 公式 (1.3) 本文已从该定义重新推导。
2. A002 的 good target-gcd + strict-cell ratio lifting 和精确 ray-energy 恒等式；增长 `J=N^{o(1)}` 只消耗其固定正幂几何余量。
3. A006 的 **条件** 权重接口 `W(B)`、projected Davenport 拼接、长素数 Fourier 范数和 completion 的唯一 `1/H` 恢复。
4. ordinary Davenport 允许任意固定 log-saving 指数。

明确**没有**使用 A005 §2 那条针对另一条固定 `h` 射线所得的 BV 结论来替代目标 `h=ag,u=bg` 的权重接口；这遵守本批父验收修正。A006 仍只是权重假设下的条件定理，本任务也没有把它冒充成真实物理权重事实。

### 实际作用

A029 把 A008 的固定三项公式推广成一般 `k<J` 的完整有符号展开，并证明交叉项可以通过 gcd 平均以 `log^7 J` 显式支付，而不需要未计价的 divisor bound。在 A006 的同一条件物理接口下，最低射线法并不局限于固定 `J`：它覆盖所有 polylog `J`，甚至覆盖
\[
J=\exp((\log N)^\kappa),\qquad\kappa<1/10,
\]
并在完整 `q` 求和和 dyadic-cell 恢复后仍有净 log saving。

真正剩余的最小命题没有改变但被 sharpen 了：**审计实际 pre-Cauchy/分离权重，证明目标射线 `h=ag,u=bg` 上确实满足 A006 的统一 bounded/BV 接口且没有额外离散 `g` selector，并量化所有 restoration 的 `L^R0`。** 一旦该接口成立，上述增长窗口账目已经闭合。
