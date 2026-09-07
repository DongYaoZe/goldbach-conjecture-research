# A047 RESULT — I30 非等斜率物理子族的限制估计

交付状态：FINAL  
数学状态：**PROVED（固定-C joint-frame 方法阻塞 + proper-conductor 子族全恢复） / OPEN（full-conductor 非等斜率主子族）**

## 0. 结论

本题得到两个可复核结论。

第一，选取真实 repaired clean classical `O x O` 顶层状态中的一个固定物理子族：

- `q~Q=P^{1/2+o(1)}`；
- material conductor `C~P^{2+o(1)}`，`C` odd squarefree；
- `(2AB,C)=1`；
- **非等斜率** `A != B (mod C)`；
- theorem-facing discriminant
  \[
  \Delta=4AB\pmod C;
  \]
- 保留真实 DFI defect `F`、physical `d`、完整 repaired cusp packet、实际 scalar coefficient，以及 hostile-certified `R=P^{o(1)}`-dimensional physical `h`-profile。

从这个实际状态集里再抽取一个最有利的联合图子族，使

\[
z\longmapsto(F_z\bmod q,\Delta_z)
\]

是单射。也就是说，**连联合 fiber 碰撞都完全删除**，不给负结论留下“只是 multiplicity 太大”的借口。

在这个最有利子族上，把 q-defect Fourier/Parseval 与 fixed-`C` complete-discriminant Bessel 真正放在同一个估计中，得到

\[
\boxed{
\sum_{r\bmod q}^{*}|\mathcal T_r|^2
\ll
\frac{RC}{q}P^{o(1)}B^2\sum_z|a_z|^2.
}
\tag{A047.1}
\]

这里 `a_z` 是保留全部真实算术因子的 scalar coefficient，`B` 是该 norm block 的 `h`-vector norm bound；没有把标签数当节省，也没有先假设一个 physical `Q^{-1}`。

顶层

\[
C=P^{2+o(1)},\qquad H=P^{1+o(1)},\qquad q=Q=P^{1/2+o(1)},\qquad R=P^{o(1)},
\]

所以 (A047.1) 相对 pointwise `h`-scale `HB^2 sum|a_z|^2` 的因子是

\[
\boxed{
\frac{RC}{qH}=P^{1/2+o(1)}.
}
\tag{A047.2}

它甚至比中性界更差。另一方面，只用 q-defect residue occupancy 的 exact Parseval 给

\[
\boxed{
\sum_r^*|\mathcal T_r|^2
\ll
\frac{HL_q}{q}B^2\sum_z|a_z|^2,
\qquad
L_q\le P/q+1,
}
\tag{A047.3}
\]

而在 `q^2=P` 时

\[
\frac{HL_q}{q}\ll H P/q^2=H P^{o(1)}.
\tag{A047.4}
\]

因此 q-only bound 与 joint q+Delta bound 取最小，仍然只有

\[
\boxed{\text{constant-scale / neutral relative to the physical pointwise mass}.}
\tag{A047.5}

所以：

\[
\boxed{
\textbf{即使真实 joint graph 完全无碰撞，fixed-}C\textbf{ 的 defect Parseval + complete-}\Delta\textbf{ Bessel 也不能产生 }Q^{-1}.
}
\tag{A047.6}

这把 G1077 的“q 标签不能当 transverse entropy”加强到一个明确的实际非等斜率 joint-graph 子族：问题不是标签碰撞；即使联合 fiber 是 1，`C/H=P` 的 full-conductor 成本仍把 q 的 `1/q` 正规化吃掉。

第二，按任务要求在主尝试饱和后检查相邻子族。对同一个真实 clean non-equal-slope `O x O` family 的 **proper-conductor Fourier constituents**，G838 的精确 Poisson 分解在

\[
C=p_1p_2\asymp P^2,\qquad p_i\asymp P,\qquad K\asymp P
\]

给

\[
T_C
=\frac KC\sum_{s\mid C}s
\sum_h\widehat W(hK/C)\chi_s(h^2-\Delta).
\]

`s=1,p_1,p_2` 的所有 proper terms 都有

\[
|T_C^{\rm proper}|\ll P^{1+o(1)}
\]

而 direct full orbital trace scale 是

\[
P^{2+o(1)}.
\]

故每个 proper constituent 至少有

\[
\boxed{P^{-1+o(1)}}
\tag{A047.7}

的**振幅**节省，平方后是

\[
\boxed{P^{-2+o(1)}}
\tag{A047.8}

的 energy 节省。此估计对 `A != B` 同样成立，因为证明只用 `(AB,C)=1`，没有 equal-slope 假设。

把 (A047.8) 插回最坏的 ambient-defect ledger：G1070 已给 coefficient-blind

\[
\mathfrak D_{\rm def}\ll P^{7+o(1)}.
\]

因此该 proper-conductor 子族即使先付完整 ambient defect enlargement，也只有

\[
\boxed{
\mathfrak D_{\rm def}^{\rm proper}
\ll P^{5+o(1)}.
}
\tag{A047.9}

更保守地按 G1070 的 single-q diagonal ledger，

\[
\sum_{q\asymp Q}\sum_r E_{q,r}^{\rm proper}
\ll
Q^{-1}P^{5+o(1)},
\]

随后即使再付一个最坏的 blind q-Cauchy `Q`，仍只有

\[
\boxed{P^{5+o(1)}}.
\tag{A047.10}

而 q-calibration 基准是

\[
\boxed{
P^6/Q=P^{11/2+o(1)}.
}
\tag{A047.11}

所以

\[
P^{5+o(1)}<P^{11/2+o(1)}.
\]

这意味着：

\[
\boxed{
\textbf{clean non-equal-slope proper-conductor 子族已经完成全恢复，且不需要声称任何独立 physical }Q^{-1}\textbf{ saving}.}
\tag{A047.12}

真正仍未闭合的只剩 **full-conductor** non-equal-slope component。

---

## 1. 为什么不能用物理 split 判别式替换轨道判别式

G649 的原始 shifted-level geometry 有

\[
a=b+d,
\qquad
c=ab,
\qquad
(a-b)^2=d^2.
\]

打开 DFI defect

\[
F=a-b-d
\]

后，ambient slice 的 split square 变成

\[
(a-b)^2=(d+F)^2.
\]

这个量确实会随 `F` 移动，但它**不是**本题 theorem-facing `O x O` discriminant。

G886 的修复结果是：clean common-`k` orbital state 的实际判别式为

\[
\boxed{\Delta=4AB\pmod C,}
\]

且一旦 orbital cell 固定，DFI residue `r,r'` 只留在 scalar character/Gauss coefficient 中，不自动进入 `A,B,C`。

更重要的是，G792/G886 仍没有给出对所有 convolution descendants 的普适 source map

\[
(d,u)\mapsto(A_{u,d},B_{u,d},C_{u,d}).
\]

因此本题没有使用

\[
(d+F)^2\stackrel?=4AB
\]

这种未证识别。所有 positive claim 都只使用实际 repaired state 自己携带的 `Delta=4AB mod C`。

这条 guardrail 是必要的；否则很容易制造一个表面上“q defect 与 moving Delta 联动”的假节省。

---

## 2. 选取的真实非等斜率子族

固定一个 top dyadic q-block 和一个 clean material-conductor block。令 `Z_ne(q,C)` 为实际 repaired I30 packet 中满足以下条件的状态：

\[
q\asymp Q,
\qquad
C\asymp P^2,
\]

`C` odd squarefree，完整 cusp packet 尚未被错误地正分离，并且该状态的 clean classical common-`k` orbit 是

\[
k\mapsto S(A_zk,B_zk;C),
\]

其中

\[
(2A_zB_z,C)=1,
\qquad
A_z\not\equiv B_z\pmod C.
\]

定义

\[
\Delta_z\equiv4A_zB_z\pmod C.
\]

每个状态还带有真实的 pre-positive DFI defect `F_z`、physical `d_z` 以及所有 local/gcd/transform weights。

从 `Z_ne(q,C)` 里抽一个子集 `Z_graph`，对每个实际 joint fiber

\[
(F\bmod q,\Delta)
\]

最多留一个原状态。保留被选状态原来的 exact coefficient，不做重加权。

因此 `Z_graph` 不是抽象向量反例，而是**真实 packet 的一个实际算术子族**。如果某个 `(q,C)` block 没有这类状态，则该 block 的此子族为空，结论平凡；若存在，则下面估计逐状态成立。

这个选择是故意极端有利的：

\[
\boxed{
\text{joint fiber multiplicity}=1.
}
\]

所以任何失败都不能归因于 `Delta` 重碰撞或 formal label multiplicity。

---

## 3. A047-A：固定 C 的 joint defect-discriminant restriction lemma

设 hostile-certified physical `h` profiles 落在一个 `R` 维空间 `V`，

\[
R\le P^{\varepsilon},
\]

并在一个 norm-dyadic block 上满足

\[
\|b_z\|_2\le B.
\]

把全部真实 scalar data 压入 `a_z`，但把 exact additive DFI phase 保留出来。定义

\[
\mathcal T_r
:=
\frac1q
\sum_{z\in Z_{\rm graph}}
 a_z e_q(rF_z)
 \langle b_z,v_{\Delta_z}\rangle,
\]

其中

\[
v_\delta(h):=\chi_C(h^2-\delta).
\]

### 3.1 先做 exact q Parseval

扩到全部 `r mod q` 只会增大 primitive-residue energy。有限 Fourier orthogonality给

\[
\sum_{r\bmod q}|\mathcal T_r|^2
=
\frac1q
\sum_{c\bmod q}
\left|
\sum_{z:F_z\equiv c(q)}
 a_z\langle b_z,v_{\Delta_z}\rangle
\right|^2.
\tag{3.1}

在 `Z_graph` 上，同一 `c` 内的 `Delta_z` 彼此不同。

### 3.2 对同一 residue class 使用完整 Delta Bessel

取 `V` 的正交基 `e_1,...,e_R`，写

\[
b_z=\sum_{j\le R}\beta_{z,j}e_j.
\]

对固定 `c`，

\[
\sum_{z:F_z\equiv c}a_z\langle b_z,v_{\Delta_z}\rangle
=
\sum_{j\le R}
\sum_{z:F_z\equiv c}
 a_z\beta_{z,j}
 \langle e_j,v_{\Delta_z}\rangle.
\]

先在 `j` 上 Cauchy，再对 distinct discriminants 使用 frozen complete-discriminant Bessel：

\[
\sum_{\delta\bmod C}
|\langle e_j,v_\delta\rangle|^2
\ll C P^{o(1)}\|e_j\|_2^2.
\]

得到

\[
\left|
\sum_{z:F_z\equiv c}a_z\langle b_z,v_{\Delta_z}\rangle
\right|^2
\ll
RCP^{o(1)}B^2
\sum_{z:F_z\equiv c}|a_z|^2.
\tag{3.2}

代回 (3.1)：

\[
\boxed{
\sum_{r\bmod q}^{*}|\mathcal T_r|^2
\ll
\frac{RC}{q}P^{o(1)}B^2
\sum_z|a_z|^2.
}
\tag{3.3}

这就是 (A047.1)。

### 3.3 与 q-only restriction 比较

若不用 `Delta` Bessel，只在每个 residue class 内 Cauchy，令

\[
L_q:=\max_c\#\{z:F_z\equiv c(q)\}.
\]

则

\[
\sum_r^*|\mathcal T_r|^2
\ll
\frac{H L_q}{q}B^2\sum_z|a_z|^2.
\tag{3.4}

真实 defect interval 长度是 `P^{1+o(1)}`，所以

\[
L_q\le P/q+1.
\]

在 top block `q=Q, Q^2=P`：

\[
\frac{HL_q}{q}\ll H P/q^2=H P^{o(1)}.
\tag{3.5}

即 q-only 是中性的。

而 joint q+Delta bound 给

\[
\frac{RC}{q}
=P^{3/2+o(1)},
\]

相对 `H=P` 反而多 `P^{1/2}`。

所以两个真实可用 estimate 的最小值仍是中性：

\[
\boxed{
\sum_r^*|\mathcal T_r|^2
\ll
H P^{o(1)}B^2\sum_z|a_z|^2,
}
\tag{3.6}

没有 `Q^{-1}`。

### 3.4 方法意义

这个结论不是说 actual arithmetic energy 必然饱和；它说：

> 在 full conductor、fixed `C`、joint fiber 已经最理想地变成 1 的真实非等斜率子族上，现有的两种正定资源——defect residue Parseval 与 complete-discriminant Bessel——融合后仍不能证明 physical `Q^{-1}`。

因此缺少的是新的 **graph covariance theorem**，不是更多标签或更好 fiber counting。

---

## 4. 为什么这已经排除了一个很自然的修复

容易产生的错误修复是：

1. q-defect Fourier 看起来给一个 `1/q`；
2. moving `Delta` 看起来又给 complete-discriminant Bessel；
3. joint fiber 如果无碰撞，就把两者相乘并声称产生 `Q^{-1}`。

A047-A 说明这个逻辑不成立。

fixed-`C` Bessel 的 full-conductor 成本是 `C`，而 physical `h` 长度只有 `H`。即使 q-Fourier 已经给出一个 `1/q`，归一化后仍留下

\[
\frac C{qH}
\asymp
\frac{P^2}{P^{1/2}P}
=P^{1/2}.
\]

低秩 `R=P^{o(1)}` 不改变这个 power。

换言之，最理想的 joint injectivity 仍然没有填掉 `C/H=P` 的 transverse deficit。

这与 G1076/G1077 的 operator target 完全一致：要获得 full physical `Q^{-1}`，必须利用 **moving conductor / moving level** 或一种比 complete fixed-C Bessel 更强、直接作用在 actual physical graph 上的 pre-positive theorem。

---

## 5. A047-B：相邻 proper-conductor 非等斜率子族完成全恢复

主 full-conductor 尝试在上节明确卡住后，按任务要求检查相邻结构。

在同一个 clean classical `O x O` state 上，G838 的 common-`k` Poisson identity 是

\[
T_C
=
\frac KC\sum_{s\mid C}s
\sum_h\widehat W(hK/C)\chi_s(h^2-\Delta).
\tag{5.1}

取 balanced semiprime top orbital block

\[
C=p_1p_2\asymp P^2,
\qquad p_i\asymp P,
\qquad K\asymp P,
\qquad H=C/K\asymp P.
\]

proper divisors只有

\[
s=1,p_1,p_2.
\]

用 `|chi_s|<=1` 即得

\[
T_{s=1}\ll P^{o(1)},
\]

以及

\[
T_{s=p_i}\ll P^{1+o(1)}.
\]

而 direct common-`k` Weil scale 是

\[
K\sqrt C=P^{2+o(1)}.
\]

所以全部 proper terms 合计仍满足

\[
\boxed{
|T_C^{\rm proper}|\ll P^{-1+o(1)}\times(\text{direct orbital scale}).
}
\tag{5.2}

这不要求 `A=B`；只要求 `(AB,C)=1`。因此它直接适用于本题的 `A!=B` 子族。

### 5.1 插回 ambient defect ledger

G1070 对 opened defect family 的 coefficient-blind 总 energy 给

\[
\mathfrak D_{\rm def}\ll P^{7+o(1)}.
\tag{5.3}

(5.2) 是振幅 `P^{-1}`，所以在相同的 coefficient-blind Cauchy/one-count ledger 中平方后给

\[
\boxed{
\mathfrak D_{\rm def}^{\rm proper}
\ll P^{-2+o(1)}\mathfrak D_{\rm def}
\ll P^{5+o(1)}.
}
\tag{5.4}

这一步没有使用任何 q cancellation。

### 5.2 最坏 q 恢复仍安全

也可以把 q 恢复写得更保守。

G1070 exact single-q defect-to-residue estimate在 dyadic `q~Q` 上给 diagonal mass

\[
\sum_{q\asymp Q}\sum_r E_{q,r}
\ll
Q^{-1+o(1)}\mathfrak D_{\rm def}.
\]

对 proper part：

\[
\sum_{q\asymp Q}\sum_r E_{q,r}^{\rm proper}
\ll
Q^{-1}P^{5+o(1)}.
\tag{5.5}

如果随后完全不利用 q coherence，而是付最坏的 q-Cauchy factor `#q~Q`，仍只有

\[
\boxed{P^{5+o(1)}}.
\tag{5.6}

目标校准线为

\[
P^6/Q=P^{11/2+o(1)}.
\]

所以 proper-conductor 子族比目标还低

\[
P^{-1/2+o(1)}.
\]

因此这是一个真正完成“全恢复”的类别：

- physical one-count 没被删；
- actual defect/q structure 保留；
- 没有假设无 frame 的 `Q^{-1}`；
- 即使最终把 q coherence 全部浪费掉，仍然低于 `P^6/Q`。

---

## 6. 当前 full-conductor 卡点

full-conductor term是

\[
K\sum_h\widehat W(hK/C)\chi_C(h^2-\Delta_z).
\]

对 fixed `C`，A047-A 已证明现有 q-defect + complete-Delta 正定技术没有 power room，即使 joint graph 单射。

要继续，至少需要以下二者之一。

### 6.1 moving-C physical graph theorem

保持

\[
(q,F,d,C,\Delta,h)
\]

一起移动，在 positive split by `C` 之前证明一个 weighted relative-trace/restriction theorem。它必须把 `C/H=P` 的 full-conductor cost 与 q defect 一次性共同压掉，而不是先证明一个形式 `Q^{-1}` 再乘一个 transverse saving。

### 6.2 source-level non-equal-slope map + covariance

从实际 one-side convolution operator 推出足够明确的

\[
(F,d,u)\mapsto(A,B,C),
\]

并证明 actual weights 下的 off-diagonal covariance，例如

\[
\sum_z w_z
\chi_{C_z}
\big((h_1^2-\Delta_z)(h_2^2-\Delta_z)\big)
\]

在 `h_1^2!=h_2^2` 时有固定 power 衰减，同时把 q defect phase保留在同一估计中。

当前 G792/G886 仍没有足够 source map 来证明这个条件。

这是 full-conductor non-equal-slope branch 的最小剩余命题。

---

## 7. 依赖与未重证输入

本题正向使用并保留其条件的项目输入：

- G649：hostile physical shifted-level packet、`P^6` raw scale、split selector 与 DFI coefficient-preserving geometry；
- G684：overlap character/cusp packet必须 coherent，width 不得制造假 material conductor；
- G792：exact one-count skew projector 与 nonseparable DFI pair trace；
- G838：clean classical common-`k` Fourier transform及 balanced semiprime proper-conductor `P^{-1}` amplitude gain；
- G886：真实 theorem-facing `Delta=4AB mod C`，并且 repair 本身不让 DFI residue 移动 `Delta`；
- G1070：exact one-q defect Parseval、ambient defect `P^7` coefficient-blind ledger；
- G1075/G1076/G1077：actual weight / low-rank / no-double-count guardrails和 fixed-C full-conductor threshold。

没有使用同批 A025-A048 的其他输出。

没有调用新的外部文献定理。A047-A 是有限 Fourier orthogonality、低秩分解和项目内 complete-discriminant Bessel 的直接组合；A047-B 是 G838 exact Poisson constituent bound 与 G1070 ambient ledger 的恢复计算。

---

## 8. 最终状态

### 已证明

1. 对一个实际 clean non-equal-slope fixed-`C` 子族，即使 `(F mod q,Delta)` joint graph 完全无碰撞，
   \[
   \text{q-defect Parseval + fixed-C complete-Delta Bessel}
   \]
   仍不能证明 physical `Q^{-1}`；顶层 full-conductor normalization 阻塞在 `C/(qH)=P^{1/2}`。
2. q-only exact residue occupancy在 `q^2=P` 时只是中性；不能把它重复解释成新的 `Q^{-1}`。
3. clean non-equal-slope proper-conductor descendants有 `P^{-1}` amplitude / `P^{-2}` energy gain。
4. 即使先付 full ambient defect enlargement，再付最坏 blind q restoration，该 proper-conductor 子族仍为
   \[
   P^{5+o(1)}<P^6/Q.
   \]
   因而该相邻类别完成全恢复。

### 仍 OPEN

full-conductor actual non-equal-slope family 的 weighted moving-`(q,F,d,C,Delta)` restriction/relative-trace theorem。

因此：

\[
\boxed{
\textbf{A047 对 proper-conductor 非等斜率子族得到完整闭合；full-conductor 主核仍 OPEN。}
}

\[
\boxed{\textbf{I30 remains OPEN. Binary Goldbach remains OPEN.}}
\]
