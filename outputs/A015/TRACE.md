# A015 TRACE

- 启动：读取 A015 任务包；严格限定 clean-unit 扇区与指定父级章节；未读取任何本批其他 A 结果。
- 父级：GEOMETRY §2/§4；BUFFER §1/§9；TAPER §3。确认物理 packet 保留 1/H，且 b_{q,h} 可联合依赖 (q,h)；prime/divisor atom 可按有限 separated superposition 逐项处理。
- 字符代数：在 units 群上直接用正交性验证
  e_q(a x^{-1}) = phi(q)^{-1} sum_chi tau_q(chi) overline{chi}(a)chi(x)。
  因此 clean-unit 时 h 块取 overline{chi}(h)，prime 与 c/b_Z 块取 chi；非本原字符全部保留在模 q Gauss 和 tau_q(chi) 中。
- Principal 核对：tau_q(chi_0)=Ramanujan sum c_q(1)=mu(q)，故非平方自由 q 的 principal 项为零。完整 principal 归一化为 (1/H)sum_q mu(q)/phi(q)×h-sum×prime-sum×c/b_Z-sum。
- L1 审计：由 b_Z 的 divisor 公式以及 c=(mu-alpha)*1、0<=w<=1，均有 |coefficient|<=tau；故 prime×divisor 两块在 UV~P 上至多 P N^{o(1)}。得到 |T_0| << P N^{o(1)}(HQ)^{-1} sum_q B_q。
- 卡点：允许读取的父级摘录未陈述 sum_q B_q << QH N^{o(1)} 或等价物理 h-系数范数，因此没有把 T_0<<P N^{o(1)} 冒充无条件结论。非主字符按任务要求只留下精确相关式；(Nh,q)>1 的 non-unit sector 仍需 generalized Gauss sums。
- 收尾：RESULT.md 已改为 FINAL；未做哈希、注册/bind/Goal、子代理、编译、commit/push 或共享文件修改。
