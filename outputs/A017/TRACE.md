# A017 TRACE

- 已读 A017.md 与指定的 TAPER.md §3、§7。采用最低 cell 精确式 c(u)=mu(u)log(u/U)/D；本题只做 ray arithmetic model，不冒充实际 W_q / reciprocal covariance。
- 实现 `ray_diag.py`（Python 标准库）：Möbius 筛；对每个 (h,u) 用 gcd 精确归入 primitive ray (a,b)；统计 signed energy、positive envelope、diagonal、log2 collision cap 及 g-length blocks。
- 主扫描固定 H/U=0.2，U=100,300,1000,3000,6000。后三个尺度 Es/Ediag=0.9882,0.9911,0.9882；Es/E+ 随 U 从 0.929 降至 0.693。
- 代表性 U=6000：singleton pair 占 86.19%，贡献 signed energy 88.12%；L>=3 的多点 ray 有强 Möbius 相消，长块 Es/E+ 可到 1e-3，但全局仍被 singleton/diagonal 锁在 HU 级。
- unit 过滤：q=210（强 primorial 过滤）明显改变 ray 符号结构；另检 q=221=13*17、U=3000,H=600，得 Es/E+=0.792742、Es/Ediag=1.000757，仍接近 signed≈diagonal。
- 结论：有限数据支持后继目标 Es << HU（去掉父级正碰撞的 log H），但不支持 signed energy 低于 diagonal 主量的额外衰减。未处理 growing q、physical (q,h) selector、reciprocal phase 或 restoration。
- RESULT.md 已改为 FINAL；数学状态保持 OPEN，仅提出一个可证伪猜测与一个最小后继任务。
