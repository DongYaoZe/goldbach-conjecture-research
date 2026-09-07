# A005 TRACE

- 读取 `tasks/A005.md`，严格按一次性任务执行；未使用注册/bind/Goal/自动续跑/子代理，未读取本批其他 A 结果。
- 必读：`tasks/A_WAVE01_INPUTS/PHYSICAL.md` 的 G857 §4–7、G858 §2/§6；`GEOMETRY.md` 的 G981 §2。为核实其明确引用的 BV/Poisson 常数，向下一层只读取 `outputs/G583/RESULT.md` 的 direct-Abel 与 material-frequency 部分。
- 核心检查：G857/G858 能证 smooth/share/Archimedean hard-variable dependence 为 BV；G981 (2.3) 的 `b_{q,h}` 明确仍是 schematic，G857 的 `D_h(r,s,m)` 也未逐项展开。因此 full literal ray weight 不能仅凭这些材料宣称彻底闭合。
- 直接射线计算：对 `u=ag,v=bg, g∈(G,2G]`，smooth localizer variation 为 `O(1+aG/U+bG/V)`；Archimedean factor `e(Nh/(qabg^2))` 的 TV 为 `<= (3π/2)N|h|/(qabG^2)=O(|h|/H)` on support。Poisson scalar对 g 的 TV 为 0。每个 Stieltjes prefix 沿 ray 至多一个 jump。
- 互素条件不作 smooth 化；lowest short-c 中 `c(bg)=μ(b)μ(g) log(bg/Z0)/D` 要求 `(g,b)=1`，与 hard coprimality 合并为 exact `(g,bq)=1`。其有限分解是 `1_(g,bq)=1 = sum_{d|bq} μ(d)1_{d|g}`。
- lowest taper `λ_b(g)=log(bg/Z0)/D` 在 factor-two interval 上满足 `sup λ_b <= log2/D`、`TV λ_b <= log2/D`。故在 ray-factorization 成立时，最低原子的 BV 权成本为保守 `L^{C_*}(1+|h|/H)^4/D`，直接一维版可 sharpen 至 `L^C(1+|h|/H)/D`。
- 最小缺口冻结为一条 ray-factorization lemma：逐项展开 actual `b_{q,h}`/`D_h`，证明固定 `(q,h,a,b)` 后除了 `(g,bq)=1` 外没有额外 g-dependent arithmetic selector，并给上述 BV 界。
- RESULT 已改为 `交付状态：FINAL`；数学状态为 `PARTIAL PASS / literal full-weight factorization still OPEN at formula level`。
