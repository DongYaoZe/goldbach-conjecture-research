# A043 — 两 exposed-prime 层的剩余解析清理

交付状态：FINAL

数学状态：**PROVED（针对任务指定的两 exposed-prime 解析 cleanup，依赖 SourceTransfer/G851–G854 已声明并核验的 Lichtman–Maynard 源定理接口与两层 packet 几何）**。这不是完整受限 Goldbach 定理，更不是二元哥德巴赫证明。

## 1. 结论

在 SourceTransfer 的完整两层 Buchstab 模数族中，冻结 packet 满足

\[
Y_0\le p<Y_1\le L_0\le \ell<L_1,
\qquad P^+(d)<Y_0,
\]

且所有筛素数均排除 `p|N`。因此两层模数可统一写成

\[
m=\ell p d,
\]

其中 `ell`、`p` 是 `m` 的两个最大素因子，严格有 `p<ell`；`d=1` 允许。于是 `(ell,p,d)` 可由 `m` 唯一恢复。这个唯一 exposed-prefix 性质是本题的核心：新增第二 exposed prime **不产生额外模数表示重数**。

在此基础上，旧的一 exposed-prime cleanup 可完整升级到两层：

1. Type-II 分支的 source arrays 仍为 1-bounded；短算术系数所需 rough Siegel–Walfisz 条件不被 exposed primes 污染。
2. 无中等因子 / 两大因子分支仍落在 Lichtman Proposition 3.2 的范围内，并保留固定幂余量。
3. 两个 Heath–Brown 对数权可在分组前用 G852 的 exact layer-cake 去掉，只损失 `(log x)^2`。
4. AP 真素数幂删除中，完整两层模数的 congruence weight 仍只有 `N^{o(1)}`，expected weight 仍只有固定 polylog；`uv=N` 例外由总模数 level `<N^gamma, gamma<1` 单独压掉。
5. 最终筛 survivor 的错误复合数仍只可能来自 `r|N` 或 `q|N`，第二 exposed-prime 层不改变这一终端集合论事实。

故对任意固定 `A>0`，在下述有效参数域内，所有本题列出的解析 cleanup（source discrepancy、双 log 恢复、proper prime powers、unit atoms、最终 false survivors、端点 `N-p=1` / `N-rq=1`）在全部固定维数 dyadic/packet 恢复后合计满足

\[
\boxed{
E_{2\mathrm{exp}}(N)\ll_A \frac{N}{(\log N)^A}.
}
\]

因此特别有

\[
E_{2\mathrm{exp}}(N)
=o\!\left(C(N)\frac{N}{(\log N)^2}\right).
\]

这里 `C(N)` 是 G854/SourceTransfer 的 Goldbach singular factor，且对偶数 `N` 有绝对正下界。

固定 Buchstab 深度本身并不能推出这个误差；真正使用的是 source theorem 的正 exponent slack、rough-SW 输入、unique-prefix 一计数、实际 AP discrepancy 的 divisor support，以及 terminal survivor 的 fixed-target 算术结构。

## 2. 有效参数域和两种 source assignment

沿用 SourceTransfer：固定 sufficiently large even `N`，局部物理尺度

\[
N/(\log N)^K\ll x\ll N,
\]

故 `x=N^{1+o(1)}`。取

\[
\varepsilon=10^{-10},\qquad \lambda=20\varepsilon.
\]

完整第二 exposed-prime strip 使用

\[
1/9+10^{-6}\le s\le 7/50,
\qquad 1/20\le v<s,
\]

其中 `ell~x^s`，`p~x^v`。packet 相对宽度可取 `(log x)^(-B)`，`B` 在最终所需 `A` 后选择。

SourceTransfer 有两种合法分配。

### 2.1 旧 level

slot 2 只装 `ell`，故 `t=s`。令总 source level

\[
T=x^{\Theta},\qquad \Theta=\vartheta(t)-20\varepsilon.
\]

`p` 放入 slot 1 或 slot 3 中容量较大的一个。若放 slot 1，source arrays 可写成

\[
\gamma_1(n)=\sum_{pd_1=n} b(p)\alpha(d_1),
\quad
\gamma_2(n)=a(n)1_{n\text{ prime in the }\ell\text{-packet}},
\quad
\gamma_3(n)=\beta(n),
\]

对称情形同理。因为 `P^+(d_1)<Y_0<=p`，`p` 是 `pd_1` 的唯一最大素因子，所以 `gamma_1` 1-bounded。

### 2.2 improved level

slot 2 装 `ell*p`，故

\[
t=s+v,
\qquad
\gamma_2(n)=\sum_{\ell p=n}a(\ell)b(p).
\]

由 `p<ell` 和两个冻结 prime packets 的顺序，`ell,p` 唯一恢复，所以 `gamma_2` 1-bounded。残余 level 为

\[
D=T/(L_1Y_1).
\]

在任一 assignment 中，unit factor `d_i=1` 单独作为有限原子处理，正如 G851；不把 `1` 强塞进不存在的 dyadic `q~1` block。

## 3. Type-II source inequalities仍有严格余量

SourceTransfer 已把新增两层后的 source 参数写成

\[
A=\nu-2\varepsilon,
\qquad
C=\vartheta(t)-t-\nu-18\varepsilon,
\qquad \kappa=7/32.
\]

这里 `t` 是 slot-2 prime product exponent，即旧 assignment 的 `s` 或 improved assignment 的 `s+v`。

Lichtman Proposition 5.2 的四个 literal inequalities 在该两层 source family 上分别保留余量

\[
\boxed{
\varepsilon,\quad 28\varepsilon,\quad22\varepsilon,\quad(247/8)\varepsilon.
}
\]

SourceTransfer 还核过完整 second-prime strip 的 unused-capacity 下界：在

\[
1/9+10^{-6}\le s\le7/50,
\qquad 1/20\le v<s,
\]

把 `p` 放进较大的外 slot 后，

\[
\max(A,C)-v
\ge (\vartheta(s)-\lambda-3s)/2
\ge 74999999/10^9>0.
\]

因此第二 exposed prime 并未制造一个隐藏 source-capacity endpoint。

还有一个直接的 top-boundary 检查。improved assignment 中

\[
t=s+v<2s\le7/25.
\]

而

\[
\vartheta(t)-t
=\min\{(1-t)/2,\ (32-73t)/39,\ 57/64-5t/2\}
\]

的三个候选分支都随 `t` 严格下降，故全域最坏值趋近 `t=7/25`，此时第三分支给

\[
57/64-5(7/25)/2=61/320.
\]

所以 residual sieve exponent 有统一余量

\[
\boxed{\Theta-t>61/320-20\varepsilon>0.}
\]

同时 `vartheta(t)<=153/256`，故完整两层总 modulus level 始终 `<x^(153/256)`。这把最上 `s,v` 边界的“残余 level 是否退化”也明确排除。

## 4. rough Siegel–Walfisz 输入没有改变

Type-II theorem 的 SW 条件是对 **算术短变量** 的 rough coefficient，而不是对 exposed-prime modulus array。

两层扩展中：

- `ell,p` 只进入 `gamma_i` 的 modulus-factor arrays；
- 从 Heath–Brown decomposition 隔离出的短算术 factor 仍是原先的 `1` / `mu` 型 rough sequence，保留 `P^-(u)>=z_0`；
- grouped coefficient 的 divisor-tail truncation 仍按 G851 的顺序做：先用 divisor-function-in-AP bound 删除大 coefficient tail，再归一化为 1-bounded；若 cutoff 作用在 rough SW 短 sequence 上，再调用 Lichtman Lemma 4.3 保持 SW；
- 两个 logarithms 在分组前剥离为 interval tails，所以不会把 `log u` 乘进一个尚未证明 SW 的 sequence。

故新增 exposed primes 不要求新的 Siegel–Walfisz 定理。

## 5. 无中等因子 / 两大因子分支

若 double Heath–Brown boxes 中无合法 medium factor，SourceTransfer/G851 的 complementary geometry 给出恰好两个 large variables，至多十个 small material factors，总小乘积

\[
M\le x^{40\varepsilon}.
\]

两层 source modulus 的总 level 满足

\[
Q\le x^{153/256-20\varepsilon}.
\]

Lichtman Proposition 3.2 允许

\[
Q\le (x/M)^{2/3-3\varepsilon}.
\]

两边 exponent 的余量为

\[
\boxed{
53/768-(29/3)\varepsilon+120\varepsilon^2>0.
}
\]

在本任务固定 `epsilon=10^-10` 时显然是固定正幂余量。

SourceTransfer 已核过：通过 unique exposed-prefix recovery，完整两层 aggregate modulus coefficient 仍可作为 1-bounded family 送入这个 absolute modulus theorem；不需要额外假设 well-factorability。

因此无-medium branch 不是靠“固定深度”自动小，而是靠 Proposition 3.2 的 genuine power room 小。

## 6. 两个对数权的转换

双 Heath–Brown expansion 每个物理 prime 可贡献一个 log，因此保留真实的

\[
(\log u)(\log v).
\]

G852 的 exact identity 对 `1<=u,v<=2x` 给出

\[
(\log u)(\log v)
=\log^2(2x)
\int_{[0,1]^2}
1_{u>(2x)^a}1_{v>(2x)^b}\,da\,db.
\]

在 **分组和 source normalization 前** 使用它，每个 fiber 只把两个原 factor intervals 截成 tail subintervals；符号、roughness、SW coefficient 和两层 modulus arrays 都不变。

故两 log 模块新代价恰为

\[
(\log x)^2.
\]

加上固定维数 packet、dyadic、separation、partial-summation 边界恢复，只是 `(log x)^{O(1)}`。两类 source theorem 都允许 arbitrary `A`，所以预先多索取固定若干 log powers 即可。

## 7. 完整两层 modulus 的 weighted divisor mass

令完整两层 aggregate coefficient 为

\[
c_m=\sum_{\ell p d=m}a(\ell)b(p)\lambda_d,
\]

其中 `|a|,|b|<=1`，残余 modified-sieve weight 可保守取

\[
|\lambda_d|\le \tau(d)^B
\]

对某固定 `B`。

由于 `ell,p` 是 `m` 的两个最大素因子，和式至多一项，所以

\[
|c_m|\le \tau(d)^B\le\tau(m)^B.
\tag{7.1}
\]

这给出本题所需的两个统一 bound。

### 7.1 congruence part, `uv!=N`

写 `h=uv-N!=0`。则

\[
\sum_m |c_m|1_{m\mid h}
\le
\sum_{m\mid h}\tau(m)^B
\le \tau(|h|)^{B+1}
=N^{o(1)}.
\tag{7.2}
\]

因此第二 exposed prime 没有带出 `#\{ell,p\}` 的额外大因子。

### 7.2 expected part

由于支持 squarefree 且 `(m,N)=1`，粗略扩大到所有 `m` 后

\[
\sum_{m\le X}\frac{|c_m|}{\varphi(m)}
\le
\sum_{m\le X}\frac{\tau(m)^B}{\varphi(m)}
\ll_B (\log X)^{O_B(1)}.
\tag{7.3}
\]

可用 G854 的 elementary divisor expansion 证明，不需 PNT/Mertens。

### 7.3 exceptional equality `uv=N`

此时 divisor support 失效，因为所有 modulus 都除 `0`。但完整两层总 level 仍满足

\[
m\le x^{\Theta},\qquad
\Theta\le153/256-20\varepsilon<1.
\]

故

\[
\sum_m|c_m|
\ll x^{153/256-20\varepsilon}(\log x)^{O_B(1)}.
\tag{7.4}
\]

乘上 `uv=N` 的至多 `tau(N)=N^{o(1)}` 个 factor pairs，仍为 `N^{153/256+o(1)}`，比 `N/log^A N` 有固定幂节省。

这完整修复了“两层 exposed primes 会不会把 AP prime-power cleanup 的外模数和放大”的问题：不会。

## 8. AP proper prime powers

经过二维 Abel / layer-cake 转换后，真实 primes 与 `Lambda/log` 的差只支撑在至少一个 proper prime power 上。对一个物理 dyadic box

\[
u\asymp R,\qquad v\asymp Q,
\qquad R,Q\ge N^{c_0}
\]

其中 Bado transferred range 可取固定 `c_0>0`（实际小物理 prime exponent 在 `21/50+o(1)` 以上）。proper prime-power pairs 数量

\[
\ll R^{1/2}Q+RQ^{1/2}
\ll RQ\,N^{-c_0/2}.
\]

对 `uv!=N` 乘 (7.2)–(7.3)，任选小 `eta<c_0/4`，得到每个 fixed/polylog family 合计

\[
\ll N^{1-c_0/4}(\log N)^{O(1)}
=o_A(N\log^{-A}N).
\]

`uv=N` 用 (7.4) 单独处理，也有固定幂节省。

因此 G854 的 prime-power deweighting lemma 对 `d`、`ell d` 两族可无损扩展到完整 `ell p d` 两层族。

注意：Buchstab exposed variables `ell,p` 本身已经是真 primes，不是这里要删除的 von-Mangoldt prime powers。

## 9. terminal survivor 与端点

两层 source modulus 消失以后，最终物理对象仍是 genuine primes `r<=q` 与

\[
m_0=N-rq>0.
\]

terminal sieve 用

\[
P_N(N^{1/2})=
\prod_{p<N^{1/2},\ p\nmid N}p.
\]

若 `m_0>1` 为 composite 且 surviving，取其最小 prime divisor `t`。则 `t<sqrt N`；若 `t` 不除 `N`，它会被 terminal product 筛掉，矛盾。因此 `t|N`。又 `t|N-rq`，故 `t|rq`；由于 `r,q` 是 primes，

\[
\boxed{t=r\text{ or }t=q.}
\]

所以全部 false composite survivors 仍包含于

\[
\{r|N\}\cup\{q|N\}.
\]

在 transferred range，G854 的 elementary count 给

\[
\#\{r|N\text{ or }q|N\}
\ll
(\log N)N^{29/50+o(1)}+(\log N)N^{1/2}
=o_A(N\log^{-A}N).
\]

第二 exposed-prime 层只属于中间 source modulus，不改变这个终端 fixed-target 论证。

此外：

- `N-p=1` 在 imported almost-prime count 中至多一项；
- `N-rq=1` 在 canonical `r<=q` 下至多一项；
- `p=ell` 不会在两层 exposed family 发生，因为 packet 边界给 `p<Y1<=L0<=ell`；
- 即使 `Y1=L0`，仍有严格 `p<ell`；
- `d=1` 只是合法 unit atom，不破坏 unique-prefix。

## 10. 符号与一次计数防火墙

本题所有误差估计按以下顺序插入，不恢复已经丢掉的符号：

1. 先在物理 Buchstab/linear-sieve 恒等式中保留原有正负号；lower/upper sieve inequality 先施加，再把两层 exposed-prime remainder 聚合成 source modulus sum。
2. `gamma_i` 的 unique-prefix fusion 只是 coefficient representation；它不会把一个物理 `(r,q)` 或一个 Buchstab `(ell,p)` 对计数两次。
3. 双 log layer-cake 是逐 tuple 的正积分恒等式；Minkowski/triangle 只在进入 source discrepancy norm 时使用。被 absolute norm 擦掉的 Möbius/sieve sign 不再拿回来制造主项增益。
4. proper-prime-power 删除是在 actual AP discrepancy 已取绝对误差后支付的正误差，不影响主 sieve sign。
5. no-medium Proposition 3.2 本身是 absolute modulus estimate；其 1-bounded aggregate coefficient 不再承担任何 favorable sign。
6. terminal false survivors 从最终正 sifted count 中只删除一次；`r|N` / `q|N` exceptional set 不在前面 Buchstab 层重复扣除。

因此两层扩展没有 sign resurrection，也没有 exposed-prefix fusion 导致的 physical double count。

## 11. 统一 cleanup 命题

**A043 两 exposed-prime cleanup proposition.**

固定 sufficiently large even `N`。在 SourceTransfer 的 packet geometry

\[
1/9+10^{-6}\le s\le7/50,
\qquad 1/20\le v<s,
\]

以及其 old/improved source assignments 中，保留：

1. `p<ell` 且 residual sieve factors `<p` 的严格 prefix ordering；
2. `(ell p d,N)=1` 的 physical support；
3. SourceTransfer 已核的 Type-II capacities 和四个 positive reserves；
4. no-medium branch 的 Proposition 3.2 reserve；
5. rough-SW short arithmetic coefficient和 G851 divisor-tail normalization；
6. arbitrary-`A` source saving。

则完整两层 modulus family `m=ell p d` 的所有本题 analytic cleanup，在 fixed-dimensional dyadic/packet/restoration 求和后满足

\[
\boxed{
E_{2\mathrm{exp}}(N)\ll_A N(\log N)^{-A}
\quad\text{for every fixed }A>0.
}
\]

因此它们在最终 `C(N)N/log^2N` 主尺度上全部为 `o(1)` 相对误差。

证明是 Sections 2–9：Type-II 和 no-medium source errors 使用已有 positive source slack；双 log 只增加固定 log powers；AP proper-prime-power cleanup 用 two-prefix injectivity 后的 divisor-supported modulus bound；terminal survivor 用 G854 的 fixed-target least-prime argument。

## 12. 依赖、未做事项与作用

正面依赖：

- `PARENT_2026-09-05_SOURCEGATE/SOURCE_TRANSFER.md`：完整两层 fixed arrays、full second-prime coverage、source exponent reserves、no-medium reserve、freezing与局部 main-term recurrence。
- `G851`：Lichtman Proposition 5.2 / Proposition 3.2 的 source interface、rough-SW maintenance、divisor-tail normalization、unit atoms。
- `G852`：两个 Heath–Brown logarithms 的 exact layer-cake removal。
- `G853`：small-`nu` Type-II 修复背景；A043 实际使用 SourceTransfer 已重新写入两层 geometry 的 source reserves。
- `G854`：实际 AP discrepancy 的 prime-power cleanup 与 terminal survivor lemma；A043 在 Sections 7–8 给出从 `ell d` 到 `ell p d` 的新增证明。

A019–A024 本结果未作为正面依赖，因此没有跨用其局部适用域。

本题不重做 SourceTransfer 的 main-term 数值积分，也不把其候选 `a=1.750984` 系数余量提升为完整受限定理。A043 只说明：**在完整两 exposed-prime source family 已按 SourceTransfer 合法建立的前提下，剩余解析清理不会再吃掉一个幂级或固定对数级主项，也没有新增 prime-power / survivor 障碍。**

全局二元 Goldbach 仍为 OPEN。
