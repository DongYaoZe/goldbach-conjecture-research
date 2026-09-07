# A033 — 当前 U1 的完整对数恢复与可用阈值

交付状态：FINAL

数学状态：**CONDITIONAL / RESTORATION LEDGER CLOSED；当前 reciprocal covariance 与真实最低-cell ray-weight 接口仍 OPEN。**

令
\[
L=\log N,
\qquad P=N^\beta,
\qquad Q=N^{1/2},
\qquad H=P/Q,
\]
其中 \(\beta\) 位于固定紧子区间 \(K\Subset(9/16,7/12)\)。本结果只针对 G981/G1043 所继承的当前 prime-residual terminal U1 packet，即在 exact reciprocity 和 hard-variable Vaughan 之后、尚未做破坏性 positivity 的物理一次计数组件。它不把旧 giant-variable Vaughan / Route216 transition 的恢复账本整体搬入。

## 1. 结论

对当前 hard-variable Vaughan Type-II 的一个 dyadic atom，假设对每个 good physical modulus \(q\asymp Q\) 已经证明一个**带真实算术系数**的局部界
\[
\boxed{
|T_q^{\rm phys}(U,V)|\ll_K qL^{-\sigma}.
}
\tag{1}
\]
这里“真实算术系数”特别包括：

- Route445 的真实 tapered coefficient \(c\)，包括其 \(D^{-1}\)；
- hard-variable Vaughan 后实际出现的 \(\Lambda\)/prime logarithmic weight；
- actual unit projector 与当前物理 \((q,h)\) selector；
- 该局部 atom 内部的 fixed-depth Vaughan coefficient；
- completion 中实际的 \(1/H\) normalization。

因此 (1) 不是把这些权重剥掉后再估计的 unit-coefficient 模型。

在这个接口下，当前 terminal U1 packet 的完整保守恢复可定量成
\[
\boxed{
|\mathcal U_{1,\rm term}(N)|
\ll_K
N L^{2-\sigma}(\log L)^6
+N^{1-c_K}
}
\tag{2}
\]
对某个只依赖紧集 \(K\) 的 \(c_K>0\)。

于是得到明确的可用阈值
\[
\boxed{
\sigma>3
\quad\Longrightarrow\quad
\mathcal U_{1,\rm term}(N)=o_K(N/L).
}
\tag{3}
\]

\(\sigma=3\) **不够**：由当前账本只能到
\[
N L^{-1}(\log L)^6,
\]
甚至没有得到 \(O(N/L)\)，更不能推出小 \(o\)。

这把 A013 的抽象条件“\(\sigma>B+1\)”具体化为当前 hard-variable Vaughan terminal packet 的数值条件 \(\sigma>3\)。关键是同时做了两件 A013 当时没有合法做完的事：

1. 删除不属于当前 architecture 的旧 giant-variable Vaughan `N^{o(1)}` / source ledger；
2. 把当前物理 \(q\)-family 的真实 prime-residual density 作为一个**加权一次计数**来恢复，而不是按全部 \(O(Q)\) 模数粗求和。

当前已知的 A006 最低-cell 条件性结果只有 \(\sigma=1/8\)，而且真实 raywise physical-weight 假设尚未接通，因此它离 (3) 很远；但它的缺口不再应描述成“不知道恢复指数 \(B\) 有多大”。

---

## 2. 当前 packet 与旧 giant-variable Vaughan packet 必须分开

G923/G981 在 exact reciprocity 后的当前 terminal packet 具有结构
\[
\frac1H
\sum_h c_h
\sum_{q\in\mathcal Q_{\rm phys}}b_{q,h}
\sum_{n\asymp P}\Lambda(n)e_q(Nh\bar n),
\tag{4}
\]
其中物理模数来自
\[
q=rp\asymp Q,
\tag{5}
\]
\(r\) 是 unrestricted squarefree \(\Omega(r)=7\) residual，\(p\) 是唯一 giant prime；在目标 strip 内 \(p>r\) 一个固定幂，所以 \((r,p)\mapsto q\) 保持 physical one-count。

G981/G1043 随后不是再对 giant prime 做旧 Vaughan，而是对 hard \(\Lambda(n)\) 在 material cutoff 处做 Vaughan，并只 completion 一个 factor。于是当前 Type-II atom 是
\[
T_q(U,V)
=\frac1{Hq}
\sum_{z,k\bmod q}
\Gamma_q(z)\widehat B_q(k)S(z,k;q),
\qquad UV\asymp P.
\tag{6}
\]

这一 architecture 与 G583 的 Route125/216 transition packet 不同。

G583 的 `L^8` 包含：

- 四个 `a,b,m,f` multiplicative dyad families；
- Fouvry--Shparlinski source logarithm；
- unrestricted residual divisor first moment；
- grouped transition coefficient 的 \(L^2\) norm；
- giant-variable Vaughan 特有的 source/recovery factors。

这些项中的大部分在当前 hard-variable pretrace packet **根本没有对应对象**。尤其不能把 G583 的 `L^8` 当成 (1) 之外还要恢复的统一乘子。

同理，G858 中 `(r,s)->ell` representation multiplicity 只能安全记为 `N^{o(1)}`，是旧 giant-variable Irving interface 中由 synthetic `(r,s)` grouping 产生的账本。当前 (6) 已经先把物理 \((r,p)\) 压成一次计数的 \(q\)，再在 hard variable 上 factorize 为 \(u,v\)；那个具体的 `(r,s)->ell` multiplicity 不是当前 atom 的外部 restoration family。

如果局部定理 (1) 只对“去掉真实 Vaughan coefficient 后的任意 bounded coefficient”成立，再在外部乘一个 divisor-function supremum，那么当然又会出现未量化 subpower；本 A033 的数值阈值明确要求 (1) 对**实际 fixed-depth coefficient**成立。否则不能声称得到纯 logarithmic threshold。

---

## 3. 当前恢复账本

在 G583/G635 的 concrete `C^{12}` / direct-Abel normalization 上，当前 terminal packet 的外部 fixed-log ledger 可写成：

| 恢复项 | fixed-log 指数 | 当前理由 |
|---|---:|---|
| Route125 global `a` dyad | `+1` | G635 concrete equality normalization 的一个全局 arithmetic scale family |
| Route125 global `m` dyad | `+1` | 同上；`b,f` 不再独立 dyadized |
| current hard-Vaughan `U` dyad | `+1` | `V=P/U` 后只剩一个自由 dyadic scale；正求和最多 `O(L)` |
| Route125 scalar lift | `+1` | `log b log f/log(mf) << L` 的 safe upper charge |
| direct Abel / Stieltjes | `0` | 抽出 Route125 scalar 后 concrete total variation 为 `O(1)` |
| material `h` family | `0` | 用实际 Poisson weighted moment，不按 `HL^B` cardinality 求和 |
| outer Route125 gcd | `0` | `g^{-9/5}`, `g^{-15/8}` 等绝对可和 |
| numerator / good-target gcd | `0` | good family进入局部 theorem；bad target-gcd 有固定 power margin |
| hard `Lambda` prime normalization | `0` | (1) 已含实际 hard-`Lambda` coefficient；`sum Lambda ~ P` 是自然尺度 |
| taper `D^{-1}` | `0` outside | (1) 已对真实 `c`；不能再重复领取或重复支付 |
| physical `q` density | `-2+o(1)` | unrestricted \(\Omega(r)=7\) shell给一个 prime-density log，giant prime再给一个 |
| internal residual canonical-cell entropy | `0` | 当前逐-q theorem 不需要 reopen 七个 residual prime scales |

因此固定正恢复为
\[
L^{1+1+1+1}=L^4,
\tag{7}
\]
而 physical modulus family 给出
\[
L^{-2}(\log L)^6.
\tag{8}
\]

净恢复即
\[
L^{2}(\log L)^6,
\tag{9}
\]
从而导出 (2)。

---

## 4. 物理 q 密度的直接计算

这一项是 A013 当时没有量化，而当前最值得保留的负 logarithm。

写
\[
R=H^2=N^{2\beta-1},
\qquad
G=Q/R=N^{3/2-2\beta}.
\tag{10}
\]
在紧 strip 内 \(R,G\) 都是 \(N\) 的固定正幂。

### 4.1 unrestricted seven-prime residual

对
\[
\mathcal R_7(R)
=\{r\asymp R:\mu^2(r)=1,\ \Omega(r)=7\},
\]
标准固定-\(k\) almost-prime upper bound给
\[
\#\mathcal R_7(R)
\ll
\frac{R(\log\log R)^6}{\log R}
\ll_K
R L^{-1}(\log L)^6.
\tag{11}
\]

这里不需要把七个 prime factors 逐一放进 \(O(L^6)\) 个 canonical dyadic cells。那种 cell decomposition 是旧 Irving theorem 需要 internal residual lengths 时的工具；当前逐物理 \(q\) bound (1) 并不看这七个内部尺度。

### 4.2 giant prime

giant-prime shell 满足普通 Chebyshev upper bound
\[
\#\{p\asymp G:p\text{ prime}\}
\ll_K \frac G L.
\tag{12}
\]

### 4.3 one-count

G923/G981 已保留 \((r,p)\mapsto q=rp\) 的 physical one-count，且在此 strip 有 \(p>r\) 固定幂，因此不会因重新分解同一个 \(q\) 而复制计数。

于是
\[
\#\mathcal Q_{\rm phys}
\ll_K
RG L^{-2}(\log L)^6
=Q L^{-2}(\log L)^6.
\tag{13}
\]
又因为 \(q\asymp Q\)，
\[
\boxed{
\sum_{q\in\mathcal Q_{\rm phys}}q
\ll_K
Q^2L^{-2}(\log L)^6
=N L^{-2}(\log L)^6.
}
\tag{14}
\]

这个 \(L^{-2}\) 是 current terminal component 的真实 support density，不是从旧 G583 transition ledger 借来的 negative credit。

必须同时保留一个 guardrail：若未来把 (4) 扩大到不再具有 unrestricted \(\Omega(r)=7\) residual × giant-prime support的更宽 U1 family，则 (14) 必须重新证明；不能把这里的 `-2` 自动搬给别的组件。

---

## 5. h 权重没有隐藏的 `+1`

当前 packet 继承 concrete Poisson coefficient的 rapid decay。G857/G858 的恢复给
\[
\frac1H
\sum_h
|c_h|(1+|h|/H)^{4+1/2}
\ll1.
\tag{15}
\]

因此虽然证明 ratio lifting 时常写
\[
|h|\le H L^B,
\]
这个 truncation 只是把 rapidly decaying tail 切掉；最终恢复不能再按 `HL^B` 个频率正数一遍。

所以
\[
\boxed{B_h=0.}
\tag{16}
\]

这同时排除了 A013 早期担心的一个可能“大恢复项”。

---

## 6. Stieltjes / smooth restoration 是 `L^0`

G857 的 conservative Hardy--Krause 写法允许
\[
V_{HK}(F_h)\ll L^{C_*}(1+|h|/H)^4,
\]
但 G583/G635 已提供一个 concrete direct-Abel implementation：抽出唯一 Route125 scalar 后，coupled share/localizer 的 total Stieltjes mass 为绝对 `O(1)`。

G923 的 exact additive reciprocity又把原来的 Archimedean partner精确消掉，所以当前 packet甚至比旧 giant-variable packet少一个需要反复分部积分的 joint phase。

因此在本题选择同一个 concrete implementation 时可以合法固定
\[
\boxed{B_{\rm St}=0.}
\tag{17}
\]
而不再保留 A013 的“未知 fixed \(L^{O(1)}\)”占位符。

---

## 7. gcd 恢复不消耗固定 logarithm

有三类 gcd 必须分开。

1. **Route125 outer gcd.** G301/G583/G635 的几何权重给 \(g^{-9/5}\)、\(g^{-15/8}\) 等，连同 divisor coefficient 后仍绝对可和，所以固定-log成本为 0。
2. **Irving-style numerator gcd / local unit states.** 当前 surviving Type-II theorem若直接对实际 unit-projected coefficient建立 (1)，这些 state 已经是局部 coefficient 的一部分；不需要再按 divisor family粗求和。
3. **large target gcd \((N,q)>N^{1/8}\).** G981/G1043 已给
   \[
   \ll N^{\beta+3/8+o(1)}
   \le N^{23/24+o(1)},
   \]
   是固定 power small，故无需为 log-critical branch 分配一个 \(L^B\)。

所以 binding ledger 中可取
\[
\boxed{B_{\rm gcd}=0.}
\tag{18}
\]

A013 所见的 source-`epsilon` 问题属于旧 Irving theorem interface；在当前 local covariance hypothesis (1) 中不能把一个未量化 source epsilon留到 restoration 最后才处理，否则纯 log threshold又会失去意义。

---

## 8. prime log 的正确归一化

这里有三个不同的“log”，必须防止双计数。

### 8.1 hard variable 的 \(\Lambda(n)\)

当前 hard-variable Vaughan decomposition 从实际 \(\Lambda(n)\) 出发。若 (1) 是对实际 Type-II vector证明的，则 prime square norm / Fourier norm中出现的 hard-prime logarithm已经被局部 bound 吃掉。

因此恢复阶段
\[
\boxed{B_{\Lambda,hard}=0.}
\tag{19}
\]

这与 G635 的 equality normalization 一致：相对 natural \(P\) mass，\(\sum_{p\asymp P}\log p\ll P\)，hard prime本身不是额外 `+1` restoration。

### 8.2 physical giant prime

物理 giant prime \(p\) 是另一个变量。它在当前 \(q=rp\) support 中给真实 cardinality density \(G/L\)，即 (12) 的一个 negative log。

如果为了代数方便把 prime indicator写成 \(\Lambda(p)/\log p\)，那个 `1/log p` 正是把 \(\Lambda\) 恢复成 unit prime indicator；不能再用 \(\Lambda(p)\) 的大小把 (12) 的 density取消掉。

### 8.3 Route125 scalar

\[
\frac{\log b\log f}{\log(mf)}
\]
是完全不同的祖先 coefficient。G635 只证明它可被保守地上界为 `O(L)`，所以当前完整恢复仍记
\[
\boxed{B_{\rm Route125}=1.}
\tag{20}
\]

这个 `+1` 不能与 hard-prime log 或 giant-prime density相互混称。

---

## 9. dyadic 账本：当前只需要三个 positive triangle logs

### 9.1 两个祖先 Route125 arithmetic scales

G635 的 concrete full-central equality implementation只全局 dyadize
\[
a\asymp A,
\qquad
m\asymp M.
\]
因此完整祖先 packet 正恢复最多有
\[
O(L^2)
\tag{21}
\]
个 arithmetic cells。

`b,f` 通过 direct Abel/Stieltjes处理，不应再加两个 dyadic logs。这已经比 G583 的四-dyad transition implementation 少两个 logs。

### 9.2 一个 current hard-Vaughan scale

hard-variable Type-II 中 \(UV\asymp P\)，定 \(U\) 后 \(V\) 已确定到常数倍；所以全 Type-II range 的普通 dyadic localization只有
\[
O(L)
\tag{22}
\]
个自由 scale，而不是两个独立 `U,V` families。

### 9.3 没有 residual `L^6` entropy

G912 的 unrestricted \(\Omega(r)=7\) canonical decomposition有 `O(L^6)` 个 internal prime-scale cells。那是为了把 residual factorization重新暴露给旧 theorem interface。

当前 local bound (1) 是逐 physical \(q\) 且 coefficient-specific；它根本不需要知道 \(r\) 内七个 primes分别落在哪些 dyadic windows。因此最有效的恢复是直接用 (11)--(14) 对整个 residual shell计数，而不是先分 `L^6` cells再逐 cell 三角。

于是当前 terminal packet没有 `+6` 这一项。

---

## 10. 推导总阈值

对一个 outer \((A,M)\) cell 和一个 hard-Vaughan \(U\) cell，由 (1)、(14) 得
\[
\sum_{q\in\mathcal Q_{\rm phys}}
|T_q(U,V)|
\ll_K
N L^{-2-\sigma}(\log L)^6.
\tag{23}
\]

恢复 \(O(L)\) 个 hard-Vaughan cells：
\[
\ll_K
N L^{-1-\sigma}(\log L)^6.
\tag{24}
\]

恢复 Route125 scalar `L`：
\[
\ll_K
N L^{-\sigma}(\log L)^6.
\tag{25}
\]

最后正恢复 \(O(L^2)\) 个 global Route125 \((A,M)\) cells：
\[
\boxed{
\ll_K
N L^{2-\sigma}(\log L)^6.
}
\tag{26}
\]

其余 Type I、proper powers、bad-target-gcd 与已删除 buffer descendants 都有固定 power margin，统一写成 \(N^{1-c_K}\) 后即得 (2)。

要使 (26) 为 \(o(N/L)\)，需要
\[
L^{3-\sigma}(\log L)^6\to0,
\]
即任何固定
\[
\boxed{\sigma>3}
\]
都充分。

边界 \(\sigma=3\) 时 ratio 为 \((\log L)^6\)，所以严格失败。

---

## 11. 与 A006 的关系

A006 在最低 short-`c` cell、并假设真实 ray weight满足 uniform BV/无离散 `g`-selector 的条件下得到
\[
\sum_{q\asymp Q}|T_q|
\ll N L^{-1/8}
\]
的 normalized component saving。

那个 `1/8` 是在 A006 自己的 local normalization 内，已经计入 long-prime Fourier norm 与真实最低-cell \(D^{-1}\) coefficient；它不能再被当作额外 restoration credit。

即使暂时把 A006 的 physical-weight hypothesis视为成立，按本 A033 的保守全恢复，最终也只有
\[
N L^{2-1/8+o(1)},
\]
远达不到 \(o(N/L)\)。

因此目前不能用 A006 关闭 U1。

但这也说明真正值得优化的不是再追一个旧 `L^8` 黑箱，而是恢复层的 **三个 dyadic triangle logs**。

---

## 12. 最大可回收损失：三个 dyadic triangles

当前固定正恢复 `+4` 中，最大的结构性项是
\[
+2\quad\text{来自 Route125 的两层 global arithmetic dyads},
\tag{27}
\]
其次是
\[
+1\quad\text{来自 current hard-Vaughan dyad},
\tag{28}
\]
而 Route125 scalar的 `+1` 是 coefficient sup upper bound。

前三个 logs 本质上都是在不同 cell 上应用局部 estimate 后再做 triangle 的成本，不是 source theorem 本身强迫的 coefficient size。

可以精确量化若干后继情形。

### 情形 A：outer \(L^2\) cells 只获得 square-function restoration

若能证明跨 \((A,M)\) cells 的平方可和，使 \(L^2\) 个 cells 的恢复成本从 \(L^2\) 降到 \(L\)，则总式变成
\[
N L^{1-\sigma}(\log L)^6,
\]
严格条件变成
\[
\boxed{\sigma>2.}
\tag{29}
\]

### 情形 B：两 outer dyads 被完整 coherent 地吸收到 local theorem

若整个 \((A,M)\) central superposition可在 theorem 内一起处理，不再正求和 \(L^2\) cells，则
\[
N L^{-\sigma}(\log L)^6,
\]
严格条件变成
\[
\boxed{\sigma>1.}
\tag{30}
\]

### 情形 C：outer dyads 与 hard-Vaughan dyad 三者都 coherent

若 local covariance theorem同时处理完整 \((A,M,U)\) multiscale packet，只保留 Route125 scalar `+1`，则
\[
N L^{-1-\sigma}(\log L)^6,
\]
所以
\[
\boxed{\text{任意固定 }\sigma>0\text{ 已足够}.}
\tag{31}
\]

这很重要：A006 的 `1/8` 在**纯恢复强度**上并非天生太小。如果其真实物理 ray-weight接口能被证明，并且三层 dyadic triangle能被 coherent 恢复，那么 `1/8>0` 已超过 (31) 的需求。

### 情形 D：连 Route125 scalar也不以 sup `L` 提取

G635 已经明确说 `+1` 只是 safe upper charge，而非 unavoidable lower bound。若未来可以把
\[
\log b\log f/\log(mf)
\]
作为真实 BV weight保留在同一个 covariance theorem中，以 `O(1)` projective mass恢复，那么仅 physical \(q\) density就给
\[
N L^{-2+o(1)},
\]
理论上 neutral local operator \(\sigma=0\) 都会落在 `o(N/L)`。

**当前材料没有证明这一 coherent full-packet theorem。** 本段只是把 triangle / supremum 造成的可回收 budget 量化出来，不能冒充已经获得的 saving。

---

## 13. 当前最小剩余命题

A033 后，恢复侧已经不需要再问“未知 \(B\) 是多少”。有两个清楚的 theorem targets。

### 目标 1：直接强局部 covariance

保持当前正恢复方式，证明实际 physical hard-Vaughan atom逐模满足
\[
|T_q^{\rm phys}|\ll qL^{-3-\delta}
\tag{32}
\]
某个固定 \(\delta>0\)。则由 (2) 立即得到 terminal U1 的 \(o(N/L)\)。

### 目标 2：更现实的 multiscale covariance / square-function

不追 \(\sigma>3\)，而是在同一个 signed physical theorem中至少吸收 Route125 两个 dyadic index 与 hard-Vaughan 一个 dyadic index。若这三个 triangle logs全部消失，则任何 fixed local saving
\[
|T_q|\ll qL^{-\delta},\qquad\delta>0,
\tag{33}
\]
都足够。

这也是当前最小而有杠杆的后继：它直接针对现有恢复账本最大的人工损失，而不是回到旧 giant-variable source ledger。

---

## 14. 使用但未重证的输入与作用范围

本题使用以下已完成项目输入，但未重新证明其全部祖先定理：

- G923：exact reciprocity、\(q=rp\) one-count orientation、terminal prime-residual packet；
- G981/G1043：hard-variable Vaughan at material scale、one-factor completion、Type-I fixed-power deletion、target-gcd deletion、当前 neutral pretrace normal form；
- G912：unrestricted squarefree \(\Omega(r)=7\) residual family及其 one-count / shell结构；
- G583/G635：concrete direct-Abel normalization、weighted material restoration、two global arithmetic dyads、Route125 scalar safe `+1`；
- G301：outer gcd的绝对可和几何权重；
- A013：一般 `qL^{-sigma}` 到 physical total 的恢复逻辑；
- A006：最低 short-`c` cell 的条件性 `sigma=1/8`，仅用于比较，不作为物理 theorem 输入。

本结果没有读取同批 A025--A048 的其他输出。

对原问题的实际作用是：**当前 hard-variable U1 的 logarithmic restoration 已从“不知道的 `N^{o(1)}`”收缩成一个明确、可操作的数值账本。** 在普通逐-cell triangle下局部阈值为 \(\sigma>3\)；若去掉三层 dyadic triangle，则阈值降到任意 \(\sigma>0\)。真正未闭合的是 coefficient-specific reciprocal covariance / real physical ray-weight interface，而不是旧 G583 的 `L^8` 恢复黑箱。

Binary Goldbach remains OPEN.
