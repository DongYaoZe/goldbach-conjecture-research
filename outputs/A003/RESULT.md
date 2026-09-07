# A003 — 投影 Möbius 和能否延伸到次幂长度

交付状态：FINAL

数学状态：**CLOSED（在本题规定的固定 `1/2<ρ<1` 范围内成立）**。

## 1. 结论与均匀量词

记 `L=log N`，固定 `A>0`、`C>0`、`1/2<ρ<1`。则存在 `N0=N0(A,C,ρ)`，使得对所有 `N≥N0`、所有正整数 `q≤N^C`、所有

\[
X\ge \exp(L^\rho),
\]

都有

\[
\sup_{\xi\in\mathbb R}
\left|\sum_{\substack{n\le X\\(n,q)=1}}\mu(n)e(\xi n)\right|
\ll_{A,C,\rho} X L^{-A}.
\tag{A003.1}
\]

这里不需要额外假设 `X≤N^C`。所用 Davenport 常数可为无效常数；本结论也只主张相应的存在型 `\ll_{A,C,ρ}`。

更一般地，若 `bq≤N^C`，`G≥exp(L^ρ)`，则一致于 `ξ∈R`，

\[
\left|\sum_{\substack{G<g\le 2G\\(g,bq)=1}}
\mu(g)e(\xi g)\right|
\ll_{A,C,\rho}G L^{-A}.
\tag{A003.2}
\]

若 `w` 是 `(G,2G]` 上的复值 BV 权，并记

\[
\mathcal B(w):=\|w\|_{L^\infty(G,2G]}+\operatorname{Var}_{(G,2G]}(w),
\]

则

\[
\left|\sum_{\substack{G<g\le 2G\\(g,bq)=1}}
\mu(g)w(g)e(\xi g)\right|
\ll_{A,C,\rho}
\mathcal B(w)\,G L^{-A}.
\tag{A003.3}
\]

因此若 `\mathcal B(w)≤L^B`（固定 `B`），想保留最终 `L^{-A}`，只需在无权版本中请求指数 `A+B`；即明确的 BV 乘数就是 `\mathcal B(w)`。

## 2. exact semigroup identity 重新证明

令 `S(q)` 为由 `p|q` 的素数生成的乘法半群，含 `1`。有精确恒等式

\[
\mu(n)1_{(n,q)=1}
=
\sum_{\substack{d\mid n\\d\in S(q)}}\mu(n/d).
\tag{A003.4}
\]

理由可逐 Euler 因子核验。右侧是 `\mu*1_{S(q)}`。若 `p\nmid q`，局部只允许 `d` 的 `p`-指数为 0，故局部因子就是 `\mu(p^a)`；若 `p|q`，则对 `a≥1`

\[
\sum_{j=0}^{a}\mu(p^{a-j})=0,
\]

而 `a=0` 时为 1，所以乘起来恰为左侧。

故

\[
S_q(X,\xi):=
\sum_{\substack{n\le X\\(n,q)=1}}\mu(n)e(\xi n)
=
\sum_{\substack{d\in S(q)\\d\le X}}
\sum_{m\le X/d}\mu(m)e(\xi d m).
\tag{A003.5}
\]

## 3. `d≤sqrt X`：Davenport 的 `log X` 换成 `log N`

唯一外部输入取普通 Davenport：对每个固定 `B>0`，一致于 `θ∈R`，

\[
\left|\sum_{m\le Y}\mu(m)e(\theta m)\right|
\ll_B Y(\log Y)^{-B}.
\tag{A003.6}
\]

对 `d≤sqrt X`，有 `Y=X/d≥sqrt X`，于是

\[
\log Y\ge \tfrac12\log X\ge \tfrac12 L^\rho.
\]

因此 Davenport 给出

\[
\sum_{m\le X/d}\mu(m)e(\xi d m)
\ll_B {X\over d}L^{-\rho B}.
\]

另一方面

\[
\sum_{d\in S(q)}{1\over d}
=
\prod_{p\mid q}(1-p^{-1})^{-1}
\ll_C L.
\tag{A003.7}
\]

一个完全初等的证明是把素数在 `p≤L` 与 `p>L` 分开。前者的乘积不超过

\[
\prod_{2\le m\le \lfloor L\rfloor}(1-m^{-1})^{-1}\asymp L;
\]

后者的个数至多 `log q/log L≤CL/log L`，且每个对数因子为 `O(1/L)`，故总共只贡献 `exp(O_C(1/log L))`。

所以小 `d` 部分

\[
\ll_{B,C} X L^{1-\rho B}.
\]

给定最终 `A`，取例如

\[
B>{A+1\over \rho}
\]

即可得到 `O_{A,C,ρ}(XL^{-A})`。这就是 Davenport 中 `log X` 换成 `log N` 时的全部代价；因为 Davenport 允许任意固定 `B`，没有障碍。

## 4. `d>sqrt X`：显式保留 `exp(O_C(sqrt(log N)))`

不用 Davenport，直接按长度估计：

\[
\sum_{\substack{d\in S(q)\\d>\sqrt X}}{1\over d}
\le
X^{-1/4}
\sum_{d\in S(q)}d^{-1/2}
=
X^{-1/4}\prod_{p\mid q}(1-p^{-1/2})^{-1}.
\tag{A003.8}
\]

按任务要求保留粗 Euler-product 损失。仍把素数在 `p≤L` 与 `p>L` 分开：

- `p≤L`：`-log(1-p^{-1/2})=O(p^{-1/2})`，甚至用所有整数粗略支配就有总对数 `O(sqrt L)`；
- `p>L`：这样的素因子至多 `CL/log L` 个，而每个对数因子为 `O(L^{-1/2})`，总对数 `O_C(sqrt L/log L)`。

故

\[
\prod_{p\mid q}(1-p^{-1/2})^{-1}
\le \exp(O_C(\sqrt L)).
\tag{A003.9}
\]

于是大 `d` 尾项最多

\[
X\sum_{\substack{d\in S(q)\\d>\sqrt X}}{1\over d}
\ll X^{3/4}\exp(O_C(\sqrt L)).
\tag{A003.10}
\]

相对于目标 `XL^{-A}`，所需正是

\[
X^{-1/4}\exp(O_C(\sqrt L))L^A=o(1).
\]

当 `X≥exp(L^ρ)` 时，其对数上界为

\[
-\tfrac14L^\rho+O_C(L^{1/2})+A\log L\to-\infty
\]

因为 `ρ>1/2`。因此尾项确实小于任意固定对数次幂，且这一步正是本题长度阈值的决定处。

注意：若只保留这里规定的粗损失 `exp(O_C(sqrt L))`，同一证明在端点 `ρ=1/2` **不能**推出所需的任意对数节省，因为主负指数与 Euler-product 粗损失同阶。任务明确不追求该端点，故不构成当前障碍。

## 5. 区间与 BV 权

将 (A003.1) 中的前缀和记为 `F_Q(T,ξ)`，其中 `Q=bq≤N^C`。对 `G≤t≤2G`，因 `G≥exp(L^ρ)`，(A003.1) 同时适用于 `T=t` 和 `T=G`，故

\[
\sup_{G\le t\le2G}
\left|\sum_{\substack{G<g\le t\\(g,Q)=1}}\mu(g)e(\xi g)\right|
\ll G L^{-A}.
\]

取 `t=2G` 得 (A003.2)。再用 Abel/partial summation（BV 的 Stieltjes 形式）得到

\[
\left|\sum a_g w(g)\right|
\le
\sup_{G\le t\le2G}\left|\sum_{G<g\le t}a_g\right|
\bigl(\|w\|_\infty+\operatorname{Var}(w)\bigr),
\]

即 (A003.3)。

## 6. 所用且未重证的输入

只使用普通 Davenport 1937 加性 Möbius 估计 (A003.6)，即对每个任意固定对数指数都对频率一致。`BUFFER.md` §10 给出的 Tao 2021 research note 链接明确回顾了这一形式。除此之外，semigroup projector、两段 `d` 估计、Euler-product 损失、区间化和 BV 权均在上面重做。

## 7. 对原问题的实际作用与停止边界

`BUFFER.md` §10 中原先只写到 `X≥N^δ` 的投影 Möbius 引理，可以无条件加强为：任取固定 `ρ>1/2`，只要

\[
X\ge \exp((\log N)^\rho),
\]

就仍有对 `q≤N^C`（以及 `bq≤N^C`）一致的任意 `log N` 次幂节省；普通区间与 polylog-BV 权版本也成立。

这只是**抽象投影 Möbius 加性引理**的长度改进。它没有控制 `BUFFER.md` 所强调仍为 OPEN 的 coupled reciprocal covariance，也不能自动把任何实际物理 `W`、`g`-cell 或 Route445 组件声明为已处理。端点 `ρ=1/2` 亦未在本题中闭合。
