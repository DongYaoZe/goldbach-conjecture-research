# A046 RESULT — 完整处理 H4 最小模数 commutator

交付状态：FINAL  
数学状态：**PROVED（最小模数结构、中心化恒等式、平方自由排除）；OPEN（真实物理 commutator 的负对数估计）**

## 1. 结论

本题把 Route438/G1060/G1063 留下的 ordinary H4 small-target-gcd core 在最小模数处算到以下精确层次。

令
\[
q=de=(n,c)=(kE,c),\qquad
E=dE_1,\ k=e k_2,\ n=q n_2,\ c=q c_2,
\]
并保留 G672 的非零 Möbius 支持、确定性 gcd 分拆以及约化方程
\[
 k_2E_1+a n_2=c_2. \tag{1.1}
\]

### (A) target-gcd `q` 没有真素数幂层

因为 `\mu(n)\ne0`，`n` 平方自由，而
\[
q=(n,c),
\]
故 `q` 本身平方自由。于是
\[
\boxed{q=p^j\ (j\ge2)\text{ 的 target-gcd commutator 层恒为空。}} \tag{1.2}
\]

因此本题所谓“最小仍非零的奇素数或素数幂模数族”，在当前 G672 small-q 变量中实际首先是 **q=3**；`q=4,9,...` 不存在。注意这不排除完全 divisor 恢复后 `m=kE` 本身为素数幂；那是另一变量，见 §4。

### (B) `q=2` 不因奇偶恒等消失

在 `q=2` 上，G672 选择器给
\[
2\nmid E_1n_2,
\]
所以 `E_1,n_2` 为奇数。又因 `2|c` 且 `(a,c)=1`，`a` 为奇数。将 (1.1) 模 2 化简：
\[
 k_2+1\equiv c_2\pmod2,
\]
即
\[
\boxed{k_2\equiv c_2+1\pmod2.} \tag{1.3}
\]

两种 prime-transfer assignment
\[
(d,e)=(2,1),\qquad (1,2) \tag{1.4}
\]
在这一奇偶条件下都与确定性 gcd 定义完全兼容：

- `(2,1)`：`E=2E_1, k=k_2`；由 `(E_1,c_2)=(k_2,c_2)=1` 得 `(E,c)=2`、`(k,c/2)=1`；
- `(1,2)`：`E=E_1, k=2k_2`；同样得 `(E,c)=1`、`(k,c)=2`。

所以 **q=2 在代数 target-gcd 层没有由 parity 强制产生的缺角**。父物理 support/localizer 仍可能把某一角置零，但那是 G1004 的零延拓 parent-boundary defect，不是奇偶恒等式。

### (C) q=2 的真实两角权重中心化后仍有平均项

沿用 G1004/G1061 的完整物理系数记号。对共同 reduced state `eta`，令 `K_2^-`、`K_2^+` 分别为 `(2,1)` 与 `(1,2)` 两角的完整 zero-extended integrated physical coefficient，除去显式 Walsh 符号和显式对数；所有 parent support、ratio weight、one-count、Möbius/kappa/orientation/root-number、reflection 数据仍在其中。则
\[
\mathcal C_2
=\sum_\eta\sigma_\eta
\Big[(\log k_2)K_2^--\log(2k_2)K_2^+\Big]. \tag{1.5}
\]

定义中心与反中心变量
\[
M_2:=\frac{K_2^-+K_2^+}{2},\qquad
D_2:=\frac{K_2^--K_2^+}{2}. \tag{1.6}
\]
则逐状态精确有
\[
\boxed{
(\log k_2)K_2^--\log(2k_2)K_2^+
=(2\log k_2+\log2)D_2-(\log2)M_2.
} \tag{1.7}
\]

这给出本题要求的最小模数 **centered weight**。它立即说明：即使发生理想的完全 transport covariance
\[
K_2^-=K_2^+\quad(D_2=0),
\]
也仍留下
\[
-(\log2)M_2. \tag{1.8}
\]
所以 q=2 不是“中心化后自动消失”的层。其 obstruction 比 composite 四角更硬：first-order affine log defect 仍在。

### (D) `q=3` 是最小非零奇 prime 层，也不恒等消失

对 `q=3`，有 `3\nmid E_1n_2a`。由 (1.1) 模 3 得
\[
\boxed{k_2\equiv E_1^{-1}(c_2-a n_2)\pmod3.} \tag{1.9}
\]
这只是一个普通剩余类条件，没有强迫某个 assignment 消失。两角
\[
(d,e)=(3,1),(1,3) \tag{1.10}
\]
同样都与确定性 gcd 定义兼容。

令
\[
M_3=(K_3^-+K_3^+)/2,\qquad D_3=(K_3^--K_3^+)/2.
\]
则完全同样地
\[
\boxed{
(\log k_2)K_3^--\log(3k_2)K_3^+
=(2\log k_2+\log3)D_3-(\log3)M_3.
} \tag{1.11}
\]
因此 q=3 也没有由 local residue/centering 自动给出的负对数。

### (E) 最小 genuine 四角层是 `q=6`

因为 q 平方自由，最小 `omega(q)=2` 层不是 4，而是
\[
\boxed{q=6.} \tag{1.12}
\]
四角恰为
\[
(d,e)=(6,1),(3,2),(2,3),(1,6). \tag{1.13}
\]

这里 `(6,E_1n_2)=1`，故 `E_1,n_2` 同时为 2、3 的单位；`a` 也是模 6 单位。模 2 仍给 (1.3)，模 3 给 (1.9)。两者都不强迫四角之一消失。因此 q=6 是一个真正存在的最小 four-corner physical algebraic cube。

若 `K_{00},K_{10},K_{01},K_{11}` 是 G1063 的完整四角非显式-log系数，`L=\log k_2`，则精确 mixed block 为
\[
\boxed{
L(K_{00}-K_{10}-K_{01}+K_{11})
+(\log2)(K_{11}-K_{10})
+(\log3)(K_{11}-K_{01}).
} \tag{1.14}
\]

因此 degree-one 的 `log(e k_2)` 本身没有独立二阶 defect；若四角完整物理系数完全相同，(1.14) 确实为 0。但真实 `K` 的 parent support/localizer/one-count/kappa/root-number transport covariance 仍未证明，所以 q=6 不能整体删除。

## 2. q=2 奇偶结构的完整证明

由 G672 的选择器
\[
(de,E_1n_2)=1,
\qquad (E_1,c_2)=(k_2,c_2)=1,
\tag{2.1}
\]
且 `de=2`，得 `E_1,n_2` 奇。又 `2|c` 与 `(a,c)=1` 给 `a` 奇。

于是约化式 (1.1) 在模 2 下为
\[
(k_2\bmod2)\cdot1+1\cdot1\equiv c_2\pmod2,
\]
即 (1.3)。分两种情况：

1. `c_2` 偶，则 `k_2` 奇；物理两角的 2-adic 形状为
   \[
   (2,1):\ v_2(E)=1,\ v_2(k)=0;
   \qquad
   (1,2):\ v_2(E)=0,\ v_2(k)=1.
   \]
2. `c_2` 奇，则 `k_2` 偶；物理两角为
   \[
   (2,1):\ v_2(E)=1,\ v_2(k)\ge1;
   \qquad
   (1,2):\ v_2(E)=0,\ v_2(k)\ge2.
   \]

第二种情形并不违反 `e=2`。因为
\[
(k,c)=\gcd(2k_2,2c_2)=2\gcd(k_2,c_2)=2,
\]
而 `(k_2,c_2)=1`。这排除了一个容易误判的“k 必须恰好只含一个 2”的假障碍。

因此 q=2 的 algebraic transfer pair 在两种 `v_2(c)` 情形下都真实存在。

## 3. 全恢复账：为什么最小 q 不能靠正估计删除

继承 G948/G1060 的完整 positive envelope：在固定物理 restoration 指数 `C_phys` 后，target-gcd 状态族 `Q` 的绝对贡献由
\[
XY(\log N)^{C_{\rm phys}}
\sum_{(d,e)\in Q}\frac1{de}
\tag{3.1}
\]
控制，外加任意要求的已证 negligible error。

对单个固定最小 q，reciprocal mass 没有趋零：

- q=2 有至多两 assignment，故
  \[
  \sum\frac1{de}\le 2\cdot\frac12=1; \tag{3.2}
  \]
- q=3 有至多两 assignment，故
  \[
  \sum\frac1{de}\le\frac23; \tag{3.3}
  \]
- q=6 的完整四角有四 assignment，故
  \[
  \sum\frac1{de}\le4\cdot\frac16=\frac23. \tag{3.4}
  \]

这些都是常数量级，不含任何 `log^{-delta}N`。因此 large-prime reciprocal-tail 机制对 q=2、3、6 完全无效；所有固定 smooth/tensor/localizer/outer-one-count 恢复只再乘固定 log 次数。

这也说明本题的 exact small-q reduction 已经到真正的 covariance 核：不能再靠状态稀疏性、reciprocal mass 或奇偶计数把最小层删掉。

## 4. 与“素数幂”的精确区分：q 平方自由，但 m 的全 completion 可为 p^j

G1061 的完整 divisor identity 为
\[
\sum_{E\mid m}\mu(E)\log(m/E)=\Lambda(m),
\qquad m=kE=c-an. \tag{4.1}
\]
在固定 `q=p>1` 层，若完全恢复后的右侧非零，则 `m=r^j` 为素数幂。由于
\[
q=(m,c)=p,
\]
必有 `r=p`，故
\[
\Lambda(m)=\log p. \tag{4.2}
\]
又 `n=pn_2` 且 `p\nmid n_2`，所以
\[
\boxed{\mu(n)\Lambda(m)=-\mu(n_2)\log p.} \tag{4.3}
\]

特别地：
\[
q=2\Rightarrow m=2^j\text{ 时全恢复残项 }-\mu(n_2)\log2, \tag{4.4}
\]
\[
q=3\Rightarrow m=3^j\text{ 时全恢复残项 }-\mu(n_2)\log3. \tag{4.5}
\]

因此“prime-power residue”是真实存在的，但它属于 `m` 的 von-Mangoldt completion，而不是非平方自由 target-gcd modulus `q=p^j`。这一点把两个容易混淆的“素数幂”彻底分开。

作为纯代数非消失见证，可取任意 `j>=2`、`p=2` 或 `3`，取 `n=p n_2` 且 `(n_2,p)=1`、`a` 为 p-单位，令
\[
m=p^j,\qquad c=m+an.
\]
则 `(m,c)=p=q`，而完全 divisor block 等于 (4.3)，非零。这个见证只证明全 completion 没有局部恒等消失；它不声称落在某个指定严格 balanced H4 cell 中。

## 5. 本题得到的可删除组件与真实幸存核

### 可整体删除/排除

1. **所有非平方自由 target-gcd small-q 层**，特别是 `q=p^j,j>=2`：由 `q=(n,c)` 与 `mu(n) != 0` 恒等为空。
2. q=2 的任何“奇偶强制缺角”假机制：被 §2 精确反证；不能作为后续删除理由。
3. fixed-q positive reciprocal-tail 机制：对 q=2、3、6 只有常数质量，不能产生负 log。

### 精确幸存核

- **q=2 first-order centered core**
  \[
  \boxed{
  \sum_\eta\sigma_\eta
  \big[(2\log k_2+\log2)D_2-(\log2)M_2\big].
  } \tag{5.1}
  \]
  其中所有真实物理权重仍在 `M_2,D_2` 内。

- **q=3 first-order centered core**：同式把 `2` 换成 `3`。

- **q=6 minimal four-corner core**：式 (1.14)。它没有 standalone second-order affine-log defect，但仍需要真实 complete-coefficient mixed transport cancellation。

## 6. 依赖与未重证输入

使用并注明条件的项目输入：

- G672：确定性 target-gcd 分拆、平方自由/primitive selectors、约化方程与 reciprocal state 结构；
- G1004/G1061：prime `q=p` zero-extended commutator、完整 divisor completion、parent-boundary guardrail；
- G1060/G948：完整 fixed-log restoration 后的 positive reciprocal-state envelope；
- G1005/G1063：composite top-Walsh 到 two-prime mixed commutator 的精确化及四角 logarithmic Leibniz identity。

本题没有引入新外部文献定理。

## 7. 剩余缺口与最小后继命题

本题没有证明 q=2、3 或 q=6 的真实 complete physical covariance 有负 log。相反，它把最小模数障碍压缩成以下两个最小命题：

1. first-order：对 q=2（随后 q=3），证明 (5.1) 在完整物理外层恢复后比 natural scale 小 `log^{-delta}N`；注意即使 `D_p=0`，平均项 `-(log p)M_p` 仍需真正算术抵消。
2. second-order：对 q=6，证明 (1.14) 的 aggregate mixed transport defect有固定负 log；这里 affine explicit-log 已经被二阶差分消掉，所以这是比 prime first-order 更“纯”的物理 transport theorem。

在现有输入下二者均 OPEN。

\[
\boxed{\textbf{A046：q=2 不被奇偶/中心化杀掉；q=3 是最小奇 prime survivor；q=6 是最小 genuine four-corner survivor；非平方自由 target-gcd q 恒为空。H4 仍 OPEN。}}
\]
