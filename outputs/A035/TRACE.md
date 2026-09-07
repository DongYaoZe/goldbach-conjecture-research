# A035 TRACE

开始时间：2026-09-06 10:06 +08:00
结束时间：2026-09-06 10:12 +08:00

- 已读 A_CHAT_RULES、A016、A010，并核对 G981 的 physical `q=r*pi` one-count 与 joint `(q,h)` 系数纪律。
- 写 `g=(q1,q2), q1=ga, q2=gb, (a,b)=1`，得到 `ell=gab`。若 `d_i=(N,q_i)`，逐素数估值得到精确恒等式 `(N,ell)=[d1,d2]`。
- 全零相位条件等价于 `gab/delta | h1*b-h2*a`；进一步参数化为 `h1*b-h2*a=k gab/delta`，用 Bezout 给出全部整数解，故 bad target-gcd 上允许 `k!=0`，没有被误删。
- 按 A010 chronology 在 Cauchy 前删 `(N,q)>N^(1/8)`，整个该层原 packet 为 `N^(beta+3/8+o(1))<N^(23/24+o(1))`。此后两模数均 good，`delta<=N^(1/4)`。
- good 层比较 `|Delta|` 与 `M=ell/delta`：`|Delta|/M << N^(beta-3/4+o(1))=o(1)`，所以零相位强制 `Delta=0`。完整 survivor 为 `q1=ga,q2=gb,h1=at,h2=bt,(a,b)=1,t!=0`；literal diagonal 仅 `a=b=1`，`a!=b` 是真实异模数共振。
- 计数：令 `m=max(a,b)`，固定 `(a,b)` 有 `O(Q/m)` 个 `g`、`O(H log^B N/m)` 个正负 `t`，而 `max(a,b)=m` 的 ordered coprime pairs 为 `O(m)`。求和得全部 good 共振状态 `O(P N^o(1))`，真实系数绝对权重同阶。
- principal kernel 长度 `O(P N^o(1))`，故完整 good 零相位二次型质量 `O(P^2 N^o(1))`；放回 A016 weighted Cauchy 只贡献 `sqrt(PN) N^o(1)<=N^(19/24+o(1))`。连同 bad-target 预删除，全恢复 `<=N^(23/24+o(1))`。
- 直接接续检查 nonzero phase：约去 target gcd 后 reduced conductor `C_red=M/(M,Delta)`；由 `|Delta|/M << N^(beta-3/4+o(1))` 得 `C_red >= N^(3/4-beta-o(1))`。因此 good-target 上 `C_red=1` 之后存在固定幂 conductor gap；所有更小的非零 dyadic conductor block 权重严格为 0。
- 未解最小命题已缩到 `C_red >= N^(3/4-beta-o(1))` 的真实 weighted nonresonant reciprocal-prime covariance。
