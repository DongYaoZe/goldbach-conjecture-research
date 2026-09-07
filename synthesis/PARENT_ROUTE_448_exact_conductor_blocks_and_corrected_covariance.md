# Route448 — U84 后的精确导子块改进

2026-09-07。父会话直接推进；没有创建下一批任务。

从电脑实际最新 U84 接续，完成 U85。完整证明：
outputs/PARENT_2026-09-07_EXACT_CONDUCTOR_BLOCK_PROGRESS/RESULT.md

新的可证明局部进展：将同一 primitive conductor 的字符先完整合并，低导子包络由
Y^(3/2)/c 改为 Y/c。相应二次型与恢复预算是
C_low << P G^2 H^2 Y N^o(1)，sqrt(P C_low/H^2) << (N/H)sqrt(Y) N^o(1)。
同样支付 NH^(-1/10)，导子阈值从 U82 的 H^(6/5) 扩至 H^(9/5)。
一般可删除 f<=H^(2-2 theta)，固定 0<theta<1。

证明直接使用 Route447 的固定 A016/G923 atom，重写 exact-c 同余质量和 residual
harmonic lcm 外层求和；先支付 proper prime powers，明确保留原单位条件。
高导子核经过两枚 giant 的局部中心化，其剩余字符 conductor 精确为 f*pi1*pi2；
additive Fourier 支持满足 (t,f*pi1*pi2)=1、gcd(t,c)|c/f。

修正：U84 的 V 已经含有 residual 相位，不能再乘 residual 投影作为原问题的接口。
其抽象周期等距恒等式保留，物理接口由 U85 (85.20)–(85.25) 替代。
同时明确正确 CRT 周期、P>Q 的方向及二次型 PNH^(-2 theta) 归一化。

状态为 PROVED_FROM_STATED_FIXED_ATOM_INPUTS。固定物理 atom 的上游输入仍显式声明；
(85.25) 的真实高导子协方差仍未证明，二元哥德巴赫保持 OPEN。

有限检查包括 14,682 个直接字符 Fourier 块值、5,000 个精确 CRT/导子实例、
139,356 个同余判断等，均通过。浮点诊断不替代无限参数证明。
详细细步 TRACE 共 21 条。见同目录 TRACE.md、check.py、check.json。
