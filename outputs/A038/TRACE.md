# A038 TRACE

开始时间：2026-09-06 10:10:27 +08:00
结束时间：2026-09-06 10:13:11 +08:00

- 已读 A038、A_CHAT_RULES、A015、A012、G981、G583，并沿必要引用读取 G857/G858/G923 的相关部分；未读同批 A025–A048 的其他输出。
- A015 clean principal 的缺口闭合：G583 给 `H^{-1} sum_h |c_h|(1+|h|/H)^3 << 1`，G981 fixed atom 的其余 physical coefficient 至多 `N^{o(1)}`，故每 q 的 `B_q << HN^{o(1)}`，总 `sum_q B_q << QH N^{o(1)}`，从而 `T_0,clean << P N^{o(1)}`。
- 对 nonunit numerator 没有套 clean identity，而是从单位群正交性重新得到 `e_q(a xbar)=phi(q)^{-1} sum_chi G_q(a,chi)chi(x)`。
- 利用 G981 当前 physical `q=rp`：r squarefree Omega=7、p>r giant prime，所以 q squarefree 且 omega(q)=8。若 chi 由 primitive chi* mod f 诱导、q=fs，则 CRT 给
  `G_q(a,chi)=tau_f(chi*) chi*(s) overline{chi*}(a) C_s(a)`；squarefree s 上 `C_s(a)=mu(s/(s,a))phi((s,a))`。这给出 `(a,f)>1` 的精确局部零值和 nonunit Ramanujan 增强。
- 用有限诊断 q=15,f=3,a=1..15 核对上述 induced Gauss 公式，全部误差为浮点舍入级；证明本身为 CRT，不依赖计算。
- 对 G981 good target gcd `(N,q)<=N^{1/8}`，由 Poisson 衰减得到 `sum_{h:d0|h}|c_h| << H/d0`；再展开 `phi((Nh,s))`，squarefree/omega<=8 给 `sum_h |A_qh||C_s(Nh)| << H N^{1/8+o(1)}`。
- fixed conductor f 的 primitive characters 总量至多 f，primitive Gauss 为 sqrt(f)，而真实 prime 与 c/b_Z 两块 L1 乘积 `<<P N^{o(1)}`。所以 good-q 上 cond<=F 总量 `<<P N^{1/8}F^{3/2+o(1)}`。取 `F=N^{1/6}` 得 `N^{beta+3/8+o(1)}<=N^{23/24+o(1)}`。
- G981 已有 bad target gcd `(N,q)>N^{1/8}` 整族同阶删除，故 principal + all nonunit/imprimitive cond<=N^{1/6} 扇区整体固定幂删除。
- RESULT 已写 FINAL；完整剩余式只保留 `(N,q)<=N^{1/8}` 且 primitive ancestor conductor `f>N^{1/6}`，其 signed triple correlation 仍 OPEN。
