# U49 — 显式系数包络下的 determinant / actual-phase 管

日期：2026-09-07。状态：**proved_scope**（把此前隐含的 \(N^{o(1)}\) 包络显式计入）。

设单个 material atom 满足
\[
 |a_{q,h}|\le A_N w(|h|/H),\qquad A_N=N^{o(1)},\quad
 w(t)=(1+t)^{-s},\ s>2.
\]

## 1. determinant 管

U48 的聚合计数给出
\[
 S_D(X)\ll R H(X+\log N)(\log N)^{O(1)}.
\]
因此二次型和恢复因子分别满足
\[
 |\mathcal C_D(X)|
 \ll A_N^2\,\frac{PN}{H}(X+\log N)(\log N)^{O(1)},
\]
以及
\[
 |T_D(X)|
 \ll A_N N H^{-1/2}
       (X+\log N)^{1/2}(\log N)^{O(1)}.
\tag{1}
\]
若目标是任意固定 \(B>0\) 的 \(N(\log N)^{-B}\) 删除，可取
\[
 X_D=
 \frac{H}{A_N^2(\log N)^{2B+C_0}}
\]
其中固定 \(C_0\) 大于 U48 中的对数损失。因为 \(A_N=N^{o(1)}\) 且 \(H=N^{\beta-1/2}\) 是固定正幂，\(X_D\to\infty\)，所以这仍是非空的近线性管。不能把它误写成不含 \(A_N\) 的 \(H(\log N)^{-C}\) 管而同时声称任意对数节省。

## 2. actual-phase 管

令
\[
 E=b\pi_2h_1-a\pi_1h_2,\qquad
 U_m=\frac{H^2}{mL_N}.
\]
由于
\[
 \gcd(b\pi_2,a\pi_1)=1,\qquad a\pi_1\ge G>H,
\]
固定非零 \(E\) 后，material 区间内至多一个 \(h\)-点；同一结论对无限 taper 尾成立，因为解的步长至少 \(a\pi_1\) 或 \(b\pi_2\)，而
\[
 \sum_{t\in\mathbb Z}(1+(|h_0|+t\,G)/H)^{-s}\ll 1.
\]
\(E=0\) 在 active 非零 \(h\) 层不可能。于是高度 \(m\) 的管质量为 \(O(U_m)\)，不产生额外的 \(+1\) 项。取
\[
 L_N=A_N^2(\log N)^{2B+C_1}
\]
并求和 \(m\) 的调和因子，得到
\[
 |\mathcal C_E|
 \ll PN\,A_N^2L_N^{-1}(\log N)^{O(1)},
\]
从而
\[
 |T_E|\ll N(\log N)^{-B}
\]
只要固定 \(C_1\) 支付已有对数损失。

## 3. 可靠剩余核

在显式包络记账下，可以同时删除
\[
 |D|\le X_D,\qquad
 |E|\le \frac{H^2}{mL_N},
\]
并保留
\[
 |D|>X_D,\qquad
 |E|>\frac{H^2}{mL_N}.
\]
因此此前的固定幂删除不受影响；对数级删除的宽度必须带有 \(A_N^{-2}\)。这一步没有控制管外 signed covariance，二元哥德巴赫仍为 OPEN。
