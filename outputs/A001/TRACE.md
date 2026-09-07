# A001 TRACE

- 2026-09-05：读取任务包 A001；严格只读 PHYSICAL.md 的 G857 §4–7、G858 §2 与 GEOMETRY.md 的 G981 §2，不读本批其他 A 结果。
- 初检发现：G857 §5 将离散物理算术数据整体记为 `D_h(r,s,m)`，未展开 h 依赖；G981 (2.3) 的 `b_{q,h}` 明示为 schematic。故“与旧 hard n 无关”不能推出“与 h 无关”。
- 按任务许可只追一份明确引用源 G583/RESULT.md。核到 concrete material core `|h|<=HL^4`、Poisson decay、`h=0` principal 分支、hard Vaughan 卷积，以及 Irving numerator-gcd reciprocal weights `u_I^{-5/4}v_I^{-3/2}`。
- 实质结论：`u_I=(ell,Nh)` 与 `v_I=(m,Nh/u_I)` 是确定存在的 h-离散状态；沿 `h=a0 G` 后成为对 `G` 的整除/不整除（gcd/互素）选择器。祖先仅证明它们不依赖 running hard modulus n。
- 任务包最低 cell 的真实 `c(u_cell)=mu(u_cell)log(u_cell/Z0)/D` 在 `u_cell=b0G` 后给出 `mu(b0G)` 的 squarefree/Mobius 沿射线算术权，并附普通区间 `Z0<b0G<=2Z0`。
- `n|Nh` 与 giant physical prime dividing `Nh` 在给定 size/fixed-target 输入下压成固定 target 例外；Poisson cutoff、smooth localizer 与 Archimedean reciprocity 只产生区间/BV/振荡，不是新的算术 selector。
- 第一接口缺口：必须得到实际 `D_h` 或 `b_{q,h}` 的一条精确 pre-norm 展开，并明确 `u_cell` 如何嵌入 `q,r,s,m`，否则不能证明选择器表穷尽。
- RESULT.md 已以 FINAL 收尾；本任务到此停止。
