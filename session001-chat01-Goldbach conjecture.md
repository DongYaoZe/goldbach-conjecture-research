可以，而且我已经按“研究级尝试”做了第一轮。先把结论说清楚：**截至 2026 年 8 月 28 日，我没有得到强哥德巴赫猜想的证明或反例；当前数学界也仍未解决它。** 2026 年 7 月 Bhowmik–Grimmelt 的最新综述仍明确称 binary Goldbach “remains unanswered”，并记录验证范围到 \(4\times10^{18}\)。([arXiv][1])

但这轮尝试不是停在“这是未解问题”。我把两个最自然的证明方向一路推到了一个相当明确的断点，并得到一个我认为值得继续追的 Fourier/Cramér-model 归约。

## 一、先尝试证伪：找一个同余 obstruction

强哥德巴赫说，对每个偶数 \(N\ge4\)，存在素数 \(p,q\) 使

$$
N=p+q.
$$

第一种反例构造思路自然是：能否选择一个偶数 \(N\)，让所有候选 \(N-p\) 都因为某种模 \(m\) 的原因成为合数？

这条路基本被局部分析否掉了。

Hardy–Littlewood 对加权表示数

$$
r_2(N)=\sum_{n_1+n_2=N}\Lambda(n_1)\Lambda(n_2)
$$

预测

$$
r_2(N)\sim \mathfrak S(N)N,
$$

其中偶数 \(N\) 的奇异级数是

$$
\mathfrak S(N)
=
2C_2
\prod_{\substack{p\mid N\\p>2}}
\frac{p-1}{p-2},
$$

$$
C_2=\prod_{p>2}
\left(1-\frac1{(p-1)^2}\right).
$$

特别重要的是

$$
\boxed{\mathfrak S(N)\ge2C_2>0}
$$

对**每一个偶数 \(N\)** 都成立。事实上，\(N\) 多一个奇素因子，乘上的还是一个 \(>1\) 的因子。也就是说，同余条件不会制造“坏的”偶数；从局部角度看，它们反而往往增加表示数。2026 年的综述正是从这个奇异级数得到“所有偶数都应有很多表示”的预测。([Academus][2])

所以如果存在反例，它必须是一种非常微妙的**全局素数相关性异常**，而不是有限个模数可以解释的 obstruction。

这使我目前明显更倾向于“猜想为真”而不是存在一个隐藏的同余反例。

---

# 二、最直接的筛法证明：几乎成功，但精确撞上 parity barrier

固定一个很大的偶数 \(N\)，考虑

$$
\mathcal A_N
=
\{\,N-p:\ p\le N-\sqrt N,\quad p\ {\rm prime}\,\}.
$$

我们想从中找到素数。

把所有不超过

$$
z=\sqrt N
$$

的素因子筛掉。

关键观察非常简单，却很强：

如果

$$
1<a<N,\qquad (a,\prod_{q\le\sqrt N}q)=1,
$$

那么 \(a\) 不可能是合数，因为任何合数 \(a<N\) 都有某个素因子

$$
q\le\sqrt a<\sqrt N.
$$

因此：

$$
\boxed{
S(\mathcal A_N,\sqrt N)>0
\quad\Longrightarrow\quad
N=p+q
}
$$

其中 \(p,q\) 都是素数。

也就是说，**Goldbach 被精确地变成了一个下界筛问题。**

对于素数 \(q\nmid N\),

$$
q\mid N-p
\quad\Longleftrightarrow\quad
p\equiv N\pmod q.
$$

而素数在模 \(q\) 的 \(q-1\) 个非零剩余类中大致均匀分布，所以每筛一个 \(q\)，约删掉

$$
\frac1{q-1}
$$

的候选。

因此启发式余量是

$$
\frac{N}{\log N}
\prod_{q\le\sqrt N}
\left(1-\frac1{q-1}\right)
\asymp
\frac{N}{(\log N)^2},
$$

正好与 Hardy–Littlewood 的数量级一致。

看起来已经很接近证明。

### 真正出问题的地方

Bombieri–Vinogradov 型结果允许我们平均控制素数在等差数列中的分布，模数大致到

$$
D=N^{1/2-o(1)}.
$$

线性筛的关键参数是

$$
s=\frac{\log D}{\log z}.
$$

但 Goldbach 要一直筛到

$$
z=N^{1/2},
$$

于是

$$
s\approx
\frac{\frac12\log N}{\frac12\log N}
=1.
$$

而线性筛的**下界函数在 \(s\le2\) 时为零**。

也就是：

$$
\boxed{
\text{真实余量预计很多，但筛法无法证明其中至少有一个。}
}
$$

如果我们退一步，只筛到

$$
z=N^{1/4-\varepsilon},
$$

那么

$$
s>2
$$

了，下界筛开始能给正结果。

可是这时候一个幸存的 \(N-p\) 可能是

$$
q_1q_2,
\qquad
q_1,q_2>N^{1/4-\varepsilon},
$$

所以只能逼近

$$
N=p+P_2.
$$

这不是巧合：这正是**陈景润定理自然停在 \(1+2\)** 的结构原因。陈氏定理证明了充分大的偶数是一个素数加一个素数或半素数。([ScienceDirect][3])

所以我在这里可以相当明确地说：

> 单纯提高传统筛法的常数、重新安排 inclusion–exclusion，几乎肯定不会证明 Goldbach。必须额外得到某种能够识别 \(\Omega(n)\) 奇偶性的资讯。

这就是 parity problem。

---

# 三、改走圆法：把猜想写成一个 Fourier 系数

令

$$
S_N(\alpha)=\sum_{n\le N}\Lambda(n)e(\alpha n),
\qquad
e(x)=e^{2\pi ix}.
$$

那么

$$
r_2(N)
=
\int_0^1S_N(\alpha)^2e(-N\alpha)\,d\alpha.
$$

把单位圆分成 major arcs 和 minor arcs。

major arcs 已经能给出

$$
\mathfrak S(N)N
$$

这样的正主项。

因此假设 \(N\) 是一个巨大反例，那么必然发生

$$
\boxed{
\text{minor arcs / secondary terms
几乎精确地抵消掉一个大小 }\asymp N
\text{ 的正主项。}
}
$$

这是一种极端事件。

2026 年 Bhowmik–Grimmelt 对 major arcs 甚至给出了新的 fully explicit formula；Pintz 的结构分析则证明目前可能的 Goldbach 反例集合满足

$$
|\mathcal E(X)|<X^{0.72}.
$$

所以不是仅仅“几乎所有偶数”：当前结果已有真正的 power saving。([Academus][2])

但

$$
X^{0.72}>0
$$

当然仍允许非常稀疏、甚至孤立的反例。

---

# 四、我得到的一个比较干净的“充分条件”

这里出现了一条我认为值得真正继续研究的路线。

2026 年最新版 Grimmelt–Teräväinen 工作证明，在某些参数范围内，素数的 von Mangoldt 函数可以在 Fourier 意义下用“无小素因子的数”组成的 Cramér model

$$
r_P(n)=
\prod_{p<P}
\left(1-\frac1p\right)^{-1}
\mathbf 1_{p\nmid n}
$$

进行 power-saving 逼近。

他们得到的简化形式之一是

$$
\sup_\alpha
\left|
\sum_{N/2<n\le N}
(\Lambda(n)-r_P(n)-E(n))e(\alpha n)
\right|
\ll NR^{-1/3}.
$$

而且他们明确指出：这类非负 Cramér model 在 additive problems 中特别有用。([arXiv][4])

于是我尝试问：

**Fourier approximation 究竟强到什么程度，就足够直接推出 Goldbach？**

设在中央区间 \(I\) 上

$$
f(n)=\Lambda(n)-r_P(n),
$$

并假设我们能做到

$$
\boxed{
\|\widehat f\|_\infty
=o\!\left(\sqrt{\frac{N}{\log N}}\right).
}
\tag{A}
$$

那么

$$
\Lambda*\Lambda-r_P*r_P
=
f*\Lambda+r_P*f.
$$

所以对固定 \(N\),

$$
\begin{aligned}
|(\Lambda*\Lambda)(N)-(r_P*r_P)(N)|
&\le
\|\widehat f\|_\infty
\left(
\|\widehat\Lambda\|_1+
\|\widehat{r_P}\|_1
\right)\\
&\le
\|\widehat f\|_\infty
\left(
\|\Lambda\|_2+
\|r_P\|_2
\right)
\end{aligned}
$$

由 Cauchy–Schwarz 和 Parseval。

而

$$
\|\Lambda\|_2\ll\sqrt{N\log N},
$$

同时 Cramér rough-number model 也满足类似数量级

$$
\|r_P\|_2\ll\sqrt{N\log N}.
$$

所以 (A) 会给出

$$
(\Lambda*\Lambda)(N)
=
(r_P*r_P)(N)+o(N).
$$

另一方面 rough-number convolution 可以用基本筛法估计为

$$
(r_P*r_P)(N)
\sim\mathfrak S(N)N,
$$

且

$$
\mathfrak S(N)\gg1.
$$

于是

$$
(\Lambda*\Lambda)(N)>0
$$

对充分大偶数成立。

\(\Lambda\) 还包含高次素数幂，但这些贡献只有 \(o(N)\)，再减掉即可得到真正的

$$
N=p+q.
$$

所以我们得到一个很明确的研究性归约：

$$
\boxed{
\textbf{如果能把素数与合适的 rough-number model 的统一 Fourier 误差压到平方根尺度，Goldbach 就会随之成立。}
}
$$

这不是 Goldbach 的同义改写；它是一条具体的、可比较当前技术强弱的充分条件。

---

# 五、而当前技术离这个目标有多远？

这点非常有意思。

Grimmelt–Teräväinen 2026 结果给的是

$$
NR^{-1/3}.
$$

在其简化定理给出的参数中，

$$
R^{40}\le P\le N^{1/5},
$$

因而即使取参数上限量级，也只有大约

$$
R\lesssim N^{1/200}.
$$

所以该形式的 Fourier error 约是

$$
N^{1-1/600}=N^{599/600},
$$

而上面的简单 pointwise Goldbach 归约希望达到的尺度大约是

$$
N^{1/2}(\log N)^{-1/2}.
$$

也就是说指数层面仍差接近

$$
\boxed{\frac12}.
$$

这解释了为什么最新的 power-saving Fourier approximation 足够证明**exceptional-set theorem**，却还不能从“几乎所有 \(N\)”跳到“每个 \(N\)”。

Grimmelt–Teräväinen 自己的论文也非常清楚地说，目前的结果仍然是 exceptional-set 类型，而任何进一步突破会触及 binary Goldbach 或 twin prime 级别的困难。([arXiv][4])

---

# 六、为什么三素数能证明，两素数却不行？

这也是这次尝试中最值得强调的结构。

Helfgott 已证明弱哥德巴赫：

$$
\boxed{\text{每个大于 5 的奇数都是三个素数之和。}}
$$

他的证明使用圆法、大筛和 exponential sums。

三元卷积

$$
S(\alpha)^3
$$

多出来的一个 \(S(\alpha)\) 给 minor arcs 很大的平均化余地。

二元问题只有

$$
S(\alpha)^2.
$$

这个少掉的一次卷积恰好使得“平均控制”不足以转化为每一个 Fourier coefficient 的正性。

从 additive combinatorics 的语言看也一样：

> 三个稀疏伪随机集合相加往往可以覆盖全部允许的整数；两个稀疏集合相加则允许非常小的孔洞。

所以 weak Goldbach 的证明不能简单“优化一下常数”就降成 strong Goldbach。

---

# 七、证伪方面，目前我没有看到一个可信方向

反例 \(N\) 必须同时满足：

$$
r'_2(N)=0,
$$

尽管 Hardy–Littlewood 预测

$$
r'_2(N)
\sim
\mathfrak S(N)
\frac{N}{(\log N)^2},
$$

且

$$
\mathfrak S(N)\ge2C_2>0.
$$

计算又已经排除了

$$
N\le4\times10^{18}.
$$

([Academus][2])

因此一个反例需要的不是“表示数碰巧很小”，而是从预计越来越大的

$$
\asymp\frac{N}{\log^2N}
$$

一路异常跌到精确的零。

当然，概率论直觉不能当证明。但它让我认为**主动构造反例**目前比寻找 parity-breaking/Fourier 新估计更不像一条有希望的路线。

---

# 我这一轮真正得到的研究判断

目前我会把精力按这个优先级继续投入：

1. **Cramér-model / Fourier approximation 路线。**
   2025–2026 的 Grimmelt–Teräväinen 技术是非常新的，并且与 binary additive problems 直接相关。重点不是奢望一步达到 \(N^{1/2}\)，而是寻找能否避免我上面那个粗糙的
   \(\|\widehat f\|_\infty\|\widehat\Lambda\|_1\)
   损失，用 frequency localization、major/minor decomposition 或 weighted \(L^2\) 把所需阈值大幅放宽。

2. **Pintz/Bhowmik–Grimmelt 的 generalized singular series。**
   最新分析表明，危险的 \(L\)-函数零只有当相关 conductors 大致整除 \(CN\) 时才能产生大的 secondary term。([Academus][2])
   这里可能存在一个“对固定 \(N\) 利用其因子结构，而不是对 \(N\) 求平均”的突破口。

3. **parity-breaking 信息。**
   Helfgott–Radziwiłł 已经证明一些真正突破传统 parity barrier 的 Liouville 相关结果，但距离 Goldbach 所要求的 uniform shifted-prime parity control 仍很远。([arXiv][5])

所以，这一轮我没有“解决 Goldbach”，但我们已经把问题从一句开放猜想压缩到了几个非常具体的技术缺口。尤其是上面的 **rough-number model + pointwise Fourier approximation** 归约，我认为可以作为后续认真推演的主线，而不是再去尝试几十种已经注定撞 parity barrier 的初等筛法变体。

[1]: https://arxiv.org/abs/2607.27282?utm_source=chatgpt.com "The exceptional set of the Goldbach problem"
[2]: https://academ.us/article/2607.27282/ "[2607.27282] The exceptional set of the Goldbach problem - Academus scientific article reader"
[3]: https://www.sciencedirect.com/science/article/pii/S0022314X23002044?utm_source=chatgpt.com "On the sum of a prime and a square-free number with divisibility conditions - ScienceDirect"
[4]: https://arxiv.org/html/2508.16400v2 "The exceptional set in Goldbach’s problem with two Chen primes"
[5]: https://arxiv.org/abs/2103.06853?utm_source=chatgpt.com "Expansion, divisibility and parity"
