# A022 TRACE

- 已读取 A022 任务包；只用 SOURCE_TRANSFER §1–2、§7 与 BADO_BASELINE 的 G895 §3、§5 作本题输入。
- residue-pair 重计：对 squarefree d 且 (d,N)=1，每个单位 r mod d 唯一决定 q≡Nr^{-1}，故 φ(d) 个有序单位对 / φ(d)^2，总密度 g(d)=1/φ(d)。N 偶且 2|N，所以 p=2 对 A=N-rq 的局部密度为 0，必须从筛积剔除；奇素数积由 Mertens 产生额外 2，不是 orientation 2。
- Euler 乘积：1-1/(p-1)=(1-1/p)(1-1/(p-1)^2)。补回 p|N 的缺失局部因子后，V_N(y)~2e^{-γ}C(N)/log y；乘 F=2e^γΦ 或 f=2e^γφ 得 4C(N)。与 G895 的 once-counted r≤q、平方只算一次一致，无隐藏 2。
- 递推：令 d_s=θ(s)-λ-s 固定，u=d_s/v。由 (uφ(u))'=Φ(u-1)，得 d/dv[φ(d_s/v)/v]=-Φ((d_s-v)/v)/v^2。shift 必须是 u-1，符号为负。相邻的完整第二素数 v 区间因此按端点望远镜重组旧的一层 lower-sieve 主项。
- 重要范围：上述反导只用于旧 level（d_s 不随 v）。新 level θ(s+v)-λ-s-v 含 v 依赖，若直接微分会有额外 θ'(s+v) 链式项；父级只把它作为点态替代后与旧 integrand 作差，未错误套反导。
- 物理变量 t=rq, ρ=log r/log t 的素数对密度为 dt/log t · dρ/[ρ(1-ρ)]。bad 条件给 ρ∈(τ(a),1/2]，即 L=1-ρ∈[1/2,1/a)。固定 s 的实际外层上端是 U=min{1/a,θ(s)-λ}。
- θ(s)=(1+s)/2 的实际分支范围由两次比较得 s≤min(25/107,25/128)=25/128。仅在该分支且 1/a>θ(s)-λ 时，外层积分等于 W_λ(s)=log[(1+s-2λ)/(1-s+2λ)]；否则应使用 log[U/(1-U)]，不能无条件写 W_λ。
- G895 uncorrected 物理积分经 L=1-ρ 化为 4∫_{1/2}^{1/a}dL/[L^2(1-L)]=4(2-a-log(a-1))=K_0(a)，与本地 4C(N) 归一化同尺度。因此 gain E 前的 4 与 K(a) 系数一致，且正 gain 在 globally subtracted Buchstab 层中以 -E 改善 bad upper bound。

最终判断：PASS（限本题归一化/递推审计）。常数、orientation、旧层 recurrence 与 outer-support 在其声明的 retained strip 上一致；RESULT 已把 W_λ 与 recurrence 的有效范围写成条件，而非全局公式。
