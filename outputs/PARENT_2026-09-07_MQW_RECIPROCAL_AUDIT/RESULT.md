# U29 — MQW Kloosterman 接口对 centered Type-II 的审计

日期：2026-09-07。状态：**proved interface audit; no closure**。

## 1. 审计对象

当前 centered Type-II 的原始相位是
[
e_q(Aoverline{mn}),qquad A=Nh,quad q=rpiasymp Q.
]
其中 (m,n) 都是 Heath–Brown 分解后的变量。候选来源 Milićević–Qin–Wu（MQW，arXiv:2511.07550）处理归一化 Kloosterman 双线性
[
sum_{usim M}sum_{vsim L}alpha_ueta_v
operatorname{Kl}_2(cuv;q),
qquad
operatorname{Kl}_2(a;q)=q^{-1/2}S(a,1;q),
]
以及 (S(am,n;q)) 型双线性。

## 2. 真正 Type-II 相位的接口障碍

对 (n) 做有限 Fourier 完成，记
[
widehateta_q(t)=sum_{n}eta_n e_q(-tn).
]
在单位层有精确恒等式
[
sum_{m,n}alpha_meta_n e_q(Aoverline{mn})
=
rac1qsum_{m,t}alpha_mwidehateta_q(t)
S(t,Aar m;q),
	ag{U29.1}
]
符号约定只会改变 (t) 的正负。

MQW 与 Blomer–Pascadi 的可用核要求第一 Kloosterman 参数是 (cm) 或 (cuv) 的线性变量。式 (U29.1) 中 (m) 出现在 (ar m) 位置。把 (m) 改索引为 (ar m) 会把短区间/Heath–Brown 系数变成模 (q) 中的稀疏逆像，定理的区间支持和 (ell^2) 接口随即失效。因而 MQW 不能直接删除 U26 的
[
QP^{11/12}
]
项；这不是指数不够，而是核型不匹配。

## 3. 唯一合法的单份完成接口

若先把一份硬素数和完成，U19 的恒等式变成
[
sum_{nin I_P}Lambda(n)e_q(Aar n)
=
q^{-1}sum_{tmod q}F_q(t)S(A,-t;q),
]
再固定 (q) 和 (h)，就可把 (h,t) 送入 MQW 的 (S(cm,n;q)) 型定理。这里
[
M=H,qquad L=qasymp Q,qquad
alpha_h=c_h,qquad eta_t=F_q(t)/q,
]
且
[
|alpha|_2ll H^{1/2+o(1)},qquad
|eta|_2ll Pq^{-1+o(1)}.
]
不过 (F_q(t)) 依赖物理模数 (q)，所以这个估计只能逐 (q) 使用；它没有提供 varying-(q) signed cancellation。

## 4. MQW Theorem 2.1 的精确账本

MQW 使用归一化 (operatorname{Kl}_2=q^{-1/2}S)。取其 Theorem 2.1 的 (s=1)，括号因子为
[
H^{-1/2}+Q^{-1/4}+Q^{-1/4}
asymp H^{-1/2},
]
因为 (H=N^{eta-1/2}) 且 (eta<7/12)。

从归一化核恢复 (S) 会乘 (Q^{1/2})，而外层完成式有 (H^{-1})。相对于 U19 的固定 (q) 尺度 (PH^{-1/2})，MQW 的相对因子是
[
H^{1/2}cdot H^{-1/2}=1.
]
所以得到的仍是
[
oxed{|U_q|ll PH^{-1/2}N^{o(1)}},
]
恢复 (Q) 个物理模数后仍为
[
QPH^{-1/2}=N^{3/4+eta/2+o(1)},
]
与 U19 完全同阶，没有新的固定幂或固定对数节省。

## 5. MQW Theorem 2.2 的因子化尝试

对 (q=rpi)，可取 (q_ast=pi,ho=r)，则
[
p_{min}=pi,qquad
P=HQ,qquad
R=H^2.
]
Theorem 2.2 的三个括号项的 (N)-指数分别为
[
-rac{eta-1/2}{2},qquad
eta-rac34,qquad
-rac{eta}{16}+rac{11}{64}rac12
+rac{9}{64}(2eta-1)
=rac{7(4eta-1)}{128}.
]
第三项在整个严格条带内是正幂，并且主导。归一化核转换带来的相对因子 (H^{1/2}) 后，较 U19 的相对指数为
[
rac{eta-1/2}{2}+rac{7(4eta-1)}{128}
=rac{92eta-39}{256}>0.
]
因此该因子化分支严格劣于 Theorem 2.1 的 (s=1) 选择。交换 (q_ast,ho) 只会使第三项更大。

## 6. 结论

MQW 提供了一个已核验的局部接口事实：

- 在“一份完成、固定 (q)”的接口上，Theorem 2.1 恰好复现 U19 的中性尺度；
- 在真正的 reciprocal Type-II 四线相位上，有限完成把 (m) 送入逆元位置，不能套用其 Kloosterman 双线性定理；
- 因而 MQW 既不能删除 Baker 的 (K^4) 分支，也不能把 U26 的 (QP^{11/12}) 降到所需的 signed-energy 范围。

所需的新输入仍是保留 (q=rpi)、(h)、补偿项与四线 reciprocal 零组合的 varying-(q) signed-energy 定理。二元哥德巴赫猜想仍为 **OPEN**。

