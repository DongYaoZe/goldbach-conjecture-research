# TRACE

- 读取 A016.md，并按限定读取：GEOMETRY 的 G981 §2、§4 与 G1043 §8；PHYSICAL 的 G857 §4–6；TAPER §2。
- 为恢复 exact `q=r\pi` push-forward，只向上一层核对 G923 §2–3；未读取本批其他 A 结果。
- 固定符号：`\pi` 为 physical giant prime，`n` 为 hard variable，`\rho` 仅保留给未来 hard-variable Vaughan 新 prime；本题不打开新的 Vaughan 分解。
- 在 `n` 上做一次 weighted Cauchy。得到 exact kernel
  `K_N=Σ Λ(n)1_(n,q1q2)=1 e_{q1}(Nh1 nbar)e_{q2}(-Nh2 nbar)`，并改写为 lcm 模数上的单 reciprocal phase。
- diagonal 核算：`B2≪HQ=N^{β+o(1)}=P N^{o(1)}`，故二次型 diagonal `≪P^2N^{o(1)}`，恢复到原量仅 `≪sqrt(PN)N^{o(1)}`，不超预算。
- off-diagonal 目标：若要 `T≪NH^{-θ}`，需 aggregate `|O_N|≪PNH^{-2θ}N^{o(1)}`。相对 pairwise trivial `P^3`，需 `H^{2+2θ}` saving，恰是原线性所需 `H^{1+θ}` 的平方，并非 Cauchy 新增 power loss。
- 发现必须保留的精确卡点：存在 `[q1,q2] | A_N` 的 off-diagonal resonances，此时 kernel principal；只证明 nonresonant saving 不足以闭合。
- RESULT.md 已改为 FINAL。数学状态：EXACT REDUCTION / OFF-DIAGONAL OPEN。
