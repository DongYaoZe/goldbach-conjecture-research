# A010 TRACE

- 2026-09-05：读取 A010 任务包及指定只读摘录 BUFFER.md §5–8、TAPER.md §4、GEOMETRY.md G981 §4。未读本批其他 A 结果。
- bad target-gcd：按 d=(N,q)>N^(1/8) 的除数并集计数，#bad <= sum_{g|N,g>N^(1/8)}(Q/g+1)=Q N^(-1/8+o(1))。由 1/H 归一化、截断 h 总质量 N^o(1) 和 n~P 的平凡 Λ/系数界，每个 q 至多 P N^o(1)，总计 N^(beta+3/8+o(1))<N^(23/24+o(1))。
- good lifting：碰撞推出 q/(N,q) | h1 u2-h2 u1；半开 dyadic 给 |差|<4 H_* U。U<=P^(1/2)（常数无碍），故差为 N^(3beta/2-1/2+o(1))=o(N^(3/8))，而 q/d >> N^(3/8)。严格 beta<7/12 必需；beta=7/12 时 log^B 使该论证失效。负 h 由绝对值处理。
- prime-power injectivity：支撑缓冲给 H_*=H(log N)^B<u。不同素数基底的幂互素，整数比值相等迫使 u1|h1，矛盾；同一基底的两个不同幂比值>=2，而任一半开 dyadic [U,2U) 或 (U,2U] 内两数比值严格<2，故不可能同处。一般合数不可套用（如 2/10=3/15）。
- short Λ proper powers：good q 上注入给 ||Gamma_pp||_2^2 << H U^(1/2)N^o，Parseval 给 ||Bhat||_2^2<<qV N^o；1/(Hq) completion + Kloosterman operator norm q 得 |T_q,pp|<<q U^(-1/4)N^o。全 q 恢复为 N R^(-1/4)N^o。sharp R=N^(1/6-2eta) 要 r/4>=eta，恰 eta<=1/36；taper R=N^(1/6-3eta) 此项单独只需 eta<=1/42，故任务采用 eta<=1/60 有余量。
- long Λ proper powers：直接绝对计数每 q << U V^(1/2)N^o=P V^(-1/2)N^o<=P^(3/4)N^o；全 q 恢复 <<Q P^(3/4)<=N^(15/16+o(1))，对 sharp eta<=1/36 与 taper eta<=1/60 均远小于 N^(1-eta+o(1))。
- 结论：所审删除账闭合；未触及剩余 genuine-prime reciprocal covariance。
