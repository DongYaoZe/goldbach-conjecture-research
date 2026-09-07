# A012 TRACE

- 已读取 tasks/A012.md；严格限定于 Route444 §10、Route445 §8 与 PRIMARY_SOURCE_MAP 指向的 Davenport 输入；未读其他 A 结果。
- Davenport 外部输入核验：Tao 2021 研究说明明确回顾 Davenport 1937：对任意固定 B>0，`sum_{n<=Y} mu(n)e(-alpha n) <<_B Y(log Y)^(-B)`，对实数 alpha 一致；常数可无效。这里只把该经典结论作为外部输入，不重证。
- 单位投影：令 S(q) 为由 q 的素因子生成的 semigroup，则 `(mu * 1_{S(q)})(n)=mu(n)1_{(n,q)=1}` 的局部 Euler 因子在 p|q 时为 1、在 p∤q 时为 `1-p^{-s}`。故恒等式对任意 q（包括非平方自由、含高次幂）精确成立，q 的幂指数只影响不了 S(q)。
- harmonic 尾：`sum_{d in S(q)}1/d=prod_{p|q}(1-1/p)^(-1) <<_C log N`；`d>X^(1/2)` 时 `1/d <= X^(-1/4)d^(-1/2)`，而 `prod_{p|q}(1-p^(-1/2))^(-1) <= exp(O_C(sqrt(log N)))=N^{o(1)}`。当 X>=N^delta 时尾为 `X^{3/4}N^{o(1)}=X log^{-B}N` 的任意固定对数精度以下。
- b_Z：`b_Z(m)=sum_{d|m,d>Z}mu(d)`，单位条件 `(kd,q)=1` 等价于 k,d 均为单位，故截断卷积展开精确。对每 k<=M/Z，两个端点 X=M/k 与 X=Z 都 >=N^zeta；以 delta=zeta 使用投影 Davenport。求和 `sum_k(M/k+Z) <<_C M log N`，把源 Davenport 指数多取至少 A+2 即得目标 A。常数可写 `<<_{A,zeta,C}`（无须额外自由 delta）。
- taper：`alpha(d)/mu(d)=D^{-1}int_{Z0}^{Z1}1_{d<=t}dt/t`，故 `(mu-alpha)(d)=D^{-1}int 1_{d>t}dt/t`，有限约数和允许交换积分，得到 `c(n)=D^{-1}int b_t(n)dt/t`。n=1 时两边均 0；t>=M 时对所有 m<=M 有 b_t(m)=0。
- t-uniformity 不能只靠“隐常数随 zeta 连续”措辞；但可直接用同一证明统一重跑：t>=Z0=N^(1/12+eta)，所有 Davenport 内端点 >=Z0，故统一取 delta=1/12+eta，得到 `<<_{A,eta,C}`，再用归一化测度 `D^{-1}dt/t` 平均，无额外 log 损失。
- 区间/BV：端点相减与 Abel/partial summation 确实给 ambient/right-endpoint scale 的区间界及固定 polylog 总变差版本；它不自动给极短任意区间以“区间长度”为 RHS 的强化。该措辞需保留这一限定。
- 结论：Route444 的 q-uniform additive estimate 与 Route445 的 logarithmic taper averaging 在本题固定正幂范围内可闭合；只需对 interval/BV 版本写清尺度含义。没有得到 reciprocal covariance 的任何新控制。
