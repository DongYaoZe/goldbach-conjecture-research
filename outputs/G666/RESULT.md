# G666 RESULT — hostile promotion audit of target-sieved Möbius BV and Route326 H4 ratio deletion

Date: 2026-08-31  
Durable child: `goldbach-g666-260831`  
Logical session: `s_b74a1eb8037f905ee8b004d1`

## Verdict

\[
\boxed{\textbf{PASS WITH STATEMENT REPAIRS}}
\]

The hostile audit finds **no fatal defect** in the G644 + strict-blind G654 target-sieved Möbius Bombieri--Vinogradov theorem or in its Route326 H4 ratio attachment. Every essential analytic hypothesis can be met uniformly for a fixed adversarial polynomial-size target, and the exact H4 ratio inequality is correct.

Two theorem-facing repairs should be made when promoting the component:

1. Granville--Shao Theorem 2.1's prime-supported hypothesis contains the exact extra denominator `log(x/y)`; project summaries that merely say “prime-supported BV with arbitrary logarithmic saving” should explicitly budget this factor. It is harmless because `log(x/y)=O(log log x)` and classical prime BV is available with arbitrary fixed-log slack.
2. The final root-minus-log modulus exponent `B` should be allowed to depend on the fixed target-polynomiality exponent and on the fixed endpoint/smooth-weight budget. In the H4 attachment that polynomiality exponent is uniform only after fixing a strict macroscopic cell and a fixed `eta<1` in the inherited survivor `de<Y^eta`.

These are **statement/quantifier repairs**, not route failures.

The audit also finds a small strengthening: the final **raw** target-sieved Möbius theorem need not restrict to `(q,c)=1`; centered Granville--Shao already covers all moduli in reduced residues, and the principal term for arbitrary `q` is controlled by the same target-Mertens lemma with enlarged target `cq`.

The Route326 component therefore remains hostile-source-legal. States failing the ratio gate remain open; whole H4 remains open; Goldbach remains open.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

---

## 1. Strongest source-legal target-sieved Möbius theorem

Let

\[
f_c(n)=\mu(n)1_{(n,c)=1},\qquad c\ne0.
\]

### Theorem G666.A — all-modulus reduced-residue maximal target-sieved Möbius BV

Fix `A,K>0`. There is a fixed `B=B(A,K)>0` such that, uniformly for all sufficiently large `x` and all nonzero integers `c` with

\[
|c|\le x^K,
\]

one has

\[
\boxed{
\sum_{q\le x^{1/2}(\log x)^{-B}}
\max_{\substack{r\pmod q\\(r,q)=1}}
\max_{z\le x}
\left|
\sum_{\substack{n\le z\\n\equiv r\pmod q\\(n,c)=1}}
\mu(n)
\right|
\ll_{A,K}
\frac{x}{(\log x)^A}.
}
\tag{1}
\]

This is slightly stronger than the G644/G654 displayed theorem because no condition `(q,c)=1` is needed in (1). Only the residue must be reduced, exactly as in Granville--Shao.

More generally, if a `q`-dependent family `W_q` supported in `[1,x]` satisfies

\[
\|W_q\|_\infty+\operatorname{Var}(W_q)
\le(\log x)^C
\tag{2}
\]

for one fixed `C`, then after replacing `B` by a fixed `B=B(A,K,C)` the same estimate holds with `W_q(n)` inserted.

**Classification:** `proved component theorem`, literature-dependent through the published Granville--Shao theorem, classical prime Bombieri--Vinogradov, and Murty--Vatwani Proposition 3.

---

## 2. Primary-source audit

### Granville--Shao 2018 — PASS

The directly read published primary source is Andrew Granville and Xuancheng Shao, *When Does the Bombieri--Vinogradov Theorem Hold for a Given Multiplicative Function?*, Forum of Mathematics, Sigma 6 (2018), e15, DOI `10.1017/fms.2018.14`.

The primary text gives:

- the class `C` through `|Lambda_f(n)|<=Lambda(n)`;
- the Siegel--Walfisz criterion for **every** reduced `(a,q)=1`, with no small-modulus restriction;
- an explicit warning that Theorem 1.1 is inconvenient if `f` depends on the current `x`;
- Theorem 2.1 as the corresponding uniform current-scale theorem.

The exact Theorem 2.1 parameters are

\[
Q=x^{1/2}(\log x)^{-B},\qquad B>A+5,
\]

\[
y=x(\log x)^{-\gamma},\qquad \gamma=2A+6+\varepsilon.
\]

Its prime-supported hypothesis is required for every `X in [y,x]` and has the exact accuracy

\[
\sum_{q\le Q}\max_{(a,q)=1}
|\Delta(f1_{\mathbb P},X;q,a)|
\ll
\frac{X}{(\log x)^A\log(x/y)}.
\tag{3}
\]

Its Siegel--Walfisz hypothesis requires

\[
|\Delta(f,X;q,a)|
\ll
\frac{X}{(\log x)^{A+2B}}
\tag{4}
\]

for every reduced residue, every modulus `q`, and every `X in [x^{1/2},x]`. The conclusion is centered BV with one logarithm lost.

The targeted current publisher check on 2026-08-31 found the same Cambridge Core research article under the same DOI and no separate correction/retraction result.

**Verdict:** `PASS`; project shorthand should restore the factor `log(x/y)` in (3).

### Murty--Vatwani 2018 — PASS

The primary paper M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111--123, Proposition 3 states the bare-Möbius maximal theorem

\[
\sum_{q\le x^{1/2}(\log x)^{-B}}
\max_{a\pmod q}\max_{y\le x}
\left|
\sum_{n\le y,n\equiv a(q)}\mu(n)
\right|
\ll_A x(\log x)^{-A}.
\tag{5}
\]

Thus the theorem is all-residue, maximal-endpoint, and root-minus-fixed-logarithms. In particular its `q=1` term gives arbitrary-log Mertens cancellation.

The current JRMS volume listing still contains the paper; the targeted correction/corrigendum search did not surface a separate correction item.

**Verdict:** `PASS`.

---

## 3. `f_c` is uniformly in the Granville--Shao class `C`

At a prime `p` the local Dirichlet factor of `f_c` is

\[
1-p^{-s}\quad(p\nmid c),
\qquad
1\quad(p|c).
\]

Hence, for every `j>=1`,

\[
\Lambda_{f_c}(p^j)=
\begin{cases}
-\log p,&p\nmid c,\\
0,&p|c.
\end{cases}
\]

Therefore

\[
\boxed{|\Lambda_{f_c}(n)|\le\Lambda(n)}
\tag{6}
\]

with no dependence on `omega(c)`.

**Classification:** `proved_lemma / PASS`.

---

## 4. Uniform target-Mertens and full Siegel--Walfisz

Define

\[
h_c(d)=1_{\{p|d\Rightarrow p|c\}}.
\]

Then exactly

\[
\boxed{f_c=\mu*h_c.}
\tag{7}
\]

The reciprocal target mass is only a fixed log power:

\[
\sum_{d\ge1}\frac{h_c(d)}d
=\prod_{p|c}(1-p^{-1})^{-1}
\le(\log x)^{O_K(1)}.
\tag{8}
\]

With

\[
\delta=1/\log\log x,
\qquad P_0=(\log x)^2,
\]

Rankin's trick gives

\[
\sum_{d>x^{1/2}}\frac{h_c(d)}d
\le
x^{-\delta/2}
\prod_{p|c}(1-p^{-1+\delta})^{-1}.
\tag{9}
\]

For `p<=P_0`, `p^delta<=e^2`, so the product is a fixed logarithmic power. For `p>P_0`, since `delta<1`, the function `p^{-1+delta}` decreases and

\[
p^{-1+\delta}\le e^2(\log x)^{-2}.
\]

Polynomial target size allows only `O_K(log x/loglog x)` such primes. Thus

\[
\boxed{
\sum_{d>x^{1/2}}\frac{h_c(d)}d
\ll_K
\exp\!\left(-\frac{\log x}{2\log\log x}\right)
(\log x)^{O_K(1)}.
}
\tag{10}
\]

This is super-logarithmically small.

Using (7), Murty--Vatwani at modulus `1` on the inner scale `x/d>=sqrt x` for `d<=sqrt x`, and (10) above the square root yields, for every fixed `R`,

\[
\boxed{
\sum_{n\le X}\mu(n)1_{(n,c)=1}
\ll_{K,R}X(\log X)^{-R}
}
\tag{11}
\]

uniformly for `|c|<=X^K`.

For `(q,c)=1`, exact convolution gives

\[
\Delta(f_c,X;q,a)
=
\sum_{d\le X}h_c(d)
\Delta(\mu,X/d;q,a\bar d).
\tag{12}
\]

For `q<=log^D X`, Murty--Vatwani applies at every inner scale `X/d>=sqrt X`; the reciprocal mass costs only fixed logs and the large-`d` tail is (10). If `(q,c)>1`, remove from `c` the primes dividing `q`; on reduced residues and in the reduced principal average this does not change `Delta`. For `q>log^D X`, the trivial estimate

\[
|\Delta(f_c,X;q,a)|
\ll X/q+1+X/\varphi(q)
\tag{13}
\]

and

\[
\varphi(q)\ge\sqrt{q/2}
\]

give arbitrary fixed-log decay once `D` is chosen large enough.

Therefore the **full all-modulus** Siegel--Walfisz hypothesis (4) is satisfied uniformly.

**Classification:** `proved_lemma / PASS`.

---

## 5. Prime-supported hypothesis, including the exact `log(x/y)` budget

On primes,

\[
f_c1_{\mathbb P}=-1_{\mathbb P}+e_c,
\qquad e_c(p)=1_{p|c}.
\tag{14}
\]

Granville--Shao explicitly identify classical prime Bombieri--Vinogradov with their BV hypothesis for `1_P`.

For the target-prime spike,

\[
\sum_{q\le Q}\max_{(a,q)=1}
|\Delta(e_c,X;q,a)|
\ll
Q\omega(c)+\omega(c)\sum_{q\le Q}\frac1{\varphi(q)}.
\tag{15}
\]

Since `omega(c)<<_K log x`, (15) is only

\[
x^{1/2}(\log x)^{O_K(1)},
\]

which is fixed-power smaller than the near-`x` scale required for every

\[
X\ge y=x(\log x)^{-\gamma}.
\]

For the prime part, choose the global `B` large enough that the same physical

\[
Q=x^{1/2}(\log x)^{-B}
\]

lies inside the ordinary prime-BV root range even at the shortest `X=y`. This costs only a fixed `gamma/2+O(1)` shift. Requesting one or more extra logarithms also pays the exact `log(x/y)=gamma loglog x` denominator in (3).

Thus the primary Theorem 2.1 hypothesis is met exactly.

**Classification:** `proved reduction + classical literature / PASS`; omission of `log(x/y)` in informal summaries is `REPAIR`.

---

## 6. Centered to raw: all moduli are allowed

Granville--Shao now gives centered fixed-endpoint BV for `f_c`. To recover a raw progression sum, for **every** modulus `q` one has

\[
\sum_{\substack{n\le x\\(n,q)=1}}f_c(n)
=
\sum_{n\le x}\mu(n)1_{(n,cq)=1}.
\tag{16}
\]

The enlarged target obeys

\[
|cq|\le x^{K+1/2}
\]

throughout the BV range, so (11) applies uniformly with one changed fixed polynomiality exponent. Consequently the principal reduced-residue term is arbitrary-log small after summing `1/phi(q)` over the modulus family.

Therefore the raw theorem (1) is valid without `(q,c)=1`.

This strengthening is not needed by H4, because G619 already proves `(E_1,c)=1`, but it confirms that no hidden target/modulus-coprimality weakness remains in the analytic theorem itself.

**Classification:** `proved strengthening`.

---

## 7. Endpoint maximum and H4 smooth weights

A fixed-log grid from `x(log x)^(-M)` to `x` with mesh

\[
H=x(\log x)^{-M}
\]

has only `O((log x)^M)` points. Applying the raw fixed-endpoint theorem with enough extra logarithms at every gridpoint is legal because:

- each gridpoint is within only a fixed logarithmic factor of `x`;
- polynomial target size at `x` becomes polynomial target size at every gridpoint after one fixed enlargement of `K`;
- the physical `Q` fits the root-minus-log range at every gridpoint after a fixed `M/2+O(1)` enlargement of `B`.

The intervals between gridpoints, and all very small endpoints, contribute at most

\[
\sum_{q\le Q}(H/q+1)
\ll x(\log x)^{-M+1}+x^{1/2}.
\tag{17}
\]

This proves the endpoint maximum.

For a weight `W_q`, Abel summation gives

\[
\left|
\sum_{n\equiv r(q)}f_c(n)W_q(n)
\right|
\le
\max_z|S_{q,r}(z)|
\left(2\|W_q\|_\infty+\operatorname{Var}(W_q)\right).
\tag{18}
\]

Hence the fixed-polylog variation budget inherited from G619 is source-legal.

**Classification:** `proved_lemma / PASS`.

Dependency repair: for the weighted/maximal corollary write `B=B(A,K,C)` (or explicitly absorb the endpoint-grid budget into `A,K,C`), rather than implying that the same numeric `B(A,K)` works unchanged for arbitrary smoothness budgets.

---

## 8. Exact H4 descendant and target polynomiality

G619/Route287 gives the populated descendant

\[
k_2E_1+an_2=c_2,
\tag{19}
\]

with

\[
(E_1,c)=1,\qquad(a,E_1)=1,\qquad(n_2,c)=1,\qquad c_2|c.
\tag{20}
\]

Thus the progression

\[
n_2\equiv c_2\bar a\pmod{E_1}
\tag{21}
\]

is reduced, exactly matching Granville--Shao.

The target in the Möbius theorem is the **original** `c`, because the exact selector is `(n_2,c)=1`.

On a fixed strict macroscopic H4 cell,

\[
Y=N^{\delta+o(1)},\qquad\delta>0,
\]

and balance gives `c\asymp aY` with `a=N^{o(1)}`. After the inherited fixed-power deletion retain, for one fixed `eta<1`,

\[
de<Y^\eta.
\]

For every fixed small `epsilon_0>0`, eventually

\[
|c|\ll Y^{1+\epsilon_0},
\qquad
x_{d,e}\asymp Y/(de)\gg Y^{1-\eta}.
\]

Hence one fixed

\[
K_{\eta,\epsilon_0}>(1+\epsilon_0)/(1-\eta)
\tag{22}
\]

works uniformly over every retained `(d,e)` state. This proves the target-polynomiality hypothesis at every descended theorem scale.

**Classification:** `proved scale lemma / PASS`.

Quantifier repair: the final H4 `B` may depend on the fixed cell/eta through the fixed exponent (22). No uniform claim is made as `eta->1` or the macroscopic cell degenerates.

---

## 9. Route326 ratio inequality: exact PASS

The descended theorem variables are

\[
q\asymp E_0/d,
\qquad
x\asymp Y/(de).
\tag{23}
\]

Fixed dyadic constants are absorbed by one fixed increase in the logarithmic modulus exponent. The exact theorem-facing gate is therefore

\[
\boxed{
\frac{E_0}{d}
\le
\left(\frac{Y}{de}\right)^{1/2}
\left(\log\frac{Y}{de}\right)^{-B}.
}
\tag{24}
\]

Squaring and rearranging gives

\[
\boxed{
\frac d e
\ge
\frac{E_0^2}{Y}
\left(\log\frac{Y}{de}\right)^{2B}.
}
\tag{25}
\]

There is no missing `de`, no inverted ratio, and no exponent mismatch.

On the maintained `de<Y^eta` sector of a fixed strict cell,

\[
\log(Y/(de))\asymp\log Y\asymp\log N,
\]

so the parent may rewrite the threshold schematically using `log N` after changing one fixed exponent/constant. Equation (25) is the source-exact form.

**Classification:** `proved algebra / PASS`.

---

## 10. Complete `(d,e)` restoration: PASS

After charging the fixed smooth budget, one state has theorem error of natural scale

\[
\frac{Y}{de}(\log N)^{-R}.
\tag{26}
\]

Because the state partition is deterministic and satisfies `d|c`, `e|c/d`,

\[
\sum_{d|c}\sum_{e|c/d}\frac1{de}
\le
\left(\sum_{r|c}\frac1r\right)^2
\le(1+\log|c|)^2.
\tag{27}
\]

Thus complete state restoration costs only two crude fixed logarithms. No `tau(c)`, no generic `N^epsilon`, and no generic `N^{o(1)}` is spent against the arbitrary-log theorem.

The inherited `N^{o(1)}` slope is used only to establish the fixed polynomial relation (22), not as a multiplicative analytic loss.

**Classification:** `proved restoration / PASS`.

---

## 11. PASS / REPAIR / FAIL ledger

| Item | G666 hostile verdict |
|---|---|
| Granville--Shao current-scale uniform Theorem 2.1 | **PASS** |
| `f_c in C` | **PASS / proved** |
| exact convolution `f_c=mu*h_c` | **PASS / proved** |
| reciprocal target mass | **PASS** |
| super-log target-divisor tail | **PASS** |
| target-uniform raw Mertens | **PASS** |
| full all-modulus Siegel--Walfisz criterion | **PASS** |
| prime-supported BV | **PASS** |
| omission of exact `log(x/y)` factor in shorthand | **REPAIR wording/budget** |
| centered target-sieved BV | **PASS** |
| centered-to-raw conversion | **PASS** |
| theorem-level restriction `(q,c)=1` | **UNNECESSARY; strengthen to all q, reduced residues** |
| endpoint maximalization | **PASS** |
| fixed-polylog smooth-weight variation | **PASS** |
| target polynomiality at all retained descended scales | **PASS for fixed cell and fixed eta** |
| claim that final `B` is uniform over unfixed eta/cell/smooth budget | **REPAIR / do not claim** |
| H4 residue reduced | **PASS** |
| Route326 root gate | **PASS** |
| ratio rearrangement `d/e` | **PASS** |
| complete `(d,e)` restoration without `tau(c)` | **PASS** |
| states failing ratio gate | **OPEN** |
| whole punctured H4 | **OPEN** |
| strong Goldbach | **OPEN** |

There is no `FAIL` entry that invalidates the positive component theorem.

---

## 12. Strongest parent-safe promotion statement

The parent may safely promote Route326 in the following precise form:

> Fix one strict macroscopic H4 cell, one fixed `eta<1`, and one desired logarithmic accuracy. After the already-certified deletion `de>=Y^eta`, the exact target-gcd descendant has Möbius length `x~Y/(de)`, modulus `q~E_0/d`, reduced residue `c_2 a^{-1} (mod E_1)`, and exact selector `(n_2,c)=1`. The target `c` is uniformly polynomial in every retained descended scale. Granville--Shao Theorem 2.1, with its prime-supported hypothesis supplied by classical prime BV plus the target-prime spike and its full Siegel--Walfisz hypothesis supplied by `f_c=mu*h_c` plus Murty--Vatwani, yields a raw maximal target-sieved Möbius BV theorem with arbitrary logarithmic saving and fixed-polylog smooth-weight compatibility. Complete `(d,e)` restoration costs only fixed logarithms. Therefore every retained state satisfying
> \[
> E_0/d\le(Y/(de))^{1/2}(\log(Y/(de)))^{-B}
> \]
> — equivalently
> \[
> d/e\ge(E_0^2/Y)(\log(Y/(de)))^{2B}
> \]
> — is unconditionally arbitrary-log negligible. Here the fixed `B` is chosen after fixing the accuracy, target-polynomiality exponent, endpoint grid, and H4 smoothness budget. No target average, `tau(c)`, or generic subpower loss is used against the logarithmic saving.

The complementary ratio sector is not controlled by this theorem.

\[
\boxed{\textbf{Whole H4 remains OPEN. Strong Goldbach remains OPEN.}}
\]

---

## 13. Provenance

Primary/project sources directly audited include:

- Granville--Shao 2018 published PDF, SHA-256 `c4a8ee0b92dd8e8071148369c4cd2b7223b0a43770dccb951e03007cf0d57f58`;
- extracted Granville--Shao primary text, SHA-256 `b319961ea350339cff5f9cb95c353011b9c1a242ed500dfac1c5a0afe0fbbfe0`;
- Murty--Vatwani 2018 PDF, SHA-256 `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`;
- G644, strict-blind G654, hostile-certified Route326, Route287, and G619.

Detailed audit trail: `outputs/G666/TRACE.md`.

No Lean/lake command was run. No push was performed. All G666 writes are under `outputs/G666`.
