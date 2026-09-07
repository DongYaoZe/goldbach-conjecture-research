# PARENT_2026-09-07 — residual slope 高度自适应的 actual-phase 管

数学状态：**PROVED（全 residual slope 的自适应对数删除）；OPEN（管外主 covariance）**

## 1. 高度分层与实际 numerator

写
\[
r_1=ga,qquad r_2=gb,qquad (a,b)=1,qquad m=\max(a,b),
\]
并令
\[
E=b\pi_2h_1-api_1h_2.
\]
固定 (C>0)。在高度 (m) 层处理自适应管
\[
|E|\le X_m,qquad X_m:=\frac{H^2}{m(\log N)^C}.
\]

## 2. 固定 (E) 的唯一性

由于 giant prime 大于 residual 因子，且 (pi_1\nepi_2)，有
\[
\gcd(bpi_2,api_1)=1.
\]
并且 (api_1) 超过完整 material (h_1)-区间长度一个固定幂。故固定整数 (E) 后，合同式
\[
 bpi_2h_1\equiv E\pmod {api_1}
\]
至多给出一个 material (h_1)，再由线性方程唯一确定 (h_2)。(E=0) 也无非零 material 解。因此高度 (m) 的该管的 taper 权质量为
\[
\ll X_m.
\tag{1}
\]
当 (X_m<1) 时管为空，因为 (E) 是非零整数。

## 3. 每个高度的 residual 计数

高度 (m) 的 primitive ordered pairs ((a,b)) 数量为 (O(m))，而每个 ((a,b)) 允许的 (g) 数量为 (O(R/m))。所以高度 (m) 的 residual pair 数量为 (O(R))，与 (m) 无关。两个 giant primes 至多贡献 (G^2) 对，(n)-sum 至多贡献 (PN^{o(1)})。故
\[
\begin{aligned}
|\mathcal C_{\rm adaptive}|
&\ll P R G^2\sum_{m\ll R}X_m\,N^{o(1)}\\
&\ll P R G^2\frac{H^2}{(\log N)^C}
\sum_{m\le R}\frac1m\,N^{o(1)}\\
&\ll PN(\log N)^{-C+O(1)}N^{o(1)}.
\end{aligned}
\tag{2}
\]
此处 (RG^2=N/H^2)。

## 4. U1 恢复

代回 exact outer factor：
\[
|T_{\rm adaptive}|
\ll\left(\frac P{H^2}|\mathcal C_{\rm adaptive}|\right)^{1/2}N^{o(1)}
\ll N(\log N)^{-C/2+O(1)}.
\tag{3}
\]
故自适应 actual-phase 管可以按需要删除任意固定对数幂。

## 5. 管外剩余

删除该管后，对每个 residual slope 高度 (m) 只需研究
\[
|b\pi_2h_1-a\pi_1h_2|>\frac{H^2}{m(\log N)^C}.
\]
这不是固定宽度的近相位条件；它把低 (m) 层的宽 actual-phase 管与高 (m) 层的窄管统一起来。剩余区域仍可能有完整 (H^2) 的 (h)-质量，且需要真正的 cross-modulus signed covariance。二元哥德巴赫猜想仍为 OPEN。
