# U51 — 高 residual slope 的 full-mass 几何子族

日期：2026-09-07。状态：**proved_geometric_scope**；它不是反例，也不否定后续 signed cancellation。

## 1. 合法 residual 的大量构造

令 \(R=H^2\)，取
\[
 x=R^{1/7}.
\]
把区间
\[
 [x,2^{1/7}x]
\]
中的素数分成两个不交的固定比例子区间。由素数定理，每个子区间含 \(\gg x/\log x\) 个素数。令 \(\mathcal R_1,\mathcal R_2\) 分别为两个池中七个不同素数的乘积。则
\[
 R\le r_i\le 2R,\qquad \Omega(r_i)=7,\qquad (r_1,r_2)=1,
\]
并且
\[
 |\mathcal R_i|\gg \frac{R}{(\log R)^7}.
\]
所以有
\[
 |\mathcal R_1\times\mathcal R_2|
 \gg \frac{R^2}{(\log R)^{14}}
\]
个合法 cross-residual pairs。取任意两个 distinct giant primes \(\pi_1,\pi_2\asymp G\)；对足够大的 \(N\)，这样的素数存在。

## 2. determinant 管在此子族中只删去可忽略比例

对每个 pair，\(a=r_1,b=r_2\) 满足 \(a,b\asymp R\gg H\)。取
\[
 H\le h_1,h_2\le 2H.
\]
固定一个整数
\[
 D=b h_1-a h_2.
\]
由于 \(a,b>2H\)，同一个 \(D\) 至多对应一个 material \((h_1,h_2)\)。因此
\[
 \#\{(h_1,h_2): |D|\le H(\log N)^{-C}\}
 \ll H(\log N)^{-C}+1.
\]
相对于总数 \(\asymp H^2\)，这只是 \(o(H^2)\)。所以 U48 的 determinant 管虽可删除，但在 \(m\asymp R\) 层并不消除二维 h 质量。

## 3. actual-phase 管在此子族中为空

令
\[
 E=b\pi_2h_1-a\pi_1h_2.
\]
有
\[
 \gcd(b\pi_2,a\pi_1)=1.
\]
若 \(E=0\)，则 \(b\pi_2\mid h_2\)，但
\[
 b\pi_2\gg RG\gg H,
\]
与 \(H\le h_2\le2H\) 矛盾。因此 \(E\ne0\)。而 \(m\asymp R=H^2\) 时 U43 管宽为
\[
 \frac{H^2}{m(\log N)^C}\asymp(\log N)^{-C}<1,
\]
故该 actual-phase 管没有任何点。显式包络 \(A_N\) 只会使宽度更小。

## 4. 质量结论

固定两枚 giant primes 已有
\[
 \gg \frac{R^2H^2}{(\log R)^{14}}
\]
个 admissible \((r_1,r_2,h_1,h_2)\)，同时位于两个已删除管的补集。若把 giant primes 也按 dyadic 素数数量求和，质量再乘 \(G^2/(\log G)^2\)，即达到
\[
 \gg \frac{R^2G^2H^2}{(\log N)^{O(1)}}
 =\frac{NH^2}{(\log N)^{O(1)}}.
\]
这说明纯几何计数不能把剩余 quadratic mass 从 \(PNH^2\) 降到目标 \(PNH^{-2\theta}\)。它没有说明 signed \(n\)-sum 或 physical \(q\)-signs 不能抵消；它只证明从此处起必须使用真正的 cross-modulus signed theorem。

二元哥德巴赫猜想仍为 OPEN。
