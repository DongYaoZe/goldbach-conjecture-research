# A020 TRACE

- 启动：读取 A020 任务包；严格限定为 Route443 / Proposition 5.2 的源系数接口，不读本批其他 A 结果。
- 必读材料：SOURCE_TRANSFER.md §3–5；LICHTMAN_PROJECT.md 的 G851 §3、§6；PRIMARY_SOURCE_MAP.md 指向的 Lichtman TeX Definition 1.3 / §6.1。另追一层必要来源，直接读 Lichtman `primesAPGold2.tex` 的 Proposition 5.2 系数假设。
- 源核对：Lichtman TeX 210–234 的 well-factorable 定义给出任意固定 level split 的 1-bounded 两/三因子数组；1608–1646 明说 modified upper/lower linear-sieve weights 保持原 sieve bounds 且 well-factorable；1176–1194 的 Proposition 5.2 只要求三个 modulus arrays 1-bounded 且各自支持在 `(q_i,a)=1`，不要求 squarefree 或 pairwise coprime。
- 固定数组：冻结 packet/sign 后取共同 residual level `D=T/(L1Y1)`。旧分配若把 p 放 slot 1，则 residual split `(Q1/Y1)*Q3=D`；p 放 slot 3 对称。改进分配 residual split `Q1*Q3=D`。SOURCE_TRANSFER §5 的正 capacity 保证所需 split factors >=1；unit atom 由 G851 §6 单独拆出。
- support restriction：把 residual factor arrays 限制到所有素因子 `<Y0` 且不整除 N，卷积精确变成 residual modified weight 在该固定 sift support 上的限制，1-boundedness 保持。
- unique fusion：旧分配中 residual primes `<Y0<=p`，所以 fused `p*d1` 中 p 唯一可恢复；改进分配有 `p<Y1<=L0<=ell`，半开端点给出严格 `p<ell`，无相等/重叠，`ell*p` 只有一个有序表示。若 packets 重叠而无严格 order，例 `n=rs` 会出现 `(r,s),(s,r)` 两项而破坏 1-boundedness；因此 disjoint/order 是实质条件。residual factor 不需 squarefree。
- 独立性：well-factorable factorization 只依赖冻结的 level split；选定一次后 alpha,beta 不依赖 running ell,p。先把 exposed primes 融进 gamma，再一次性应用 Proposition 5.2，展开恰回到 aggregate remainder。若逐 ell,p 选 factorization 再逐项估计，prime 数量是幂次规模，不能靠任意 log saving 求和。
- 唯一未闭合点：Proposition 5.2 还要求每个 q_i 与 residue N 互素。材料只显式把 residual small-prime factors 限制为 `p∤N`，displayed exposed arrays `a(ell), b(p)` 没有显式写 `ell∤N,p∤N`。因此固定数组/融合本身通过，但完整 Proposition 5.2 接口仍缺 exposed-prime coprimality 证书；需核对上游定义是否已含这些 indicators，或单独处理 exposed prime | N 的异常项。
