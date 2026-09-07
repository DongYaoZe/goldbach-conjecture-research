# A025 — 重建真实 (h,u) 射线权重并接入最低层

交付状态：FINAL

数学状态：**PROVED for the real lowest-cell ray factorization on one normalized physical atom; A006 cell attachment PROVED conditional only on its standard Davenport input; full positively restored unrestricted layer remains OPEN.**

## 1. 结论先行

本题把 A006 最重要的“真实权重接口”从假设推进成了一个可直接使用的公式级结论。

在 G981 的 pre-Irving hard-Vaughan / ratio packet 上，固定

- 一个 physical modulus `q~Q=N^(1/2)`；
- 一个 complementary hard factor `v`；
- 一个 equality / Vaughan / smooth-Stieltjes atom；
- 一条约分射线
  \[
  h=ag,\qquad u=bg,\qquad (a,b)=1,
  \]
  其中 `u` 落在最低 short-`c` cell `Z0<u<=2Z0`；

则真实 signed ray coefficient 可以写成

\[
\boxed{
\mathcal C_{q,v,a,b}\,
 e_q(Na\bar b\bar v)\,
 \frac{\mu(b)}D
 \sum_{g\in I\atop (g,bq)=1}
 \mu(g)\log(bg/Z_0)\,\Psi_{q,v,a,b}(g),
}
\tag{A025.1}
\]

其中若 `b` 非平方自由或 `(bv,q)>1`，整条射线为零；否则：

1. `\mathcal C_{q,v,a,b}` 对 ray variable `g` 是常数，承载 fixed physical one-count、residual sign、fixed target-gcd state 以及固定 complementary-variable 数据；
2. **唯一剩下的移动离散算术 selector 是**
   \[
   \boxed{(g,bq)=1};
   \tag{A025.2}
   \]
3. `\Psi` 是真实 Poisson transform 与 normalized smooth/projective localizer 的乘积，不是抽象任意权；在每个 dyadic `g` block 上
   \[
   \boxed{
   \|\Psi\|_\infty+\operatorname{Var}(\Psi)\ll 1,
   }
   \tag{A025.3}
   \]
   常数依赖固定 smooth implementation / compact cell，但不含 `log N` 次幂；即 A006 的 ray-BV 参数可以取
   \[
   \boxed{B=0.}
   \tag{A025.4}
   \]
4. 若把最低 taper 的连续因子一起并入权重，则
   \[
   \left\|\frac{\log(bg/Z_0)}D\Psi(g)\right\|_{BV}
   \ll \frac1D\asymp_\eta \frac1{\log N}.
   \tag{A025.5}
   \]

因此 A005 的“固定 `h` 的另一条射线”确实不能直接用于本题，但目标射线反而更好：**当 `h=ag` 随 ray variable 一起移动时，真实 Poisson decay 把 G857 的 polynomial-in-`h/H` smooth derivative growth 吃掉，得到 uniform BV。**

还有一个重要纠偏：A001/A005 出于审计安全把 Irving 的 numerator-gcd states `u_I,v_I` 当成可能的 physical `g`-selectors。追到 G815 §2.4 后可确认这些是 **inside Irving's proof** 的 fixed-numerator support-removal states，不是 G981 在调用 Irving 以前的 literal physical coefficient。把它们反向塞进 G981 的 `b_{q,h}` 会制造不存在的 ray selector。本题不这样做。

---

## 2. 从原始 Poisson 到真实 ray weight

### 2.1 原始 Poisson 系数

G864 直接从 Route125 的原始 progression 重建：在一个固定 target-gcd block 上，写旧变量

\[
d=(a_0^{\rm old},m^{\rm old}),\qquad
 a^{\rm old}=d a_1,\quad m^{\rm old}=d m_1,\quad N=dN_1,
\]

则 `d|N`，并有

\[
f\equiv N_1\overline{m_1}\pmod{a_1}.
\]

对固定 smooth `f` cell，Poisson 精确给

\[
\frac F{a_1}
\sum_h \widehat W(hF/a_1)
 e\!\left(\frac{hN_1\overline{m_1}}{a_1}\right).
\tag{A025.6}
\]

令

\[
H_{a_1}=a_1/F,
\]

则真实 Poisson envelope 是

\[
\boxed{c_h^{\rm Pois}=\widehat W(h/H_{a_1}).}
\tag{A025.7}
\]

`F/a_1` 是该 cell 的外部 scalar。G583 的 concrete `C^12` implementation 给

\[
|c_h^{\rm Pois}|\ll (1+|h|/H)^{-12}.
\tag{A025.8}
\]

必须区分 envelope 与 Poisson 的 additive phase：后者不能粗暴塞入一个“BV weight”。在 maintained equality chronology 中，它与 reciprocal / Archimedean factors 一起保留到 G923 的 exact additive reciprocity。

### 2.2 G923 后的相位在目标射线上完全冻结

G923 精确得到

\[
e_n(-Nh\bar q)e(Nh/(nq))=e_q(Nh\bar n).
\tag{A025.9}
\]

G981 再对 hard variable 做 Vaughan，写

\[
n=uv.
\]

固定 complementary variable `v`，并令

\[
h=ag,\qquad u=bg.
\]

只要 `(uv,q)=1`，特别是 `(g,q)=1`，就有

\[
Nh\overline{uv}
=Nag\overline{bgv}
\equiv Na\bar b\bar v\pmod q.
\]

故

\[
\boxed{
e_q(Nh\overline{uv})=e_q(Na\bar b\bar v),}
\tag{A025.10}
\]

**与 `g` 完全无关。**

这一步很重要：真实 Poisson phase 没被错误声明为 small-BV，而是先保留在 exact kernel 中，再利用目标 ratio ray 使其成为 scalar。

---

## 3. 最低 short-c 的全部离散因子

TAPER §7 在

\[
Z_0<n\le2Z_0
\]

上给精确公式（充分大 `N` 时 `Z1>2Z0`）

\[
c(n)=\mu(n)\frac{\log(n/Z_0)}D,
\qquad D=\eta\log N.
\tag{A025.11}
\]

代入 `n=bg`。

若 `b` 非 squarefree，则 `mu(bg)=0` 对所有 `g`，整条 ray 消失。

若 `b` squarefree，则

\[
\mu(bg)
=\mu(b)\mu(g)1_{(g,b)=1}.
\tag{A025.12}
\]

同时 hard unit projection `(uv,q)=1` 在固定 `(bv,q)=1` 后只再要求

\[
(g,q)=1.
\]

所以两者精确合并为

\[
\boxed{1_{(g,bq)=1}.}
\tag{A025.13}
\]

没有必要把它伪装成 smooth factor；A006 的 projector 正好处理它。

### 3.1 one-count

G923 在 maintained strip 上有 physical factorization

\[
q=rp,
\]

且 giant prime `p>r` by a fixed power，因此 `(r,p)->q` 保 one-count。固定 `q` 后，这个 selector 要么为 0，要么选出唯一 physical state；`mu(r)` 等 residual sign 也是 `g`-scalar。

所以 one-count 不产生 moving ray selector。

### 3.2 target gcd

这里有两类容易混淆的 gcd，二者都不产生 ray selector。

1. G981 的
   \[
   d_q=(N,q).
   \]
   固定 `q` 后当然固定。对 bad family `d_q>N^(1/8)`，G981 已给
   \[
   \ll N^{\beta+3/8+o(1)}
   \le N^{23/24+o(1)}
   \tag{A025.14}
   \]
   的 fixed-power 删除。good family 中 `d_q` 只把 ratio-collision modulus 降为 `q/d_q`，用于把 congruence lift 成 integer equality；它不筛选 ray variable `g`。

2. 原 Route125 Poisson 前的 gcd block `d=(a^{old},m^{old})|N` 是 G273/G864 的固定 target-gcd layer。固定 block 后同样与 Poisson frequency/ray variable 无关；G583 的完整 gcd ledger 把这些状态以 absolutely summable reciprocal powers 恢复，记作 `B_gcd=0`。

### 3.3 Irving numerator gcd 不是这里的 physical selector

G815 §2.4 明确说明

\[
(\ell,Nh)=u_I,\qquad (m,Nh/u_I)=v_I
\]

是 **Irving fixed-numerator proof 内部**用于移除 coefficient-support coprimality 的层。

G981 的 hard-Vaughan/ratio construction 位于那次 Irving support removal 之前，并且改用完整 Kloosterman operator；因此这些 `u_I,v_I` 不能反向附着到 pre-Irving physical coefficient。它们若被写进 A006 的 ray weight，会人为制造 `g|\ell` 一类不存在于原物理 packet 的 selector。

本题据此把 A001/A005 的这一保守 OPEN 点关闭在 G981 chronology 上。

---

## 4. 连续权的 ray-BV：真实可取 B=0

在一个 fixed normalized atom 上，把除最低 taper 与 exact reciprocal phase以外的连续权写为

\[
\Psi(g)
=\widehat W(ag/H_q)\,
S\!\left(ag/H,\,bg/U;\,q,v,\text{fixed cell data}\right).
\tag{A025.15}
\]

G857/G815 给 normalized smooth/projective factor的 fixed-order derivative envelope

\[
\partial^{\le1}_{\log h,\log u}S
\ll (1+|h|/H)^4
\tag{A025.16}
\]

（concrete G583 normalization 的 pure smooth separation 本身是 `L^0`）。

另一方面 `W` 是 fixed compact `C^12` profile。由 Fourier transform 的普通分部积分，对 `j=0,1` 可取

\[
|\widehat W^{(j)}(x)|\ll_j(1+|x|)^{-11}
\tag{A025.17}
\]

；只需比 (A025.16) 多若干次幂，具体 `11` 不是临界值。于是令 `x=|a|g/H`，

\[
|\Psi(g)|\ll(1+x)^{-7},
\]

且

\[
\left|g\Psi'(g)\right|\ll(1+x)^{-6}.
\tag{A025.18}
\]

在任意 dyadic block `G<g<=2G`，用 `dg/g=d(\log g)`，得到

\[
\operatorname{Var}_{(G,2G]}\Psi
\le\int_G^{2G}|\Psi'(t)|dt
\ll1.
\tag{A025.19}
\]

故 (A025.3)--(A025.4) 成立。

Stieltjes interval atoms 沿 ray 只给 `O(1)` jumps；在 G583 的 concrete direct-Abel normalization 中，固定 normalized cell 的 smooth/Stieltjes absolute mass 是 `O(1)`，不会改变 `B=0`。

最低 taper 的

\[
\lambda_b(g)=\frac{\log(bg/Z_0)}D
\]

满足

\[
\|\lambda_b\|_\infty\le\frac{\log2}D,
\qquad
\operatorname{Var}(\lambda_b)\le\frac{\log2}D,
\tag{A025.20}
\]

从而乘积得到 (A025.5)。

---

## 5. 实际接入 A006

A006 的假设 `W(B)` 现在在这个真实 normalized lowest-cell atom 上可以取

\[
\boxed{B=0,}
\]

并且它要求的唯一 arithmetic projector 正是实际出现的 `(g,bq)=1`。

沿用 A006 的选择

\[
G_0=\exp((\log N)^{3/4}),
\]

其 projected Davenport 条件变成

\[
A_p\ge1/8.
\]

A006 的显式换算 (22) 在 `B=0` 时说明 ordinary Davenport 取任意固定

\[
A_0>3/2
\]

就足够。

于是对一个真实 normalized lowest-cell component，good target-gcd family 上得到

\[
\boxed{
\|\Gamma_c\|_2^2
\ll_\eta HU(\log N)^{-5/4},
}
\tag{A025.21}
\]

以及 A006 已恢复 exact Poisson `1/H` 和 long-prime Fourier `\sqrt{\log N}` 代价后的

\[
\boxed{
\sum_{q\asymp Q}|T_q^{\rm lowest,cell}|
\ll_\eta N(\log N)^{-1/8}.
}
\tag{A025.22}
\]

bad target-gcd family另加 (A025.14)，仍 fixed-power harmless：

\[
N^{23/24+o(1)}=o(N/\log^A N)
\]

对每个固定 `A` 成立。

因此 A006 的“真实物理权重是否满足 raywise bounded/BV 且无额外 moving selector”这一局部接口，**在 G981 pre-Irving chronology 与最低 short-c cell 上已关闭。**

---

## 6. 但不能把 (A025.22) 直接升级成完整 U1 删除

这里必须保留两个恢复账本事实。

### 6.1 外层 cell restoration 尚未被 A006 支付

A006 自己明确只证明一个 normalized component，并警告任何外部 `L^R` 的正恢复会把最终指数从 `1/8` 改成 `1/8-R`。

G583 的一个 concrete Route125 implementation 仍有四个 multiplicative dyadic families，安全正恢复计数为

\[
\boxed{L^4.}
\tag{A025.23}
\]

其 direct Abel / material frequency / gcd 本身可以是 `L^0`，但 (A025.23) 不能凭本题自动消失。

若机械地对每个 dyadic atom分别用 (A025.22) 再 triangle restore，得到的是

\[
N L^{4-1/8}=N L^{31/8},
\tag{A025.24}
\]

当然无用。

即使把 A006 的 split 参数从 `rho=3/4` 重新优化，只要仍使用同一 short-ray counting mechanism，其最好 cell exponent满足

\[
\sigma=(1-\rho)/2<1/2.
\]

所以任何 `L^1` 以上的纯 triangle restoration 都不可能靠这个 ray argument 单独支付，更不用说 `L^4`。

### 6.2 unrestricted Omega(r)=7 还有 canonical scale entropy

G912 对 unrestricted squarefree `Omega(r)=7` 的 exact canonical partition有

\[
O(L^6)
\]

个 scale cells，且 hostile-safe residual restoration写成

\[
N^{o(1)}L^{O(1)}.
\]

在 `beta<4/7` 有 fixed-power margin时这些都可吸收；但 A025/A006 现在只有 logarithmic cell gain，不能借用那段 power margin到 post-`4/7` / taper目标上。

因此完整 unrestricted lowest layer仍不能由 (A025.22) 直接 promotion。

### 6.3 甚至 O(1) restoration 时，`L^-1/8` 也尚未达到 `o(N/L)`

如果最终 theorem-facing deletion目标仍是 `o(N/L)`，那么理想地把所有外层恢复都做到 `O(1)`，(A025.22) 仍只有

\[
N L^{-1/8},
\]

比 `N/L` 大。还必须保留/新增至少约

\[
L^{-7/8-\epsilon}
\]

的 physical density/source gain，或进一步加强 ray cancellation。

prescribed-prime-window subfamilies确实可能提供额外 prime-density logs；G583 已展示这种机制。但对 unrestricted `Omega(r)=7` 不能把七个 prescribed-window density factors直接继承过去，G912 已明确否定这种偷换。本题没有重做完整 outer density ledger，因此不宣称全层删除。

---

## 7. 本题修掉了什么，剩下什么

### 已修掉

1. **真实 ray factorization 不再停在抽象 `D_h` / `b_{q,h}`。** 对 G981 pre-Irving lowest cell，所有实际 moving factors都可追到 Poisson、taper、unit projection和 exact phase，得到 (A025.1)。
2. **Irving numerator-gcd states 被正确归类为 proof-internal，不能冒充 physical ray selector。**
3. **Poisson coefficient沿目标 ray 的 variation不是障碍。** 把 `c_{ag}` 的真实 decay保留后，continuous weight有 `B=0`。
4. **one-count、target gcd 都是 fixed-ray scalar。** bad target-gcd family fixed-power删除。
5. **A006 可以真实接上一个 normalized lowest-cell atom**，给 (A025.21)--(A025.22)。

### 仍未闭合

完整 unrestricted lowest layer的 outer restoration / scale entropy，以及最终相对 `N/L` 目标所需的额外负 logarithm。

当前最准确的状态是

\[
\boxed{
\text{real-weight interface = CLOSED locally; normalized lowest cell }N L^{-1/8};
\text{ full restored deletion = OPEN.}
}
\]

---

## 8. 最小后继任务

不需要再审一次 `D_h`。最小后继应直接针对恢复：

> **Partition-stable A006 lemma.** 在真实 physical one-count 与 actual Poisson coefficient保留的情况下，把 A006 的 ray energy在 Route125 / canonical scale partition **之前**做成一个 vector-valued / square-summed estimate，证明所有外层 partition restoration的总成本小于 `L^{1/8}`（若仍取 `rho=3/4`），或先优化 `rho` 后小于对应 `(1-rho)/2`。同时把 physical residual/giant-prime density ledger留在同一个公式中，判断能否补足最终相对 `N/L` 尚缺的 logarithm。

这比再证明一条 bare Möbius/Davenport bound更直接：本题已经证明 bare long-ray cancellation与真实 local weight兼容，当前障碍已经转移到 **outer restoration + final log budget**。

## 9. 使用但未重证的输入

- G864/G273：Route125 原始 Poisson progression及 `c_h=hat W(h/H_q)`；
- G583：`C^12` Poisson decay、direct Abel normalization、dyadic/gcd restoration ledger；
- G923：exact additive reciprocity与 physical `q=rp` one-count reorientation；
- G815/G857/G858：discrete-layer inventory和 normalized smooth derivative/BV结构；
- TAPER：lowest short-c exact formula；
- G981：good/bad target-gcd split、ratio collision lift与 hard-Vaughan pretrace chronology；
- A006：projected Davenport long/short拼接及 exact `1/H` / long-prime Fourier恢复；ordinary Davenport本身仍是 A006 已声明的标准外部输入。

Binary Goldbach remains open.
