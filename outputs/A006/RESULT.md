# A006 — 带明确权重假设的长短射线拼接

交付状态：FINAL

数学状态：**CONDITIONAL PASS（仅最低 short-`c` cell 的规范化 signed ray energy）**。在下述显式、可检查但**尚未证明为真实物理权重事实**的射线正则性假设下，最低 cell 的平方能量有固定对数节省；取 `rho=3/4` 时可做到
\[
\|\Gamma_c\|_2^2\ll_{\eta,K,B}HU(\log N)^{-5/4},
\]
并在乘上长素数 Fourier 范数且恢复精确的 `1/H` 后得到单个规范化组件
\[
\sum_{q\asymp Q}|T_q|\ll_{\eta,K,B}N(\log N)^{-1/8}.
\]
这不是无条件物理结论；当前唯一未接上的接口是：**真实分离后的物理权重是否确实满足下面的 raywise bounded/BV 表示，且没有额外的离散 `g`-selector 或未预算的 logarithmic restoration cost。** Binary Goldbach 仍 OPEN。

## 1. 设置与本题新增的条件假设

记
\[
L=\log N,\qquad U=Z_0=N^{1/12+\eta},\qquad D=\eta L,
\]
并只看最低 cell
\[
U<u\le2U.
\]
因为 `Z1/Z0=N^eta>2`（充分大 `N`），指定材料 TAPER §7 的精确式在整个 cell 上成立：
\[
c(u)=\mu(u)\frac{\log(u/U)}D,
\qquad |c(u)|\le \frac{\log2}{D}\ll_\eta L^{-1}.
\tag{1}
\]

固定一个 good target-gcd modulus `q~Q`，并使用父级已经声明的 ratio lifting：模 `q` 的碰撞在本 cell 上提升为整数等式。把每条约分射线写成
\[
\frac hu=\frac ab,\qquad (a,b)=1,\quad b>0,\qquad h=ag,\quad u=bg.
\tag{2}
\]

本题**新增且仅作为充分条件**使用如下权重接口 `W(B)`：

1. 对每个 `q,a,b`，最低 cell 的规范化物理系数沿射线可写成
   \[
   c(bg)W_{q,a,b}(g)1_{(g,bq)=1},
   \tag{3}
   \]
   支持满足 `U<bg<=2U` 与 `0<|ag|<=H`。
2. 在每个 dyadic `g`-block `G<g<=2G` 上，
   \[
   \|W_{q,a,b}\|_\infty\ll1,
   \qquad \operatorname{Var}_G(W_{q,a,b})\ll L^B,
   \tag{4}
   \]
   常数对全部 `q,a,b,G` 一致。
3. 除 `(g,bq)=1` 外，不再有依赖 `g` 的离散 selector。连续/分段光滑 cutoff 必须已经包含在 `W` 中并服从 (4)。
4. 规范化 `q`-系数一致有界；长素数一侧的规范化权重也有界，使 Parseval/Chebyshev 给出
   \[
   \|\widehat B_q\|_2^2\ll qV L.
   \tag{5}
   \]
5. 本对数账目不允许最后再乘一个未量化的 `N^{o(1)}`。若真实物理 superposition/restoration 另有 `L^R` 的总 `l^1` 代价，则最后的 `1/8` 必须相应改成 `1/8-R`。

这些是本题的**假设**，不是已经证明的物理事实。

## 2. 射线上的 Möbius 化简

若 `b` 非平方自由，则 `mu(bg)=0` 对所有 `g`，该射线无贡献。若 `b` 平方自由，则
\[
\mu(bg)=\mu(b)\mu(g)1_{(g,b)=1}.
\]
结合物理单位条件 `(u,q)=1`，非零射线上 `(b,q)=1`，故 (3) 中最低 cell 的射线和精确变成
\[
S_{q,a,b}
=\frac{\mu(b)}D
\sum_g \mu(g)1_{(g,bq)=1}
\log(bg/U)W_{q,a,b}(g).
\tag{6}
\]
这正是为什么假设 3 中“只剩 `(g,bq)=1`”足够：reciprocal phase 在固定射线上为
\[
e_q(Nh\bar u)=e_q(Na\bar b),
\]
与 `g` 无关。

## 3. 取 `rho=3/4`，短 `g` 的纯计数代价

固定
\[
G_0=\exp(L^\rho),\qquad \rho=3/4.
\tag{7}
\]
对一个 dyadic block `g~G`，存在项必有
\[
|a|\ll H/G,\qquad b\ll U/G.
\]
所以 admissible `(a,b)` 的数目是
\[
\ll HU/G^2.
\tag{8}
\]

短块 `G<=G0` 不花任何 Möbius cancellation。由 (1)、`|W|<<1`，每个射线块的平方展开按 `g_1,g_2` 直接计数。一个 `g~G` 块中有 `O(G^2)` 个 `(g_1,g_2)`，故
\[
\sum_{a,b}|S_{q,a,b;G}|^2
\ll \frac1{L^2}\frac{HU}{G^2}G^2
\ll HU L^{-2}.
\tag{9}
\]

固定 `(a,b)` 时，`U<bg<=2U` 使其 `g`-区间长度比小于 2，所以它只碰到 `O(1)` 个标准 dyadic blocks；没有额外的跨块 Cauchy 损失。`G<=G0` 的 dyadic 块数为
\[
O(\log G_0)=O(L^\rho).
\]
因此
\[
E_{\rm short}:=
\sum_{a,b}\left|\sum_{g\le G_0}(\cdots)\right|^2
\ll HU L^{\rho-2}.
\tag{10}
\]
取 `rho=3/4`：
\[
\boxed{E_{\rm short}\ll HU L^{-5/4}.}
\tag{11}
\]
这就是短射线端真正留下的平方能量 gain；TAPER §7 的全范围正计数 `HU(1+log H)/D^2` 中的 `log H~L` 被这里的 `log G0=L^{3/4}` 取代。

## 4. `g>G0` 的 projected Davenport，含 `B` 的精确代价

这里只把**ordinary Davenport** 当标准未重证输入：对任意固定 `A_0>0`，
\[
\sup_\theta\left|\sum_{n\le X}\mu(n)e(\theta n)\right|
\ll_{A_0}X(\log X)^{-A_0}.
\tag{12}
\]

对 `r=bq<=N^C`，BUFFER §10 的 projector 恒等式从头给出
\[
\mu(n)1_{(n,r)=1}
=\sum_{\substack{d\mid n\\d\in\mathcal S(r)}}\mu(n/d).
\tag{13}
\]
现在 `X>=G0=exp(L^{3/4})`。把 `d` 在 `X^{1/2}` 分开：

- `d<=X^{1/2}` 时，内和长度至少 `X^{1/2}`，故 `log(X/d)>>L^{3/4}`；(12) 给 `L^{-3A_0/4}`，而 semigroup harmonic factor只损失 `O(L)`。
- `d>X^{1/2}` 时，BUFFER §10 的同一估计给相对尾项
  \[
  \ll X^{-1/4}\exp(O_C(\sqrt L))
  \le \exp(-cL^{3/4}),
  \]
  比任意固定 `L^{-A}` 更小。

所以对任意
\[
A_p<\frac34A_0-1
\tag{14}
\]
都有统一的 projected prefix bound；由两个 prefix 相减，对任意 `I\subset(G,2G]`, `G>=G0` 足够得到
\[
\sum_{\substack{g\in I\\(g,r)=1}}\mu(g)
\ll G L^{-A_p}.
\tag{15}
\]
这里不声称对任意很短 `I` 有额外的 `|I|/G` 比例收益；后文也不需要这种更强结论。

在 (6) 中令
\[
f(g)=\log(bg/U)W_{q,a,b}(g).
\]
最低 cell 上 `|log(bg/U)|<=log2`，且由 (4)
\[
\|f\|_\infty+\operatorname{Var}_G(f)\ll L^B.
\]
分部求和，再除以 `D~L`，得到每条长射线块
\[
|S_{q,a,b;G}|
\ll G L^{B-A_p-1}.
\tag{16}
\]
用 (8) 平方后求全部 `(a,b)`：
\[
\sum_{a,b}|S_{q,a,b;G}|^2
\ll HU L^{2B-2A_p-2}.
\tag{17}
\]
长块总数 `O(log H)=O(L)`，故
\[
\boxed{
E_{\rm long}
\ll HU L^{2B-2A_p-1}.
}
\tag{18}
\]

因此总 signed ray energy 满足显式公式
\[
\boxed{
\|\Gamma_c\|_2^2
\ll HU\left(L^{\rho-2}+L^{2B-2A_p-1}\right).
}
\tag{19}
\]
写
\[
\delta_E=\min\{2-\rho,\ 2A_p+1-2B\},
\]
则
\[
\|\Gamma_c\|_2^2\ll HU L^{-\delta_E}.
\tag{20}
\]

对 `rho=3/4`，只要
\[
A_p\ge B+1/8,
\tag{21}
\]
短端主导并给出 (11)。由 (14)，一个足够的 ordinary Davenport 指数是
\[
\boxed{
A_0>\frac43B+\frac32.
}
\tag{22}
\]
Davenport 允许任意固定 `A_0`，所以对于每个固定 `B`，长端本身不是障碍。

## 5. 乘长素数 Fourier norm，并恢复 `1/H`

最低 cell 有 `UV\asymp P=HQ`，且这里长变量为素数侧。由 (5)
\[
\|\widehat B_q\|_2\ll(qVL)^{1/2}.
\]
完整 Kloosterman matrix 的 norm 为 `q`，completion 前因子为 `1/(Hq)`，所以 `q` 正好消掉，只剩精确的 `1/H`：
\[
|T_q|
\ll \frac1H\|\Gamma_c\|_2\|\widehat B_q\|_2.
\tag{23}
\]
代入 (20) 与 `UV~HQ`, `q~Q`：
\[
|T_q|
\ll q\,L^{-(\delta_E-1)/2}.
\tag{24}
\]
对 `O(Q)` 个 `q~Q` 正求和，`Q^2=N`，得到
\[
\boxed{
\sum_{q\asymp Q}|T_q|
\ll N L^{-\sigma},
\qquad
\sigma=\min\{(1-\rho)/2,\ A_p-B\}.
}
\tag{25}
\]

取 `rho=3/4`：
\[
\boxed{
\sigma=\min\{1/8,\ A_p-B\}.
}
\tag{26}
\]
若取 (21)，即得到本题所需的一个明确有效净指数
\[
\boxed{
\sum_{q\asymp Q}|T_q|\ll N(\log N)^{-1/8}.
}
\tag{27}
\]
这里长素数的 `sqrt(log N)` 代价已经完整计入；`1/H` 也已经在 (23) 恢复，不能再重复获得一次 gain。

## 6. 为什么这些假设确实需要写出来

若允许真实物理权重在 `g` 上带任意离散 selector，(15) 对裸 Möbius 和的 cancellation 不能传给加权射线。例如 selector 取 `1_{mu(g)=1}`（或任何能与 Möbius 符号强相关的离散选择）时，signed cancellation 可被直接破坏。即使 selector 不如此极端，只知道 `|W|<=1` 而没有 BV/结构控制，也不能由 Davenport 推出 (16)。因此本题不能把 `W(B)` 默认为已有物理事实。

反过来，一旦真实权重确实只有 `(g,bq)=1` 这一离散因子，且其余部分满足统一 bounded variation，长短拼接闭合：短端靠计数，长端靠 projected Davenport，二者在 `G0=exp(L^{3/4})` 无缝重叠。

## 7. 未重证输入、实际作用与最小后继

本题使用但未重证的输入只有：

- TAPER §7 的最低 cell 精确公式 (1)；
- 父级 good-gcd ratio lifting 与完整 Kloosterman operator norm；
- BUFFER §10 中 projector 的代数与 Euler-product 尾估计（上面已重述关键步骤）；
- ordinary Davenport uniform Möbius exponential-sum theorem；
- 长素数平方和的标准 Chebyshev/PNT 级上界。

**实际作用。** 这给出了一个清晰的条件性组件：最低 short-`c` cell 并不需要新的 reciprocal-covariance 定理；若物理权重沿约分射线足够正则，则现有 Möbius cancellation 与短射线计数本身就产生 `log^{-1/8}` 的完整组件 saving。

**唯一物理接口。** 审计真实 pre-Cauchy/分离后的该 cell，证明（或否证）它可统一写成 (3)–(4)，尤其确认所有 `(q,h)` 联合 selector 在换元 `h=ag,u=bg` 后没有产生额外的离散 `g`-依赖，并量化任何 restoration 的总 logarithmic 代价。除此之外，本 A006 的条件性拼接账目已经闭合。
