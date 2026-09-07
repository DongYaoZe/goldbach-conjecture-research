# A002 TRACE

- 读取 `tasks/A002.md`；只读指定输入 `TAPER.md` §2/§4/§7 与 `GEOMETRY.md` 的 G981 §2/§4。未读本批其他 A 结果。
- 射线化：每个 `h!=0,u>0` 唯一写 `h=σag, u=bg`，`σ=±1`, `(a,b)=1`。在 `(bg,q)=1` 时，`h\bar u ≡ σa\bar b (mod q)`，所以 residue 与尺度 `g` 无关。
- 最低 cell：用父级精确式 `c(bg)=μ(bg)log(bg/Z0)/D`。若 b 非平方自由则整条射线为 0；若 b 平方自由，则 `μ(bg)=μ(b)μ(g)1_(g,b)=1`，并必须继续保留 `(bg,q)=1`、原 `W_q(σag,bg)` 以及所有实际 h/atom 选择器。
- 模碰撞：令 `d=(N,q)`, `q'=q/d`。两对 residue 相等 iff `q' | h1u2-h2u1`；对有符号约分射线等价为 `q' | σ1 a1 b2 - σ2 a2 b1`。正负射线的特例为 `q' | a+ b- + a- b+`。
- good gcd + strict cell：`d<=N^(1/8)`, `q~N^(1/2)` 给 `q'>>N^(3/8)`；指定几何界给交叉差 `o(N^(3/8))`。故碰撞提升为整数等式，实际 signed reduced rays 注入；正负射线不合并。
- 因而严格得到 `||Γ_q||_2^2 = Σ_r |C_q(r)|^2`，其中每个 `C_q(r)` 是同一射线上先对所有实际 g 做带 Möbius 符号的和。若脱离 strict-lift 域，正确恒等式必须改为按同 residue 的射线先合并：`Σ_z |Σ_{r:z_r=z} C_r|^2`。
- 未做 Möbius 射线和估计、未声称 covariance/global saving。`RESULT.md` 已改为 FINAL。
