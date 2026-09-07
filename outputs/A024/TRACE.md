# A024 TRACE

- 已读：A024.md；A_WAVE01_INPUTS/NUMERIC.md 的 Route442 §3–6；PRIMARY_SOURCE_MAP 的 Route442 certificate 入口；只读 parent `independent_certificate.py` 的 gain/interval 相关代码和 `certificate.json`。
- 正系数/导数：独立推导 `H'(u)<0`、`D(u)=-Phi'(u)` 在 `[3,5]` 严格递减；精确 Fraction 重算 `H(5)` 下界恰为父文分数 `742180838533222020893/22611769581924620697600 > 1/32`。
- 几何方向：`u0,u1` 均随 s,v 递减；共同区间取 `u0(sl,va)` 到 `u1(sh,vb)` 正确。两分片 exact vertex check 得 `min(theta(s+v)-theta(s))=3/2000000>0`，所以空共同区间格可安全丢弃。
- 独立程序：`audit_check.py` 不导入父代码，用 Fraction + 正项 atanh 界重建 256 段导数下包络和完整 128x128 下界和。计数 `used=31774, dropped=994`，面积与父证书完全一致。
- 父式 18 位导数向下网格 + 每项 1e-30 向下量化给出 `L_A024=330397760568319220442877401/500000000000000000000000000000 = 0.000660795521136638440885754802`，比目标高 `6.38440885754802e-16`；更细 24 位导数网格也通过。
- interval 静态审计：未见 gain 相关 `ilog/sieve_integral/derivative/lower_grid` 的 inward rounding 或端点反转；但最终 PASS 不依赖父 interval 输出，因为已有精确有理数独立 lower sum。
- 收尾：A024 数值后峰下界环节 PASS；明确只能说 `E_post >= finite lower sum`，不能把 finite sum 的窄区间称为完整 `E_post` 的双向包围。未审 baseline K(a)、完整源传递/筛权接口或强点全链。
