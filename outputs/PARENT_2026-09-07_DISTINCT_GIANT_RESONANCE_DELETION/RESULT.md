# U62 — distinct-giant 临界核的 exact resonance deletion

日期：2026-09-07。状态：**proved lemma from the declared physical scale inputs**。

在剩余的 distinct-giant block 中写
\[
q_i=r_i\pi_i,quad r_i\asymp R=H^2,quad \pi_i\asymp G=Q/R,quad \pi_1\ne\pi_2.
\]
物理 one-count 给出 \(\pi_i>r_i\)，并且目标带内
\[
G/R=N^{5/2-4\beta+o(1)}>N^{1/6+o(1)},qquad
G^2/P=N^{3-5\beta+o(1)}\to\infty.
\]
所以 giant primes 不整除任一 residual，且 \(\pi_i>H\)。令
\[
g=(r_1,r_2),qquad r_1=ga,quad r_2=gb,quad (a,b)=1.
\]
则 \((q_1,q_2)=g\)、
\([q_1,q_2]=gab\pi_1\pi_2\)，而 A016 kernel 的 numerator 为
\[
A_N=N\left(\frac{[q_1,q_2]}{q_1}h_1-
             \frac{[q_1,q_2]}{q_2}h_2\right)
   =N E,qquad E=b\pi_2h_1-a\pi_1h_2.
\]

若 \([q_1,q_2]\mid A_N\)，由于 \(\pi_1\pi_2\nmid N\)，必有
\[
\pi_1\pi_2\mid E.
\tag{U62.1}
\]
在 active block 中 \(|h_i|\ll HN^{o(1)}\)、\(a,b\ll R/g\)，故
\[
|E|\ll (R/g)GHN^{o(1)}=(P/g)N^{o(1)}<\pi_1\pi_2
\]
for sufficiently large (N), because \(G^2/P=N^{3-5\beta+o(1)}\to\infty\)。于是 (U62.1) 强制 \(E=0\)。

但 \(E=0\) 给出 \(b\pi_2h_1=a\pi_1h_2\)。由 \((a,b)=1\) 与 giant primes 不整除 residual，可得 \(\pi_1\mid h_1\)、\(\pi_2\mid h_2\)。又 \(|h_i|<G\)、\(\pi_i\asymp G\)，active 非零层不可能满足此式。

因此
\[
\boxed{[q_1,q_2]\nmid A_N(q_1,h_1;q_2,h_2)}
\]
对所有 distinct-giant、active \(h_i\ne0\) pairs 成立。A016 的 resonance layer 在真正的 critical distinct-giant kernel 中为空集；shared-giant blocks 不属于本结论，仍按中心化账本处理。

这一步只删除了 reciprocal phase 恒等于 1 的 off-diagonal principal kernel。剩余全是 nonresonant kernel，仍需证明带 \(\Lambda(n)\) 与 physical signs 的 aggregate saving。二元哥德巴赫猜想仍为 **OPEN**。
