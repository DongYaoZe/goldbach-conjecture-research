# A046 TRACE

开始时间：2026-09-06 10:08 +08:00（首次任务读取约此时；主机核时 10:11:30）。

- 读取 A_CHAT_RULES、Route438 endpoint、G1063、G1060；按需要追到 G1004、G1005、G672、G1061。
- 识别变量：本题 small-q 是 G672 target-gcd `q=de=(n,c)=(kE,c)`。在 `mu(n) != 0` 支持上 q 必平方自由，因此 q=4,9 等素数幂层不存在；最小奇素数层是 q=3，最小四角 composite 层是 q=6。
- q=2：由 `(2,E1 n2)=1` 得 E1,n2 奇；由 `(a,c)=1, 2|c` 得 a 奇。约化式 `k2 E1+a n2=c2` 模 2 给 `k2 ≡ c2+1 (mod 2)`。两 assignment `(2,1),(1,2)` 均满足确定性 gcd 定义，没有奇偶强制缺角。
- 将两角系数中心化：M=(K^-+K^+)/2, D=(K^--K^+)/2。精确块为 `(2 log k2+log2)D-(log2)M`（再乘保留的 reduced sign 并求和）。故即使 transport 完全协变 D=0，平均项仍在；q=2 不恒等消失。
- 完全 divisor 恢复检查：G1061 给 `sum_{E|m} mu(E)log(m/E)=Lambda(m)`。q=2 全恢复非零时强迫 m=2^j，残项 `-mu(n2)log2`；所以奇偶/全恢复也不把 q=2 杀掉。
- q=3：同样两角中心化公式，把 log2 换 log3。模3只给 `k2 ≡ E1^{-1}(c2-a n2)`，无强制零；两 assignment 均代数合法。全 divisor 恢复非零时为 m=3^j，残项 `-mu(n2)log3`。
- q=6：四角 `(d,e)=(6,1),(3,2),(2,3),(1,6)` 是最小 genuine four-corner。2-adic 部分仍给 k2 与 c2 反奇偶；mod3 给一个普通单位/零剩余类，无强制缺角。G1063 的精确 mixed block保留，若 K 四角完全相同才为0；真实物理 K 未证协变。
- 恢复账：G948/G1060/G1063 的 reciprocal state mass 对固定 q 仅给常数量级：q=2 两 assignment 总质量 <=1；q=3 <=2/3；q=6 四 assignment <=2/3，再乘固定 `L^{C_phys}` 恢复。故这些最小层不能靠正估计删除。
- 敌对有限诊断：枚举满足 G672 关键 primitive/gcd selectors 的小 reduced tuples，分别找到 q=2、3、6 的实例；每个 q=2/3 实例两角均通过确定性 gcd 定义，q=6 实例四角 `(1,6),(2,3),(3,2),(6,1)` 全通过。该检查只验证代数 bookkeeping，不代替无限证明。

结束时间：2026-09-06 10:13:19 +08:00。
结束前结论：得到 q=2/q=3/q=6 的精确最小模数结构和 centered commutator；没有证明真实物理 covariance 的负 log。H4 仍 OPEN。
