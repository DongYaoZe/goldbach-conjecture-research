# TRACE — A011

- 读取 A011.md；严格限定在 Murty mixed second moment 与 long complementary side 的误差使用，不读本批其他 A 结果。
- 读取任务包指定的 `TAPER.md` §2–6 与 `PRIMARY_SOURCE_MAP.md` 中 Murty、Zuniga Alterman 入口。
- 直接取得 Murty 2018 原文并定位 Proposition 2.4。核对：其系数 `Λ_i(d)` 是 divisor coefficient；取 Murty 的进展模数 `r=1` 得 `F_{Y,Z}(X)=X log min(Y,Z)+O(X+YZ)`。Prop. 2.4 印刷陈述无额外 `Y≤X`；所在 §2 的 Theorem 2.1 外层有 `r z_2^2≤X`，而本题 long side 满足更强 `Z_1^2≪V`，故引用范围安全。
- 独立展开 `D^2 c^2=A_{Z1}^2+A_{Z0}^2-2A_{Z1}A_{Z0}`。前缀相减后主项系数为 `log Z1+log Z0-2 log Z0=D`；误差为 `O(M+Z1^2)`，除以 `D^2` 得目标式。
- 单独检查 `n=1`：Murty 的 `a(1)=1`，项目 `c(1)=0`；包含 1 的 c-prefix 比平方差前缀少 1，但 dyadic 前缀相减时该修正完全抵消。
- 直接 lcm 计数给 mixed counting error `O(YZ)`，平方为 `O(Y^2)`；Zuniga Alterman Theorem 1（q=1）独立支持平方 lcm 主系数 `log U+O(1)`，mixed 主项仍由 Murty 提供。
- 长侧指数核算：`Z1^2≤N^(7/30)`，`V≥N^(β/2)` 且 `β>9/16`，故余量至少 `9/32-7/30=23/480>0`。由此 `Σ c(v)^2≪_η V/log N`。
- unit projection 只用逐项非负性：删去非单位不会增大平方和；没有声称 projected asymptotic，也没有把物理 `q∼Q` 代入 Murty 的 AP 模数。
- 结论：本任务限定目标 PASS；RESULT 已改为 FINAL。
