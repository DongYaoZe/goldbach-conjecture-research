# A044 TRACE

- 2026-09-06 10:08 +08:00 开始。读取 A044、A_CHAT_RULES、Route444/445、A018、A016；随后核对 A005/A006 的父验收边界，避免误用错误 ray。未读同批 A025–A048 其他输出。
- 真实 taper 写成 \(c=\gamma*1\)，\(\gamma(d)=\mu(d)(1-w(d))\)。因此 surviving arithmetic convolution 可在二次矩前精确重排为 \((\gamma*\Lambda_{>R})*1\)：令 \(\ell=dp\)、\(k=m/d\)，outer q/h 与 reciprocal phase 保留。
- 关键几何：\(L_0=Z_1R=N^{1/4-\eta}\)，且 \(R\ge Z_1\) 对 \(\eta\le1/60\)。若 \(p>R\)、\(dp\le L_0\)，则自动 \(Z_0<d<Z_1\)；\(\ell\) 不可能含第二个 >R prime，也不可能 p|d，所以给定 \(\ell\) 的 (d,p) 唯一。低窗口系数即 \(\mu(d)\log(d/Z_0)\log p/D\)。
- rough/radical 审查：若 m 为 Z1-rough，则 c(m)=-1；其非零大除数全部 d>=Z1，故 dp>Z1R。因而低 Type-I wedge 不碰 rough 主支，只删除 transition/plateau-crossing radical slice。
- 核对 Irving 本地主源 `outputs/G483/sources/irving-src/kloost_paper2.tex`：Type-I lemma 的内层系数条件确为 beta_m=1，证明直接用 incomplete reciprocal Weil bound。当前重排恰令余因子 k 的算术系数为 1；对 fixed (d,p,q,h) 的 k-cutoff/BV 只用 Route444/445 已声明的一变量恢复，不调用 A005 的错误 fixed-h ray。
- 对 dyadic ell~L，LK~P。固定 h 后逐 ell/pair 用 Weil并对 q 求和，得到 \(P+Q^{3/2}L\) 乘 N^{o(1)}。在 \(L\le L_0=N^{1/4-\eta}\) 上为 \(O(N^{1-\eta+o(1)})\)。恢复 H^{-1}h-sum、physical coefficients和全部 fixed-depth atoms仍只付 N^{o(1)}，故新 wedge 全恢复闭合。
- sharp 对照：Route444 的 d>Z、p>R 且 ZR=N^{1/4-eta}，所以 dp>ZR，低 Type-I wedge为空；新窗口确由 taper transition 创造。
- high remainder exact failure：若 L=L0 N^sigma，则同一逐-ell Weil ledger给 \(Q^{3/2}L=N^{1-\eta+\sigma}\)，恰超预算 N^sigma。剩余必须利用 A(ell) 的 Möbius-prime符号或 outer q 符号，不能继续相同 positivity。
- 2026-09-06 10:15 +08:00 收尾。RESULT.md 写为 FINAL；数学状态为低 wedge PROVED / high signed remainder OPEN。
