# A009 TRACE

- 启动：按任务包限定范围执行；只读 BUFFER §1–5、TAPER §3–4、PRIMARY_SOURCE_MAP 的 Irving 项及其一层必要来源；不读本批其他 A 结果。
- 目标：审计 buffered Vaughan Type I 删除，重点核对 short-factor 上限、Irving Type I 系数条件、growing numerator a=Nh 的 gcd 求和、h 尾和与单位条件。
- exact identity：sharp 两个 Type-I 短上限为 Z 与 ZR；tapered 为 Z1 与 Z1R；两种第二上限均等于 N^(1/4-eta)。
- 源核验：Irving bilinear-sum 定义先假设 |alpha_l|,|beta_m|<=1；Type I 特别要求 beta_m=1。实际第一 Vaughan 项长端 log m 需 Abel/partial summation；第二项长端确为 1，短卷积系数 gamma_l 满足 |gamma_l|<=sum_{r|l}Lambda(r)=log l。
- growing numerator：直接用 pointwise Weil/Type-I 式，sum_{q~Q}(Nh,q) << Q tau(|Nh|)；h 截断内 |Nh| 为 N 的固定多项式，故 tau(|Nh|)=N^o(1) 一致。这样也覆盖 h<0 且不需 (Nh,q)=1。
- 指数：sharp Type-I-only 精确范围 0<eta<=1/12；tapered Type-I-only 精确范围 0<eta<=1/18。任务包实际 1/36 与 1/60 均安全通过；更窄父级范围来自非 Type-I 条件。
- 单位/恢复：原 (n,q)=1 在 n=lm 后正是 Irving 的 (lm,q)=1；正值和直接覆盖全部 q~Q，恢复物理模数子集无额外损失。h 主段与尾按任务包声明的 N^o(1)/快速衰减父级输入支付。
- 收尾：RESULT.md 已写 FINAL。局部结论 PASS；只需修正父级对 Irving 系数条件的表述，不产生新的 Type-I 卡点。
