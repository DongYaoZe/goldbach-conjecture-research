# Route442 数值证书的数学定义（只读摘录）

# 原件：outputs/PARENT_2026-09-05_POSTPEAK/RESULT.md

以下是准备任务时的原文摘录，保留原章节编号。原作者的“proved/PASS”是待本批审查的历史状态，不代表本批验收。

## 2. 符号和证据边界

写
\[
\phi(u)=\frac{f(u)}{2e^\gamma},\qquad
\Phi(u)=\frac{F(u)}{2e^\gamma},
\]
其中 \(f,F\) 是标准一维线性筛函数。使用的微分关系是
\[
(uf(u))'=F(u-1),\qquad (uF(u))'=f(u-1).
\]
其文献接口见 Matomäki–Zuniga Alterman 的
[Weighted sieves with switching](https://arxiv.org/abs/2405.19063)。
本轮下面的正系数展开、导数估计及缩量损失界均有完整推导，不主张文献新颖性。

沿用 G895 的已给定基线定义
\[
K(a)=K_0(a)-\int_{1/2}^{1/a}
\frac{\Delta(L)}{L(1-L)}\,dL,\qquad
K_0(a)=4(2-a-\log(a-1)),
\]
以及
\[
\Delta(L)=4\int_{\max(1/9,\,2L-1)}^{19/96}
\frac{\phi(\vartheta(s)/s-1)-\phi(L/s-1)}{s^2}\,ds,
\]
\[
\vartheta(t)=\min\left\{\frac{1+t}{2},
\frac{32-34t}{39},\frac{57}{64}-\frac32t\right\}.
\]
在本轮邻域内，\(\Delta(L)\ge0\)。基线积分的六段反序表达式取自 G895/G896 的数学定义；**本轮独立实现其求值算法，没有重新声称已复核整条 G851–G895 分布证明。**

外部解析输入仍包括 Lichtman 的
[Proposition 5.2 所在原文](https://arxiv.org/abs/2309.08522)，
以及 Runbo Li 的
[Theorem 1.1](https://doi.org/10.59277/mrar.2026.28.78.1.2.39)
给出的固定偶数下界
\[
D_{1,2}(N)\ge 1.9728\,C(N)\frac{N}{(\log N)^2}.
\]
2026-09-05 已打开上述主来源记录，并直接读取本地 Lichtman TeX 中 Proposition 5.2 的系数假设及四条约束。打开出版记录不等于重证所引论文。


## 3. 一个无需积分求值的正系数展开

令
\[
I(u)=\int_2^{u-1}\frac{\log(t-1)}t\,dt,\qquad 3\le u\le5.
\]
此时
\[
\Phi(u)=\frac{1+I(u)}u.
\]
置
\[
w=\frac{u-3}{u-1}\in[0,1/2].
\]
先以 \(y=t-1\) 代换，再取 \(z=(y-1)/(y+1)\)，得到
\[
I(u)=2\int_0^w\frac{\operatorname{arctanh}z}{1-z}\,dz
=\sum_{j=2}^{\infty}c_jw^j,
\]
其中
\[
c_j=\frac2j\sum_{\substack{1\le m<j\\m\ {\rm odd}}}\frac1m.
\]
幂级数在 \(0\le w\le1/2\) 上一致收敛，故逐项相乘、积分合法。

因为所有项非负，而且奇数项数不超过 \(j/2\)，
\[
0<c_j\le1.
\]
因此对每个整数 \(M\ge2\)，
\[
0\le I(u)-\sum_{j=2}^M c_jw^j
\le \frac{w^{M+1}}{1-w}.
\tag{442.1}
\]
这是一条完整的解析引理。检查程序以 \(M=64\) 使用它；不调用原 G1032 的积分器。

程序内所有对数也通过
\[
\log x=2\sum_{k=0}^{m-1}\frac{z^{2k+1}}{2k+1}+R_m,
\qquad z=\frac{x-1}{x+1},
\]
\[
|R_m|\le
\frac{2|z|^{2m+1}}{(2m+1)(1-|z|^2)}
\tag{442.2}
\]
包围。因而数值证书只需要区间四则运算、整数幂和明确尾项，不依赖浮点对数求值。


## 4. 导数单调性及纯有理数正性证书

设
\[
J(u)=1+I(u),\qquad
H(u)=J(u)-\frac{u\log(u-2)}{u-1}.
\]
则
\[
-\Phi'(u)=\frac{H(u)}{u^2}.
\]
直接微分得
\[
H'(u)=
-\frac{u}{(u-1)^2}
\left(\frac{u-1}{u-2}-\log(u-2)\right).
\]
对于 \(y=u-2\in[1,3]\)，函数 \(1+1/y-\log y\) 严格递减，
且其末端为 \(4/3-\log3>0\)。后一个不等式也可由严格凸函数
\(1/t\) 在 \([1,3]\) 上的梯形上界得到。

所以 \(H\) 严格递减。由 (442.1) 取 \(M=16\)，由 (442.2) 取 \(m=16\)，在 \(u=5,w=1/2\) 处只用有理数计算便得到
\[
H(5)>
\frac{742180838533222020893}{22611769581924620697600}
>\frac1{32}.
\]
第一处可以写成非严格下界而不影响结论；后面的 \(>1/32\) 是精确有理数比较。

于是 \(H(u)>0\)，且
\[
\frac{d}{du}\frac{H(u)}{u^2}
=\frac{H'(u)}{u^2}-\frac{2H(u)}{u^3}<0.
\]
综上，
\[
-\Phi'(u)\text{ 在 }[3,5]\text{ 上严格递减},\qquad
-\Phi'(u)>\frac1{800}.
\tag{442.3}
\]

这同时给出新的更紧分段下界：每个导数小区间直接取右端点的已认证值即可，不必对整个小区间中的多个相关表达式分别取最坏值。


## 5. 后峰区域及源条件核验

取
\[
\varepsilon=10^{-10},\quad
\lambda=20\varepsilon=2\cdot10^{-9},\quad
\delta=10^{-6},
\]
\[
s_0=0.11251,\qquad
s_\times=\frac{147}{1280}+\frac{\lambda}{5},\qquad
s_1=\frac7{50}.
\]
区域 \(\mathcal R\) 的上界为
\[
v\le\frac{25}{96}-\frac43s-\delta;
\]
当 \(s_0\le s\le s_\times\) 时，下界为
\[
v\ge\frac{25}{128}-s+\delta;
\]
当 \(s_\times\le s\le s_1\) 时，下界为
\[
v\ge\frac{19}{160}-\frac s3-\frac{2\lambda}{15}+\delta.
\]
两段下界在 \(s_\times\) 严格相等。

在整个区域上
\[
\vartheta(s)=\frac{1+s}{2},\qquad
\vartheta(s+v)=\frac{57}{64}-\frac32(s+v).
\]
定义
\[
u_0=\frac{\vartheta(s)-\lambda-s-v}{v},\qquad
u_1=\frac{\vartheta(s+v)-\lambda-s-v}{v}.
\]
精确有理数检验证实 \(3<u_0<u_1<5\)、\(1/20<v<s\)，且所有点严格位于峰值之后。

对强源赋值
\[
Q_2=\ell p,\quad
\log_xQ_1=\nu-2\varepsilon,\quad
\log_xQ_3=\vartheta(s+v)-\lambda-(s+v)-\nu+2\varepsilon
\]
及 \(4\varepsilon\le\nu\le1/3-4\varepsilon\)，程序逐顶点检查原文四条指数约束。这里每个区域分片的分支已固定；乘去正分母以后，约束均为仿射不等式，所以顶点核验能控制整片区域。

例如，
\[
\min\log_xQ_3=\frac{162479}{15000000000}>0,\qquad
\min(\vartheta(s+v)-\vartheta(s))=\frac3{2000000}>0.
\]
所有详细储备列在 certificate.json。

**范围限制：**这证明保留区域内该赋值的指数合法性。它不单独证明所有剩余第二素数区间的完整分布估计，也不单独证明带有实际筛权的系数分解具有所需独立性；后两项仍属于完整解析接口的审查内容。


## 6. 独立增益下界

令
\[
W_\lambda(s)=\log\frac{1+s-2\lambda}{1-s+2\lambda},
\]
\[
E_{\rm post}=4\iint_{\mathcal R}
W_\lambda(s)\frac{\Phi(u_0)-\Phi(u_1)}{sv^2}\,dv\,ds.
\]
程序使用两个分片各 \(128\times128\) 个内接有理矩形。由于 \(u_0,u_1\) 在两变量上均递减，每个矩形中的共同积分区间可由端点严格界定；为空时舍去该格，非负性保证方向正确。

导数下界使用 (442.1)–(442.3) 重新构造的 256 段常数下包络。保留 31,774 格，舍去 994 个共同区间为空的格；保留面积为
\[
\frac{1293762146855861179}{3200000000000000000000}.
\]
得到一个有限下界和 \(L_{\mathcal R}\)，满足
\[
E_{\rm post}\ge L_{\mathcal R}
>0.000660795521136.
\tag{442.4}
\]

注意：程序包围的是 \(L_{\mathcal R}\)，**没有给出完整积分 \(E_{\rm post}\) 的上界**。原 G1032 第 7.2 节把同类下界和的极窄包围区间写成了整个 \(E_{\rm post}\) 的包围区间；本轮在父级记录中纠正此处，不重写冻结子结果。下界方向足以用于最终减法。


## 7. 显式支付第一层缩量损失

第二层的旧上界参数使用 \(\vartheta(s)-\lambda\)，因此望远镜重组时应定义
\[
d_s=\vartheta(s)-\lambda-s.
\]
若仍把它与未经缩量的旧系数 \(K(a)\) 比较，必须计入第一层下界降低的损失；不能将固定 \(\lambda\) 当成随 \(N\) 消失的 \(o(1)\)。

只在展开的第一素数条带 \(s_0\le s\le s_1\) 中更换下界，其余第一层保持原估计。条带内旧、新两个第一层参数均属于 \((3,4)\)，且
\[
\phi(u)=\frac{\log(u-1)}u,\qquad
0\le\phi'(u)\le\frac1{u(u-1)}\le\frac12.
\]
因此
\[
\phi\!\left(\frac{\vartheta(s)-s}{s}\right)
-\phi\!\left(\frac{\vartheta(s)-\lambda-s}{s}\right)
\le\frac{\lambda}{2s}.
\]
又有 \(0<W_\lambda(s)<1\)，故完整条带的损失至多
\[
\begin{aligned}
\mathcal L_\lambda
&\le4\int_{s_0}^{s_1}\frac{W_\lambda(s)}{s^2}
\frac{\lambda}{2s}\,ds\\
&\le\lambda(s_0^{-2}-s_1^{-2})\\
&=\frac{69414999}{1240533009800000}
<5.596\cdot10^{-8}.
\end{aligned}
\tag{442.5}
\]

所以正确的候选比较为
\[
K(a)+\mathcal L_\lambda-E_{\rm post},
\]
而不是直接忽略 \(\mathcal L_\lambda\)。

这是一个保守且足够的修补。它不意味着每份旧文稿都存在不可修补的错误；但像 Route434 那样只剩 \(10^{-11}\) 量级余量的陈述，需要单独检查其缩量会计，不能直接套用本轮的通过结论。


## 8. 原点与更强点的系数证明

独立基线求值使用区间 Taylor 系数自动微分和复合 Simpson 余项：
\[
\left|\int_{\text{panel}}g-S_{\text{panel}}\right|
\le \frac{h^5}{2880}\sup|g^{(4)}|.
\]
其中第四阶 Taylor 系数为 \(g^{(4)}/24\)，所以程序中的余项因子为 \(h^5/120\)。所有对数使用 (442.2)，没有导入 G896 或 G1032 的 Python 模块。

在 \(a_0=1.75099\) 处，
\[
K(a_0)-1.9728
\in[0.0006007536521600194,\,
      0.0006007536615651691].
\]
这是向外放宽后的展示区间。与原 G896 的结果相容。

合并 (442.4)、(442.5)，实际区间证书给出
\[
E_{\rm post}-(K(a_0)-1.9728)-\mathcal L_\lambda
>0.000059985903.
\tag{442.6}
\]
比原发现程序所得下界更大的余量来自更紧的导数证书；本轮没有扩大几何区域。

现在取
\[
a_1=\frac{218873}{125000}=1.750984.
\]
因为 \(\Delta(L)\ge0\)，且 \(a_1<a_0\)，
\[
K(a_1)-K(a_0)\le K_0(a_1)-K_0(a_0).
\]
利用 \(\log(1+t)\le t\)，
\[
K_0(a_1)-K_0(a_0)
\le\frac{4a_1(a_0-a_1)}{a_1-1}
=\frac{218873}{3911375000}.
\]
保留区域的 \(L\) 上限原已小于 \(1/a_0\)，当然也小于 \(1/a_1\)，故增益及缩量损失都可以原样使用。

把 (442.6) 向下取成确切有理数 \(59985903/10^{12}\)，得到
\[
\begin{aligned}
&E_{\rm post}-(K(a_1)-1.9728)-\mathcal L_\lambda\\
&>\frac{59985903}{10^{12}}
-\frac{218873}{3911375000}\\
&=\frac{126034890773}{31291000000000000}\\
&>4.0278\cdot10^{-6}.
\end{aligned}
\tag{442.7}
\]
这是纯有理数推论，无需第二次积分求值。
