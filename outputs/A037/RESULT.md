# A037 — 共享 giant prime 的跨模数相关

交付状态：FINAL

数学状态：**PROVED（共享同一 giant prime 的整个二次相关类闭合）**。

在 A016 的 fixed-target、fixed normalized atom 上，令
\[
P=N^\beta,\qquad Q=N^{1/2},\qquad H=P/Q,
\qquad \beta\in K\Subset(9/16,7/12).
\]
沿 G923 的真实 physical one-count 写
\[
q=r\pi\asymp Q,
\qquad R:=H^2=N^{2\beta-1},
\qquad r\asymp R,
\qquad \pi\asymp Q/R=N^{3/2-2\beta},
\]
其中 \(\pi\) 是唯一 giant prime，且 \(\pi>r\) 一个固定幂，故 \((r,\pi)=1\) 且 \((r,\pi)\mapsto q\) 保持一次计数。

本题结论比“只控制共振”更强：**所有满足 \(q_1=r_1\pi,q_2=r_2\pi\) 且共享同一个 physical giant prime \(\pi\) 的 ordered pairs，不论共振、非共振、是否有 residual target-gcd，合起来只贡献**
\[
\boxed{
|\mathcal C_{\rm shared\;\pi}|
\ll_K P^2H^3N^{o(1)}
=N H^5N^{o(1)}.
}
\tag{1}
\]
这已经满足 A016 successor threshold，甚至可统一取 \(\theta=1\)：
\[
\boxed{
|\mathcal C_{\rm shared\;\pi}|
\ll_K PN H^{-2}N^{o(1)}.
}
\tag{2}
\]
确切地，(1)/(2) 的幂比为
\[
\frac{P^2H^3}{PNH^{-2}}
=\frac{PH^5}{N}
=\frac{H^6}{Q}
=N^{6\beta-7/2},
\]
而 \(\sup K<7/12\)，故指数在固定紧集上严格为负。

因此 A016 的 off-diagonal 剩余问题中，**共享 giant prime 类可以整体删除；真正剩余的跨模数核必须至少来自不同 giant primes**。以下把 lcm、共振、非共振和 target-gcd 全部显式写出，并给出 (1) 的真实权重证明。

## 1. A016 的精确二次核

A016 在 hard variable 上只做一次 weighted Cauchy。记
\[
a_{q,h}=c_h b_{q,h}(N),
\]
其中 \(b_{q,h}\) 是真实 physical one-count 后的 joint \((q,h)\) 权重，保留 residual Möbius、Poisson/local/gcd/one-count 等数据。其相关核为
\[
K_N(q_1,h_1;q_2,h_2)
=
\sum_{\substack{n\in I_P\\(n,[q_1,q_2])=1}}
\Lambda(n)
 e_{[q_1,q_2]}
 \!\left(A_N\overline n\right),
\tag{3}
\]
其中
\[
A_N
=N\left(h_1\frac{[q_1,q_2]}{q_1}
-h_2\frac{[q_1,q_2]}{q_2}\right).
\tag{4}
\]
始终有平凡但足够的
\[
|K_N|\le \sum_{n\in I_P}\Lambda(n)
\ll P N^{o(1)}.
\tag{5}
\]
A016 还给出真实 atom 的平方权重预算
\[
\boxed{
B_2:=\sum_{q,h}|a_{q,h}|^2
\ll HQ\,N^{o(1)}=P N^{o(1)}.
}
\tag{6}
\]
本题不把任何真实权重替换成无符号模型；最终整类估计只用 (6) 和每个 giant-prime fiber 的物理状态数。

## 2. 共享 \(\pi\) 的精确 gcd/lcm

固定同一个 physical giant prime \(\pi\)，写
\[
q_1=r_1\pi,\qquad q_2=r_2\pi.
\]
令
\[
g=(r_1,r_2),\qquad r_1=ga,\qquad r_2=gb,
\qquad (a,b)=1.
\tag{7}
\]
由于 \(\pi>r_i\)，有 \(\pi\nmid r_1r_2\)。所以
\[
(q_1,q_2)=\pi g,
\qquad
[q_1,q_2]=\pi gab
=\pi\frac{r_1r_2}{g}.
\tag{8}
\]
并且
\[
\frac{[q_1,q_2]}{q_1}=b,
\qquad
\frac{[q_1,q_2]}{q_2}=a.
\]
于是 numerator 完全化简为
\[
\boxed{
A_N=N(h_1b-h_2a).
}
\tag{9}
\]
因此共享 giant-prime kernel 的精确形式是
\[
\boxed{
K_{\pi}(r_1,h_1;r_2,h_2)
=
\sum_{\substack{n\in I_P\\(n,\pi gab)=1}}
\Lambda(n)
 e_{\pi gab}
 \!\left(N(h_1b-h_2a)\overline n\right).
}
\tag{10}
\]
没有丢掉 \(N\)、\(h_i\)、residual gcd 或单位条件。

## 3. target-gcd 与共振的精确条件

令
\[
\ell=\pi gab,
\qquad d_N=(N,\ell),
\qquad \ell_N=\ell/d_N.
\]
A016 的 reciprocal phase 在所有单位 \(n\) 上恒为 1，当且仅当
\[
\ell\mid N(h_1b-h_2a).
\]
等价地，
\[
\boxed{
\ell_N\mid h_1b-h_2a.
}
\tag{11}
\]
这是包含全部 target-gcd 的精确 resonance 条件。

### 3.1 good giant target-gcd：\(\pi\nmid N\)

此时 \(\pi\mid \ell_N\)，所以任何 resonance 必须满足
\[
\pi\mid h_1b-h_2a.
\tag{12}
\]
但 material block 中 \(|h_i|\ll HN^{o(1)}\)，而 \(a,b\ll R/g\)，故
\[
|h_1b-h_2a|
\ll \frac{HR}{g}N^{o(1)}.
\tag{13}
\]
另一方面
\[
\frac{HR}{\pi}
\asymp \frac{HR^2}{Q}
=\frac{H^5}{Q}
=N^{5\beta-3}.
\tag{14}
\]
在 \(K\Subset(9/16,7/12)\) 上有 \(5\beta-3\le-1/12-c_K\)（在闭端点 \(7/12\) 恰为 \(-1/12\)），所以对充分大 \(N\)，(13) 严格小于 \(\pi\)。于是 (12) 强制
\[
\boxed{
h_1b=h_2a,
\quad\text{等价于}\quad
h_1r_2=h_2r_1.
}
\tag{15}
\]
一旦 (15) 成立，(9) 中 \(A_N=0\)，故 residual target-gcd 无论多大都不再产生额外条件：good-\(\pi\) resonance **恰好**就是这条整数比例对角线。

### 3.2 bad giant target-gcd：\(\pi\mid N\)

此时 giant factor 可能从 reduced resonance modulus \(\ell_N\) 中消失，不能再由 (12) 强迫 (15)。但这整族无需进一步解析。

因为
\[
\pi\asymp N^{3/2-2\beta},
\]
而 \(3/2-2\beta\) 在固定紧集上保持正数（本区间甚至介于约 \(1/3\) 与 \(3/8\)），所以一个固定整数 \(N\) 在该尺度能拥有的 prime divisors 数为
\[
\#\{\pi\asymp Q/R:\pi\mid N\}
\le \frac{\log N}{\log(Q/R)}
=O_K(1).
\tag{16}
\]
每个这样的 \(\pi\) 只有 \(O(HR N^{o(1)})=O(H^3N^{o(1)})\) 个 \((r,h)\) 物理状态；把其所有 ordered pairs 连同所有 resonance/nonresonance 一起用 (5) 平凡估计，得到
\[
\mathcal C_{\pi\mid N}
\ll P(HR)^2N^{o(1)}
=P H^6N^{o(1)},
\tag{17}
\]
远小于所需预算。因此 target-gcd 中最危险的“\(N\) 吃掉 giant prime”情形已完整剥离并固定幂无害。

## 4. good-\(\pi\) 共振子类本身只有 diagonal 量级

在 \(\pi\nmid N\) 时，共振由 (15) 精确描述。对一个固定 \(\pi\)，满足
\[
h_1r_2=h_2r_1,
\qquad |h_i|\asymp H,\quad r_i\asymp R
\]
的 ordered quadruples 数是标准 multiplicative-ratio energy：
\[
\ll HR\log(2\min(H,R))
\ll HR N^{o(1)}.
\tag{18}
\]
证明可写成把 \(h/r\) 约成互素比 \(u/v\)，再对共同倍数求平方重数；与 G981 §5.4 的 elementary ratio-energy lemma 相同。

共享 giant primes 的总个数至多 \(O((Q/R)N^{o(1)})\)，故全部 good-\(\pi\) resonant pairs 总数
\[
\ll \frac QR\,HR\,N^{o(1)}
=QH N^{o(1)}
=P N^{o(1)}.
\tag{19}
\]
fixed normalized atom 的单个系数为 \(N^{o(1)}\)，而 resonant kernel 由 (5) 为 \(O(PN^{o(1)})\)。因此
\[
\boxed{
|\mathcal C_{\rm shared,res}|
\ll P^2N^{o(1)}.
}
\tag{20}
\]
这和 A016 的字面 diagonal 预算同阶，远低于 successor threshold。故 off-diagonal resonance 在共享 giant-prime 类中不是障碍。

## 5. good-\(\pi\) 非共振核：精确 CRT 结构

若 \(\pi\nmid N\) 且不满足 (15)，令
\[
s=h_1b-h_2a\ne0.
\]
由 (13)–(14)，有 \(0<|s|<\pi\)，故
\[
\pi\nmid Ns.
\tag{21}
\]
再令
\[
L=gab=[r_1,r_2],
\qquad (\pi,L)=1.
\]
则 (10) 可 CRT 分解为
\[
 e_{\pi L}(Ns\bar n)
=
 e_\pi\!\left(Ns\,\overline L\,\bar n\right)
 e_L\!\left(Ns\,\overline\pi\,\bar n\right).
\tag{22}
\]
因此 good-\(\pi\) nonresonant pair 的 giant-prime component 确实是一个**非主** reciprocal phase modulo \(\pi\)。residual component 可以含任意 \((N,L)\) 或 \((s,L)\)，这些 gcd 均保留在第二因子中。

若要逐核求 cancellation，(22) 是正确 successor interface；它会导向带 residual congruence/character 的 prime reciprocal sum。但本题不需要调用任何新 reciprocal-prime theorem，因为整个共享 \(\pi\) family 已可由物理 fiber 稀疏性一次性压掉。

## 6. 整个共享 \(\pi\) 类的真实权重估计

对每个 physical giant prime \(\pi\)，定义 fiber
\[
\mathscr S_\pi
=\{(r,h):r\pi\in\mathcal Q_{\rm phys},\ h\in\mathcal H\}.
\]
由真实 one-count、\(r\asymp R\) 和 material \(h\)-block，
\[
\boxed{
\#\mathscr S_\pi\ll HR\,N^{o(1)}=H^3N^{o(1)}.
}
\tag{23}
\]
共享 giant-prime 二次型（可包含 diagonal；删去 diagonal 只会减小下面的绝对值上界）为
\[
\mathcal C_{\rm shared\;\pi}
=
\sum_\pi
\sum_{(r_1,h_1),(r_2,h_2)\in\mathscr S_\pi}
 a_{r_1\pi,h_1}\overline{a_{r_2\pi,h_2}}
 K_\pi(r_1,h_1;r_2,h_2).
\tag{24}
\]
用 (5)，
\[
|\mathcal C_{\rm shared\;\pi}|
\ll P N^{o(1)}
\sum_\pi
\left(
\sum_{(r,h)\in\mathscr S_\pi}|a_{r\pi,h}|
\right)^2.
\tag{25}
\]
对每个 fiber 用 Cauchy，并保持真实权重：
\[
\left(\sum_{\mathscr S_\pi}|a|\right)^2
\le
\#\mathscr S_\pi
\sum_{\mathscr S_\pi}|a|^2
\ll HRN^{o(1)}
\sum_{\mathscr S_\pi}|a|^2.
\tag{26}
\]
对 \(\pi\) 求和，由 giant-prime 唯一性每个 physical \((q,h)\) 只出现一次，再用 A016 的 (6)：
\[
\sum_\pi\sum_{\mathscr S_\pi}|a|^2
=B_2
\ll P N^{o(1)}.
\tag{27}
\]
于是
\[
|\mathcal C_{\rm shared\;\pi}|
\ll P\cdot HR\cdot P\,N^{o(1)}
=P^2H^3N^{o(1)},
\]
即 (1)。

这个证明的重要点是：

1. 没有对 \(q\) 先正化后重新虚构一个独立模数族；fiber 来自真实 \((r,\pi)\) one-count。
2. 没有假设 residual Möbius 或 Poisson 权重提供额外 cancellation；只用了 A016 已审过的真实 \(B_2\) 预算。
3. 没有假设 nonresonant reciprocal phase 有任何 pointwise saving；核完全用平凡界。
4. 所有 target-gcd 已允许存在，因此 (1) 自动覆盖 residual gcd 大、\(\pi\mid N\) 等情况；§3 只是把 resonance 几何额外辨认清楚。

## 7. 与 A016 所需阈值的比较

A016 若要得到最终
\[
|T|\ll NH^{-\theta}N^{o(1)},
\]
给出的 sufficient off-diagonal quadratic threshold 是
\[
|\mathcal O_N|
\ll PN H^{-2\theta}N^{o(1)}.
\tag{28}
\]
对共享 giant-prime 类取 \(\theta=1\)，由 (1)
\[
\frac{P^2H^3}{PNH^{-2}}
=
N^{6\beta-7/2}.
\tag{29}
\]
若 \(\beta\le\beta_+<7/12\)，则
\[
6\beta-\frac72
\le -6\left(\frac7{12}-\beta_+\right)<0.
\]
所以
\[
\boxed{
\mathcal C_{\rm shared\;\pi}
\text{ satisfies the A016 successor budget with }\theta=1
\text{ uniformly on every }K\Subset(9/16,7/12).
}
\tag{30}
\]
若把该正的 same-\(\pi\) block单独换算成 A016 Cauchy ledger，其平方根尺度为
\[
\left(\frac{P}{H^2}\,P^2H^3\right)^{1/2}
=P^{3/2}H^{1/2}
=N^{2\beta-1/4+o(1)},
\tag{31}
\]
在 hostile 顶端趋近 \(N^{11/12+o(1)}\)，且在固定紧集上严格更小；这与 (30) 一致。

## 8. 依赖与未使用的输入

本题正向使用：

- **A016**：保留 joint \((q,h)\) 符号的一次 weighted Cauchy、核 (3)–(4)、真实 atom 的 \(B_2\ll P N^{o(1)}\) 预算及 successor threshold。
- **G923**：physical \(q=r\pi\) one-count、唯一 giant prime、\(R=H^2\)、\(\pi\asymp Q/R\) 的尺度与 \(\pi>r\) 固定幂。
- **G981**：作为一致性检查，使用其 material \(h\) 数量/ratio-energy 的同一尺度纪律；没有调用其 neutral Kloosterman operator 作为本题估计。

本题没有使用 A005 的射线 BV、A006 的条件拼接、A007 未完全核验的 Graham 原文、A012 的短区间升级，也没有把 additive uniformity 转成 reciprocal uniformity。Route445 taper 参数只作为当前父级环境保留，不参与本题的稀疏性估计。

## 9. 对主问题的实际作用与剩余核

本题完全关闭 A016 二次相关中的
\[
\boxed{
\pi_1=\pi_2
}
\]
类，包括：

- 字面 diagonal；
- \(q_1\ne q_2\) 但共享 giant prime 的 off-diagonal resonance；
- good target-gcd 的所有 nonresonant pairs；
- \(\pi\mid N\) 的 bad giant target-gcd；
- 任意 residual target-gcd。

因此后继 cross-modulus covariance 无需再花解析火力处理 shared-\(\pi\) 类。A016 的真正未闭合部分可收缩到
\[
\boxed{
\pi_1\ne\pi_2
}
\]
的跨 giant-prime pairs，并继续保留真实 \(r_i,h_i,N\) 权重与其 lcm resonance。

这只关闭一个明确的 off-diagonal 大类；它不证明其余跨 giant-prime covariance，更不证明 U1 或 binary Goldbach。
