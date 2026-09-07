# U25 — 非单位 \(h\) 层的 Type-I 零周期扩展

日期：2026-09-07。状态：**proved for nonzero \(h\) with \(\pi\nmid Nh\); Type-II remains open**。

## 1. 扩展的范围

仍取 \(q=r\pi\)，其中 \((r,\pi)=1\)、\(\pi\) 为 giant prime。对
\[
 A=Nh\ne0,\qquad \pi\nmid A,
\]
定义
\[
 K_{q,A}(x)=e_q(A\bar x)+\frac1{\pi-1}e_r(A\bar\pi\bar x),
 \qquad (x,q)=1.
\]
这里允许 \(g=(A,r)>1\)，所以覆盖了非单位 \(h\) 的 residual-gcd strata。

## 2. 完整周期仍精确为零

Ramanujan 和的乘法分解给出
\[
 \sum_{x\bmod q}^{*}e_q(A\bar x)=c_r(A)c_\pi(A)=-c_r(A),
 \qquad(\pi\nmid A),
\]
而
\[
 \frac1{\pi-1}\sum_{x\bmod q}^{*}e_r(A\bar\pi\bar x)=c_r(A).
\]
故
\[
 \boxed{\sum_{x\bmod q}^{*}K_{q,A}(x)=0}. \tag{U25.1}
\]
这对任意 residual gcd \(g=(A,r)\) 成立；单位条件 \((A,r)=1\) 并非零周期恒等式所必需。

## 3. 不完整区间界

令 \(J\) 为任意整数区间。有限 Fourier 完成后使用一般 Kloosterman 界
\[
 |S_q(A,t)|\ll q^{1/2+o(1)}(A,t,q)^{1/2}
 \le q^{1/2+o(1)}g^{1/2}.
\]
由 (U25.1) 删除完整 \(q\)-周期；补偿项的 \(r\)-周期尾部以及其完整 \(r\)-周期质量 \(c_r(A)\) 均被同一上界吸收，因为
\[
 |c_r(A)|\le (A,r)=g\le(qg)^{1/2}.
\]
于是
\[
 \boxed{\sup_J\left|\sum_{x\in J}^{*}K_{q,A}(x)\right|
 \ll q^{1/2+o(1)}g^{1/2}.} \tag{U25.2}
\]

## 4. 对 \(r\) 的除数平均

对任意 \(A\ne0\)，使用
\[
 (A,r)^{1/2}\le \sum_{d\mid A,\ d\mid r}d^{1/2}
\]
并对 \(r\asymp R\) 求和，得到
\[
 \sum_{r\asymp R}(A,r)^{1/2}
 \ll \sum_{\substack{d\mid A\\d\le2R}}d^{1/2}\left(\frac Rd+1\right)
 \ll R\,N^{o(1)}. \tag{U25.3}
\]
最后一个 \(N^{o(1)}\) 来自 \(\tau(A)=N^{o(1)}\)；对 giant primes 再求和只乘 \(G\)，所以
\[
 \sum_{r\asymp R}\sum_{\pi\asymp G}(Nh,r)^{1/2}
 \ll RG\,N^{o(1)}=Q\,N^{o(1)}. \tag{U25.4}
\]

## 5. Type-I 账本

对 Heath–Brown Type-I 块，\(M\le P^{1/3}\)。将 (U25.2) 代入 Abel 分部，并用 (U25.4) 及
\[
 H^{-1}\sum_{0<|h|\le H}w(|h|/H)\ll1,
\]
得到所有满足 \(h\ne0\)、\(\pi\nmid Nh\) 的层
\[
 |T_I^{\mathrm{nonunit}}|
 \ll M Q^{3/2}N^{o(1)}
 \ll N^{3/4+\beta/3+o(1)}
 \le N^{17/18+o(1)}. \tag{U25.5}
\]

## 6. \(\pi\mid N\) 的边界

由于 \(H<G\)，对 \(0<|h|\le H\) 有 \(\pi\nmid h\)。因此 \(\pi\mid Nh\) 只可能来自 giant prime divisors \(\pi\mid N\)，其数量为 \(N^{o(1)}\)。这些异常模数不满足 (U25.1)，但直接取绝对值给出
\[
 T_{I,\,\pi\mid N}\ll RP\,N^{o(1)}
 =N^{3\beta-1+o(1)}<N^{3/4+o(1)}. \tag{U25.6}
\]
原始 U1 packet 的定义已经是 \(h\ne0\)，所以 \(h=0\) 不属于当前 centered packet；若将其作为独立 zero-frequency 分量引入，应按 U1 的 principal-sector 账本处理。对真实 centered packet，活跃条件本身排除 \(\pi\mid Nh\)，因而 (U25.5) 实际覆盖全部非零 \(h\) 的 residual-gcd strata。

## 7. 结论

U25 将 U23 的 Type-I 删除从单位层扩展到 centered packet 中全部非零 \(h\) 的 residual-gcd strata，并保留 fixed target 与物理 \(q=r\pi\) 结构。仍未解决的是单位及非单位层的 Type-II signed-energy 问题，尤其是
\[
 QP^{11/12}=N^{1/2+11\beta/12+o(1)}.
\]
二元哥德巴赫猜想仍为 **OPEN**。

