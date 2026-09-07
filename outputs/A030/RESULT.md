交付状态：FINAL

数学状态：PARTIAL PROVED / FULL-RANGE OPEN / STRONGER ENERGY SAVING REFUTED ABOVE Z1 / GRAHAM ORIGINAL SOURCE STILL UNVERIFIED。

# A030 — 覆盖整个短 c 范围的能量估计

## 1. 结论摘要

本题把短 `c` 的 ratio energy 拆成了真正不同的两部分，并得到三个可复核结论。

1. **整个 `Z0<U<=sqrt(P)` 的对角项已经由 A007 的 Graham 全前缀二次矩覆盖。** 对任意 dyadic `u~U`，
   \[
   E_{\rm diag}(U)\ll H\sum_{U<u\le2U}c(u)^2\ll \frac{HU}{D},
   \qquad D=\eta\log N.
   \]
   若 `2U<=Z1`，还保留 transition 强化
   \[
   E_{\rm diag}(U)\ll \frac{HU\log(2U/Z0)}{D^2}.
   \]
   但这只是 `g1=g2` 对角，不能当成完整 ratio energy。

2. **超过最低固定窗口的一段真实算术区域可以闭合。** 令 `L=log N`。对
   \[
   Z_0<U\le Z_0L^{1/16}
   \tag{1.1}
   \]
   的任意 dyadic cell，在正确的 ray 参数
   \[
   h=ag,\qquad u=bg,\qquad (a,b)=1
   \]
   下，利用 `u<Z1` 的 exact complementary-divisor 展开，再把短 `g` 纯计数与长 `g` 的 unit-projected Davenport 拼接，可得到无额外离散 ray selector 的规范化算术/BV atom
   \[
   \boxed{\mathcal E_c(U)\ll HU L^{-9/8+o(1)}.}
   \tag{1.2}
   \]
   与长素数 Fourier norm 及精确 `1/H` 恢复后，单 atom 给
   \[
   \boxed{\sum_{q\asymp Q}|T_q(U)|\ll N L^{-1/16+o(1)}.}
   \tag{1.3}
   \]
   这严格超过 A006 只处理最低 fixed cell 的范围。对**真实完整物理 packet**，(1.2)–(1.3) 仍继承 A005 的唯一接口缺口：必须先证明完整 coefficient 沿 ray 除 `(g,bq)=1` 外没有额外离散 `g`-selector，并量化全部 restoration 的固定 log 代价。若额外恢复总成本为 `L^R`，(1.3) 的净指数变成 `1/16-R`。

3. **从 `U>=Z1` 起，想靠 ratio energy 本身取得比 `HU/L` 更强的固定负对数是不可能的。** 因为 `c(p)=-1` 对所有 prime `p>=Z1`，而 prime-short ratio 是 singleton。对 good modulus 且删去 `(p,q)>1` 后仍有
   \[
   \boxed{\mathcal E_c(U)\gg \frac{HU}{\log U}\asymp \frac{HU}{L},\qquad U\ge Z_1.}
   \tag{1.4}
   \]
   所以全上半段即使把交叉项完美压到 diagonal 量级，也只能恢复到 complete-operator 的中性 `N` 级；若要在这里继续为 Goldbach 获得固定节省，必须使用 Kloosterman/跨 `q` 的 signed structure，而不是继续要求 `\mathcal E_c\ll HU L^{-1-\delta}`。

因此本题没有关闭整个短 `c` 范围，但已经：

- 关闭全范围 diagonal；
- 把边界可处理区从 fixed multiple 扩到 `Z0 (log N)^{1/16}`；
- 给出一个精确 full-range ray decomposition，明确真正需要的 Graham/Barban–Vehov 形状；
- 证明 `U>=Z1` 上“energy 自身再多省一个固定 log”的目标是错误目标。

---

## 2. 正确的 ratio-energy 展开：对角与交叉不能混

只在父级 good-modulus equality-lift 范围工作。固定一个规范化 material `h` atom；为看清算术先把 smooth weight 写成 1。父级 lifting 把 residue collision 提升为
\[
h_1u_2=h_2u_1.
\]
正确参数化是
\[
h=ag,\qquad u=bg,\qquad (a,b)=1,
\tag{2.1}
\]
不是 A005 §2 中为另一条射线使用过的固定-`h` 参数。

于是纯算术 ratio energy 是
\[
\mathcal E_c(U)
=
\sum_{(a,b)=1}
\left|
\sum_{\substack{g:\ U<bg\le2U\\ 0<|ag|\ll H\\(bg,q)=1}}
 c(bg)
\right|^2.
\tag{2.2}
\]
展开平方：
\[
\mathcal E_c=E_{\rm diag}+E_{\rm cross}.
\]

### 2.1 对角

`g1=g2` 时，每个物理 pair `(h,u)` 只出现一次，所以
\[
E_{\rm diag}
\le C H\sum_{U<u\le2U}c(u)^2.
\tag{2.3}
\]
A007 的 q=1 Graham all-prefix 结果给，对全部 `U>=Z0`，
\[
\sum_{U<u\le2U}c(u)^2\ll \frac UD.
\tag{2.4}
\]
若 `2U<=Z1`，transition formula 更精细地给
\[
\sum_{U<u\le2U}c(u)^2
\ll \frac{U\log(2U/Z0)}{D^2}+\frac U{D^2}.
\tag{2.5}
\]
单位删除只会减小这一正二次矩。

这里实际只需要 Graham 的**上界**，参数范围是
\[
X\in[Z_0,2\sqrt P],\quad z_1=Z_0,\quad z_2=Z_1,
\tag{2.6}
\]
全部都是固定正幂尺度。A007 已从 Murty 2018 与 Balasubramanian–Murty 1992 的重述确认数学公式，但 Graham 1978 原 PDF 仍未直接读到；故本报告保留该 source-status，不伪称原论文编号已核。

### 2.2 交叉

`g1!=g2` 时，令 `G=max(g1,g2)`。交换求和后，核心变成
\[
E_{\rm cross}
=
\sum_{g_1\ne g_2}
\sum_b c(bg_1)c(bg_2)
\#\left\{a\ll \frac HG:(a,b)=1\right\},
\tag{2.7}
\]
其中 `b` 还须同时满足 `bg_i~U`。

所以真正的新对象是 two-dilate correlation
\[
\boxed{C_{g_1,g_2}(I)=\sum_{b\in I}c(bg_1)c(bg_2)\,\omega_{g_1,g_2}(b).}
\tag{2.8}
\]
普通 `sum c(n)^2` 只对应 `g1=g2=1` 一类平方矩，不能代替 (2.8)。

一个最简单的逻辑反例是把系数换成常数 1：其普通二次矩只是 `~U`，但 primitive-ray 参数化中每个 dyadic `g~G` block 有约 `HU/G^2` 条 ray、每条约 `G` 个点，于是每个 block 的 ratio energy 是 `~HU`，对 `O(log H)` 个 block 求和得到 `~HU log H`。因此“L2 norm 已知”本身不可能推出 ratio energy 没有 collision log。

---

## 3. 一个全范围 exact ray decomposition

这一步是本题最有用的新结构恒等式。

写
\[
w(d)=\frac{\log(Z_1/d)_+-\log(Z_0/d)_+}{D},
\qquad
c(n)=\sum_{d\mid n}\mu(d)(1-w(d)).
\tag{3.1}
\]
对任意 `s>=1` 定义 shifted taper
\[
w_s(e):=w(se)
=\frac{\log((Z_1/s)/e)_+-\log((Z_0/s)/e)_+}{D},
\tag{3.2}
\]
以及
\[
c_s(m):=\sum_{e\mid m}\mu(e)(1-w_s(e)).
\tag{3.3}
\]
令
\[
b^{(g)}:=\frac{b}{(b,g^\infty)},
\]
即从 `b` 中删掉所有素因子属于 `g` 的完整 prime-power 部分。因为 `mu(d)!=0` 的 divisor `d|gb` 必为 squarefree，它唯一分成
\[
d=se,\qquad s\mid\operatorname{rad}(g),\quad e\mid b^{(g)},\quad(e,g)=1.
\]
于是精确得到
\[
\boxed{
 c(gb)=
 \sum_{s\mid\operatorname{rad}(g)}\mu(s)c_s\!\left(b^{(g)}\right).
}
\tag{3.4}
\]
本轮用一个小有限程序对随机小参数逐项核对了 (3.4)，无反例；证明本身是上面的 squarefree-divisor 唯一分解，不依赖有限计算。

### 3.1 为什么源参数范围没有长度障碍

在短变量里 `g<=|h|\ll H`，而
\[
H=N^{\beta-1/2},
\qquad
Z_0/H=N^{7/12-\beta+\eta}.
\]
因 `beta` 位于固定紧集 `K\Subset(9/16,7/12)`，令
\[
\delta_K=7/12-\max K>0.
\]
则对所有 `s<=g<=H`，
\[
Z_0/s\ge N^{\delta_K+\eta},
\qquad
Z_1/s\ge N^{\delta_K+2\eta}.
\tag{3.5}
\]
所以 shifted Graham/BV 所需的 cutoff 始终是**统一固定正幂**。真正的困难不是“缩放后 cutoff 太短”，而是缺少 mixed/dilated all-prefix theorem。

---

## 4. 现有 Murty mixed moment 实际能给什么

A011 已审过 Murty Proposition 2.4 在 q=1 的 mixed formula。对 shifted taper `c_s,c_t`，在同一个 running integer `n` 上把四个 mixed moments 展开，可得到 high-branch 主系数。

设 `s<=t`。四个 `log min` 的组合为
\[
K(s,t)
=
\log\min(Z_1/s,Z_1/t)
-\log\min(Z_1/s,Z_0/t)
-\log\min(Z_0/s,Z_1/t)
+\log\min(Z_0/s,Z_0/t),
\]
直接化简成
\[
\boxed{K(s,t)=\bigl(D-\log(t/s)\bigr)_+.}
\tag{4.1}
\]
对称写即
\[
K(s,t)=\bigl(D-|\log(s/t)|\bigr)_+.
\]
因此在 Murty 适用的同变量 mixed prefix 上，
\[
\sum_{n\le X}c_s(n)c_t(n)
=
\frac{X}{D^2}\bigl(D-|\log(s/t)|\bigr)_+
+O\!\left(\frac{X+Z_1^2/(st)}{D^2}+1\right).
\tag{4.2}
\]
这里 `+1` 只记录包含 n=1 时 `c` 与 Murty normalized `a` 的单点差异；dyadic 大区间无影响。若对 Prop. 2.4 采用 A011 的直接证明读法，(4.2) 没有另需 `X>=Z_1^2/(st)` 的 statement 条件；若坚持把其所在 Theorem 2.1 的外层条件一起保留，则只能在相应更长范围使用。这一 source nuance 不影响下面的负结论。

(4.2) 很有价值，因为它显示 shifted tapers 的 covariance 是一个 triangular kernel。但它**还不是** A030 所需定理，原因有三层：

1. A007/Graham 给的是一个 taper 自身的 all-prefix square，未给 `s!=t` 的全 transition mixed covariance；
2. (3.4) 的两个 ray gcd `g1,g2` 会产生不同的 `b^(g1), b^(g2)`，不是同一个 running integer；
3. 把 `b` 的 `g1g2`-smooth prime-power 部分分层后，会出现 `c_s(r_1m)c_t(r_2m)` 形式的 two-dilate mixed sum及 semigroup projector，而不是 Murty Prop. 2.4 原样。

所以实际需要的源输入是一个 **mixed all-prefix / two-dilate Barban–Vehov covariance theorem**，而不是再重复一个 ordinary square moment。

---

## 5. 一个硬下界：U>=Z1 时 energy 多省一 log 不可能

这是本题对全范围最重要的停损结论。

对 `p>=Z1` prime，父级精确有
\[
c(p)=-1.
\tag{5.1}
\]
取 `U>=Z1`，`p\in(U,2U]`，且 `p\nmid q`。因为 `H<U<p`，若另一个 `(h',u')` 与 `(h,p)` 在 good modulus 下撞到同一个 ratio residue，则 equality lift 给
\[
\frac hp=\frac{h'}{u'}.
\]
于是 `p|u'`。但 `u'\in(U,2U]` 且 `p>U`，区间内唯一可能的 `p` 的倍数就是 `u'=p`；继而 `h'=h`。所以每个 prime pair 是 singleton ray。

因此纯算术/unit-projected ratio vector 中这些坐标互不相撞，给
\[
\mathcal E_c(U)
\ge
\#\{h\}\sum_{\substack{U<p\le2U\\p\nmid q}}|c(p)|^2.
\tag{5.2}
\]
`q<=N^C` 在这个固定正幂 prime 区间只能含 `O_C(1)` 个这样的不同素因子；PNT 给
\[
\sum_{U<p\le2U,\ p\nmid q}1\gg \frac U{\log U}.
\]
所以
\[
\boxed{
\mathcal E_c(U)\gg \frac{HU}{\log U}\asymp_K \frac{HU}{L}
\qquad(U\ge Z_1).
}
\tag{5.3}
\]

结论：任何想在 `U>=Z1` 证明
\[
\mathcal E_c(U)\ll HU L^{-1-\delta}
\]
的纯 coefficient-energy 目标都被 (5.3) 直接否定。这个下界只针对算术/unit ray energy；真实物理权重若在 prime pairs 上额外消失，不能机械继承下界，但当前项目没有可用结构允许把这批 prime singleton 当作普遍消失。

---

## 6. 超过最低 fixed window 的可证明区域

现在完成任务要求的“选择一个超过最低固定窗口的非平凡区域”。取
\[
\boxed{Z_0<U\le Z_0L^{1/16}.}
\tag{6.1}
\]
因 `Z1/Z0=N^eta`，充分大 N 时 `2U<Z1`。

### 6.1 exact complementary-divisor formula

当 `n<Z1` 时，`1-w(d)=0` 对 `d<=Z0`，而对 `Z0<d<=n`，
\[
1-w(d)=\frac{\log(d/Z_0)}D.
\]
令 `m=n/d`，得到精确式
\[
\boxed{
 c(n)=\frac1D
 \sum_{\substack{m\mid n\\m<n/Z_0}}
 \mu(n/m)\log\frac{n}{mZ_0}.
}
\tag{6.2}
\]
本轮用独立有限整数检查验证了 (6.2) 与原定义逐项一致；代数证明即上面的换元。

在 (6.1) 的 dyadic cell 中，`n<=2U`，故 (6.2) 中
\[
m\le J:=2L^{1/16}.
\tag{6.3}
\]
从而有粗但足够的统一点值
\[
|c(n)|
\ll \frac{J\log J}{D}
\ll L^{-15/16}\log L.
\tag{6.4}
\]

### 6.2 短 ray gcd：纯计数

取
\[
G_*:=\exp(L^{3/4}).
\]
在一个 `g~G<=G_*` block 中，admissible `(a,b)` 数目为
\[
\ll \frac HG\frac UG=\frac{HU}{G^2}.
\]
每条 ray 有 `O(G)` 个 g 点。由 (6.4)，一个 block 的正能量至多
\[
\ll HU\,L^{-30/16}(\log L)^2.
\]
`g<=G_*` 的 dyadic block 数为 `O(log G_*)=O(L^{3/4})`，故
\[
\boxed{
E_{g\le G_*}
\ll HU L^{-9/8+o(1)}.
}
\tag{6.5}
\]
单位删除只会减小这一正估计。

### 6.3 长 ray gcd：每个 complementary m 重新化为 Möbius 和

固定 (6.2) 中一个 `m|bg`，令
\[
d=(m,b),\qquad b=db_0,\qquad g=(m/d)g_0.
\tag{6.6}
\]
由 `m|bg`，`m/d|g`，且
\[
\frac{bg}{m}=b_0g_0.
\]
所以
\[
\mu(bg/m)
=\mu(b_0g_0)
=\mu(b_0)\mu(g_0)1_{(g_0,b_0)=1}
\tag{6.7}
\]
（若 `b0` 非 squarefree 则此组件直接为 0）。物理 unit 条件 `((bg),q)=1` 在非空组件上再给 `(g0,q)=1`，故长 ray 只剩
\[
\mu(g_0)1_{(g_0,b_0q)=1}
\]
乘以
\[
\frac{\log(b_0g_0/Z_0)}D
\]
及已有 smooth/BV 权。

当原 `g>G_*` 时，因 `m<=J`，
\[
g_0\ge G_*/J
=\exp(L^{3/4}-O(\log L)).
\tag{6.8}
\]
这仍在 A006 的 subpower projected-Davenport 区间。普通 Davenport 可请求任意固定 log power；semigroup projector 的 harmonic factor只损固定 log，square-root Euler tail为
\[
\exp(-cL^{3/4}+O(\sqrt L)),
\]
故对任意预定 `A_p` 可得到统一 prefix cancellation。`m<=J` 带来的 `L^{1/16+o(1)}` 个有限组件及 `log(b0g0/Z0)<=O(log L)` 都能由多请求若干 Davenport log powers吸收。

若一个 normalized physical atom 沿 ray 的其余权重满足 A005 已审出的 fixed-polylog BV，并且**没有额外离散 g-selector**，可把长端指数写得更明确。固定 `m,d` 与一个 `g0~G0` block，admissible `(a,b0)` 数目至多
\[
\ll \frac{Hd}{mG_0}\frac{U}{mG_0}
=\frac{HUd}{m^2G_0^2}.
\]
projected Davenport + partial summation 使每条该组件的 ray sum 为
\[
\ll G_0 L^{B-A_p-1+o(1)}.
\]
故固定 `(m,d)` 的 block energy 至多
\[
\ll HU\frac d{m^2}L^{2B-2A_p-2+o(1)}.
\]
先求 `d|m`、`m<=J`，再用一次 Cauchy 合并同一 ray 上至多 `J` 个 `m`-组件，并求 `O(L)` 个 dyadic long blocks，得到
\[
E_{g>G_*}
\ll HU L^{-1+1/16+2B-2A_p+o(1)}.
\]
取例如 `A_p>=B+1/8`，右边为 `HU L^{-19/16+o(1)}`，严格小于短端的 `HU L^{-9/8+o(1)}`。所以可安全记录
\[
E_{g>G_*}\ll HU L^{-9/8+o(1)}.
\tag{6.9}
\]
对纯算术权 `W=1` 这是无条件的。

合并 (6.5)、(6.9)：
\[
\boxed{
\mathcal E_c(U)\ll HU L^{-9/8+o(1)},
\qquad Z_0<U\le Z_0L^{1/16}.
}
\tag{6.10}
\]

### 6.4 长素数恢复

长侧为 prime，父级 Parseval/Chebyshev 给
\[
\|\widehat B_q\|_2^2\ll qV L.
\]
完整 Kloosterman matrix norm 为 `q`，completion 前因子为 `1/(Hq)`，故
\[
|T_q|
\ll \frac1H\mathcal E_c(U)^{1/2}(qVL)^{1/2}.
\]
用 `UV\asymp Hq` 与 (6.10)：
\[
|T_q|\ll qL^{-1/16+o(1)}.
\tag{6.11}
\]
对 `O(Q)` 个 `q~Q` 正求和：
\[
\boxed{
\sum_{q\asymp Q}|T_q|
\ll N L^{-1/16+o(1)}.
}
\tag{6.12}
\]
这是一条真实超过最低 fixed cell 的算术/BV-atom 扩张。它没有解决 A005 的 literal full-weight factorization，因此不能升级成“完整物理 packet 已闭合”。

---

## 7. 全范围现在如何分区

### A. `Z0<U<=Z0 L^{1/16}`

算术/unit-projected ratio energy 已由 §6 闭合到
\[
HU L^{-9/8+o(1)}.
\]
在 A005 ray-factorization 假设下可恢复到单 atom `N L^{-1/16+o(1)}`。

### B. `Z0 L^{1/16}<U<Z1`

Graham diagonal 有
\[
E_{diag}\ll HU\frac{\log(2U/Z0)+1}{D^2},
\]
但 complementary-divisor 数 `U/Z0` 已不再是 fixed/polylog 小量，§6 的逐 `m` Davenport 拼接会失控。真正剩余项是 (2.8) 的 mixed/dilated cross covariance。

### C. `Z1<=U<=sqrt(P)`

Graham diagonal统一为 `O(HU/D)`；A011 的 direct mixed moment在足够长的 ordinary同变量范围可用，但仍不等于 two-dilate ray covariance。并且 §5 已证明
\[
\mathcal E_c(U)\gg HU/L
\]
的 prime singleton floor，所以这里最多值得追求匹配上界
\[
\mathcal E_c(U)\ll HU/L
\tag{7.1}
\]
（加可控 fixed logs），而不是更强的 `HU/L^{1+delta}`。

父级 `HU N^{o(1)}` positive ratio bound 与 (7.1) 之间仍差约一个 logarithmic layer。即使 (7.1) 最终证明，乘长 prime norm 后也只回到中性 `N` 级；全局 fixed saving 必须另从 actual Kloosterman / cross-modulus signed packet 来。

---

## 8. 实际需要的 Graham/Barban–Vehov 后继输入

一个足够且不明显过强的 source-level 目标应直接面向 (3.4)，而不是再给 ordinary square moment：

> **Mixed all-prefix two-dilate BV covariance（所需形状）**。统一于 `g1,g2<=H`, `s_i|rad(g_i)`，以及由 `b` 的 `g1g2`-smooth部分产生的 dilates/projectors，对
> \[
> \sum_{m\le X}c_{s_1}(r_1m)c_{s_2}(r_2m)
> \]
> 给出全 prefix / transition 估计，所有 cutoffs `Z_i/s_j` 的隐常数统一；并允许 semigroup unit projection。至少要能在 aggregate `g1,g2` 求和后证明 (7.1)。

所有 scaled cutoffs 已由 (3.5) 保证是固定正幂，所以这不是“极短参数”问题。A007 只给 `r1=r2=1,s1=s2` 的同 taper square；A011/Murty 给 ordinary same-running-variable mixed moment并带 `Z_iZ_j` counting error。两者都没有直接提供上述 theorem。

如果后继只想先解决一半，可以先证明较弱的 aggregate 版本：对每个 dyadic `G`，直接控制
\[
\sum_{g_1\ne g_2\asymp G}
\sum_b c(bg_1)c(bg_2)
\#\{a\ll H/G:(a,b)=1\}
\]
到 `O(HU/L)` 的全 G 可求和量级；这比逐 pair 强求额外 log 更合理，也不会与 §5 的 singleton floor 冲突。

---

## 9. 与 A017 有限诊断的一致性

A017 在最低 boundary model 中数值看到 signed ray energy 约等于 diagonal，而 positive envelope 多出明显 collision mass。A030 的解析结果与此方向一致，但更精确地区分了两个区间：

- 靠近 `Z0`，系数本身有额外 `D^{-1}` 尺度，Möbius ray cancellation 能留下真正负 log；
- 到 `U>=Z1`，prime singleton 已把 energy 锁在 `HU/L`，不能再期待 coefficient energy 自身提供额外固定 log。

A017 仍只是有限模型，本报告没有把其数值现象当作证明输入。

---

## 10. 最小剩余命题

若下一任务以“完成 energy 覆盖”为目标，最小剩余命题是：

\[
\boxed{
\mathcal E_{c,q}(U)\ll_{K,\eta} \frac{HU}{\log N}\,L^{o(1)}
\quad\text{uniformly for }Z_0L^{1/16}<U\le\sqrt P,
}
\]
并把 `L^{o(1)}` 明确压成可预算 fixed-log 代价；证明必须处理 (3.4) 的 mixed/dilated cross terms，不能再次引用普通二次矩冒充 ratio energy。

若下一任务以“继续获得 Goldbach fixed saving”为目标，则在 `U>=Z1` 不应再加强 coefficient energy，而应转去 G1043 的 aggregate signed Kloosterman successor，因为 §5 已给出 energy-only 的硬下界。
