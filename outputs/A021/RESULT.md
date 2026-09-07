交付状态：FINAL

数学状态：PASS（仅限 A021 的局部审计范围）。两次冻结的符号、确定性 `|A_d|` 计数以及全包误差量级均闭合；未发现 SOURCE_TRANSFER §2、§6 在本题范围内的漏号或漏项。此 PASS 不代表 Route443 全部输入已核验，更不代表哥德巴赫猜想已证明。

# A021 — 移动筛截止的符号与计数误差

## 1. 确定性 `|A_d| <= x/d+1`

按本题 box 定义，取满足

\[
r,q\ \text{prime},\qquad r\le q,\qquad x\le rq<2x,\qquad rq<N
\]

的正 box，并令多重集

\[
\mathcal A=\{N-rq\}.
\]

这里有四个需要显式处理的点。

1. **负数与零。** 由于严格条件 `rq<N`，每个 `N-rq` 都是正整数；`rq=N` 的零端点被排除。因此本题的 `A_d` 不涉及对负数取整除，也没有零被所有 `d` 整除造成的异常。
2. **端点。** 令
   \[
   I=[x,2x)\cap(-\infty,N).
   \]
   这是一个长度至多 `x` 的半开区间。无论 `N` 截断是否落在 box 内，都不会增大长度。
3. **平方。** 若 `rq=p^2`，条件 `r<=q` 只给出 `(p,p)` 一次。
4. **multiplicity。** 若两对允许的素数 `(r,q)`、`(r',q')` 满足 `rq=r'q'`，素数唯一分解再结合 `r<=q` 给出 `(r,q)=(r',q')`。故 `(r,q)->rq` 注入；再经 `rq->N-rq` 仍注入。于是该 multiset 在此单 box 中实际没有由交换因子造成的重复重数。

对任意正整数 `d`，若 `a=N-rq in A_d`，则

\[
rq\equiv N\pmod d.
\]

因此 `A_d` 注入到区间 `I` 内的单个同余类 `m=N (mod d)`。若其中有 `k>=1` 个整数 `m_1<...<m_k`，则

\[
(k-1)d\le m_k-m_1 < |I|\le x,
\]

故

\[
|\mathcal A_d|=k\le x/d+1.
\]

若同余类为空则更显然。这个估计完全是确定性的，不使用素数分布或筛余项估计。SOURCE_TRANSFER 中写成 `<< x/d+1` 是安全的；实际上在本 box 下可直接取上述显式形式。

## 2. 第一次 Buchstab 与 `E1` 的准确符号

记 `S(B,y)` 为避开 `P_N(y)` 中素因子的筛计数。对第一素数 packet 的下端点 `L0<=ell`，Buchstab 恒等式给出

\[
S(\mathcal A_\ell,L_0)
=
S(\mathcal A_\ell,\ell)
+
\sum_{L_0\le p<\ell,\ p\nmid N}S(\mathcal A_{\ell p},p).
\]

故定义

\[
E_1(\ell):=
\sum_{L_0\le p<\ell,\ p\nmid N}S(\mathcal A_{\ell p},p)\ge0
\]

以后，精确地有

\[
-S(\mathcal A_\ell,\ell)
=
-S(\mathcal A_\ell,L_0)+E_1(\ell).
\]

所以如果全局坏项中出现 `-S(A_ell,ell)` 并要做**上界**，`E1` 是正误差，不能无声删除；它必须保留并估计。这与父级 §2 的方向一致。

再取 `z<L0`，第二个标准 Buchstab 展开为

\[
S(\mathcal A_\ell,L_0)
=
S(\mathcal A_\ell,z)
-
\sum_{z\le p<L_0,\ p\nmid N}S(\mathcal A_{\ell p},p).
\]

因此对 `S(A_ell,L0)` 做下界时，初始项需要下界，而每个被减去的第二项需要上界；方向没有反转错误。

## 3. 第二次冻结与 `E2` 的准确符号

固定一个第二素数 packet `Y0<=p<Y1<=L0`。再用 Buchstab：

\[
S(\mathcal A_{\ell p},Y_0)
=
S(\mathcal A_{\ell p},p)
+
\sum_{Y_0\le t<p,\ t\nmid N}S(\mathcal A_{\ell pt},t).
\]

令

\[
E_2(\ell,p):=
\sum_{Y_0\le t<p,\ t\nmid N}S(\mathcal A_{\ell pt},t)\ge0.
\]

则

\[
S(\mathcal A_{\ell p},p)
=
S(\mathcal A_{\ell p},Y_0)-E_2(\ell,p).
\]

代回第一层展开可见

\[
S(\mathcal A_\ell,L_0)
=
S(\mathcal A_\ell,z)
-
\sum S(\mathcal A_{\ell p},Y_0)
+
\sum E_2(\ell,p).
\]

所以做 `S(A_ell,L0)` 的下界时，丢掉 `+E2` 是安全的，但会把下界削弱 `E2` 的量。等价地，在全局负号下，精确式为

\[
-S(\mathcal A_\ell,L_0)
=
-S(\mathcal A_\ell,z)
+
\sum S(\mathcal A_{\ell p},Y_0)
-
\sum E_2(\ell,p),
\]

故做上界时可以丢掉负项 `-E2`，代价是上界被放宽至多 `sum E2`。

这点值得明确：**`E2` 在全局精确上界表达式中的符号是负号，不应再被当成一个必须额外加上的正校正项；所谓 “E2 的代价” 是丢弃这个有利负项后造成的上界损失。** 父级 §2 的文字“freezing only weakens the useful lower bound by E2”与此完全一致。

把两次冻结合在一起，精确符号骨架是

\[
-S(\mathcal A_\ell,\ell)
=
-S(\mathcal A_\ell,z)
+
\sum S(\mathcal A_{\ell p},Y_0)
+E_1(\ell)
-
\sum E_2(\ell,p),
\]

其中各 `Y0` 按第二素数所在 packet 选择。故安全上界可保留 `+E1`、删除 `-E2`。

## 4. `E1` 的全包求和

按任务要求记 packet 相对宽度

\[
\kappa=(\log x)^{-B}.
\]

不要与路线中其他 `eta` 参数混用。

在一个 dyadic 第一素数尺度 `ell,p ~ L` 内，用相对宽度 `kappa` 分成 `O(kappa^{-1})` 个 packet。每个 packet 中参与近对角 `L0<=p<ell` 的有序整数对至多

\[
O((\kappa L)^2),
\]

这里忽略素数条件和 `p\nmid N` 只会扩大计数。由于 `ell p ~ L^2`，由第 1 节确定性界

\[
S(\mathcal A_{\ell p},p)
\le |\mathcal A_{\ell p}|
\ll x/L^2+1.
\]

故单 packet

\[
\sum E_1
\ll
(\kappa L)^2(x/L^2+1)
\ll \kappa^2x+\kappa^2L^2.
\]

乘 `O(kappa^{-1})` 个 packet 得

\[
\boxed{\sum E_1\ll \kappa x+\kappa L^2.}
\]

由于所有相关 cutoff 尺度都是固定正幂，`kappa L -> infinity`，把 `O(kappa L+1)` 简写成 `O(kappa L)` 不会产生额外主量级；若保留这些 `+1`，所得低阶项同样被下面的幂次余量吸收。

## 5. `E2` 的全包求和

固定 dyadic 第一素数尺度 `ell~L` 与第二素数尺度 `p,t~Y`。把 `Y` 尺度分成 `O(kappa^{-1})` 个相对宽度 `kappa` 的 packet。

每个第二 packet 中满足 `Y0<=t<p<Y1` 的 `(p,t)` 对有

\[
O((\kappa Y)^2)
\]

个。对整个 `ell~L` 尺度，粗略有 `O(L)` 个 `ell` 候选。由确定性界

\[
S(\mathcal A_{\ell pt},t)
\le |\mathcal A_{\ell pt}|
\ll x/(LY^2)+1.
\]

所以单个第二 packet 的总贡献至多

\[
O\!\left(L(\kappa Y)^2\left(\frac{x}{LY^2}+1\right)\right)
=
O(\kappa^2x+\kappa^2LY^2).
\]

再乘 `O(kappa^{-1})` 个第二 packet：

\[
\boxed{\sum E_2\ll \kappa x+\kappa LY^2.}
\]

若 `ell` 同时已经限制在一个第一 packet 内，则这个估计只会更小；上述写法直接覆盖整个 dyadic `L` 尺度，因此不会遗漏另一个 `kappa^{-1}` 因子。

## 6. 幂次范围与储备

本题所给 strip 为

\[
s\le 7/50,\qquad v<s,
\]

且 `L=x^{s+o(1)}`, `Y=x^{v+o(1)}`。于是

\[
L^2\le x^{2(7/50)+o(1)}=x^{7/25+o(1)},
\]

以及

\[
LY^2=x^{s+2v+o(1)}\le x^{3s+o(1)}\le x^{21/50+o(1)}.
\]

因此

\[
\sum E_1
\ll
x(\log x)^{-B}
+
 x^{7/25+o(1)}(\log x)^{-B},
\]

\[
\sum E_2
\ll
x(\log x)^{-B}
+
 x^{21/50+o(1)}(\log x)^{-B}.
\]

两个由确定性 `+1` 产生的项相对 `x` 分别有固定幂次储备

\[
1-7/25=18/25,
\qquad
1-21/50=29/50.
\]

所以最坏也有 `29/50` 的固定正幂余量，足够吸收任意固定次幂的对数分包/范围计数。

需要避免一个过强表述：主导误差 `kappa x=x(log x)^{-B}` 本身只有**对数节省**，不是固定幂次节省。父级 §6 所需的是可任意预先选择的固定对数节省；若外围还有 `(log x)^C` 个 range/material 标签，只需在最终所需误差指数确定后取 `B>C+A`，便得到 `O(x(log x)^{-A})`。固定幂次储备专门保证 `kappa L^2` 与 `kappa LY^2` 这些 `+1` 计数项远小于该尺度，不会成为瓶颈。

## 7. 结论与对父问题的实际作用

A021 范围内没有发现需要修补的符号或计数错误：

- `|A_d|<=x/d+1` 在该正 box、半开端点、`rq<N`、`r<=q` 以及平方情形下均严格成立；
- 第一次冻结的 `E1>=0` 必须保留在全局上界；
- 第二次冻结的 `E2>=0` 在 `S(A_ell,L0)` 中是有利正项、在全局负号下是有利负项，删除它是安全但会损失至多 `sum E2`；
- 全包误差确为 `O(kappa x+kappa L^2)` 与 `O(kappa x+kappa LY^2)`；
- 在 `s<=7/50, v<s` 上，非谐波的 `+1` 部分有至少 `29/50` 的固定幂次余量，而 `kappa x` 可通过选大固定 `B` 提供任意所需固定对数节省。

因此，SOURCE_TRANSFER §2 与 §6 中关于移动筛截止的局部冻结机制可在后续父级合成中继续使用。本审计没有重建分布定理、源定理、主项常数、`lambda` 损失或最终系数证书；这些不属于 A021 的范围。

## 未重证输入

- Buchstab 恒等式及筛计数 `S(B,y)` 的标准非负性。
- SOURCE_TRANSFER §2、§6 给出的 box/packet 设定与 strip `s<=7/50, v<s`。
- 相关 cutoff 为固定正幂尺度（§6 明示 cutoff exponent 至少 `1/20`），仅用于把 `kappa L+1`、`kappa Y+1` 的离散端点项吸收到同一渐近量级。

本题无未闭合卡点。
