交付状态：FINAL

# A019 — 两层 Buchstab 的全第二素数范围

数学状态：**CONDITIONAL_PASS / 需要补一处作用域限定**。

- **旧层 `t=s` 的完整第二素数区间 `1/20 <= v < s`：PASS。** 在 G853 已修复的 medium 域（本审计取其 source 参数 `δ=ε`，故 `4ε <= ν <= 1/3-4ε`）内，把第二素数 `p` 放进 side slots 1、3 中容量较大的一个，确实覆盖整个 strip，并有统一的、远大于 `ε` 的剩余容量。
- **Lichtman Proposition 5.2 的四条指数条件：PASS。** 对项目 substitution 的代数化简正确，四个相对原文右端的保证余量分别是
  `ε, 28ε, 22ε, (247/8)ε`，均严格为正。
- **但不能把上述 fixed-split 结论无条件扩成 literal source 的整个 `ν` 范围。** 原论文 Type-II 上层允许 `x^ε <= U <= x^(1/3+ε)`；若直接坚持项目的 `A=ν-2ε`，则在 `ε <= ν < 2ε` 有 `A<0`，不再是 Definition 1.3 允许的 factorization cap。`Q_1=1` 的 unit endpoint 在原定义中本身允许，但它没有这里宣称的统一正指数 reserve；特别在最低端 `ν=ε`，第一条件只有常数/端点处理空间，而不是 `cε` 的固定指数余量。G853 的 `ν>=4ε` 分类正好避开此问题。
- **improved slot-2 `t=s+v` 不是全 strip 对所有 `ν` 无条件可用。** 它还必须满足 side cap `C>=0`（若要 fixed positive capacity，则要 `C>=c>0`）。因此必须把它的适用域与旧层的全-strip 覆盖分开写。

## 1. 原文核验

本地原件：
`literature/lichtman_2309.08522_source.tar :: primesAPGold2.tex`。

只读核验到：

1. Definition 1.3（TeX 约 229--234 行）要求 triply well-factorable level 的 factorization caps 满足 `Q_1,Q_2,Q_3 >= 1`；所以 exponent 为 0 的 unit slot 合法，但负 exponent cap 不合法。
2. 原文 Type-II 命题（TeX 485--496 行；证明 1284--1288 行再次写出）使用
   `x^ε <= U <= x^(1/3+ε)`，即 literal source 范围 `ε <= ν <= 1/3+ε`。
3. Proposition 5.2（TeX label `proposition:MainProp`，约 1176--1194 行）的四个条件逐字为

   `Q1 < U x^(-ε)`,

   `U^2 Q2 Q3^2 < x^(1-8ε)`,

   `a^θ U Q1 Q2^5 Q3^2 < x^(2-15ε)`,

   `(UQ3/Q2)^(2θ) U Q1 Q2^5 Q3^2 < x^(2-15ε)`.

本项目记谱中 spectral exponent 记为 `κ=7/32`，以免和 anatomy function `θ(t)` 混淆。

## 2. 旧层 `t=s`：完整第二素数范围的 slot assignment

固定

`ε=10^(-10)`, `λ=20ε`,

`d = θ(s)-λ-s`,

`A = ν-2ε`,

`C = d-ν+2ε = θ(s)-λ-s-ν+2ε`.

于是 `A+C=d`。

令第二素数 packet 的 exponent 为 `v`。精确的 side-slot 选择可写成：

- 若 `A>=C`，即
  `ν >= d/2+2ε`，把 `p` 放进 slot 1；
- 若 `C>A`，把 `p` 放进 slot 3；
- 平局任取。

在本 strip

`1/9+10^(-6) <= s <= 7/50`, `1/20 <= v < s`

上，anatomy minimum 始终由

`θ(s)=(1+s)/2`

给出。因此被选中的 side slot 在取出 `p` 后的剩余 exponent 满足

`max(A,C)-v >= d/2-v > d/2-s`

`= (θ(s)-λ-3s)/2`

`= (1-5s-2λ)/4`.

右端随 `s` 递减，故最差点是 `s=7/50`，得到精确下界

`3/40 - 10ε = 74999999/1000000000 = 0.074999999`.

所以 **整个 `1/20<=v<s` 都能由较大 side slot 吸收**；这不是只在 numerical favorable-gain region 成立。

同时，在 G853 修复后的 medium 域

`4ε <= ν <= 1/3-4ε`

内，未被选中的 side slot 也严格合法：

`A_min = 2ε >0`,

而旧层的

`C_min = θ(7/50)-7/50-(1/3-4ε)-18ε`

`= 29/300-14ε`

`= 1449999979/15000000000`

`≈0.0966666652667 >0`.

因此旧层固定数组有真正的正容量；最小 side-cap reserve 是 `2ε`，而承载第二素数的那一侧还有至少 `0.074999999` 的巨大 reserve。固定 dyadic/polylog endpoint 扰动对充分大的 `x` 可由这些正 exponent 余量吸收。

## 3. literal source 最小 `ν` 端点：为什么不能偷换成 fixed reserve

原文上层范围包含 `ν=ε`。若仍使用 A019 指定的固定 split

`A=ν-2ε`,

则

`A(ν=ε)=-ε<0`,

并且整个 `ε<=ν<2ε` 都有 `A<0`。这与 Definition 1.3 的 factorization cap `Q_1>=1` 不相容。

可以单独把这一小段改成 unit slot `Q_1=1`，但这已经不是上述 `A=ν-2ε` split。并且：

- 在 `ν=2ε`，`Q_1=1` 是合法端点，Proposition 5.2 条件 1 的 exponent gap 是 `ε`；
- 在 `ε<ν<2ε`，若用 `Q_1=1`，条件 1 只有 gap `ν-ε`，当 `ν downarrow ε` 时趋于 0；
- 在 literal 最低端 `ν=ε`，factorization cap `Q_1=1` 本身仍由 Definition 1.3 允许；原论文后续 dyadic unit atom 可用常数尺度处理严格号，但**没有一个统一的 `cε` 正 exponent reserve**可供本项目的“fixed shrink absorbs all endpoint factors”论证使用。

因此正确表述是：

> advertised `A=ν-2ε` fixed split 和其固定指数 reserve 只在 `ν>=2ε` 后才成立；若采用 G853 的 repaired medium rule `ν>=4ε`，则安全且有 `A>=2ε` 的固定余量。不能把这个 fixed-reserve 结论反向声称为 literal source `ν` 全区间结论。

这也是为什么 G853 的 small/medium 分界是实质性的，而非行政性留白。

## 4. Proposition 5.2 四条件的 substitution 与严格余量

令 `t` 表示 slot 2 中 prime product 的 exponent。旧层取 `t=s`；improved 方案取 `t=s+v`。统一设

`Theta = θ(t)-20ε`,

`A=ν-2ε`,

`C=θ(t)-t-ν-18ε`,

`κ=7/32`.

于是 `A+t+C=Theta`。

### 条件 1

`Q1 < U x^(-ε)`.

左 exponent 为 `A=ν-2ε`，右 exponent 为 `ν-ε`，故固定 gap 恰为

`ε`.

这要求当前确实使用该正/零 cap；在 `A<0` 的 literal source 下端不能直接使用这一个 fixed split。

### 条件 2

左 exponent

`2ν+t+2C = 2θ(t)-t-36ε`.

由 anatomy 第一条

`θ(t) <= (1+t)/2`

得

`2θ(t)-t <=1`,

故左边至多 `1-36ε`。与原文右端 `1-8ε` 比，严格 gap 为

`28ε`.

### 条件 3

按 SOURCE_TRANSFER 的既定 residue 输入 `a^κ <= x^(κ+ε)`，左 exponent 至多

`κ+ε+ν+A+5t+2C`

`= κ+2θ(t)+3t-37ε`.

由 anatomy 第三条

`θ(t) <= 57/64-(3/2)t`

且 `κ=7/32`，有

`κ+2θ(t)+3t <= 2`.

所以左边至多 `2-37ε`；与 `2-15ε` 比，严格 gap 为

`22ε`.

### 条件 4

左 exponent 为

`2κ(ν+C-t)+ν+A+5t+2C`

`= 2κ(θ(t)-2t)+2θ(t)+3t-(38+36κ)ε`

`= 2κ(θ(t)-2t)+2θ(t)+3t-(367/8)ε`.

由 anatomy 第二条

`θ(t) <= (32-34t)/39`

且 `κ=7/32`，恰有

`2κ(θ(t)-2t)+2θ(t)+3t <=2`.

故左边至多 `2-(367/8)ε`；相对原文 `2-15ε` 的严格 gap 为

`(367/8-15)ε = (247/8)ε`.

数值分别为

`1.0e-10, 2.8e-9, 2.2e-9, 3.0875e-9`.

因此 SOURCE_TRANSFER §5 所列四个 **source-inequality reserves 是正确的**。这一结论对旧 `t=s` 和 improved `t=s+v` 使用同一套代数；两者的区别在于 factor caps 是否非负，而不是这四条 affine inequalities 本身。

## 5. improved slot-2 `t=s+v` 的实际适用域

在 expanded strip 中

`t=s+v` 满足

`1450009/9000000 <= t < 7/25`,

即

`0.161112111... <= t < 0.28`.

在此区间 anatomy minimum 为

- `θ(t)=(1+t)/2`，当 `t<=25/128`；
- `θ(t)=57/64-(3/2)t`，当 `t>=25/128`。

improved split 不再需要把 `p` 塞入 side slot，但必须有

`A=ν-2ε >=0`,

`C=θ(t)-t-ν-18ε >=0`.

在 G853 medium 域第一条自动加强为 `A>=2ε`。第二条给出真正的 improved applicability domain：

`ν <= θ(t)-t-18ε`.

若要求对 **全部** `ν<=1/3-4ε` 都统一合法，则必须进一步有

`t <= 107/480-(28/5)ε`

`= 8359374979/37500000000`

`≈0.2229166661067`.

而 expanded strip 本身允许 `t` 一直到 `0.28` 附近，所以 improved `t=s+v` 绝不能被写成“对 full second-prime strip、所有 medium ν 一律合法”。例如当 `t -> 7/25` 时，`C>=0` 只允许大约

`ν <= 61/320-18ε ≈0.1906249982`,

远低于 medium 上端约 `1/3`。

若恰有 `C=0`，Definition 1.3 允许 `Q_3=1` 的 unit endpoint，四条 Proposition 5.2 inequalities 仍有上述正余量；但 side-cap 本身没有正 exponent reserve。若项目需要“packet endpoint 扰动也由 fixed reserve 支付”，则应在调用 improved branch 时留 `C>=c>0`，或把 `Q_3=1` endpoint 单独处理，不能把 `C=0` 与 interior fixed-reserve cell 混写。

## 6. 对原问题的实际作用

1. **Route443 旧层的“完整第二素数区间由两 side slots 兜底”这一几何点可保留。** 其 uniform reserve 是显式的 `0.074999999`。
2. **Proposition 5.2 四个 source exponent 条件及 `ε,28ε,22ε,247ε/8` 余量可保留。** 它们不是只在 favorable gain region 成立。
3. **必须在正式 transfer statement 中显式写出 `ν` 域。** 若调用的是 G853 repaired Type-II branch，应写 `4ε<=ν<=1/3-4ε`（或实际采用的更窄 fixed-margin 版本）；不要把 literal source 下端 `ν=ε` 混入 `A=ν-2ε` 的 fixed split。
4. **improved `t=s+v` 只在 `C>=0`（最好 `C>=c>0`）的 cells 使用；full strip 的剩余部分仍由 old `t=s` assignment 覆盖。**

## 7. 本次未重证的输入

按任务边界，本次不重证：G851--G853 提供的 rough Siegel--Walfisz、material decomposition、1-bounded fusion/packet 结构；SOURCE_TRANSFER §4 的 ordered disjoint packet 使 slot-2 convolution 1-bounded；以及 residue growth `a^κ <= x^(κ+ε)`。本次只审指数与 strip 覆盖。

## 8. 最小后继任务

只需核对一次 Route443 的实际 caller/region certificate：

- old branch 是否始终继承 `ν>=4ε` 的 repaired medium 分类；
- improved branch 是否显式过滤 `C=θ(s+v)-(s+v)-ν-18ε` 为正并保留所需 fixed margin。

若两点都已在 caller 层保证，则 A019 的指数/全第二素数范围审计可升为无保留 PASS；若没有，只需补这两个 domain guards，无需重做积分或筛权分解。
