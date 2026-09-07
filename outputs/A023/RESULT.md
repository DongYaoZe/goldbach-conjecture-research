# A023 — 固定收缩损失与更强点的有理数转移

交付状态：FINAL

数学状态：**PASS（条件式）**。本次通过的是两个纯解析/代数转移步骤：

1. SOURCE_TRANSFER §8 的 positive-part shrink lemma 确实用同一个逐点界同时支付 level shrink 与新增 outer slice；在 §9 给出的实际 rising 条带上，归一化下筛函数 \(\phi\) 的单调性和 \(1/2\)-Lipschitz 性都成立，且总损失正是 \(\lambda(s_0^{-2}-s_1^{-2})\)。
2. 以任务明确允许导入的
   \[
   E_{\rm post}-(K(a_0)-1.9728)-\mathrm{loss}>
   \frac{59985903}{10^{12}}
   \]
   为前提，\(a_0=1.75099\to a_1=1.750984\) 的转移是纯有理数推论，最终严格余量大于 \(4.0278\times10^{-6}\)。

这里**不重新认证** Route442 的 baseline、\(E_{\rm post}\)、gain 或其积分器数值；因此“输入数值证书成立”仍是导入前提，而“本次转移证明通过”是本任务的独立结论。也不把该有限余量提升为完整受限定理或 binary Goldbach。

## 1. 实际 \(s,L\) 范围与 \(\phi\) 的单调/Lipschitz 性

SOURCE_TRANSFER §9 给出
\[
s_0=\frac19+10^{-6},\qquad
s_1=\frac{147}{1280}-3\cdot10^{-6},\qquad
\lambda=20\cdot10^{-10}=2\cdot10^{-9}.
\]
显然
\[
\frac19<s_0<s_1<\frac18.
\]
在整个条带上，
\[
\vartheta(s)=\min\left\{\frac{1+s}{2},\frac{32-34s}{39},\frac{57}{64}-\frac32s\right\}
=\frac{1+s}{2}.
\]
理由是
\[
\frac{32-34s}{39}-\frac{1+s}{2}
=\frac{25-107s}{78}>0
\]
（这里 \(s<1/8<25/107\)），并且
\[
\frac{57}{64}-\frac32s-\frac{1+s}{2}
=\frac{25}{64}-2s>0
\]
（这里 \(s<1/8<25/128\)）。

令
\[
u_0=\frac{\vartheta(s)-s}{s},\qquad
u_\lambda=\frac{\vartheta(s)-\lambda-s}{s},\qquad
v=\frac{L-s}{s},
\]
其中 SOURCE_TRANSFER §8 的外层范围为
\[
\frac12\le L\le \min\{1/a,\vartheta(s)\}\le\vartheta(s).
\]
由于 \(\vartheta(s)=(1+s)/2\)，
\[
u_0=\frac{1-s}{2s}<4
\]
（因为 \(s>1/9\)），同时 \(s<1/8\) 给出 \(u_0>7/2\)。又
\[
0<\frac\lambda s<18\cdot10^{-9},
\]
故
\[
3<u_\lambda<u_0<4.
\]
另一方面，\(L\ge1/2\) 与 \(s<1/8\) 给出
\[
v\ge\frac{1/2-s}{s}=\frac1{2s}-1>3,
\]
而 \(L\le\vartheta(s)\) 给出 \(v\le u_0<4\)。因此本次实际出现的全部第一层参数均位于 \((3,4)\)。

NUMERIC §7 在此区间给出
\[
\phi(u)=\frac{\log(u-1)}u.
\]
其导数为
\[
\phi'(u)
=\frac{u/(u-1)-\log(u-1)}{u^2}.
\]
设 \(g(u)=u/(u-1)-\log(u-1)\)。则
\[
g'(u)=-\frac{u}{(u-1)^2}<0.
\]
在右端点，\(g(4)=4/3-\log3>0\)；例如由 \(e^{4/3}>1+4/3+(4/3)^2/2>3\) 可得 \(\log3<4/3\)。故 \(g(u)>0\) 对 \(3<u<4\) 成立，从而 \(\phi\) 单调不减。

又因为 \(u>3\)，
\[
0\le\phi'(u)
=\frac1{u(u-1)}-\frac{\log(u-1)}{u^2}
\le\frac1{u(u-1)}<\frac16<\frac12.
\]
所以在实际参数区间上 \(\phi\) 是 \(1/2\)-Lipschitz（事实上常数可取 \(<1/6\)）。

## 2. positive-part 一次支付 level 与 outer slice

定义
\[
c_0=\frac4{s^2}[\phi(u_0)-\phi(v)]_+,
\qquad
c_\lambda=\frac4{s^2}[\phi(u_\lambda)-\phi(v)]_+.
\]
因为 \(u_\lambda<u_0\) 且 \(\phi\) 单调，\(\phi(u_\lambda)\le\phi(u_0)\)。函数 \(x\mapsto[x-B]_+\) 对每个固定 \(B\) 都单调且 1-Lipschitz，所以
\[
0\le
[\phi(u_0)-\phi(v)]_+-[\phi(u_\lambda)-\phi(v)]_+
\le \phi(u_0)-\phi(u_\lambda).
\]
由 \(1/2\)-Lipschitz 性及 \(u_0-u_\lambda=\lambda/s\)，
\[
0\le c_0-c_\lambda
\le \frac4{s^2}\frac12\frac\lambda s
=\frac{2\lambda}{s^3}.
\tag{A023.1}
\]

这已经包括新增 outer slice。确实若
\[
L\in(\vartheta(s)-\lambda,\vartheta(s)),
\]
则 \(v>u_\lambda\)，由 \(\phi\) 单调可得
\[
[\phi(u_\lambda)-\phi(v)]_+=0.
\]
因此不需要再另外加一项“切片宽度 \(\lambda\)”损失；若再加会双重计费。

## 3. 外权与固定收缩总损失

SOURCE_TRANSFER §8 的旧外权至多
\[
W(s)\le
\int_{1/2}^{\min(1/a,\vartheta(s))}
\frac{dL}{L(1-L)}
\le
\int_{1/2}^{(1+s)/2}\frac{dL}{L(1-L)}.
\]
右端恰为
\[
\log\frac{1+s}{1-s}
=\log\left(1+\frac{2s}{1-s}\right)
\le\frac{2s}{1-s}.
\]
因为 \(s<1/8\)，故
\[
W(s)<\frac{2/8}{7/8}=\frac27<1.
\tag{A023.2}
\]
所以由 (A023.1)
\[
\mathrm{Loss}_{\rm rise}
\le\int_{s_0}^{s_1}\frac{2\lambda}{s^3}\,ds
=\lambda(s_0^{-2}-s_1^{-2}).
\]
用确切分数
\[
s_0=\frac{1000009}{9000000},\qquad
s_1=\frac{459363}{4000000},\qquad
\lambda=\frac1{500000000}
\]
得到
\[
\boxed{
\lambda(s_0^{-2}-s_1^{-2})
=\frac{2183751251986000}{211018164044676005627289}
\approx1.03486411318\times10^{-8}.}
\tag{A023.3}
\]
这与 SOURCE_TRANSFER §9 给出的 explicit loss 完全一致。

需要特别区分：NUMERIC (442.5) 写出的
\[
\frac{69414999}{1240533009800000}<5.596\times10^{-8}
\]
是 Route442 自身第一层条带的 \(\mathcal L_\lambda\)；SOURCE_TRANSFER §9 的 (A023.3) 是“present rising certificate”的另一条带。两个 loss 不应视作同一个数。任务第二部分允许直接导入 (442.6) 的总余量，因此这里无需、也不应把二者互换。

## 4. \(K(a_1)-K(a_0)\) 的转移

取
\[
a_0=1.75099=\frac{175099}{100000},\qquad
a_1=1.750984=\frac{218873}{125000},
\]
于是
\[
\delta:=a_0-a_1=\frac3{500000}>0.
\]

Route442 §8 使用的分解可写成
\[
K(a)=K_0(a)-D(a),
\]
其中 \(D(a)\) 是由 \(\Delta(L)\ge0\) 产生的非负修正，并且当 \(a\) 减小时外层上限 \(1/a\) 向外扩张。因此 \(a_1<a_0\) 给出
\[
D(a_1)\ge D(a_0),
\]
从而
\[
\boxed{K(a_1)-K(a_0)\le K_0(a_1)-K_0(a_0).}
\tag{A023.4}
\]

对基线部分，Route442 §8 的闭式差分为
\[
K_0(a_1)-K_0(a_0)
=4\left[
\delta+\log\left(1+\frac\delta{a_1-1}\right)
\right].
\]
应用 \(\log(1+t)\le t\)（\(t>0\)），
\[
\begin{aligned}
K_0(a_1)-K_0(a_0)
&\le4\delta\left(1+\frac1{a_1-1}\right)\\
&=\frac{4a_1(a_0-a_1)}{a_1-1}\\
&=\boxed{\frac{218873}{3911375000}}\\
&\approx5.59580710108\times10^{-5}.
\end{aligned}
\tag{A023.5}
\]
全部是初等代数和有理数运算，不调用积分器。

## 5. 纯有理数余量与 \(a_1\) 支撑

按任务规定导入而不重证
\[
E_{\rm post}-(K(a_0)-1.9728)-\mathrm{loss}
>\frac{59985903}{10^{12}}.
\tag{A023.input}
\]
由 (A023.4)–(A023.5)，
\[
\begin{aligned}
&E_{\rm post}-(K(a_1)-1.9728)-\mathrm{loss}\\
&>\frac{59985903}{10^{12}}
-\frac{218873}{3911375000}\\
&=\boxed{\frac{126034890773}{31291000000000000}}\\
&\approx4.027831989166214\times10^{-6}.
\end{aligned}
\]
而
\[
\frac{126034890773}{31291000000000000}
-4.0278\times10^{-6}
=\frac{1000973}{31291000000000000}>0.
\]
故严格核验得到
\[
\boxed{E_{\rm post}-(K(a_1)-1.9728)-\mathrm{loss}>4.0278\times10^{-6}.}
\tag{A023.6}
\]

最后检查 gain 的外层支撑。因为 \(a_1<a_0\)，
\[
\frac1{a_1}>\frac1{a_0}.
\]
所以任何在旧点满足 \(L<1/a_0\) 的保留区域，在新点自动仍满足 \(L<1/a_1\)。因此 Route442 §8 所说的原 gain 区域以及与其配套的 shrink-loss 区域在 \(a_1\) 处都仍被允许；无需缩小几何区域，也无需重算 gain。

## 6. 结论与输入边界

**本次独立通过：**

- \(\phi\) 在实际出现的所有参数上都位于公式区间 \((3,4)\)，且单调并为 \(1/2\)-Lipschitz；
- positive-part 截断合法，并确实把 level shrink 与 \(L\in(\vartheta(s)-\lambda,\vartheta(s))\) 的 outer slice 一次性统一支付；
- SOURCE_TRANSFER §9 rising 条带的固定损失精确为 (A023.3)；
- 在导入 (A023.input) 后，\(a_0\to a_1\) 的 \(K\)-差分由 \(K_0\)-差分控制；
- 纯有理数算术给出严格余量 \(>4.0278\times10^{-6}\)；
- 原 gain 外层支撑在 \(a_1\) 处保持有效。

**本次未重证：** Route442 的积分器、baseline 区间、\(E_{\rm post}\) 下界、\(\Delta(L)\ge0\) 的数值/解析证书，以及 (442.6) 本身的来源正确性。这些是任务明确要求导入而非再次认证的输入。

因此 A023 对原问题的实际作用是：**只要 Route442 的输入数值证书按其声明成立，则固定收缩会计与从 1.75099 到 1.750984 的更强点转移没有额外缺口。**
