# A025 TRACE

- 开始时间：2026-09-06 10:05 +08:00。
- 已读 A025 任务包、A_CHAT_RULES，以及指定起读材料 A001/A005/A006/G583/G981；继续追到 G857/G858、G815、G923、G864、G273、TAPER 与 G528 的相关公式。
- 关键纠偏：A001/A005 把 Irving proof 内的 numerator-gcd support-removal 状态当成可能的 literal physical h-selector 来警戒是保守的；G815 §2.4 明说这些 gcd 层“inside Irving”。A025 使用 G981 的 pre-Irving hard-Vaughan/ratio packet，因此不能把 Irving 内部的 u_I,v_I 反向附着到真实 b_{q,h} 上。
- 真实 Poisson：G864 从原始 progression 直接给 c_h=\hat W(h/H_q)，G583 给 |c_h|<<(1+|h|/H)^-12；G857 的其余 normalized smooth/projective 因子导数至多多项式 (1+|h|/H)^4。沿 h=ag,u=bg，Poisson 衰减与其导数衰减压住该增长，故固定 dyadic g-block 上真实连续 ray weight 有统一 O(1) sup+TV，即 A006 的 B=0 可实现（固定 normalized physical atom）。
- 离散选择器：最低 cell 精确 c(bg)=mu(b)mu(g) log(bg/Z0)/D，前提 b squarefree 且 (g,b)=1；hard unit projection再给 (g,q)=1，合并为唯一移动算术 selector (g,bq)=1。one-count q=rp（巨素数唯一）固定 q 后是 scalar；residual mu(r) 也是 scalar。target gcd d_q=(N,q) 固定 q 后不随 ray-g 变化；坏 d_q>N^(1/8) 由 G981 固定幂删除，顶端 N^(23/24+o(1))。
- 相位：G923 把原 reciprocal + Archimedean correction 精确合成 e_q(Nh \bar n)。在 hard Vaughan n=uv、固定 v 并取 h=ag,u=bg 时，只要 (g,bq)=1 且固定 (bv,q)=1，e_q(Nag \overline{bgv})=e_q(Na \bar b\bar v)，完全与 g 无关。
- 接入 A006：真实 normalized lowest-cell atom 可取 B=0，A006 的 rho=3/4 拼接遂给 signed ray energy HU L^-5/4，并在其已计入的 Poisson 1/H 与 long-prime Fourier 代价后得到单 normalized cell N L^-1/8；bad target-gcd 另为 fixed-power <=N^(23/24+o(1))。
- 全恢复仍 OPEN：G583 concrete outer dyadic 正恢复可达 L^4，G912 unrestricted Omega(r)=7 canonical scale entropy 为 O(L^6)；机械恢复会淹没 L^-1/8，而且即使所有外层恢复为 O(1)，N L^-1/8 仍未达到 o(N/L)。最小后继是 partition-stable/vector-valued A006，在外层 partition 前完成 ray energy 并同时保留 physical density/source ledger。
- 结束时间：2026-09-06 10:14:02 +08:00。
