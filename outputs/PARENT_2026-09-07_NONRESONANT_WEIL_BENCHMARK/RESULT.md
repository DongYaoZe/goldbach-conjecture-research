# U63 — distinct-giant nonresonant CRT factorization and the optimistic Weil benchmark

日期：2026-09-07。状态：**proved structural lemma + conditional benchmark; closure remains open**。

## 结论

在 U62 的 distinct-giant active sector 中，令
\[
q_i=r_i\pi_i,\qquad r_i\asymp R=H^2,
\qquad \pi_i\asymp G=Q/R,
\qquad \pi_1\ne\pi_2,
\]
并令
\[
C=[q_1,q_2]=C_r\pi_1\pi_2,
\qquad C_r=[r_1,r_2].
\]
对 A016 的 reciprocal numerator
\[
A=A_N=N\bigl(b\pi_2h_1-a\pi_1h_2\bigr),
\qquad r_1=ga, r_2=gb, (a,b)=1,
\]
U62 已证明 \(C\nmid A\)，且实际上
\[
( A,\pi_1\pi_2)=1.
\tag{U63.1}
\]

因此在 U4 保留下来的频率层
\[
(t,\pi_1\pi_2)=1
\]
上，完整 Kloosterman 核的 CRT 分解中两个 giant-prime 局部因子都是真正的非主因子，并满足 Weil 界
\[
|K_{\pi_i}(A\bar C/\pi_i,t\bar C/\pi_i)|\le 2\sqrt{\pi_i}.
\]
若写 \(d=(A,C_r)\)，则
\[
|K_C(A,t)|
\le 4\tau(C_r)\sqrt{dC}
= C^{1/2}N^{o(1)}d^{1/2}.
\tag{U63.2}
\]

这一步是严格的局部结构结论，但它本身不能闭合 A016。即使**额外赊给**一个最理想的完整化接口，使每个非共振 incomplete \(\Lambda\)-核都达到
\[
|K_N(q_1,h_1;q_2,h_2)|
\ll C^{1/2}N^{o(1)},
\tag{U63.3}
\]
并且对 residual gcd 因子作平均后只付 \(N^{o(1)}\)，对所有物理 pairs 逐项取绝对值仍给
\[
\mathcal C_N\ll Q^3H^2N^{o(1)},
\qquad
|T|\ll P^{1/2}Q^{3/2}N^{o(1)}.
\tag{U63.4}
\]
代入 \(P=N^\beta,Q=N^{1/2}\) 得
\[
|T|\ll N^{\,3/4+\beta/2+o(1)}.
\tag{U63.5}
\]
在 \(9/16<\beta<7/12\) 上，该指数严格大于 1：
\[
\frac34+\frac\beta2
\in\left(\frac{33}{32},\frac{25}{24}\right).
\tag{U63.6}
\]

所以“U62 删除 resonance + 对每个 remaining kernel 使用局部 Weil + 完整化 + 正值求和”仍然超临界。后继定理必须在局部 Weil 之前保留 \(a_{q,h}\) 的 joint coefficients、\(\mu(r)\) signs、两 giant-prime 的 CRT 相位以及 fixed target \(N\) 的 cross-modulus covariance；不能把 (U63.2) 逐项绝对值化。

二元哥德巴赫猜想仍为 **OPEN**。

## 1. 严格证明 \((A,\pi_1\pi_2)=1\)

由 U62 的尺度，\(\pi_i>H\)，而 active 层满足 \(0<|h_i|\ll HN^{o(1)}\)。同时 \(\pi_1,\pi_2\) 不整除 residual factors、\(a,b\)，且 \(\pi_i\nmid N\) 已由 physical giant-prime exclusion 处理。

若 \(\pi_1\mid A/N\)，则
\[
\pi_1\mid b\pi_2h_1-a\pi_1h_2
\quad\Longrightarrow\quad
\pi_1\mid b\pi_2h_1.
\]
由于 \(\pi_1\nmid b\pi_2\)，得到 \(\pi_1\mid h_1\)，与 \(0<|h_1|<\pi_1\) 矛盾。\(\pi_2\) 同理。因此 (U63.1) 成立。

## 2. CRT 因子化

因为 \(C_r,\pi_1,\pi_2\) 两两互素，令 \(\bar C_r\) 表示 \(C_r\) 在 giant-prime 模数下的逆元，令 \(\overline{\pi_1\pi_2}\) 表示 \(\pi_1\pi_2\) 在 residual 模数下的逆元。标准 CRT 分解给
\[
K_C(A,t)
=K_{C_r}(A\overline{\pi_1\pi_2},
          t\overline{\pi_1\pi_2})
 K_{\pi_1}(A\bar C_r,t\bar C_r)
 K_{\pi_2}(A\bar C_r,t\bar C_r).
\tag{U63.7}
\]
这里
\[
K_m(x,y):=\sum_{u\in(\mathbb Z/m\mathbb Z)^\times}
 e_m(x\bar u+yu)
\]
是标准 Kloosterman 和；符号正负只改变第二变量，不影响绝对值。

对 \((t,\pi_1\pi_2)=1\)，(U63.1) 给出 giant-prime 局部参数均非零。素模 Weil 界于是
\[
|K_{\pi_i}(\cdots)|\le 2\sqrt{\pi_i}.
\]
对 residual 因子使用一般 Weil 界
\[
|K_{C_r}(x,y)|
\le \tau(C_r)\,(x,y,C_r)^{1/2}C_r^{1/2}.
\]
因 \((\pi_1\pi_2,C_r)=1\)，其 gcd 因子至多 \((A,C_r)^{1/2}=d^{1/2}\)。相乘即得 (U63.2)。

### 2.1 Residual gcd averaging costs no fixed power

The factor d^(1/2) can be averaged over physical residual pairs. For squarefree d0 dividing A, assign each prime divisor of d0 to r1 or r2. Then
\[
\#\{(r_1,r_2): d_0 | [r_1,r_2]\}
\le R^2\prod_{p|d_0}(2/p)
=R^2 2^{\omega(d_0)}/d_0.
\]
Consequently
\[
\sum_{r_1,r_2\asymp R} (A,[r_1,r_2])^{1/2}
\le R^2\sum_{d_0|A,\ d_0\ squarefree}
2^{\omega(d_0)}d_0^{-1/2}
\ll R^2 N^{o(1)}.
\tag{U63.2a}
\]
The last estimate is the standard divisor-sum bound for fixed A = O(N^O(1)); the condition Omega(r_i)=7 only reduces the count. Thus the residual gcd factor does not add a fixed power to the pair-count ledger.
## 3. 赊给理想完整化后的物理账本

A016 给出
\[
|T|^2\le \frac{L_P}{H^2}\,\mathcal C_N,
\qquad L_P\ll PN^{o(1)},
\]
其中 \(\mathcal C_N\) 是所有物理 \((q_1,h_1;q_2,h_2)\) pairs 的 joint quadratic form。
物理模数个数满足
\[
\#\mathcal Q_{\rm phys}\ll QN^{o(1)},
\qquad \#\mathcal H\ll H.
\]
若把 U63.3 作为一个额外的、尚未证明的理想完整化输入，并对 \(d^{1/2}\) 做 residual divisor average，只得到
\[
|\mathcal C_N|
\le \sum_{q_1,q_2,h_1,h_2}|K_N|N^{o(1)}
\ll Q^2H^2\cdot Q\,N^{o(1)}
=Q^3H^2N^{o(1)}.
\]
于是
\[
|T|^2\ll P Q^3N^{o(1)},
\]
即 (U63.4)。

这个计算刻意把所有 coefficient signs 都丢掉，因此它只是一个**乐观的局部 Weil benchmark**：它说明局部平方根本身还不够，也没有声称 (U63.3) 对实际 \(\Lambda\)-weighted incomplete kernel 已经成立。

## 4. 后继定理的必要形态

U63 将剩余问题具体化为：在 (U63.7) 的两个非主 giant-prime 因子与 residual factor 尚未分别取绝对值之前，证明一个带
\[
\mu(r_i),\quad a_{q_i,h_i},\quad N,
\]
共同出现的 cross-modulus signed estimate；其目标至少要把 (U63.5) 的指数降低一个固定正量，并最终满足 A016 的
\[
|T|\ll PN H^{-2\theta+o(1)}
\]
型要求。

任何只提供“每个 \(K_C\) 有 Weil 界”或“删除 \(\pi_i\mid t\) 频率层” 的结果，都不能完成这一步。U5 的 sharp restricted norm 也说明，单凭频率支持限制不能产生额外幂次节省。

## 5. 状态表

| 项目 | 状态 |
|---|---|
| \((A,\pi_1\pi_2)=1\) on U62 active sector | **proved** |
| CRT factorization (U63.7) | **proved** |
| local giant-prime Weil bound (U63.2) | **proved** |
| ideal completion input (U63.3) | **not proved; explicitly conditional** |
| conditional exponent ledger (U63.4--U63.6) | **proved arithmetic consequence** |
| signed cross-modulus covariance saving | **OPEN** |
| whole U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

\[
\boxed{\text{U62 resonance deletion + local Weil does not close the nonresonant kernel.}}
\]



