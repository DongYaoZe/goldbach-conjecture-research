# U61 — Nguyen 双曲线方差的 U1 接口审计

日期：2026-09-07。状态：literature-dependent interface audit；未获得新的 U1 抵消。

## 1. 源定理的对象

Nguyen, Generalized divisor functions in arithmetic progressions: I，本地源 literature/nguyen_2308.06839/main.tex 第 356--380 行，定理标签 thm:pairOfTau_k，包含 k≥4 的以下陈述：
\[
\sum_{d\le D}\sum_{a\bmod d}^{*}
\left(
\sum_{\substack{m,n\le Y\\m\equiv an\pmod d}}\tau_k(m)\Lambda(n)
-\frac{Y}{\phi(d)}\sum_{\substack{m\le Y\\(m,d)=1}}\tau_k(m)
\right)^2
\ll Y^{4-1/[3(k+4)]},
\]
其中 \(D\le Y^{2-1/[3(k+2)]}\)。这是对指定 divisor/prime 两序列的 ratio-residue discrepancy 方差；不是任意系数的 reciprocal-prime 指数和定理。这里按源文件陈述作接口审计，不声称重证该外部定理。

## 2. 物理长度与方程都须核对

U1 的 hard variable 是 \(n\asymp P=N^\beta\)。在最有利的标准 Poisson 子情形
\[
c_h=\widehat W(hM/q),\qquad H\asymp q/M,
\]
对应的材料长度为
\[
M\asymp Q/H=N^{1-\beta},\qquad MP=N.
\]
这一步只识别标准 Poisson 尺度，不宣称任意 joint atom 都有这种反演。

若把 hard variable 原样送入 Nguyen 定理，其共同上限必须满足 \(Y\gg P\)；dyadic 上端可取 \(Y=2P\)。不能取 \(Y=\sqrt P\)：长度 \(P\) 的硬素数区间不在其支持内。

而且 Poisson 反演 \(e_q(Nh\bar n)\) 自然产生 \(mn\equiv N\pmod q\)，源定理却是 \(m\equiv an\pmod q\)。把 \(n\) 改成模 q 逆元会把 prime interval/weight 变为 q-dependent inverse-image 序列，不能当作同一个 \(\Lambda(n)\) 输入。

## 3. 即使先赊给一个匹配，方差尺度也不足

取合法长度 \(Y\asymp P\)。由于
\[
\log_P Q=\frac1{2\beta}\in(6/7,8/9),
\]
源定理的 modulus 范围不是障碍；其 error scale 才是另一项障碍。

为量化这一点，暂时假设有一个尚不存在的精确转移，把 U1 写成
\[
H^{-1}\sum_{q,h}a_{q,h}\Delta_q(a_h),
\]
其中 \(\Delta_q(a)\) 恰为源定理对象，且不同 h 对 residue 的重数只有 \(N^{o(1)}\)。在这个比实际更有利的模型中，由 \(\sum|a_{q,h}|^2\ll QH N^{o(1)}=P N^{o(1)}\)，一次 Cauchy 仅给
\[
|T|\ll \frac{\sqrt P}{H}
P^{\,2-1/[6(k+4)]+o(1)}
=N^{E_{\rm Ng}(\beta,k)+o(1)},
\]
\[
E_{\rm Ng}(\beta,k)=\frac12+
\beta\left(\frac32-\frac1{6(k+4)}\right).
\]
最有利的允许 k=4 在两端给
\[
E_{\rm Ng}(9/16,4)=341/256,\qquad
E_{\rm Ng}(7/12,4)=785/576,
\]
均大于 1。更大的 k 只会减弱该 saving。此处没有漏 residual 求和：q 已是包含全部 physical r,pi 的 one-count 模数集合。

## 4. 接入结论

本次检查发现三个独立障碍：product congruence 与 ratio congruence 不同；源系数是指定 \(\tau_k,\Lambda\)，当前 atom/Vaughan 系数并非它们；合法 \(Y\asymp P\) 下的源方差经上述有利 Cauchy 模型仍超临界。不能用模数范围接近 \(Y^2\) 这一事实替代这些接口。

U1 的 fixed-target signed covariance 与二元哥德巴赫猜想仍 OPEN。检查器只验证参数代数，不验证假设中的转移或外部定理。
