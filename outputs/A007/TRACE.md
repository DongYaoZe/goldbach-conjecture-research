# A007 TRACE

- 读取 A007 任务包；严格只写 `outputs/A007`，未启用注册/bind/Goal/自动续跑，未读本批其他 A 结果。
- 读取指定父级材料：TAPER.md 的相关 taper 定义、长/短二次矩账目与 Graham 缺口；PRIMARY_SOURCE_MAP.md 的 Murty/Graham 入口。
- 直接读取 Murty 2018 Hardy–Ramanujan Journal 正式 PDF。引言明确归因 Graham 1978 并写出两段全前缀公式：`X>=z2` 的 `X/log(z2/z1)+O(X/log^2)`，以及 `z1<=X<=z2` 的 `X log(X/z1)/log^2+O(X/log^2)`。
- 核对 Murty 参考文献：S. Graham, *An asymptotic estimate related to Selberg's sieve*, J. Number Theory 10 (1978), 83–94。ScienceDirect 正式页面确认 DOI `10.1016/0022-314X(78)90010-0`；Deep Blue 机构仓库确认 handle `2027.42/22663` 与 PDF 记录。
- 尝试直接进入 Graham 正文：ScienceDirect 正文受访问限制；Deep Blue handle/页面被 Cloudflare challenge 阻断。按停损规则不继续耗时，因此原论文自身的定理编号和 implied-constant 原句标为未直接核验。
- 参数映射：Graham `lambda=alpha`，`a=alpha*1`，故 `c=(mu-alpha)*1=epsilon-a`；所以 `c(1)=0` 且 `c(n)=-a(n)` 对 `n>1`。由此两段 Graham 前缀式直接给真实 taper 前缀二次矩。
- 结论：整个 `Z0<M≲Z1^2` 有 `sum_{n<=M} c(n)^2 << M/D`，dyadic cell 亦 `<< M/D`，无直接 lcm 展开的 `Z1^2/D^2` 误差。该强化只属于真实 taper 的组合平方，不分别强化两个平方单项/混合项。
- growing-q：单位删除后的 L2 上界由非负性继承，常数不需要 q；但 Graham 不提供单位投影渐近主项，也不处理 signed reciprocal covariance。
- 已将 `RESULT.md` 状态改为 FINAL；任务到此停止。
