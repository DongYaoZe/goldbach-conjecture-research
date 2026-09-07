# A035 — 跨模数零相位共振的完整质量

交付状态：FINAL  
数学状态：**PROVED（零相位族、target-gcd 分层、全共振质量与恢复闭合）；NONRESONANT COVARIANCE 仍 OPEN。**

## 1. 结论

在 A016 的 fixed-target、fixed atom 一次相关展开中，令

\[
P=N^\beta,\qquad Q=N^{1/2},\qquad H=P/Q,
\qquad \beta\in K\Subset(9/16,7/12),
\]

并保留真实系数

\[
a_{q,h}=c_h b_{q,h}(N),
\]

真实物理模数仅取 `q in Q_phys(N)`。对

\[
\ell=[q_1,q_2]
\]

的零相位条件

\[
\ell\mid N\left(h_1\frac\ell{q_1}-h_2\frac\ell{q_2}\right),
\tag{1}
\]

本题得到以下完整结构。

写

\[
g=(q_1,q_2),\qquad q_1=ga,\qquad q_2=gb,\qquad (a,b)=1,
\tag{2}
\]

则 `ell=gab`。再令

\[
d_i=(N,q_i),\qquad \delta=(N,\ell).
\]

有精确恒等式

\[
\boxed{\delta=[d_1,d_2].}
\tag{3}
\]

于是 (1) 精确等价于

\[
\boxed{
\frac{gab}{\delta}\mid h_1b-h_2a.
}
\tag{4}
\]

因此全部共振族可写成

\[
\boxed{
h_1b-h_2a=k\frac{gab}{\delta},\qquad k\in\mathbb Z.}
\tag{5}
\]

更显式地，固定任一 Bezout 对 `u,v` 满足 `bu-av=1`，则 (5) 的全部整数解是

\[
\boxed{
 h_1=k\frac{gab}{\delta}u+at,\qquad
 h_2=k\frac{gab}{\delta}v+bt,
 \qquad t\in\mathbb Z,
}
\tag{6}
\]

再与实际正、负 material `h` 支撑及 `q_i=ga,gb in Q_phys(N)` 相交。这是包含 target-gcd、正负 `h` 和实际物理模数支撑的完整参数化；没有先假设字面对角。

关键的是：A010 已允许在 **Cauchy 之前** 删除

\[
(N,q)>N^{1/8}
\tag{7}
\]

的模数，整个被删物理 packet 只贡献

\[
\boxed{
T_{\rm bad}\ll N^{\beta+3/8+o(1)}<N^{23/24+o(1)}.
}
\tag{8}
\]

因此真正进入 A016 二次相关的两个模数都可取 `d_i<=N^{1/8}`。这时 (3) 给

\[
\delta\le d_1d_2\le N^{1/4}.
\tag{9}
\]

在 material core `0<|h|<=H(log N)^B` 上，(4) 的非零倍数不可能出现；严格地，若

\[
\Delta:=h_1b-h_2a,\qquad M:=\frac\ell\delta=\frac{gab}{\delta},
\]

则

\[
\frac{|\Delta|}{M}
\ll \frac{P\delta}{N}(\log N)^B
\le N^{\beta-3/4+o(1)}
=o(1).
\tag{10}
\]

故 good-target 层的零相位 **必且仅当** `Delta=0`，即 `k=0`。于是完整 good 共振族简化为

\[
\boxed{
q_1=ga,\quad q_2=gb,\quad (a,b)=1,
\qquad h_1=at,\quad h_2=bt,\quad t\ne0,
}
\tag{11}
\]

并保留 `ga,gb in Q_phys(N)` 与 `(N,ga),(N,gb)<=N^{1/8}`。

字面对角只是 (11) 中 `a=b=1` 的子族。由于 `(a,b)=1`，`a=b` 自动迫使 `a=b=1`；所以

- `a=b=1`：`q_1=q_2=g, h_1=h_2=t`，正是 literal diagonal；
- `a!=b`：是真正的 **异模数零相位共振**，不能省略。

异模数族虽真实存在，但总质量仍与 diagonal 同一量级（至多一个 `N^{o(1)}` 因子），不会形成 catastrophe。

## 2. target-gcd 恒等式与完整共振方程

对任意素数 `p`，记

\[
x=v_p(N),\qquad y_i=v_p(q_i).
\]

则

\[
v_p((N,[q_1,q_2]))
=\min(x,\max(y_1,y_2))
=\max(\min(x,y_1),\min(x,y_2)),
\]

右侧正是

\[
v_p([(N,q_1),(N,q_2)]).
\]

因此 (3) 成立。

另一方面，由 (2)

\[
\ell=gab,\qquad \frac\ell{q_1}=b,\qquad \frac\ell{q_2}=a,
\]

所以零相位条件就是

\[
gab\mid N(h_1b-h_2a).
\]

写 `N=delta N_0`, `ell=delta M`，由 `delta=(N,ell)` 有 `(N_0,M)=1`，故可约去 `N_0`，得到 (4)。因此没有任何隐藏 gcd 条件；(5)–(6) 是全整数解。

特别地，bad target-gcd 层若保留，确实允许 `k!=0`；本题没有错误地宣称全局都只有 `k=0`。正确 chronology 是：先用 A010 的线性估计把含 bad `q` 的原 packet 整体删掉，再只对 good `q` 做 A016 的 weighted Cauchy。这样所有 bad-good / bad-bad 的人工二次交叉项根本不会被制造出来，而其原物理贡献已经由 (8) 完整恢复。

## 3. good-target 上为什么只能 k=0

设 material 截断

\[
X:=H(\log N)^B.
\]

因为 `q_1,q_2 asy Q`，由 `q_1=ga,q_2=gb` 有

\[
a,b\ll Q/g.
\]

故

\[
|\Delta|
=|h_1b-h_2a|
\le |h_1|b+|h_2|a
\ll XQ/g.
\tag{12}
\]

同时

\[
M=\frac{[q_1,q_2]}\delta
=\frac{q_1q_2}{g\delta}
\gg \frac{Q^2}{g\delta}.
\tag{13}
\]

结合 `Q^2=N`，

\[
\frac{|\Delta|}{M}
\ll \frac{X\delta}{Q}
=\frac{P\delta}{N}(\log N)^B.
\tag{14}
\]

若两个 `q_i` 均通过 A010 的 good gate，则由 (9)

\[
\frac{|\Delta|}{M}
\ll N^{\beta-3/4+o(1)}.
\]

固定 `K` 的上端 `beta_+<7/12`，令

\[
\varepsilon_K:=7/12-\beta_+>0.
\]

则

\[
\beta-3/4\le -1/6-\varepsilon_K.
\]

故充分大 `N` 时 `|Delta|<M`。由于零相位要求 `M|Delta`，只能

\[
\boxed{\Delta=0.}
\]

由 `(a,b)=1`，方程 `bh_1=ah_2` 给

\[
a\mid h_1,\qquad b\mid h_2,
\]

且存在唯一 `t` 使

\[
h_1=at,\qquad h_2=bt.
\]

这里 `t` 可正可负，因此正负 `h` 完整保留；方程自动要求 `h_1,h_2` 同号。`t=0` 属于 Poisson 零频而非 A016/A010 的 off-zero material packet，本题的 material 共振取 `t!=0`。

## 4. 字面对角与异模数共振的完整计数

现在只计 good-target 物理共振。计数时始终把

\[
1_{ga\in\mathcal Q_{\rm phys}}
1_{gb\in\mathcal Q_{\rm phys}}
\]

保留在精确式中；上界时才把物理支撑放大到全部 `q asy Q`，因此不会产生漏计，也不会把任意整数模数冒充物理 copy。

令

\[
m=\max(a,b).
\]

由 `0<|t|` 且 `|at|,|bt|<=X`，必须 `m<=X`，并且对固定 `(a,b)`，

\[
\#\{t\ne0:|t|\le X/m\}\ll X/m.
\tag{15}
\]

同时 `ga,gb asy Q` 迫使

\[
\#\{g:ga,gb\asymp Q\}\ll Q/m.
\tag{16}
\]

满足 `(a,b)=1` 且 `max(a,b)=m` 的 ordered pair 数量为 `O(m)`。故全部共振状态四元组满足

\[
\#\mathfrak R_{\rm good}
\ll
\sum_{m\le X}
 m\frac Qm\frac Xm
\ll QX\log(2X).
\tag{17}
\]

由于 `X=H(log N)^B` 且 `QH=P`，

\[
\boxed{
\#\mathfrak R_{\rm good}\ll P N^{o(1)}.
}
\tag{18}
\]

这已包含 literal diagonal 和全部异模数零相位。

更细地：

- literal diagonal `a=b=1` 有 `O(QX)=P N^{o(1)}` 个 `(q,h)` 状态；
- off-modulus resonance `a!=b` 由 (17) 仍只有 `P N^{o(1)}` 个 ordered 四元组。

所以 A016 只估 literal diagonal 虽然没有错，但不能据此删除零相位；本题补出的异模数族数量并没有升到 `P^2`。

## 5. 真实系数下的全共振质量

保留 A016 的真实 joint 权

\[
a_{q,h}=c_h b_{q,h}(N).
\]

在一个 fixed normalized atom 上，A016/G981 的 one-count 与固定深度局部系数给点态 `N^{o(1)}` 界，实际 Poisson `c_h` 在 core 上有界且尾部快速衰减。于是 (18) 立即给绝对权重质量

\[
\boxed{
W_{\rm res}
:=\sum_{(q_1,h_1;q_2,h_2)\in\mathfrak R_{\rm good}}
|a_{q_1,h_1}a_{q_2,h_2}|
\ll P N^{o(1)}.
}
\tag{19}
\]

这一步是在 exact resonance family 已经识别之后才取绝对值；此前没有丢掉 `q` 的符号。

零相位 kernel 为

\[
K_0(q_1,q_2)
=
\sum_{\substack{n\in I_P\\(n,[q_1,q_2])=1}}\Lambda(n)
\ll P N^{o(1)}.
\tag{20}
\]

在 genuine hard-prime 主族上，`n asy P>q_i asy Q`，所以 `(n,[q_1,q_2])=1` 实际自动；proper hard prime powers沿用既有固定幂删除。于是 good-target 零相位二次型

\[
\mathcal R_N
:=
\sum_{\mathfrak R_{\rm good}}
 a_{q_1,h_1}\overline{a_{q_2,h_2}}K_0(q_1,q_2)
\]

满足

\[
\boxed{|
\mathcal R_N|
\ll P^2N^{o(1)}.}
\tag{21}
\]

这与 A016 的 literal diagonal `P^2N^{o(1)}` 同阶。换言之，异模数零相位补全后没有额外正幂损失。

## 6. 放回 A016 weighted Cauchy 的恢复界

A016 给

\[
|T_{\rm good}|^2
\le \frac{L_P}{H^2}\,\mathcal C_N,
\qquad L_P\ll PN^{o(1)}.
\]

若只核算零相位部分的绝对贡献，由 (21)

\[
|T|_{\rm res,good}
\ll
\left(\frac{P}{H^2}P^2\right)^{1/2}N^{o(1)}.
\]

利用 `H=P/Q`、`Q^2=N`，

\[
\boxed{
|T|_{\rm res,good}
\ll QP^{1/2}N^{o(1)}
=\sqrt{PN}\,N^{o(1)}
=N^{(1+\beta)/2+o(1)}.
}
\tag{22}
\]

在 `beta<7/12` 时最坏为

\[
N^{19/24+o(1)}.
\]

再加上 Cauchy 之前已完整恢复的 bad-target 层 (8)，整个“所有可能产生零相位的物理部分”的安全恢复为

\[
\boxed{
E_{\rm zero/full}
\ll
N^{\beta+3/8+o(1)}
+N^{(1+\beta)/2+o(1)}
\ll N^{23/24+o(1)}.
}
\tag{23}
\]

因此跨模数零相位共振 **不是** A016 successor covariance 的主障碍。真正未解部分可以无损地限制到 good-target、nonresonant pairs。

## 7. 直接接续：紧邻共振没有小 conductor 层

本题主目标闭合后继续检查最小非零约化相位。

在 good-target 层，写

\[
N=\delta N_0,\qquad \ell=\delta M,\qquad (N_0,M)=1,
\]

则 A016 kernel 的合并相位精确化为

\[
e_\ell(N\Delta\bar n)=e_M(N_0\Delta\bar n).
\tag{24}
\]

对 `Delta!=0`，令

\[
s=(\Delta,M),
\qquad
C_{\rm red}:=M/s.
\tag{25}
\]

于是 (24) 是模 `C_red` 的 primitive reciprocal phase：

\[
e_{C_{\rm red}}
\!\left(N_0\frac\Delta s\,\bar n\right),
\qquad
\left(N_0\frac\Delta s,C_{\rm red}\right)=1.
\tag{26}
\]

零相位对应 `C_red=1`。而对任何 nonzero `Delta`，

\[
s\le |\Delta|,
\]

所以由 (10)

\[
C_{\rm red}
=\frac Ms
\ge\frac M{|\Delta|}
\gg N^{3/4-\beta-o(1)}.
\tag{27}
\]

因此在 compact `K` 上

\[
\boxed{
C_{\rm red}
\ge N^{1/6+\varepsilon_K-o(1)}
\qquad(\Delta\ne0).
}
\tag{28}
\]

这给出一个此前未显式写出的 **conductor gap**：在 good-target 物理相关中，零相位 `C_red=1` 之后，不存在任何

\[
2\le C_{\rm red}<N^{3/4-\beta-o(1)}
\]

的紧邻共振层。故这些 conductor 区间的真实系数权重严格为

\[
\boxed{W(C)=0}
\tag{29}
\]

（只要 dyadic `C` 完全落在上述空区间）。第一个可能非空的 reduced-conductor dyadic block 只能从

\[
C\asymp N^{3/4-\beta-o(1)}
\]

或更大处开始；本题没有证明该首个非空 block 的 reciprocal-prime cancellation。其总 pair 权重的纯平凡上界仍只是 `P^2N^{o(1)}`，需要 successor theorem 利用 nonzero reciprocal phase，而不能再靠 resonance counting。

## 8. 依赖与未闭合处

本题使用但不重证：

1. **A016**：真实 push-forward `b_{q,h}`、一次 weighted Cauchy、跨模数 kernel 与 `L_P\ll PN^{o(1)}`；并保留 `q` 符号到二次型。
2. **A010**：`(N,q)>N^{1/8}` 的物理模数可在原 packet 上先行删除，总恢复 `N^{beta+3/8+o(1)}`；off-zero material 可截断到 `|h|<=H(log N)^B`，归一化权重无额外 `H` 损失。
3. **G981**：`q=r pi asy Q` 的实际 physical one-count，`pi` 为唯一 giant prime，`Q_phys` 是物理支撑；真实 local/gcd 数据允许 joint 依赖 `(q,h)`。
4. fixed atom 上真实 Poisson/local/one-count 系数点态至多 `N^{o(1)}`，Poisson tail 快速衰减。

本题新证明的是 (3)–(6)、good-target 上 `k=0` 的强制、完整异模数族 (11)、总共振状态/权重 (18)–(21)、恢复 (22)–(23)，以及 nonzero reduced conductor gap (27)–(29)。

仍然 OPEN 的最小命题是：在 good-target、`Delta!=0` 且

\[
C_{\rm red}\ge N^{3/4-\beta-o(1)}
\]

的物理 weighted aggregate 上，证明 A016 (15) 所需的 fixed-target reciprocal-prime covariance saving。零相位及任何小-conductor“近零相位”均已从该后继命题中移除。
