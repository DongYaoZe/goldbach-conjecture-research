# A010 — 好模数提升与真素数幂删除审计

交付状态：FINAL  
数学状态：PASS（本子任务所列 target-gcd 删除、ratio lifting、short/long Λ proper-power 删除的误差预算均闭合；剩余 genuine-prime reciprocal covariance 仍 OPEN）

## 1. 结论

对任务包指定的 buffered/tapered Type-II 支撑，以下四项可独立复核成立。

1. bad target-gcd 模数 `(N,q)>N^(1/8)` 的数量为
   \[
   \#\{q\asymp Q:(N,q)>N^{1/8}\}\ll QN^{-1/8+o(1)},
   \]
   平凡恢复总贡献为
   \[
   \ll PQN^{-1/8+o(1)}=N^{\beta+3/8+o(1)}<N^{23/24+o(1)}.
   \]

2. 对 good 模数 `d=(N,q)<=N^(1/8)`，模比值碰撞严格提升为整数等式
   \[
   h_1u_2=h_2u_1.
   \]
   关键是 `beta<7/12` 为严格端点；在 `beta=7/12` 上本论证不成立。负 `h` 与半开 dyadic 端点均无遗漏。

3. 当 short Λ 变量限制为 prime powers 时，ratio map 在 good 模数上确实注入。证明必须分别处理同基底与不同基底，并使用
   \[
   H_*:=H(\log N)^B<u.
   \]
   该结论不能推广到一般合数。

4. proper prime powers 的两种方向均可删除：
   - short Λ：全 `q/h` 恢复误差
     \[
     \ll N R^{-1/4+o(1)};
     \]
     对 sharp family `R=N^(1/6-2eta)`，要求恰为 `eta<=1/36`；对 taper family `R=N^(1/6-3eta)`，此误差单独只需 `eta<=1/42`，因此既定 `eta<=1/60` 有余量。
   - long Λ：全 `q/h` 恢复误差
     \[
     \ll QP^{3/4}N^{o(1)}\le N^{15/16+o(1)},
     \]
     对两族目标误差 `N^(1-eta+o(1))` 均充分小。

因此，Route444/445 中“先删 bad target-gcd，再在 good 模数上提升比值，并删掉 Λ 的所有 proper prime powers，只留下 genuine primes”这一局部账目通过本次独立审计。它不提供剩余 genuine-prime 协方差的任何新 saving。

## 2. bad target-gcd 的数量与平凡恢复

令
\[
X=N^{1/8},\qquad Q=N^{1/2}.
\]
若 `(N,q)>X`，则存在某个 `g|N`、`g>X` 且 `g|q`。故把物理模数集合放大到所有 `q\asymp Q`，有
\[
\#\{q\asymp Q:(N,q)>X\}
\le \sum_{\substack{g\mid N\\g>X}}\left(O(Q/g)+O(1)\right).
\]
利用 `tau(N)=N^o(1)`，
\[
\sum_{\substack{g\mid N\\g>X}}Q/g
\le QX^{-1}\tau(N)
=QN^{-1/8+o(1)},
\]
而 `O(tau(N))` 被同一主项吸收。因此
\[
\boxed{\#\mathrm{bad}\ll QN^{-1/8+o(1)}}.
\]

对一个固定 `q`，原物理 packet 有 `1/H` 归一化。按任务包允许继承的 rapid `h` truncation 与物理系数恢复，
\[
\frac1H\sum_{0<|h|\le H(\log N)^B}|c_{q,h}|\ll N^{o(1)}.
\]
对 `n\asymp P` 的 Λ/固定深度系数用平凡绝对值界，单个 `q` 至多 `PN^o(1)`。于是全部 bad 模数贡献
\[
\ll P\,QN^{-1/8+o(1)}
=N^{\beta+3/8+o(1)}.
\]
由于 `beta<7/12`，
\[
\beta+3/8<7/12+3/8=23/24.
\]
在固定紧集 `K\Subset(9/16,7/12)` 上这里有固定幂余量。

与两族目标比较：
\[
23/24<35/36=1-1/36,
\qquad
23/24<59/60=1-1/60.
\]
故 bad-gcd 删除不构成 sharp 或 taper 的瓶颈。

## 3. good 模数上的 ratio lifting

设
\[
d=(N,q)\le N^{1/8},
\]
且 `u_1,u_2` 均为模 `q` 单位。若
\[
Nh_1\overline{u_1}\equiv Nh_2\overline{u_2}\pmod q,
\]
乘以 `u_1u_2` 得
\[
q\mid N(h_1u_2-h_2u_1).
\]
写 `N=dN'`, `q=dq'`。由 `d=(N,q)` 得 `(N',q')=1`，故
\[
\boxed{q/d\mid h_1u_2-h_2u_1}.
\]

令
\[
H_*=H(\log N)^B.
\]
在一个半开 dyadic short cell 中，无论采用 `[U,2U)` 还是 `(U,2U]`，都有 `u_i<2U` 或等价的严格比值控制。因此对任意符号的非零 `h_i`，
\[
|h_1u_2-h_2u_1|
\le |h_1|u_2+|h_2|u_1
<4H_*U.
\]
负 `h` 只进入绝对值，不改变此界。

Type-II 取向 `U<=V`, `UV\asymp P` 给
\[
U\ll P^{1/2}.
\]
于是
\[
4H_*U
\ll N^{\beta-1/2}N^{\beta/2}(\log N)^B
=N^{3\beta/2-1/2+o(1)}.
\]
而 strict `beta<7/12` 给
\[
3\beta/2-1/2<3/8.
\]
在紧集 `K\Subset(9/16,7/12)` 上因此
\[
4H_*U=o(N^{3/8}).
\]
另一方面 `q\asymp Q=N^{1/2}` 且 `d<=N^{1/8}`，故
\[
q/d\gg N^{3/8}.
\]
充分大 `N` 时于是
\[
|h_1u_2-h_2u_1|<q/d.
\]
结合整除性只能有
\[
\boxed{h_1u_2=h_2u_1}.
\]

这里严格上端点不可删除：若形式上取 `beta=7/12`，幂指数正好变成 `3/8`，而 `H_*` 还带 `log^B N`，所以不能再推出差值小于 `q/d`。

## 4. prime-power 注入：同基底、不同基底与 `H_*<u`

buffered family 有 `u/H\gg N^eta`；taper family 同样由 `u>Z_0` 和 `beta<7/12` 得到
\[
\frac uH\gg N^{\eta}
\]
（常数和紧集余量无碍）。因此
\[
\frac{H_*}{u}
\ll \frac{(\log N)^B}{N^\eta}\to0,
\]
所以充分大 `N` 时
\[
\boxed{0<|h|\le H_*<u}.
\]

现在把 short Λ 支撑限制为 prime powers `u=p^a`。

### 4.1 同一素数基底

若 `u_1=p^a`, `u_2=p^b`, `a!=b`，则
\[
\max(u_1,u_2)/\min(u_1,u_2)=p^{|a-b|}\ge2.
\]
但一个半开 dyadic cell 内任意两个点之比严格小于 2：

- `[U,2U)` 中最大值 `<2U`；
- `(U,2U]` 中最小值 `>U`。

故同一基底的两个不同 prime powers 不可能同时出现在同一个半开 cell。半开端点在这里是实质性的；若把两端都闭合，`p=2` 的相邻幂可恰好落在比值 2 的两个端点。

### 4.2 不同素数基底

若 `u_1=p^a`, `u_2=r^b`, `p!=r`，则
\[
(u_1,u_2)=1.
\]
由上一节 lifting 后的整数等式
\[
h_1u_2=h_2u_1
\]
可得 `u_1|h_1`。这与
\[
0<|h_1|<u_1
\]
矛盾。负 `h_1` 不影响整除矛盾；事实上整数等式还迫使 `h_1,h_2` 同号。

若 `u_1=u_2`，整数等式立即给 `h_1=h_2`。因此 `(h,u) -> Nh\bar u (mod q)` 在该 short prime-power 支撑上注入。

### 4.3 为什么不能推广到一般合数

一般合数之间可共享非平凡公因子，整数比值等式不再迫使某个完整分母整除对应分子。例如
\[
2/10=3/15,
\]
且 `10,15` 可同处一个 dyadic cell，两个分子也都小于各自分母。因此本注入只可用于这里的 prime-power 支撑，不能当作一般 composite support 的结论。

## 5. short Λ proper powers 的全规模误差

设 short Λ 变量 `u\asymp U`，且只取 proper prime powers `p^k`, `k>=2`。其数量满足
\[
\#\{p^k\in[U,2U):k\ge2\}\ll U^{1/2}N^{o(1)}.
\]
Λ 权重的对数因子并入 `N^o(1)`。

在 good 模数上，由上一节的 ratio 注入，推送后的短向量无碰撞，因此
\[
\|\Gamma_{\rm pp}\|_2^2
\ll H U^{1/2}N^{o(1)}.
\]
对 complementary long variable，Parseval 及固定深度/divisor 系数界给
\[
\|\widehat B\|_2^2\ll qVN^{o(1)}.
\]
删除 nonunits 只会减小此平方范数。

继承 G981 completion
\[
T_q=\frac1{Hq}\langle \Gamma,\,\mathcal K_q\widehat B\rangle
\]
以及 complete Kloosterman matrix operator norm `||K_q||=q`，得到
\[
|T_{q,\rm pp}|
\ll \frac1H
(HU^{1/2})^{1/2}(qV)^{1/2}N^{o(1)}.
\]
利用
\[
UV\asymp P=HQ,\qquad q\asymp Q,
\]
右边化为
\[
\boxed{|T_{q,\rm pp}|\ll qU^{-1/4}N^{o(1)}}.
\]

short Λ 在 surviving Type-II 中满足 `u>R`，故 `U\gg R`。对全部 `q\asymp Q` 正恢复，模数个数 `O(Q)`，于是
\[
\boxed{E_{\rm short\ pp}\ll Q^2R^{-1/4}N^{o(1)}
=NR^{-1/4}N^{o(1)}}.
\]
这里 `h` 已包含在 `Gamma` 的平方范数及原 `1/H` completion 归一化中，没有再漏乘一个 `H`。

### 5.1 sharp family

\[
R=N^{1/6-2\eta}.
\]
要使
\[
NR^{-1/4}\le N^{1-\eta},
\]
等价于
\[
\frac{1/6-2\eta}{4}\ge\eta,
\]
即
\[
\boxed{\eta\le1/36}.
\]
所以 sharp family 的 `1/36` 对 short proper-power 删除正好是临界值；并且它也与 `R>=Z` 的支撑条件一致。

在 `eta=1/36` 时 `R=N^(1/9)`，误差正为
\[
N^{35/36+o(1)}.
\]

### 5.2 taper family

\[
R=N^{1/6-3\eta}.
\]
short proper-power 删除本身只要求
\[
\frac{1/6-3\eta}{4}\ge\eta
\iff \eta\le1/42.
\]
因此任务采用的
\[
\boxed{\eta\le1/60}
\]
当然充分。`1/60` 的更强限制来自 taper 的整体支撑条件
\[
R\ge Z_1
\iff 1/6-3\eta\ge1/12+2\eta
\iff \eta\le1/60,
\]
而不是 proper-power 删除另行造成的新障碍。

在端点 `eta=1/60`，`R=N^(7/60)`，short proper-power 误差为
\[
N^{233/240+o(1)},
\]
而目标允许 `N^(59/60+o(1))=N^(236/240+o(1))`，仍有 `N^{-1/80}` 的幂余量。

## 6. long Λ proper powers 的全规模误差

现在 Λ 在 long 变量 `v\asymp V`，并且取向给
\[
V\ge P^{1/2}.
\]
proper prime powers 的个数为 `V^(1/2)N^o(1)`。这里无需 ratio injectivity，直接对原 `1/H` packet 绝对计数即可：`h` 的 `H` 个量级与 `1/H` 归一化抵消到 `N^o(1)`，short complementary variable 有 `U` 个量级，因此每个 `q`
\[
|T_{q,\rm pp}|
\ll U V^{1/2}N^{o(1)}
=P V^{-1/2}N^{o(1)}.
\]
因 `V>=P^(1/2)`，
\[
|T_{q,\rm pp}|\ll P^{3/4}N^{o(1)}.
\]
恢复全部 `q\asymp Q` 得
\[
\boxed{E_{\rm long\ pp}\ll QP^{3/4}N^{o(1)}}.
\]
又因 `beta<7/12`，
\[
\frac12+\frac{3\beta}{4}<\frac12+\frac7{16}=\frac{15}{16},
\]
所以
\[
\boxed{E_{\rm long\ pp}\le N^{15/16+o(1)}}.
\]
这显然同时小于 sharp family 最坏目标 `N^(35/36+o(1))` 和 taper family 最坏目标 `N^(59/60+o(1))`。

## 7. 所用但未重证的输入

本审计只使用任务包允许继承的以下父级输入，没有把它们重新标记为本题新证明：

- 物理 one-count、固定深度系数分离与恢复总成本至多 `N^o(1)`；
- `h` 的 rapid decay/truncation，可限制到 `0<|h|<=H(log N)^B`，归一化后的总绝对质量为 `N^o(1)`；
- surviving Type-II 支撑：`U<=V`, `UV\asymp P`，两变量均有 buffered/tapered 下界，Λ 因子 `>R`；
- `(uv,q)=1` 的精确 unit restriction；
- G981 的 `1/(Hq)` one-factor completion；
- complete Kloosterman matrix 的 operator norm `q`；
- 固定深度 divisor/Λ 对数权可并入 `N^o(1)`。

本题的 bad-gcd 计数、lifting、prime-power 注入和两种 proper-power 误差恢复均在上述输入之上重新推导。

## 8. 对原问题的实际作用与停止边界

本次审计确认，可以在不损失 Route444 sharp `eta<=1/36` 或 Route445 taper `eta<=1/60` 的目标幂误差的前提下：

- 删除 `(N,q)>N^(1/8)` 的 bad moduli；
- 在剩余 good moduli 上把 short ratio residue collision 提升成真实整数 ratio equality；
- 对 short Λ prime powers 使用真正有效的注入；
- 删除 Λ 的全部 proper prime powers，无论 Λ 在 short 还是 long 方向。

因此 surviving Λ factor 可以诚实地限制为 genuine primes。

这一步只清理异常算术支撑，不解决剩余 prime-versus-complementary-coefficient 的 reciprocal covariance。完整 complete-operator 范数在 genuine-prime 主项上仍可恢复到 `N^(1+o(1))`；本次结果不能被解读为 Goldbach 主障碍已闭合。
